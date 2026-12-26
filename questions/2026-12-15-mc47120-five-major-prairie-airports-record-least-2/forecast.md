# Will any of the five major Prairie airports record at least 2 cm of snowfall on December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47120/ |
| **Tournament** | minibench — one shot, window 2026-12-15T20:03:02Z -> 2026-12-15T23:03:02Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 22.0%, IQR [16.0%, 29.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves YES if, in ECCC's December 2026 daily data report, "Total Snow (cm)" for 25 December 2026 is ≥ 2.0 cm at any of five stations: Calgary Intl A (3031092), Edmonton Intl A (3012216), Saskatoon Intl A (4057152), Regina Intl A (4016566) or Winnipeg Intl A (5023227). A trace counts as 0. If Total Snow is blank or "M", Total Precip (mm) is read as cm instead (1 mm counts as 1 cm, a generous fallback: 2 mm of precip would count). Values are read as of 23:59 UTC on 26 Dec. The day is the station's local climatological day. Christmas Day is 10 days from today, which is beyond useful deterministic forecast skill.

### Outside view

These figures are from the question's own climatology. Days with ≥ 2 cm of snow are about 3× as common as days with ≥ 5 cm: about 2.1 such days per December at Calgary and Edmonton, 2.4 at Saskatoon and Regina, and 3.6 at Winnipeg. Dividing by 31 days gives a per-day chance of about 6.8 %, 6.8 %, 7.7 %, 7.7 % and 11.6 %. As a cross-check, ECCC's "perfect Christmas" table counts years with measurable snow (≥ 0.2 cm) on Christmas Day, 1955–2007 [1]: Calgary 4 %, Edmonton 20 %, Saskatoon 22 %, Regina 38 % and Winnipeg 11 %. On a typical day with measurable snow, roughly a third of the time it reaches 2 cm, so this also gives about 2–12 % per site. If the five sites were independent, P(at least one) = 1 − (0.932² × 0.923² × 0.884) ≈ 35 %. They are not independent: Calgary–Edmonton and Saskatoon–Regina often share systems, and an Alberta clipper can hit several sites. Using about 3.5 effective independent sites gives roughly **26 %**.

### Inside view

- December 2026 has been unusually mild and dry across the Prairies (question background, as of 11 Dec).
- A very strong El Niño is in place [3]. The Weather Network's winter outlook expects fewer Prairie storms than usual, and CanSIPS (Environment Canada's seasonal forecast model) shows near- to below-average precipitation [4].
- Together these justify a modest cut, −4 pp. A single day's snowfall 10 days out is mostly noise around climatology, so the cut stays small.
- Kalshi's Christmas-snow market for Minneapolis is at 45 % for any measurable snowfall [2]. That suggests the northern Plains pattern around Christmas is not strongly suppressed, so I do not cut further.
- Result: about **22 %**.

### Evidence

- ECCC historical Christmas data: frequency of measurable snow on Christmas Day by city (1955–2007) [1].
- Kalshi 2026 Christmas-snow markets: Minneapolis 45 %, Milwaukee 39 %, NYC 21% (snapshot via search, 2026-12-15) [2].
- NOAA CPC El Niño Advisory, 13 Aug 2026, with >90 % odds of a very strong El Niño this winter (via TWN) [3].
- TWN 2026–27 western winter outlook: Prairie storms less frequent than usual [3]. Western Producer CanSIPS piece: near- to below-average precipitation [4].
- Clippers do produce Christmas snow: on 24–25 Dec 2022 one gave about 9 cm at Saskatoon and 11 cm at Regina [5].
- I found no published Christmas-specific 2026 forecast for the Prairies.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-15 | |
| Kalshi Minneapolis Christmas snow | 45 % | 2026-12-15 | any snowfall, a nearby US analog only |
| Polymarket / Manifold | none found | 2026-12-15 | |

### What would change my mind

- An active clipper track forecast for 24–26 Dec in the next week's runs would raise this.
- A persistent western ridge (chinook pattern) through Christmas would lower it toward 10 %.
- Winnipeg and Regina carry the most weight.

### Sources

1. ECCC, Historical Christmas snowfall data — https://www.canada.ca/en/environment-climate-change/services/weather-general-tools-resources/historical-christmas-snowfall-data.html (accessed 2026-12-15)
2. Kalshi Christmas markets — https://kalshi.com/christmas (accessed 2026-12-15; fetch failed, figures via search snippet)
3. The Weather Network, "El Niño in charge this winter, so what does it mean for Western Canada?" — https://www.theweathernetwork.com/en/news/weather/seasonal/2026-27-western-canadas-winter-sneak-peek (accessed 2026-12-15)
4. Western Producer, winter outlook pieces — https://www.producer.com/?p=327678 (accessed 2026-12-15)
5. CBC, heavy snowfall Saskatoon/Regina Christmas 2022 — https://www.cbc.ca/lite/story/1.6697763 (accessed 2026-12-15)
6. Metaculus question text — https://www.metaculus.com/questions/47120/ (accessed 2026-12-15)

**Question**: [Will any of the five major Prairie airports record at least 2 cm of snowfall on December 25, 2026?](https://www.metaculus.com/questions/47120/)
**Date**: 2026-12-15
**Forecast**: Median 22.0%, IQR [16.0%, 29.0%]
**Thesis**: Climatology gives each airport about a 7–12 % chance of a ≥ 2 cm snow day on any late-December date. Across five partly correlated sites that is about 26 %, per the question's climatology and ECCC Christmas data. A mild, dry December under a very strong El Niño trims it to about 22 %. The forecast is most sensitive to whether a clipper reaches Winnipeg or Regina on the day, which is not forecastable 10 days out.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 22.0% [16.0%, 29.0%]. Official spot peer score: +5.41.
