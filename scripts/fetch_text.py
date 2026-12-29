#!/usr/bin/env python3
"""Fetch a web page's own text, tables included, for the forecaster to read exactly.

``WebFetch`` hands the page to a small model and returns its summary, so exact
figures, table rows and dates can be lost or paraphrased. This writes what the page
itself says to a file the forecaster then uses ``Read`` and ``Grep`` on. HTML becomes
Markdown; JSON, CSV, XML and plain text are kept as they are (JSON is re-indented,
because a one-line file is useless to ``Read`` and ``Grep``).

**The output is never committed.** The repository is public and the pages are other
people's work, so the text goes to ``questions/<slug>/raw/local/``, which
``.gitignore`` excludes and the sweep's dry-run artifact leaves out. What the record
keeps is the URL, the access date and the figures quoted in ``forecast.md``.

The whole body is converted, not just what an article extractor considers the "main
content": on 2026-12-29 ``trafilatura`` kept 14 of the 27 numbers on the Japanese
statistics bureau's CPI page. A few leftover menu lines cost less than a lost figure.

One attempt, no retries: on any failure the message says what to try instead.
Metaculus is refused, also as a redirect target -- it is reached through the official
API only (``AGENTS.md`` section 4).

Examples
--------
    uv run python scripts/fetch_text.py 'https://www.bls.gov/news.release/cpi.nr0.htm' \\
        2026-10-19-mc46101-us-cpi-october-2026
    uv run python scripts/fetch_text.py '<url>' <slug> --links --name bls-archive
"""

from __future__ import annotations

import argparse
import codecs
import contextlib
import copy
import datetime as dt
import hashlib
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import LOCAL_DIR, QUESTIONS, find_slug, make_stdio_lenient, today

if TYPE_CHECKING:
    from bs4 import BeautifulSoup, Tag

# Names the tool, not the repository or its owner; not "Mozilla/..." for the reason
# given in pdf_text.py.
USER_AGENT = "fetch-text/1.0"
TIMEOUT = 30  # seconds without a byte
DEADLINE = 60  # seconds for the whole body: a server that drips never hits TIMEOUT
MAX_BYTES = 20 * 1024 * 1024
MAX_CHARS = 500_000
PREVIEW_CHARS = 6000
# Below this much text, a page that carries scripts is a shell they fill in.
MIN_TEXT_CHARS = 200
MAX_COLSPAN = 100  # a typo such as colspan=10000 must not explode a table
NOT_TEXT = ["script", "style", "noscript", "template", "svg", "iframe", "nav"]
INLINE = ["a", "abbr", "b", "data", "em", "font", "i", "label", "small", "span", "strong",
          "sub", "sup", "time", "u"]
# What browsers read under these names: the vendor supersets that pages really use.
SUPERSETS = {"shift_jis": "cp932", "shift-jis": "cp932", "x-sjis": "cp932",
             "gb2312": "gb18030", "gbk": "gb18030", "euc-kr": "cp949",
             "iso-8859-1": "cp1252", "us-ascii": "cp1252"}
GARBLED = "some characters could not be decoded: labels may be garbled"
# Tables built from <div role="...">, as the elements they stand for.
TABLE_ROLES = {"table": "table", "grid": "table", "rowgroup": "tbody", "row": "tr",
               "cell": "td", "gridcell": "td", "columnheader": "th", "rowheader": "th"}


class Page(NamedTuple):
    """What a response body says, and what the reader should know about it."""

    title: str
    text: str
    notes: list[str]


def check_url(url: str) -> None:
    """Refuse anything but http(s), and Metaculus in any part of the URL.

    The whole URL is searched, not only the host, so an archive or proxy prefix
    (``https://archive.is/https://www.metaculus.com/...``) is refused as well.

    Raises
    ------
    RuntimeError
        If the URL may not be fetched.
    """
    if not re.match(r"https?://", url, re.IGNORECASE):
        raise RuntimeError(f"not an http(s) URL: {url}")
    if "metaculus.com" in urllib.parse.unquote(url).lower():
        raise RuntimeError(
            "Metaculus is never fetched; the question text is in raw/metaculus-question-*.json"
        )


