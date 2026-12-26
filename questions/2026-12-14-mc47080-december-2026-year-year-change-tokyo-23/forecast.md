# What will be the December 2026 year-on-year change in the Tokyo 23-ward CPI excluding fresh food ('core'), as first published on 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47080/ |
| **Tournament** | minibench — one shot, window 2026-12-14T07:01:22Z -> 2026-12-14T10:01:22Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 3.1, IQR [3, 3.2] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the y/y change, at one decimal, of the Tokyo 23-ward CPI excluding fresh food (生鮮食品を除く総合) for December 2026. The source is 表1 of the mid-month preliminary release (中旬速報値) published 25 Dec 2026 08:30 JST. Later revisions do not count. The bins run 1.5–4.5 in 0.1 steps, with both bounds open.

The arithmetic, using the source's own 表1 (Nov 2026 release):
- Core index (2025=100) was 101.1 in Nov 2025, 100.8 in Dec 2025 and 103.9 in Nov 2026.
- The December 2025 base therefore fell 0.3% m/m NSA (not seasonally adjusted). Seasonally adjusted, core was 0.0% m/m and core-core +0.1% m/m.
- If the Dec 2026 index stays at 103.9 (0.0% m/m NSA), y/y is 103.9/100.8 − 1 = **3.1%**.
- Each ±0.1 on the index moves y/y by about ±0.1pt. An index of 103.7 gives 2.9%, 104.1 gives 3.3%.

The prior is one month: December 2026 vs November 2026, the last published reading.

### Outside view

The last value is 2.9% (Nov 2026). The series moves by ±0.3pt or more month to month fairly often: 2.7→2.6→2.9 in Sep–Nov 2026, and 2.8→2.3 in Nov–Dec 2025.

A naive predictor is "December y/y = November y/y". Its past misses:

| Month | Prior | Outcome | Miss |
|---|---|---|---|
| Dec 2025 | 2.8 | 2.3 | −0.5 |
| Sep 2026 | 1.8 | 2.7 | +0.9 |
| Oct 2026 | 2.7 | 2.6 | −0.1 |
| Nov 2026 | 2.6 | 2.9 | +0.3 |

The large misses were all driven by subsidies or energy. Consensus predictors do better: Nov 2026 consensus was 3.0 against 2.9 actual, a miss of −0.1.

The base-effect arithmetic above explains most of the energy swings. With it, the typical residual is ±0.2.

### Inside view

The November–December index change has two parts.

**Seasonal part.** In Dec 2025, NSA core-core was −0.2% while SA was +0.1%. So December's seasonal pattern is about −0.3 NSA. If the underlying trend is +0.2 SA, the NSA core-core move is about −0.1%.

**Energy (weight about 4.6%).**
- TEPCO's December bill rises by about 1.9%: the fuel-cost adjustment (FCA) goes up 0.68 yen/kWh [3].
- Tokyo Gas's standard bill rises 3.5%, from 6,488 to 6,718 yen [4].
- Regular gasoline went from 169.9 to 171.8 yen and is rising toward 174 as the subsidy phases down [5].
- Energy is therefore about +2–3% m/m. That adds about +0.1pt to the core index.
- No new subsidy reaches the December index: the winter support starts with December usage, which appears in the January 2027 CPI.

Net core NSA m/m is about 0.0%, so the index is about 103.9 and y/y about **3.1%**. Two economist views support this:
- Daiwa says Tokyo December core will "likely exceed +3%" [6].
- NLI expects national core in the 3% range in December [7].

**Downside.** Core-core undershot consensus in November (2.5 against 2.7 expected), and recent prints have run about 0.1 below consensus. Rice keeps falling year on year. I take −0.1 off for this, which offsets part of the energy push.

**Upside.** The 1,477 food price hikes in November could keep spilling over, and the yen is weak at around 160/USD.

Final distribution: median 3.1, IQR 3.0–3.2, p5 2.7, p95 3.5.

### Evidence

- The Nov 2026 release had core at 2.9%, core-core at 2.5% and energy at +9.5% y/y. Core SA m/m was +0.5% (published 2026-11-27) [1].
- Dec 2025 core was 2.3%. Energy was −3.4% y/y, because the gasoline subsidy was expanded ahead of the abolition of the provisional tax [2].
- TEPCO's December 2026 FCA is −4.65 yen/kWh, +0.68 vs November [3].
- Tokyo Gas's December billing rises +7.66 yen/m³, taking the standard bill from 6,488 to 6,718 yen (announced 2026-10-29) [4].
- Gasoline averaged 171.8 yen on 7 Dec, +1.8 w/w. The subsidy reference price is 174 yen from 10 Dec [5].
- Daiwa: December Tokyo core is likely above 3% [6]. NLI: national core reaches 3%+ in December [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Kalshi / Polymarket | none found | 2026-12-14 | no Japan CPI market |
| Daiwa Institute of Research | > 3.0% likely | 2026-11-27 | qualitative |
| QUICK consensus (Dec) | not yet published | 2026-12-14 | |

### What would change my mind

- **A soft core-core trend.** If December SA core-core is 0.0 or negative (as in Apr–May 2026), the index lands around 103.6–103.7, giving 2.8–2.9.
- **Energy at the mid-month price survey.** If the survey date did not capture the higher December electricity and gas bills (lag treatment), the energy push would be smaller.
- **The national November CPI on 18 Dec.** It will reveal core-core momentum, but I cannot see it yet.

### Sources

1. https://www.stat.go.jp/data/cpi/sokuhou/tsuki/pdf/kubu.pdf (accessed 2026-12-14)
2. https://www.dlri.co.jp/report/macro/560673.html (accessed 2026-12-14; snippet only) and https://www.jiji.com/jc/article?k=2025122600084&g=eco (accessed 2026-12-14)
3. https://www.tepco.co.jp/ep/private/fuelcost2/backnumber/2612.html (accessed 2026-12-14)
4. https://www.tokyo-gas.co.jp/news/press/20261029-03.html (accessed 2026-12-14)
5. https://hojyokin-portal.jp/columns/petrol_hojyo_teigaku (accessed 2026-12-14) and https://www.fukuishimbun.co.jp/articles/-/2767610 (accessed 2026-12-14)
6. https://www.dlri.co.jp/report/macro/678634.html (accessed 2026-12-14; fetch failed, 403, search snippet only)
7. https://www.nli-research.co.jp/report/detail/id=87384?site=nli (accessed 2026-12-14)

**Question**: [What will be the December 2026 year-on-year change in the Tokyo 23-ward CPI excluding fresh food ('core'), as first published on 25 December 2026?](https://www.metaculus.com/questions/47080/)
**Date**: 2026-12-14
**Forecast**: Median 3.1%, IQR [3.0%, 3.2%]
**Thesis**: The December 2025 base fell 0.3% m/m (core index 100.8), so a flat December 2026 index (103.9) already gives 3.1% y/y. Higher December electricity, gas and gasoline prices offset December's usual seasonal dip, and no new subsidy reaches this index. The main risk is a soft core-core trend: November's core-core was 2.5% against 2.7% expected.

## Resolution — 2026-12-26

Resolved **3.1** (synced from the Metaculus API). The bot's forecast was 3.1 [3, 3.2]. Official spot peer score: +44.39.
