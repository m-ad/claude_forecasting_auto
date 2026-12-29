"""The bot's own machinery: API client, gate, usage meter, one-shot submit, sync.

Everything here runs against fakes -- no network, no token. The irreversible step
(a forecast POST on a one-shot question) gets the most cases: each guard is
tested by showing that the POST is never reached.
"""

from __future__ import annotations

import datetime as dt
import io
import json
import subprocess
import urllib.error

import _common
import ci_guard
import log_forecast
import metaculus_api as mapi
import pytest
import record_usage
import search_budget
import submit_metaculus as sm
import tournament_poll as tp
import tournament_sync as ts
import yaml

NOW = dt.datetime(2026, 10, 19, 15, 0, tzinfo=dt.UTC)


# ======================================================================= API
class _Resp:
    def __init__(self, body: object, status: int = 200):
        self._raw = json.dumps(body).encode()
        self.status = status

    def read(self) -> bytes:
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _http_error(code: int, body: str) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO(body.encode()))


@pytest.fixture
def wire(monkeypatch):
    """Script ``urlopen``: each call pops the next answer; records the requests."""
    monkeypatch.setenv("METACULUS_API_KEY", "tok-1234567890")
    monkeypatch.setattr(mapi.time, "sleep", lambda s: None)
    calls: list[object] = []
    answers: list[object] = []

    def fake(req, timeout=None):
        calls.append(req)
        ans = answers.pop(0)
        if isinstance(ans, Exception):
            raise ans
        return ans

    monkeypatch.setattr(mapi.urllib.request, "urlopen", fake)
    return calls, answers


def test_request_sends_the_token_and_an_unbanned_user_agent(wire):
    calls, answers = wire
    answers.append(_Resp({"ok": 1}))
    assert mapi.request("GET", "posts/1/") == (200, {"ok": 1})
    req = calls[0]
    assert req.get_header("Authorization") == "Token tok-1234567890"
    assert "Python-urllib" not in req.get_header("User-agent")


def test_a_5xx_is_retried_once_then_succeeds(wire):
    calls, answers = wire
    answers += [_http_error(502, "bad gateway"), _Resp({"ok": 1})]
    assert mapi.get_json("posts/1/") == {"ok": 1}
    assert len(calls) == 2


def test_a_400_is_raised_at_once_not_retried(wire):
    calls, answers = wire
    answers.append(_http_error(400, '{"continuous_cdf": "bad"}'))
    with pytest.raises(mapi.MetaculusError, match="400") as exc:
        mapi.request("POST", "questions/forecast/", body=[{}], stage="submit")
    assert not isinstance(exc.value, mapi.MetaculusAuthError)
    assert len(calls) == 1


def test_a_json_401_is_an_auth_error(wire):
    _calls, answers = wire
    answers.append(_http_error(401, '{"detail": "Invalid token."}'))
    with pytest.raises(mapi.MetaculusAuthError):
        mapi.whoami()


def test_a_cloudflare_page_is_not_mistaken_for_a_bad_token(wire):
    _calls, answers = wire
    answers.append(_http_error(403, "<html><title>Just a moment...</title>cloudflare</html>"))
    with pytest.raises(mapi.MetaculusError, match="Cloudflare") as exc:
        mapi.whoami()
    assert not isinstance(exc.value, mapi.MetaculusAuthError)


def test_429_waits_and_retries(wire):
    calls, answers = wire
    answers += [_http_error(429, "slow down"), _Resp({"ok": 1})]
    assert mapi.get_json("posts/1/") == {"ok": 1}
    assert len(calls) == 2


def test_no_token_is_an_auth_error_before_any_request(wire, monkeypatch):
    calls, _answers = wire
    for name in mapi.TOKEN_ENVS:
        monkeypatch.delenv(name, raising=False)
    with pytest.raises(mapi.MetaculusAuthError):
        mapi.whoami()
    assert calls == []


def test_errors_never_carry_the_token(wire):
    _calls, answers = wire
    answers.append(_http_error(400, "echo: Authorization: Token tok-1234567890"))
    with pytest.raises(mapi.MetaculusError) as exc:
        mapi.get_json("posts/1/")
    assert "tok-1234567890" not in str(exc.value)


def test_list_posts_follows_pagination(wire):
    calls, answers = wire
    answers += [
        _Resp({"results": [{"id": i} for i in range(2)], "next": "more"}),
        _Resp({"results": [{"id": 9}], "next": None}),
    ]
    assert [p["id"] for p in mapi.list_posts("minibench", page_size=2)] == [0, 1, 9]
    assert "offset=2" in calls[1].full_url and "tournaments=minibench" in calls[1].full_url


def test_forecast_body_carries_exactly_one_value_kind():
    (body,) = mapi.forecast_body(7, {"probability_yes": 0.2})
    assert body == {
        "question": 7,
        "source": "api",
        "probability_yes": 0.2,
        "probability_yes_per_category": None,
        "continuous_cdf": None,
    }


def test_live_values_ignores_a_withdrawn_forecast():
    assert mapi.live_values({"my_forecasts": {"latest": None}}) is None
    q = {"my_forecasts": {"latest": {"forecast_values": [0.8, 0.2], "end_time": 1}}}
    assert mapi.live_values(q) is None
    q["my_forecasts"]["latest"]["end_time"] = None
    assert mapi.live_values(q) == [0.8, 0.2]


# ====================================================================== gate
def test_budget_guard_stops_and_soft_lands():
    assert tp.budget_cap(6, None, 999.0) == (6, None)
    assert tp.budget_cap(6, 100.0, 100.0) == (0, "budget_exceeded")
    assert tp.budget_cap(6, 100.0, 85.0) == (2, "budget_soft_landing")
    assert tp.budget_cap(6, 100.0, 10.0) == (6, None)


def _post(pid, qtype="binary", closes="2026-10-19T17:00:00Z", group=False):
    post = {"id": pid, "title": f"Q{pid}", "status": "open", "scheduled_close_time": closes}
    if group:
        post["group_of_questions"] = {"questions": []}
    else:
        post["question"] = {
            "id": pid + 1000,
            "type": qtype,
            "status": "open",
            "scheduled_close_time": closes,
            "my_forecasts": {"latest": None},
        }
    return post


