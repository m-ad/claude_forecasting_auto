# How many South Tyrol avalanche micro-regions will be rated danger level 3 or higher for 9 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47370/ |
| **Tournament** | minibench — one shot, window 2026-12-28T12:31:55Z -> 2026-12-28T15:31:55Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 10, IQR [0, 20] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is the number of South Tyrol micro-regions (regionIDs starting `IT-32-BZ`, 29 in total) whose highest danger level is 3 or more in the avalanche.report bulletin valid for Saturday 9 January 2027. The governing edition is the one published at 17:00 CET on 8 January; a later re-issue does not count. The highest level in any elevation band or half-day decides, so "3 above 2200 m, 2 below" counts. The bulletin for 28 December gives **20 of 29**: 14 regions in one level-3 zone and 6 in another, with 6 regions at level 2 and 3 at level 1 [1][3]. That is already below the 26 quoted in the question for 27 December. The target bulletin is 12 days after the latest one I could read. Bounds: 0 to 29.

### Outside view

**12-day persistence.** I took dates since December 2020 on which 20 or more regions were at level 3+, and read the bulletin 11 to 14 days later [2]. I picked the dates by hand, so this is not a random sample.

| Start | Count | Later date | Count | Change |
|---|---|---|---|---|
| 2020-12-07 | all zones but one | 2020-12-21 | 0 | about -28 |
| 2021-01-23 | all zones | 2021-02-06 | all zones | 0 |
| 2023-01-21 | 26 | 2023-02-01 | 12 | -14 |
| 2023-02-05 | 26 | 2023-02-17 | 0 | -26 |
| 2023-12-23 | 21 | 2024-01-04 | 0 | -21 |
| 2024-01-09 | 26 | 2024-01-21 | 0 | -26 |
| 2024-03-12 | 26 | 2024-03-24 | 0 | -26 |
| 2025-01-09 | 21 | 2025-01-21 | 0 | -21 |
| 2025-02-01 | 26 | 2025-02-13 | 0 | -26 |
| 2025-04-17 | 26 | 2025-04-29 | 0 | -26 |
| 2026-01-28 | 23 | 2026-02-09 | 26 | +3 |
| 2026-02-17 | 25 | 2026-03-01 | 26 | +1 |

Eight of 12 fell to 0, three stayed near the maximum and one landed in between.

**Same calendar date.** The 9 January counts for 2022 to 2026 were about 0, 6, 26, 21 and 0 [2]. The 2022 figure comes from a simplified page.

Both views say the outcome is lumpy: 0 is the most likely single value, and 26 is a common plateau because three southern regions are usually rated lower.

### Inside view

Two things make a drop to 0 less likely than the 8-in-12 record suggests:

1. **Weak old snow.** The main problem in the 28 December bulletin is a persistent weak layer (faceted crystals under hard wind slabs) above about 2200 m, with a "steady" tendency [1][3]. This kind of problem heals slowly. I cut P(0) from about 67% to 50%.
2. **Unsettled weather.** Snow is forecast for 31 December and again around 2 January. The ensembles then show a sizeable chance of more snow on 6 to 8 January, just before the target bulletin. I cut P(0) further, to 32%.

Fresh snow would favour the main ridge and the west, which points to partial counts: about 7 (the northern ridge group seen on 14 and 17 December), 14 or 20. The count is unlikely to return to 26 without a real storm.

| Count | Probability |
|---|---|
| 0 | 32% |
| 1–9 | 16% |
| 10–19 | 25% |
| 20–25 | 13% |
| 26 | 8% |
| 27–29 | 5% |

These probabilities are judgement, not a fitted model.

### Evidence

