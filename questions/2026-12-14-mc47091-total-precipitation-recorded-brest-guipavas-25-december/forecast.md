# What will be the total precipitation recorded at Brest-Guipavas on 25 December 2026 (mm)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47091/ |
| **Tournament** | minibench — one shot, window 2026-12-14T16:41:17Z -> 2026-12-14T19:41:17Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 3, IQR [0.3, 8.5] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The value in the "Précipitations 24h" column of the 25 December 2026 row in Meteociel's
December 2026 table for Brest-Guipavas (code 7110), in mm, read as published. Meteociel uses
the SYNOP climatological day (06 UTC 25 Dec → 06 UTC 26 Dec), so the question really asks about
rain falling between Christmas morning and Boxing Day morning. "0", "0.0" or a trace ("Tr")
resolves 0. Fallback: Météo-France's own Brest-Guipavas record, then credible sources, if
Meteociel is blank on 2 Jan 2027. Range 0–40 mm, lower bound closed (no mass below 0), upper
bound open (the Dec 24 h record is 61.2 mm, so > 40 mm is possible but rare). Arithmetic:
the forecast date is 11 days before the target day, past the range where forecasts have useful
skill for one station on one day, so this is climatology adjusted for the weather regime.

### Outside view

Reference class: December days at Brest-Guipavas, 1991–2020 normals [1]: 154.6 mm/month and
17.8 days ≥ 1 mm, so P(≥ 1 mm) ≈ 57 %, mean ≈ 5.0 mm/day, mean on a wet day ≈ 8.5 mm.
Allowing ~10 % of days with 0.1–0.9 mm, P(0 or trace) is roughly 30 %. If the ≥ 1 mm days are
roughly exponential (1 mm + Exp(mean ~7.5)), the climatological median is about 2.3 mm, p75
about 8 mm and p90 about 15 mm. Weather Spark's model puts wet days lower, at ~40 % [7], a
reminder that the dry-day share is uncertain. No market or past forecast miss series exists for
one station on one day; the width comes from the climatological distribution itself.

### Inside view

The regime signal points wetter than average: Météo-France (via CNews, 11 Dec) expects showers
almost everywhere on 24–25 Dec [4]; Met Office/ECMWF are said to favour a low-pressure regime
over western Europe [5]; Tameteo/Meteo-Paris report a strong wet anomaly for Christmas week
[6]; meteo.bzh (14 Dec) confirms the switch to unsettled weather from 16 Dec, with a possible
storm on 19–20 Dec [2]. Against this (disconfirmation): Météo Consult kept a ~30 % calm
anticyclonic scenario [3], and NetWeather's reading of the ECMWF ensembles (11 Dec) leans
colder, with high pressure over Iceland and Greenland and a low over the Baltic for 21–28 Dec
[8]. That pattern means north/north-westerly flow, showery and often drier at Brest than a
south-westerly frontal flow. One adjustment, counted once: P(≥ 1 mm) rises from 57 % to about
63 % and P(0) falls to about 25 %. The result: median 3.0 mm, p75 8.5 mm, p90 16 mm,
p95 21.5 mm, with p5 at 0 and p10 a trace.

### Evidence

- Meteociel 1991–2020 normals for Brest-Guipavas, December: 154.6 mm, 17.8 days ≥ 1 mm [1] (2026-12-14).
- December 2026 to date: 15.2 mm, dry since 4 Dec (question text, as of 11 Dec); the Meteociel page itself returned HTTP 429 on 2026-12-14.
- meteo.bzh, 14 Dec: unsettled from 16 Dec, totals for the episode near 50 mm locally, mild 10–14 °C [2].
- Météo Consult, 1 and 7 Dec: 65 % oceanic/mild/rainy, 30 % anticyclonic, 5 % wintry for Christmas [3].
- CNews, 11 Dec, citing Météo-France: above-normal temperatures, many showers nearly everywhere on 24–25 Dec [4].
- NetWeather, 11 Dec, on the ECMWF clusters: colder-leaning patterns 64 %, blocking 16 % [8].
- A 15-day site shows ~0.2 mm and a 43 % chance of precipitation for 25 Dec (it has no skill at this range) [9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-14 | Kalshi has only US rain-on-Christmas markets |
| Météo Consult | 65 % rainy oceanic scenario | 2026-12-07 | regime, not station-day |

### What would change my mind

What sets 25 Dec is whether Brest sits in a south-westerly Atlantic flow with fronts passing
(which would put the median near 6–8 mm) or under a ridge or northerly flow (P(0) above 40 %).
The 19–20 Dec storm timing and the ECMWF cluster split are the best early indicators; a
question asked closer to the date should be nearly settled by AROME/ARPEGE output.

### Sources

1. Meteociel — Normales et records Brest-Guipavas: https://www.meteociel.fr/obs/clim/normales_records.php?code=29075001 (accessed 2026-12-14)
2. Météo Bretagne — Retour de conditions dépressionnaires: https://www.meteo.bzh/actualite/retour-de-conditions-depressionnaires-2026-12-14 (accessed 2026-12-14)
3. Météo Consult — Météo Noël 2026: https://www.meteoconsult.fr/actualites-meteo/2026-12-07/94967-meteo-noel-2026-vers-la-fin-du-froid-et-le-retour-des-pluies-pour-les-fetes (accessed 2026-12-14)
4. CNews — Météo : quel temps va-t-il faire à Noël ?: https://www.cnews.fr/france/2026-12-11/meteo-quel-temps-va-t-il-faire-noel-1970554 (accessed 2026-12-14)
5. Alertes-météo — Météo Noël 2026: https://alertes-meteo.com/meteo-de-noel-2026-vers-un-temps-plus-perturbe-en-europe-de-louest/ (accessed 2026-12-14)
6. Tameteo — Décembre en France, changement de circulation: https://www.tameteo.com/actualites/previsions/decembre-en-france-pourquoi-un-changement-radical-de-circulation-atmospherique-s-annonce-en-seconde-moitie-du-mois.html (accessed 2026-12-14)
7. Weather Spark — Brest December: https://weatherspark.com/m/36173/12/Average-Weather-in-December-in-Brest-France (accessed 2026-12-14)
8. NetWeather — Christmas forecast: https://www.netweather.tv/weather-forecasts/uk/xmas (accessed 2026-12-14)
9. Meteo-direct — Brest 15 jours: https://www.meteo-direct.com/france/bretagne/finistere/brest/15-jours (accessed 2026-12-14)
10. Meteociel — Brest December 2026 table (resolution source): https://www.meteociel.fr/climatologie/obs_villes.php?code=7110&mois=12&annee=2026 (accessed 2026-12-14; fetch failed)

**Question**: [What will be the total precipitation recorded at Brest-Guipavas on 25 December 2026 (mm)?](https://www.metaculus.com/questions/47091/)
**Date**: 2026-12-14
**Forecast**: Median 3.0 mm, IQR [0.3 mm, 8.5 mm]
**Thesis**: December climatology at Brest-Guipavas (57 % of days ≥ 1 mm, ~5 mm/day mean; Meteociel normals) shifted slightly wetter because the regime guidance from Météo-France, ECMWF and the Met Office favours a mild, unsettled Christmas. At 11 days out a single station-day is mostly chance, so the distribution stays right-skewed with ~25 % at or near zero; it is most sensitive to whether Brest gets a frontal south-westerly flow or a ridge/northerly flow on 25 Dec.

## Resolution — 2026-12-27

Resolved **1.4** (synced from the Metaculus API). The bot's forecast was 3 [0.3, 8.5]. Official spot peer score: -2.25.
