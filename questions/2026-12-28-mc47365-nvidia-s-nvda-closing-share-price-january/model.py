"""NVDA 8 Jan 2027 close: realised vol, past 9-session moves, fat-tailed path simulation."""
import numpy as np

# Closes, stockanalysis.com history table, 2026-10-15 .. 2026-12-24 (oldest first)
C = np.array([
    217.23, 214.13, 217.09, 216.47, 221.97, 212.21, 210.96, 216.00, 217.94, 215.38,
    213.66, 204.64, 202.06, 206.69, 200.13, 181.60, 186.64, 178.67, 168.89, 173.73,
    166.19, 162.85, 156.14, 155.46, 150.96, 145.98, 125.53, 165.05, 155.38, 149.30,
    150.49, 152.55, 156.67, 151.72, 150.57, 138.81, 130.87, 129.86, 132.82, 125.57,
    127.53, 123.62, 119.22, 123.28, 137.77, 141.22, 141.44, 134.93, 140.81, 141.83])
r = np.diff(np.log(C))
for n in (5, 10, 15, 20, 49):
    print(f"last {n}: daily sd {r[-n:].std(ddof=1):.4f}  ann {r[-n:].std(ddof=1)*252**.5:.2f}")
m9 = np.log(C[9:] / C[:-9])
print("9-session moves since Nov 24:", np.round(m9[-13:], 3), "median abs", np.median(abs(m9[-13:])))

rng = np.random.default_rng(1)
N = 400_000
q = [1, 5, 10, 25, 50, 75, 90, 95, 99]
START = 137.8  # pre-market, 2026-12-28 ~06:10 ET
for iv in (0.45, 0.50, 0.55, 0.60, 0.70):
    # sd uncertain (lognormal 20%), Student-t daily shocks scaled to unit variance
    s = iv / 252**.5 * np.exp(rng.normal(0, .20, N))
    t = rng.standard_t(4, (N, 9)) / 2**.5
    p = START * np.exp((t * s[:, None]).sum(1))
    print(iv, np.round(np.percentile(p, q), 1))
