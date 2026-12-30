"""Tests for ``scripts/fetch_text.py``: the page's own text, exactly, and never committed.

Everything runs offline; the HTTP cases talk to a server on localhost.
"""

from __future__ import annotations

import contextlib
import gzip
import json
import re
import subprocess
import sys
import threading
import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, HTTPServer

import fetch_text
import pdf_text
import pytest
import record_usage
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
    return fetch_text.to_text(body.encode(), "text/html", "utf-8", URL, links).text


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
    title, text, _ = fetch_text.to_text(TABLE_PAGE.encode(), "text/html", None, URL)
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
        # a colspan across a cell still open from above uses that row of it up
        (
            "<tr><td>1<td rowspan=2>2<td>3<tr><td colspan=3>4<tr><td>5<td>6<td>7",
            [["1", "2", "3"], ["4", "4", "4"], ["5", "6", "7"]],
        ),
        (
            "<tr><td>1<td rowspan=3>2<td>3<tr><td colspan=3>4<tr><td>5<td>7",
            [["1", "2", "3"], ["4", "4", "4"], ["5", "2", "7"]],
        ),
        # cells inside a stray form are still this row's cells
        ("<tr><form><td>1</td><td>2</td></form></tr>", [["1", "2"]]),
        # totals come last and stay under the columns, wherever the source puts them
        (
            "<tfoot><tr><td>all<td>3</tfoot><tbody><tr><td>a<td>1<tr><td>b<td>2",
            [["a", "1"], ["b", "2"], ["all", "3"]],
        ),
        ("<tr><td><img alt=down src=x>0.3<td>1", [["down 0.3", "1"]]),
    ],
    ids=["zero", "short-row", "sections", "malformed", "overlap", "long-overlap", "form", "tfoot", "alt"],
)
def test_span_edge_cases(rows, expected):
    # Closing tags left out, as older statistics pages do.
    # The bare table has no header, so markdownify puts an empty one on top.
    assert _rows(_html(f"<html><body><table>{rows}</table></body></html>"))[2:] == expected


def test_a_colspan_typo_does_not_explode_the_table():
    text = _html("<html><body><table><tr><td colspan=100000>a<td>1</table></body></html>")
    assert len(_rows(text)[-1]) == fetch_text.MAX_COLSPAN + 1


@pytest.mark.parametrize(
    ("html", "expected"),
    [
        ("<span>3.2</span><span>4.1</span>", "3.2 4.1"),
        ("<span>3.2%</span><!-- --><span>-4.1%</span>", "3.2% -4.1%"),
        ("58.9<b>7</b>", "58.9**7**"),
        ("319,900<a href='#n1'>1</a>", "319,900^1^"),
        ("319,900<span style='vertical-align: super'>1</span>", "319,900^1^"),
        ("319,900 <a href='#'>12</a>", "319,900 12"),
        ("3<span hidden>66</span>", "3"),
        ("3<b style='display:none'>66</b>", "3"),
        ("3<span style='visibility: hidden'>66</span>", "3"),
        ("CO<sub>2</sub> 10<sup>6</sup>", "CO~2~ 10^6^"),
        ("net_sales_mt * 2", "net_sales_mt * 2"),
    ],
)
def test_figures_are_not_glued_to_their_neighbours(html, expected):
    assert _html(f"<html><body><p>{html}</p></body></html>") == expected


def test_block_spans_and_role_tables_keep_their_columns():
    row = "<tr><td><span style='display:block'>3.2</span><span style='display:block'>4.1</span>"
    assert _rows(_html(f"<html><body><table>{row}</table></body></html>"))[-1] == ["3.2  4.1"]
    text = _html(
        "<html><body><div role=table><div role=rowgroup><div role=row>"
        "<span role=columnheader>Land</span><span role=columnheader>Rate</span></div></div>"
        "<div role=rowgroup><div role=row><span role=cell>US</span><span role=cell>3.1</span>"
        "</div></div></div></body></html>"
    )
    assert _rows(text) == [["Land", "Rate"], ["---", "---"], ["US", "3.1"]]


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


def test_a_script_page_with_only_a_stub_of_text_is_a_javascript_page():
    with pytest.raises(RuntimeError, match="All it says: 'Loading data'"):
        _html("<html><body><p>Loading data</p><script>go()</script></body></html>")


def test_a_script_page_without_table_figures_warns_that_they_may_be_missing():
    # JMA's earthquake list and the NY Fed's SOFR page: plenty of text, no figures.
    page = "<html><body><p>{}</p>{}<script>go()</script></body></html>"
    notes = [
        fetch_text.to_text(page.format("menu " * 100, table).encode(), "text/html", None, URL).notes
        for table in ("<table><tr><th>Rate</table>", "<table><tr><td>4.31</table>")
    ]
    assert "JavaScript" in notes[0][0] and notes[1] == []