class _CheckedRedirects(urllib.request.HTTPRedirectHandler):
    """Apply :func:`check_url` to every redirect target too."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str) -> tuple[bytes, str, str | None, str]:
    """Download ``url`` once.

    Returns
    -------
    tuple
        ``(body, content type, charset the server declared, final URL)``.

    Raises
    ------
    RuntimeError
        On a refused URL, an HTTP or network error, or an oversized body.
    """
    check_url(url)
    opener = urllib.request.build_opener(_CheckedRedirects)
    try:
        # urllib rejects non-ASCII hosts and paths (common on Japanese and German sites);
        # "%" is safe so that an already-encoded URL is left alone.
        parts = urllib.parse.urlsplit(url)
        if not parts.netloc.isascii():
            parts = parts._replace(netloc=parts.netloc.encode("idna").decode())
        ascii_url = urllib.parse.quote(parts.geturl(), safe="%/:=&?~#+!$,;'@()*[]")
        req = urllib.request.Request(ascii_url, headers={"User-Agent": USER_AGENT})
        with opener.open(req, timeout=TIMEOUT) as resp:
            body = _read(resp, url)
            ctype = resp.headers.get_content_type()
            charset = resp.headers.get_content_charset()
            final = resp.geturl()
            final = url if final == ascii_url else final
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} for {url}; try WebFetch or another source") from None
    except (OSError, http.client.HTTPException, ValueError) as exc:
        raise RuntimeError(
            f"could not fetch {url}: {exc}; try WebFetch or another source"
        ) from None
    return body, ctype, charset, final


def _read(resp: http.client.HTTPResponse, url: str) -> bytes:
    """The whole decoded body, or an error: half a page reads like a whole one."""
    too_large = RuntimeError(f"{url} is larger than {MAX_BYTES // 2**20} MB")
    stop = time.monotonic() + DEADLINE
    body = bytearray()
    while chunk := resp.read1(2**16):
        body += chunk
        if len(body) > MAX_BYTES:
            raise too_large
        if time.monotonic() > stop:
            raise RuntimeError(f"{url} took over {DEADLINE} s; try WebFetch or another source")
    declared = resp.headers.get("Content-Length", "")
    # http.client reports a connection that closed early only for chunked bodies.
    if declared.isdecimal() and len(body) < int(declared):
        raise RuntimeError(
            f"{url} was cut off after {len(body):,} of {int(declared):,} bytes; "
            "try WebFetch or another source"
        )
    # Not asked for, but some servers compress regardless.
    encoding = resp.headers.get("Content-Encoding", "identity").strip().lower()
    if encoding in ("gzip", "x-gzip"):
        try:
            unzip = zlib.decompressobj(zlib.MAX_WBITS | 16)
            body = unzip.decompress(bytes(body), MAX_BYTES + 1)
        except zlib.error as exc:
            raise RuntimeError(f"{url} sent damaged gzip data: {exc}") from None
        if len(body) > MAX_BYTES:
            raise too_large
        if not unzip.eof:
            raise RuntimeError(f"{url} was cut off; try WebFetch or another source")
    elif encoding not in ("", "identity"):
        raise RuntimeError(f"{url} is {encoding}-compressed; try WebFetch or another source")
    return bytes(body)


def _cells(row: Tag) -> list[Tag]:
    """A row's own cells, also when a stray <form> or wrapper sits between them."""
    return [c for c in row.find_all(["td", "th"]) if c.find_parent("tr") is row]


def _span(cell: Tag, name: str) -> int:
    """Read and remove a cell's ``rowspan`` or ``colspan``; 1 if absent or malformed."""
    value = str(cell.attrs.pop(name, 1)).strip()
    return int(value) if value.isdecimal() else 1


