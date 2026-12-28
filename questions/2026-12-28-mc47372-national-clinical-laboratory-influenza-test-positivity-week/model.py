"""Project national clinical-lab flu positivity to the week ending 2027-01-02.

Week 50 is nowcast from the ED-visit share (published through Dec 19); the two holiday
weeks are then stepped using what the same calendar weeks did in earlier seasons.
"""

import numpy as np

# Weekly positivity ending with the week nearest to Jan 2 (t), preceded by t-1, t-2, t-3.
SEASONS: dict[str, tuple[float, float, float, float]] = {
    "2016-17 (Jan 7)": (6.73, 10.56, 13.55, 13.16),
    "2017-18 (Jan 6)": (15.02, 22.51, 25.22, 25.00),
    "2018-19 (Jan 5)": (10.40, 14.30, 16.39, 12.16),
    "2019-20 (Jan 4)": (16.15, 22.54, 26.93, 23.49),
    "2022-23 (Dec 31)": (26.26, 24.46, 20.77, 14.89),
    "2023-24 (Dec 30)": (9.84, 13.45, 17.38, 18.27),
    "2023-24 (Jan 6)": (13.45, 17.38, 18.27, 13.79),
    "2024-25 (Jan 4)": (8.59, 14.17, 18.23, 18.21),
    "2025-26 (Jan 3)": (15.45, 25.58, 31.70, 24.69),
}

x = np.array([np.log(v[1] / v[0]) for v in SEASONS.values()])
y = np.array([np.log(v[3] / v[1]) for v in SEASONS.values()])
for name, a, b in zip(SEASONS, x, y):
    print(f"{name:18s} growth into Dec-19 week {np.exp(a):.2f}  two-week ratio {np.exp(b):.2f}")

errors = []
for i, name in enumerate(SEASONS):
    keep = np.arange(len(x)) != i
    slope, icpt = np.polyfit(x[keep], y[keep], 1)
    errors.append(y[i] - (icpt + slope * x[i]))
    print(f"LOO miss {name:18s} regression {errors[-1]:+.2f}  no-change {y[i]:+.2f}")
errors = np.array(errors)
print("LOO RMSE log", np.sqrt((errors**2).mean()), "median abs", np.median(abs(errors)))

slope, icpt = np.polyfit(x, y, 1)
rng = np.random.default_rng(1)
n = 200_000
wk50 = rng.normal(17.6, 0.8, n)  # ED share 4.20 / ED-to-positivity ratio of about 0.239
pred = icpt + slope * np.log(wk50 / 15.03)
print("regression ratio at 17.6:", np.exp(icpt + slope * np.log(17.6 / 15.03)))
for label, centre in (("regression", pred), ("no change", 0 * pred), ("blend", pred / 2)):
    draws = wk50 * np.exp(centre + 0.21 * rng.standard_t(6, n))
    print(label, np.round(np.percentile(draws, [5, 10, 25, 50, 75, 90, 95]), 1))