def test_gate_keeps_only_open_unforecast_questions_in_priority_order(monkeypatch):
    posts = {
        "minibench": [
            _post(1, closes="2026-10-19T17:30:00Z"),
            _post(2, closes="2026-10-19T16:30:00Z"),
            _post(3, group=True),
            _post(4, closes="2026-10-19T15:10:00Z"),  # 10 min left
            _post(5),  # already forecast on Metaculus
            _post(6),  # already submitted here
        ],
        "bot-testing-area": [_post(7, closes="2026-10-19T15:40:00Z")],
    }
    live = _post(5)
    live["question"]["my_forecasts"]["latest"] = {"forecast_values": [0.5, 0.5]}
    details = {p["id"]: p for ps in posts.values() for p in ps} | {5: live}
    monkeypatch.setattr(mapi, "list_posts", lambda slug, **k: posts[slug])
    monkeypatch.setattr(mapi, "get_post", lambda pid, stage="api": details[pid])
    monkeypatch.setattr(tp.time, "sleep", lambda s: None)
    monkeypatch.setattr(tp, "local_state", lambda: {6: {"submitted": "2026-10-19T14:00:00+00:00"}})
    tours = [{"slug": "minibench", "priority": 1}, {"slug": "bot-testing-area", "priority": 9}]
    found, skipped = tp.candidates(tours, NOW)
    assert [c["post_id"] for c in found] == [2, 1, 7], "priority, then soonest close"
    assert found[0]["question_id"] == 1002
    reasons = dict(skipped)
    assert "group" in reasons[3] and "< 20 min" in reasons[4]
    assert "already holds" in reasons[5] and "submitted" in reasons[6]


# ===================================================================== usage
RESULT = {
    "type": "result",
    "subtype": "success",
    "is_error": False,
    "duration_ms": 412000,
    "num_turns": 38,
    "total_cost_usd": 1.2345,
    "usage": {
        "input_tokens": 100,
        "output_tokens": 50,
        "cache_read_input_tokens": 9000,
        "cache_creation_input_tokens": 700,
        "server_tool_use": {"web_search_requests": 6},
    },
    "modelUsage": {"claude-opus-x": {"costUSD": 1.0}, "claude-sonnet-x": {"costUSD": 0.2345}},
    "permission_denials": [{"tool_name": "Bash"}],
}


@pytest.mark.parametrize(
    "text",
    [
        json.dumps(RESULT),
        json.dumps([{"type": "system"}, RESULT]),
        "\n".join([json.dumps({"type": "assistant"}), json.dumps(RESULT)]),
    ],
    ids=["object", "array", "jsonl"],
)
def test_usage_parses_every_output_shape(text):
    rec = record_usage.usage_record(
        record_usage.parse_result(text), job="j", run_id="1", slug="s", model="opus"
    )
    assert rec["cost_usd_equiv"] == 1.2345 and rec["num_turns"] == 38
    assert rec["tokens"] == {"input": 100, "output": 50, "cache_read": 9000, "cache_write": 700}
    assert rec["web_searches"] == 6 and rec["permission_denials"] == 1
    assert rec["by_model"]["claude-sonnet-x"] == 0.2345


def test_usage_counts_searches_per_model_and_names_denied_tools():
    # The CLI's WebSearch runs as its own model call: the count lands in modelUsage,
    # not in the top-level usage.server_tool_use.
    result = {
        **RESULT,
        "usage": {"input_tokens": 1},
        "modelUsage": {
            "claude-sonnet-x": {"costUSD": 0.2, "webSearchRequests": 0},
            "claude-haiku-x": {"costUSD": 0.02, "webSearchRequests": 4},
        },
        "permission_denials": [
            {"tool_name": "Bash", "tool_input": {"command": "cat questions/x/raw/q.json | head"}},
            {"tool_name": "Skill", "tool_input": {"skill": "tournament-forecast"}},
        ],
    }
    rec = record_usage.usage_record(result, job="j", run_id="1", slug="s", model="sonnet")
    assert rec["web_searches"] == 4
    assert rec["permission_denials"] == 2
    assert rec["denied"] == ["Bash:cat", "Skill"]


def test_usage_merges_the_turns_a_background_subagent_splits_a_session_into():
    # total_cost_usd, modelUsage and subagent_stats are the session's running totals;
    # usage, num_turns and permission_denials cover one turn only.
    stats = {"spawned": 3, "by_type": {"research-scout": 3}}
    turn1 = {
        **RESULT,
        "num_turns": 30,
        "total_cost_usd": 1.0,
        "permission_denials": [{"tool_name": "Bash", "tool_input": {"command": "cd x"}}],
        "modelUsage": {"claude-opus-x": {"costUSD": 1.0, "webSearchRequests": 5}},
        "subagent_stats": stats,
    }
    turn2 = {
        **RESULT,
        "num_turns": 8,
        "total_cost_usd": 1.5,
        "permission_denials": [],
        "modelUsage": {
            "claude-opus-x": {"costUSD": 1.3, "webSearchRequests": 7},
            "claude-sonnet-x": {"costUSD": 0.2, "webSearchRequests": 9},
        },
        "subagent_stats": stats,
    }
    text = "\n".join(json.dumps(x) for x in ({"type": "assistant"}, turn1, turn2))
    rec = record_usage.usage_record(
        record_usage.parse_result(text), job="j", run_id="1", slug="s", model="opus"
    )
    assert rec["cost_usd_equiv"] == 1.5 and rec["num_turns"] == 38
    assert rec["web_searches"] == 16
    assert rec["by_model"] == {"claude-opus-x": 1.3, "claude-sonnet-x": 0.2}
    assert rec["denied"] == ["Bash:cd"]
    assert rec["subagents"] == 3 and rec["subagent_types"] == {"research-scout": 3}
    assert rec["tokens"]["input"] == 200


def test_results_flushed_at_exit_with_the_same_total_are_counted_once():
    # CLI 2.1.358 (reproduced 2026-12-29): `claude -p` holds the results back until every
    # scout is done, then prints one per turn, each stamped with the final totals. Summing
    # them recorded a $2 session as $8.
    turns = [
        {**RESULT, "num_turns": n, "total_cost_usd": 2.05,
         "modelUsage": {"claude-opus-x": {
             "costUSD": 2.05, "webSearchRequests": 31, "outputTokens": 900}}}
        for n in (49, 1, 1, 1)
    ]
    rec = record_usage.usage_record(
        record_usage.parse_result("\n".join(map(json.dumps, turns))),
        job="j", run_id="1", slug="s", model="opus",
    )
    assert rec["cost_usd_equiv"] == 2.05 and rec["by_model"] == {"claude-opus-x": 2.05}
    assert rec["web_searches"] == 31 and rec["tokens_all"]["output"] == 900
    assert rec["num_turns"] == 52 and rec["tokens"]["output"] == 200


