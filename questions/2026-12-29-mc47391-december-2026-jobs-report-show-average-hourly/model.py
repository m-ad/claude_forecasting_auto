"""AHE growth by the weekday of the 12th (survey-week position), final data from FRED."""
from datetime import date
import numpy as np

V = """24.59 24.66 24.63 24.74 24.79 24.85 24.89 24.97 24.97 25.01 25.10 25.11 25.20 25.25 25.25
25.37 25.38 25.45 25.53 25.58 25.62 25.69 25.71 25.77 25.90 25.90 25.93 26.00 26.07 26.11 26.18 26.21
26.26 26.35 26.37 26.49 26.50 26.54 26.63 26.72 26.74 26.85 26.91 26.98 27.03 27.10 27.21 27.32 27.37
27.44 27.56 27.59 27.69 27.77 27.79 27.88 27.97 28.03 28.14 28.16 28.24 28.34 28.38 28.43 28.54 28.73
30.04 29.72 29.38 29.39 29.49 29.51 29.54 29.64 29.91 29.93 30.05 30.03 30.22 30.41 30.54 30.66 30.78
30.98 31.14 31.23 31.39 31.60 31.64 31.80 31.96 32.10 32.19 32.34 32.44 32.57 32.70 32.82 32.94 33.02
33.15 33.27 33.43 33.50 33.69 33.85 33.89 34.01 34.08 34.17 34.29 34.47 34.52 34.65 34.76 34.89 35.01
35.08 35.22 35.34 35.46 35.60 35.69 35.84 35.94 36.11 36.12 36.28 36.36 36.47 36.62 36.70 36.85 37.00
37.02 37.15 37.27 37.35 37.41 37.49 37.59 37.64 37.76 37.88 38.02 38.10"""
v = np.array([float(x) for x in V.split()])
d = [date(2014 + (9 + i) // 12, (9 + i) % 12 + 1, 12) for i in range(len(v))]
assert d[-1] == date(2026, 11, 12)
g = np.diff(np.log(v)) * 100
rows = []
for i in range(1, len(v)):
    if date(2020, 3, 1) <= d[i] <= date(2021, 4, 1):
        continue
    lo, hi = max(0, i - 7), min(len(g), i + 6)
    trend = np.median(g[lo:hi])
    rows.append((d[i], g[i - 1], g[i - 1] - trend))
for wd in range(7):
    r = [x for x in rows if x[0].weekday() == wd]
    print("Mon Tue Wed Thu Fri Sat Sun".split()[wd], len(r), "dev from trend %.3f" % np.mean([x[2] for x in r]),
          "sd %.3f" % np.std([x[2] for x in r]))
print("Sat:", [(str(x[0])[:7], round(x[1], 2), round(x[2], 2)) for x in rows if x[0].weekday() == 5])
print("Dec:", [(str(x[0])[:7], round(x[1], 2), round(x[2], 2)) for x in rows if x[0].month == 12])
rng = np.random.default_rng(0)
base = 37.02
for mu in (0.19, 0.21, 0.23, 0.25, 0.27):
    for sd in (0.10, 0.12):  # change incl. Nov revision
        lev = np.round(38.10 * (1 + rng.normal(mu, sd, 400000) / 100), 2)
        yoy = np.round((lev / base - 1) * 100 + 1e-9, 1)
        print(mu, sd, "P(YES)=%.3f" % np.mean(yoy <= 3.1))
