"""Monte Carlo of Taiwan's December 2026 trade balance (US$bn), three views of imports."""
import numpy as np

rng = np.random.default_rng(1)
N = 400_000
# MOF revised monthly series (press release charts, 2026-12-09) and exports
EX = np.array([65.76, 49.79, 80.18, 67.62, 78.48, 74.81, 75.29, 82.38, 87.22, 96.76, 92.73])
IM = np.array([46.84, 37.03, 58.91, 53.26, 60.54, 62.62, 58.10, 59.98, 63.55, 68.89, 76.84])
r = IM / EX
print("import/export ratio", r.round(3), "mean", r.mean().round(3), "sd", r.std(ddof=1).round(3))
print("monthly |d ln imports| sd from Mar:", np.diff(np.log(IM[2:])).std(ddof=1).round(3))
x = np.arange(-4, 5)
b, a = np.polyfit(x, IM[2:], 1)
print("linear trend Dec imports", round(a + 5 * b, 1))

# Exports: MOF midpoint 89.4; 2026 misses (Apr-Nov) have an sd near 6 %, both signs
ex = 89.8 + 4.8 * rng.standard_t(6, N) / np.sqrt(1.5)
for mu, sd in [(0.76, 0.045), (0.79, 0.05), (0.81, 0.05)]:
    bal = ex * (1 - rng.normal(mu, sd, N))
    print("ratio", mu, "P>=16", (bal >= 16).mean().round(3), np.percentile(bal, [10, 50, 90]).round(1))
for mu in (69.0, 71.0, 72.7, 75.0):
    im = mu + 0.45 * (ex - 89.8) + rng.normal(0, 4.5, N)
    bal = ex - im
    print("imports", mu, "P>=16", (bal >= 16).mean().round(3), np.percentile(bal, [10, 50, 90]).round(1))