def test_a_final_result_with_zeroed_totals_keeps_the_last_real_ones():
    # A crash can end the stream with an error result whose totals are zero.
    crash = {**RESULT, "subtype": "error_during_execution", "is_error": True,
             "total_cost_usd": 0, "usage": {}, "modelUsage": {}, "num_turns": 1}
    rec = record_usage.usage_record(
        record_usage.parse_result("\n".join(map(json.dumps, (RESULT, crash)))),
        job="j", run_id="1", slug="s", model="opus",
    )
    assert rec["cost_usd_equiv"] == 1.2345 and len(rec["by_model"]) == 2
    assert rec["conclusion"] == "error"


def test_known_overcounts_are_corrected_when_the_usage_ledger_is_read(tmp_path):
    (run_id, slug), factor = next(iter(record_usage.OVERCOUNTED.items()))
    line = {"run_id": run_id, "slug": slug, "cost_usd_equiv": 2.0 * factor,
            "by_model": {"claude-opus-x": 2.0 * factor}, "web_searches": 30 * factor,
            "tokens_all": {"output": 500 * factor}, "tokens": {"output": 100}, "num_turns": 40}
    other = {**line, "run_id": "another run"}
    path = tmp_path / "usage.jsonl"
    before = json.dumps(line) + "\n" + json.dumps(other) + "\n"
    path.write_text(before, encoding="utf-8")
    fixed, untouched = record_usage.usage_records(path)
    assert fixed["cost_usd_equiv"] == 2.0 and fixed["by_model"] == {"claude-opus-x": 2.0}
    assert fixed["web_searches"] == 30 and fixed["tokens_all"] == {"output": 500}
    assert fixed["tokens"] == {"output": 100} and fixed["num_turns"] == 40, "per turn: right"
    assert untouched == other
    assert path.read_text(encoding="utf-8") == before, "the ledger itself is append-only"


def test_every_usage_correction_matches_one_ledger_line_and_its_independent_counts():
    raw = _common.ledger_records(record_usage.USAGE)
    keys = [(r.get("run_id"), r.get("slug")) for r in raw]
    corrections = {**record_usage.OVERCOUNTED, **record_usage.ESTIMATED}
    assert len(corrections) == len(record_usage.OVERCOUNTED) + len(record_usage.ESTIMATED)
    fixed = record_usage.usage_records()
    assert len(fixed) == len(raw)
    for key in corrections:
        assert keys.count(key) == 1, key
        old, new = raw[keys.index(key)], fixed[keys.index(key)]
        assert 0 < new["cost_usd_equiv"] < old["cost_usd_equiv"]
        assert sum(new["by_model"].values()) == pytest.approx(new["cost_usd_equiv"], abs=1e-3)
        # The search hook counted the tool calls itself (absent on the November line).
        if new.get("search_tool_calls"):
            assert new["web_searches"] == new["search_tool_calls"]


def test_usage_marks_subagents_unknown_when_the_cli_does_not_report_them():
    rec = record_usage.usage_record(RESULT, job="j", run_id="1", slug="s", model="opus")
    assert rec["subagents"] is None


def test_usage_records_the_search_budget_counts_next_to_billed_searches():
    budget = {"searches": 21, "fetches": 9, "denied": 2, "max_searches": 50,
              "max_per_scout": 8, "by_agent": {"a1": {"searches": 8, "fetches": 3}},
              "scouts_spawned": 2, "subagents_started": 2, "active_agents": {"a2": "scout"}}
    rec = record_usage.usage_record(RESULT, job="j", run_id="1", slug="s", model="opus",
                                    budget=budget)
    assert rec["search_tool_calls"] == 21 and rec["fetch_tool_calls"] == 9
    assert rec["search_calls_denied"] == 2 and rec["search_calls_by_agent"] == {"a1": 8}
    assert rec["search_cap"] == 50 and rec["search_cap_per_scout"] == 8
    assert rec["search_budget_file"] == "ok"
    assert rec["subagents_started"] == 2 and rec["subagents_running_at_exit"] == 1
    assert "2 / 2 / 1" in record_usage.summary_table(rec)
    assert rec["web_searches"] == 6, "billed searches stay a separate count"
    assert "21/50" in record_usage.summary_table(rec)
    # A killed session still spent its searches: the counts survive a missing result.
    killed = record_usage.usage_record(None, job="j", run_id="1", slug="s", model="m",
                                       exit_code=143, budget=budget)
    assert killed["search_tool_calls"] == 21


def test_usage_says_so_when_the_search_budget_hook_did_not_run():
    rec = record_usage.usage_record(RESULT, job="j", run_id="1", slug="s", model="opus")
    assert rec["search_budget_file"] == "missing"
    assert rec["search_tool_calls"] is None and rec["search_calls_by_agent"] is None
    assert "hook did not run" in record_usage.summary_table(rec)


def test_usage_tells_a_damaged_budget_file_from_a_hook_that_never_ran(tmp_path):
    path = tmp_path / "budget.json"
    path.write_text("")
    rec = record_usage.usage_record(RESULT, job="j", run_id="1", slug="s", model="opus",
                                    budget=search_budget.read_state(path))
    assert rec["search_budget_file"] == "unreadable"
    assert rec["search_tool_calls"] is None, "lost counts are unknown, not 0"
    table = record_usage.summary_table(rec)
    assert "unreadable" in table and "did not run" not in table


def test_a_killed_run_records_zero_cost_instead_of_failing():
    assert record_usage.parse_result("") is None
    rec = record_usage.usage_record(None, job="j", run_id="1", slug="s", model="m", exit_code=143)
    assert rec["parse_failed"] is True and rec["conclusion"] == "timeout"
    assert rec["cost_usd_equiv"] == 0.0


# Stream fixtures in the shape of the SDK's message types (sdk.d.ts of
# @anthropic-ai/claude-agent-sdk 0.3.319, read 2026-11-08): utilization is a fraction
# and resetsAt Unix seconds, as Claude Code 2.1.110 builds them from the API headers.
RESET_5H = 1762084800  # 2025-11-02T12:00:00Z
RESET_7D = 1762430400  # 2025-11-06T12:00:00Z
INIT = {"type": "system", "subtype": "init", "model": "claude-opus-x",
        "claude_code_version": "2.1.319", "agents": ["research-scout"]}


def _rate(status, window, utilization=None, resets=None, **extra):
    info = {"status": status, "rateLimitType": window, **extra}
    if utilization is not None:
        info["utilization"] = utilization
    if resets is not None:
        info["resetsAt"] = resets
    return {"type": "rate_limit_event", "rate_limit_info": info, "uuid": "u", "session_id": "s"}


def _stream(*events) -> str:
    return "\n".join(json.dumps(e) for e in events)


def _record(text: str, **kw) -> dict:
    stream = record_usage.parse_stream(text)
    return record_usage.usage_record(
        stream["result"], job="j", run_id="1", slug="s", model="opus", stream=stream, **kw
    )


REFUSED_TEXT = "Claude AI usage limit reached|1762084800"