@pytest.mark.parametrize(
    ("text", "encoding", "header", "meta"),
    [
        ("桜島の噴火", "euc_jp", "EUC-JP", ""),
        ("①総合指数 103.6", "cp932", "Shift_JIS", ""),
        ("①総合指数 103.6", "cp932", None, "<meta charset=shift_jis>"),
        ("Уровень −5", "utf-8", "no-such-charset", ""),
        ("Ceny źródło", "iso8859_2", "iso-8859-2", "<meta charset=utf-8>"),
    ],
    ids=["header", "vendor-character", "meta", "unknown-name", "header-beats-meta"],
)
def test_a_page_is_read_in_the_charset_it_declares(text, encoding, header, meta):
    body = f"<html><head>{meta}</head><body>{text}</body></html>".encode(encoding)
    assert fetch_text.to_text(body, "text/html", header, URL).text == text


def test_a_stray_byte_garbles_itself_and_nothing_else():
    body = "<html><body>été −5 \udcff</body></html>".encode("utf-8", "surrogateescape")
    page = fetch_text.to_text(body, "text/html", "utf-8", URL)
    assert page.text == "été −5 \ufffd" and page.notes == [fetch_text.GARBLED]


def test_a_short_page_without_scripts_is_a_page():
    assert _html("<html><body>Level: 3</body></html>") == "Level: 3"


# ------------------------------------------------------------------ other bodies
def test_json_is_reindented_with_its_digits_untouched():
    body = b'{"value":1.10,"n":12345678901234567890,"name":"\xe6\xa1\x9c","x":[0.30]}'
    text = fetch_text.to_text(body, "application/json", None, URL).text
    assert text.splitlines()[1:4] == [
        ' "value": 1.10,', ' "n": 12345678901234567890,', ' "name": "桜",'
    ]
    assert "0.30" in text


def test_csv_and_declared_charsets_are_read_as_they_are():
    body = "date,値\n2026-12-01,3.10\n".encode("shift_jis")
    text = fetch_text.to_text(body, "text/csv", "shift_jis", URL).text
    assert text == "date,値\n2026-12-01,3.10"


def test_empty_columns_of_a_data_file_stay():
    body = b"\n\tJan\tFeb\t\nUS\t1\t2\t\n"
    text = fetch_text.to_text(body, "text/tab-separated-values", None, URL).text
    assert text == "\tJan\tFeb\t\nUS\t1\t2\t"


def test_an_undeclared_shift_jis_file_is_guessed_for_japanese_hosts_only():
    jp = fetch_text.to_text("年,値\n".encode("cp932"), "text/csv", None, "https://www.stat.go.jp/a")
    assert jp.text == "年,値"
    fr = fetch_text.to_text("été,1\n".encode("cp1252"), "text/csv", None, URL)
    assert fr.text == "été,1"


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
            elif self.path in ("/short", "/gzip", "/half-gzip", "/br"):
                raw = gzip.compress(TABLE_PAGE.encode())
                body = {"/gzip": raw, "/half-gzip": raw[:-40]}.get(self.path, b"2026-01,3.41")
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")
                if "gzip" in self.path:
                    self.send_header("Content-Encoding", "gzip")
                if self.path == "/br":
                    self.send_header("Content-Encoding", "br")
                length = 5000 if self.path == "/short" else len(body)
                self.send_header("Content-Length", str(length))
                self.end_headers()
                self.wfile.write(body)
            elif self.path == "/drip":
                self.send_response(200)
                self.end_headers()
                with contextlib.suppress(OSError):
                    for _ in range(100):
                        self.wfile.write(b"x")
                        time.sleep(0.02)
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


@pytest.mark.parametrize(
    ("path", "match"),
    [("short", "cut off after 12 of 5,000"), ("half-gzip", "cut off"), ("br", "br-compressed")],
)
def test_an_incomplete_or_unreadable_body_is_refused(server, path, match):
    # "2026-01,3.41" could be the first half of "3.4152".
    with pytest.raises(RuntimeError, match=match):
        fetch_text.fetch(f"{server}/{path}")


def test_an_unrequested_gzip_body_is_unpacked(server):
    assert fetch_text.fetch(f"{server}/gzip")[0] == TABLE_PAGE.encode()


