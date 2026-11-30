"""Empirical 10-day log-change distribution from the Alanchand archive (31 Oct - 29 Nov 2026)."""
import numpy as np

# Alanchand archive, oldest first (fetched 2026-11-30)
p = np.array([2716000, 2725000, 2727000, 2739000, 2677000, 2689000, 2682000, 2667000, 2662000,
              2649000, 2616000, 2649000, 2702000, 2723500, 2695000, 2674000, 2693000, 2674000,
              2670000, 2714000, 2746000, 2704000, 2687000, 2747000, 2849000, 2951000, 2939000,
              2945000, 2999000, 3034000], dtype=float)
r = np.diff(np.log(p))
print("daily sd", r.std(ddof=1), "mean", r.mean())
ten = np.log(p[10:] / p[:-10])
print("10d changes %:", np.round(100 * (np.exp(ten) - 1), 1))
# Long-run drift 2026: 1.351M (1 Jan) -> 2.99M (30 Nov), 333 days
mu10 = np.log(2.99 / 1.351) / 333 * 10
print("long-run 10d drift %", 100 * mu10)
start = 2990000
rng = np.random.default_rng(0)
sd10 = 0.065  # fat-tailed: student-t df=4 scaled
n = 200000
t = rng.standard_t(4, n) / np.sqrt(4 / 2)
x = start * np.exp(0.02 + sd10 * t)
print({q: int(np.percentile(x, q)) for q in [5, 10, 25, 50, 75, 90, 95]})
