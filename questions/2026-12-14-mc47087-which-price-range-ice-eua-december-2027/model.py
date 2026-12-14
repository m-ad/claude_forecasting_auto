"""Bin probabilities for CKZ27 settlement on 2026-12-24.

Log-price Student-t around a centre of ~83.5 (Dec-26 at ~80.5 on 14 Dec plus ~3.0 Dec26/Dec27
spread). Vol: ~40 % annualised, 8 trading days, plus ~1 % uncertainty on today's level.
"""
import numpy as np
from scipy import stats

centre = 83.5
daily = 0.40 / np.sqrt(252)
sd = np.sqrt(8 * daily**2 + 0.01**2)
df = 4
scale = sd / np.sqrt(df / (df - 2))
edges = [80, 82, 84, 86, 88, 90, 92]
cdf = [stats.t.cdf(np.log(e / centre), df, scale=scale) for e in edges]
p = np.diff([0, *cdf, 1])
labels = ["<80", "80-82", "82-84", "84-86", "86-88", "88-90", "90-92", ">=92"]
print(f"sd={sd:.4f}")
for lab, q in zip(labels, p):
    print(lab, round(q, 4))
