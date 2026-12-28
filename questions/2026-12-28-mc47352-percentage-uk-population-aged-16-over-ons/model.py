"""Local-level-with-drift simulation of the ONS LGB share, 2019-2024 -> 2025."""
import numpy as np

rng = np.random.default_rng(0)
YEARS = np.arange(2017, 2025)
OBS = np.array([2.1, 2.2, 2.7, 3.1, 3.1, 3.3, 3.8, 3.7])

N = 400_000
# Published-value error: ~85k respondents, design effect ~2 -> SE ~0.09-0.10 pp,
# plus year-specific non-response composition noise.
se = rng.uniform(0.08, 0.16, N)
drift = rng.normal(0.18, 0.10, N)  # pp/yr, prior from 2012-2024 changes
q = rng.uniform(0.03, 0.12, N)     # true-level innovations beyond drift
m = np.full(N, OBS[0]); p = se**2
ll = np.zeros(N)
for y in OBS[1:]:
    m = m + drift; p = p + q**2
    s = p + se**2
    ll += -0.5 * (np.log(s) + (y - m) ** 2 / s)
    k = p / s
    m = m + k * (y - m); p = (1 - k) * p
w = np.exp(ll - ll.max()); w /= w.sum()
idx = rng.choice(N, N, p=w)
for label, damp in [("trend continues", 1.0), ("half trend", 0.5), ("no trend", 0.0)]:
    x = m[idx] + damp * drift[idx] + rng.normal(0, np.sqrt(p[idx] + q[idx] ** 2 + se[idx] ** 2))
    r = np.round(x, 1)
    print(label, "median", round(float(np.median(x)), 3), "sd", round(float(x.std()), 3),
          {float(v): round(float((r == v).mean()), 3) for v in np.unique(r) if (r == v).mean() > 0.005})
