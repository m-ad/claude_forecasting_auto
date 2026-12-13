# What will be the highest planetary K index (Kp) recorded on 10 December 2026 (UTC)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46863/ |
| **Tournament** | minibench — one shot, window 2026-12-01T02:58:34Z -> 2026-12-01T05:58:34Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 57.0%, IQR [48.0%, 65.0%] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The maximum of the eight 3-hourly Kp values tagged 2026-12-10 00:00 … 21:00 UTC in NOAA SWPC's `noaa-planetary-k-index.json` feed, as shown at 12:00 UTC on 11 Dec 2026 (estimated values count; later revisions do not). Bins: ≤2.67 / 3.00–3.67 / 4.00–4.67 / ≥5.00. Fallback: the whole-number K indices in SWPC's Solar and Geophysical Activity Summary for that day. The target day is 9 days after this forecast, so nothing about it is observed yet; the only day-specific information is the SWPC 27-day outlook (issued 30 Nov), which puts largest Kp **2** (Ap 5) on 10 Dec — i.e. the bottom bin, 0.67 below the "3.00" boundary and 2.33 below G1.

### Outside view

Reference class: days of November 2026 (same cycle phase, same recurrent coronal-hole regime). From GFZ nowcast daily maxima (n = 30): ≤2.67 on 19 days (63 %), 3.00–3.67 on 6 (20 %), 4.00–4.67 on 3 (10 %), ≥5 on 2 (7 %) [4]. The question's own background ("one to two G1 days per month, active days a few times per month") agrees. The NOAA feed for 24–30 Nov gives daily maxima 1.67, 3.00, 2.33, 2.33, 4.67, 3.67, 2.00 [1].

### Inside view

- **Recurrence timing puts 10 Dec in a gap.** November's disturbances came from recurrent coronal-hole high-speed streams: 31 Oct–1 Nov (G2), 7–8 Nov (large negative-polarity hole, G1), 19 Nov (CH159, NOAA Kp 5), 28 Nov (Kp 4.67) [1][5][6]. Adding 27 days puts their returns at ~27–28 Nov, ~4–5 Dec, ~15–16 Dec and ~25 Dec. SWPC's 27-day outlook and weekly forecast (30 Nov) flag G1 on 4 Dec, active 5/16/25 Dec, unsettled 6–7 and 15 Dec, and quiet Kp 2 for 8–14 Dec [2][3]. Mid-November (13–17 Nov) was quiet, so the background's "mid-November stream returns ~10–11 Dec" points at a quiet stretch. This moves ~4 pp from the ≥4 bins to the bottom bin.
- **Against too much confidence in quiet:** the 27-day outlook has no published skill score and is near-climatological at long range [7]; streams arrive a day late or early (the 17–18 Nov watch verified on 19 Nov) [6]; SWPC expects >2 MeV electron flux high 6–15 Dec, consistent with lingering fast wind [3]; and NOAA's estimated Kp reads a third higher than GFZ on some days (25 Nov: 3.00 vs 2.67) [1][4], and a daily max over 8 intervals easily touches 3.00 on an "unsettled" day. That moves ~5 pp from ≤2.67 to 3.00–3.67.
- A CME is a small additional tail: activity is very low (M-flare probability 5 %), no Earth-directed CMEs.

Result: ≤2.67 57 %, 3.00–3.67 27 %, 4.00–4.67 11 %, ≥5.00 5 %.

### Evidence

- NOAA Kp feed, 24 Nov–1 Dec 2026: quiet to active, max 4.67 on 28 Nov [1] (accessed 2026-12-01).
- 27-day outlook issued 2026-11-30 05:08 UTC: Dec 08–14 Ap 5, Kp 2 [2].
- Weekly highlights 30 Nov: mostly quiet apart from recurrent CH HSS days listed above; electrons high 6–15 Dec [3].
- 3-day forecast issued 2026-12-01 00:30: max Kp 1.67 through 3 Dec, no recurrent features forecast [8].
- GFZ nowcast Nov 2026 daily-max counts 19/6/3/2 [4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi / Polymarket | none found | 2026-12-01 | no market on 10 Dec Kp |
| SWPC 27-day outlook | largest Kp 2 on 10 Dec | 2026-11-30 | official long-range guidance |

### What would change my mind

A coronal hole crossing the central meridian around 5–7 Dec that was not present last rotation (a new or grown hole), or an Earth-directed CME launched 6–9 Dec, would shift mass up sharply. Conversely, if the 4–5 Dec stream fails to appear, the whole recurrence picture is weaker than assumed and the forecast should be closer to the November base rate.

### Sources

1. NOAA SWPC planetary K-index JSON — https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json (accessed 2026-12-01)
2. NOAA SWPC 27-day outlook — https://services.swpc.noaa.gov/text/27-day-outlook.txt (accessed 2026-12-01)
3. NOAA SWPC Weekly Highlights and Forecasts — https://services.swpc.noaa.gov/text/weekly.txt (accessed 2026-12-01)
4. GFZ Kp nowcast file — https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_nowcast.txt (accessed 2026-12-01)
5. SIDC ursigram via SpaceWeatherLive, 19 Nov 2026 — https://www.spaceweatherlive.com/en/archive/2026/11/19/sidc-ursigram.html (accessed 2026-12-01)
6. Watchers, G1 watch 17–18 Nov 2026 — https://watchers.news/2026/11/17/g1-geomagnetic-storm-watch-kp-4-67-november-17-18-2026/ (accessed 2026-12-01; search summary only)
7. SWPC forecast verification — https://www.swpc.noaa.gov/content/forecast-verification (accessed 2026-12-01; search summary only)
8. NOAA SWPC 3-day forecast — https://services.swpc.noaa.gov/text/3-day-forecast.txt (accessed 2026-12-01)

**Question**: [What will be the highest planetary K index (Kp) recorded on 10 December 2026 (UTC)?](https://www.metaculus.com/questions/46863/)
**Date**: 2026-12-01
**Forecast**: Median 57.0% (Kp 2.67 or lower), IQR [48.0%, 65.0%]
**Thesis**: November 2026's daily-max Kp base rate is 63/20/10/7 % across the four bins; 10 Dec falls between the recurrent coronal-hole streams expected 4–6 Dec and 15–16 Dec, and SWPC's 27-day outlook forecasts Kp 2 for it. Held back from more confidence by the outlook's low long-range skill, stream timing slips, and NOAA's estimated Kp easily touching 3.00 on an unsettled day.

## Resolution — 2026-12-13

Resolved **Kp 2.67 or lower** (synced from the Metaculus API). The bot's forecast was 0.57 [0.48, 0.65]. Official spot peer score: +51.40.