def test_usage_follows_the_allowance_from_allowed_to_rejected():
    rec = _record(_stream(
        INIT,
        _rate("allowed", "five_hour", resets=RESET_5H),
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "ok"}]}},
        _rate("allowed_warning", "five_hour", 0.9, RESET_5H, surpassedThreshold=0.9),
        _rate("allowed_warning", "seven_day", 0.5, RESET_7D),
        _rate("allowed_warning", "five_hour", 0.97, RESET_5H),
        _rate("rejected", "five_hour", resets=RESET_5H, isUsingOverage=False),
        {"type": "assistant", "error": "rate_limit",
         "message": {"content": [{"type": "text", "text": REFUSED_TEXT}]}},
        {**RESULT, "num_turns": 5, "terminal_reason": "api_error"},
    ))
    assert rec["conclusion"] == "usage_limit", "a refusal outranks the result's subtype"
    assert (rec["model_resolved"], rec["claude_code_version"]) == ("claude-opus-x", "2.1.319")
    allowance = rec["allowance"]
    assert (allowance["events"], allowance["status"], allowance["rejected"]) == (
        5, "rejected", True
    )
    assert allowance["windows"] == {
        "five_hour": {"first": 90.0, "last": 97.0, "resets_at": "2025-11-02T12:00:00Z"},
        "seven_day": {"first": 50.0, "last": 50.0, "resets_at": "2025-11-06T12:00:00Z"},
    }
    assert (allowance["rejected_window"], allowance["rejected_until"]) == (
        "five_hour", "2025-11-02T12:00:00Z"
    )
    assert allowance["overage"] == {"enabled": None, "in_use": False}
    assert rec["delta_allowance"] == {"five_hour": 7.0, "seven_day": 0.0}
    assert len(rec["rate_limit_events_raw"]) == 5
    assert rec["rate_limit_events_raw"][1]["utilization"] == 0.9, "raw means verbatim"
    assert rec["terminal_reason"] == "api_error"
    assert rec["errors"] == [f"rate_limit: {REFUSED_TEXT}"]


def test_rejected_while_on_extra_usage_is_not_a_refusal():
    rec = _record(_stream(
        _rate("rejected", "five_hour", resets=RESET_5H, isUsingOverage=True,
              overageStatus="allowed"),
        RESULT,
    ))
    assert rec["conclusion"] == "success"
    assert rec["allowance"]["rejected"] is False
    assert rec["allowance"]["overage"] == {"enabled": True, "in_use": True}


def test_an_is_error_result_is_an_error_with_its_message():
    rec = _record(_stream(INIT, {**RESULT, "subtype": "error_during_execution",
                                 "is_error": True, "errors": ["API Error: 500 boom"]}))
    assert rec["conclusion"] == "error"
    assert rec["errors"] == ["API Error: 500 boom"]
    success_but_error = _record(_stream({**RESULT, "is_error": True, "result": "Bad things"}))
    assert success_but_error["conclusion"] == "error", "is_error outranks subtype: success"
    assert success_but_error["errors"] == ["Bad things"]


def test_a_refusal_that_is_one_result_line_is_an_error_the_gate_infers():
    # What the old recorder logged as a success: one turn, no cost, no model usage.
    one = {"type": "result", "subtype": "success", "is_error": True, "num_turns": 1,
           "total_cost_usd": 0, "duration_ms": 400, "usage": {}, "modelUsage": {},
           "result": REFUSED_TEXT}
    rec = _record(_stream(one))
    assert rec["conclusion"] == "error" and rec["by_model"] == {}
    assert "allowance" not in rec and "model_resolved" not in rec
    import allowance

    refused, _until, inferred = allowance.refusal(rec)
    assert (refused, inferred) == (False, False), "a new record says usage_limit itself"
    old = {k: v for k, v in rec.items() if k != "tokens_all"} | {"conclusion": "success"}
    assert allowance.refusal(old)[::2] == (True, True), "an old record is inferred"


def test_a_stream_without_rate_limit_events_records_no_allowance():
    rec = _record(_stream(INIT, RESULT))
    assert rec["conclusion"] == "success"
    assert "allowance" not in rec and "delta_allowance" not in rec
    assert rec["model_resolved"] == "claude-opus-x"
    assert "errors" not in rec and "terminal_reason" not in rec


def test_a_killed_run_keeps_the_allowance_it_saw():
    rec = _record(_stream(INIT, _rate("allowed_warning", "five_hour", 0.92, RESET_5H)),
                  exit_code=143)
    assert rec["parse_failed"] is True and rec["conclusion"] == "timeout"
    assert rec["allowance"]["windows"]["five_hour"]["last"] == 92.0


def test_tokens_all_sums_every_agent_while_tokens_stays_the_main_agent():
    result = {**RESULT, "modelUsage": {
        "claude-opus-x": {"costUSD": 1.0, "inputTokens": 10, "outputTokens": 5,
                          "cacheReadInputTokens": 100, "cacheCreationInputTokens": 7},
        "claude-sonnet-x": {"costUSD": 0.2, "inputTokens": 3, "outputTokens": 2,
                            "cacheReadInputTokens": 50, "cacheCreationInputTokens": 1},
    }}
    rec = _record(_stream(result))
    assert rec["tokens"]["input"] == 100, "usage: the main agent"
    assert rec["tokens_all"] == {"input": 13, "output": 7, "cache_read": 150, "cache_write": 8}


