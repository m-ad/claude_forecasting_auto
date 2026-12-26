# What will be the highest temperature reported at Tocumen Airport (MPTO), Panama City, in METAR/SPECI observations from 05:00 to 23:59 UTC on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47068/ |
| **Tournament** | minibench — one shot, window 2026-12-14T01:29:34Z -> 2026-12-14T04:29:34Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 32.3, IQR [31.5, 33.2] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to one whole number: the highest temperature in the TT/DD group of any MPTO METAR/SPECI timestamped 05:00–23:59 UTC on 24 Dec 2026 (00:00–18:59 local), as listed on Ogimet (IEM as fallback). The afternoon peak (18–20 UTC) falls inside the window. METAR rounds to whole °C, so an official 33.5 °C maximum shows up as 34. There are eight in-range outcomes, 28 to 35, plus open tails (≤27 and ≥36). Horizon: 10 days from today, which is beyond useful deterministic skill for afternoon convection at a single point. So the forecast is climatology conditioned on the current regime.

### Outside view

December METAR daily maxima at MPTO, from IEM daily summaries [1]:

| Year | ENSO | Late-Dec range (°C) | 24 Dec (°C) |
|---|---|---|---|
| 2023 (Dec 15–31) | strong El Niño | 30–33, mostly 31–32 | 33 |
| 2024 (Dec 15–31) | neutral/weak La Niña | 26–34, mostly 29–32 | 32 |
| 2025 (Dec 1–31) | La Niña | 27–33, mostly 30–32 | 31 |

The question text gives the climatological December mean maximum as ~30–31 °C (0.1 °C data), with most days between 28.5 and 33.5 °C. Day-to-day spread at a fixed regime is about ±1–1.5 °C.

### Inside view

December 2026 is running about 1 °C warmer than any of those years. METAR maxima for 1–13 Dec were 30, 30, 32, 33, 32, 29, 31, 33, 34, 33, 33, 33, 34 [1]. Since 8 Dec, every day has reached 33–34. Late November reached 34–35. NOAA CPC (10 Dec) puts the chance of a very strong El Niño peaking in Dec–Jan at 96% [3]. IMHPA expects a dry, warmer-than-normal Pacific-slope dry season from December through March [2]. Fewer rain days on the Pacific slope usually raise afternoon maxima.

Pulling the other way: 2023, also a strong El Niño, cooled about 1 °C from early to late December as trade-wind surges set in. A cloudy or showery afternoon caps the day at 30–31. Persistence alone would give a median of about 33; I shade it to about 32.3, roughly a coin flip between 32 and 33. The 31 bin gets real weight, and 34 keeps about 12%.

Implied bin probabilities:

| Value | Probability |
|---|---|
| ≤28 | 1% |
| 29 | 2% |
| 30 | 6% |
| 31 | 16% |
| 32 | 30% |
| 33 | 30% |
| 34 | 12% |
| ≥35 | 3% |

### Evidence

- IEM MPTO daily maxima for Nov 20–Dec 13 2026 (retrieved 2026-12-14): late November 32–35; December mean about 32.1 °C, with 33–34 on six of the last seven days [1].
- IEM MPTO December 2023/2024/2025 (retrieved 2026-12-14): see the outside-view table [1].
- IMHPA via La Estrella (Nov 2026): Dec 2026–Mar 2027 expected to bring a rain deficit and above-normal temperatures on the Pacific slope [2].
- NOAA CPC, 10 Dec 2026, via secondary report: very strong El Niño, peaking within one to two months [3].
- Early-December IMHPA daily forecasts: maxima up to 34–35 °C with scattered Pacific showers. Sinaproc issued a strong-wind notice running to 10 Dec [4][5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket "Panama daily weather" | no Dec 24 market found | 2026-12-14 | resolves on Albrook MPMG, not MPTO |
| Kalshi / Manifold | none found | 2026-12-14 | |

### What would change my mind

- A trade-wind surge or cold-front remnant around 22–24 Dec bringing cloud and showers would push the median toward 31.
- A fully clear, dry pattern locked in by El Niño would make 33–34 the mode.

### Sources

1. Iowa Environmental Mesonet, MPTO daily summary (METAR-derived), https://mesonet.agron.iastate.edu/cgi-bin/request/daily.py?network=PA__ASOS&stations=MPTO (accessed 2026-12-14)
2. La Estrella de Panamá, "El Niño en Panamá: pronostican sequía, calor y menos agua hasta marzo de 2027", https://www.laestrella.com.pa/panama/nacional/el-nino-en-panama-pronostican-sequia-calor-y-menos-agua-hasta-marzo-de-2027-HF27776346 (accessed 2026-12-14)
3. Watchers, "NOAA lowers chance of historic strength El Niño to 25%…", https://watchers.news/2026/12/10/noaa-lowers-chance-of-historic-strength-el-nino-to-25-but-very-strong-event-remains-likely/ (accessed 2026-12-14)
4. La Estrella de Panamá, "Clima en Panamá: prevén calor de 35 °C y lluvias este viernes 4 de diciembre", https://www.laestrella.com.pa/home/clima-en-panama-preven-calor-de-35-c-y-lluvias-este-viernes-4-de-diciembre-FM27813446 (accessed 2026-12-14)
5. Telemetro, "Sinaproc: aviso por fuertes vientos y mar picado… hasta el jueves 10 de diciembre", https://www.telemetro.com/nacionales/sinaproc-aviso-fuertes-vientos-y-mar-picado-panama-el-jueves-10-diciembre-n6100883 (accessed 2026-12-14)
6. Ogimet METAR archive (resolution source), https://www.ogimet.com/display_metars2.php?lang=en&lugar=MPTO&tipo=SA&ord=REV&nil=SI&fmt=txt&ano=2026&mes=12&day=08&hora=00&anof=2026&mesf=12&dayf=13&horaf=23&minf=59&send=send (accessed 2026-12-14; fetch failed)
7. Polymarket, Panama daily weather series, https://polymarket.com/series/panama-daily-weather (accessed 2026-12-14)

**Question**: [What will be the highest temperature reported at Tocumen Airport (MPTO), Panama City, in METAR/SPECI observations from 05:00 to 23:59 UTC on 24 December 2026?](https://www.metaculus.com/questions/47068/)
**Date**: 2026-12-14
**Forecast**: Median 32.3 °C, IQR [31.5 °C, 33.2 °C]
**Thesis**: December METAR maxima at Tocumen run 30–32 °C in normal years and 31–33 °C in the 2023 El Niño. December 2026 is warmer still: 33–34 °C on most days since 8 Dec, under a very strong El Niño and IMHPA's dry, warm outlook [1–3]. That points to 32 or 33 on 24 Dec. The forecast is most sensitive to whether a cloudy, showery afternoon or a trade-wind surge holds the day to 31.

## Resolution — 2026-12-26

Resolved **34.0** (synced from the Metaculus API). The bot's forecast was 32.3 [31.5, 33.2]. Official spot peer score: +12.08.
