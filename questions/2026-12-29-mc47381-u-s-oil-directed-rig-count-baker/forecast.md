# What will the U.S. oil-directed rig count be in the Baker Hughes weekly rig count release on Friday, January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47381/ |
| **Tournament** | minibench — one shot, window 2026-12-29T00:58:48Z -> 2026-12-29T03:58:48Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 478, IQR [475.6, 480.5] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The answer is the integer "Oil" figure in Baker Hughes' U.S. rotary rig count, as first published in the first weekly release after December 30, 2026, scheduled for Friday, January 8, 2027. Later revisions do not count. The last published value is 477 (December 23). The remaining releases are December 30 and January 8, so the target is **two releases ahead**, about 16 days. If the December 30 release slipped by a day or more, it would itself be the first one after December 30; I treat that as unlikely. The range runs from 455 to 500 with both bounds open. From 477, those bounds are -22 and +23 rigs, against a typical two-release move of about 4.

### Outside view

**Reference class 1, two-release changes in 2026** (n = 49, overlapping): mean +2.7, median +3, standard deviation 4.5, 5th to 95th percentile -3 to +10. Since August 7 (n = 19): mean +2.3, median +3, standard deviation 3.8. [1][2]

**Reference class 2, the same New Year turn.** The predictor is "no change from the Christmas-week count"; the last column is its signed miss. [1][3]

| Turn | Christmas week | New Year week | First full January week | Change |
|---|---|---|---|---|
| 2025/26 | 409 | 412 | 409 | 0 |
| 2024/25 | 483 | 482 | 480 | -3 |
| 2023/24 | 498 | 500 | 501 | +3 |
| 2022/23 | 622 | 621 | 618 | -4 |
| 2021/22 | 480 | 480 | 481 | +1 |
| 2017/18 | 747 | 747 | 742 | -5 |
| 2016/17 | 523 | 525 | 529 | +6 |

Larger moves came in 2015/16 (-22), 2018/19 (-12), 2019/20 (-18) and 2020/21 (+11). I read those as periods of strong price-driven trends or much higher rig counts, which is my interpretation.

### Inside view

- Trend alone points to about 480 (477 + 3).
- The New Year turn points lower. The last five turns averaged about -1. Even 2021/22, which followed gains of 4, 4 and 5 rigs in the three preceding weeks, added only 1. I take 2 rigs off the trend, giving a median of 478.
- Width: the IQR of 475.6 to 480.5 is about ±2.5 rigs, close to the median absolute miss of 3 in the last five turns. The 5% to 95% range of 471 to 485 covers all five, and allows for the larger standard deviation of 2026 changes.

### Evidence

- Oil-directed rigs rose by one to 477 in the week to December 23, the highest since April 2025; the total was 614. [4]
- The last eight weekly changes were +1, 0, +6, +1, 0, +2, +4 and +1, with no declines. [1]
- Two other trackers, which combine oil and gas, fell in the latest week: Enverus from 666 to 658 and WellDatabase from 614 to 610. I note this as a mild downside signal but make no separate adjustment. [5]
- WTI crude settled at $79.89 on December 28, down 1.3%. Rig counts respond to prices with a lag of weeks to months, so this should matter little by January 8. [6]
- In the Dallas Fed survey of December 2–10, 52% of firms expected higher capital spending in 2027 and 17% expected lower. One services firm said "the easy reactivations have been done", which argues against a sudden jump. [7]
- I found no announcement of large rig additions or cuts timed to early January, and no usable early-January weather forecast.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | — |
| Kalshi (via Robinhood) | 99¢ on each visible strike, 370 to 410 | 2026-12-29 | End-2026 oil rigs; higher strikes not visible, so uninformative [8] |
| Polymarket, Manifold | none found | 2026-12-29 | — |

### What would change my mind

The December 30 count matters most, and it is published after this question closes. A print of 480 or more would move my median to about 480 or higher; 474 or less would move it to about 474. A severe freeze in the Permian or a cluster of rig releases at the start of 2027 budgets would favour the lower tail.

### Sources

1. American Oil & Gas Reporter, U.S. rig count table, 2026: https://www.aogr.com/web-exclusives/us-rig-count/2026 (accessed 2026-12-29). The 2017 and 2021–2025 pages of the same site were also used.
2. MQL5 economic calendar, Baker Hughes U.S. oil rig count: https://www.mql5.com/en/economic-calendar/united-states/baker-hughes-us-oil-rig-count (accessed 2026-12-29)
3. MetaTrader calendar, full oil rig history: https://www.metatrader.com/en/economic-calendar/united-states/baker-hughes-us-oil-rig-count (accessed 2026-12-29)
4. BOE Report, December 23, 2026: https://boereport.com/2026/12/23/us-energy-firms-add-drilling-rigs-for-third-week-in-a-row-baker-hughes-says/ (accessed 2026-12-29)
5. Energy News Beat, comparison of rig trackers: https://energynewsbeat.co/weekly-rig-count/energy-news-beat-weekly-rig-report-comparing-baker-hughes-welldatabase-com-and-enverus-as-baker-hughes-climbs-to-614/ (accessed 2026-12-29)
6. Rigzone, December 28, 2026: https://www.rigzone.com/news/wire/crude_falls_as_stronger_dollar_limits_gains-28-dec-2026-185416-article/ (accessed 2026-12-29)
7. Dallas Fed Energy Survey, Q4 2026: https://www.dallasfed.org/research/surveys/des/2026/2604 (accessed 2026-12-29)
8. Robinhood, number of U.S. oil rigs at end of 2026: https://invest.robinhood.com/us/en/prediction-markets/economics/events/number-of-us-oil-rigs-at-end-of-2026-dec-31-2026/ (accessed 2026-12-29)
9. Baker Hughes, North America rig count (resolution source): https://bakerhughesrigcount.gcs-web.com/na-rig-count (accessed 2026-12-29; fetch failed)

**Question**: [What will the U.S. oil-directed rig count be in the Baker Hughes weekly rig count release on Friday, January 8, 2027?](https://www.metaculus.com/questions/47381/)
**Date**: 2026-12-29
**Forecast**: Median 478 rigs, IQR [475.6, 480.5]
**Thesis**: The oil count was 477 on December 23 and has gained about 3 rigs per two releases in 2026, but the last five New Year turns averaged about -1, so I expect roughly 478. The forecast is most sensitive to the December 30 release, which is published after this question closes.
