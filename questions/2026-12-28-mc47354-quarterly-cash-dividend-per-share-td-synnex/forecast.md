# What quarterly cash dividend per share will TD SYNNEX declare in its January 2027 Q4 FY2026 results announcement?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47354/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:10:53Z -> 2026-12-28T09:10:53Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 0.52, IQR [0.52, 0.53] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the regular quarterly cash dividend per share that TD SYNNEX (SNX) announces on January 7 or 8, 2027 (US Eastern), in its fiscal Q4 2026 release or a separate one. Special dividends do not count. The last declared rate is $0.48 (September 24, 2026), and the next declaration is the one that resolves this, so the horizon is one declaration. Fallback today: if nothing is declared in the window, it resolves at $0.48, the same as a hold. Arithmetic on the raise: $0.50 = +4.2%, $0.51 = +6.3%, $0.52 = +8.3%, $0.53 = +10.4%, $0.54 = +12.5%, $0.55 = +14.6%. Bins are one cent wide from $0.46 to $0.58, with both ends open.

### Outside view

Reference class: SNX's own January declarations (n = 8 raises; company releases [3][5][6][12][13], other years from the question background and dividend histories).

| January | Old → new | Step | Raise | Prior fiscal year |
|---|---|---|---|---|
| 2018 | 0.30 → 0.35 | +0.05 | 17% | |
| 2019 | 0.35 → 0.375 | +0.025 | 7% | |
| 2020 | 0.375 → 0.40 | +0.025 | 7% | |
| 2022 | 0.20 → 0.30 | +0.10 | 50% | after the Tech Data merger |
| 2023 | 0.30 → 0.35 | +0.05 | 17% | EPS +27%, free cash flow −$0.17bn |
| 2024 | 0.35 → 0.40 | +0.05 | 14% | EPS −6%, free cash flow +$1.26bn |
| 2025 | 0.40 → 0.44 | +0.04 | 10% | EPS +4% |
| 2026 | 0.44 → 0.48 | +0.04 | 9% | EPS +13%, free cash flow +$1.39bn |

The rate rose every January from 2018 to 2026 except 2021, when a dividend suspended in March 2020 was reinstated at $0.20.

Predictor check, "repeat last year's cent step" (outcome minus prediction): 2023 −$0.05, 2024 $0.00, 2025 −$0.01, 2026 $0.00. It was exact in two of four years, and both misses were on the low side. Applied now it gives **$0.52**. Repeating last year's percentage (9.1%) gives $0.524, which also rounds to $0.52.

### Inside view

Raise size has not tracked earnings: the 14% raise followed a year of falling EPS, and the 9% raise followed EPS growth of 13%. I therefore keep $0.52 as the clear mode and make two adjustments.

- **Up:** fiscal 2026 EPS is growing about 55–60%, and the dividend is only about 9% of non-GAAP EPS. The board can easily afford $0.53 (a "10%" headline) or $0.55 (a "15%" headline).
- **Down:** free cash flow was −$2.24bn over nine months, and the company frames shareholder returns as 50–75% of free cash flow. That supports a token raise to $0.50. A hold is unlikely: the company raised 17% after negative free cash flow in fiscal 2022, buybacks have continued, and one extra cent costs only about $3m a year.

| ≤0.47 | 0.48 | 0.49 | 0.50 | 0.51 | 0.52 | 0.53 | 0.54 | 0.55 | 0.56 | 0.57 | 0.58 | >0.58 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.7% | 4% | 0.5% | 12% | 3.5% | 45.5% | 16% | 3.5% | 9% | 2% | 0.5% | 0.8% | 2% |

These weights are judgement, not a fitted model.

### Evidence

