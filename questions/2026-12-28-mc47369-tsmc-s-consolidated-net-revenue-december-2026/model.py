"""Backtest three predictors of a quarter's third-month TSMC revenue, then apply to Dec 2026."""
import numpy as np

M = [215.785, 181.648, 195.211, 236.021, 229.620, 207.869, 256.953, 250.866, 251.873,
     314.240, 276.058, 278.163, 293.288, 260.009, 285.957, 349.567, 320.516, 263.709,
     323.166, 335.772, 330.980, 367.473, 343.614, 335.003, 401.255, 317.657, 415.191,
     410.726, 416.975, 442.680, 467.580, 514.806, 511.857]
Q = ["1Q24", "2Q24", "3Q24", "4Q24", "1Q25", "2Q25", "3Q25", "4Q25", "1Q26", "2Q26", "3Q26"]
MID = np.array([18.4, 20.0, 22.8, 26.5, 25.4, 28.8, 32.4, 32.8, 35.2, 39.6, 45.2])
FX = np.array([31.40, 32.35, 32.32, 32.30, 32.88, 31.05, 29.91, 31.01, 31.59, 31.60, 31.98])
m = np.array(M).reshape(-1, 3)
two, third = m[:, 0] + m[:, 1], m[:, 2]
x = two / FX / MID          # first two months as a share of the US$ midpoint
beat = m.sum(1) / FX / MID - 1
share3 = third / m.sum(1)
print("qtr   x(2m/mid) beat  share3  M3/M2  M3/avg(M1,M2)")
for i, q in enumerate(Q):
    print(q, f"{x[i]:.3f} {beat[i]:+.3f} {share3[i]:.3f} {third[i]/m[i,1]:.3f} {third[i]/(two[i]/2):.3f}")

two26 = 586.890 + 561.907
usd2 = 586.890 / 32.182 + 561.907 / 32.881
x26 = usd2 / 53.3
print("x26", x26, "usd2", usd2)

# Leave-one-out misses, percent of the third month
def loo(kind: str) -> np.ndarray:
    out = []
    for i in range(len(Q)):
        k = np.arange(len(Q)) != i
        if kind == "guid":
            p = MID[i] * (1 + beat[k].mean()) * FX[i] - two[i]
        elif kind == "guid+x":
            b = np.polyfit(x[k], beat[k], 1)
            p = MID[i] * (1 + np.polyval(b, x[i])) * FX[i] - two[i]
        elif kind == "share":
            s = share3[k].mean()
            p = two[i] * s / (1 - s)
        else:
            r = (third[k] / m[k, 1]).mean()
            p = m[i, 1] * r
        out.append(third[i] / p - 1)
    return np.array(out)

for kind in ("guid", "guid+x", "share", "mom"):
    e = loo(kind)
    print(kind, "misses %", np.round(100 * e, 1), "MAE", round(100 * abs(e).mean(), 1),
          "RMSE", round(100 * np.sqrt((e**2).mean()), 1))

b = np.polyfit(x, beat, 1)
bx = np.polyval(b, x26)
for name, q in (("mid", 53.3), ("mean beat", 53.3 * (1 + beat.mean())), ("reg on x", 53.3 * (1 + bx))):
    print(name, round(q, 2), "Dec NT$", round((q - usd2) * 33.05, 1))
s = share3.mean()
print("share", s, "Dec", two26 * s / (1 - s), "slope", b)
