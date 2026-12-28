"""Monte Carlo for advance SA initial claims, week ending 2027-01-02 (thousands)."""
import numpy as np

rng = np.random.default_rng(0)
n = 400_000
FACTOR = 1.404  # BLS published factor for w/e 2027-01-02
# Route A: year-ago advance NSA (300.86) times the y/y ratio (Dec 5 0.847, Dec 12 0.817, Dec 19 0.828,
# Nov 0.88-0.92; December readings are depressed by the state outages).
a = 300.86 * rng.normal(0.850, 0.035, n) / FACTOR
# Route B: last print 181 plus the 2-week change (11 seasons: median about -7, SD ~12 on a ~215 base),
# shrunk toward 0 because the factors were re-estimated in March 2026.
b = 181 + rng.normal(-3, 9.5, n)
base = np.where(rng.random(n) < 0.5, a, b)
# Outages: normalisation of offline states plus backlog; judgemental, right-skewed.
catchup = rng.gamma(1.3, 5.0, n)
x = np.round(base + catchup)
print({p: float(np.percentile(x, p)) for p in (5, 10, 25, 50, 75, 90, 95)})
print("route A median", np.median(a), "route B median", np.median(b))
