# Will the December 2026 jobs report show average hourly earnings up less than 3.2% from a year earlier?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47391/ |
| **Tournament** | minibench — one shot, window 2026-12-29T07:08:35Z -> 2026-12-29T10:08:35Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 45.0%, IQR [39.0%, 52.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

YES if the BLS Employment Situation for December 2026 (due 2027-01-08, 8:30 ET) first publishes a 12-month change of 3.1% or lower in seasonally adjusted average hourly earnings (AHE), all private employees; 3.2% or higher is NO. The last published month is November 2026, one month before the target. Arithmetic: the December 2025 base is $37.02 and November 2026 is $38.10. $38.18 / 37.02 = +3.13% (prints 3.1, YES); $38.19 / 37.02 = +3.16% (prints 3.2, NO). So YES needs December's level to be at most 8 cents above the current November figure, counting any November revision. A typical move is about 10 cents with a spread of about 5 to 6 cents, so the threshold sits near the middle.

The question background says the release may revise the December 2025 base. BLS's notice covers household-survey data only; payroll-survey benchmark revisions come with the January report in February. I treat the base as fixed.

### Outside view

Reference class: each report's first-printed level minus the previous month's level as first printed, which combines the monthly gain and the revision. Over the 12 reports from December 2025 to November 2026 the changes were, in cents: +16, +15, +15, +6, +3, +12, +11, -2, +13, +6, +19, +10. The mean is about 10.3 and 4 of 12 were 8 cents or less, a 33% base rate. With a normal distribution at that mean and spread, it is about 38%. Starting point: about 38%.

### Inside view

- **Survey-week timing (+8 pp).** December's reference week is December 6–12. In final data since late 2014 (excluding the pandemic distortion), months whose 12th fell on a Saturday grew about 0.09 percentage points less than their local trend (n = 17, wide scatter). Decembers with a late-week 12th were soft: 2014 -3 cents, 2015 0, 2025 +2. I use only part of this: the November week also excluded the 15th, months that directly follow a Thursday 12th show a smaller effect, and I found no analyst source confirming it.
- **Published preview (-1 pp).** Continuum Economics expects 0.29% before rounding and 3.2% year over year. That is close to the trend already in the base rate.
- **Revisions (no separate adjustment).** The prior month's level was revised by 2.25 cents on average in absolute terms, with a mean of +0.25. The last four revisions were all upward, which leans NO, but they are already in the reference class.

A simple simulation gives P(YES) of 0.55 for a mean change of 0.21%, 0.47 for 0.23% and 0.40 for 0.25%. I centre on roughly 0.23–0.24%, giving 45%.

### Evidence

- November 2026: +8 cents to $38.10, +3.0% year over year [1].
- Levels: December 2025 $37.02; September to November 2026 $37.88, $38.02, $38.10 [2].
- September first printed at $37.81 (+5 cents) and has since been revised to $37.88 [2][3]. October first printed at $38.00 and is now $38.02 [2][4].
- Consensus was 0.3% month over month for every 2026 report listed; the results fell on both sides of it [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Continuum Economics | 0.29% m/m, 3.2% y/y | 2026-12-17 | implies NO, narrowly [5] |
| Kalshi | 16–19% that any month from August 2026 to July 2027 exceeds 3.7% | 2026-12-29 | thin; not directly comparable [8] |
| Polymarket | no wage market found | 2026-12-29 | |

### What would change my mind

An upward revision to November of even 2 cents would make a 7-cent December gain resolve NO. Verified evidence that the survey-week effect is strong in first prints would move me above 50%; evidence that it is absent would move me to about 37%.

### Sources

1. BLS Employment Situation, November 2026: https://www.bls.gov/news.release/empsit.nr0.htm (accessed 2026-12-29)
2. FRED, CES0500000003: https://fred.stlouisfed.org/graph/fredgraph.csv?id=CES0500000003&cosd=2024-10-01 (accessed 2026-12-29)
3. BLS, September 2026 report: https://www.bls.gov/news.release/archives/empsit_10022026.htm (accessed 2026-12-29)
4. BLS, October 2026 report: https://www.bls.gov/news.release/archives/empsit_11062026.htm (accessed 2026-12-29)
5. Continuum Economics preview: https://continuumeconomics.com/a/5eaa7dac/preview-due-january-8-us-december-employment-non-farm-payrolls-a-rebound-after-a-weak-month (accessed 2026-12-29)
6. BLS on calendar effects in hours and earnings: https://www.bls.gov/ces/methods/calendar-related-hours-earnings.htm (accessed 2026-12-29)
7. Forecast and actual history: https://forexfundamentals.com/economic-calendar/us-average-hourly-earnings/2027-01-08 (accessed 2026-12-29)
8. Kalshi KXAHEG: https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXAHEG&limit=100&status=open (accessed 2026-12-29)

**Question**: [Will the December 2026 jobs report show average hourly earnings up less than 3.2% from a year earlier?](https://www.metaculus.com/questions/47391/)
**Date**: 2026-12-29
**Forecast**: Median 45.0%, IQR [39.0%, 52.0%]
**Thesis**: YES needs December earnings at $38.18 or less, at most 8 cents above November's $38.10, while recent reports have averaged about 10 cents including revisions. A late-week survey date that has tended to coincide with soft prints pulls the odds back toward even; the forecast is most sensitive to a cent or two of November revision.
