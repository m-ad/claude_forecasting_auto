"""The results page: its scores, its costs, its leaderboard lookup, its HTML.

Offline: the leaderboard tests run against fakes of ``metaculus_api``. The data
tests at the bottom hold the real repository to what the page relies on.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys

import allowance as al
import build_page as bp
import metaculus_api as mapi
import page_calib as pc
import page_hist as ph
import page_usage as pu
import pytest
import record_usage
from calibration import mc_brier
from conftest import REPO, SCRIPTS

NOW = dt.datetime(2026, 11, 1, 8, 0, tzinfo=dt.UTC)


# =================================================================== scoring
def test_ranked_brier_is_zero_for_a_step_at_the_outcome():
    assert bp.ranked_brier([0.0, 0.0, 1.0, 1.0], [0, 1, 2, 3], 1.5) == 0.0


def test_ranked_brier_averages_the_threshold_briers():
    # Thresholds "X <= 0..3" for outcome 1 resolve no, yes, yes, yes.
    got = bp.ranked_brier([0.25, 0.5, 0.75, 1.0], [0, 1, 2, 3], 1.0)
    assert got == pytest.approx((0.25**2 + 0.5**2 + 0.25**2 + 0.0) / 4)


@pytest.mark.parametrize(
    ("outcome", "want"),
    [
        ("above_upper_bound", (0.1**2 + 0.9**2) / 2),
        ("below_lower_bound", (0.9**2 + 0.1**2) / 2),
    ],
)
def test_ranked_brier_handles_out_of_bounds_outcomes(outcome, want):
    assert bp.ranked_brier([0.1, 0.9], [0, 1], outcome) == pytest.approx(want)


@pytest.mark.parametrize(
    ("cdf", "xs", "outcome"),
    [([0.5], [0, 1], 0.0), ([], [], 1.0), ([0.2, 0.8], [0, 1], "annulled")],
)
def test_ranked_brier_refuses_what_it_cannot_score(cdf, xs, outcome):
    assert bp.ranked_brier(cdf, xs, outcome) is None


def test_binary_brier_uses_the_submitted_probability():
    meta = {"current": {"median": 0.9}}
    got = bp.score_brier("binary", 0.0, {"probability_yes": 0.57}, meta, None)
    assert got == (pytest.approx(0.57**2), "binary")


def test_binary_brier_falls_back_to_the_logged_median():
    got = bp.score_brier("binary", 1.0, None, {"current": {"median": 0.8}}, None)
    assert got == (pytest.approx(0.04), "binary")


def test_multiple_choice_brier_scores_the_resolved_label():
    probs = {"A": 0.2, "B": 0.5, "C": 0.3}
    payload = {"probability_yes_per_category": probs}
    assert bp.score_brier("multiple_choice", "B", payload, {}, None) == (
        pytest.approx(mc_brier(probs, "B")),
        "multi-class",
    )
    # The legacy float coding of a numeric label still finds its option.
    numeric = {"0": 0.4, "2": 0.6}
    assert (
        bp.score_brier("multiple_choice", 2.0, None, {}, None, numeric)[1]
        == "multi-class"
    )
    assert bp.score_brier("multiple_choice", "Z", payload, {}, None) == (None, None)


def test_numeric_brier_needs_the_cdf_and_the_axis():
    payload = {"continuous_cdf": [0.0, 0.5, 1.0]}
    snap = {"scaling": {"continuous_range": [10, 20, 30]}}
    assert bp.score_brier("numeric", 15.0, payload, {}, snap) == (
        pytest.approx((0.0 + 0.25 + 0.0) / 3),
        "ranked",
    )
    assert bp.score_brier("numeric", 15.0, payload, {}, None) == (None, None)
    assert bp.score_brier("numeric", None, payload, {}, snap) == (None, None)


@pytest.mark.parametrize(
    ("outcome", "want"),
    [
        (15.0, 0.25),  # halfway between the points 10 and 20
        (10.0, 0.0),
        (30.0, 1.0),
        ("above_upper_bound", (0.9 + 1) / 2),  # the middle of the mass left above
        ("below_lower_bound", 0.05),
    ],
)
def test_pit_is_the_submitted_cdf_at_the_outcome(outcome, want):
    cdf = [0.1, 0.4, 0.9] if isinstance(outcome, str) else [0.0, 0.5, 1.0]
    assert bp.pit(cdf, [10.0, 20.0, 30.0], outcome) == pytest.approx(want)


def test_pit_only_for_numeric_and_discrete_with_a_cdf():
    payload = {"continuous_cdf": [0.0, 0.5, 1.0]}
    snap = {"scaling": {"continuous_range": [10, 20, 30]}}
    assert bp.score_pit("numeric", 15.0, payload, snap) == pytest.approx(0.25)
    assert bp.score_pit("discrete", 25.0, payload, snap) == pytest.approx(0.75)
    assert bp.score_pit("binary", 1.0, payload, snap) is None
    assert bp.score_pit("numeric", 15.0, payload, None) is None
    assert bp.score_pit("numeric", 15.0, {}, snap) is None
    assert bp.score_pit("numeric", "annulled", payload, snap) is None
    dates = {"scaling": {"continuous_range": ["2026-01-01", "2026-02-01", "2026-03-01"]}}
    assert bp.score_pit("date", "2026-01-15", payload, dates) is None


# ===================================================================== costs
def test_costs_sum_every_run_of_a_slug(tmp_path):
    usage = tmp_path / "usage.jsonl"
    usage.write_text(
        "\n".join(
            [
                json.dumps({"slug": "a", "cost_usd_equiv": 0.5}),
                json.dumps({"slug": "a", "cost_usd_equiv": 0.25}),
                json.dumps({"slug": "b", "cost_usd_equiv": None, "parse_failed": True}),
                json.dumps({"slug": None, "cost_usd_equiv": 9.0}),
                "not json",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    assert bp.costs_by_slug(usage) == {"a": (0.75, 2), "b": (0.0, 1)}


def test_the_page_and_the_gate_read_corrected_usage():
    # Session mc47395 was logged at four times its cost and searches (record_usage.OVERCOUNTED).
    slug = "2026-12-29-mc47395-which-danger-level-euregio-avalanche-bulletin-assign"
    assert bp.costs_by_slug()[slug][0] == pytest.approx(2.0512, abs=1e-3)
    records = record_usage.usage_records()
    session = next(s for s in pu.parse_usage(records) if s.slug == slug)
    assert session.cost == pytest.approx(2.0512, abs=1e-3) and session.searches == 31
    assert max(s.cost for s in al.load_sessions() if s.ts == session.ts) == session.cost


# ============================================================== leaderboards
def _entry(uid, score, rank, status=0, **extra):
    return {
        "user": {"id": uid, "username": f"u{uid}"},
        "score": score,
        "rank": rank,
        "exclusion_status": status,
        "excluded": False,
        "coverage": 10,
        "calculated_on": "2026-10-31T11:43:11Z",
        **extra,
    }


BOARD = {
    "is_primary_leaderboard": True,
    "score_type": "spot_peer_tournament",
    "finalized": False,
    "max_coverage": 10,
    "entries": [
        {
            "user": None,
            "aggregation_method": "recency_weighted",
            "score": 900,
            "rank": 1,
        },
        _entry(1, 500.0, 1, status=2),  # a reference bot: shown, not ranked
        _entry(2, 400.0, 1),
        _entry(3, 100.0, 2),
        _entry(4, -50.0, 3),
    ],
}
PROJECT = {
    "id": 33132,
    "type": "question_series",
    "name": "MiniBench - R",
    "slug": "minibench-r",
}


def test_standing_reads_the_bots_own_entry():
    got = bp.standing(PROJECT, [{"is_primary_leaderboard": False}, BOARD], 3, [1.0])
    assert (got["rank"], got["field"], got["score"]) == (2, 3, 100.0)
    assert got["top_score"] == 400.0, (
        "the reference bot is not the leader of the ranked field"
    )
    assert got["excluded"] is False and got["estimated_rank"] is None
    assert got["url"] == "https://www.metaculus.com/tournament/minibench-r/"
    assert got["calculated_on"] == "2026-10-31"


def test_standing_estimates_a_missing_bot_from_its_synced_scores():
    got = bp.standing(PROJECT, [BOARD], 99, [60.0, 60.0])
    assert got["rank"] is None
    assert (
        got["estimated_rank"] == 2
        and got["local_score"] == 120.0
        and got["local_n"] == 2
    )


@pytest.mark.parametrize(
    "rank, others, want",
    [(1, 566, 100), (47, 566, 92), (567, 566, 0), (2, 2, 50), (4, 2, 0), (1, 0, None)],
)
def test_rank_percentile(rank, others, want):
    assert bp.rank_percentile(rank, others) == want


def test_standing_percentile_leaves_the_bot_out_of_its_own_field():
    assert bp.standing(PROJECT, [BOARD], 3, [])["percentile"] == 50, "1 of 2 others"
    assert bp.standing(PROJECT, [BOARD], 99, [120.0])["percentile"] == 67, "2 of 3"
    assert bp.standing(PROJECT, [BOARD], 1, [])["percentile"] == 100, "unranked bot"
    assert bp.standing(PROJECT, [BOARD], 99, [])["percentile"] is None, "no place"


@pytest.mark.parametrize(
    "n, want", [(0, "0th"), (1, "1st"), (12, "12th"), (53, "53rd"), (92, "92nd")]
)
def test_ordinal(n, want):
    assert bp._ordinal(n) == want


def test_standing_marks_an_excluded_entry():
    board = {**BOARD, "entries": [_entry(7, 10.0, 4, status=3)]}
    assert bp.standing(PROJECT, [board], 7, [])["excluded"] is True


def test_discovery_costs_one_post_lookup_per_project(monkeypatch):
    projects = {
        10: {"id": 10, "type": "question_series", "slug": "r1"},
        20: {"id": 20, "type": "tournament", "slug": "t2"},
    }
    home = {1: 10, 2: 10, 3: 10, 4: 20}
    fetched = []

    def get_post(pid, stage="api"):
        fetched.append(pid)
        proj = projects[home[pid]]
        key = "question_series" if proj["type"] == "question_series" else "tournament"
        category = {"id": 5, "type": "category"}
        return {"id": pid, "projects": {key: [proj], "category": [category]}}

    def list_posts(project, statuses="open", **k):
        assert statuses == "closed,resolved"
        return [{"id": p} for p, h in home.items() if h == project]

    monkeypatch.setattr(mapi, "get_post", get_post)
    monkeypatch.setattr(mapi, "list_posts", list_posts)
    found = bp.discover_projects([1, 2, 3, 4], pause=0)
    assert sorted(found) == [10, 20]
    assert found[10]["members"] == {1, 2, 3}
    assert len(fetched) == 2, f"one get_post per project, got {fetched}"


def _rows(**kw):
    base = {
        "slug": "s",
        "title": "T",
        "url": "https://www.metaculus.com/questions/1/",
        "post_id": 1,
        "tournament": "minibench",
        "qtype": "binary",
        "status": "resolved",
        "closed": "2026-10-20",
        "resolves": "2026-10-31",
        "forecast": "57.0%",
    }
    return bp.Row(**{**base, **kw})


def test_leaderboards_are_skipped_without_a_token(monkeypatch):
    for name in mapi.TOKEN_ENVS:
        monkeypatch.delenv(name, raising=False)
    boards, note, bot = bp.leaderboards([_rows()], [])
    assert boards == [] and bot == {} and note.startswith("skipped")


def test_an_api_failure_leaves_a_note_and_never_raises(monkeypatch):
    monkeypatch.setenv("METACULUS_API_KEY", "x" * 12)

    def broken():
        raise mapi.MetaculusError("page", 500, "boom")

    monkeypatch.setattr(mapi, "whoami", broken)
    boards, note, _ = bp.leaderboards([_rows()], [])
    assert boards == [] and note.startswith("unavailable") and "boom" in note


def test_unscored_tournaments_are_not_looked_up(monkeypatch):
    monkeypatch.setenv("METACULUS_API_KEY", "x" * 12)
    monkeypatch.setattr(mapi, "whoami", lambda: pytest.fail("no API call expected"))
    _, note, _ = bp.leaderboards([_rows(tournament="bot-testing-area")], [])
    assert "no closed or resolved question" in note


# ==================================================================== render
def test_page_links_to_metaculus_and_escapes_titles():
    row = _rows(
        title="<script>x</script> & Co",
        brier=0.3249,
        brier_kind="binary",
        peer_score=-1.16,
        outcome="No",
        cost_usd=0.54,
        runs=1,
    )
    page = bp.render_html([row], [], 2, [], "skipped: test", {}, NOW)
    assert "<script>x" not in page and "&lt;script&gt;x&lt;/script&gt; &amp; Co" in page
    assert 'href="https://www.metaculus.com/questions/1/"' in page
    assert "0.325" in page and "-1.2" in page and "0.54" in page
    assert "2 dropped question(s)" in page and "Leaderboards skipped: test." in page


def test_page_shows_rank_or_its_estimate():
    listed = bp.standing(PROJECT, [BOARD], 3, [100.0])
    missing = bp.standing(PROJECT, [BOARD], 99, [100.0])
    page = bp.render_html(
        [], [], 0, [listed, missing], None, {"id": 3, "username": "b"}, NOW
    )
    assert "<td>2 of 3 (50th percentile)</td>" in page
    assert "not listed; ~2 of 3 (67th percentile) by its 1 synced scores (estimate)" in page
    assert 'href="https://www.metaculus.com/accounts/profile/3/"' in page


# ============================================================ the real repo
def test_every_resolved_question_gets_a_brier_and_its_peer_score():
    """The page shows a dash where it cannot score; on this data it never should."""
    resolved, closed, _ = bp.build_rows()
    for row in resolved:
        assert row.url and row.url.startswith("https://www.metaculus.com/"), row.slug
        if row.qtype not in ("binary", "multiple_choice", "numeric", "discrete"):
            continue
        assert row.brier is not None, f"{row.slug}: no Brier score ({row.qtype})"
        assert row.outcome is not None, f"{row.slug}: no outcome"
        if row.tournament:
            assert row.peer_score is not None, f"{row.slug}: no official peer score"
    for row in closed:
        assert row.status == "closed" and row.brier is None, row.slug


def test_cli_builds_the_page_offline(tmp_path):
    env = {k: v for k, v in os.environ.items() if k not in mapi.TOKEN_ENVS}
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "build_page.py"), "--out", str(tmp_path)],
        cwd=REPO,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**env, "PYTHONIOENCODING": "cp1252"},
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = json.loads((tmp_path / "results.json").read_text(encoding="utf-8"))
    assert data["leaderboard_note"].startswith("skipped")
    page = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert f"Resolved ({len(data['resolved'])})" in page
    assert "<h2>Per-question distributions</h2>" in page and "<h2>Calibration</h2>" in page
    assert any(r["turns"] and r["web_searches"] is not None for r in data["resolved"])
    binary = [r for r in data["resolved"] if r["brier_kind"] == "binary"]
    assert binary and all(r["p_yes"] is not None for r in binary)
    numeric = [r for r in data["resolved"] if r["brier_kind"] == "ranked"]
    assert numeric and all(0 <= r["pit"] <= 1 for r in numeric)


def test_page_tables_are_sortable():
    row = _rows(peer_score=1.0, cost_usd=0.5, runs=1)
    page = bp.render_html([row], [row], 0, [], "skipped: test", {}, NOW)
    # Resolved and closed tables; sorting is a progressive enhancement, so the
    # rows must still be in the HTML in build order without it.
    assert page.count('<table class="sortable">') == 2
    # One script in <head> marks the page as scripted (the tab CSS needs it), one at the end.
    assert page.count("<script>") == 2 and "table.sortable" in page
    head = page.split("</head>")[0]
    assert f"<script>{ph.HEAD_JS}</script>" in head


def test_page_css_sort_arrows_are_css_escapes_not_control_characters():
    # "\2195" in a non-raw Python string is an octal escape plus "95" (rendered as □95).
    page = bp.render_html([], [], 0, [], "skipped: test", {}, NOW)
    assert "\\2195" in page and "\\25B2" in page and "\\25BC" in page
    assert not any(ord(c) < 32 and c not in "\n\t" for c in page)


# ================================================================= bot usage
T0 = dt.datetime(2026, 11, 2, 0, 0, tzinfo=dt.UTC)


def _at(hours: float) -> str:
    return (T0 + dt.timedelta(hours=hours)).isoformat()


def _meta(i: int, opened_h: float, submitted: bool = True, tournament: str = "minibench",
          title: str | None = None) -> tuple[str, dict]:
    slug = f"2026-11-02-mc{1000 + i}-q"
    return slug, {"title": title or f"Q{i}", "tournament": {
        "slug": tournament, "opened": _at(opened_h), "closes": _at(opened_h + 3),
        "submitted": _at(opened_h + 1) if submitted else None}}


def _use(slug: str, end_h: float, cost: float = 1.5, *, refused: bool = False, model="opus",
         **extra) -> dict:
    if refused:  # as the old recorder logged a refusal
        return {"ts": _at(end_h), "slug": slug, "model": model, "cost_usd_equiv": 0.0,
                "num_turns": 1, "by_model": {}, "conclusion": "success", "duration_s": 0.5,
                **extra}
    return {"ts": _at(end_h), "slug": slug, "model": model, "cost_usd_equiv": cost,
            "num_turns": 30, "web_searches": 12, "by_model": {model: cost},
            "conclusion": "success", "duration_s": 180, **extra}


def test_usage_section_with_no_usage_says_so_and_still_renders():
    sec = pu.build([], [], al.Config(), shown=3)
    assert sec.rounds == [] and sec.per_slug == {}
    assert "No sessions on MiniBench questions recorded yet" in sec.html
    assert "No MiniBench round recorded yet" in sec.html
    assert "No allowance reading recorded yet" in sec.html
    page = bp.render_html([], [], 0, [], "skipped: test", {}, NOW, sec)
    assert "<h2>Bot usage</h2>" in page


def test_usage_section_with_refused_sessions_only():
    slug, meta = _meta(1, 1.0, submitted=False)
    records = [_use(slug, 1.5, refused=True), _use(slug, 2.5, refused=True)]
    sec = pu.build(records, [(slug, meta)], al.Config(), shown=3)
    (row,) = sec.rounds
    assert (row["questions"], row["submitted"], row["refused"], row["sessions"]) == (1, 0, 2, 2)
    assert row["cost_usd"] == 0 and row["median_searches"] is None and row["models"] == []
    assert 'class="c-refused"' in sec.html and "refused (usage limit)" in sec.html
    assert 'class="c-band"' in sec.html, "the refusal period is shaded"
    assert "usage_limit (inferred)" in sec.html, "an old-style refusal is labelled inferred"
    assert sec.per_slug[slug]["models"] == [] and sec.per_slug[slug]["allowance"] == 0


def test_two_rounds_split_at_a_72_hour_gap_and_the_last_n_are_drawn():
    metas = [_meta(1, 0), _meta(2, 5), _meta(3, 5 + 71.9),  # one round: gaps < 72 h
             _meta(4, 5 + 71.9 + 72, submitted=False)]       # a new round
    records = [_use(metas[0][0], 1), _use(metas[1][0], 6, model="sonnet"),
               _use(metas[3][0], 150, refused=True), _use("other-slug", 7, cost=9.0)]
    sec = pu.build(records, metas, al.Config(), shown=1)
    assert [(r["round"], r["questions"], r["submitted"]) for r in sec.rounds] == [
        (1, 3, 3), (2, 1, 0)
    ]
    assert sec.rounds[0]["cost_usd"] == 3.0, "a session on another question is not counted"
    assert sec.rounds[0]["models"] == ["Opus", "Sonnet"]
    captions = [line for line in sec.html.splitlines() if 'style="margin:0 0 4px">Round' in line]
    assert len(captions) == 1 and ">Round 2: " in captions[0], "only the last round is drawn"
    assert "Round 2</text>" in sec.html, "the session chart marks where round 2 starts"
    # 7-day share: $3 at the configured $100 per week
    assert sec.rounds[0]["allowance_7d_pct"] == 3.0


def test_only_the_round_tournament_counts():
    metas = [_meta(1, 0), _meta(2, 1, tournament="bot-testing-area")]
    qs = pu.tournament_questions(metas)
    assert [q.slug for q in qs] == [metas[0][0]]


def test_refusal_periods_join_refusals_until_a_served_session():
    sessions = pu.parse_usage([
        _use("a", 1, refused=True), _use("b", 2, refused=True),  # one period
        _use("c", 2.5),                                          # served: it ends here
        _use("d", 6, refused=True),                              # a new one
    ])
    (a1, b1), (a2, b2) = pu.refusal_periods(sessions)
    assert a1 == T0 + dt.timedelta(hours=1, seconds=-0.5)
    assert b1 == T0 + dt.timedelta(hours=2.5, seconds=-180), "cut at the served session's start"
    assert b2 - a2 == dt.timedelta(minutes=30, seconds=0.5)


def test_question_rows_carry_model_effort_mode_and_estimated_allowance():
    slug, meta = _meta(1, 0)
    records = [
        _use(slug, 1, cost=1.6, config={"effort": "high", "mode": "deep"}),
        _use(slug, 2, refused=True, model="sonnet", config={"effort": "medium", "mode": "lean"}),
    ]
    sec = pu.build(records, [(slug, meta)], al.Config(), shown=3)
    use = sec.per_slug[slug]
    assert use["models"] == ["Opus"], "a refused session ran no model"
    assert (use["efforts"], use["modes"]) == (["high", "medium"], ["deep", "lean"])
    assert use["allowance"] == pytest.approx(1.6 * 100 / 16)  # 10 % of a 5-hour window
    row = _rows(cost_usd=1.6, runs=2)
    row.models, row.efforts, row.modes, row.allowance_5h_pct = "Opus", "high", "deep", 10.0
    page = bp.render_html([row], [row], 0, [], "skipped: test", {}, NOW, sec)
    assert '<td class="n">10 %</td><td>Opus</td><td>high</td><td>deep</td>' in page
    assert page.count("<th>Est. allowance</th>") == 3, "resolved, closed, per round"


@pytest.mark.parametrize(
    ("record", "label"),
    [
        ({"model": "opus", "model_resolved": "claude-opus-5-6"}, "Opus 5.6"),
        ({"model": "opus", "model_resolved": "claude-opus-5-5-20261001"}, "Opus 5.5"),
        ({"model": "opus", "model_resolved": "claude-opus-5-6[1m]"}, "Opus 5.6"),
        ({"model": "opus", "model_resolved": "claude-opus-5-20260101"}, "Opus 5"),
        # Before model_resolved was recorded: the id by_model lists for the alias's family,
        # not the scouts' (Sonnet) or the search tool's (Haiku).
        ({"model": "opus", "by_model": {"claude-haiku-5-5": 0.1, "claude-sonnet-5-5": 0.2,
                                        "claude-opus-5-5": 1.0}}, "Opus 5.5"),
        # Two versions of the family: which was the main model is unknown, so no guess.
        ({"model": "opus", "by_model": {"claude-opus-5-5": 1.0, "claude-opus-5-6": 1.0}}, "Opus"),
        ({"model": "opus", "by_model": {}}, "Opus"),
        ({}, "other"),
    ],
)
def test_model_label_names_the_version_when_the_record_does(record, label):
    assert pu.model_label(record) == label


def test_model_versions_reach_questions_rounds_and_tooltips():
    metas = [_meta(1, 0), _meta(2, 5)]
    records = [_use(metas[0][0], 1, model_resolved="claude-opus-5-5"),
               _use(metas[1][0], 6, model_resolved="claude-opus-5-6")]
    sec = pu.build(records, metas, al.Config(), shown=3)
    assert [sec.per_slug[slug]["models"] for slug, _ in metas] == [["Opus 5.5"], ["Opus 5.6"]]
    assert sec.rounds[0]["models"] == ["Opus 5.5", "Opus 5.6"]
    assert "\nOpus 5.5 · success" in sec.html and "\nOpus 5.6 · success" in sec.html


def test_titles_reach_tooltips_escaped():
    slug, meta = _meta(1, 0, title='<img src=x onerror="alert(1)">')
    sec = pu.build([_use(slug, 1)], [(slug, meta)], al.Config(), shown=3)
    assert "<img" not in sec.html and "&lt;img src=x onerror=&quot;alert(1)&quot;&gt;" in sec.html
    assert "textContent" in pu.TIP_JS and "innerHTML" not in pu.TIP_JS


def test_the_tooltip_script_survives_following_the_sort_script():
    # SORT_JS ends in a call; a bare "(function" after it is parsed as a call on its result.
    assert pu.TIP_JS.lstrip().startswith(";(function")


def test_allowance_readings_are_a_table_of_the_last_five_newest_first():
    slug, meta = _meta(1, 0)
    records = [
        _use(slug, h, allowance={"windows": {"five_hour": {
            "first": 90.0, "last": 90.0 + h, "resets_at": _at(h + 2)}}})
        for h in range(1, 7)
    ]
    records.append(_use(slug, 7, allowance={"windows": {"seven_day": {"last": 76}}}))
    records.append(_use(slug, 8))  # no reading: not a row
    sec = pu.build(records, [(slug, meta)], al.Config(), shown=3)
    assert "<circle" not in sec.html, "no allowance chart any more"
    table = sec.html.split("<h3>Allowance readings, last 5</h3>")[1].split("</table>")[0]
    assert table.count("<tr>") == 6, "a header and five rows"
    # newest first: the 7-day reading at hour 7, then the 5-hour readings 96 ... 93 %
    assert table.index("76 %") < table.index("96 %") < table.index("93 %")
    assert "91 %" not in table and "92 %" not in table, "older readings are dropped"
    assert "96 % <span class=\"muted\">· resets 02 Nov 08:00</span>" in table
    assert "<th>5-hour window</th><th>7-day window</th>" in table


@pytest.mark.parametrize(("raw", "n"), [(None, 3), ("", 3), ("5", 5), ("0", 3), ("x", 3)])
def test_rounds_shown_follows_page_usage_rounds(monkeypatch, raw, n):
    if raw is None:
        monkeypatch.delenv("PAGE_USAGE_ROUNDS", raising=False)
    else:
        monkeypatch.setenv("PAGE_USAGE_ROUNDS", raw)
    assert pu.rounds_shown() == n


def test_the_real_ledger_builds_a_usage_section_with_its_rounds():
    from _common import all_questions
    from record_usage import USAGE, usage_records

    sec = pu.build(usage_records(USAGE), list(all_questions()), al.Config(), shown=3)
    assert sec.rounds, "MiniBench rounds 1 and 2 are in the repository"
    for r in sec.rounds:
        assert 0 <= r["submitted"] <= r["questions"]
        assert r["refused"] <= r["sessions"]
    assert "<h2>Bot usage</h2>" in sec.html


# ======================================================= per-question histograms
def test_quantiles_interpolate_between_order_statistics():
    # numpy.percentile([1, 2, 3, 4], [25, 50, 75]) == [1.75, 2.5, 3.25]
    s = ph.summarize([4, 1, 3, 2])
    assert (s.q1, s.median, s.q3, s.mean, s.lo, s.hi) == (1.75, 2.5, 3.25, 2.5, 1, 4)
    assert ph.summarize([7.0]).median == 7.0


def test_bins_count_every_value_once_from_zero():
    values = [0.0, 0.01, 0.1, 0.1, 0.2, 0.33, 0.5, 0.81]
    b = ph.bin_values(values, bounded=True)
    assert b.lo == 0 and sum(b.counts) == len(values) and b.over == 0
    assert ph.MIN_BINS <= len(b.counts) <= ph.MAX_BINS
    assert b.cap >= max(values), "the maximum falls in the last, closed bin"
    edges = [b.step * i for i in range(len(b.counts) + 1)]
    for v in values:  # each value in [edge_i, edge_i+1)
        i = min(int(v / b.step + 1e-9), len(b.counts) - 1)
        assert edges[i] <= v <= edges[i + 1]


def test_whole_number_bins_have_whole_widths_and_hold_the_maximum():
    b = ph.bin_values([3, 13, 25, 29, 30, 30, 31, 35, 40, 52], integer=True)
    assert b.step == int(b.step) >= 1
    assert b.cap > 52 and sum(b.counts) == 10


def test_a_far_tail_is_pooled_but_a_brier_score_never_is():
    values = [1.0] * 10 + [1.2] * 10 + [1.4] * 10 + [6.0, 9.0]
    b = ph.bin_values(values)
    assert b.over == 2 and sum(b.counts) == 30, "6 and 9 are past Q3 + 3 IQR"
    assert b.cap <= 6.0
    assert ph.bin_values(values, bounded=True).over == 0
    # A tail inside the fence stays in ordinary bins.
    assert ph.bin_values([1.0, 1.1, 1.2, 1.3, 1.4, 2.0]).over == 0


def test_histogram_draws_median_and_quartile_lines_and_says_so():
    m = ph.Metric("turns", [10.0, 20.0, 30.0, 40.0, 50.0], "Turns.", "questions",
                  ph._count, ph._count, integer=True, unit="turns")
    out = ph.histogram(m)
    assert "median <b>30</b>" in out and "quartiles <b>20 – 40</b>" in out
    b = ph.bin_values(m.values, integer=True)

    def left(v: float) -> str:
        return ph._pct(v / b.step / b.slots * 100)

    assert f'<i class="hl" style="left:{left(30)}%"></i>' in out
    assert f'<i class="hl q" style="left:{left(20)}%"></i>' in out
    assert f'<i class="hl q" style="left:{left(40)}%"></i>' in out
    assert f'<i class="hiqr" style="left:{left(20)}%;' in out
    assert out.count('class="hb"') == len(b.counts)
    assert "5 questions. Mean 30, range 10 – 50." in out
    assert 'role="img" aria-label="Histogram of turns: 5 questions, median 30' in out


def test_an_empty_histogram_says_so():
    m = ph.Metric("x", [], "Binary questions.", "resolved binary questions",
                  ph._brier, ph._brier, bounded=True)
    assert "No resolved binary questions yet." in ph.histogram(m)


def _tablists(page: str) -> list[str]:
    return [part.split("</div>")[0] for part in page.split('role="tablist"')[1:]]


def test_distributions_are_tabs_one_visible_at_a_time_with_brier_by_kind():
    rows = [
        _rows(brier=0.04, brier_kind="binary", cost_usd=1.2, runs=1, peer_score=12.0),
        _rows(brier=0.30, brier_kind="ranked", cost_usd=0.9, runs=2, pit=0.95),
        _rows(brier=0.70, brier_kind="multi-class", cost_usd=0.0, runs=0),
    ]
    rows[0].turns, rows[0].web_searches = 30, 15
    page = bp.render_html(rows, [], 0, [], "skipped: test", {}, NOW)
    assert "<h2>Per-question distributions</h2>" in page
    top, kinds = _tablists(page)
    assert top.count('role="tab"') == 5 and kinds.count('role="tab"') == 3
    for name in ("Peer", "Brier", "Turns", "Web searches", "Cost"):
        assert name in top
    assert "Calibration" not in top, "calibration has its own section" 
    for name in ("Binary", "Numeric", "Multiple choice"):
        assert name in kinds
    for tablist in (top, kinds):
        assert tablist.count('aria-selected="true"') == 1
    controls = [c.split('"')[0] for c in page.split('aria-controls="')[1:]]
    for c in controls:
        assert page.count(f'id="{c}"') == 1, f"tab {c} has one panel"
    assert page.count('class="tabpanel on"') == 2, "the first tab of each list"
    assert "html.js .tabpanel:not(.on){display:none}" in page
    assert ph.TAB_JS.lstrip().startswith(";(function")
    # cost counts questions with a session; turns and searches those with a served one
    assert "2 closed or resolved questions with recorded usage" in page
    assert "1 closed or resolved questions with recorded usage" in page
    assert "1 resolved questions with an official score" in page


def test_rows_carry_turns_and_searches_of_served_sessions_only():
    slug, meta = _meta(1, 0)
    records = [_use(slug, 1), _use(slug, 2, refused=True), _use(slug, 3)]
    use = pu.build(records, [(slug, meta)], al.Config(), shown=3).per_slug[slug]
    assert (use["served"], use["turns"], use["searches"]) == (2, 60, 24)


def test_signed_values_pool_both_far_tails_and_draw_the_zero_line():
    # quartiles -1.5 and 13.5: the fences at -46.5 and 58.5 leave two values outside each
    values = [-130.0, -86.0, *[float(v) for v in range(-10, 21)], 105.0, 169.0]
    b = ph.bin_values(values)
    assert b.lo < 0 < b.cap and b.lo % b.step == 0, "0 is a bin edge"
    assert (b.under, b.over) == (2, 2) and sum(b.counts) == len(values) - 4
    assert b.slots == len(b.counts) + 2
    m = ph.Metric("peer score", values, "Peer.", "questions", ph._peer, ph._peer)
    out = ph.histogram(m)
    assert out.count('class="hb pool"') == 2
    assert f'<i class="hz" style="left:{ph._pct(b.slot(0) / b.slots * 100)}%"></i>' in out
    labels = [t for _x, t, _a in ph._x_labels(b, m)]
    assert labels[0].startswith("< −") and labels[-1].startswith("≥ +") and "0" in labels
    assert "The hatched bars pool the 2 below" in out
    assert ph._peer(0.04) == "0" and ph._peer(-3.25) == "−3.2"


# =============================================================== calibration
def test_poisson_binomial_is_exact():
    pmf = pc.poisson_binomial([0.5, 0.5])
    assert pmf == pytest.approx([0.25, 0.5, 0.25])
    pmf = pc.poisson_binomial([0.1, 0.9, 0.3])
    assert sum(pmf) == pytest.approx(1)
    assert sum(k * v for k, v in enumerate(pmf)) == pytest.approx(1.3), "the mean is sum p"
    assert pc.poisson_binomial([]) == [1.0]


def test_central_range_covers_at_least_the_mass():
    from math import comb

    n, q = 86, 0.2
    pmf = [comb(n, k) * q**k * (1 - q) ** (n - k) for k in range(n + 1)]
    lo, hi = pc.central_range(pmf)
    assert (lo, hi) == pc.central_range(pc.poisson_binomial([q] * n)) == (11, 23)
    assert sum(pmf[lo:hi + 1]) >= 0.9
    assert sum(pmf[:lo]) < 0.05 and sum(pmf[hi + 1:]) <= 0.05
    assert pc.central_range([1.0]) == (0, 0)


def test_reliability_groups_binary_forecasts_by_tenths():
    forecasts = [(0.02, False), (0.08, True), (0.30, False), (0.95, True), (1.0, True)]
    pts = pc.reliability(forecasts)
    assert [(round(p.x, 3), p.n, p.hits) for p in pts] == [
        (0.05, 2, 1), (0.3, 1, 0), (0.975, 2, 2)
    ], "0.30 lands in its own tenth; 1.0 in the last; empty tenths drop"
    first = pts[0]
    assert first.y == 0.5 and first.lo == 0 and first.hi == 0.5  # 0 or 1 Yes of 2


def test_quantile_calibration_counts_outcomes_below_each_quantile():
    pits = [0.01, 0.15, 0.5, 0.5, 0.97]
    pts = pc.quantile_calibration(pits, levels=(0.1, 0.5, 0.95))
    assert [(p.x, p.hits, p.n) for p in pts] == [(0.1, 1, 5), (0.5, 4, 5), (0.95, 4, 5)]
    assert all(p.lo <= p.x <= p.hi for p in pts), "the diagonal is inside every bar"


def test_calibration_section_plots_both_kinds_with_tooltips_and_tables():
    html_ = pc.section([(0.1, False), (0.1, True), (0.8, True)], [0.2, 0.6])
    assert "<h2>Calibration</h2>" in html_
    assert html_.count('class="dot"') == 2 + len(pc.LEVELS)
    assert html_.count('class="cbar"') == 2 + len(pc.LEVELS)
    assert html_.count('class="strip"') == 10, "a count strip under the binary plot only"
    assert html_.count('class="diag"') == 2 and html_.count("<summary>Table</summary>") == 2
    assert "50 % resolved Yes (1 of 2)" in html_
    assert "The forecasts add up to 1.0 expected Yes; 2 resolved Yes" in html_
    assert "the forecast&#x27;s 50 % quantile" in html_


def test_calibration_section_without_data_says_so():
    html_ = pc.section([], [])
    assert "No resolved binary question yet." in html_
    assert "No resolved numeric or discrete question yet." in html_
    assert "<svg" not in html_


def test_binary_p_prefers_the_submitted_probability():
    assert bp.binary_p({"probability_yes": 0.3}, {"current": {"median": 0.9}}) == 0.3
    assert bp.binary_p(None, {"current": {"median": 0.9}}) == 0.9
    assert bp.binary_p({}, {}) is None
