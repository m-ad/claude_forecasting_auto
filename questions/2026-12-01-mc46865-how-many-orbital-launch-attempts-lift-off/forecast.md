# How many orbital launch attempts will lift off worldwide between 00:00 UTC on 10 December and 12:00 UTC on 11 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46865/ |
| **Tournament** | minibench — one shot, window 2026-12-01T03:33:34Z -> 2026-12-01T06:33:34Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 1.09, IQR [0.33, 2.02] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The answer is the count of orbital launch attempts, worldwide and from any site or operator, that lift off between 00:00 UTC on 10 Dec 2026 and 12:00 UTC on 11 Dec 2026. That is a 36-hour window, 1.5 days. The count is read from the "Orbital launches" table of Wikipedia's "List of spaceflight launches in October–December 2026" as it stands at 23:59 UTC on 11 Dec. Launches missing from the table are added from McDowell's GCAT, and GCAT's liftoff time decides borderline cases.
- **Counts:** a failure counts if the vehicle lifted off. Air launches are dated by release from the carrier aircraft.
- **Does not count:** pad aborts and suborbital flights.
- **Bounds:** the count runs 0–6, with an open top: 7 or more falls above the top bin.
- **Arithmetic:** at ~0.75–0.85 launches per day (the recent pace), the window expects 1.1–1.3 launches. The only launch dated inside the window is a Long March 12 with SatNet satellites, 10 Dec 07:00 UTC, "TBC" and already slipped once.

### Outside view

**Long-run pace.** Flight Atlas counts 284 attempts in 2026 as of 1 Dec, which is 0.85 per day [2].

**Recent weeks are slower.** Flight Atlas weekly totals for the weeks of 4 Oct through 22 Nov were 3, 4, 7, 4, 6, 6, 4, 8: 42 launches in 56 days, or 0.75 per day [2]. Wikipedia's table gives 27 for November and 12 for 17–30 Nov, about 0.86 per day [1].

**SpaceX is flying less.** SpaceX is at 132 launches in 2026 against 165 in 2025 [6], and its Florida Falcon 9 flights paused after 20 Oct [6].

**Base rate.** At 0.8 per day, a Poisson count over 1.5 days has mean 1.2: P(0) ≈ 30 %, P(1) ≈ 36 %, P(≥2) ≈ 34 %. Real launch counts cluster more than a Poisson process does, so I widen the tails.

### Inside view

**Long March 12.** It is the one launch listed for the window, but Chinese dates this far out often slip by days, and this one has already slipped from ~24 Nov. I give it roughly 40 % of landing inside the window. It is already partly inside the base rate.

**Florida Falcon 9 restart.** The six-week gap announced on 21 Oct implies Florida Falcon 9 flights resume around early December (CHORUS is listed for early December from the Cape). That would push the pace back toward ~1 per day.

**Starlink.** No Starlink flight for 10–11 Dec is posted yet. That is normal, because they are added 1–2 weeks ahead.

**Result.** The mean is about 1.3. Resulting distribution:

| Launches | Probability |
|---|---|
| 0 | 0.30 |
| 1 | 0.34 |
| 2 | 0.21 |
| 3 | 0.10 |
| 4 | 0.035 |
| 5 or more | 0.015 |

### Evidence

- 2026-12-01: Flight Atlas statistics: 284 attempts year to date (276 reached orbit), SpaceX 132. Weekly totals for October–November are 3–8 [2].
- 2026-12-01: Flight Atlas future launches: the only launch dated 8–13 Dec is Long March 12 / SatNet, 10 Dec 07:00 UTC, TBC [3].
- 2026-12-01: The Wikipedia table lists nothing for 9, 11 or 12 Dec. November 2026 has 27 attempts on it [1].
- 2026-10-21: SpaceX's VP of Launch announced a "six-week gap" before the next Florida Falcon 9. Vandenberg kept flying [6].
- The same window in 2025 had at least 2 launches, both Falcon 9 Starlink flights [5]. That was in a year with a much higher SpaceX cadence.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi / Polymarket | no market for this window | 2026-12-01 | Kalshi runs monthly SpaceX-count markets; the page returned 429 [4] |

### What would change my mind

- **Florida restart.** A confirmed Florida Falcon 9 or Starlink flight dated 10–11 Dec would push the median toward 2. Florida flights remaining paused into mid-December would push it toward 1.
- **Long March 12 date.** A firm date for the Long March 12 inside the window would raise the median; another slip would lower it.

### Sources

1. https://en.wikipedia.org/wiki/List_of_spaceflight_launches_in_October%E2%80%93December_2026 (accessed 2026-12-01)
2. https://www.flightatlas.org/history/2026/statistics (accessed 2026-12-01)
3. https://www.flightatlas.org/future-launches (accessed 2026-12-01)
4. https://kalshi.com/markets/kxspacexcount (accessed 2026-12-01; fetch failed)
5. https://spaceflightnow.com/2025/12/10/live-coverage-spacex-to-launch-160th-falcon-9-rocket-of-2025/ (accessed 2026-12-01)
6. https://www.spacelaunchschedule.com/news/spacex-florida-launch-pause-starship-florida/ (accessed 2026-12-01)
7. https://nextspaceflight.com/launches/details/8451 (accessed 2026-12-01)

**Question**: [How many orbital launch attempts will lift off worldwide between 00:00 UTC on 10 December and 12:00 UTC on 11 December 2026?](https://www.metaculus.com/questions/46865/)
**Date**: 2026-12-01
**Forecast**: Median 1.09 launches, IQR [0.33, 2.02] launches
**Thesis**: The recent worldwide pace is about 0.75–0.86 launches per day, so the 36-hour window expects about 1.2 launches, with SpaceX's Florida Falcon 9 flights paused since October. One TBC Long March 12 is listed for 10 Dec. Most likely is 1 launch (~34 %), then 0 (~30 %) and 2 (~21 %). The count is most sensitive to whether Florida Falcon 9 flights resume by 10 Dec.

## Resolution — 2026-12-13

Resolved **1.0** (synced from the Metaculus API). The bot's forecast was 1.09 [0.33, 2.02]. Official spot peer score: +2.26.
