# What will be the year-on-year real change in Japan's household consumption expenditure (two-or-more-person households) in November 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47356/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:15:13Z -> 2026-12-28T09:15:13Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median -5.1, IQR [-6.7, -3.5] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the unadjusted real year-on-year change in consumption expenditure of two-or-more-person households for November 2026, as first published by the Statistics Bureau of Japan at 08:30 JST on 8 January 2027. "Down 3.4% in real terms" resolves as -3.4. The nominal, seasonally adjusted, "excluding housing" and workers'-household figures do not count. The last published month is October 2026 (-1.4%, released 8 December), so the target is one month ahead. Both bounds (-9.0 and +2.0) are open.

The arithmetic: November 2025 spending was 314,242 yen, and the deflator (consumer prices excluding imputed rent) rose 2.9%. Zero real change therefore needs about 323,400 yen. The seasonally adjusted (SA) real index was 95.6 in October 2026 against 102.1 in November 2025. A flat index implies 95.6 / 102.1 - 1 = -6.4%.

### Outside view

The reference class is recent monthly readings of this series. The last three averaged -3.8% (-3.1, -6.8, -1.4), and the last five averaged -3.6%.

The series is very noisy. Consensus forecasts missed the 12 results from November 2025 to October 2026 by 2.2 points on average (root mean square 2.6). Recent examples, as consensus → actual:

| Month | Consensus | Actual | Miss |
|---|---|---|---|
| June 2026 | +1.0 | -3.3 | -4.3 |
| July 2026 | -1.6 | -3.6 | -2.0 |
| August 2026 | -3.6 | -3.1 | +0.5 |
| September 2026 | -3.1 | -6.8 | -3.7 |
| October 2026 | -2.1 | -1.4 | +0.7 |

The average miss was -0.9, so results have leaned below consensus.

### Inside view

- **High base (-1.6).** November 2025 was up 2.9%, helped by a 20.4% jump in transport and communication. The SA index points to -6.3% to -6.7%, depending on how many recent months are averaged.
- **The base may not pass through in full.** In a small backtest on about 10 months, ignoring the base (mean error 1.7 points) did no worse than counting it fully (2.1). May 2026 also faced a strong base (+4.7%) and fell only 0.4%. Counting half the base gives about -5.0%.
- **Weak November data (-0.2).** Retail sales fell 0.9% on the month, and Daiwa judges that consumption fell from October.
- **One economist is higher (+0.5).** Akiyoshi Takumori expects about -3.4%, which needs a monthly rise of about 3.1%.

Together these give a median of -5.1%. The width comes from the past consensus misses: about ±1.6 points for the middle half and ±4.1 points for the 5th to 95th percentiles.

### Evidence

- October 2026: real -1.4%, nominal +1.3%, SA +1.9% on the month [1].
- November retail sales: +2.2% y/y, against +3.7% in October and a +2.4% poll; -0.9% SA on the month [3][4].
- November department store sales: -1.0% y/y. Duty-free sales fell 17.8%, while domestic sales, the part relevant here, rose 0.9% [6].
- November new car sales: -3.6% y/y by units, although retail sales of vehicles by value rose 7.9% [4][7].
- Daiwa: November spending on lodging, dining and electronics fell, while supermarkets and convenience stores rose [8].
- Economy Watchers survey: current conditions 45.7 in November, down 0.4, with the household component lower [9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Akiyoshi Takumori (economist) | about -3.4% y/y | 2026-12-28 | single forecaster [5] |
| Market consensus | none found | 2026-12-28 | usually published just before release |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | no matching market in search |

### What would change my mind

The forecast is most sensitive to how much of the November 2025 spike was a one-off, such as car purchases in the sample, rather than a seasonal pattern that repeats. If it repeats, -3% or better is likely. If it does not, and November spending fell on the month as retail sales did, the result would be near -7%.

### Sources

1. Statistics Bureau of Japan, October 2026 survey report: https://www.stat.go.jp/data/kakei/sokuhou/tsuki/pdf/fies_mr.pdf (accessed 2026-12-28)
2. Trading Economics, November 2025 result and consensus: https://www.tradingeconomics.com/japan/household-spending/news/515674 (accessed 2026-12-28)
3. Trading Economics, Japan retail sales: https://tradingeconomics.com/japan/retail-sales-annual (accessed 2026-12-28)
4. Reuters via Newsweek Japan, November 2026 retail sales: https://www.newsweekjapan.jp/articles/-/344562 (accessed 2026-12-28)
5. Akiyoshi Takumori, November forecast and deflator: https://note.com/akiyoshitakumori/n/n19168ef29e8c (accessed 2026-12-28)
6. Ryutsuu News, November department store sales: https://www.ryutsuu.biz/sales/s122545.html (accessed 2026-12-28)
7. Autocar Japan, November new car sales: https://www.autocar.jp/post/1301102 (accessed 2026-12-28)
8. Daiwa Institute of Research, 3 December 2026: https://www.dir.co.jp/report/research/economics/japan/20261203_026230.html (accessed 2026-12-28)
9. Cabinet Office, Economy Watchers Survey, November 2026: https://www5.cao.go.jp/keizai3/2026/1208watcher/bassui.html (accessed 2026-12-28)
10. Trading Economics, household spending calendar with consensus: https://tradingeconomics.com/japan/household-spending (accessed 2026-12-28)
11. Reuters via WHTC, June 2026 result and consensus: https://whtc.com/2026/08/06/japan-june-household-spending-falls-unexpectedly/ (accessed 2026-12-28)
12. Investing.com, July 2026 result and consensus: https://www.investing.com/news/economy-news/japan-july-household-spending-fall-36-yearyear-4888711 (accessed 2026-12-28)
13. Investing.com, August 2026 result and consensus: https://www.investing.com/news/economy-news/japanese-annual-household-spending-drops-for-9-straight-months-4940012 (accessed 2026-12-28)

**Question**: [What will be the year-on-year real change in Japan's household consumption expenditure (two-or-more-person households) in November 2026?](https://www.metaculus.com/questions/47356/)
**Date**: 2026-12-28
**Forecast**: Median -5.1%, IQR [-6.7%, -3.5%]
**Thesis**: Real spending has been falling about 3.8% a year over the last three months, and November 2026 faces an unusually high base (+2.9% in November 2025) that alone would imply about -6.4% if the seasonally adjusted level stayed flat. Weak November retail sales support a larger fall than October's, while one economist's forecast of -3.4% and a backtest showing the base passes through only partly pull the median up. The result is most sensitive to how much of last November's spike was a one-off.
