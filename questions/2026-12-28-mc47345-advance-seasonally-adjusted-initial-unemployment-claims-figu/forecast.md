# What will be the advance seasonally adjusted initial unemployment claims figure for the week ending January 2, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47345/ |
| **Tournament** | minibench — one shot, window 2026-12-28T02:03:46Z -> 2026-12-28T05:03:46Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 186, IQR [180, 193] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the **advance, seasonally adjusted (SA)** initial claims number, in thousands, for the week ending January 2, 2027, from the first Department of Labor (DOL) release covering that week (Thursday, January 7, 2027, 08:30 ET). Later revisions, the 4-week average and the unadjusted (NSA) count do not matter. The latest published week ended December 19 (181k), so the target is **two reporting periods ahead** (December 26, then January 2). The published seasonal factor for the target week is 1.404, so SA = NSA / 1.404: 172k needs 241k unadjusted claims, 186k needs 261k, and 207k needs 291k. Both bounds (140k and 280k) are open and far from any plausible value.

### Outside view

The reference class is the change in the advance SA figure from the pre-Christmas week to the New Year week two weeks later. I used 11 seasons [4]:

| New Year week ending | Two weeks earlier | New Year week | Change |
|---|---|---|---|
| Jan 2, 2016 | 267 | 277 | +10 |
| Jan 7, 2017 | 265 | 247 | -18 |
| Jan 6, 2018 | 245 | 261 | +16 |
| Jan 5, 2019 | 216 | 216 | 0 |
| Jan 4, 2020 | 222 | 214 | -8 |
| Jan 2, 2021 | 803 | 787 | -16 |
| Jan 1, 2022 | 205 | 207 | +2 |
| Jan 7, 2023 | 223 | 205 | -18 |
| Jan 6, 2024 | 218 | 202 | -16 |
| Jan 4, 2025 | 219 | 201 | -18 |
| Jan 3, 2026 | 214 | 208 | -6 |

Excluding the pandemic season, the median change is -7k and the mean absolute change is 11k. The last four were all negative. Applied to 181k, and shrunk because the factors were re-estimated in March 2026, this gives about 178k with a wide band.

### Inside view

- **Year-over-year route: about 182k.** Unadjusted claims ran at 0.85, 0.82 and 0.83 of their year-ago level in the three December weeks, and at 0.88–0.92 in most of November. Applying 0.85 to last year's 300,860 and dividing by 1.404 gives 182k.
- **Outages: about +6k, skewed upward.** Cyberattacks took several state filing systems offline. Texas reported 7,937 claims for December 19, against about 15,700 before the outage. Mississippi was entered as 0. Connecticut, Kansas, Maine and Maryland were estimated. The 181k prints are therefore probably too low, and delayed claims should appear when systems return. The timing is uncertain: Texas, Connecticut, Kansas, Maryland and Mississippi were still wholly or partly closed to new filings on December 23–24, and the target week includes a holiday.
- **Model.** A Monte Carlo (`model.py`) that mixes the two routes and adds a skewed, judgemental catch-up term gives a median of 186k, a middle half of 180–193k and a 5–95% range of 170–204k. I widened the upper tail to 208k in case several states clear their backlog in the same week.

### Evidence

- Week ending December 19: 181k SA, unchanged; 218,957 unadjusted, against 264,566 a year earlier; 4-week average 184.5k [1].
- Seasonal factors: 1.208 (Dec 19), 1.201 (Dec 26), 1.404 (Jan 2), 1.661 (Jan 9). Last year's equivalent for January 3 was 1.443 [2].
- Recent SA readings range from 181k to 202k since early November [3].
- The Texas portal was still down on December 23, with new claims by phone only [8]. Connecticut postponed its December 22 relaunch [9].
- Reuters: economists expect claims to increase once the system issues are resolved, and the holidays could add volatility [6].
- One commentator estimated that the December 12 figure would have been about 188k without the six estimated states' unusual drop [7].
- Searches for a national layoff surge, a federal shutdown or a storm affecting the target week found nothing material.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | — |
| public.com contracts, week ending Dec 26 | ≥180k 76c, ≥185k 53c, ≥195k 7c | 2026-12-28 | The week before the target; about $6.6k volume; some prices look stale |
| Economist surveys, week ending Dec 26 | 185k–190k | late December | Secondary source [10] |
| Kalshi, Polymarket, Manifold, week ending Jan 2 | none found | 2026-12-28 | Kalshi page could not be opened |

### What would change my mind

- **The December 26 figure (due December 31).** A print above 195k would point to a backlog already clearing. One below 178k would favour the lower, year-over-year route.
- **When Texas reopens.** A full reopening in the target week could add several thousand claims. If it stays closed, the low readings probably continue.

### Sources

1. DOL, Unemployment Insurance Weekly Claims, December 23, 2026: https://www.dol.gov/ui/data.pdf (accessed 2026-12-28)
2. BLS, current seasonal factors for weekly claims: https://www.bls.gov/lau/current-factors.htm (accessed 2026-12-28)
3. FRED, ICSA and ICNSA series: https://fred.stlouisfed.org/data/ICSA.txt and https://fred.stlouisfed.org/data/ICNSA.txt (accessed 2026-12-28)
4. ALFRED, first-published ICSA vintages (collected by a research subagent): https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=ICSA (accessed 2026-12-28)
5. public.com, initial claims contracts for the week ending December 26: https://public.com/prediction-markets/initial-jobless-claims-for-the-week-ending-december-26-2026-zad6r8m (accessed 2026-12-28)
6. Reuters via Yahoo Finance, December 23, 2026: https://finance.yahoo.com/economy/articles/us-weekly-jobless-claims-unchanged-135102556.html (accessed 2026-12-28)
7. ZeroHedge, December 17, 2026 (commentary): https://www.zerohedge.com/markets/jobless-claims-crash-back-1969-lows-hacked-states-are-now-guessing (accessed 2026-12-28)
8. Texas portal still down, December 23, 2026: https://www.yahoo.com/news/us/articles/texas-unemployment-portal-still-down-212928526.html (accessed 2026-12-28)
9. NBC Connecticut, relaunch delayed (read as a search summary): https://www.nbcconnecticut.com/news/local/connecticut-unemployment-system-relaunch-delayed-due-to-security-concerns-dol-says/3807868/ (accessed 2026-12-28)
10. Antigua.news, week-ahead calendar with survey figures (read by a research subagent): https://antigua.news/2026/12/26/us-jobless-claims-fed-minutes-treasury-auctions-december-2026 (accessed 2026-12-28)

**Question**: [What will be the advance seasonally adjusted initial unemployment claims figure for the week ending January 2, 2027?](https://www.metaculus.com/questions/47345/)
**Date**: 2026-12-28
**Forecast**: Median 186k claims, IQR [180k, 193k]
**Thesis**: Year-ago claims scaled by the recent decline and the published 1.404 seasonal factor point to about 182k, and past New Year weeks lean slightly lower. Offline state filing systems, above all Texas, have held recent prints down, so I add about 6k and a fatter upper tail for returning claims. The forecast is most sensitive to when those systems reopen.
