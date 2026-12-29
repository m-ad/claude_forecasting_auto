"""Empirical two-release changes in the Baker Hughes US oil rig count, 2026."""
import numpy as np

# Weekly oil-directed count, 9 Jan 2026 .. 23 Dec 2026 (AOGR / MQL5 tables)
S = np.array([
    409, 410, 411, 411, 412, 409, 409, 407, 411, 412, 414, 409, 411, 411, 410,
    407, 408, 410, 415, 425, 429, 431, 433, 433, 440, 445, 445, 452, 450, 451,
    454, 455, 452, 447, 449, 450, 452, 455, 456, 462, 459, 460, 462, 463, 463,
    469, 470, 470, 472, 476, 477])

for name, s in (("2026", S), ("since 5 Jun", S[21:]), ("since 7 Aug", S[30:])):
    d1, d2 = np.diff(s), s[2:] - s[:-2]
    print(name, "n1", len(d1), "mean", d1.mean().round(2), "sd", d1.std(ddof=1).round(2),
          "| 2-step n", len(d2), "mean", d2.mean().round(2), "sd", d2.std(ddof=1).round(2),
          "pct", np.percentile(d2, [5, 10, 25, 50, 75, 90, 95]))