def test_errors_are_cut_and_carry_no_secret(monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_OAUTH_TOKEN", "oauth-secret-123456")
    text = ("401 for Bearer abc.def and sk-ant-oat01-XYZ_123 and oauth-secret-123456 "
            + "x" * 300)
    rec = _record(_stream({**RESULT, "is_error": True, "result": text}))
    (err,) = rec["errors"]
    assert len(err) <= 200
    for leaked in ("abc.def", "sk-ant", "XYZ_123", "oauth-secret"):
        assert leaked not in err


@pytest.mark.parametrize(
    ("raw", "pct"), [(0.9, 90.0), (1, 100.0), (90, 90.0), (0, 0.0), (None, None),
                     (-1, None), (True, None), ("90", None), (float("nan"), None)],
)
def test_utilization_up_to_one_is_a_fraction(raw, pct):
    assert record_usage.utilization_pct(raw) == pct


@pytest.mark.parametrize(
    "raw",
    [RESET_5H, RESET_5H * 1000, "2025-11-02T12:00:00Z", "2025-11-02T12:00:00+00:00",
     "2025-11-02T12:00:00"],
    ids=["unix-seconds", "unix-ms", "iso-z", "iso-offset", "iso-naive"],
)
def test_reset_times_parse_in_every_shape(raw):
    assert record_usage.parse_instant(raw) == dt.datetime(2025, 11, 2, 12, tzinfo=dt.UTC)


@pytest.mark.parametrize("raw", [None, "", "soon", [], True, float("nan"), 1e300])
def test_unparseable_reset_times_are_unknown(raw):
    assert record_usage.parse_instant(raw) is None


# --------------------------------------------------------- config snapshot
SECRETS = {
    "CLAUDE_CODE_OAUTH_TOKEN": "sk-ant-oat01-secret",
    "METACULUS_API_KEY": "mc-secret-key",
    "GITHUB_TOKEN": "ghs_secret",
    "ANTHROPIC_API_KEY": "sk-ant-api03-secret",
}
SWEEP_ENV = {
    "MODEL": "opus", "EFFORT": "high", "MAX_USD": "15", "MINUTES": "25",
    "MAX_PARALLEL": "3", "MAX_QUESTIONS_PER_RUN": "6", "WEEKLY_BUDGET_USD_EQUIV": "",
    "CLAUDE_CODE_VERSION": "latest", "MODE": "lean", "GITHUB_EVENT_NAME": "schedule",
    "GITHUB_RUN_ATTEMPT": "2", "GITHUB_SHA": "164a625e7e9a2462c3170404e6fcb1fd66f48cff",
    "DRY_RUN": "false", "MAX_WEB_SEARCHES": "10", "RESEARCH_MIN_SEARCHES": "6",
}


def test_the_config_snapshot_is_the_allowlist_and_nothing_else(monkeypatch):
    for name, value in {**SECRETS, **SWEEP_ENV}.items():
        monkeypatch.setenv(name, value)
    config = record_usage.config_snapshot()
    assert tuple(config) == record_usage.CONFIG_KEYS
    assert config == {
        "model": "opus", "effort": "high", "max_usd": 15.0, "minutes": 25,
        "max_parallel": 3, "max_questions_per_run": 6, "weekly_budget_usd_equiv": None,
        "claude_code_version_requested": "latest", "mode": "lean", "event": "schedule",
        "run_attempt": 2, "sha": "164a625", "dry_run": False,
        "scout_model": "sonnet", "min_searches": 6, "max_web_searches": 10,
    }
    text = json.dumps(config)
    for bad in ("TOKEN", "KEY", "SECRET", "sk-ant", *SECRETS.values()):
        assert bad.lower() not in text.lower(), f"config leaks {bad!r}"


def test_the_config_snapshot_reports_the_defaults_when_unset(monkeypatch):
    for name in (*record_usage.CONFIG_ENV.values(), "MAX_WEB_SEARCHES",
                 "RESEARCH_MIN_SEARCHES"):
        monkeypatch.delenv(name, raising=False)
    config = record_usage.config_snapshot()
    assert set(config) == set(record_usage.CONFIG_KEYS)
    assert config["min_searches"] == log_forecast.MIN_SEARCHES
    assert config["max_web_searches"] == search_budget.DEFAULT_MAX_SEARCHES
    assert config["dry_run"] is False and config["model"] is None


def test_the_sweep_sets_every_config_variable_for_the_record_step():
    from conftest import REPO

    wf = yaml.safe_load((REPO / ".github" / "workflows" / "tournament-sweep.yml").read_text())
    job = wf["jobs"]["forecast"]
    step = next(s for s in job["steps"] if s.get("name") == "Record token usage")
    seen = {**job["env"], **step["env"]}
    github_sets = {"GITHUB_EVENT_NAME", "GITHUB_RUN_ATTEMPT", "GITHUB_SHA"}
    missing = set(record_usage.CONFIG_ENV.values()) - set(seen) - github_sets
    assert not missing, f"the record step does not see {sorted(missing)}"
    assert "--config" in step["run"]
    for name in seen:
        assert not any(bad in name for bad in ("TOKEN", "SECRET")) and name != "METACULUS_API_KEY"


def test_weekly_spend_counts_only_the_trailing_week(tmp_path):
    path = tmp_path / "usage.jsonl"
    for days, cost in ((1, 2.0), (6, 3.0), (8, 100.0)):
        ts_ = (NOW - dt.timedelta(days=days)).isoformat()
        record_usage.append({"ts": ts_, "cost_usd_equiv": cost, "slug": f"s{days}"}, path)
    assert record_usage.weekly_spend(NOW, path) == 5.0


# ============================================================ one-shot submit
SUMMARY = (
    "**Question**: [Will X?](https://www.metaculus.com/questions/46044/)\n"
    "**Date**: 2026-10-19\n"
    "**Forecast**: Median 12.0%, IQR [8.0%, 18.0%]\n"
    "**Thesis**: Base rate of 10% for similar announcements, nudged up by the "
    "scheduled vote; most sensitive to the vote date.\n"
)


@pytest.fixture
def bot_repo(tmp_path, monkeypatch):
    """A one-question repo with a logged v1 and a fake Metaculus behind it."""
    questions = tmp_path / "questions"
    slug = "2026-10-19-mc46044-will-x"
    (questions / slug / "raw").mkdir(parents=True)
    monkeypatch.setattr(_common, "QUESTIONS", questions)
    monkeypatch.setattr(sm, "QUESTIONS", questions)
    monkeypatch.setattr(ts, "QUESTIONS", questions)
    ledger = tmp_path / "forecasts.jsonl"
    monkeypatch.setattr(log_forecast, "LEDGER", ledger)
    monkeypatch.setattr(sm.time, "sleep", lambda s: None)
    meta = {
        "slug": slug,
        "title": "Will X?",
        "source": "metaculus",
        "url": "https://www.metaculus.com/questions/46044/",
        "post_id": 46044,
        "question_id": 46283,
        "type": "binary",
        "status": "open",
        "tournament": {
            "slug": "minibench",
            "mode": "one_shot",
            "registered": "2026-10-19",
            "opened": "2026-10-19T14:00:00Z",
            "closes": "2026-10-19T17:00:00Z",
            "submitted": None,
            "submitted_forecast": None,
            "comment_posted": False,
            "official_score": None,
            "missed_window": False,
        },
        "current": {"version": 1, "median": 0.12, "iqr": [0.08, 0.18]},
        "next_review": None,
        "resolution": {"outcome": None, "date": None, "source": None},
    }
    _common.save_meta(slug, meta)
    (questions / slug / "forecast.md").write_text(
        "# Will X?\n\n| | |\n|---|---|\n| **Status** | open |\n"
        "| **Current forecast** | Median 12.0%, IQR [8.0%, 18.0%] (v1, 2026-10-19) |\n\n"
        "---\n\n## v1 — Initial forecast — 2026-10-19\n\n### What resolves YES\n\nX.\n\n"
        "<!-- note to self -->\n\n" + SUMMARY,
        encoding="utf-8",
    )
    rec = {
        "event": "forecast", "slug": slug, "version": 1, "source": "metaculus",
        "post_id": 46044, "type": "binary", "median": 0.12, "iqr": [0.08, 0.18],
    }
    ledger.write_text(json.dumps(rec) + "\n", encoding="utf-8")
    post = _post(46044)
    post["question"]["id"] = 46283
    sent: dict[str, list] = {"forecast": [], "comment": []}
    monkeypatch.setattr(mapi, "get_post", lambda pid, stage="api": post)

    def submit(qid, values):
        sent["forecast"].append((qid, values))
        return 201

    def comment(pid, text, private=True):
        sent["comment"].append((pid, text, private))
        return 201

    monkeypatch.setattr(mapi, "submit_forecast", submit)
    monkeypatch.setattr(mapi, "post_comment", comment)
    return {"slug": slug, "rec": rec, "post": post, "sent": sent, "ledger": ledger}


def _ledger(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_one_shot_submits_forecast_then_private_comment_and_records_both(bot_repo):
    b = bot_repo
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=False) == "submitted"
    assert b["sent"]["forecast"] == [(46283, {"probability_yes": 0.12})]
    (pid, text, private) = b["sent"]["comment"][0]
    assert pid == 46044 and private is True
    assert "### What resolves YES" in text and "**Thesis**:" in text
    assert "note to self" not in text, "HTML comments are not part of the rationale"
    sub = _ledger(b["ledger"])[-1]
    assert sub["event"] == "submission" and sub["api_status"] == 201
    meta = _common.load_meta(b["slug"])
    assert meta["tournament"]["submitted"] == sub["ts"]
    assert meta["tournament"]["comment_posted"] is True


def test_a_second_run_is_refused_without_reaching_the_api(bot_repo):
    b = bot_repo
    sm.submit_one_shot(b["slug"], b["rec"], dry_run=False)
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=False) == "already submitted"
    assert len(b["sent"]["forecast"]) == 1