def test_a_dripping_server_and_a_huge_body_are_given_up(server, monkeypatch):
    monkeypatch.setattr(fetch_text, "DEADLINE", 0.1)
    with pytest.raises(RuntimeError, match=r"took over 0\.1 s"):
        fetch_text.fetch(f"{server}/drip")
    monkeypatch.setattr(fetch_text, "MAX_BYTES", 100)
    with pytest.raises(RuntimeError, match="larger than"):
        fetch_text.fetch(f"{server}/table?a=1&b=2")


def test_a_non_ascii_host_is_encoded(monkeypatch):
    seen = []

    def refuse(self, req, *args, **kwargs):
        seen.append(req.full_url)
        raise OSError("offline")

    monkeypatch.setattr(fetch_text.urllib.request.OpenerDirector, "open", refuse)
    with pytest.raises(RuntimeError, match="offline"):
        fetch_text.fetch("https://例え.jp/a")
    assert seen == ["https://xn--r8jz45g.jp/a"]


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
    line = int(re.search(r"table rows with figures, the first on line (\d+)", printed)[1])
    assert text.split("\n")[line - 1].startswith("| Item |")  # "12 months" has a digit

    monkeypatch.setattr(fetch_text, "MAX_CHARS", 100)
    fetch_text.main()
    assert "characters cut from the middle" in out.read_text(encoding="utf-8")
    assert "the middle was cut" in capsys.readouterr().out


def test_pages_that_differ_only_in_their_query_get_different_files():
    a, b = (fetch_text.stem_for(f"https://www.eia.gov/hist?s={s}", None) for s in "AB")
    assert a != b and a.startswith("eia-gov-hist-")
    assert fetch_text.stem_for(URL, "BLS CPI, Nov") == "bls-cpi-nov"


def test_the_run_summary_lists_what_was_fetched_and_not_what_it_says(
    server, tmp_path, monkeypatch, capsys
):
    """End to end with both scripts, so a changed header cannot silently empty the list."""
    pymupdf = pytest.importorskip("pymupdf")
    monkeypatch.setattr(record_usage, "QUESTIONS", tmp_path / "q")
    monkeypatch.setattr(record_usage, "USAGE", tmp_path / "usage.jsonl")
    monkeypatch.setattr(record_usage, "append", lambda rec: None)
    pdf = tmp_path / "report.pdf"
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "Wheat 319,900 MT")
    doc.save(pdf)
    url = f"{server}/table?a=1&b=2"
    for module, source in ((fetch_text, url), (pdf_text, str(pdf))):
        monkeypatch.setattr(module, "QUESTIONS", tmp_path / "q")
        monkeypatch.setattr(module, "find_slug", lambda s: s)
        monkeypatch.setattr(sys, "argv", ["x", source, "s"])
        module.main()
    local = tmp_path / "q" / "s" / "raw" / fetch_text.LOCAL_DIR
    (local / "moved.md").write_text(
        "<!-- source: https://a.org/x`y | redirected to: https://b.org/ | retrieved: now"
        " | title: T -->\n\nsecret text"
    )
    (local / "other.md").write_text("no header")
    capsys.readouterr()

    monkeypatch.setattr(
        sys, "argv",
        ["record_usage.py", "record", "--result", "none", "--job", "t", "--slug", "s", "--summary"],
    )
    record_usage.main()
    out = capsys.readouterr().out
    assert "### Claude usage" in out
    section = out.split("### Pages and PDFs fetched")[1]
    assert "Web pages: 2, PDFs: 1 " in section
    assert sorted(x for x in section.splitlines() if x.startswith("- ")) == sorted(
        [f"- page: `{url}`", "- page: `https://a.org/x%60y`", f"- PDF: `{pdf}`"]
    )
    assert "Energy" not in out and "319,900" not in out and "secret text" not in out


def test_the_run_summary_keeps_long_article_urls_and_drops_a_leaked_token(tmp_path, monkeypatch):
    monkeypatch.setattr(record_usage, "QUESTIONS", tmp_path)
    local = tmp_path / "s" / "raw" / fetch_text.LOCAL_DIR
    local.mkdir(parents=True)
    article = "https://a.org/secretary-state-plans-early-2027-leave-door-open-presidential-run/1/"
    for i, url in enumerate((article, "https://b.org/?t=sk-ant-oat01-abc_DEF")):
        (local / f"{i}.md").write_text(f"<!-- source: {url} | retrieved: now | title: T -->")
    section = record_usage.fetched_section("s")
    assert f"- page: `{article}`" in section
    assert "`https://b.org/?t=[REDACTED]`" in section


def test_a_session_that_fetched_nothing_says_so(tmp_path, monkeypatch):
    monkeypatch.setattr(record_usage, "QUESTIONS", tmp_path)
    assert "Web pages: 0, PDFs: 0" in record_usage.fetched_section("no-such-question")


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
