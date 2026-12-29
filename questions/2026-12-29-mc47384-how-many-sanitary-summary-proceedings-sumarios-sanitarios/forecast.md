# How many sanitary summary proceedings (sumarios sanitarios) will SEREMI de Salud Metropolitana have opened over the Mapocho contingency as of January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47384/ |
| **Tournament** | minibench — one shot, window 2026-12-29T03:22:20Z -> 2026-12-29T06:22:20Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 3, IQR [2.8, 3.5] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the cumulative number of distinct sumarios sanitarios (health-code infringement proceedings) opened by the SEREMI de Salud Metropolitana, Santiago's regional health authority, over the Los Bronces / Mapocho contamination. It uses the highest total reported by the SEREMI or MINSAL, the health ministry, up to 8 January 2027, 23:59 Chile time. Any separately reported proceeding not in that total is added. Proceedings against growers, vendors or other firms count. Charges by the SMA (environment regulator), criminal complaints and other regions' proceedings do not. The latest count is 3 (26 November, 1 December, 19 December), which is also the lowest possible outcome. From 29 December to 8 January there are 11 days left, so a value of 4 needs one new proceeding that is also publicly reported.

### Outside view

- **Naive rate:** 3 proceedings in the 34 days from 25 November to 28 December. Over 11 days that gives about 1.0 expected, or roughly a 38% chance of no new one.
- **Event-based rate:** the authority tied the three proceedings to the discharges, and the third followed the large 19 December discharge. None was reported for the smaller discharges of 8–18 December. That puts the chance of no new proceeding nearer 75–80%.
- **Comparable case:** at Quintero-Puchuncaví in 2018 there were 6 proceedings after about 2.5 weeks and 48 over the whole alert period. That case had many firms and repeated poisonings, so it informs the tail, not the centre.
- **Limits:** I found no past case with counts at both four and six weeks, so there are fewer than three past misses to calibrate the width on. I kept a tail for that reason.

I start from about 60% on exactly 3, between the two rates.

### Inside view

| Path to a fourth proceeding by 8 January | Rough probability |
|---|---|
| Large new discharge or pond overflow (about 12%), followed by a reported proceeding (about 65%) | 8% |
| Proceeding over the continuing 1 L/s leak or non-compliance with orders | 9% |
| Proceeding against a grower, vendor or other firm, or a separately counted one | 8% |

Combined, these judgement-based figures give about 23% for 4 or more, so 77% for exactly 3. Two facts moved me up from 60%: no proceeding was found for the 23–28 December leak, and pumping of the Pérez Caldera tailings pond has started. New Year holidays also slow both openings and announcements.

Distribution: 3: 77%, 4: 15.5%, 5: 3.5%, 6 or more: 4%. In whole proceedings, the median and both quartiles are 3. The summary line gives the quartiles on the question's continuous scale, where the outcome 3 covers 2.5 to 3.5.

### Evidence

- MINSAL, 22 December: "ya se han cursado tres sumarios sanitarios relacionados con este hecho" [1].
- 23 December: Undersecretary Alejandra Pizarro confirmed three and said "No descartamos que puedan cursarse aún más" [2].
- 19 December: the third proceeding was opened after the new large discharge [3].
- 28 December: the MINSAL release on a Mapocho basin plan does not mention sumarios [4].
- 23–28 December: acid solution kept leaking at about 1 L/s. The company calls it a remnant of the 19 December event [5]. The government acknowledged the leak on 28 December, and the article mentions no sumario [6].
- A government memo warned that the Pérez Caldera pond could overflow between 31 December and the first week of January [7]. Permanent pumping at 36 L/s began on 27 December, with the pond put at 87% of capacity [8].
- 26 December: the lettuce restriction was narrowed to one farm in María Pinto [9]. I found no proceeding against a grower or vendor.
- One 7 December report described one of the first two proceedings as concerning oversight of Aguas Andinas, the water utility [10]. Another report that day has both against Anglo American [11]. Both reports give a total of two, so this does not suggest a missing proceeding.
- The government's Reporte Mapocho page could not be opened (HTTP 403). Search summaries of it still show 3 [12].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-29 | hidden — bot tournament |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | only unrelated Manifold markets on Anglo American |

### What would change my mind

