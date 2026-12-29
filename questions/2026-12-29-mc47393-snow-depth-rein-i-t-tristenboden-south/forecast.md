# What will the snow depth at Rein i.T. Tristenboden, South Tyrol, be on 8 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47393/ |
| **Tournament** | minibench — one shot, window 2026-12-29T09:52:18Z -> 2026-12-29T12:52:18Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 167.5, IQR [158, 178] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the SnowSure daily-series entry dated 2027-01-08 (the newest reading of that UTC day, unrounded JSON value) for station 54100SF, 2,450 m. If that entry is missing, the 7 January or then the 6 January entry is used; with none of the three, the question is annulled. The latest value is 149.9 cm (29 December, 09:10 UTC), so 10 days remain. The background text's 168.9 cm for 26 December has since been replaced by 166.1. Both bounds (100 and 280 cm) are open. The last value is 50 cm above the lower bound.

### Outside view

The reference class is this station's own 10-day depth changes this season, set against ECMWF model precipitation for the same grid point. A rough rule, change ≈ 0.85 cm per mm − 12 cm, was chosen by eye on these overlapping windows, so the misses are in-sample:

| Window start | Precipitation (mm) | Rule (cm) | Actual (cm) | Miss (cm) |
|---|---|---|---|---|
| 9 Nov | 42 | +24 | +15 | −9 |
| 14 Nov | 25 | +9 | +12 | +3 |
| 4 Dec | 51 | +31 | +44 | +13 |
| 9 Dec | 60 | +39 | +30 | −9 |
| 14 Dec | 88 | +62 | +77 | +15 |

The mean absolute miss is about 10 cm, before any error in the precipitation forecast. I found no multi-year series for this station.

### Inside view

- **Settlement: about −14 cm.** The pack fell from 182 to 150 cm in four days, and the daily loss is slowing (16, 7, 6.5 cm). Colder air from 1 January should slow it further.
- **New snow: about +32 cm net.** The ECMWF and GFS ensembles both average about 51 mm for 31 December–8 January, with medians near 48 mm. The single high-resolution runs are drier (about 42 and 30 mm). PeakVisor's middle run gives 44 cm of new snow by 11 January.
- **Model check.** A layered settlement model (`model.py`) fitted to December gave very different medians: 181 cm on ECMWF and 116 cm on GFS. The ECMWF fit has almost no further settlement and the GFS fit has implausibly strong settlement. I therefore used neither as the forecast, and relied on the rule above with judgement.
- **Result.** Median 167.5 cm. The spread combines settlement error, precipitation spread and wind drift at the sensor.

### Evidence

- 24–29 December readings: 156.2, 182.1, 166.1, 158.9, 152.4, 149.9 cm [1].
- ECMWF run: 13 mm on 31 December, 18 mm on 2–3 January, about 9 mm on 4–8 January [2].
- Ensemble totals, 31 December–8 January: ECMWF 5th–95th percentile 31–75 mm; GFS 37–66 mm [3].
- Province forecast (29 December): precipitation on 31 December, light snow on the main ridge on 2 January, some snow with north foehn on 3 January [5].
- Meteogiornale (27 December) expects no major precipitation between Epiphany and 10 January, which argues for the lower side [7].
- At Weissfluhjoch (2,540 m, March 2006), depth fell from about 210 to 182 cm in 10 days (read from a plot) [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | |
| PeakVisor (ECMWF ensemble) | 44 cm new snow; 69 cm in 1 run of 10 | 2026-12-28 | Upper Ahr Valley, 29 Dec–11 Jan |

### What would change my mind

The forecast is most sensitive to the 31 December and 2–3 January fronts. If they bring under 20 mm in total, or north wind strips the site, the reading would probably be near or below 150 cm. A storm stalling on the main ridge, or a wet 6–8 January as in a minority of ensemble members, would put it above 190 cm.

### Sources

1. SnowSure station JSON — https://snowsure.ai/api/v1/stations/it/bolzano-rein-i-t-tristenboden (accessed 2026-12-29)
2. Open-Meteo forecast API (ECMWF, GFS, ICON) — https://api.open-meteo.com/v1/forecast (accessed 2026-12-29)
3. Open-Meteo ensemble API (ECMWF, GFS) — https://ensemble-api.open-meteo.com/v1/ensemble (accessed 2026-12-29)
4. PeakVisor South Tyrol snow report — https://peakvisor.com/snow-report/south-tyrol (accessed 2026-12-29)
5. South Tyrol weather service — https://wetter.provinz.bz.it/de/suedtirolwetter (accessed 2026-12-29)
6. ISSW 2009 snow settlement paper — https://arc.lib.montana.edu/snow-science/objects/issw-2009-0132-0135.pdf (accessed 2026-12-29)
7. Meteogiornale — https://www.meteogiornale.it/2026/12/meteo-news/nuova-gran-neve-sulle-alpi-subito-a-inizio-2027/ (accessed 2026-12-29)

**Question**: [What will the snow depth at Rein i.T. Tristenboden, South Tyrol, be on 8 January 2027?](https://www.metaculus.com/questions/47393/)
**Date**: 2026-12-29
**Forecast**: Median 167.5 cm, IQR [158 cm, 178 cm]
**Thesis**: Depth was 149.9 cm on 29 December and still settling, but ECMWF and GFS ensembles average about 50 mm of precipitation by 8 January, which this season's 10-day changes suggest outweighs settlement by roughly 18 cm. The forecast is most sensitive to how much the 31 December and 2–3 January fronts deliver.
