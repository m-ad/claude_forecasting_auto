# Will measurable rain (≥1.0 mm) be recorded at Tocumen International Airport on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47104/ |
| **Tournament** | minibench — one shot, window 2026-12-15T03:39:14Z -> 2026-12-15T06:39:14Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 25.0%, IQR [18.0%, 33.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

YES if IMHPA's December 2026 "Datos Diarios" table for station Tocumen MPTO (AAC) shows a value of at least 1.0 mm in the day-24 "lluvia diaria" row. The first value IMHPA publishes is final. Trace or 0.0 resolves NO. If IMHPA shows no day-24 value, the fallback is the AAC "CLIMÁTICA MPTO" PCPN reading, then credible reports. The forecast is made on 15 Dec, so 24 Dec is 9 days away, beyond useful deterministic skill for one gauge. The latest data (IMHPA, fetched 2026-12-15) runs to day 13. Six of days 1–13 had at least 1.0 mm (days 1, 5, 6, 7, 10 and 11), and days 12–13 were 0.0. The IMHPA historical mean rain for day 24 is 0.9 mm, against about 5–6 mm/day in early December.

### Outside view

The reference class is days 20–31 of December at Tocumen in IMHPA's own daily table. In 2023–2025, the number of those days with at least 1 mm was 4, 8 and 0 out of 12, about 12 of 36 pooled (≈33 %). Rain days cluster, so the effective sample is small. Day 24 itself was 0.0 mm in all three years. weatherapi gives about 12 rain days for the whole of December, roughly 40 % of days, and late December sits below the monthly average because IMHPA's historical daily mean falls from about 6 to 1–2 mm/day. Taken together, the base rate is about 28–30 %.

### Inside view

- **El Niño (−4 pp).** IMHPA describes a very strong El Niño and expects dry-season conditions on the Pacific slope from December 2026 to March 2027. It said in 2015 that rain days decline into December in El Niño years. The forum's projected end of the rainy season for Panamá Metro is 15–25 Dec, which puts the 24th at or after the transition. December 2023, also a strong El Niño, was dry until a wet spell on the 25th–28th.
- **Wet start to December (+3 pp).** At 65 mm, days 1–13 are already above a typical El Niño December, and rain fell on 10–11 Dec. The transition has not finished, and convective or cold-front episodes are still occurring.
- **Meteoblue 14-day outlook (−2 pp).** It shows 7–9 h of sunshine on 21–24 Dec. That is weak evidence at this range.

The net is about 25 %. I keep the IQR wide because cold-front and northerly surge episodes can bring multi-day wet spells in late December, as on 28–31 Dec 2024 and 25–28 Dec 2023.

### Evidence

- Tocumen, December 2026, days 1–13 (mm): 19.5, 0.2, 0, 0, 6.0, 7.0, 1.7, 0, 0.6, 21.1, 9.0, 0, 0. Total 65.1 mm (IMHPA, accessed 2026-12-15) [1].
- 24 Dec was 0.0 mm in 2023, 2024 and 2025. Days 20–31 had 4, 8 and 0 rain days of at least 1 mm in those years. December totals were 39.8, 149.3 and 21.0 mm [2].
- IMHPA and press: a very strong El Niño persisting to March 2027, with dry-season conditions expected on the Pacific slope [3][4].
- Meteoblue Tocumen 14-day page: 24 Dec shows a high of 91°F and 7 h of sunshine, with no precipitation probability given [6].
- weatherapi December climatology: about 12 rain days and 136 mm [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket / Kalshi | none found | 2026-12-15 | only Panama City temperature markets |

### What would change my mind

A cold front or northerly surge forecast to reach central Panama around 22–25 Dec, or a renewed IMHPA rain advisory for the Pacific, would move me up. Days 14–20 coming in fully dry, together with an IMHPA declaration that the dry season has begun, would move me down toward 15 %.

### Sources

1. https://www.imhpa.gob.pa/es/datos-diarios?estacion=1&mes=12&ano=2026 (accessed 2026-12-15)
2. https://www.imhpa.gob.pa/es/datos-diarios?estacion=1&mes=12&ano=2024 , https://www.imhpa.gob.pa/es/datos-diarios?estacion=1&mes=12&ano=2025 , https://www.imhpa.gob.pa/es/datos-diarios?estacion=1&mes=12&ano=2023 (accessed 2026-12-15)
3. https://www.laestrella.com.pa/panama/nacional/el-nino-en-panama-pronostican-sequia-calor-y-menos-agua-hasta-marzo-de-2027-HF27776346 (accessed 2026-12-15)
4. https://imhpa.gob.pa/uploads/documentos/informe_pronstico_de_lluvia_diciembre_2015.pdf (accessed 2026-12-15; search snippet)
5. https://www.weatherapi.com/history/december/q/tocumen-1786756 (accessed 2026-12-15)
6. https://www.meteoblue.com/en/weather/week/tocumen_panama_3700563 (accessed 2026-12-15)
7. https://www.telemetro.com/nacionales/clima-panama-como-estara-el-tiempo-este-sabado-12-diciembre-2026-n6101193 (accessed 2026-12-15)

**Question**: [Will measurable rain (≥1.0 mm) be recorded at Tocumen International Airport on 24 December 2026?](https://www.metaculus.com/questions/47104/)
**Date**: 2026-12-15
**Forecast**: Median 25.0%, IQR [18.0%, 33.0%]
**Thesis**: In IMHPA's own data for 2023–25, about a third of late-December days at Tocumen had at least 1 mm of rain, and 24 Dec was dry in all three years. A very strong El Niño and the dry-season transition, projected for 15–25 Dec, pull the chance down. A wet first half of December 2026 partly offsets that. The forecast is most sensitive to whether a cold-front or northerly-surge wet spell reaches the Pacific slope around Christmas.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 25.0% [18.0%, 33.0%]. Official spot peer score: +7.42.
