"""Backtest simple predictors of real y/y household spending (Family Income and Expenditure Survey)."""
import numpy as np

# Oct 2024 .. Oct 2026, real y/y, Table 1 of the October 2026 report
yy = np.array([-1.3, -.4, 2.7, .8, -.5, 2.1, -.1, 4.7, 1.3, 1.4, 2.3, 1.8, -3.0, 2.9, -2.6,
               -1.1, -1.8, -2.9, -.5, -.4, -3.3, -3.6, -3.1, -6.8, -1.4])
# Oct 2025 .. Oct 2026 seasonally adjusted real index
sa = np.array([96.6, 102.1, 99.9, 97.2, 98.7, 97.4, 98.9, 102.4, 95.9, 96.4, 96.5, 93.8, 95.6])
BASE_NOV25 = 2.9
for k in (2, 3, 4, 5, 6):
    for b in (0.0, 0.5, 1.0):
        # two-year-stacked predictor: trailing mean y/y, minus b * excess of the base month's y/y
        errs = []
        for t in range(15 + 0, 25):
            if t - 12 - k < 0:
                continue
            p = yy[t - k:t].mean() - b * (yy[t - 12] - yy[t - 12 - k:t - 12].mean())
            errs.append(yy[t] - p)
        p = yy[-k:].mean() - b * (BASE_NOV25 - yy[25 - 12 - k:25 - 12].mean())
        e = np.array(errs)
        print(f"stack k={k} b={b}: Nov26={p:.1f} n={len(e)} bias={e.mean():.1f} MAE={abs(e).mean():.1f} RMSE={np.sqrt((e**2).mean()):.1f}")
for k in (1, 3, 5):
    e = np.array([(sa[t] / sa[t - k:t].mean() - 1) * 100 for t in range(k, 13)])
    p = (sa[-k:].mean() / 102.1 - 1) * 100
    print(f"SA level k={k}: Nov26={p:.1f} bias={e.mean():.1f} MAE={abs(e).mean():.1f} RMSE={np.sqrt((e**2).mean()):.1f}")
cons = np.array([3.8, -2.6, -3.5, -1.1, -1.6, 1.0, 2.1, -4.3, -2.0, .5, -3.7, .7])
print("consensus misses: mean", cons.mean().round(2), "MAE", abs(cons).mean().round(2), "RMSE", np.sqrt((cons**2).mean()).round(2))
