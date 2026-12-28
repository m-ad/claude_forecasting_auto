"""December 2026 BRC footfall: combine '1 up day in 28' with a prior and an unseen last week."""
import numpy as np

rng = np.random.default_rng(1)
N = 400_000
# Prior on the 29 Nov-26 Dec mean: Oct/Nov trend about -4.3, historical Dec-Nov swing 2-4 pp.
m = rng.normal(-4.2, 2.0, N)
sd = rng.uniform(2.0, 4.5, N)  # day-to-day spread of YoY; published days run -2.7 to -7.8
days = m[:, None] + sd[:, None] * rng.standard_normal((N, 28))
ok = (days > 0).sum(1) == 1
seen = days[ok].mean(1)
# Last week (27 Dec-2 Jan): strong 2025 base, but an extra bank holiday Monday.
last = 0.6 * seen + 0.4 * -3.0 + rng.normal(0, 3.0, ok.sum())
# Sensormatic daily index vs the BRC monthly headline: basis noise and a mild upward bias.
total = 0.81 * seen + 0.19 * last + rng.normal(0.4, 1.0, ok.sum())
print("n", ok.sum(), "4-week mean", np.percentile(seen, [10, 50, 90]).round(2))
print("total", np.percentile(total, [5, 25, 50, 75, 95]).round(2))
print("P(<= -4.0 after rounding)", (total < -3.95).mean().round(3))
