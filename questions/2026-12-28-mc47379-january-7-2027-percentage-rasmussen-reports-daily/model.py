"""Empirical 7-release-ahead changes in Rasmussen Total Approve, 2 Feb - 28 Dec 2026.

Source: Trump Approval Index History - Second Term, fetched 2026-12-28. Oldest first;
holidays / no-data rows dropped (they matter little for a 7-row step).
"""
import numpy as np

FEB_MAY = """46 44 43 41 41 42 43 45 45 46 46 47 48 47 47 47 46 46 46 45
46 45 45 45 45 46 46 47 45 44 44 44 44 44 45 45 44 43 44 44 43 44
45 46 46 47 47 46 45 45 44 43 43 44 43 44 44 44 43 44 44 45 45 45
43 42 41 41 41 42 43 42 42 42 42 43 43 43 43 43 43 43 43 44 43"""
JUN_AUG = """43 42 42 40 41 40 40 41 43 41 42 42 44 42 44 44 44 44 45 46 44 44
42 41 40 41 41 42 43 45 44 45 45 44 43 44 45 43 42 43 43 42 44 44 44
44 43 43 43 44 43 43 43 43 43 44 44 45 44 42 42 43 42 42 43 42"""
SEP_DEC = """42 43 44 44 43 42 42 41 42 45 42 42 41 42 43 43 43 44 44 44 44 43 42
43 44 42 41 41 41 41 42 43 43 43 42 42 42 42 41 41 41 41 41 42 43 42 43 42
40 41 41 41 40 41 39 40 41 41 42 43 41 41 41 42 42 42 43 43 43 43 44 44 44
44 44 44 43 41 41 40 41"""
x = np.array([int(v) for v in (FEB_MAY + " " + JUN_AUG + " " + SEP_DEC).split()])
rec = np.array([int(v) for v in SEP_DEC.split()])
H = 7
for name, s in (("Feb-Dec", x), ("Sep-Dec", rec)):
    d = s[H:] - s[:-H]
    b, a = np.polyfit(s[:-H], s[H:], 1)
    r = s[H:] - (a + b * s[:-H])
    print(name, "n", len(s), "mean", s.mean().round(2), "sd change", d.std().round(2),
          "slope", b.round(2), "pred from 41:", (a + b * 41).round(2), "resid sd", r.std().round(2))
    print("  change dist", {int(k): round(float((d == k).mean()), 3) for k in np.unique(d)})
    m = s[:-H] <= 41
    v = s[H:][m]
    print("  outcome given start<=41, n", len(v), {int(k): round(float((v == k).mean()), 3) for k in np.unique(v)})
    m = s[:-H] == 41
    v = s[H:][m]
    print("  outcome given start==41, n", len(v), {int(k): round(float((v == k).mean()), 3) for k in np.unique(v)})