def test_a_live_remote_forecast_blocks_resubmission_even_without_a_local_record(bot_repo):
    b = bot_repo
    b["post"]["question"]["my_forecasts"]["latest"] = {"forecast_values": [0.9, 0.1]}
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=False) == "already live"
    assert b["sent"]["forecast"] == []


def test_a_closed_window_is_recorded_as_missed_not_raised(bot_repo):
    b = bot_repo
    b["post"]["status"] = "closed"
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=False) == "missed window"
    meta = _common.load_meta(b["slug"])
    assert meta["tournament"]["missed_window"] is True and meta["status"] == "dropped"
    assert "| **Status** | dropped |" in (_common.QUESTIONS / b["slug"] / "forecast.md").read_text(
        encoding="utf-8"
    )
    assert b["sent"]["forecast"] == []


def test_a_failed_comment_keeps_the_forecast_and_flags_the_retry(bot_repo, monkeypatch):
    b = bot_repo

    def broken(pid, text, private=True):
        raise mapi.MetaculusError("comment", 500, "boom")

    monkeypatch.setattr(mapi, "post_comment", broken)
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=False) == "submitted-no-comment"
    assert _common.load_meta(b["slug"])["tournament"]["comment_posted"] is False
    assert _ledger(b["ledger"])[-1]["comment_posted"] is False


def test_dry_run_builds_everything_and_sends_nothing(bot_repo):
    b = bot_repo
    assert sm.submit_one_shot(b["slug"], b["rec"], dry_run=True) == "would submit"
    assert b["sent"] == {"forecast": [], "comment": []}
    assert len(_ledger(b["ledger"])) == 1


def test_no_logged_forecast_means_nothing_to_submit(bot_repo):
    b = bot_repo
    assert sm.submit_one_shot(b["slug"], None, dry_run=False) == "no forecast"
    assert b["sent"]["forecast"] == []


def test_comment_is_cut_in_the_middle_never_at_the_summary(bot_repo, monkeypatch):
    b = bot_repo
    path = _common.QUESTIONS / b["slug"] / "forecast.md"
    path.write_text(path.read_text(encoding="utf-8").replace("X.\n", "x" * 20000 + "\n"))
    monkeypatch.setattr(sm, "MAX_COMMENT_CHARS", 2000)
    text = sm.comment_text(b["slug"])
    assert len(text) <= 2000 and "[... truncated ...]" in text
    assert text.endswith(SUMMARY.strip())


def test_an_unfilled_summary_is_not_submitted(bot_repo):
    b = bot_repo
    path = _common.QUESTIONS / b["slug"] / "forecast.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text[: text.index("**Thesis**:")] + "**Thesis**: \n", encoding="utf-8")
    with pytest.raises(sm.SubmitError, match="summary block"):
        sm.comment_text(b["slug"])


# ====================================================================== sync
def test_sync_closes_out_a_missed_window(bot_repo):
    b = bot_repo
    b["post"]["status"] = "closed"
    meta = _common.load_meta(b["slug"])
    assert ts.sync_one(b["slug"], meta, dry_run=False) == "missed window -> dropped"
    assert _common.load_meta(b["slug"])["status"] == "dropped"


def test_sync_retries_a_missing_comment_and_records_it(bot_repo, monkeypatch):
    b = bot_repo

    def broken(pid, text, private=True):
        raise mapi.MetaculusError("comment", 500, "boom")

    monkeypatch.setattr(mapi, "post_comment", broken)
    sm.submit_one_shot(b["slug"], b["rec"], dry_run=False)
    monkeypatch.setattr(mapi, "post_comment", lambda pid, text, private=True: 201)
    meta = _common.load_meta(b["slug"])
    assert "comment posted" in ts.sync_one(b["slug"], meta, dry_run=False)
    assert _ledger(b["ledger"])[-1]["event"] == "comment"
    assert _common.load_meta(b["slug"])["tournament"]["comment_posted"] is True


def test_sync_records_a_resolution_with_the_official_score(bot_repo):
    b = bot_repo
    sm.submit_one_shot(b["slug"], b["rec"], dry_run=False)
    q = b["post"]["question"]
    b["post"]["status"] = q["status"] = "resolved"
    q["resolution"] = "no"
    q["my_forecasts"]["score_data"] = {"spot_peer_score": 4.2}
    meta = _common.load_meta(b["slug"])
    assert "resolved no" in ts.sync_one(b["slug"], meta, dry_run=False)
    meta = _common.load_meta(b["slug"])
    assert meta["status"] == "resolved" and meta["resolution"]["outcome"] == 0.0
    assert meta["tournament"]["official_score"] == 4.2
    text = (_common.QUESTIONS / b["slug"] / "forecast.md").read_text(encoding="utf-8")
    assert "## Resolution" in text and "+4.20" in text and "| **Status** | resolved |" in text


