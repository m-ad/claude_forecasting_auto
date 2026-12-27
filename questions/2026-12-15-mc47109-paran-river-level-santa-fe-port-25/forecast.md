# What will the Paraná River level at the Santa Fe port be on 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47109/ |
| **Tournament** | minibench — one shot, window 2026-12-15T07:54:30Z -> 2026-12-15T10:54:30Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 5.47, IQR [5.35, 5.59] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

Discrete numeric question. It resolves to the Santa Fe (Río Paraná) "Nivel (m)" in INA's daily Cuenca del Plata report dated 25 Dec 2026. That figure is the Prefectura gauge reading at 00:00 local time (03:00Z). If the report is missing, INA station series 30 at 2026-12-25T03:00Z is used instead. The bins are 0.01 m wide, from 4.80 to 6.80 m, and both ends are open. Arithmetic: the latest value is 5.22 m (00:00 on 14 Dec, +0.03 m on the day). The target is 11 days later. The gaps are +0.08 m to Alerta (5.30) and +0.48 m to Evacuación (5.70). Since the 20 Nov crest of 5.88 m, the gauge fell about 3–5 cm/day to a low of 5.18 m on 12 Dec and has risen since.

### Outside view

Persistence over 11 days on the middle Paraná: the river moves slowly, typically 2–5 cm/day in a trend. Over 11 days that adds up to roughly ±0.3–0.5 m. Persistence alone gives 5.22 m, and the independent RioAlert tracker (~5.21 m, range 4.65–5.77) is effectively persistence. I found no published error statistics for INA's forecasts, which is fewer than three error cases. INA's own 14-day ranges are about ±0.3–0.4 m, and its December 2023 Santa Fe forecast was publicly missed. So I keep the tails wide.

### Inside view

A large flood wave is coming down from upstream. On 14 Dec Corrientes was at 6.29 m and rising 0.10 m/day. INA's 11 Dec forecast puts Corrientes at 7.46 m on 22 Dec, Goya at 6.28 m and La Paz at 6.33 m; La Paz was 5.97 m on 14 Dec. Santa Fe follows La Paz with a lag of a few days. The La Paz–Santa Fe offset on 14 Dec was about 0.75 m, so a La Paz level of about 6.3 m around 22 Dec implies roughly 5.5–5.6 m at Santa Fe around 25 Dec.

INA's own Santa Fe numbers disagree depending on which issue you read:
- 11 Dec issue (via Agrofy): 5.32 m on 22 Dec (range 5.00–5.70).
- Projection quoted in the question: 5.63 m on 23 Dec (range 5.10–5.90).

The text of INA's 14 Dec report says Santa Fe stays oscillating/stable for 7 days, then rises gradually with "chances of approaching Evacuación".

Wet signals add some upside: an El Niño peak, a wet SMN outlook and a wet Simepar outlook, and Yacyretá releases above average. Weighing all of this, I shift persistence up by about 25 cm, to a median of 5.47 m, with a slight upside skew.

Distribution: p5 5.17, p10 5.24, p25 5.35, p50 5.47, p75 5.59, p90 5.70, p95 5.79.

### Evidence

- INA series 30: 5.88 (20 Nov) → 5.50 (2 Dec) → 5.21 (11 Dec) → 5.18 (12 Dec) → 5.19 → 5.22 (14 Dec) [1].
- INA daily report dated 14/12: Santa Fe 5.22 m (+0.03), Corrientes 6.29 (+0.10), Goya 5.50, La Paz 5.97 (+0.07), Paraná 5.09. It also says Corrientes will soon exceed Alerta, with Evacuación likely from 16/12 [2].
- INA forecast issued 11/12: Santa Fe 5.25 m on 15/12 and 5.32 m (5.00–5.70) on 22/12; Corrientes 7.46 m and La Paz 6.33 m on 22/12 [3].
- EBY (10 Dec): Yacyretá flows are above the December average, with further rises expected [4]. Pilar (Paraguay River) was at 8.50 m on 6 Dec [5].
- SMN outlook: normal-to-above-normal rain; Simepar expects a wetter-than-average December [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| INA (per question text) | 5.63 m on 23 Dec (5.10–5.90) | 10–11 Dec | 14-day projection |
| INA (Agrofy) | 5.32 m on 22 Dec (5.00–5.70) | 11 Dec | 7–11-day issue |
| RioAlert (per question text) | 5.21 m on 25 Dec (4.65–5.77) | ~11 Dec | independent tracker |
| Polymarket / Kalshi / Manifold | none found | 2026-12-15 | |

### What would change my mind

The main sensitivity is how much of the Corrientes wave (forecast +1.2 m by 22 Dec) reaches Santa Fe by 25 Dec rather than later. If the wave is slower, the level stays near 5.3. If INA's 15 Dec (Tuesday) issue moves Santa Fe toward 5.6–5.7, the median should be about 0.1–0.15 m higher. Heavy rain over the lower basin in the week before Christmas would also push the level up.

### Sources

1. https://alerta.ina.gob.ar/a5/obs/puntual/series/30/observaciones?timestart=2026-11-15&timeend=2026-12-16 (accessed 2026-12-15)
2. https://alerta.ina.gob.ar/a5/diario/reporte_diario (accessed 2026-12-15)
3. https://news.agrofy.com.ar/altura-de-los-rios/santa-fe and https://news.agrofy.com.ar/altura-de-los-rios/rio-parana (accessed 2026-12-15)
4. https://www.canal26.com/general/2026/12/10/yacyreta-el-caudal-del-rio-parana-se-mantiene-por-encima-del-promedio-historico-este-diciembre/ (accessed 2026-12-15)
5. https://www.ultimahora.com/rio-paraguay-pilar-llega-los-850-metros-n2820247 (accessed 2026-12-15)
6. https://www.parana.pr.gov.br/aen/Noticia/Parana-tera-dezembro-com-chuva-e-temperaturas-acima-da-media-preve-Simepar (accessed 2026-12-15)
7. https://www.elonce.com/uid-894860 (accessed 2026-12-15)
8. https://alerta.ina.gob.ar/a5/diario/pdf/reporte_diario_2026-12-15.pdf (accessed 2026-12-15; fetch failed)

**Question**: [What will the Paraná River level at the Santa Fe port be on 25 December 2026?](https://www.metaculus.com/questions/47109/)
**Date**: 2026-12-15
**Forecast**: Median 5.47 m, IQR [5.35 m, 5.59 m]
**Thesis**: Santa Fe was at 5.22 m on 14 Dec and is rising again after bottoming at 5.18 m. INA's tables show a large upstream wave: Corrientes is forecast at 7.46 m and La Paz at 6.33 m on 22 Dec. That lifts the level about 25 cm above persistence (RioAlert ~5.21 m) but short of INA's highest projection (5.63 m on 23 Dec). The forecast is most sensitive to how fast the Corrientes wave reaches Santa Fe.

## Resolution — 2026-12-27

Resolved **5.61** (synced from the Metaculus API). The bot's forecast was 5.47 [5.35, 5.59]. Official spot peer score: +22.56.
