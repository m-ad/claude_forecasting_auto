# Will the number of migrants prevented by French authorities exceed the number of migrants detected arriving by small boat in the week ending 3 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47380/ |
| **Tournament** | minibench — one shot, window 2026-12-29T00:40:51Z -> 2026-12-29T03:40:51Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 10.0%, IQR [6.0%, 16.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

YES if, in the row for the week Monday 28 December 2026 to Sunday 3 January 2027 of the UK Home Office weekly summary, "Migrants prevented" is strictly greater than "Migrants arrived". A tie, including 0 vs 0, is NO. The row is expected on Friday 8 January 2027. A placeholder zero for preventions that a later update replaces with a non-zero figure counts as the later figure. The latest published week ended 13 December 2026 (405 arrived, 463 prevented), so the target is three weekly rows later (20 December, 27 December, 3 January). With zero arrivals, a single prevented person is enough for YES, so the question is mostly whether the French record any prevention in a rough-weather week. The background text says prevention led in 4 of the last 10 weeks; its own table shows 3 (weeks ending 15 November, 29 November and 13 December).

### Outside view

From the Home Office time series [3], which has preventions for 137 weeks (weeks ending 5 May 2024 to 13 December 2026):

| Reference class | Prevented > arrived | Share |
|---|---|---|
| All weeks | 31 of 137 | 23% |
| Weeks with zero arrivals | 7 of 20 | 35% |
| Weeks with 1–100 arrivals | 3 of 6 | 50% |

The other 13 zero-arrival weeks were all 0–0 ties. Early-January weeks: 61 vs 140 (2025) and 0 vs 0 (2026). I start at about 30%.

### Inside view

Weather separates the zero-arrival weeks. I compared daily mean wind near Boulogne [6] for the zero-arrival weeks I could check:

- **Weeks with 46 or more people prevented** had at least one day averaging about 10 knots or less. Examples are the weeks ending 2 June 2024 (8.1), 8 June 2025 (8.0), 7 December 2025 (9.9), 1 February 2026 (4.8) and 29 November 2026 (7.3).
- **A calm day was not sufficient.** The weeks ending 24 November 2024 and 4 January 2026 had calm days and still finished 0–0.
- **The one checked week with no day below 11 knots** (ending 2 November 2025) finished 0–0.

The target week looks rougher than any of these. Five weather models give daily means of roughly 15–27 knots from 28 December to 1 January. The calmest day is 2 January, at 12.5 knots in the ECMWF (European) model and 18–25 knots in the UK and US models [5]. ECMWF shows a marginal lull that afternoon, with waves of 0.6–0.8 m [7].

My rough split (judgement, not a fitted model):

- About 80%: no meaningful launch activity. This is almost always 0–0, with a small chance of a stray prevention (one week recorded a single person prevented).
- About 20%: some attempts, most likely around 2–3 January. YES is then a little under even, because a successful crossing after a long pause can bring more arrivals than preventions, as in the week ending 6 December 2026 (1,248 vs 227).

Together these give about 10%.

### Evidence

- Zero arrivals on every day from 21 to 27 December 2026 (page updated 28 December) [2].
- The question background gives 8 December as the last day with an arrival, so there may be pent-up demand.
- Met Office shipping forecast for Dover, issued 00:15 UTC on 29 December: westerly backing south-westerly 4 to 6, increasing 6 or 7 later, sea becoming moderate or rough [8].
- The strongest evidence against my view is the week ending 7 December 2025: mostly windy, zero arrivals, yet 438 people prevented in 11 events [3].
- No reports found of crossings, rescues or preventions on 26–28 December. That is an absence of reports, not proof of no activity.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | no market on weekly arrivals or preventions |

### What would change my mind

- A forecast shift to a calm night on 1–2 or 2–3 January would raise the chance of attempts, and with it the chance of YES.
- Any French report of launches stopped between 28 December and 3 January with no UK arrivals would make YES likely.

### Sources

1. UK Home Office, weekly summary of small boat arrivals and preventions: https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/weekly-summary-of-small-boat-arrivals-and-preventions (accessed 2026-12-29)
2. UK Home Office, small boat arrivals, last 7 days: https://www.gov.uk/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats/migrants-detected-crossing-the-english-channel-in-small-boats-last-7-days (accessed 2026-12-29)
3. UK Home Office, small boats time series, 18 December 2026, table SB_02: https://assets.publishing.service.gov.uk/media/6b252ba179d576f302ed2975/18_December_2026_Small_boats_-_time_series.ods (accessed 2026-12-29)
4. Boatwatch weekly table, used as a cross-check: https://boatwatch.uk/weekly (accessed 2026-12-29)
5. Open-Meteo multi-model wind forecast, 51.0N 1.6E: https://api.open-meteo.com/v1/forecast?latitude=51.0&longitude=1.6&daily=wind_speed_10m_max,wind_speed_10m_min,wind_speed_10m_mean&wind_speed_unit=kn&models=ecmwf_ifs025,gfs_seamless,ukmo_seamless,meteofrance_seamless,icon_seamless&start_date=2026-12-28&end_date=2027-01-04 (accessed 2026-12-29)
6. Open-Meteo historical wind, same point (one of several date ranges used): https://archive-api.open-meteo.com/v1/archive?latitude=51.0&longitude=1.6&daily=wind_speed_10m_max,wind_speed_10m_min,wind_speed_10m_mean&wind_speed_unit=kn&start_date=2025-12-01&end_date=2025-12-07 (accessed 2026-12-29)
7. Open-Meteo marine forecast, ECMWF waves: https://marine-api.open-meteo.com/v1/marine?latitude=51.0&longitude=1.6&hourly=wave_height&models=ecmwf_wam025&start_date=2026-12-29&end_date=2027-01-03 (accessed 2026-12-29)
8. Met Office shipping forecast: https://weather.metoffice.gov.uk/specialist-forecasts/coast-and-sea/shipping-forecast (accessed 2026-12-29)

**Question**: [Will the number of migrants prevented by French authorities exceed the number of migrants detected arriving by small boat in the week ending 3 January 2027?](https://www.metaculus.com/questions/47380/)
**Date**: 2026-12-29
**Forecast**: Median 10.0%, IQR [6.0%, 16.0%]
**Thesis**: French preventions exceeded arrivals in 7 of 20 zero-arrival weeks since May 2024, and the other 13 were 0–0 ties, which resolve NO. Strong westerly winds and rough seas are forecast for nearly all of 28 December to 3 January, so a 0–0 week is the most likely result. The forecast is most sensitive to whether a marginal lull around 2 January allows launch attempts.
