# What will the UKHSA weekly COVID-19 hospital admission rate for England be in the surveillance report published 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46855/ |
| **Tournament** | minibench — one shot, window 2026-12-01T01:29:46Z -> 2026-12-01T04:29:46Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 3.1, IQR [2.65, 3.6] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to the overall England COVID-19 hospital admission rate (all levels of care, all ages, per 100,000) for ISO week 49 (30 Nov–6 Dec 2026). The value is taken as **first published** in the UKHSA report of Thu 10 Dec 2026 (labelled "week 50"). Later revisions do not count. If that report slips, the next report that carries week 49 is used.

Period arithmetic, from the source's own dates: the latest published value is week 47 (16–22 Nov) = **2.96**, from the 26 Nov report. The 3 Dec report will add week 48, so the target is **two weeks** beyond the last value I can see.

The question has open bounds of 1–8. A value of 2.96 sits about 0.67 above week 46 (2.29). One weekly step has typically been ±0.1–0.4, with occasional moves of about 40%.

### Outside view

The predictor is the last value, 2.96, carried forward with recent growth. Past misses of a "last value" predictor over two weeks:

- 2026 wk43→wk45: 2.58 → 2.15 (−17%)
- 2025 wk45→wk47: 1.80 → 0.88 (−51%)
- 2025 wk46→wk48: 1.08 → 1.03 (−5%)
- 2024 wk47→wk49: ≈1.84 → 1.71 (≈−7%)
- 2026 wk45→wk47: 2.15 → 2.96 (+38%)

UKHSA's own 2023–24 operational COVID admissions forecasts had a national MAPE (mean absolute percentage error) of 27.3%. A two-week log-ratio spread of roughly ±20% for the IQR (interquartile range) and ±50% for p5/p95 is consistent with these cases.

### Inside view

Trend extrapolation of the +29% weekly jump would give about 4.9. I do not believe it. Over the same week:

- hospital PCR positivity rose only 6.7% → 7.1%
- GP swabbing positivity rose 6.9% → 7.4%
- cases identified in hospital rose only 1,990 → 2,020 (+1.5%)
- Respiratory DataMart positivity fell 6.4% → 5.5%
- ICU/HDU admissions were flat at 0.07

The South West (4.37, up from 3.27) made up a disproportionate share of both the jump and the GP samples. So I expect partial reversion of the week-47 spike, on top of slow underlying growth of about 3–7% a week. Growth pressure comes from rising SARS-CoV-2 activity in Europe (ECDC week 47), the seasonal mixing rise into December, and lower vaccine uptake among people aged 75+ (56.1% vs 61.6%).

The flu surge (admission rate 8.98) increases testing of admitted patients, which can inflate incidental COVID detection. That nudges the number up. First-published values tend to be revised up slightly later (week 46: 2.22 → 2.29), so the first print runs a little low. Net median **3.1**.

### Evidence

- Week 47 = 2.96 vs 2.29 (week 46), rated "increasing", level "low"; South West 4.37; 85+ 28.88 [1]
- Hospital positivity 7.1% vs 6.7%; GP 7.4% vs 6.9%; ICU 0.07 vs 0.06 [1]
- Week 46 was first printed as 2.22 and week 45 as 2.15; hospital cases for week 46 were revised from 1,826 to 1,990 [2]
- 2025 season, weeks 45–51: 1.80, 1.08, 0.88, 1.03, ~1.08, 1.10, 1.02. This was a flat December [3]
- ECDC week 47: SARS-CoV-2 cases still rising in several EU/EEA countries [5]
- Lineage data (12–25 Oct) are fragmented, with no dominant fast grower; PJ.2.1 is at 5.8% [1]
- UKHSA operational forecast error: MAPE 27.3% [4]

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-01 | |

### What would change my mind

The week 48 value in the 3 Dec report. A print above 3.4 would mean the jump was real and accelerating, which would point to a week 49 value around 3.6–4.0. A print near 2.5 would mean the week 47 spike was noise. Next most important would be a sharp rise in hospital PCR positivity (above 8.5%).

### Sources

1. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-26-november-2026-week-48 (accessed 2026-12-01)
2. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-19-november-2026-week-47 (accessed 2026-12-01)
3. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2025-to-2026-season/national-flu-and-covid-19-surveillance-report-4-december-2025-week-49 (accessed 2026-12-01)
4. https://academic.oup.com/ije/article/54/3/dyaf066/8156944 (accessed 2026-12-01)
5. https://www.ecdc.europa.eu/en/publications-data/weekly-respiratory-virus-update-week-47-november-2026 (accessed 2026-12-01)
6. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2024-to-2025-season/national-flu-and-covid-19-surveillance-report-5-december-week-49 (accessed 2026-12-01; search snippet only)

**Question**: [What will the UKHSA weekly COVID-19 hospital admission rate for England be in the surveillance report published 10 December 2026?](https://www.metaculus.com/questions/46855/)
**Date**: 2026-12-01
**Forecast**: Median 3.1 per 100k, IQR [2.65, 3.6] per 100k
**Thesis**: From the last value of 2.96 (week 47), I expect slow underlying growth (positivity +0.4–0.5 pp, hospital cases +1.5%, SARS-CoV-2 rising across Europe), with partial reversion of the outsized, South-West-led week-47 jump. The forecast is most sensitive to whether the week 48 print (3 Dec) confirms that jump.

## Resolution — 2026-12-13

Resolved **3.2** (synced from the Metaculus API). The bot's forecast was 3.1 [2.65, 3.6]. Official spot peer score: +13.14.
