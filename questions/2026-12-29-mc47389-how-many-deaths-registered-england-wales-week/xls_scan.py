"""Crude BIFF8 scan: print long numeric rows whose values look like weekly death totals."""
import struct
import sys
from collections import defaultdict


def rk(v: int) -> float:
    if v & 2:
        x = float(struct.unpack("<i", struct.pack("<I", v))[0] >> 2)
    else:
        x = struct.unpack("<d", b"\0\0\0\0" + struct.pack("<I", v & 0xFFFFFFFC))[0]
    return x / 100 if v & 1 else x


d = open(sys.argv[1], "rb").read()
starts = []
i = d.find(b"\x09\x08\x10\x00\x00\x06")
while i >= 0:
    starts.append(i)
    i = d.find(b"\x09\x08\x10\x00\x00\x06", i + 1)
for s in starts:
    rows: dict = defaultdict(dict)
    p = s
    while p + 4 < len(d):
        op, ln = struct.unpack_from("<HH", d, p)
        b = d[p + 4:p + 4 + ln]
        if op == 0x0A or ln > 8228:
            break
        if op == 0x203 and ln == 14:
            r, c, _, v = struct.unpack("<HHHd", b)
            rows[r][c] = v
        elif op == 0x27E and ln == 10:
            r, c, _, v = struct.unpack("<HHHI", b)
            rows[r][c] = rk(v)
        elif op == 0x06 and ln >= 14:
            r, c, _, v = struct.unpack_from("<HHHd", b)
            rows[r][c] = v
        elif op == 0xBD and ln >= 10:
            r, c = struct.unpack_from("<HH", b)
            for k in range((ln - 6) // 6):
                rows[r][c + k] = rk(struct.unpack_from("<I", b, 4 + 6 * k + 2)[0])
        p += 4 + ln
    for r in sorted(rows):
        vals = [rows[r][c] for c in sorted(rows[r])]
        if len(vals) >= 45 and 5000 < sum(vals) / len(vals) < 20000:
            print(s, r, [round(x) for x in vals[44:]])