def square_tables(soup: BeautifulSoup) -> None:
    """Rewrite every table in place so that each row has one cell per column.

    Markdown has no spans. Without this, the row under a ``rowspan`` cell loses that
    column and all its figures shift one to the left -- a wrong number that looks
    right. A spanning cell is therefore repeated in every row and column it covers.
    A table that contains tables is page layout, not data: it becomes plain blocks.
    """
    for table in soup.find_all("table"):
        rows = [r for r in table.find_all("tr") if r.find_parent("table") is table]
        if table.find("table"):
            for row in rows:
                for cell in _cells(row):
                    cell.name = "div"
                row.name = "div"
            table.name = "div"
            continue
        open_spans: dict[int, tuple[Tag, int]] = {}  # column -> (cell, rows still to fill)
        section = None
        for i, row in enumerate(rows):
            if row.parent is not section:  # a span ends with its thead/tbody
                section, open_spans = row.parent, {}
            cells = iter(_cells(row))
            line: list[Tag] = []
            while True:
                col = len(line)
                if col in open_spans:
                    cell, left = open_spans.pop(col)
                    line.append(copy.copy(cell))
                    if left > 1:
                        open_spans[col] = (cell, left - 1)
                    continue
                cell = next(cells, None)
                if cell is None:
                    if not any(c > col for c in open_spans):
                        break
                    # A short row under a span further right: hold the column open.
                    line.append(soup.new_tag("td"))
                    continue
                # rowspan=0 means "to the end of the section".
                rowspan = _span(cell, "rowspan") or len(rows) - i
                for k in range(min(_span(cell, "colspan") or 1, MAX_COLSPAN)):
                    line.append(copy.copy(cell) if k else cell)
                    under = open_spans.pop(col + k, None)
                    if rowspan > 1:
                        open_spans[col + k] = (cell, rowspan - 1)
                    elif under and under[1] > 1:  # overlapping spans: this row is used up
                        open_spans[col + k] = (under[0], under[1] - 1)
            row.clear()
            row.extend(line)
        # markdownify starts a new, headerless table at every section: keep one body,
        # with the totals of a <tfoot> (which may come first in the source) at its end.
        bodies = table.find_all("tbody", recursive=False)
        target = bodies[0] if bodies else table
        for extra in bodies[1:] + table.find_all("tfoot", recursive=False):
            target.extend(extra.find_all("tr", recursive=False))
            extra.decompose()


def separate_figures(soup: BeautifulSoup) -> None:
    """Undo what only a style sheet keeps apart, so that no two figures are glued.

    A browser shows ``<span>3.2</span><span>4.1</span>`` as two columns and
    ``319,900<a href="#n1">1</a>`` as a figure with a footnote mark. Their bare text is
    ``3.24.1`` and ``319,9001``.
    """
    from bs4 import NavigableString

    for tag in soup.find_all(role=list(TABLE_ROLES)):
        if tag.name not in ("table", "thead", "tbody", "tfoot", "tr", "td", "th"):
            role = str(tag["role"])
            if role in ("table", "grid") or tag.find_parent("table"):
                tag.name = TABLE_ROLES[role]
    hidden = re.compile(r"display:\s*none|visibility:\s*hidden", re.IGNORECASE)
    for tag in soup.find_all(INLINE):
        if tag.decomposed:
            continue
        style = str(tag.get("style", ""))
        # Hidden inline text is a sort key or screen-reader label glued to the visible
        # figure. Hidden *blocks* stay: they are the other tabs of a data page.
        if tag.has_attr("hidden") or hidden.search(style):
            tag.decompose()
        elif re.search(r"display:\s*(block|flex|grid|table)", style, re.IGNORECASE):
            tag.name = "div"
        elif not tag.find_parent(["sup", "sub"]) and not tag.find(["sup", "sub"]) and (
            re.search(r"vertical-align:\s*(super|text-top)", style, re.IGNORECASE)
            or (
                str(tag.get("href", "")).startswith("#")
                and tag.previous_sibling is not None
                and re.search(r"\S$", tag.previous_sibling.get_text())
                and re.fullmatch(r"[\[(]?(\d{1,3}|[a-z*†‡])[\])]?", tag.get_text(strip=True))
            )
        ):
            tag.name = "sup"
    for img in soup.find_all("img", alt=True):
        if img.find_parent(["td", "th"]):  # an arrow is often the only sign of a change
            img.replace_with(f" {img['alt']} ")
    before = None
    for text in list(soup.find_all(string=True)):
        if not text or type(text) is not NavigableString:  # comments split React's text
            continue
        if (
            before is not None
            and re.search(r"[\w%]$", before)
            and re.match(r"[+\-\u2212]?\d", text)
            and text.parent.name not in ("sup", "sub")
            # Two elements side by side; "58.9<b>7</b>" is one figure and stays one.
            and before.parent not in text.parents
            and text.parent not in before.parents
        ):
            text.insert_before(" ")
        before = text


