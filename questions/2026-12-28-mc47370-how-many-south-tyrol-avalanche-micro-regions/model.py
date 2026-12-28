"""Judgemental PMF for the 9 January 2027 count; writes the distribution file."""

import json
from pathlib import Path

P_ZERO = 0.32
# Relative weights for 1..29. Bumps sit where bulletin groupings have put the count this
# season: 7 (northern ridge), 14 (28 Dec main-ridge group), 20 (28 Dec total), 26, 29.
W = [8, 10, 12, 15, 20, 22, 35, 28, 28, 25, 25, 30, 30, 35, 25, 25, 30, 22, 22, 30, 25, 20,
     25, 20, 25, 90, 12, 8, 33]

pmf = {0: P_ZERO} | {i + 1: (1 - P_ZERO) * w / sum(W) for i, w in enumerate(W)}
cum, quant = 0.0, {}
for k, p in pmf.items():
    cum += p
    for q in (5, 10, 25, 50, 75, 90, 95):
        if cum >= q / 100 and q not in quant:
            quant[q] = k
print(quant, "P(1-9)", sum(pmf[i] for i in range(1, 10)), "P(20+)",
      sum(pmf[i] for i in range(20, 30)), "mean", sum(k * p for k, p in pmf.items()))
out = Path(__file__).parent / "raw" / "distribution-2026-12-28.json"
out.write_text(json.dumps({"pmf": {str(k): round(p, 5) for k, p in pmf.items()}}, indent=1))
