# Will JMA record at least one counted eruption at Sakurajima's Minamidake crater between 7 and 9 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47401/ |
| **Tournament** | minibench — one shot, window 2026-12-29T17:20:53Z -> 2026-12-29T20:20:53Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 45.0%, IQR [37.0%, 54.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

At least one JMA (Japan Meteorological Agency) per-event eruption report (噴火に関する火山観測報) for Sakurajima with crater 南岳山頂火口 (Minamidake), an event time from 00:00 JST on 7 January to before 00:00 JST on 10 January 2027, and either phenomenon 爆発 (explosion) or 噴火 (eruption) with plume amount 中量 or 多量. "Very small eruptions" do not count, nor does an eruption that began before the window. The window is 3 days long and starts 9 days after the latest qualifying event (29 December). One event is enough.

### Outside view

I built the reference class from JMA's daily eruption tables, January 2021 to July 2026 [3][4][5]:

| Condition | At least one counted eruption 9–11 days later |
|---|---|
| Any day | 45% (n = 2,027 overlapping days) |
| Any eruption day | 65% (n = 496) |
| Eruption after ≥ 14 quiet days | 42% (14 of 33) |
| Eruption after ≥ 18 quiet days | 41% (9 of 22) |
| Eruption after ≥ 27 quiet days | 36% (4 of 11) |

The best match to today is an eruption that ends a long quiet spell, which gives about 42%. A few eruptions at the Showa crater, mostly in 2023, are included and slightly inflate the rates.

### Inside view

- **The lull has broken.** The question background describes no counted eruption after 1 December. JMA has since reported an explosion at Minamidake on 29 December at 18:39 JST. This is what places the case in the "eruption after a long quiet spell" class, so I do not add it again as an adjustment.
- **Recent restarts (+4 pp).** Of the nine restarts after ≥ 18 quiet days since December 2024, six had an eruption in the matching window, against three of 13 earlier. The sample is small, so I move only slightly.
- **Weak precursors (−1 pp).** Up to 28 December there were 2–7 volcanic earthquakes a day and no tremor, sulfur dioxide was down to 1,200 t/day, and island inflation had stalled since about September. Glow had returned by 28 December.

The result is about 45%.

### Evidence

- 29 December 2026, 18:39 JST: explosion at Minamidake, plume 1,200 m above the crater, amount 中量, blocks to the 7th station; the 37th explosion of 2026 [2].
- JMA's report listing shows no other December event except the explosion on 1 December [1].
- Counted eruptions fell on 7 separate days in November 2026 [3].
- The 28 December bulletin reports very small eruptions, night glow and few earthquakes, and expects eruptions to continue [6].
- Both patterns have occurred this year: the 25 February eruption was followed by none until 9 April, while the 9 April and 12 July restarts led to further eruptions [3].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | two searches |

### What would change my mind

The forecast depends most on whether the 29 December explosion is isolated, as on 25 February, or starts a new active phase. More counted eruptions between 30 December and 6 January would put it near 65%; none by 6 January would put it near 25–30% (my estimates).

### Sources

1. JMA, list of Sakurajima eruption reports — https://www.data.jma.go.jp/vois/data/report/volinfo/volinfo.php?id=506&info=VG (accessed 2026-12-29)
2. JMA, explosion report of 29 December 2026 — https://www.data.jma.go.jp/vois/data/report/volinfo/VG20261229185400_506.html (accessed 2026-12-29)
3. JMA Kagoshima, 2026 eruption table — https://www.data.jma.go.jp/kagoshima/vol/data/skr_exp_list/skr_exp_2026.html (accessed 2026-12-29)
4. JMA Kagoshima, 2025 eruption table — https://www.data.jma.go.jp/kagoshima/vol/data/skr_exp_list/skr_exp_2025.html (accessed 2026-12-29)
5. JMA Kagoshima, 2024 eruption table; the 2021–2023 tables use the same address pattern — https://www.data.jma.go.jp/kagoshima/vol/data/skr_exp_list/skr_exp_2024.html (accessed 2026-12-29)
6. JMA, bulletin No. 114, 28 December 2026 — https://www.data.jma.go.jp/vois/data/report/volinfo/VK20261228160000_506.html (accessed 2026-12-29)
7. JMA, bulletin No. 113, 25 December 2026 — https://www.data.jma.go.jp/vois/data/report/volinfo/VK20261225160000_506.html (accessed 2026-12-29)

**Question**: [Will JMA record at least one counted eruption at Sakurajima's Minamidake crater between 7 and 9 January 2027?](https://www.metaculus.com/questions/47401/)
**Date**: 2026-12-29
**Forecast**: Median 45.0%, IQR [37.0%, 54.0%]
**Thesis**: An explosion on 29 December ended Sakurajima's four-week lull. After similar restarts since 2021, about 42% had a counted eruption 9–11 days later; recent restarts did somewhat better, while seismicity and gas output are low. The forecast is most sensitive to whether that explosion was isolated.
