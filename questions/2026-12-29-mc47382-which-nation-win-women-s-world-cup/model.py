"""Monte Carlo of the Val di Fassa downhill from judgemental mean time gaps.

Means (seconds behind a notional best run) are hand-shrunk from the two March 2026
Val di Fassa downhills and the two December 2026 Beaver Creek downhills.
"""
import numpy as np

ATHLETES: dict[str, tuple[str, float]] = {
    "Huetter": ("AUT", 0.33), "Raedler": ("AUT", 0.68), "Ortlieb": ("AUT", 0.98),
    "Haaser": ("AUT", 1.0), "Venier": ("AUT", 1.0), "Puchner": ("AUT", 1.05),
    "Pirovano": ("ITA", 0.40), "Goggia": ("ITA", 0.52), "Bassino": ("ITA", 0.85),
    "NicolDelago": ("ITA", 0.88), "Curtoni": ("ITA", 0.90), "NadiaDelago": ("ITA", 1.05),
    "Melesi": ("ITA", 1.1), "Aicher": ("GER", 0.65), "Weidle": ("GER", 0.72),
    "Ledecka": ("CZE", 0.58), "Suter": ("SUI", 0.62), "Blanc": ("SUI", 1.0),
    "Flury": ("SUI", 1.05), "Johnson": ("USA", 0.75), "Mollin": ("USA", 0.88),
    "Macuga": ("USA", 0.90), "Wright": ("USA", 0.95), "Wiles": ("USA", 0.92),
    "Lie": ("OTH", 0.85), "Stuhec": ("OTH", 0.9), "Monsen": ("OTH", 1.0),
    "Miradoli": ("OTH", 1.05),
}
rng = np.random.default_rng(1)
N = 200_000
names = list(ATHLETES)
mu = np.array([ATHLETES[n][1] for n in names])
nat = np.array([ATHLETES[n][0] for n in names])
for sd in (0.35, 0.42, 0.50):
    t = mu + rng.normal(0, sd, (N, len(mu)))
    t[rng.random(t.shape) < 0.07] = 99  # did not finish / big mistake / absent
    p = np.bincount(t.argmin(1), minlength=len(mu)) / N
    print(sd, {k: round(float(p[nat == k].sum()), 3) for k in dict.fromkeys(nat)})
    print("   ", {names[i]: round(float(p[i]), 3) for i in np.argsort(-p)[:9]})
