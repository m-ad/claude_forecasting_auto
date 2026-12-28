"""TVL(Jan 7) = weETH-like units x ETH price. Data fetched 2026-12-28 (DefiLlama, Coinbase)."""
import numpy as np

# Daily, 2026-11-23 .. 2026-12-28; ETH = daily open (00:00 UTC), last = live price.
TVL = np.array([98.838, 116.358, 133.543, 170.564, 180.397, 187.116, 192.854, 182.605, 190.740,
                240.864, 262.946, 258.341, 232.496, 217.451, 232.248, 239.310, 245.793, 289.899,
                328.592, 320.356, 320.516, 323.300, 309.185, 341.178, 360.736, 381.256, 375.506,
                375.500, 375.498, 390.340, 400.963, 398.336, 405.521, 411.148, 409.564, 403.740])
ETH = np.array([1721.8, 1708.33, 1677.64, 1690.36, 1687.2, 1660.84, 1645.92, 1654.08, 1663.5,
                1661.82, 1645, 1611.56, 1413.32, 1328.16, 1430.82, 1441.73, 1428, 1509.84,
                1448.34, 1448.84, 1457.77, 1468.95, 1383.43, 1379.03, 1359.04, 1435.57, 1514.7,
                1562.99, 1540.15, 1485.32, 1545.18, 1524.45, 1560.11, 1588.01, 1578.12, 1557.24])
assert len(TVL) == len(ETH) == 36
units = TVL / ETH * 1000
print("units (k ETH):", units.round(1))
print("10d unit change %:", ((units[10:] / units[:-10] - 1) * 100).round(1))
print("10d TVL change %:", ((TVL[10:] / TVL[:-10] - 1) * 100).round(1))

rng = np.random.default_rng(1)
n = 400_000
# ETH: DVOL ~68 % shaved to 62 % for realised-vs-implied; Student t tails; 9.5 days.
z = rng.standard_t(5, n) / np.sqrt(5 / 3)
eth = np.exp(z * 0.62 * np.sqrt(9.5 / 365))
# Units: plateau 62 % / further inflow 23 % / outflow 15 % (judgement: units flat since
# Dec 17, constant reward budget funded until Jan 7 19:00 UTC, no announced catalyst).
r = rng.random(n)
u = np.where(r < 0.62, rng.normal(0.005, 0.025, n),
             np.where(r < 0.85,rng.gamma(1.6, 0.075, n) + 0.02,
                      -(rng.gamma(1.3, 0.11, n) + 0.02)))
out = 403.5 * (0.05 + 0.95 * eth) * np.exp(u)
for p in (2, 5, 10, 25, 50, 75, 90, 95, 98):
    print(p, round(float(np.percentile(out, p)), 1))
print("P(<150)", (out < 150).mean(), "P(>800)", (out > 800).mean())