def decode(body: bytes, declared: str | None, url: str) -> str:
    """Decode ``body``: as declared, else UTF-8, else the likeliest legacy encoding.

    Decoded here rather than by BeautifulSoup, which hands the declared name to lxml: a
    single vendor character (``①``) in a Shift_JIS page then loses the whole page.
    """
    for bom, name in ((codecs.BOM_UTF8, "utf-8-sig"), (codecs.BOM_UTF16_LE, "utf-16"),
                      (codecs.BOM_UTF16_BE, "utf-16")):
        if body.startswith(bom):
            return body.decode(name, errors="replace")
    name = (declared or "").strip().lower()
    names = [SUPERSETS.get(name, name)] if name else []
    names.append("utf-8")
    # Japanese agencies serve Shift_JIS files without saying so. Only for .jp: elsewhere
    # the same guess would turn accented Latin letters into kanji.
    if (urllib.parse.urlsplit(url).hostname or "").endswith(".jp"):
        names.append("cp932")
    for candidate in names:
        with contextlib.suppress(LookupError, UnicodeDecodeError):
            return body.decode(candidate)
    # A stray byte: what was declared, with the damage visible, beats a wrong guess.
    with contextlib.suppress(LookupError):
        return body.decode(names[0] if name else "cp1252", errors="replace")
    return body.decode("cp1252", errors="replace")


def html_to_page(body: bytes, charset: str | None, url: str, links: bool) -> Page:
    """Convert an HTML page.

    Raises
    ------
    RuntimeError
        If the page has next to no text of its own.
    """
    from bs4 import BeautifulSoup
    from bs4.dammit import EncodingDetector
    from markdownify import MarkdownConverter

    # lxml, not html.parser: older statistics pages omit closing </td> tags, which
    # html.parser would nest instead of separating.
    charset = charset or EncodingDetector.find_declared_encoding(body, is_html=True)
    soup = BeautifulSoup(decode(body, charset, url), "lxml")
    title = " ".join(soup.title.get_text().split()) if soup.title else ""
    scripted = soup.find("script") is not None
    for tag in soup(NOT_TEXT):
        tag.decompose()
    separate_figures(soup)
    square_tables(soup)
    for text in soup.find_all(string=re.compile(r"\|")):
        if text.find_parent(["td", "th"]):
            text.replace_with(text.replace("|", "\\|"))
    for a in soup.find_all("a", href=True) if links else []:
        with contextlib.suppress(ValueError):  # a malformed href stays as it is
            a["href"] = urllib.parse.urljoin(url, str(a["href"]))
    md = MarkdownConverter(
        heading_style="ATX",
        strip=["img"] if links else ["img", "a"],
        # The defaults glue footnote marks and exponents on: 319,900¹ -> 319,9001.
        sup_symbol="^",
        sub_symbol="~",
        # Escapes would make Grep miss the page's own wording.
        escape_asterisks=False,
        escape_underscores=False,
    ).convert_soup(soup.body or soup)
    md = re.sub(r"[ \t]+$", "", plain(md), flags=re.MULTILINE)
    text = re.sub(r"\n{3,}", "\n\n", md).strip()
    if not text or (scripted and len(text) < MIN_TEXT_CHARS):
        raise RuntimeError(
            f"{url} has almost no text of its own (it probably needs JavaScript); "
            "look for the data file or API behind it, or use WebFetch or another "
            f"source. All it says: {text or title or '(nothing)'!r}"
        )
    notes = [GARBLED] if "\ufffd" in text else []
    if scripted and not figure_rows(text):
        notes.append(
            "no table with figures in the page itself. If the figure you need is not in "
            "the text either, JavaScript loads it: look for the CSV/JSON behind the page, "
            "or use WebFetch or another source"
        )
    return Page(title, text, notes)


def plain(text: str) -> str:
    """Plain spaces for no-break and thin ones: ``319 900`` must be greppable."""
    return re.sub("[\u00a0\u2009\u202f]", " ", text.replace("\r\n", "\n"))


def figure_rows(text: str) -> list[int]:
    """1-based numbers of the lines that are Markdown table rows holding a digit."""
    return [
        i for i, line in enumerate(text.split("\n"), 1)
        if line.startswith("|") and re.search(r"\d", line)
    ]


def cap(text: str, limit: int) -> str:
    """Cut the middle out of an over-long text, at line ends.

    The middle, because a time series has its newest rows at the top or the bottom; at
    line ends, because half a number reads like a whole one.
    """
    if len(text) <= limit:
        return text
    half = limit // 2
    head, tail = text[:half], text[-half:]
    if "\n" in head and "\n" in tail:
        head, tail = head.rsplit("\n", 1)[0], tail.split("\n", 1)[1]
    cut = len(text) - len(head) - len(tail)
    return f"{head}\n\n[... {cut:,} characters cut from the middle ...]\n\n{tail}"


