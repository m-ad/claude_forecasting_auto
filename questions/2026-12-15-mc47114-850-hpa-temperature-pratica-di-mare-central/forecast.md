# Will the 850 hPa temperature at Pratica di Mare (central Italy) be below 0 °C at 12:00 UTC on 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47114/ |
| **Tournament** | minibench — one shot, window 2026-12-15T11:17:38Z -> 2026-12-15T14:17:38Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 17.0%, IQR [12.0%, 23.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

YES if the TEMP value in the PRES = 850.0 row of the University of Wyoming text listing for the 12:00 UTC 25 December 2026 Pratica di Mare ascent (WMO 16245) is strictly below 0 °C (e.g. -0.1 → YES; 0.0 → NO). Fallback: if that ascent is missing or has no 850 hPa temperature, the 00:00 UTC 25 Dec ascent decides; if neither exists, annulled; IGRA may replace Wyoming if the archive is down. Lead time from today: 10 days (forecast at ~T+240 h). The fallback barely matters: model 00Z values are within ~1 °C of 12Z (ECMWF +1.8 vs +1.2, GFS +4.2 vs +3.3).

### Outside view

Reference class: late-December 850 hPa temperatures over central Italy. The question text gives a typical range of -8 to +10 °C, with 0 to +5 °C most common. With a mean near +2.5 °C and SD near 3.5–4 °C, P(T850 < 0) is about 25 %. I found no published station climatology, so this prior is approximate.

### Inside view

At 10 days the ECMWF ensemble keeps some skill, and it is the main input. The 15 Dec ECMWF IFS 0.25° ensemble at the gridpoint (via Open-Meteo) has 7 of 51 members below 0 °C at 12Z 25 Dec (-3.6, -0.8, -0.4, -0.2, -0.2, -0.1, -0.1). Another 8 members sit between 0.0 and +0.8 °C. The ensemble mean is about +2.7 °C and the control is +1.2 °C [1]. The deterministic runs are GFS +3.3 °C and ECMWF +1.2 °C, with GEM +4.6 °C at 00Z [2]. ECMWF's weekly outlook for 21–28 Dec puts most of Italy 1–3 °C above normal [3][4]. Most outlets expect a mild, Atlantic-unsettled Christmas [4][6]. A minority, including Corriere Etneo on 15 Dec, sees eastern or northern cold currents on 24–25 Dec as possible [7]. Members are 14 % below zero, and many hug the threshold. Day-10 ensembles are slightly underdispersive [8]. Blending a little toward climatology gives about 17 %.

### Evidence

- ECMWF ENS, 15 Dec 2026: 7/51 members below 0 °C, mean about +2.7 °C [1].
- Deterministic runs, 15 Dec: GFS +3.3, ECMWF +1.2, GEM +4.6 (00Z) [2].
- ECMWF weekly anomaly for 21–28 Dec: +1 to +3 °C over most of Italy (Virgilio 12 Dec; Centro Meteo Italiano 15 Dec) [3][4].
- Meteored, 10 Dec: ECMWF regime probabilities for 25 Dec are NAO+ 29 %, blocking 15 % and wavier flow 49 %, with cold air more likely to stay in central-eastern Europe [5].
- Corriere Etneo, 15 Dec: an eastern cold-current scenario on 24–25 Dec is possible, as is an anticyclone [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket / Kalshi | none found | 2026-12-15 | no Rome market |
| ECMWF ENS member fraction | 14 % below 0 °C | 2026-12-15 | 51 members |

### What would change my mind

The forecast depends most on whether a Balkan trough or an eastern cold intrusion reaches central Italy on 24–25 Dec. That cold branch is the one the minority outlets describe. A clustering of ensemble members on it would push the probability toward 40 %+. Because so many members sit within 1 °C of zero, a 1–2 °C cooler shift in later runs would raise the probability sharply.

### Sources

1. https://ensemble-api.open-meteo.com/v1/ensemble?latitude=41.65&longitude=12.43&hourly=temperature_850hPa&models=ecmwf_ifs025&start_date=2026-12-25&end_date=2026-12-25 (accessed 2026-12-15)
2. https://api.open-meteo.com/v1/forecast?latitude=41.65&longitude=12.43&hourly=temperature_850hPa&models=gfs_seamless,ecmwf_ifs025,icon_seamless,meteofrance_seamless,gem_seamless&start_date=2026-12-24&end_date=2026-12-26 (accessed 2026-12-15)
3. https://www.virgilio.it/notizie/il-vortice-polare-si-sta-rafforzando-le-implicazioni-meteo-per-l-italia-in-vista-di-natale-le-previsioni-1802624 (accessed 2026-12-15)
4. https://www.centrometeoitaliano.it/notizie-meteo/meteo-italia-maltempo-anche-intenso-in-arrivo-entro-il-weekend-a-rischio-anche-la-settimana-di-natale-15-12-2026-185546/ (accessed 2026-12-15)
5. https://www.ilmeteo.net/notizie/previsioni/meteo-natale-2026-freddo-o-pioggia-ecco-la-tendenza-per-il.html (accessed 2026-12-15)
6. https://www.centrometeoitaliano.it/notizie-meteo/meteo-verso-l-ennesimo-natale-mite-dubbio-tra-anticiclone-e-irruzione-atlantica-ecco-la-tendenza-12-12-2026-185490/amp/ (accessed 2026-12-15)
7. https://www.corrieretneo.it/2026/12/15/previsioni-meteo-natale-2026-italia-sicilia-tendenze/ (accessed 2026-12-15; search snippet)
8. https://www.ecmwf.int/sites/default/files/elibrary/2022/81321-evaluation-ecmwf-forecasts-including-2021-upgrade.pdf (accessed 2026-12-15; search snippet)

**Question**: [Will the 850 hPa temperature at Pratica di Mare (central Italy) be below 0 °C at 12:00 UTC on 25 December 2026?](https://www.metaculus.com/questions/47114/)
**Date**: 2026-12-15
**Forecast**: Median 17.0%, IQR [12.0%, 23.0%]
**Thesis**: Climatology gives roughly 25 % for a sub-zero 850 hPa reading in late December. The 15 Dec ECMWF ensemble has only 7 of 51 members below 0 °C (mean about +2.7 °C), and the weekly outlooks expect a 1–3 °C milder-than-normal Christmas week. The forecast is most sensitive to whether an eastern/Balkan cold intrusion on 24–25 Dec gains model support, because many members sit just above 0 °C.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 17.0% [12.0%, 23.0%]. Official spot peer score: +12.49.
