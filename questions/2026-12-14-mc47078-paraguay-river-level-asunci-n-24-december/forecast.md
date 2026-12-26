# What will the Paraguay River level at Asunción be on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47078/ |
| **Tournament** | minibench — one shot, window 2026-12-14T06:09:44Z -> 2026-12-14T09:09:44Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 7.72, IQR [7.4, 8.05] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the "Nivel del día" value that DMH/DINAC publishes for **24-12-2026** at the Asunción conventional gauge (station 2000086218), in metres as displayed. Readings from other dates, other stations, or the ANNP scale do not count. The ANNP figure quoted in the press read 6.8 m on 11 Dec when DMH read 6.08 m, so it runs about 0.7 m higher. The range is 5.5 to 9.5 m, with both bounds open. Arithmetic: the latest DMH value is **6.63 m on 13-12-2026** [1], which leaves **11 daily steps** to 24 Dec. Over the last 12 days the river rose between +14 and +30 cm per day, with a mean of 22 cm. The last two days were +30 and +25. Continuing at 22 cm/day would put the level at 9.05 m, while stopping now would leave it at 6.63 m. The 2015 crest (7.88 m) is 1.25 m above today's level, about 5–6 days at the current rate.

### Outside view

No clean reference class exists for "level 11 days ahead during a rising Asunción flood". I use the nearest analogues, with the caveat that I found fewer than three daily series, so the distribution is widened.
- **Dec 2015 (El Niño):** about 6.24 m in early December, above 7 m by mid-December and a crest of 7.82–7.88 m on 26–31 December. That rise averaged roughly 6–8 cm/day and slowed near the crest [6].
- **1992:** crest 8.55 m at Asunción when Concepción peaked at 8.66 m [7]. In big floods the Asunción crest sits close to the Concepción crest, a few days later.
- **The DMH 7-Dec bulletin** projected 5.98 m (±0.20) for 21 Dec. Six days later the observed level was already 0.65 m above that path, so the official short-range forecast had a large low bias in this event (question text).
- **Persistence-with-decay:** rivers rarely sustain 20+ cm/day for three more weeks. With the daily rise decaying from 25 cm with an e-folding time of 4–8 days, the added rise is 0.9–1.5 m, giving 7.5–8.1 m.

### Inside view

- Upstream is still rising on 13 Dec: Concepción 7.54 (+12), Vallemí 6.59 (+17), Isla Margarita 6.34 (+25), Fuerte Olimpo 6.04 (+12) [2]. Travel time to Asunción is a few days, so the rise very likely continues through at least about 18–20 Dec. Concepción at 7.54 m and still rising suggests an Asunción crest in the high 7s to around 8 m.
- Downstream, the Paraná is rising too (Paso de Patria +28, Pilar 6.79 +12) [2]. The backwater at the confluence slows drainage and supports Asunción levels.
- Against that, the Pantanal is **not** in flood (Ladário 1.47 m, versus the 4.00 m flood-alert level) [2][5]. The event is a mid-basin rainfall pulse (Apa, Vallemí), which crests faster than a Pantanal-fed flood. A crest before 24 Dec followed by a slight fall is plausible.
- More rain was forecast until about 16 Dec [3][4]. DMH officials projected 7.88 to 8 m "before the end of 2026" (question text), and ANNP warned that more than 9 m was possible in January [3].
- Net: median **7.72 m**, with a skewed upper tail (sustained 15–20 cm/day would give 8.3–8.9 m) and a lower tail from an early crest (6.9–7.2 m).

### Evidence

- DMH Asunción daily series, 1–13 Dec 2026: 3.96, 4.25, 4.53, 4.75, 4.94, 5.12, 5.32, 5.50, 5.73, 5.87, 6.08, 6.38, 6.63 m [1] (accessed 2026-12-14).
- DMH station index, 13 Dec: values listed above [2].
- Telesur, 11 Dec: ANNP gauge at 6.8 m (+21 cm). Rain until Wednesday could raise it further, and levels like 1982–83 (above 9 m) are possible in January [3].
- Rio Times (an AI-written newsroom; figures checked against DMH): 1.73 m on 18 Nov, 4.76 m on 4 Dec. The mayor expects the river to keep rising toward Christmas [4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | — |
| Polymarket / Kalshi / Manifold | none found | 2026-12-14 | no market on this river |
| DMH officials (question text) | 7.88–8 m before end of 2026 | 2026-12-11 | made when the level was 6.08 m |
| DMH weekly bulletin | 5.98 m for 21 Dec | 2026-12-07 | already exceeded |

### What would change my mind

- **Concepción** turning to falls (zero or negative daily variation) in the next 2–3 days would point to an Asunción crest around 7.2–7.5 m before Christmas.
- **Heavy new rain** in the upper and middle basin after 16 Dec, or Ladário and Murtinho starting to rise, would shift the distribution toward 8.2 m and above.

### Sources

1. DMH/DINAC, Asunción daily levels Dec 2026 — https://www.meteorologia.gov.py/nivel-rio/vermascalendario.php?estacion=2000086218&fechadesde=01-12-2026&fechahasta=31-12-2026 (accessed 2026-12-14)
2. DMH/DINAC, conventional station index — https://www.meteorologia.gov.py/nivel-rio/indexconvencional.php (accessed 2026-12-14)
3. Telesur, "Río Paraguay supera la alerta y podría alcanzar niveles históricos en enero", 2026-12-11 — https://www.telesurtv.net/rio-paraguay-lluvia-alerta-nivel-historico/ (accessed 2026-12-14)
4. Rio Times, Paraguay River / Bañado Sur flood — https://www.riotimesonline.com/paraguay-river-el-nino-banado-sur-flood-asuncion/ (accessed 2026-12-14)
5. Embrapa Pantanal, Ladário flood-alert level 4.00 m — https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/787815/1/DOC14.pdf (accessed 2026-12-14)
6. Agenzia Fides / AP, Dec 2015 flood above 7 m — https://fides.org/en/news/58901-AMERICA_PARAGUAY_About_37_thousand_people_displaced_due_to_the_rise_of_the_River_Paraguay (accessed 2026-12-14); Al Jazeera 2015-12-27 — https://www.aljazeera.com/amp/news/2015/12/27/tens-of-thousands-flee-south-american-floods (accessed 2026-12-14)
7. ABC Color, Concepción record 8.66 m (1992) — https://www.abc.com.py/nacionales/2023/03/10/concepcion-rio-paraguay-sigue-en-ascenso/ (accessed 2026-12-14)

**Question**: [What will the Paraguay River level at Asunción be on 24 December 2026?](https://www.metaculus.com/questions/47078/)
**Date**: 2026-12-14
**Forecast**: Median 7.72 m, IQR [7.40 m, 8.05 m]
**Thesis**: The DMH gauge stood at 6.63 m on 13 Dec and was rising 25–30 cm/day. Upstream gauges (Concepción 7.54 m) were still climbing and the Paraná backwater was rising. A decaying-rise extrapolation and the 2015 analogue (crest 7.88 m) put 24 Dec in the high 7s. The forecast is most sensitive to when Concepción crests, since this flood is a mid-basin pulse without Pantanal support.

## Resolution — 2026-12-26

Resolved **8.94** (synced from the Metaculus API). The bot's forecast was 7.72 [7.4, 8.05]. Official spot peer score: -12.33.