def test_sync_drops_an_annulled_question(bot_repo):
    b = bot_repo
    sm.submit_one_shot(b["slug"], b["rec"], dry_run=False)
    q = b["post"]["question"]
    b["post"]["status"] = q["status"] = "resolved"
    q["resolution"] = "annulled"
    ts.sync_one(b["slug"], _common.load_meta(b["slug"]), dry_run=False)
    assert _common.load_meta(b["slug"])["status"] == "dropped"


def test_ci_settings_keep_the_model_away_from_submission_and_secrets():
    from conftest import REPO

    settings = json.loads((REPO / ".claude" / "settings.ci.json").read_text("utf-8"))
    deny = settings["permissions"]["deny"]
    for rule in (
        "Bash(uv run scripts/submit_metaculus.py:*)",
        "Bash(git:*)",
        "Read(.git/**)",
        "Read(//proc/**)",
        "Edit(ledger/**)",
    ):
        assert rule in deny, f"settings.ci.json must deny {rule}"
    # `cd` was denied in 22 of 27 sessions despite the skill forbidding it, a wasted
    # turn each; `uv run python` already allows anything `cd` could enable.
    assert "Bash(cd:*)" in settings["permissions"]["allow"]
    workflow = yaml.safe_load(
        (REPO / ".github" / "workflows" / "tournament-sweep.yml").read_text("utf-8")
    )
    steps = workflow["jobs"]["forecast"]["steps"]
    claude = next(s for s in steps if s.get("id") == "claude")
    assert "METACULUS_API_KEY" not in claude.get("env", {}), (
        "the forecaster session must not hold the Metaculus token"
    )
    checkout = steps[0]
    assert checkout["with"]["persist-credentials"] is False
    names = [s.get("id") for s in steps]
    assert names.index("claude") < names.index("guard") < names.index("submit"), (
        "the guard must run between the session and the steps that hold secrets"
    )
    for step in steps[names.index("guard") + 1 :]:
        if "METACULUS_API_KEY" in step.get("env", {}) or "GITHUB_TOKEN" in step.get(
            "env", {}
        ):
            assert "steps.guard.outcome == 'success'" in step["if"], step["name"]


# ================================================================ CI guard


@pytest.fixture
def session_repo(tmp_path):
    """A committed repo, then a session that wrote both where it may and may not."""

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    slug = "2026-10-19-mc46044-will-x"
    files = {
        "scripts/submit_metaculus.py": "SAFE = True\n",
        "pyproject.toml": "[project]\n",
        f"questions/{slug}/meta.yaml": "current: {}\n",
        "questions/other/meta.yaml": "x: 1\n",
        "ledger/forecasts.jsonl": '{"event": "forecast", "slug": "old"}\n',
    }
    for rel, text in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    git("init", "-q")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "seed")
    return tmp_path, slug


def test_guard_keeps_the_question_folder_and_undoes_everything_else(session_repo):
    repo, slug = session_repo
    (repo / "scripts/submit_metaculus.py").write_text("SAFE = False\n", encoding="utf-8")
    (repo / "pyproject.toml").unlink()
    (repo / "questions/other/meta.yaml").write_text("x: 2\n", encoding="utf-8")
    (repo / "planted.py").write_text("evil\n", encoding="utf-8")
    (repo / f"questions/{slug}/model.py").write_text("import numpy\n", encoding="utf-8")
    (repo / f"questions/{slug}/meta.yaml").write_text("current: {version: 1}\n")
    actions = ci_guard.guard(slug, repo)
    assert (repo / "scripts/submit_metaculus.py").read_text() == "SAFE = True\n"
    assert (repo / "pyproject.toml").exists()
    assert (repo / "questions/other/meta.yaml").read_text() == "x: 1\n"
    assert not (repo / "planted.py").exists()
    assert (repo / f"questions/{slug}/model.py").exists(), "the session's own model stays"
    assert "version: 1" in (repo / f"questions/{slug}/meta.yaml").read_text()
    assert len(actions) == 4


def test_guard_keeps_only_this_slugs_new_forecast_lines(session_repo):
    repo, slug = session_repo
    ledger = repo / "ledger/forecasts.jsonl"
    good = json.dumps({"event": "forecast", "slug": slug, "version": 1})
    fake_sub = json.dumps({"event": "submission", "slug": slug})
    other = json.dumps({"event": "forecast", "slug": "someone-else"})
    ledger.write_text(ledger.read_text() + f"{good}\n{fake_sub}\n{other}\njunk\n")
    actions = ci_guard.guard(slug, repo)
    lines = ledger.read_text().splitlines()
    assert lines == ['{"event": "forecast", "slug": "old"}', good]
    assert any("dropped 3" in a for a in actions)


def test_guard_restores_a_rewritten_ledger_prefix(session_repo):
    repo, slug = session_repo
    good = json.dumps({"event": "forecast", "slug": slug, "version": 1})
    (repo / "ledger/forecasts.jsonl").write_text(good + "\n", encoding="utf-8")
    ci_guard.guard(slug, repo)
    assert (repo / "ledger/forecasts.jsonl").read_text().splitlines() == [
        '{"event": "forecast", "slug": "old"}',
        good,
    ]


def test_guard_changes_nothing_after_a_clean_session(session_repo):
    repo, slug = session_repo
    good = json.dumps({"event": "forecast", "slug": slug, "version": 1})
    ledger = repo / "ledger/forecasts.jsonl"
    ledger.write_text(ledger.read_text() + good + "\n", encoding="utf-8")
    assert ci_guard.guard(slug, repo) == []


@pytest.mark.parametrize("bad", ["", "../x", ".hidden", "a/b"])
def test_guard_refuses_a_slug_that_could_escape_questions(session_repo, bad):
    repo, _slug = session_repo
    with pytest.raises(ValueError):
        ci_guard.guard(bad, repo)


def test_every_workflow_secret_and_variable_is_documented():
    """docs/configuration.md is the one list of what the bot reads; keep it complete."""
    import re

    from conftest import REPO

    doc = (REPO / "docs" / "configuration.md").read_text("utf-8")
    used = set()
    for wf in (REPO / ".github" / "workflows").glob("*.yml"):
        used |= set(re.findall(r"\b(?:secrets|vars)\.([A-Z][A-Z0-9_]*)", wf.read_text("utf-8")))
    missing = sorted(name for name in used if f"`{name}`" not in doc)
    assert not missing, f"docs/configuration.md does not document {missing}"


