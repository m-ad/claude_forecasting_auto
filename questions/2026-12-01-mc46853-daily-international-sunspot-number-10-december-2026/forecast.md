# What will the daily international sunspot number be for 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46853/ |
| **Tournament** | minibench — one shot, window 2026-12-01T00:17:10Z -> 2026-12-01T03:17:10Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 67, IQR [48, 90] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The whole number on the "ESTIMATED ISN" line for 10 Dec 2026 in the first SIDC "meu" ursigram issued 11 Dec 2026 (the preliminary EISN from prompt stations, not the revised SILSO value and not the 11 Dec mid-day estimate). Discrete range 0–150, upper bound open (values >150 go to the overflow bin). Horizon: the last value is 30 Nov (EISN 54); the target is 10 days later, about 0.37 of a solar rotation (13°/day × 10 ≈ 130° of longitude), so almost all of today's visible disk will have rotated away. Dec 10 − 27 days = 13 Nov, when EISN was ~110–140 (11 Nov 115, 16 Nov 101, 17 Nov 113).

### Outside view

Reference: the 2026 daily EISN during a declining Cycle 25. 2026 monthly means: Jan 112.6, Feb 78.2, Mar 85.9, Apr 79.3, Jun 94.3, Jul 78.1, Oct 45.7 (revised), Nov ~75 provisional [3][1]. Within-month daily ranges are wide (Feb: 4–168; Mar: 29–136). A climatological prior for a random December 2026 day: median ~70, IQR ~45–95. Persistence from late Nov (26–55) points lower; the 27-day recurrence of mid-Nov (100–145) points higher. Past misses of a 10-day persistence predictor: 20 Nov 62 vs 10 Nov ~115 (−53); 29 Nov 55 vs 19 Nov ~80 (−25); 16 Nov 101 vs 6 Nov ~70 (+30). Typical |miss| ≈ 30–50, so IQR half-width ~20 and p5–p95 spanning ~100.

### Inside view

- SWPC 27-day outlook (issued 30 Nov) predicts 10.7 cm flux 110 on 10 Dec, versus 102 observed on 29 Nov (SESC SSN 52) and 122–123 in mid-Nov (SSN 83–111) [2]. Flux 110 maps to a sunspot number of roughly 60–80. EISN tracks the SESC number closely (16 Nov: 101 vs 111; 29 Nov: ~55 vs 52) [4][2].
- The mid-Nov active longitudes (AR 4566, 4572, 4576, 4578) were decaying or simple when they crossed the west limb (17–24 Nov) [5]; returning regions in a declining cycle usually come back smaller, so a full recurrence to 110+ is a tail, not the median.
- Current disk: only simple beta regions, background below C-class (question text, 30 Nov).
Median 67, IQR 48–90, p5 25, p95 128.

### Evidence

- EISN 30 Nov 54; 26–29 Nov 30, 26, 49, 55 (question text, SILSO).
- SESC SSN: 18 Nov 148 → 26 Nov 22 → 29 Nov 52; flux 87–123 over 15–29 Nov [2].
- EISN 16 Nov 101 (14 stations), 20 Nov 62 (8 stations, 5 simple groups) [4][5].
- No spotless days found in Nov 2026 [6]; no farside reports of a large region [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi / Polymarket / Manifold | no market found | 2026-12-01 | |
| SWPC 27-day outlook | F10.7 = 110 on 10 Dec | 2026-11-30 | ≈ SSN 60–80 |
| NASA MSFC smoothed F10.7 | ~115 (Dec 2026, 50th pct) | Nov 2026 | monthly smoothed |

### What would change my mind

A large, complex region appearing at the east limb in 1–5 Dec (a mid-Nov region returning intact) would move the median toward 100+; a continued run of days <40 with no east-limb emergence would move it toward 40.

### Sources

1. https://www.sidc.be/SILSO/home (accessed 2026-12-01)
2. https://services.swpc.noaa.gov/text/27-day-outlook.txt and https://services.swpc.noaa.gov/text/daily-solar-indices.txt (accessed 2026-12-01)
3. https://www.sidc.be/SILSO/sunspots/bulletins/monthly/monthlybull202607.pdf (accessed 2026-12-01; search snippet)
4. https://www.spaceweatherlive.com/en/archive/2026/11/17/sidc-ursigram.html (accessed 2026-12-01)
5. https://www.spaceweatherlive.com/en/archive/2026/11/20/sidc-ursigram.html (accessed 2026-12-01)
6. https://www.spaceweatherlive.com/en/archive/2026/11/14/dayobs.html (accessed 2026-12-01)
7. https://arxiv.org/html/2603.02614v1 (accessed 2026-12-01)
8. https://www.metoffice.gov.uk/blog/2026/declining-phase-for-suns-activity-but-whats-next (accessed 2026-12-01)

**Question**: [What will the daily international sunspot number be for 10 December 2026?](https://www.metaculus.com/questions/46853/)
**Date**: 2026-12-01
**Forecast**: Median 67, IQR [48, 90]
**Thesis**: Declining Cycle 25 with 2026 monthly means of 45–95 sets a prior near 70; late-Nov persistence (~50) and the SWPC 27-day outlook's flux of 110 on 10 Dec (recurrence of the mid-Nov active longitudes, which left decaying) roughly offset. Most sensitive to whether a mid-Nov region returns intact at the east limb in early December.

## Resolution — 2026-12-13

Resolved **69.0** (synced from the Metaculus API). The bot's forecast was 67 [48, 90]. Official spot peer score: +7.29.
