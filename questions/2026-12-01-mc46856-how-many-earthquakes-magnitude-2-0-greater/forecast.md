# How many earthquakes of magnitude 2.0 or greater will the USGS record within 30 km of the 28 November 2026 Manhattan Beach epicenter during 10 December 2026 (UTC)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46856/ |
| **Tournament** | minibench — one shot, window 2026-12-01T02:13:49Z -> 2026-12-01T05:13:49Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 0.24, IQR [-0.13, 0.82] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The count of ComCat events (type earthquake, M ≥ 2.0) within 30 km of 33.857°N, 118.460°W with origin time in [2026-12-10 00:00, 2026-12-11 00:00) UTC, as the FDSN query returns it at 12:00 UTC on 11 Dec. The mainshock was 2026-11-28 17:30 UTC, so the target window is days 11.27–12.27 after it. Integer outcome; 0–10 in range, 10+ open above. As of 2026-12-01 ~03:10 UTC the same query returns 57 events since the mainshock (incl. it): 39 on 28 Nov, 15 on 29 Nov, 3 on 30 Nov, 0 so far on 1 Dec [1].

### Outside view

Two components: (a) background M2+ in this 30 km circle: 185 events from 2021-01-01 to 2026-11-28 ≈ 0.09/day [2]; (b) aftershocks. Analogue: the 2014 M5.1 La Habra sequence (similar size: 45 M2+ in its first 2 days vs 55 here) produced 2 M2+ in days 9–14, ≈ 0.4/day incl. background [3]. Omori p for California sequences averages ~1.1 (range 0.7–1.8) [4]. Poisson with mean 0.4 → P(0) ≈ 67%.

### Inside view

Fitting K·ln(t2/t1) (p = 1) to the 3 events on day 1–2 gives K ≈ 4.3 → ~0.37/day at t ≈ 11.8 d; the 17:1 ratio of day 0 to day 1 and the 14.5 h of silence since 30 Nov 12:37 UTC suggest p > 1, i.e. ~0.2–0.3/day of aftershocks. Adding background ~0.09 gives a mean of ~0.35. I widen the right tail for clustering (a late M3.5–4 aftershock brings its own M2s in hours) and the ~4%/week chance of a larger event [5]. Distribution: P(0) 68%, P(1) 22%, P(2) 6%, P(3) 2%, P(≥4) 2%.

### Evidence

- ComCat M2+ daily counts 28 Nov–1 Dec: 39 / 15 / 3 / 0 (as of 03:10 UTC) [1].
- USGS aftershock forecast, later version: week M3+ 78%, M4+ 26%, M5+ 4% [5].
- Lucy Jones: sequence "a bit more active than average, well within the normal range"; M3s possible for 1–2 weeks [6].
- No December news of renewed activity (searched 2026-12-01).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi / Polymarket | no market on this count | 2026-12-01 | only M7/M8-in-2026 markets |

### What would change my mind

A renewed burst (an M4+ aftershock in the days before 10 Dec) would push the mean to several events; conversely a fully quiet week would make 0 more likely still. The decay exponent is the most sensitive input.

### Sources

1. USGS FDSN event query, M2+, 30 km, since 2026-11-28 — https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2026-11-28T17:00:00&latitude=33.857&longitude=-118.46&maxradiuskm=30&minmagnitude=2.0&eventtype=earthquake (accessed 2026-12-01)
2. USGS FDSN count, same circle, 2021-01-01 to 2026-11-28 — https://earthquake.usgs.gov/fdsnws/event/1/count?starttime=2021-01-01&endtime=2026-11-28&latitude=33.857&longitude=-118.46&maxradiuskm=30&minmagnitude=2.0&eventtype=earthquake (accessed 2026-12-01)
3. USGS FDSN count, La Habra 2014, days 9–14 — https://earthquake.usgs.gov/fdsnws/event/1/count?starttime=2014-04-07T04:09:00&endtime=2014-04-12T04:09:00&latitude=33.932&longitude=-117.916&maxradiuskm=30&minmagnitude=2.0&eventtype=earthquake (accessed 2026-12-01)
4. Generalized Omori–Utsu law for aftershock sequences in southern California, GJI — https://academic.oup.com/gji/article/201/2/965/579843 (accessed 2026-12-01)
5. USGS event page ci41581136 — https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136 (accessed 2026-12-01)
6. KTLA, "Could a bigger earthquake follow Manhattan Beach's 5.0 quake?" — https://ktla.com/news/earthquakes/could-a-bigger-earthquake-follow-manhattan-beach-5-0-quake/ (accessed 2026-12-01)

**Question**: [How many earthquakes of magnitude 2.0 or greater will the USGS record within 30 km of the 28 November 2026 Manhattan Beach epicenter during 10 December 2026 (UTC)?](https://www.metaculus.com/questions/46856/)
**Date**: 2026-12-01
**Forecast**: Median 0.24 quakes, IQR [-0.13, 0.82] (i.e. P(0) 68%, P(1) 22%, P(≥2) 10%)
**Thesis**: The ComCat M2+ count fell from 52 on day 0 to 3 on day 1 and 0 since; Omori decay plus ~0.09/day background and the La Habra 2014 analogue (~0.4/day in week 2) give an expected ~0.35 events on 10 Dec. Most sensitive to a renewed burst from a late M4 aftershock.

## Resolution — 2026-12-13

Resolved **0.0** (synced from the Metaculus API). The bot's forecast was 0.24 [-0.13, 0.82]. Official spot peer score: +30.69.
