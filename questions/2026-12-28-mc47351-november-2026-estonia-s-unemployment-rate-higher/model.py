"""Monte Carlo: P(EE Nov-2026 rate > FR Nov-2026 rate), both rounded to 0.1, tie = No."""
import numpy as np

# Eurostat une_rt_m, SA, EE, 2018-01..2026-10 (API, updated 2026-12-22)
EE = np.array([
    6.7, 6.7, 6.0, 5.2, 5.1, 5.1, 5.3, 5.2, 5.5, 5.1, 4.5, 4.3,
    4.4, 4.6, 4.7, 5.0, 5.1, 4.7, 4.2, 4.0, 4.3, 4.1, 4.2, 4.6,
    5.0, 5.1, 5.4, 6.3, 7.1, 8.0, 7.6, 7.6, 7.8, 7.9, 7.7, 7.1,
    7.4, 7.0, 6.6, 6.5, 6.8, 6.7, 6.3, 5.8, 5.5, 5.0, 5.2, 5.5,
    5.9, 5.5, 5.5, 5.5, 5.8, 6.0, 5.9, 5.6, 5.3, 5.3, 5.4, 5.3,
    5.2, 5.3, 5.9, 6.2, 6.8, 7.3, 7.6, 7.3, 6.4, 6.1, 6.3, 6.9,
    7.6, 7.7, 7.7, 7.7, 7.6, 7.6, 7.8, 7.5, 7.8, 7.4, 7.4, 7.8,
    7.8, 8.5, 8.2, 7.9, 7.8, 7.4, 7.9, 7.2, 7.1, 6.8, 6.4, 6.5,
    6.3, 7.0, 6.3, 6.5, 6.6, 6.9, 7.9, 7.9, 8.1, 8.2])
FR = np.array([
    7.3, 7.6, 7.6, 7.5, 7.6, 7.6, 7.7, 7.8, 7.9, 8.0, 8.0, 8.0,
    8.1, 8.2, 8.2, 8.3, 8.4, 8.3, 8.3, 8.2, 8.3, 8.3])

rng = np.random.default_rng(1)
d = np.round(np.diff(EE), 1)
f = np.round(np.diff(FR), 1)
print("EE diffs n", len(d), "sd", d.std().round(3), "mean abs", np.abs(d).mean().round(3))
for lo in (0.0, 0.1, 0.2, 0.3):
    print("EE change >=", lo, (d >= lo - 1e-9).mean().round(3),
          "since 2024:", (d[72:] >= lo - 1e-9).mean().round(3))
print("lag-1 autocorr of EE changes", np.corrcoef(d[1:], d[:-1])[0, 1].round(3))
m = np.round(d[:-1], 1) > 0
print("after a rise: P(>=0.2)", (d[1:][m] >= 0.19).mean().round(3), "n", m.sum(),
      "mean", d[1:][m].mean().round(3))
print("FR diffs", f, "sd", f.std().round(3))

n = 400_000
u = lambda: rng.uniform(-0.05, 0.05, n)
for drift in (-0.1, 0.0, 0.1):
    for fsd in (0.08, 0.13):
        ee = 8.2 + u() + rng.choice(d, n) + drift
        fr = 8.3 + u() + rng.normal(0.0, fsd, n)
        a, b = np.round(ee, 1), np.round(fr, 1)
        print("drift", drift, "fr_sd", fsd, "P(EE>FR)", (a > b + 1e-6).mean().round(3),
              "tie", (np.abs(a - b) < 1e-6).mean().round(3))
