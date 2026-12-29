# What will the front-month WTI crude oil futures settlement price be on January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47392/ |
| **Tournament** | minibench — one shot, window 2026-12-29T07:29:00Z -> 2026-12-29T10:29:00Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 80.4, IQR [77.3, 83.6] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the official NYMEX settlement, in $/bbl, of the February 2027 WTI contract (CLG27) on Friday 8 January 2027 (struck 14:30 US Eastern), as shown by Barchart, with CME as fallback. The contract does not expire until 20 January, so there is no roll inside the window. The last close was $79.89 on 28 December. Eight settlements remain up to and including the target: 29, 30 and 31 December and 4, 5, 6, 7 and 8 January (1 January is a holiday). Both range bounds ($50 and $120) are open and far from the current price.

### Outside view

The reference class is the 8-session change in a liquid futures price. The best predictor is the current price, with close to zero drift.

- **Past misses of that predictor.** Using closes from 30 November to 28 December [1], there are 12 overlapping 8-session changes: -0.49, -9.21, -9.47, -8.28, -4.81, -0.68, -1.60, -0.34, +2.43, +4.09, +3.41, +3.81. The median absolute miss is $3.61 and the root mean square is $5.15. These windows overlap, so they hold much less information than 12 independent cases.
- **Realised volatility.** The daily root-mean-square move over the same 19 changes is 2.56%.
- **Implied volatility.** The Cboe oil volatility index (OVX) was 36.79 on 24 December [2], or about 2.3% a day and 6.6% over eight sessions (about $5.3).

### Inside view

I keep the outside view, with no directional adjustment. The median of $80.40 sits just below the live quote of about $80.50. A fat-tailed simulation (Student-t, 4 degrees of freedom) with daily volatility between the implied 2.33% and the realised 2.55% gives an IQR of about 77.0 to 84.0 and a 5–95% range of about 72 to 90. I use 77.3 to 83.6 and 72.0 to 89.8, slightly narrower in the middle because holiday sessions tend to be quieter.

### Evidence

- CLG27 closed at $79.89 on 28 December after trading between $79.35 and $82.18. It was quoted at $80.47 to $80.55 early on 29 December [1][3].
- The Brent–WTI spread was about $10 on 28 December, and March WTI was at $79.19, so the curve is mildly backwardated [4].
- Upside: tankers are still being hit in and near the Strait of Hormuz, and Iran has not answered the US offer of direct talks [3][5].
- Downside: Trump ruled out immediate military action, Middle East exports are recovering, US crude stocks rose unexpectedly and a 2027 surplus is widely expected [5]. Bank forecasts of lower 2027 averages cover the whole year and say little about the next eight sessions.
- OPEC+ left policy unchanged in November and deferred its next major decision to June 2027 [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Year-end WTI contracts (Public.com listing) | above $75: 94%; above $80: 67%; above $85: 12% | page undated, read 2026-12-29 | For 31 December, not 8 January; consistent with a centre near $81 [7] |
| Options-implied (OVX) | 36.79 | 2026-12-24 | About ±6.6% (one standard deviation) over eight sessions [2] |

### What would change my mind

The forecast is most sensitive to US–Iran news. A strike or an effective Hormuz closure could push WTI above $90, while an agreed path to talks could take it to the low $70s. I searched for reasons the no-drift assumption is wrong and found credible catalysts on both sides, but nothing dated inside the window that the market would not already price.

### Sources

1. Investing.com, WTI futures historical data — https://www.investing.com/commodities/crude-oil-historical-data (accessed 2026-12-29)
2. FRED, OVXCLS — https://fred.stlouisfed.org/series/OVXCLS (accessed 2026-12-29)
3. Trading Economics, crude oil — https://tradingeconomics.com/commodity/crude-oil (accessed 2026-12-29)
4. Edge Consultancy, oil update 28 December — https://edgeconsultancykw.com/oil-update-28-december-2026/ (accessed 2026-12-29)
5. CNBC, 28 December 2026 — https://www.cnbc.com/2026/12/28/oil-price-today-wti-brent-hormuz.html (accessed 2026-12-29)
6. Newsonair, OPEC+ decision (read as a search summary only) — https://newsonair.gov.in/opec-keeps-oil-production-policy-unchanged-defers-decision-on-2027-targets-to-june/ (accessed 2026-12-29)
7. Public.com, WTI price at year end — https://public.com/prediction-markets/wti-price-at-year-end-29gv8r0?sourceScreen=markets (accessed 2026-12-29)
8. Barchart CLG27 — https://www.barchart.com/futures/quotes/CLG27 (accessed 2026-12-29; fetch failed)

**Question**: [What will the front-month WTI crude oil futures settlement price be on January 8, 2027?](https://www.metaculus.com/questions/47392/)
**Date**: 2026-12-29
**Forecast**: Median 80.4 $/bbl, IQR [77.3, 83.6]
**Thesis**: CLG27 closed at $79.89 on 28 December and traded near $80.50 on 29 December, so the median is the current price with no drift over eight sessions. The width comes from implied volatility (OVX about 37) and December's realised 2.6% daily moves; US–Iran and Hormuz news is the main risk in both directions.