def to_text(
    body: bytes, ctype: str, charset: str | None, url: str, links: bool = False
) -> Page:
    """Read a response body, whatever kind of text it is.

    Raises
    ------
    RuntimeError
        If the body is not text, or is a page whose content only appears once its
        JavaScript has run. The message names the next thing to try.
    """
    if body.lstrip()[:4] == b"%PDF":
        raise RuntimeError(f"{url} is a PDF; read it with scripts/pdf_text.py")
    start = body[:200].lstrip().lower()
    if "html" in ctype or start.startswith((b"<!doctype html", b"<html")):
        return html_to_page(body, charset, url, links)

    if b"\0" in body[:4096] and body[:2] not in (b"\xff\xfe", b"\xfe\xff"):
        raise RuntimeError(f"{url} is not text (Content-Type {ctype}); try another source")
    text = decode(body, charset, url)
    if not text.strip():
        raise RuntimeError(f"{url} returned an empty body; try WebFetch or another source")
    try:
        # Numbers stay as the source wrote them (1.10, not 1.1): parsed to marked
        # strings, whose quotes are then removed again.
        parsed = json.loads(text, parse_float=lambda s: f"\0{s}\0")
        text = json.dumps(parsed, ensure_ascii=False, indent=1)
        text = re.sub(r'"\\u0000([^"\\]*)\\u0000"', r"\1", text)
    except ValueError:
        pass  # CSV, XML, plain text: kept as they are
    # Only blank lines go: a leading tab or trailing comma is an empty column.
    notes = [GARBLED] if "\ufffd" in text else []
    return Page("", plain(text).strip("\n"), notes)


def stem_for(url: str, name: str | None) -> str:
    """A file-name stem: ``--name`` if given, else host and path plus a hash of the URL.

    The hash keeps two pages apart that differ only in their query string, or that are
    both called ``index.html``; the path is printed, so nobody has to guess it.
    """
    parts = urllib.parse.urlsplit(url)
    base = name or f"{parts.netloc.removeprefix('www.')}{parts.path}"
    stem = re.sub(r"[^a-z0-9]+", "-", base.lower())[:60].strip("-") or "page"
    return stem if name else f"{stem}-{hashlib.sha256(url.encode()).hexdigest()[:6]}"


def main() -> None:
    # Pages come in every script; a console that cannot encode one must not cost the fetch.
    make_stdio_lenient()
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("url", help="page URL (http/https); quote it, or '&' splits the command")
    ap.add_argument("slug", help="question folder the text is written into")
    ap.add_argument("--links", action="store_true", help="keep link targets (default: text only)")
    ap.add_argument("--name", help="file-name stem (default: from the URL)")
    args = ap.parse_args()

    slug = find_slug(args.slug) or sys.exit(f"! no unique question for {args.slug!r}")
    try:
        body, ctype, charset, final = fetch(args.url)
        title, text, notes = to_text(body, ctype, charset, final, args.links)
    except RuntimeError as exc:
        sys.exit(f"! {exc}")
    except Exception as exc:  # noqa: BLE001 -- an odd page must not cost a debug loop
        sys.exit(f"! could not read the page: {type(exc).__name__}: {exc}; try WebFetch")

    total, text = len(text), cap(text, MAX_CHARS)
    retrieved = dt.datetime.now(dt.UTC).isoformat(timespec="seconds")
    # A redirect to a home page is how many sites say "not found".
    moved = f" | redirected to: {final}" if final != args.url else ""
    header = f"<!-- source: {args.url}{moved} | retrieved: {retrieved} | title: {title} -->\n\n"
    out = QUESTIONS / slug / "raw" / LOCAL_DIR / f"{stem_for(args.url, args.name)}-{today()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(header + text, encoding="utf-8")

    print(f"wrote {out.relative_to(QUESTIONS.parent)}: {total:,} characters{moved}")
    print("not committed (gitignored): cite the URL, never this file")
    if total > MAX_CHARS:
        notes.append(f"over {MAX_CHARS:,} characters; the middle was cut")
    # The preview is often all menu, so say where the figures start.
    if rows := figure_rows(header + text):
        notes.append(f"{len(rows)} table rows with figures, the first on line {rows[0]}")
    for note in notes:
        print(f"note: {note}")
    print(f"--- first {min(len(text), PREVIEW_CHARS):,} characters "
          "(Read or Grep that exact path for the rest) ---")
    print(text[:PREVIEW_CHARS])


if __name__ == "__main__":
    main()
