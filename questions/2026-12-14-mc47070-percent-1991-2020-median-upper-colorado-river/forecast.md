# What percent of the 1991–2020 median will Upper Colorado River Basin snowpack be on December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47070/ |
| **Tournament** | minibench — one shot, window 2026-12-14T02:47:41Z -> 2026-12-14T05:47:41Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 93, IQR [88, 99] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The answer is the integer SWE Basin Index (%) on the "Colorado River Basin Above Lake Powell (total of all SNOTEL sites)" row of the NRCS Upper Colorado River Basin SNOTEL Update Report dated Friday 2026-12-25, as first retrieved on or after Dec 26. The index is current snow water equivalent (SWE, the water held in the snowpack) as a percent of the 1991–2020 median for that date. Range 50–150 with open bounds. The question text gives 98% on Dec 11. When I fetched it, the latest report (Sunday 2026-12-13, first reading) printed **95%**, with water-year precipitation at 161% [1]. The horizon is 12 days from Dec 13 to Dec 25. The median for the date keeps rising: basin median SWE is about 4.0 in on Dec 10 and about 15.3 in at the Apr 3 peak, so it gains roughly 0.08–0.1 in/day in late December. Holding 95% therefore needs about 1.0–1.2 in of basin-average SWE over 12 days. A fully dry spell would cost about 1.3–1.7 points a day, as the 105 → 98 → 95 slide over Dec 5–13 showed. That gives a dry-path floor near 75–80%.

### Outside view

The reference is persistence of the index from 95% (Dec 13), with typical 12-day volatility in early winter. The value is roughly a quarter of the seasonal peak, so one storm cycle moves it 5–15 points. I could not get a clean multi-year table of mid-December to Dec 25 changes: the historical NRCS pages did not return in time. With fewer than three comparable cases, I widened the interval. Recent observed moves give the scale: −10 points over Dec 5–13 2026 in mostly dry weather, and +5 to +9 over 2–11 days in storm periods (89 on Dec 2 → 94 on Dec 4 → 103–105 on Dec 5–7). The resulting outside-view prior is centred near 95 with an SD of about 9.

### Inside view

- **Dec 13–16 storms:** the National Weather Service (NWS) forecast up to 12 in at Rabbit Ears Pass, 8 in for Steamboat, Granby and Kremmling, 6 in near the tunnel and in Rocky Mountain National Park, and only 2–3 in at Vail and Aspen [5]. This snow lands on the weakest sub-basins (Yampa/White 65%, Colorado Headwaters 64%), so it lifts the basin index more than its basin-average depth suggests.
- **Dec 17–21:** OpenSnow (Dec 13) shows little until a "moderate" storm around Dec 22 [3]. The Climate Prediction Center (CPC) 8–14-day outlook leans wet up to the Continental Divide [6], but CW3E (Center for Western Weather and Water Extremes) expected below-normal atmospheric-river moisture in weeks 2–3 of December [4].
- **South vs north:** the southern sub-basins (San Juan and Animas 142%, Escalante 165%) sit high and drift down in dry weather. The strong El Niño favours them later, but the near-term storms track north.
- **Net:** expected basin SWE gain is about 0.9–1.1 in, against the ~1.1 in the median gains. That puts the central estimate a little below persistence, at **93**. Two adjustments go into it: +3 for the northern storms relative to a dry-decay path, and −2 for the quiet Dec 17–21 period. The uncertainty is about ±0.6 in of SWE, which is about ±11 points at 1 SD for the tails. The lower tail is a weak Dec 22 storm plus warm, dry days (around 80). The upper tail is a wetter El Niño-driven Dec 18–23 pattern (105–112).

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Index (%) | 79 | 82 | 88 | 93 | 99 | 106 | 111 |

### Evidence

- NRCS report, 2026-12-13: basin 95%, precipitation 161%. Sub-basins: Upper Green 92, Duchesne 145, Yampa/White 65, Headwaters 64, Roaring Fork 93, Gunnison 100, Dolores 101, San Juan 142 [1].
- Trend of the same index: 105 (Dec 5), 103 (Dec 7, tracker), 98 (Dec 11), 95 (Dec 13) [1][2].
- NWS totals for Dec 13–16, by area, as listed in the Inside view (Denver Gazette, 2026-12-13) [5].
- OpenSnow Colorado, 2026-12-13: northern refreshes on Dec 13–14 and Dec 15–16, and "moderate snow accumulations around Tuesday, December 22" [3].
- KUER, 2026-12-11: southern Utah snowpack is nearly double normal, and the Utah Climate Center expects the pattern to persist [7].
- CW3E, 2026-12-02: basin at 89%, with below-normal atmospheric-river transport forecast for weeks 2–3 of December [4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Kalshi / Polymarket | none found | 2026-12-14 | only a Kalshi market on Denver December snowfall |

### What would change my mind

- The size of the Dec 22 storm. If it becomes a multi-day cycle of 1–2 ft, the index lands at 105 or above; if it fizzles, around 80–85.
- Whether the Dec 15–16 storm delivers the upper end of its totals in the Yampa and Headwaters sub-basins.

### Sources

1. https://wcc.sc.egov.usda.gov/reports/UpdateReport.html?report=Upper+Colorado+River+Basin&year=2026&month=12&day=13 (accessed 2026-12-14)
2. https://www.lakepowellwaterlevel.com/colorado-river-snowpack (accessed 2026-12-14)
3. https://opensnow.com/dailysnow/colorado (accessed 2026-12-14)
4. https://cw3e.ucsd.edu/cw3e-upper-colorado-river-basin-update-2-december-2026/ (accessed 2026-12-14; search summary)
5. https://www.denvergazette.com/outtherecolorado/2026/12/13/another-round-of-snow-to-hit-colorados-mountains-this-week/ (accessed 2026-12-14)
6. https://watchers.news/2026/12/10/california-rain-outlook-turns-wetter-toward-late-december-as-pacific-trough-develops/ (accessed 2026-12-14; search summary)
7. https://www.kuer.org/science-environment/2026-12-11/utahs-super-el-nino-snow-forecast-update (accessed 2026-12-14)

**Question**: [What percent of the 1991–2020 median will Upper Colorado River Basin snowpack be on December 25, 2026?](https://www.metaculus.com/questions/47070/)
**Date**: 2026-12-14
**Forecast**: Median 93 %, IQR [88 %, 99 %]
**Thesis**: The NRCS basin index fell from 105 to 95 over Dec 5–13 in dry weather [1]. Forecasts call for northern storms on Dec 13–16 (up to 8–12 in), aimed at the weakest sub-basins, then only a "moderate" storm around Dec 22 [3][5], so the index should end slightly below persistence. The size of the Dec 22 storm is what the forecast is most sensitive to.

## Resolution — 2026-12-26

Resolved **85.0** (synced from the Metaculus API). The bot's forecast was 93 [88, 99]. Official spot peer score: +7.02.
