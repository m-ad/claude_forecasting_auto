# What will the minimum temperature at Central Park be on December 24, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47077/ |
| **Tournament** | minibench — one shot, window 2026-12-14T05:17:53Z -> 2026-12-14T08:17:53Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 36, IQR [32, 40] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the integer "MINIMUM" in the TEMPERATURE (F) section of the NWS OKX CLINYC report. Only the full-day report for Dec 24, 2026 counts: it is issued about 01:30 EST on Dec 25 (~06:22 UTC). The 4:30 PM preliminary report is ignored, and an amendment issued by Dec 26 replaces the original. The minimum covers the whole calendar day, 00:00–23:59 EST. It is not just the overnight low, so it can occur on the evening of the 24th if a front passes. The range is 15–50 °F and both ends are open, so a value below 15 or above 50 still resolves. Arithmetic: the target is 10 days ahead of today (Dec 14). That is beyond useful deterministic skill, so the forecast is climatology shifted by the week-2 outlook. The 1991–2020 normal minimum for Dec 24 is 32 °F. The record low is 6 °F (1983).

### Outside view

The reference class is the Central Park daily minimum on Dec 24, which has a normal of 32 °F. The daily SD of December minima is about 6–8 °F. That figure is my estimate and not a published one. A lead time of 10 days is near the limit of skill, so the predictor is climatology plus the CPC week-2 tilt. Past cases:
- 2015, a strong El Niño: the Dec 24 low was in the mid-60s (record warmth), about +30 °F against the normal.
- 1983: the record low of 6 °F, about −26 °F.
- 2025: the forecast called for lows "in the low 30s", which is near normal.

Errors of more than ±20 °F are rare but real. That argues for wide tails.

### Inside view

- **The warm signal is strong.** The CPC 8–14 day outlook was issued Dec 13 for Dec 21–27. It gives more than 70% odds of above-normal temperatures in the Northeast. A strong-to-very-strong El Niño is under way, and November 2026 was the warmest November on record at Central Park. December has been running 10–15 °F above normal. The polar vortex is forecast to stay stronger than average through most of December, which keeps cold air bottled up to the north.
- **The shift is partial.** A >70% above-normal tilt at week 2 typically means a mean anomaly of only about +3 to +6 °F. Ensemble spread also stays near climatological at that lead. I therefore shift the median by +4 °F, to 36 °F, and keep the spread close to climatology at about 6 °F SD.
- **The distribution is slightly left-skewed.** Mild, cloudy, rainy nights limit how warm the minimum can get, typically to the mid-40s. A frontal passage or a clear, calm night produces the cold tail.

### Evidence

- The CPC 6–10 day outlook for Dec 19–23 is above normal for NY and NJ. The 8–14 day outlook for Dec 21–27 is above normal across the Northeast with confidence above 70% (issued 2026-12-13) [2].
- The question background describes extended public forecasts for Dec 22–26 with temperatures from the mid-30s to the upper 40s and a Christmas high near 46 °F [1].
- On Dec 2–4, 2026, NBC New York wrote that "the outlook is for a warm middle and end to the month" [3].
- On 2026-12-09, the Boston Globe reported that the polar vortex is forecast to be stronger than average through most of December, with cold pools well to the north and west [4].
- In December 2015, the last comparable strong El Niño, Dec 24 set the date's record high of 72 °F [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | — |
| Kalshi KXLOWTNYC | no Dec 24 market found | 2026-12-14 | daily NYC low markets exist, usually listed a day or two ahead |
| Polymarket | none found | 2026-12-14 | only NYC daily-high markets from early December |

### What would change my mind

- An Arctic front timed for Dec 23–24 in the ensembles would pull the median down by about 8–10 °F.
- A warm, rainy southerly-flow event on the 24th would lift it into the mid-40s.
- The forecast is most sensitive to whether the week-2 warm tilt holds at the day-10 lead.

### Sources

1. Metaculus question 47077, text and background, cached in raw/metaculus-question-2026-12-14.json — https://www.metaculus.com/questions/47077/ (accessed 2026-12-14)
2. NOAA CPC 6–10/8–14 day prognostic discussion, issued 2026-12-13 — https://tgftp.ncep.noaa.gov/data/raw/fx/fxus06.kwbc.pmd.mrd.txt (accessed 2026-12-14)
3. NBC New York, "Super El Niño… snow-free December" — https://www.nbcnewyork.com/weather/weather-stories/super-el-nino-december-snow-nyc-2027-storm/6578697/ (accessed 2026-12-14)
4. Boston Globe, 2026-12-09, polar vortex stronger — https://www.bostonglobe.com/2026/12/09/metro/after-an-unusually-early-breakdown-polar-vortex-now-stronger-what-does-that-mean-us/ (accessed 2026-12-14; search snippet only)
5. Climate.gov, "Dissecting 2015's warm and wet December" — https://climate.gov/news-features/blogs/beyond-data/dissecting-2015s-warm-and-wet-december (accessed 2026-12-14; search snippet only)
6. NWS OKX Central Park daily minimum normals — https://www.weather.gov/media/okx/Climate/CentralPark/DailyMinTNormals.pdf (accessed 2026-12-14; search snippet only)
7. Secret NYC, snow-free December 2026 — https://secretnyc.co/meteorologists-predict-snow-free-december-nyc-2026/ (accessed 2026-12-14; search snippet only)

**Question**: [What will the minimum temperature at Central Park be on December 24, 2026?](https://www.metaculus.com/questions/47077/)
**Date**: 2026-12-14
**Forecast**: Median 36 °F, IQR [32 °F, 40 °F]
**Thesis**: The forecast starts from the Dec 24 climatological minimum of 32 °F. It shifts that +4 °F because the CPC 8–14 day outlook gives more than 70% odds of above-normal temperatures in the Northeast for Dec 21–27, during a very strong El Niño and with a strong polar vortex. The spread stays near climatological (about 6 °F SD) because the lead time is 10 days, and the forecast is most sensitive to an untimed cold-front passage on the 24th.

## Resolution — 2026-12-26

Resolved **above_upper_bound** (synced from the Metaculus API). The bot's forecast was 36 [32, 40]. Official spot peer score: -39.61.
