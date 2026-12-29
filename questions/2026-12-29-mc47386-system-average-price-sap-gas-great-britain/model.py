"""P(SAP on 7 Jan 2027 > 5.10 p/kWh) = front-month level x prompt discount."""
import numpy as np

KWH = 29.3071
sap = np.array([7.165, 7.157, 7.203, 7.095, 7.234, 7.094, 6.758, 6.718, 6.927, 6.633,
                6.471, 6.267, 6.228, 6.173, 6.010, 5.850, 5.788, 5.788, 5.641, 5.719,
                5.801, 5.842, 5.862, 5.582, 5.522, 5.195, 5.047, 4.847, 4.988, 5.066])
d = np.diff(np.log(sap))
print(f"daily log change: mean {d.mean():.4f}, sd {d.std(ddof=1):.4f}")
s11 = d.std(ddof=1) * np.sqrt(11)
print(f"driftless walk from 5.066, 11 days: sd {s11:.3f}")
rng = np.random.default_rng(1)
n = 400_000
rw = np.log(5.066) + s11 * rng.standard_t(5, n) / np.sqrt(5 / 3)
print(f"  P(>5.10) = {(rw > np.log(5.10)).mean():.3f}")
# Day-ahead over January contract on 1, 10, 21, 24 Dec (Prestige, Catalyst)
b = np.log(np.array([210 / 213.53, 180.5 / 186.87, 159.75 / 169.03, 149 / 164.04]))
print("prompt discounts", b.round(3), "mean", b.mean().round(3))
for fwd in (155, 159, 162, 165):
    for disc in (-0.03, -0.05, -0.08):
        # 6-7 trading days of front-month moves (~4 %/day) plus prompt-basis noise
        x = np.log(fwd / KWH) + disc + np.hypot(0.105, 0.05) * rng.standard_t(5, n) / np.sqrt(5 / 3)
        print(fwd, disc, f"median {np.exp(np.median(x)):.2f}, P(>5.10) = {(x > np.log(5.10)).mean():.3f}")
