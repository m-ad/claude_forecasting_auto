"""Monte Carlo for the Nov 2026 preliminary real wage (MHLW), built from pay components.

The November preliminary misses late winter-bonus reports, but its year-earlier
base is the *final* figure, so special earnings must be modelled as
(final growth) x (preliminary capture ratio) rather than extrapolated.
"""
import numpy as np

rng = np.random.default_rng(1)
N = 400_000

BASE_TOTAL, BASE_SPECIAL = 313_531, 22_915  # Nov 2025 final, yen
BASE_REGULAR = BASE_TOTAL - BASE_SPECIAL

# Prelim yen; the final yen is backed out of the next year's prelim y/y.
pre = {2022: 14_779, 2023: 16_362, 2024: 20_091, 2025: 19_293}
fin = {2022: 16_362 / 0.868, 2023: 16_362 / 0.868 * 0.961,
       2024: 19_293 / 0.83, 2025: 22_915}
ratios = {y: pre[y] / fin[y] for y in pre}
# 2019-2021 from the prelim and final special y/y (JIL): (1+prelim)/(1+final).
ratios |= {2019: 0.961 / 1.036, 2020: 0.771 / 0.872, 2021: 0.921 / 1.069}
print("capture ratios", {y: round(r, 3) for y, r in ratios.items()},
      "mean", round(np.mean(list(ratios.values())), 3))

capture = np.mean(list(ratios.values())) + 0.045 * rng.standard_t(6, N)
growth = 0.04 + 0.085 * rng.standard_t(6, N)
special = BASE_SPECIAL * (1 + growth) * capture
regular = BASE_REGULAR * (1 + 0.0395 + 0.004 * rng.standard_t(8, N))
nominal = (special + regular) / BASE_TOTAL - 1
deflator = 0.0295 + rng.normal(0, 0.0004, N)
real = np.round(((1 + nominal) / (1 + deflator) - 1) * 100, 1)
q = [5, 10, 25, 50, 75, 90, 95]
print("special y/y", np.percentile((special / BASE_SPECIAL - 1) * 100, q).round(1))
print("nominal y/y", np.percentile(nominal * 100, q).round(2))
print("real y/y   ", np.percentile(real, q).round(2))
print("P(real>0)", (real > 0).mean().round(3), "P(>=0.8)", (real >= 0.8).mean().round(3))
