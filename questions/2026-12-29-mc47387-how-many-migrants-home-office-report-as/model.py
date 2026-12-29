"""Print the Home Office weekly small-boat series (sheet SB_02) from the time-series ODS.

Usage: uv run python -I model.py <path-to-ods>
"""

import re
import sys
import zipfile
import xml.etree.ElementTree as ET

T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"


def rows(path: str, sheet: str) -> list[list[str]]:
    """Return the non-empty rows of one ODS sheet as lists of strings."""
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    out = []
    for tab in root.iter(T + "table"):
        if sheet not in (tab.get(T + "name") or ""):
            continue
        for row in tab.iter(T + "table-row"):
            vals: list[str] = []
            for c in row.findall(T + "table-cell"):
                n = int(c.get(T + "number-columns-repeated", "1"))
                v = c.get(O + "date-value") or c.get(O + "value") or "".join(c.itertext())
                vals += [v.strip()] * min(n, 10)
            if any(vals):
                out.append(vals[:8])
    return out


if __name__ == "__main__":
    for r in rows(sys.argv[1], "SB_02"):
        line = " | ".join(r)
        print(re.sub(r"\s+", " ", line)[:160])
