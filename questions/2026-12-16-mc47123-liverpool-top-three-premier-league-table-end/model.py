"""Monte Carlo of the PL table at end of 26 Dec 2026 (MW16 + the seven MW17 games on 26 Dec).

Poisson goal model; lambdas eyeballed to match Kalshi/bookmaker 1X2 where available
(Liverpool v Spurs ~54/23/23). Tiebreak: points, GD, then random (GF unknown).
"""
import numpy as np

rng = np.random.default_rng(1)
N = 200_000
# pts, gd after MW15 (Vavel / sportnewsafrica, 2026-12-16)
table = {"ARS": (34, 13), "MCI": (28, 10), "BHA": (27, 17), "LIV": (26, 6), "BRE": (25, 15),
         "HUL": (24, 7), "LEE": (24, 7), "CHE": (23, 3), "AVL": (22, 4), "NEW": (22, 1),
         "BOU": (22, 0), "TOT": (20, 1), "FUL": (13, -5), "IPS": (12, -13), "COV": (15, -17),
         "MUN": (11, -13)}
fixtures = [  # MW16
    ("LIV", "TOT", 1.8, 1.0), ("HUL", "LIV", 1.2, 1.6), ("MCI", "HUL", 2.6, 0.6),
    ("BRE", "NEW", 1.5, 1.2), ("LEE", "FUL", 1.5, 1.0), ("BOU", "COV", 1.7, 1.0),
    ("BHA", "IPS", 2.2, 0.7), ("CHE", "AVL", 1.6, 1.2), ("ARS", "MUN", 2.2, 0.7),
    # MW17, 26 Dec only
    ("AVL", "LEE", 1.5, 1.1), ("FUL", "BHA", 1.1, 1.5), ("IPS", "BRE", 1.0, 1.6),
    ("TOT", "BOU", 1.4, 1.2), ("NEW", "MCI", 1.2, 1.6)]
teams = list(table)
idx = {t: i for i, t in enumerate(teams)}
pts = np.tile([table[t][0] for t in teams], (N, 1)).astype(float)
gd = np.tile([table[t][1] for t in teams], (N, 1)).astype(float)
for h, a, lh, la in fixtures:
    gh, ga = rng.poisson(lh, N), rng.poisson(la, N)
    i, j = idx[h], idx[a]
    pts[:, i] += np.where(gh > ga, 3, np.where(gh == ga, 1, 0))
    pts[:, j] += np.where(ga > gh, 3, np.where(gh == ga, 1, 0))
    gd[:, i] += gh - ga
    gd[:, j] += ga - gh
score = pts * 1000 + gd + rng.random((N, len(teams))) * 0.5
L = idx["LIV"]
above = (score > score[:, [L]]).sum(axis=1)
print("P(top3) =", (above <= 2).mean())
for k in range(6):
    print(k, "teams above:", (above == k).mean())
