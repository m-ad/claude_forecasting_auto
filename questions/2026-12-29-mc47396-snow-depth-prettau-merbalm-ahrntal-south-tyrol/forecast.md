# What will the snow depth at Prettau Merbalm (Ahrntal, South Tyrol, 2,002 m) be at 07:00 CET on 8 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47396/ |
| **Tournament** | minibench — one shot, window 2026-12-29T10:42:03Z -> 2026-12-29T13:42:03Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 124.5, IQR [116.5, 134.5] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the median of the 10-minute snow-height readings (sensor HS, cm) at station 50360SF between 06:00 and 08:00 CET on 8 January 2027, as published by the Province of Bolzano's time-series service. If that window is empty, the reading closest to 07:00 is used. The latest value I saw is 107.1 cm (29 December, 11:30 CET), so just under 10 days remain. Both bounds (80 and 250 cm) are open. The current value is 27 cm above the lower one.

### Outside view

The reference class is this station's own 10-day depth changes this December, set against ECMWF model precipitation for a nearby grid point. A straight-line fit gives change ≈ 0.79 cm per mm − 10.9 cm. The windows overlap and the fit is in-sample, so the misses understate the true error:

| Window (07:00 to 07:00) | Precipitation (mm) | Actual change (cm) | Miss against fit (cm) |
|---|---|---|---|
| 5–15 Dec | 41 | +23 | +2 |
| 10–20 Dec | 63 | +25 | −15 |
| 14–24 Dec | 68 | +36 | −6 |
| 15–25 Dec | 79 | +76 | +24 |
| 16–26 Dec | 126 | +84 | −5 |

For about 42 mm, the fit gives +22 cm, or roughly 130 cm. The mean absolute miss is about 10 cm. The pack is now much deeper and fresher than in early December, so it should settle more than the fit implies.

### Inside view

- **Settlement: about −13 cm.** The 07:00 depth fell from 125.6 to 116.3, 111.6 and 108.9 cm on 26–29 December. The daily loss is slowing (9, 5, 3 cm), and colder air arrives from 1 January.
- **New snow: about +30 cm net.** The median ensemble member has about 43 mm of water (ECMWF) or 38 mm (GFS) for 31 December–7 January. I assume 0.74 cm of depth remains per mm.
- **Simulation.** Combining these in `model.py` gives a median of 124 cm and a 5–95% range of 106–156 cm. The settlement and depth-per-mm inputs are my judgement, not fitted values.

### Evidence

- Station readings: 73.1 cm (24 December), 119.0, 125.6, 116.3, 111.6 and 108.9 cm (29 December), all at 07:00 [1].
- Single model runs, 31 December–7 January: ECMWF about 41 mm, GFS 49 mm, GEM 34 mm and ECMWF's AI model 57 mm. For 31 December alone, most give 13–24 mm; the AI model gives 5 mm [2].
- Ensemble snowfall over the same days is mostly 15–50 cm, with one ECMWF member above 80 cm [3].
- The province forecasts snow around 31 December, light snow on the main ridge on 2 January, and some snow with north foehn on 3 January [4].
- UnserTirol24 says southern areas are favoured on 31 December, so the north may get less [5].
- Snowplaza (28 December) cites 20–30 cm as typical across the Alps on 2 January, which is wetter than the province's text [6].
- Meteogiornale sees a possible northerly intrusion around Epiphany, with low confidence [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | |

### What would change my mind

The forecast is most sensitive to the 31 December and 2–3 January fronts. If they bring under 20 mm in total, or foehn strips the site, the reading would probably be near 105–110 cm. If both overdeliver and a northerly spell follows on 6–7 January, it could exceed 150 cm.

### Sources

1. Province of Bolzano time-series service, station 50360SF — https://geoservices.buergernetz.bz.it/services/meteo/v1/timeseries?station_code=50360SF&sensor_code=HS&date_from=202612290900&date_to=202612291200 (accessed 2026-12-29)
2. Open-Meteo forecast API — https://api.open-meteo.com/v1/forecast (accessed 2026-12-29)
3. Open-Meteo ensemble API — https://ensemble-api.open-meteo.com/v1/ensemble (accessed 2026-12-29)
4. South Tyrol weather service — https://wetter.provinz.bz.it/de/suedtirolwetter (accessed 2026-12-29)
5. UnserTirol24 — https://www.unsertirol24.com/2026/12/29/silvester-oben-schnee-unten-regen-und-zu-neujahr-klirrende-kaelte/ (accessed 2026-12-29)
6. Snowplaza — https://www.snowplaza.de/weblog/wetterbericht-schnee-in-den-alpen-zu-silvester/ (accessed 2026-12-29)
7. Meteogiornale — https://www.meteogiornale.it/2026/12/meteo-news/nuova-gran-neve-sulle-alpi-subito-a-inizio-2027/ (accessed 2026-12-29)

**Question**: [What will the snow depth at Prettau Merbalm (Ahrntal, South Tyrol, 2,002 m) be at 07:00 CET on 8 January 2027?](https://www.metaculus.com/questions/47396/)
**Date**: 2026-12-29
**Forecast**: Median 124.5 cm, IQR [116.5 cm, 134.5 cm]
**Thesis**: Depth was 107 cm on 29 December and still settling, but ECMWF and GFS ensembles centre on about 40 mm of precipitation by 8 January, which should add roughly 30 cm against about 13 cm of further settlement. The forecast is most sensitive to how much the 31 December and 2–3 January fronts deliver.
