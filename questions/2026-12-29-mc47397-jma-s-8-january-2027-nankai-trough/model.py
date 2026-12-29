"""Compare Tokai tremor in JMA weekly Nankai PDFs (page 2, blue = that week's events)."""
import datetime as dt
import urllib.request
from collections import Counter

import numpy as np
import pymupdf

BASE = "https://www.data.jma.go.jp/eqev/data/gaikyo/weekly/nt/"
WEEKS = [("20251107", 45), ("20251114", 46), ("20260116", 3), ("20260123", 4),
         ("20260306", 10), ("20260313", 11), ("20260703", 27), ("20260717", 29),
         ("20260724", 30), ("20260911", 37), ("20261009", 41), ("20261225", 52)]
for day, w in WEEKS:
    got = False
    for ww in (w, w - 1, w + 1):
        try:
            data = urllib.request.urlopen(f"{BASE}nt{day}_{ww:02d}.pdf", timeout=30).read()
            got = True
            break
        except Exception:  # week numbering may be off by one
            continue
    if not got:
        print(day, "missing")
        continue
    page = pymupdf.open(stream=data, filetype="pdf")[1]
    pix = page.get_pixmap(dpi=340)  # twice the 170 dpi pixel grid used for the coordinates
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3].astype(int)
    blue = (a[:, :, 2] > 180) & (a[:, :, 0] < 90) & (a[:, :, 1] < 90)
    tok = blue[1960:2296, 1900:2260]
    vec = Counter(str(d.get("fill")) for d in page.get_drawings()
                  if 72 / 170 * 975 < d["rect"].y0 < 72 / 170 * 1148 and d["rect"].width < 6)
    cols = np.where(tok.any(axis=0))[0]
    # Plot is 365 days over 882 px at 170 dpi, i.e. 4.83 px/day at 340 dpi; right edge = 2260.
    end = dt.datetime.strptime(day, "%Y%m%d")
    span = [(end - dt.timedelta(days=(2260 - (1900 + c)) / 4.83)).strftime("%m-%d")
            for c in (cols.min(), cols.max())] if len(cols) else None
    print(day, "blue px Tokai", int(tok.sum()), "span(uncalibrated)", span, vec.most_common(3))
    pix2 = page.get_pixmap(dpi=170)
    pix2.save(f"/tmp/w{day}.png")
