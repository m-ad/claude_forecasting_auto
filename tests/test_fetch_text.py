"""Tests for ``scripts/fetch_text.py``: the page's own text, exactly, and never committed.

Everything runs offline; the HTTP cases talk to a server on localhost.
"""

from __future__ import annotations

import json
import subprocess
import sys
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, HTTPServer

import fetch_text
import pytest
import yaml
from conftest import REPO

URL = "https://example.org/stats/cpi.html"

TABLE_PAGE = """<!doctype html><html><head><title>Consumer  prices</title>
<style>td {color: red}</style><script>var tracking = 1;</script></head><body>
<nav><a href="/">Home</a></nav>
<h1>Consumer prices</h1><p>Released 2026-12-18. See <a href="../next.html">next release</a>.</p>
<table>
<thead>
<tr><th rowspan="2">Item</th><th colspan="2">Monthly change</th><th rowspan="2">12 months</th></tr>
<tr><th>Oct</th><th>Nov</th></tr>
</thead>
<tbody>
<tr><td rowspan="2">Energy</td><td>0.7</td><td>-4.6</td><td>13.9</td></tr>
<tr><td>0.8</td><td>-8.1</td><td>23.8<sup>1</sup></td></tr>
<tr><td>Food | drink</td><td><span style="display: none">0005</span>0.5</td><td>0.5</td><td>3.4</td></tr>
</tbody></table></body></html>"""

JS_PAGE = """<!doctype html><html><head><title>Dashboard</title></head><body>
<noscript>You need to enable JavaScript to run this app.</noscript>
<div id="root"></div><script src="/main.js"></script></body></html>"""


def _html(body: str, links: bool = False) -> str:
    return fetch_text.to_text(body.encode(), "text/html", "utf-8", URL, links)[1]


def _rows(text: str) -> list[list[str]]:
    lines = [line for line in text.splitlines() if line.startswith("|")]
    return [[c.strip() for c in line.strip("|").split(" |")] for line in lines]


# ------------------------------------------------------------------------- HTML
def test_a_table_keeps_every_figure_in_its_own_column():
    # Markdown has no spans: unhandled, each row under "Energy" shifts one column left.
    assert _rows(_html(TABLE_PAGE)) == [
        ["Item", "Monthly change", "Monthly change", "12 months"],
        ["---", "---", "---", "---"],
        ["Item", "Oct", "Nov", "12 months"],
        ["Energy", "0.7", "-4.6", "13.9"],
        ["Energy", "0.8", "-8.1", "23.8^1^"],
        ["Food \\| drink", "0.5", "0.5", "3.4"],
    ]


def test_scripts_styles_and_navigation_are_dropped_and_the_title_kept():
    title, text = fetch_text.to_text(TABLE_PAGE.encode(), "text/html", None, URL)
    assert title == "Consumer prices"
    assert "# Consumer prices" in text and "Released 2026-12-18" in text
    for noise in ("tracking", "color", "Home", "next.html"):
        assert noise not in text


def test_links_are_kept_on_request_and_made_absolute():
    assert "[next release](https://example.org/next.html)" in _html(TABLE_PAGE, links=True)


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        # rowspan=0: to the end of the section
        (
            "<tr><td rowspan=0>a<td>1<tr><td>2<tr><td>3",
            [["a", "1"], ["a", "2"], ["a", "3"]],
        ),
        # a short row under a span further right keeps the gap open
        (
            "<tr><td>1<td>2<td rowspan=2>z<tr><td>3<tr><td>4<td>5<td>6",
            [["1", "2", "z"], ["3", "", "z"], ["4", "5", "6"]],
        ),
        # a span never leaks out of its section
        (
            "<tbody><tr><td rowspan=9>a<td>1<tbody><tr><td>b<td>2",
            [["a", "1"], ["b", "2"]],
        ),
        ("<tr><td rowspan=x colspan=''>a</td><td>1</td></tr>", [["a", "1"]]),
    ],
    ids=["zero", "short-row", "sections", "malformed"],
)
def test_span_edge_cases(rows, expected):
    # Closing tags left out, as older statistics pages do.
    # The bare table has no header, so markdownify puts an empty one on top.
    assert _rows(_html(f"<html><body><table>{rows}</table></body></html>"))[2:] == expected


