"""Monte Carlo of SNX Q4 FY26 GAAP gross margin = (gross profit % of billings) / (1 - netting)."""
import numpy as np

rng = np.random.default_rng(1)
N = 400_000

# Guided netting vs actual, at guidance midpoints (press releases): the predictor's track record.
for q, rev, bil, act in [("Q4FY25", 16.9, 23.5, 28.6), ("Q1FY26", 15.5, 23.2, 33.4),
                         ("Q2FY26", 16.5, 25.1, 32.2), ("Q3FY26", 18.6, 27.7, 32.3)]:
    g = 100 * (1 - rev / bil)
    print(f"{q}: guided {g:.1f}, actual {act}, miss {act - g:+.1f}")
print(f"Q4FY26 guided: {100 * (1 - 22.2 / 31.9):.1f}")

print("GM grid: rows GP/billings, columns netting 29.5, 30.4, 31, 32.3")
for gp in (4.35, 4.40, 4.45, 4.50, 4.55, 4.60):
    print(gp, [round(gp / (1 - n), 2) for n in (0.295, 0.304, 0.31, 0.323)])

for name, gp_mu, net_mu in [("central", 4.47, 30.6), ("low netting", 4.47, 30.2),
                            ("netting stays 32", 4.47, 32.0), ("guidance GP", 4.55, 30.4),
                            ("mix worsens", 4.40, 30.6)]:
    gp = rng.normal(gp_mu, 0.12, N)
    net = rng.normal(net_mu, 1.1, N) / 100
    gm = gp / (1 - net)
    print(f"{name}: median {np.median(gm):.2f}, sd {gm.std():.2f}, P(<6.495) {np.mean(gm < 6.495):.2f}")

# Bottom-up (Endpoint, Advanced, Hyve): billings USD bn, GP % of billings, netting
b = np.array([11.4, 14.3, 7.6])
print("bottom-up GM", 100 * (b @ [0.048, 0.0445, 0.039]) / (b @ [0.90, 0.595, 0.55]),
      "netting", 1 - (b @ [0.90, 0.595, 0.55]) / b.sum())

# Guidance-implied: non-GAAP net income -> operating income (Q3 ratio) plus SG&A at Q3 level +/-
for sga in (680, 700, 720):
    oi = 736.4 / 455.9 * 474
    print("guidance-implied GM, SG&A", sga, round(100 * (oi + sga) / 22200, 2))
