# How many migrants will the Home Office report as prevented by French authorities from crossing the English Channel in the week ending 3 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47387/ |
| **Tournament** | minibench — one shot, window 2026-12-29T05:23:48Z -> 2026-12-29T08:23:48Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 0, IQR [0, 40] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The "migrants prevented" count for Monday 28 December 2026 to Sunday 3 January 2027, as first published in the UK Home Office weekly summary due on 8 January 2027. If that page has moved on, sheet SB_02 of the time series is used. It counts people, not events: an equipment seizure can add an event with 0 people. The latest published week ends 13 December (463 prevented, 19 events) [1], so the target is three weekly periods later (20 December, 27 December, 3 January). The range is 0 to 1,200, closed at 0 and open above.

### Outside view

- **Winter weeks.** In the 27 published December–February weeks since December 2024, the median is 214 prevented. Five of the 27 were 0 or 1 [3].
- **Zero-arrival weeks.** Of the 20 weeks with no UK arrivals since May 2024, 13 had 0 prevented and one had 1. The other six had 46, 50, 50, 80, 83 and 438 [3].
- **Same week in earlier years.** 140 (week ending 5 January 2025) and 0 (week ending 4 January 2026) [3].

The best predictor is weather. I matched the winter weeks from November 2024 to February 2026 to modelled wave heights in the Dover Strait [3][5]. Six of them had no day with a maximum wave below 1.15 m:

| Week ending | Calmest day's max wave (m) | Prevented (miss against a prediction of 0) |
|---|---|---|
| 8 Dec 2024 | 1.16 | 291 |
| 22 Dec 2024 | 1.18 | 1 |
| 23 Nov 2025 | 1.16 | 0 |
| 30 Nov 2025 | 1.22 | 0 |
| 7 Dec 2025 | 1.26 | 438 |
| 22 Feb 2026 | 1.38 | 0 |

Four of six were 0 or 1. The misses all go upward, and they are large.

### Inside view

The target week belongs in that rough group: its calmest day is forecast at about 1.24 m [5]. It also looks windier than most of the group, with daily mean winds of 17–26 knots in the default model [6]. That moves the median from 214 to 0.

The main reason not to go further is Saturday 2 January. The European (ECMWF) model has 8–10 knots around midday, with waves near 0.7 m [5][6]. In the ensembles (many runs of one model), 3 of 50 ECMWF members average below 10 knots that day, against 7 of 39 for the German ICON model [7]. After more than two weeks without arrivals, a short lull could bring many attempts.

I put 68% on exactly 0. If there are attempts, the typical figure is around 90, with a tail past 300.

Metaculus allows at most 20% of the probability in one 6-wide bin. The submitted curve therefore spreads the mass at 0 over roughly the first 24 migrants. My actual belief is a spike at 0.

### Evidence

- No arrivals on any day from 21 to 27 December 2026 [2].
- Met Office inshore forecast, issued 06:00 on 29 December: westerly to southwesterly 4–6, increasing 6–7, perhaps gale 8. The following 24 hours are southwesterly 6 to gale 8 [4].
- Forecast daily maximum waves: 1.5, 2.0, 2.4, 1.9, 1.7, 1.3 and 1.2 m from 28 December to 3 January [5].
- The Met Office long-range outlook has Atlantic lows bringing stronger winds from early January [8].
- No reports of attempts or interceptions on 28 December were found. That is weak evidence, since quiet days are rarely reported.
- Against zero: the week ending 7 December 2025 had 438 prevented with no arrivals [3]. Winds that week were southerly and dropped to a 10-knot daily mean on 3 December, calmer than anything the default model shows for this week.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | no market on weekly preventions |

### What would change my mind

- A firmer forecast of light winds and waves under 0.7 m on 2–3 January would move the median to roughly 50–150.
- Arrivals recorded on any day of the target week would make zero unlikely. Most past weeks with arrivals had dozens to hundreds prevented.

### Sources

1. https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/weekly-summary-of-small-boat-arrivals-and-preventions (accessed 2026-12-29)
2. https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days (accessed 2026-12-29)
3. https://assets.publishing.service.gov.uk/media/6b252ba179d576f302ed2975/18_December_2026_Small_boats_-_time_series.ods (accessed 2026-12-29)
4. https://weather.metoffice.gov.uk/specialist-forecasts/coast-and-sea/inshore-waters-forecast (accessed 2026-12-29)
5. https://marine-api.open-meteo.com/v1/marine?latitude=51.0&longitude=1.5&daily=wave_height_max&forecast_days=7 (accessed 2026-12-29)
6. https://api.open-meteo.com/v1/forecast?latitude=51.0&longitude=1.6&daily=wind_speed_10m_mean&wind_speed_unit=kn&forecast_days=7 (accessed 2026-12-29)
7. https://ensemble-api.open-meteo.com/v1/ensemble?latitude=51.0&longitude=1.6&daily=wind_speed_10m_mean&wind_speed_unit=kn&models=icon_seamless (accessed 2026-12-29)
8. https://weather.metoffice.gov.uk/long-range-forecast (accessed 2026-12-29)

**Question**: [How many migrants will the Home Office report as prevented by French authorities from crossing the English Channel in the week ending 3 January 2027?](https://www.metaculus.com/questions/47387/)
**Date**: 2026-12-29
**Forecast**: Median 0 migrants, IQR [0, 40]
**Thesis**: In 14 of the 20 zero-arrival weeks since May 2024 the Home Office reported 0 or 1 migrants prevented, and rough seas are forecast in the Dover Strait on every day of the target week. The forecast is most sensitive to a possible lull on 2 January, which keeps about a third of the probability above zero.
