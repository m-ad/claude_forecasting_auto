"""List weekly arrivals vs preventions from the Home Office time-series ODS (path as argv[1])."""

import re
import sys
import zipfile
from html import unescape


def rows(table: str) -> list[list[str]]:
    """Return the non-empty text cells of each row of one ODS table."""
    out = []
    for row in re.findall(r"<table:table-row.*?</table:table-row>", table, re.S):
        cells = []
        for attrs, body in re.findall(
            r"<table:table-cell([^>]*?)(?:/>|>(.*?)</table:table-cell>)", row, re.S
        ):
            text = unescape(re.sub(r"<[^>]+>", "", body or "")).strip()
            rep = re.search(r'number-columns-repeated="(\d+)"', attrs)
            n = min(int(rep.group(1)), 10) if rep else 1
            cells += [text] * n
        while cells and not cells[-1]:
            cells.pop()
        if cells:
            out.append(cells)
    return out


def main() -> None:
    """Print every table that looks weekly."""
    with zipfile.ZipFile(sys.argv[1]) as z:
        xml = z.read("content.xml").decode("utf-8")
    for name, body in re.findall(
        r'<table:table [^>]*?table:name="([^"]+)"[^>]*>(.*?)</table:table>', xml, re.S
    ):
        data = rows(body)
        if name == "Notes":
            print("\n".join(r[0] for r in data))
        if name != "SB_02":
            continue
        # Keep only the weeks for which French preventions are published at all.
        weeks = [r for r in data[1:] if len(r) > 5 and r[4].replace(",", "").isdigit()]
        pairs = [(r[0], *(int(r[i].replace(",", "")) for i in (1, 4, 5))) for r in weeks]
        print("weeks with prevention data", len(pairs), pairs[0], pairs[-1])
        for label, lo, hi in (("zero", 0, 0), ("1-100", 1, 100), ("all", 0, 10**9)):
            sub = [p for p in pairs if lo <= p[1] <= hi]
            yes = sum(p[2] > p[1] for p in sub)
            print(label, "prevented>arrived", yes, "of", len(sub))
            if label != "all":
                for p in sub:
                    print("  ", *p)


if __name__ == "__main__":
    main()
