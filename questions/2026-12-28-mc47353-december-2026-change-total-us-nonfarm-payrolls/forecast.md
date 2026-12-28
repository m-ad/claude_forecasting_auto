# What will the December 2026 change in total US nonfarm payrolls be, as first reported by the BLS (scheduled for January 8, 2027)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47353/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:08:22Z -> 2026-12-28T09:08:22Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 76, IQR [20, 131] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the seasonally adjusted one-month change in total nonfarm payroll employment for December 2026, in thousands, as first published by the Bureau of Labor Statistics (BLS) in the Employment Situation release due January 8, 2027, 8:30 a.m. ET. The figure in the summary text is used (Table B-1 if the text gives none). Later revisions do not count. The last published month is November 2026 (-6k, released December 4), so the target is exactly one release ahead. The range is -250 to 350 with both bounds open. The final benchmark revision arrives only with the January 2027 report, in February, so it does not affect this print.

### Outside view

- **Trend.** Average monthly gains were 67k over the 12 months before November [1]. Including November, the averages are 47k over 3 months, 58k over 6 months and 71k for 2026 to date [2].
- **Predictor.** The economist consensus just before release is the usual predictor. The table shows its misses (first print minus consensus, thousands) [3].

| Month | First print | Consensus | Miss |
|---|---|---|---|
| Mar 2026 | 178 | 65 | +113 |
| Apr 2026 | 115 | 65 | +50 |
| May 2026 | 172 | 85 | +87 |
| Jun 2026 | 57 | 114 | -57 |
| Jul 2026 | -23 | 85 | -108 |
| Aug 2026 | 162 | 55 | +107 |
| Sep 2026 | 29 | 89 | -60 |
| Oct 2026 | 165 | 65 | +100 |
| Nov 2026 | -6 | 92 | -98 |

Across the 17 months from June 2025 to November 2026 for which a consensus was found (October 2025 is missing), the mean miss is +5k, the mean absolute miss 72k and the root-mean-square miss 81k. Over the last 12 months the mean absolute miss is 85k. The consensus has not been biased, but it has been very noisy. December reports show no consistent bias: 2022, 2023 and 2024 beat, 2021 and 2025 fell short.

### Inside view

The median is 76k, slightly above the 58–67k trend.

- **Rebound (+15k).** November's weakness was partly holiday-hiring timing. Couriers and retail together subtracted about 28k, and the share of private industries adding jobs stayed above half (diffusion index 56.8) [2][4].
- **ADP slowdown (-5k).** Payroll processor ADP's weekly private-hiring estimate fell from 16,500 to 4,750 jobs a week between mid-November and December 5 [5].

The interquartile range of 20k to 131k has a half-width of about 0.77 times the mean absolute miss. The 5th to 95th percentile range, -66k to 215k, is about 1.75 times the root-mean-square miss on each side. That is somewhat wider than the prediction-market ladder on the low side, because six of the last nine first prints missed consensus by more than 85k.

### Evidence

- November: private +6k, government -12k, leisure and hospitality -31k, couriers -22k, health care +17k, manufacturing +13k. September and October were revised down by 78k combined [1][2].
- Initial jobless claims were 181k in the December survey week against 202k in the November one, and continuing claims were 1,652k against 1,686k [6][7]. This points to few layoffs.
- The BLS strike report for November shows no workers on strike [8], and no large December strike, storm or government shutdown was found. The net strike effect should be about zero.
- The S&P Global flash composite index for December fell to 51.3 from 53.7 [9].
- After the two earlier negative prints of 2026 the next month rebounded strongly: February -92k then March +178k, July -23k then August +162k [3]. Two cases are too few to lean on heavily.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Kalshi-style ladder, via Public.com [10] | >0: 88%, >25k: 71%, >50k: 62%, >75k: 52%, >100k: 38%, >150k: 20% | 2026-12-28 | about $66k volume; median about 78k |
| Polymarket, via mirror page [11] | <0: 12%, 75–100k: 16%, 125k+: about 32% | 2026-12-28 | very thin |
| Continuum Economics [12] | +125k | 2026-12-17 | cites volatility, low claims, mild weather |
| Calendar figure quoted by Admirals [13] | +70k | 2026-12-25 | early figure, not a full consensus |
| Trading Economics [14] | +25k | 2026-12-28 | its own forecast |

### What would change my mind

The forecast is most sensitive to whether November was noise. Strongest case for a lower number: ADP's slowdown is real and holiday hiring pulled into October leaves a weak seasonally adjusted December, which could give a second negative print. Strongest case for a higher number: leisure and courier jobs bounce back while layoffs stay near multi-decade lows, repeating the March and August rebounds above 150k. The full economist consensus, due in the first week of January, was not available.

### Sources

1. BLS Employment Situation, November 2026: https://www.bls.gov/news.release/empsit.nr0.htm (accessed 2026-12-28)
2. TheStreet Pro, November payrolls: https://pro.thestreet.com/market-commentary/november-payrolls-fall-unexpectedly-but-unemployment-drops-to-4-0 (accessed 2026-12-28)
3. Investing.com payrolls calendar, actual and consensus: https://www.investing.com/economic-calendar/nonfarm-payrolls-227 (accessed 2026-12-28)
4. Piedmont Crescent Capital, holiday distortions: https://piedmontcrescentcapital.com/november-employment-report-holiday-distortions-hide-a-broad-hiring-base/ (accessed 2026-12-28)
5. ADP preliminary estimate for December 5, 2026: https://www.stocktitan.net/news/ADP/adp-national-employment-report-preliminary-estimate-for-december-5-5es7y9p55eb1.html (accessed 2026-12-28)
6. FRED initial claims: https://fred.stlouisfed.org/data/ICSA.txt (accessed 2026-12-28)
7. FRED continuing claims: https://fred.stlouisfed.org/data/CCSA.txt (accessed 2026-12-28)
8. BLS CES strike report: https://www.bls.gov/ces/publications/strike-report.htm (accessed 2026-12-28)
9. S&P Global flash US PMI, December 2026: https://stockanalysis.com/news/sp-global-flash-us-pmi-december-2026/ (accessed 2026-12-28)
10. Public.com, jobs numbers in Dec 2026: https://public.com/prediction-markets/jobs-numbers-in-dec-2026-bfbu8u3 (accessed 2026-12-28)
11. Polymarket mirror, jobs added in December: https://polymarkets.co.il/en/market/how-many-jobs-added-in-december-20270108/ (accessed 2026-12-28)
12. Continuum Economics preview: https://continuumeconomics.com/a/5eaa7dac/preview-due-january-8-us-december-employment-non-farm-payrolls-a-rebound-after-a-weak-month (accessed 2026-12-28)
13. Admirals, week ahead 4–8 January 2027: https://admiralmarkets.com/analytics/traders-blog/week-ahead-4-january-2027 (accessed 2026-12-28)
14. Trading Economics, US nonfarm payrolls: https://tradingeconomics.com/united-states/non-farm-payrolls (accessed 2026-12-28)

**Question**: [What will the December 2026 change in total US nonfarm payrolls be, as first reported by the BLS (scheduled for January 8, 2027)?](https://www.metaculus.com/questions/47353/)
**Date**: 2026-12-28
**Forecast**: Median 76 thousand jobs, IQR [20, 131]
**Thesis**: Payroll growth has averaged about 60–70k a month, and a partial rebound from November's -6k, which was distorted by early holiday hiring, puts the median near 76k, in line with prediction markets. The range is wide because first prints have missed consensus by 72k on average since mid-2025. The forecast is most sensitive to whether ADP's early-December hiring slowdown is real.
