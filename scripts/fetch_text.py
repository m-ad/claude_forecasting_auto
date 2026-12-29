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
import contextlib
import copy
import datetime as dt
import hashlib
import http.client
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import TYPE_CHECKING

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import QUESTIONS, find_slug, make_stdio_lenient, today

if TYPE_CHECKING:
    from bs4 import BeautifulSoup, Tag

# Names the tool, not the repository or its owner; not "Mozilla/..." for the reason
# given in pdf_text.py.
USER_AGENT = "fetch-text/1.0"
LOCAL_DIR = "local"  # under raw/; .gitignore and the sweep's artifact step name it too
TIMEOUT = 30
MAX_BYTES = 20 * 1024 * 1024
MAX_CHARS = 500_000
PREVIEW_CHARS = 6000
# Below this much text, a page that carries scripts is a shell they fill in.
MIN_TEXT_CHARS = 200
MAX_COLSPAN = 100  # a typo such as colspan=10000 must not explode a table
NOT_TEXT = ["script", "style", "noscript", "template", "svg", "iframe", "nav"]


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
    # urllib rejects non-ASCII paths (common on Japanese and German sites); "%" is
    # safe so that an already-encoded URL is left alone.
    ascii_url = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")
    req = urllib.request.Request(ascii_url, headers={"User-Agent": USER_AGENT})
    opener = urllib.request.build_opener(_CheckedRedirects)
    try:
        with opener.open(req, timeout=TIMEOUT) as resp:
            body = resp.read(MAX_BYTES + 1)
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
    if len(body) > MAX_BYTES:
        raise RuntimeError(f"{url} is larger than {MAX_BYTES // 2**20} MB")
    return body, ctype, charset, final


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
                for cell in row.find_all(["td", "th"], recursive=False):
                    cell.name = "div"
                row.name = "div"
            table.name = "div"
            continue
        open_spans: dict[int, tuple[Tag, int]] = {}  # column -> (cell, rows still to fill)
        section = None
        for i, row in enumerate(rows):
            if row.parent is not section:  # a span ends with its thead/tbody
                section, open_spans = row.parent, {}
            cells = iter(row.find_all(["td", "th"], recursive=False))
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
                    if rowspan > 1:
                        open_spans[col + k] = (cell, rowspan - 1)
            row.clear()
            row.extend(line)
        # markdownify starts a new, headerless table at every <tbody>: keep one.
        for extra in table.find_all("tbody", recursive=False)[1:]:
            table.tbody.extend(extra.find_all("tr", recursive=False))
            extra.decompose()


def html_to_markdown(
    body: bytes, charset: str | None, base_url: str, links: bool
) -> tuple[str, str, bool]:
    """``(title, markdown, page has scripts)`` for an HTML page."""
    from bs4 import BeautifulSoup
    from markdownify import MarkdownConverter

    # lxml, not html.parser: older statistics pages omit closing </td> tags, which
    # html.parser would nest instead of separating.
    soup = BeautifulSoup(body, "lxml", from_encoding=charset)
    title = " ".join(soup.title.get_text().split()) if soup.title else ""
    scripted = soup.find("script") is not None
    for tag in soup(NOT_TEXT):
        tag.decompose()
    # Hidden inline text is a sort key or screen-reader label glued to the visible
    # figure. Hidden *blocks* stay: they are the other tabs of a data page.
    for tag in soup.find_all("span", style=re.compile(r"display:\s*none", re.IGNORECASE)):
        tag.decompose()
    square_tables(soup)
    for text in soup.find_all(string=re.compile(r"\|")):
        if text.find_parent(["td", "th"]):
            text.replace_with(text.replace("|", "\\|"))
    for a in soup.find_all("a", href=True) if links else []:
        with contextlib.suppress(ValueError):  # a malformed href stays as it is
            a["href"] = urllib.parse.urljoin(base_url, str(a["href"]))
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
    return title, md, scripted


def tidy(text: str) -> str:
    """Plain spaces for no-break and thin ones (``319 900`` must be greppable), no blank runs."""
    text = re.sub("[\u00a0\u2009\u202f]", " ", text.replace("\r\n", "\n"))
    text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def cap(text: str, limit: int = MAX_CHARS) -> str:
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
) -> tuple[str, str]:
    """``(title, text)`` of a response body.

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
        title, md, scripted = html_to_markdown(body, charset, url, links)
        text = tidy(md)
        if not text or (scripted and len(text) < MIN_TEXT_CHARS):
            raise RuntimeError(
                f"{url} has almost no text of its own (it probably needs JavaScript); "
                "look for the data file or API behind it, or use WebFetch or another "
                f"source. All it says: {text or title or '(nothing)'!r}"
            )
        return title, text

    from bs4.dammit import UnicodeDammit

    if b"\0" in body[:4096] and body[:2] not in (b"\xff\xfe", b"\xfe\xff"):
        raise RuntimeError(f"{url} is not text (Content-Type {ctype}); try another source")
    text = UnicodeDammit(body, known_definite_encodings=[charset or "utf-8"]).unicode_markup or ""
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
    return "", tidy(text)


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
        title, text = to_text(body, ctype, charset, final, args.links)
    except RuntimeError as exc:
        sys.exit(f"! {exc}")
    except Exception as exc:  # noqa: BLE001 -- an odd page must not cost a debug loop
        sys.exit(f"! could not read the page: {type(exc).__name__}: {exc}; try WebFetch")

    total, text = len(text), cap(text)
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
        print(f"note: over {MAX_CHARS:,} characters; the middle was cut")
    print(f"--- first {min(len(text), PREVIEW_CHARS):,} characters "
          "(Read or Grep that exact path for the rest) ---")
    print(text[:PREVIEW_CHARS])


if __name__ == "__main__":
    main()
