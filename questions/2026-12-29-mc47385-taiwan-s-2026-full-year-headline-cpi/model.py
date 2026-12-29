"""Which December 2026 CPI print makes the published full-year figure >= 2.09%?

The published year-to-date figure (2.04%) is rounded, so the 11 published monthly y/y rates
carry extra information on the unrounded value. We sample 2025 index levels consistent with
published data, then 2026 levels consistent with every published y/y, m/m and average.
"""
import numpy as np

rng = np.random.default_rng(1)
N = 400_000
YOY = np.array([0.71, 1.75, 1.20, 1.72, 2.19, 2.56, 2.52, 2.05, 2.76, 2.35, 2.53])
MOM25 = {7: 0.37, 8: 0.46, 9: -0.23, 10: 0.46, 11: -0.15, 12: 0.07}

lev = np.zeros((N, 13))
lev[:, 12] = 110.25
for m in range(12, 6, -1):
    lev[:, m - 1] = np.round(lev[:, m] / (1 + (MOM25[m] + rng.uniform(-.005, .005, N)) / 100), 2)
# Jan-May: only their sum matters much; fix it from the published 2025 average (109.60).
rest = 12 * (109.60 + rng.uniform(-.005, .005, N)) - lev[:, 6:].sum(1)
shape = rng.normal(0, 0.4, (N, 5))
shape -= shape.mean(1, keepdims=True)
lev[:, 1:6] = np.round(rest[:, None] / 5 + shape, 2)
l25 = lev[:, 1:]
l26 = np.round(l25[:, :11] * (1 + (YOY + rng.uniform(-.005, .005, (N, 11))) / 100), 2)
avg = l26.mean(1)
ok = (np.round(avg, 2) == 111.77) & (np.abs(l26[:, 10] - 112.95) < .006)
ok &= np.abs((np.round(avg, 2) / np.round(l25[:, :11].mean(1), 2) - 1) * 100 - 2.04) < .005001
print("accepted", ok.sum(), "unrounded Jan-Nov y/y",
      np.percentile((avg[ok] / l25[ok, :11].mean(1) - 1) * 100, [5, 50, 95]))
l25, l26 = l25[ok], l26[ok]
n = len(l25)


def full_year(dec: np.ndarray, rev: np.ndarray) -> np.ndarray:
    """Published full-year % from 2-decimal average indices (DGBAS convention)."""
    a26 = np.round((l26.sum(1) + rev + dec) / 12, 2)
    a25 = np.round(l25.mean(1), 2)
    return np.round((a26 / a25 - 1) * 100, 2)


for d in np.arange(112.95, 113.36, 0.03):
    p = (full_year(np.full(n, d), np.zeros(n)) >= 2.09 - 1e-9).mean()
    print(f"Dec {d:.2f} m/m {100*(d/112.95-1):+.2f} y/y {100*(d/110.25-1):.2f}  P(YES)={p:.2f}")
for mu in (0.04, 0.08, 0.12):
    for sd in (0.10, 0.13, 0.16):
        dec = np.round(112.95 * (1 + rng.normal(mu, sd, n) / 100), 2)
        rev = rng.normal(0.01, 0.05, n)  # summed revision to Sep-Nov levels
        print(mu, sd, round((full_year(dec, rev) >= 2.09 - 1e-9).mean(), 3))