# ================================================================ lean mode
def _gh_eval(expr: str, ctx: dict[str, str]) -> str | bool:
    """Evaluate the slice of GitHub expression syntax the sweep's lean mapping uses.

    Names, ``'strings'``, ``==`` (case-insensitive, as GitHub compares strings), ``&&``,
    ``||`` and parentheses, with GitHub's semantics: ``a && b`` is ``b`` when ``a`` is
    truthy, else ``a``; ``a || b`` is ``a`` when truthy, else ``b``; ``''`` is falsy.
    An unknown name is ``''``, as an unset repository variable is.
    """
    import re

    body = expr.strip()
    assert body.startswith("${{") and body.endswith("}}"), expr
    tokens = re.findall(r"'[^']*'|==|&&|\|\||\(|\)|[A-Za-z_][\w.\-]*", body[3:-2])
    pos = 0

    def take() -> str:
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def peek() -> str | None:
        return tokens[pos] if pos < len(tokens) else None

    def atom() -> str | bool:
        tok = take()
        if tok == "(":
            value = either()
            assert take() == ")"
            return value
        return tok[1:-1] if tok.startswith("'") else ctx.get(tok, "")

    def equal() -> str | bool:
        value = atom()
        while peek() == "==":
            take()
            value = str(value).lower() == str(atom()).lower()
        return value

    def both() -> str | bool:
        value = equal()
        while peek() == "&&":
            take()
            right = equal()
            value = right if value else value
        return value

    def either() -> str | bool:
        value = both()
        while peek() == "||":
            take()
            right = both()
            value = value if value else right
        return value

    out = either()
    assert pos == len(tokens), f"unparsed: {tokens[pos:]}"
    return out


def _sweep() -> dict:
    from conftest import REPO

    return yaml.safe_load((REPO / ".github" / "workflows" / "tournament-sweep.yml").read_text())


@pytest.mark.parametrize("mode", ["lean", "deep"])
def test_lean_mode_maps_to_its_flags_and_env(mode, tmp_path):
    """The gate's ``mode`` changes only flags and env (issue #21), each checked here."""
    wf = _sweep()
    job = wf["jobs"]["forecast"]
    steps = job["steps"]
    claude = next(s for s in steps if s.get("id") == "claude")
    session_env = {**job["env"], **claude["env"]}  # what the session process sees
    ctx = {"matrix.q.mode": mode, "vars.MODEL_FORECAST": "opus", "vars.MODEL_LEAN": "sonnet"}
    env = {k: _gh_eval(v, ctx) for k, v in session_env.items()
           if k in ("EFFORT", "MAX_WEB_SEARCHES", "RESEARCH_MIN_SEARCHES")}
    lean = mode == "lean"
    assert env == {
        "EFFORT": "medium" if lean else "high",
        "MAX_WEB_SEARCHES": "10" if lean else "",  # deep: the raw variable, unset here
        "RESEARCH_MIN_SEARCHES": "6" if lean else "",
    }
    assert _gh_eval(job["env"]["MODE"], ctx) == mode
    assert _gh_eval(job["env"]["MODEL"], ctx) == ("sonnet" if lean else "opus")
    assert _gh_eval(job["env"]["MODEL"], {**ctx, "vars.MODEL_LEAN": ""}) == "opus"
    assert _gh_eval(job["env"]["MODE"], {}) == "deep", "an entry without a mode runs deep"
    assert _gh_eval(session_env["EFFORT"], {**ctx, "vars.EFFORT_FORECAST": "max"}) == (
        "medium" if lean else "max"
    )

    # Run the step's own script against a fake `claude` that records its arguments.
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    argv_file = tmp_path / "argv"
    fake = bin_dir / "claude"
    fake.write_text(f"#!/bin/sh\nfor a in \"$@\"; do printf '%s\\n' \"$a\"; done > {argv_file}\n")
    fake.chmod(0o755)
    import os

    run_env = {
        "PATH": f"{bin_dir}:{os.environ['PATH']}",
        "MODE": mode, "SLUG": "2026-11-08-mc1-x", "MODEL": "opus", "EFFORT": env["EFFORT"],
        "MAX_USD": "15", "MINUTES": "25",
        "RUNNER_TEMP": str(tmp_path), "GITHUB_OUTPUT": str(tmp_path / "out"),
    }
    subprocess.run(["bash", "-e", "-c", claude["run"]], env=run_env, check=True)
    argv = argv_file.read_text().splitlines()
    assert argv[0] == "-p"
    sentence = "Research mode: lean — follow SKILL.md § Lean mode."
    assert argv[1].endswith(sentence) == lean
    assert argv[argv.index("--effort") + 1] == env["EFFORT"]
    if lean:
        i = argv.index("--disallowedTools")
        assert argv[i + 1 : i + 3] == ["Agent", "Task"], "no scout can be spawned"
        assert argv[i + 3] == "--max-budget-usd", "the variadic flag ends at the next option"
    else:
        assert "--disallowedTools" not in argv
    usage = next(s for s in steps if s.get("name") == "Record token usage")
    assert "--config" in usage["run"], "the usage record carries the run configuration"


def test_the_gate_reads_the_allowance_variables_raw_and_reports_each_exhaustion_once():
    wf = _sweep()
    poll = next(s for s in wf["jobs"]["gate"]["steps"] if s.get("id") == "poll")
    for var in ("FORECAST_MODE", "ALLOWANCE_5H_USD_EQUIV", "ALLOWANCE_7D_USD_EQUIV",
                "ALLOWANCE_STOP_5H", "ALLOWANCE_STOP_7D", "LEAN_AT_5H", "LEAN_AT_7D"):
        # raw, so the defaults live only in scripts/allowance.py
        assert poll["env"][var] == f"${{{{ vars.{var} }}}}", var
    assert poll["env"]["IN_MODE"] == "${{ inputs.mode }}"
    assert "^(auto|deep|lean)$" in poll["run"] and '--mode "$IN_MODE"' in poll["run"]
    outputs = wf["jobs"]["gate"]["outputs"]
    assert outputs["mode"] == "${{ steps.poll.outputs.mode }}"
    assert outputs["exhausted_until"] == "${{ steps.poll.outputs.exhausted_until }}"
    report = wf["jobs"]["report-exhaustion"]
    assert report["needs"] == "gate"
    assert report["if"] == "needs.gate.outputs.exhausted_until != ''"
    script = report["steps"][0]["run"]
    assert 'marker="<!-- allowance-exhausted ${UNTIL} -->"' in script
    assert 'grep -qF "$marker"' in script, "a reset already reported is not reported again"
    triggers = wf[True]  # YAML 1.1 reads the key `on` as the boolean true
    assert triggers["workflow_dispatch"]["inputs"]["mode"]["default"] == ""
