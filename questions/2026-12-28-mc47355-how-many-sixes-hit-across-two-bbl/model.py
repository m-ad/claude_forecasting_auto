"""Monte Carlo for total sixes: MCG match + Gabba match (gamma-Poisson)."""
import numpy as np

rng = np.random.default_rng(0)
N = 400_000


def match(mean: float, mean_sd: float, k: float, p_none: float, p_short: float) -> np.ndarray:
    """Sixes in one match; k is the negative-binomial dispersion."""
    m = np.clip(rng.normal(mean, mean_sd, N), 2, None)
    lam = rng.gamma(k, m / k)
    u = rng.random(N)
    # Shortened games lose balls but are batted more aggressively.
    f = np.where(u < p_none, 0.0, np.where(u < p_none + p_short, rng.uniform(0.35, 0.95, N), 1.0))
    return rng.poisson(lam * f)


mcg = match(7.6, 0.9, 8.0, 0.015, 0.05)
gab = match(13.2, 1.3, 9.0, 0.03, 0.08)
t = mcg + gab
for name, x in (("mcg", mcg), ("gabba", gab), ("total", t)):
    print(name, round(x.mean(), 1), round(x.std(), 1), np.percentile(x, [5, 10, 25, 50, 75, 90, 95]))
print({c: round(float((t <= c).mean()), 3) for c in range(8, 36)}, "P(>50)", (t > 50).mean())
