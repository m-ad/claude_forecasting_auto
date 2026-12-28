"""Estonia's published rate is a centred 3-month LFS average (last month nowcast).

Back out the underlying single-month rates with a level + noise state-space model,
then predict the first print for 2026-11 = avg(Oct, Nov, nowcast Dec).
"""
import re
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

src = (Path(__file__).parent / "model.py").read_text()
EE = np.array([float(x) for x in re.findall(r"\d\.\d", src.split("EE = np.array([")[1].split("])")[0])])
y = EE[:-1]  # through 2026-09: those averages rest on observed LFS months only
T = len(y)
N = T + 3  # months 2017-12 .. 2026-11 (index i+1 is the month of y[i])


def cov(sl: float, sn: float) -> np.ndarray:
    """Prior covariance of the monthly rates: random-walk level plus white noise."""
    idx = np.arange(N) + 1
    return 25.0 + sl**2 * np.minimum.outer(idx, idx) + sn**2 * np.eye(N)


A = np.zeros((T, N))
for i in range(T):
    A[i, i:i + 3] = 1 / 3
R = 0.03**2 * np.eye(T)


def nll(p: np.ndarray) -> float:
    S = A @ cov(*np.exp(p)) @ A.T + R
    r = y - 6.5
    return 0.5 * (np.linalg.slogdet(S)[1] + r @ np.linalg.solve(S, r))


best = min((minimize(nll, np.log(s), method="Nelder-Mead") for s in ((0.3, 0.8), (0.5, 0.3))),
           key=lambda z: z.fun)
sl, sn = np.exp(best.x)
print("level sd", sl.round(3), "month noise sd", sn.round(3))
K = cov(sl, sn)
G = K @ A.T @ np.linalg.inv(A @ K @ A.T + R)
mu = 6.5 + G @ (y - 6.5)
V = K - G @ A @ K
print("implied months Jan..Nov 2026", mu[-11:].round(2))
print("their sd", np.sqrt(np.diag(V))[-11:].round(2))

rng = np.random.default_rng(2)
X = rng.multivariate_normal(mu, V, size=300_000)
sep, oct_, nov = X[:, -3], X[:, -2], X[:, -1]
oct_rev = (sep + oct_ + nov) / 3
print("Oct revised: mean", oct_rev.mean().round(2), "sd", oct_rev.std().round(2))
# Eurostat's nowcast: new month = previous month's average + small step
# (first-print steps in 2026: -0.1, 0, 0, 0, 0, 0.1, 0.2, 0.1)
steps = np.array([-0.1, 0, 0, 0, 0, 0.1, 0.2, 0.1])
ee = np.round(oct_rev + rng.choice(steps, len(X)), 1)
for m, s in ((8.3, 0.12), (8.35, 0.15), (8.25, 0.12)):
    fr = np.round(m + rng.normal(0, s, len(X)), 1)
    print("FR mean", m, "sd", s, "P(EE>FR)", (ee > fr + 1e-6).mean().round(3),
          "tie", (abs(ee - fr) < 1e-6).mean().round(3))

# One-step backtest of the same idea: predict y[t] from y[:t], all else equal
err, rw = [], []
for t in range(60, T):
    S = A[:t] @ K @ A[:t].T + R[:t, :t]
    w = np.linalg.solve(S, y[:t] - 6.5)
    err.append(y[t] - (6.5 + A[t] @ K @ A[:t].T @ w))
    rw.append(y[t] - y[t - 1])
err, rw = np.array(err), np.array(rw)
print("one-step RMSE model", np.sqrt((err**2).mean()).round(3), "random walk",
      np.sqrt((rw**2).mean()).round(3), "n", len(err))
