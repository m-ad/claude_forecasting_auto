"""Print rows of an ONS workbook that mention given words (stdlib only; read-only)."""
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def main(path: str, pattern: str, max_rows: int) -> None:
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
    names = [s.get("name") for s in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet")]
    print(names)
    for i, name in enumerate(names, 1):
        f = f"xl/worksheets/sheet{i}.xml"
        if f not in z.namelist() or z.getinfo(f).file_size > 40_000_000:
            continue
        shown = 0
        for _, row in ET.iterparse(z.open(f)):
            if row.tag != NS + "row":
                continue
            vals = []
            for c in row.iter(NS + "c"):
                v = c.find(NS + "v")
                t = c.get("t")
                if t == "s" and v is not None:
                    vals.append(shared[int(v.text)])
                elif t == "inlineStr":
                    vals.append("".join(x.text or "" for x in c.iter(NS + "t")))
                elif v is not None:
                    vals.append(v.text)
            line = " | ".join(vals)
            if re.search(pattern, line, re.I):
                print(f"[{name}] {line[:900]}")
                shown += 1
                if shown >= max_rows:
                    break
            row.clear()


main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