def test_a_layout_table_does_not_garble_the_data_table_inside_it():
    text = _html(
        "<html><body><table><tr><td>menu</td><td><table><tr><th>Year</th><th>MT</th></tr>"
        "<tr><td>2026</td><td>319,900</td></tr></table></td></tr></table></body></html>"
    )
    assert "| 2026 | 319,900 |" in text.splitlines()
    assert "menu" in text


def test_no_break_spaces_in_figures_become_greppable():
    assert "319 900" in _html("<html><body><p>319\u00a0900 t</p></body></html>")


def test_a_javascript_only_page_says_so_and_what_to_do():
    with pytest.raises(RuntimeError, match="needs JavaScript.*WebFetch"):
        _html(JS_PAGE)


def test_a_short_page_without_scripts_is_a_page():
    assert _html("<html><body>Level: 3</body></html>") == "Level: 3"


# ------------------------------------------------------------------ other bodies
def test_json_is_reindented_with_its_digits_untouched():
    body = b'{"value":1.10,"n":12345678901234567890,"name":"\xe6\xa1\x9c","x":[0.30]}'
    _, text = fetch_text.to_text(body, "application/json", None, URL)
    assert text.splitlines()[1:4] == [
        ' "value": 1.10,', ' "n": 12345678901234567890,', ' "name": "桜",'
    ]
    assert "0.30" in text


def test_csv_and_declared_charsets_are_read_as_they_are():
    body = "date,値\n2026-12-01,3.10\n".encode("shift_jis")
    _, text = fetch_text.to_text(body, "text/csv", "shift_jis", URL)
    assert text == "date,値\n2026-12-01,3.10"


@pytest.mark.parametrize(
    ("body", "ctype", "match"),
    [
        (b"%PDF-1.7 ...", "application/pdf", "pdf_text.py"),
        (b"PK\x03\x04\x00\x00", "application/zip", "not text"),
        (b"  \n", "text/plain", "empty body"),
    ],
    ids=["pdf", "binary", "empty"],
)
def test_what_is_not_a_page_is_refused_with_a_next_step(body, ctype, match):
    with pytest.raises(RuntimeError, match=match):
        fetch_text.to_text(body, ctype, None, URL)


def test_an_over_long_text_loses_its_middle_at_line_ends():
    # The newest rows of a series are at the top or the bottom, never in the middle.
    lines = [f"2026-{i:04d},{i * 1001}" for i in range(500)]
    text = fetch_text.cap("\n".join(lines), 1000)
    kept = [line for line in text.splitlines() if line and not line.startswith("[...")]
    assert kept[0] == lines[0] and kept[-1] == lines[-1]
    assert set(kept) <= set(lines), "a figure was cut in half"
    assert "characters cut" in text and len(text) < 1100
    assert fetch_text.cap("short", 1000) == "short"


# ---------------------------------------------------------------------- fetching
@pytest.mark.parametrize("url", [
    "https://www.metaculus.com/questions/1/",
    "https://archive.is/https://www.metaculus.com/questions/1/",
    "https://www.META%63ulus.com/api/",
    "file:///etc/passwd",
])
def test_metaculus_and_local_files_are_never_fetched(url):
    with pytest.raises(RuntimeError, match=r"never fetched|not an http"):
        fetch_text.fetch(url)


@pytest.fixture
def server(monkeypatch) -> Iterator[str]:
    """A local site: a table page, a non-ASCII path, a redirect, a 403."""

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path.startswith("/to-metaculus"):
                self.send_response(302)
                self.send_header("Location", "https://www.metaculus.com/questions/1/")
                self.end_headers()
            elif self.path in ("/table?a=1&b=2", "/%E6%A1%9C"):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(TABLE_PAGE.encode())
            else:
                self.send_error(403)

        def log_message(self, *args) -> None:
            pass

    monkeypatch.setenv("no_proxy", "127.0.0.1")
    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}"
    httpd.shutdown()
    httpd.server_close()