- **This season's counts at level 3+**: 0 on 8 December, 7 on 14 and 17 December, 26 on 24 and 27 December, 20 on 28 December [1][2].
- **Snowpack**: the provincial warning service described a weak base and faceted layers on 5 and 18 December, before the Christmas storm [4]. A 26 December report also calls the base faceted and weak [5].
- **Provincial weather service, 28 December**: dry on 29 December, precipitation on 31 December with a snow line of 800–1000 m, and a new front overnight into 2 January [6].
- **ECMWF ensemble, main ridge (47.0 N, 11.9 E)**: median snowfall of about 7 cm on 31 December and 5 cm on 2 January. 18 of 50 members give more than 15 cm over 5–8 January [7].
- **GFS ensemble, Vinschgau side (46.75 N, 10.76 E)**: median of 12 cm on 31 December. 18 of 31 members give more than 15 cm over 4–8 January [8].
- **Pattern**: wetter.com (25 December) expects the unsettled regime to continue from 4 to 10 January, with no lasting high in sight [9]. SnowPlaza expects snow and strong ridge winds on 2 January, then milder air from 5 January [10].
- **Evidence for a lower count**: the south is already at level 1 or 2, and the danger fell to 0 within a week of the December 2023 storm [2].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | no matching market in search |

### What would change my mind

- **Snow on 5–8 January.** 20 cm or more with wind on the main ridge would point to 14–26 regions. A dry, mild week after 3 January would make 0 the clear favourite.
- **The weak layer.** I found no official statement on how long it will last. If it stays reactive as the old snow did in January and February 2026, the count could hold near 20–26 even without a storm.

### Sources

1. https://avalanche.report/bulletins/2026-12-28/IT-32-BZ.json (accessed 2026-12-28)
2. https://avalanche.report/bulletins/2026-02-09/IT-32-BZ.json (accessed 2026-12-28) — same URL pattern for the other dates quoted; 2020–2022 dates from https://avalanche.report/simple/2021-02-06/IT-32-BZ_en.html (accessed 2026-12-28) and the same pattern
3. https://avalanche.report/simple/2026-12-28/IT-32-BZ_en.html (accessed 2026-12-28)
4. https://lawinensuedtirol.blogspot.com/feeds/posts/default?alt=rss (accessed 2026-12-28)
5. https://www.meteoweb.eu/2026/12/neve-trentino-alto-adige-allerta-valanghe-pericolo-fino-al-grado-4-chiusi-passo-gardena-e-passo-sella/1002020220/ (accessed 2026-12-28)
6. https://wetter.provinz.bz.it/suedtirol-wetter.asp (accessed 2026-12-28)
7. https://ensemble-api.open-meteo.com/v1/ensemble?latitude=47.01&longitude=11.9&daily=snowfall_sum&models=ecmwf_ifs025&forecast_days=13&timezone=Europe/Berlin (accessed 2026-12-28)
8. https://ensemble-api.open-meteo.com/v1/ensemble?latitude=46.75&longitude=10.76&daily=snowfall_sum&models=gfs05&forecast_days=14&timezone=Europe/Berlin (accessed 2026-12-28)
9. https://www.wetter.com/news/16-tage-trend-tiefserie-zum-jahreswechsel-und-zum-start-ins-neue-jahr-in-deutschland-lawinengefahr-waechst-in-den-alpen_aid_6b2e7235779b75fe2407c974.html (accessed 2026-12-28)
10. https://www.snowplaza.co.uk/blog/weather-forecast-snow-in-the-alps-over-new-year/ (accessed 2026-12-28)

**Question**: [How many South Tyrol avalanche micro-regions will be rated danger level 3 or higher for 9 January 2027?](https://www.metaculus.com/questions/47370/)
**Date**: 2026-12-28
**Forecast**: Median 10 regions, IQR [0, 20]
**Thesis**: In 8 of 12 past cases with 20 or more regions at level 3+, the count was 0 about 12 days later, so 0 is the most likely single value (32%). A persistent weak layer and an unsettled forecast to 8 January keep most of the probability on partial or high counts. The forecast is most sensitive to snowfall on 5–8 January.
