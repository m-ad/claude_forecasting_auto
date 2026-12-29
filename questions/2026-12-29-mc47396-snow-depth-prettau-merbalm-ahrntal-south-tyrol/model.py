"""Monte Carlo: depth on 8 Jan = depth now - settlement of old pack + net new snow."""

import numpy as np

# Ensemble member snowfall totals, 31 Dec-7 Jan, in cm (Open-Meteo: 0.7 cm per mm water).
ECMWF = [29.2, 30.4, 22.1, 49.2, 22.1, 38.1, 33.5, 37.3, 35.2, 35.6, 24.1, 33.2, 15.7, 12.4,
         36.1, 22.9, 12.0, 33.7, 17.1, 27.8, 22.8, 27.5, 37.5, 28.6, 39.6, 25.2, 27.5, 22.3,
         28.7, 28.0, 48.9, 83.8, 30.4, 32.6, 52.1, 25.9, 39.4, 24.3, 26.4, 25.3, 35.0, 42.0,
         33.3, 22.5, 23.2, 30.2, 38.7, 17.6, 43.5, 46.3, 35.8]
GFS = [23.4, 35.4, 19.8, 32.8, 26.3, 40.4, 20.0, 38.2, 28.1, 25.3, 20.3, 38.9, 24.9, 31.9,
       27.7, 24.9, 22.5, 25.5, 20.2, 20.0, 32.7, 39.6, 24.3, 34.6, 27.3, 27.0, 26.7, 27.0,
       23.5, 15.3, 24.6]
rng = np.random.default_rng(1)
n = 200_000
mm = np.where(rng.random(n) < 0.6, rng.choice(ECMWF, n), rng.choice(GFS, n)) / 0.7
mm *= rng.lognormal(0, 0.25, n)  # local precipitation error beyond ensemble spread
net = np.clip(rng.normal(0.74, 0.15, n), 0.3, 1.2)  # cm left on 8 Jan per mm (judgement)
settle = rng.normal(13, 3.5, n)  # old pack loses 2-3 cm/day now, slowing (judgement)
depth = 107.5 - settle + net * mm + rng.normal(0, 3, n)
print({p: round(float(np.percentile(depth, p)), 1) for p in (5, 10, 25, 50, 75, 90, 95)})

# Same station, 10-day windows: (model mm, observed change in cm)
w = np.array([[40.8, 23.1], [63, 24.5], [67.5, 36.2], [79, 75.9], [126, 83.8]])
b, a = np.polyfit(w[:, 0], w[:, 1], 1)
res = w[:, 1] - (a + b * w[:, 0])
print("fit", round(a, 1), round(b, 2), "residuals", res.round(1), "at 42 mm", round(a + b * 42, 1))
