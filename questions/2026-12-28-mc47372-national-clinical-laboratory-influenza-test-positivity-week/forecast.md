# What will national clinical-laboratory influenza test positivity be for the week ending January 2, 2027 (CDC FluView Week 52)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47372/ |
| **Tournament** | minibench — one shot, window 2026-12-28T13:52:12Z -> 2026-12-28T16:52:12Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 16.7, IQR [14.8, 18.7] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the percentage printed in the "No. of positive specimens (%)" row for Week 52 of the clinical-laboratories table in CDC's Week 52 FluView report. That is the week ending January 2, 2027, and the report is due January 8. The public-health-laboratory table and later revisions do not count.

The last published week is week 49, ending December 12, at 15.0% [1]. The target is three reporting weeks later (weeks ending December 19, December 26 and January 2). Both range bounds (9 and 25) are open.

### Outside view

The reference class is the change in national clinical-lab positivity from the week ending nearest December 19 to the week ending nearest January 2.

| Season (end week) | Growth into the Dec 19 week | Two-week ratio to the end week |
|---|---|---|
| 2016-17 (Jan 7) | 1.57 | 1.25 |
| 2017-18 (Jan 6) | 1.50 | 1.11 |
| 2018-19 (Jan 5) | 1.38 | 0.85 |
| 2019-20 (Jan 4) | 1.40 | 1.04 |
| 2022-23 (Dec 31) | 0.93 | 0.61 |
| 2023-24 (Dec 30) | 1.37 | 1.36 |
| 2023-24 (Jan 6) | 1.29 | 0.79 |
| 2024-25 (Jan 4) | 1.65 | 1.29 |
| 2025-26 (Jan 3) | 1.66 | 0.97 |

That is nine windows from eight seasons [6–11], and 2023-24 appears twice because its weeks straddle January 2. The median ratio is about 1.04, with a wide spread. Weak growth going into the holidays has gone with lower ratios.

**Past misses.** A regression of the ratio on prior growth, tested by leaving out one window at a time, missed by −30% to +37% in log terms. The median absolute miss was 13% and the root-mean-square miss 19%. A 13% miss on 16.7 is about ±2.2 points, which sets the interquartile range.

### Inside view

1. **Week 50 probably rebounded to about 17.5%.** The flu share of emergency-department visits went 3.70%, 3.54%, 3.46%, then 4.20% in the week ending December 19 [3]. Positivity over the first three of those weeks was 17.2%, 15.9% and 15.0% [2]. The ratio between the two was 0.215, 0.223 and 0.231, so a ratio near 0.24 gives about 17.5%. This is my estimate, not a published figure.
2. **The holiday weeks probably take a little back.** Growth into the week ending December 19 (about 1.17) is weaker than in most past seasons. The regression alone would give a median of 14.3%, but its slope depends heavily on 2022-23, when flu was already falling by mid-December. Assuming no change from week 50 gives 17.6%, and an even blend gives 15.9%.
3. **I settle above the blend, at 16.7%.** Unlike 2022-23, emergency visits are rising again in most states.

### Evidence

- National positivity: 14.7% (week 46), 17.2% (47), 15.9% (48), 15.0% (49), using revised values [2]. The report said recent changes may partly reflect the holiday [1].
- In week 49, positivity fell in HHS regions 2, 4, 8, 9 and 10, and was stable in region 5 [1].
- The week 50 rise in emergency visits was broad: California 3.57% to 5.12%, Texas 5.12% to 6.27%, Illinois 2.45% to 3.43%, Ohio 3.28% to 4.40%. Washington, Louisiana and Delaware fell [3].
- San Diego County positivity rose from 22.5% to 29.0% in week 50 [4]. Nebraska rose from 15.0% to 21.6% [5].
- Against a rebound: England's lab positivity eased from 22.9% to 21.2% in the week to December 20 [13].
- Influenza B was only 1.5% of week 49 positives [1], so a second wave from type B by January 2 is unlikely.
- I found no US data for the week ending December 26.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| CDC FluSight ensemble | 40% chance that admissions rise; 60% chance that the emergency-visit share rises (range 1.6%–8.3%) | 2026-12-16 data | For the week ending January 2; predates the December 19 emergency data [12] |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | Only last season's flu markets turned up |

### What would change my mind

- **Week 50 positivity, due December 29.** This is the most sensitive input. A figure near 15% would pull the median to about 14.5%; 19% or more would push it to about 18%.
- **Whether the rebound lasted past school closure.** If it was mostly school-age spread, the week ending January 2 could fall sharply, as in 2022-23.

### Sources

1. CDC FluView, Week 49: https://www.cdc.gov/fluview/surveillance/2026-week-49.html (accessed 2026-12-28)
2. CDC clinical-laboratory season file, week 49: https://www.cdc.gov/flu/weekly/weeklyarchives2026-2027/data/whoAllregt_cl49.html (accessed 2026-12-28)
3. CDC emergency-department visit dataset: https://data.cdc.gov/resource/rdmq-nq56.json (accessed 2026-12-28)
4. San Diego County respiratory report, data through December 19: https://www.sandiegocounty.gov/content/dam/sdc/hhsa/programs/phs/Epidemiology/SDC_Respiratory_Virus_Surveillance_Report.pdf (accessed 2026-12-28)
5. Nebraska flu report: https://dhhs.ne.gov/Flu%20Documents/Report.pdf (accessed 2026-12-28)
6. CDC clinical-lab file, 2025-26: https://www.cdc.gov/flu/weekly/weeklyarchives2025-2026/data/whoAllregt_cl27.html (accessed 2026-12-28)
7. CDC clinical-lab file, 2024-25: https://www.cdc.gov/flu/weekly/weeklyarchives2024-2025/data/whoAllregt_cl20.html (accessed 2026-12-28)
8. CDC clinical-lab file, 2023-24: https://www.cdc.gov/flu/weekly/weeklyarchives2023-2024/data/whoAllregt_cl20.html (accessed 2026-12-28)
9. CDC clinical-lab file, 2022-23: https://www.cdc.gov/flu/weekly/weeklyarchives2022-2023/data/whoAllregt_cl20.html (accessed 2026-12-28)
10. CDC clinical-lab file, 2019-20: https://www.cdc.gov/flu/weekly/weeklyarchives2019-2020/data/whoAllregt_cl20.html (accessed 2026-12-28)
11. CDC clinical-lab files for 2016-17, 2017-18 and 2018-19 (same address pattern): https://www.cdc.gov/flu/weekly/weeklyarchives2018-2019/data/whoAllregt_cl20.html (accessed 2026-12-28)
12. CIDRAP, December 21: https://www.cidrap.umn.edu/influenza-general/flu-takes-lives-10-more-us-children-viral-activity-remains-high-just-ahead (accessed 2026-12-28)
13. UK Health Security Agency, December 24: https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-24-december-2026-week-52 (accessed 2026-12-28)

**Question**: [What will national clinical-laboratory influenza test positivity be for the week ending January 2, 2027 (CDC FluView Week 52)?](https://www.metaculus.com/questions/47372/)
**Date**: 2026-12-28
**Forecast**: Median 16.7%, IQR [14.8%, 18.7%]
**Thesis**: Published positivity had eased to 15.0% by December 12, but CDC emergency-department data show flu visits rising again in the week ending December 19, which implies about 17.5% positivity that week. Past seasons suggest the New Year week holds level or gives a little back. The forecast is most sensitive to the week 50 figure due December 29.
