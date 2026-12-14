"""Monte Carlo for the Eurojackpot Spieleinsatz on Fri 25 Dec 2026.

Jackpot path over 15/18/22 Dec, then the stake on 25 Dec from a Friday
stake-vs-jackpot line (2026 reference draws) times a Christmas-Day factor.
"""
import numpy as np

rng = np.random.default_rng(1)
N = 200_000
P_CL1 = 1 / 139_838_160

# stakes (M EUR) for the three intermediate draws if jackpot keeps rolling
J = np.full(N, 37.0)
for wd in ["tue", "fri", "tue"]:
    base = 37.0 + 0.30 * J if wd == "fri" else 26.0 + 0.25 * J
    stake = base * rng.lognormal(0, 0.06, N)
    lines = stake * 1e6 / 2
    won = rng.random(N) < 1 - np.exp(-lines * P_CL1)
    # rollover increment ~ 14 % of stake (fits 8->11 Dec +7.5, 11->15 Dec +6)
    J = np.where(won, 10.0, J + 0.18 * stake * rng.lognormal(0, 0.2, N))
J = np.minimum(J, 120.0)

normal_fri = (37.0 + 0.30 * J) * rng.lognormal(0, 0.06, N)
# Christmas Day: retail closed in most of the 19 countries; online, subscriptions
# and advance purchases remain. Factor uncertain -> wide.
xmas = rng.normal(HOL := 0.87, 0.11, N).clip(0.55, 1.15)
y = normal_fri * xmas
print("P(no win before 25 Dec)", np.mean(J > 10.5).round(3), "median J", np.median(J).round(1))
for q in [5, 10, 25, 50, 75, 90, 95]:
    print(q, np.percentile(y, q).round(2))