- September 24, 2026: $0.48 declared, "up 9% year over year". Q3 non-GAAP EPS was $5.68 (+58.7%), and Q4 guidance is $5.65–6.15 [1].
- Q3 free cash flow was −$976m and the nine-month figure −$2,237m. Nine-month buybacks were $292m, down from $423m a year earlier [1].
- Q3 call: net leverage was 1.9x, and the CFO expects to generate cash in Q4 and better Hyve cash conversion in fiscal 2027. Management gave no guidance on dividend size [2].
- January 2026 call: three-year returns were about 61% of free cash flow, within the 50–75% framework [4].
- Sure Dividend says the company expects to grow the dividend in line with EPS [7]. I found no company statement confirming this, and the history above does not fit it.
- The results date of January 7, 2027 is confirmed [8].
- 2026 raises at peers ranged from 0% to 20%: Jabil 0%, Avnet +5.7%, CDW +7.9%, Dell +20% [9][10][11].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket / Kalshi | none found | 2026-12-28 | one search |
| Analyst consensus (Chartmill) | $2.03 per share for 2027 | 2026-12-28 | about $0.51 a quarter; seen in a search summary only, page blocked, may be stale |

### What would change my mind

- A company statement tying dividend growth to EPS would move weight to $0.55 and above.
- Evidence that Q4 free cash flow stayed negative, or of rating pressure around the BlueStar acquisition, would move weight to $0.48–0.50.

### Sources

1. TD SYNNEX Q3 FY2026 release — https://www.sec.gov/Archives/edgar/data/0001177394/000162828026063314/ex991-fy26q3pressrelease.htm (accessed 2026-12-28)
2. Q3 FY2026 call transcript — https://s21.q4cdn.com/109490932/files/content_files/TD-SYNNEX-Corporation-Q3-2026-Earnings-Call-Sep-24-2026.pdf (accessed 2026-12-28)
3. Q4 FY2025 release — https://www.sec.gov/Archives/edgar/data/1177394/000162828026001271/ex991-fy25q4pressrelease.htm (accessed 2026-12-28)
4. Q4 FY2025 call transcript — https://www.fool.com/earnings/call-transcripts/2026/01/15/td-synnex-snx-q4-2025-earnings-call-transcript (accessed 2026-12-28)
5. Q4 FY2023 release — https://www.sec.gov/Archives/edgar/data/1177394/000117739424000006/ex991-fy23q4pressrelease.htm (accessed 2026-12-28)
6. Q4 FY2022 release — https://www.sec.gov/Archives/edgar/data/1177394/000117739423000003/formex991xfy22q4pressrelea.htm (accessed 2026-12-28)
7. Sure Dividend report, July 3, 2026 — https://www.suredividend.com/wp-content/uploads/2026/07/SNX-2026-07-03.pdf (accessed 2026-12-28)
8. Results date notice (search result) — https://www.morningstar.com/news/business-wire/20261217332427/td-synnex-to-announce-fiscal-2026-full-year-and-fourth-quarter-results-on-january-7-2027 (accessed 2026-12-28)
9. Avnet dividend raise (search result) — https://avnet.gcs-web.com/node/28426 (accessed 2026-12-28)
10. CDW dividend raise (search result) — https://www.morningstar.com/news/business-wire/20261104946700/cdw-declares-quarterly-cash-dividend-of-0680-per-share (accessed 2026-12-28)
11. Dell and Jabil dividend histories — https://stockanalysis.com/stocks/dell/dividend/ and https://stockanalysis.com/stocks/jbl/dividend/ (accessed 2026-12-28)
12. Q4 FY2018 release — https://www.sec.gov/Archives/edgar/data/1177394/000117739419000008/q42018exh991.htm (accessed 2026-12-28)
13. Q4 FY2019 release — https://www.sec.gov/Archives/edgar/data/1177394/000156459020000631/snx-ex991_6.htm (accessed 2026-12-28)
14. Chartmill SNX dividend estimates — https://www.chartmill.com/stock/quote/SNX/dividends (accessed 2026-12-28; fetch failed)

**Question**: [What quarterly cash dividend per share will TD SYNNEX declare in its January 2027 Q4 FY2026 results announcement?](https://www.metaculus.com/questions/47354/)
**Date**: 2026-12-28
**Forecast**: Median 0.52 $/share, IQR [0.52, 0.53]
**Thesis**: TD SYNNEX has raised its dividend every January since 2022, by $0.04 in each of the last two years, so a repeat to $0.52 is the most likely outcome (45.5%). Fiscal 2026 EPS growth of 55–60% adds weight at $0.53–0.55, and nine-month free cash flow of −$2.24bn adds weight at $0.48–0.50. The forecast is most sensitive to whether the board sizes the raise by habit or by this year's earnings.
