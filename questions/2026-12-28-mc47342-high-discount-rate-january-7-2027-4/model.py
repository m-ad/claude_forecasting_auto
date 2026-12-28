"""Forward implied by same-day 4- and 8-week bills vs the 4-week auction four weeks later."""
import numpy as np

# (label, 8wk rate at t, 4wk rate at t, realised 4wk rate of the same maturity 4 weeks later)
PAIRS = [
    ("07-16", 3.650, 3.660, 3.625), ("07-23", 3.795, 3.730, 3.640),
    ("07-30", 3.675, 3.630, 3.650), ("08-06", 3.710, 3.640, 3.700),
    ("08-13", 3.665, 3.625, 3.775), ("08-20", 3.655, 3.640, 3.820),
    ("08-27", 3.670, 3.650, 3.850), ("09-03", 3.750, 3.700, 3.890),
    ("09-10", 3.845, 3.775, 3.980), ("09-17", 3.920, 3.820, 4.000),
    ("10-08", 3.980, 3.980, 3.890), ("10-15", 4.050, 4.000, 3.955),
    ("11-05", 3.975, 3.890, 4.100), ("11-12", 4.080, 3.955, 4.105),
    ("11-19", 4.110, 4.050, 4.135), ("11-25", 4.120, 4.115, 4.165),
]
miss = np.array([100 * (r - (2 * e - f)) for _, e, f, r in PAIRS])
for (d, e, f, r), m in zip(PAIRS, miss):
    print(d, f"fwd {2*e-f:.3f} realised {r:.3f} miss {m:+.1f}bp")
print("mean", miss.mean().round(1), "sd", miss.std(ddof=1).round(1), "last4", miss[-4:].mean().round(1))

# Target bill: 12 Jan - 9 Feb; a 27 Jan hike is effective 28 Jan -> 12 of 28 days.
hike = 25 * 0.87
print("hike premium bp", hike * 12 / 28)
for name, rate, days, post in [("4wk", 4.165, 28, 0), ("6wk", 4.23, 42, 7), ("8wk", 4.295, 56, 26)]:
    base = rate - hike / 100 * post / days
    print(name, "no-hike base", round(base, 3), "-> target", round(base + hike * 12 / 28 / 100, 3))
print("forward from 10 Dec pair", 2 * 4.200 - 4.105)

rng = np.random.default_rng(1)
n = 400_000
base = rng.normal(4.172, 0.028, n)                 # level after the turn of the year
odds = np.clip(rng.normal(0.86, 0.08, n), 0, 1.15)  # hike odds on 7 January
x = base + 0.25 * odds * 12 / 28 + 0.022 * rng.standard_t(4, n)
print(np.percentile(np.round(x / 0.005) * 0.005, [5, 10, 25, 50, 75, 90, 95]).round(3))