- A large new discharge or an overflow of the Pérez Caldera pond before 8 January would make 4 the most likely value.
- A SEREMI statement that it is sanctioning produce sellers or growers could add several proceedings at once.

### Sources

1. MINSAL, 22 December 2026 — https://www.minsal.cl/ministra-chomali-reitera-que-el-agua-potable-de-la-rm-es-segura-para-el-consumo-al-igual-que-los-alimentos-pese-a-la-emergencia-ambiental-en-el-mapocho/ (accessed 2026-12-29)
2. La Tercera, 23 December 2026 — https://www.latercera.com/nacional/noticia/crisis-ambiental-salud-no-descarta-nuevos-sumarios-sanitarios-contra-anglo-american-e-insiste-en-que-agua-potable-es-segura/ (accessed 2026-12-29)
3. BioBioChile, 19 December 2026 — https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/12/19/gobierno-decreta-emergencia-agricola-y-cursa-tercer-sumario-sanitario-a-los-bronces-por-derrames.shtml (accessed 2026-12-29)
4. MINSAL, 28 December 2026 — https://www.minsal.cl/ministra-chomali-anuncia-plan-para-la-cuenca-del-mapocho-con-enfoque-intersectorial-para-proteger-la-salud-la-seguridad-de-los-alimentos-y-el-medio-ambiente/ (accessed 2026-12-29)
5. BioBioChile, 28 December 2026 — https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/12/28/anglo-american-detalla-obras-de-contencion-en-los-bronces-tras-nueva-filtracion-en-las-ultimas-horas.shtml (accessed 2026-12-29)
6. T13, 28 December 2026 — https://www.t13.cl/noticia/politica/gobierno-reconoce-barrera-para-frenar-acido-bronces-filtro-liquido-hacia-estero-28-12-2026 (accessed 2026-12-29)
7. CPI, reproducing Ex-Ante, 24 December 2026 — https://cpichile.org/los-bronces-minuta-del-gobierno-alerta-riesgo-critico-de-desborde-a-partir-del-31-de-diciembre/ (accessed 2026-12-29)
8. BioBioChile, 27 December 2026 — https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/12/27/crisis-del-mapocho-inicia-bombeo-de-tranque-perez-caldera-y-proceso-podria-tardar-70-dias.shtml (accessed 2026-12-29)
9. El Mostrador, 26 December 2026 — https://www.elmostrador.cl/noticias/pais/2026/12/26/mapocho-gobierno-levanta-restriccion-a-lechugas-y-advierte-que-los-bronces-esta-lejos-de-reabrir/ (accessed 2026-12-29)
10. Meganoticias, 7 December 2026 — https://www.meganoticias.cl/nacional/538110-contaminacion-rio-mapocho-gobierno-descarta-racionamiento-agua-santiago-07-12-2026.html (accessed 2026-12-29)
11. Cooperativa, 7 December 2026 — https://www.cooperativa.cl/noticias/pais/medioambiente/contaminacion/seremi-de-salud-instruyo-dos-sumarios-contra-anglo-american-por-derrames/2026-12-07/134023.html (accessed 2026-12-29)
12. Reporte Mapocho — https://www.gob.cl/reportemapocho/ (accessed 2026-12-29; fetch failed)
13. El Mostrador, 7 September 2018 (Quintero, 6 proceedings) — https://www.elmostrador.cl/noticias/pais/2018/09/07/salud-abrio-seis-sumarios-contra-cinco-firmas-de-quintero-por-vulnerar-normas-de-ambiente-y-salud/ (accessed 2026-12-29)
14. MINSAL, 5 August 2019 (Quintero, 48 proceedings) — https://www.minsal.cl/?p=48780 (accessed 2026-12-29)

**Question**: [How many sanitary summary proceedings (sumarios sanitarios) will SEREMI de Salud Metropolitana have opened over the Mapocho contingency as of January 8, 2027?](https://www.metaculus.com/questions/47384/)
**Date**: 2026-12-29
**Forecast**: Median 3, IQR [2.8, 3.5]
**Thesis**: The official count was 3 on 22–23 December and I found no fourth proceeding by 28 December, despite a continuing small leak. New proceedings have mostly followed large discharges, so I put 77% on exactly 3 and 23% on 4 or more. The forecast is most sensitive to a new large discharge, such as an overflow of the Pérez Caldera pond, before 8 January.