def test_a_redirect_to_metaculus_is_refused(server):
    with pytest.raises(RuntimeError, match="never fetched"):
        fetch_text.fetch(f"{server}/to-metaculus")


def test_an_http_error_points_to_the_fallback(server):
    with pytest.raises(RuntimeError, match="HTTP 403.*WebFetch"):
        fetch_text.fetch(f"{server}/blocked")


def test_a_non_ascii_path_is_fetched_and_is_not_a_redirect(server):
    body, ctype, charset, final = fetch_text.fetch(f"{server}/桜")
    assert body and (ctype, charset) == ("text/html", "utf-8")
    assert final == f"{server}/桜"


def test_the_cli_writes_a_dated_file_into_raw_local(server, tmp_path, monkeypatch, capsys):
    (tmp_path / "q" / "s").mkdir(parents=True)
    monkeypatch.setattr(fetch_text, "QUESTIONS", tmp_path / "q")
    monkeypatch.setattr(fetch_text, "find_slug", lambda s: s)
    monkeypatch.setattr(fetch_text, "today", lambda: "2026-10-19")
    url = f"{server}/table?a=1&b=2"
    monkeypatch.setattr(sys, "argv", ["fetch_text.py", url, "s"])
    fetch_text.main()
    (out,) = (tmp_path / "q" / "s" / "raw" / "local").iterdir()
    assert out.name.endswith("-2026-10-19.md")
    text = out.read_text(encoding="utf-8")
    assert text.startswith(f"<!-- source: {url} | retrieved: ")
    assert "| Energy | 0.7 | -4.6 | 13.9 |" in text
    printed = capsys.readouterr().out
    assert out.name in printed and "not committed" in printed


def test_pages_that_differ_only_in_their_query_get_different_files():
    a, b = (fetch_text.stem_for(f"https://www.eia.gov/hist?s={s}", None) for s in "AB")
    assert a != b and a.startswith("eia-gov-hist-")
    assert fetch_text.stem_for(URL, "BLS CPI, Nov") == "bls-cpi-nov"


# ---------------------------------------------------------------- never published
def test_fetched_pages_are_neither_committed_nor_uploaded():
    """The repository is public and the pages are other people's work."""
    path = f"questions/2026-01-01-x1-some-question/raw/{fetch_text.LOCAL_DIR}/a-2026-01-01.md"
    ignored = subprocess.run(["git", "check-ignore", "-q", path], cwd=REPO, check=False)
    assert ignored.returncode == 0, f"{path} is not gitignored"
    tracked = subprocess.run(
        ["git", "ls-files", f"questions/*/raw/{fetch_text.LOCAL_DIR}/*"],
        cwd=REPO, check=True, capture_output=True, text=True,
    ).stdout
    assert not tracked, f"fetched pages are committed:\n{tracked}"
    workflow = yaml.safe_load(
        (REPO / ".github" / "workflows" / "tournament-sweep.yml").read_text("utf-8")
    )
    upload = next(
        s for s in workflow["jobs"]["forecast"]["steps"]
        if s.get("name") == "Upload the dry-run folder"
    )
    folder = "questions/${{ steps.prep.outputs.slug }}"
    assert upload["with"]["path"].splitlines()[:2] == [
        folder, f"!{folder}/raw/{fetch_text.LOCAL_DIR}/**"
    ]


def test_ci_allows_the_script_and_the_skill_names_it():
    settings = json.loads((REPO / ".claude" / "settings.ci.json").read_text("utf-8"))
    allow = settings["permissions"]["allow"]
    assert "Bash(uv run scripts/fetch_text.py:*)" in allow and "Bash(uv run python:*)" in allow
    skill = (REPO / ".claude" / "skills" / "tournament-forecast" / "SKILL.md").read_text("utf-8")
    assert "uv run python scripts/fetch_text.py '<url>' <slug>" in skill
