# Which HHS region will report the highest influenza hospital admission rate in the first FluView weekly report published on or after January 7, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47368/ |
| **Tournament** | minibench — one shot, window 2026-12-28T11:39:21Z -> 2026-12-28T14:39:21Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 37.0%, IQR [28.0%, 46.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is the HHS (US Department of Health and Human Services) region named at the top of the regional range of influenza hospital admission rates in the first CDC FluView report published on or after January 7, 2027. First-published values count, the most recent week governs, and ties go to the lowest region number.

**Period arithmetic.** The last published report is Week 49 (ending Dec 12). Week 50 (ending Dec 19) is due Dec 29. Week 51 ends Dec 26 and Week 52 ends Jan 2. A report on Friday, Jan 8 should cover Week 52: last season's report of Friday, Jan 9 covered the week ending Jan 3. The target is therefore three weeks after the last FluView report, but only two weeks after the newest preliminary data. I put a small chance on the report covering Week 51 instead.

**Gap.** Region 6 leads Region 3 by 0.89 per 100,000 in the preliminary Week 50 data. The two regions' week-to-week moves this month have been between 0 and 1.9.

### Outside view

- **Persistence of the leader is low.** In archived FluView reports from 2024-25 to 2026-27, the same region led three weeks later in 2 of 10 overlapping pairs, and one week later in 7 of 16 [1]. This season's leaders for Weeks 44–49 were Regions 2, 4, 4, 3, 6, 3.
- **The holiday fortnight favours Region 3 over Region 6.** The table shows growth in admissions from the week ending about Dec 17–21 to the week ending about Jan 2, computed from CDC counts [3].

| Season | Region 3 | Region 6 | Region 8 | Region 9 | Region 3 ÷ Region 6 |
|---|---|---|---|---|---|
| 2022-23 (early season, already past its peak) | ×1.01 | ×0.90 | ×1.14 | ×0.91 | 1.12 |
| 2023-24 | ×2.81 | ×1.79 | ×2.06 | ×1.72 | 1.57 |
| 2024-25 | ×3.47 | ×2.11 | ×3.52 | ×1.70 | 1.64 |
| 2025-26 | ×2.61 | ×1.57 | ×1.97 | ×2.16 | 1.66 |

Region 3 now needs to outgrow Region 6 by a factor of 1.12 to draw level. It did so clearly in three of the four seasons and only just in 2022-23, the season most like this one in timing.

### Inside view

Region 6 has the lead and the momentum, while history and the CDC forecast ensemble favour Region 3.

I ran a simulation of regional growth using last-week momentum and a shrunken region effect from the four seasons above. Region 6 came out between 10% and 48% and Region 3 between 12% and 67%, depending on how much weight momentum gets relative to the holiday pattern. Region 9 ranged from 1% to 27% and Region 8 from 6% to 16%.

I put Region 6 slightly ahead for two reasons:
- This season is on a plateau after an early rise, as in 2022-23, when Region 3's holiday advantage was small.
- Emergency-department data also show faster growth in Texas than in Pennsylvania.

Final probabilities:

| Region | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Probability | 1.5% | 4.5% | 32.0% | 2.0% | 3.0% | 37.0% | 1.0% | 7.0% | 11.5% | 0.5% |

### Evidence

Admissions per 100,000, CDC preliminary file, retrieved 2026-12-28 [2]:

| Region | Week 48 (Dec 5) | Week 49 (Dec 12) | Week 50 (Dec 19) | Hospitals reporting, Week 50 |
|---|---|---|---|---|
| 6 | 8.63 | 7.28 | **8.30** | 65% |
| 3 | 8.07 | 7.44 | 7.41 | 74% |
| 2 | 7.53 | 6.91 | 6.91 | 77% |
| 9 | 5.79 | 5.34 | 6.79 | 72% |
| 8 | 6.30 | 5.52 | 6.48 | 74% |
| 4 | 8.17 | 7.04 | 6.30 | 76% |
| 5 | 6.86 | 6.30 | 6.20 | 81% |
| 7 | 3.80 | 4.40 | 5.06 | 63% |
| 1 | 5.31 | 5.14 | 4.65 | 66% |
| 10 | 5.28 | 4.05 | 3.80 | 68% |

- **Region 6 is rising broadly.** From Week 49 to Week 50, Texas went from 7.24 to 8.25, New Mexico from 10.52 to 12.85 and Arkansas from 6.27 to 8.00. Louisiana slipped from 8.73 to 8.42 [2].
- **Region 3 is flat at a high level.** Pennsylvania went from 10.53 to 10.41 and Virginia from 5.80 to 5.49 [2].
- **Flu share of emergency visits, Dec 12 to Dec 19:** Texas 5.12% to 6.27%, New Mexico 6.08% to 8.86%, California 3.57% to 5.12%, Pennsylvania 2.56% to 3.02%, Virginia 4.21% to 4.71% [5].
- **The preliminary data can move.** Week 50 reporting is incomplete in every region, so these rates may be revised.
- **FluView Week 49** gave Region 3 the lead at 7.4, with rates rising only in Region 7 [1].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus community | hidden — bot tournament | 2026-12-28 | |
| CDC FluSight ensemble [4] | Week 52, approx.: Region 3 7.6, Region 5 6.6, Regions 2 and 6 6.5 | 2026-12-19 | State medians summed, using approximate populations. Issued before the Week 50 data, and too low on Region 6 for that week (about 7.4 vs 8.30) |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | |

### What would change my mind

- **Week 51 data.** If Region 3 closed most of the 0.89 gap in the week ending Dec 26, I would make it the favourite. If Region 6 held a lead of 1 or more, I would put it above 55%.
- **Region 9's rise.** Another increase like the last one (+1.45) would make it a co-favourite.

### Sources

1. CDC FluView Week 49, 2026, and archived weekly reports for earlier weeks. https://www.cdc.gov/fluview/surveillance/2026-week-49.html (accessed 2026-12-28)
2. CDC NHSN Weekly Hospital Respiratory Data, preliminary. https://data.cdc.gov/resource/mpgq-jmmr.json (accessed 2026-12-28)
3. CDC NHSN Weekly Hospital Respiratory Data, final series. https://data.cdc.gov/resource/ua7e-t2fy.json (accessed 2026-12-28)
4. FluSight ensemble, reference date 2026-12-19. https://raw.githubusercontent.com/cdcepi/FluSight-forecast-hub/main/model-output/FluSight-ensemble/2026-12-19-FluSight-ensemble.csv (accessed 2026-12-28)
5. CDC emergency-department visit trajectories by state. https://data.cdc.gov/resource/rdmq-nq56.json (accessed 2026-12-28)

**Question**: [Which HHS region will report the highest influenza hospital admission rate in the first FluView weekly report published on or after January 7, 2027?](https://www.metaculus.com/questions/47368/)
**Date**: 2026-12-28
**Forecast**: Median 37.0% (Region 6), IQR [28.0%, 46.0%]
**Thesis**: Region 6 leads CDC's preliminary Week 50 data (8.30 per 100,000 vs 7.41 for Region 3) and is rising, but Region 3 outgrew it over the holiday fortnight in all four past seasons, so the two are close to even. Region 9 is the main outsider after the largest weekly rise. The forecast is most sensitive to whether Region 3 gets its usual late-December jump.
