# What will cumulative flu vaccine uptake among adults aged 65 and over in England be in UKHSA's report published on 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46887/ |
| **Tournament** | minibench — one shot, window 2026-12-01T12:55:27Z -> 2026-12-01T15:55:27Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 69.7, IQR [69.4, 70.1] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to the over-65 bullet ("X% in all those aged over 65 years") in UKHSA's report of 10 December 2026, labelled week 50. That figure is provisional cumulative uptake among GP-registered patients, counting vaccinations given up to Sunday 6 December 2026 (ISO week 49). The value as first published counts. If that report has no such figure, the first-published week-49 figure in the season collection is used. **Arithmetic:** The latest published value is 67.6%, covering the period to the end of week 47 (Sunday 22 November 2026) [1]. The report due on 3 December will cover week 48. The target figure covers week 49, so it lies **two weekly increments** ahead of the latest value. The scale runs from 67 to 73 in steps of 0.1, with both bounds open. To reach 70.0% would take +2.4 pp. The last two seasons added +1.9 and +2.1 pp over the same two weeks.

### Outside view

The reference class is the gain in 65+ uptake from week 47 to week 49 in recent seasons. I fetched these figures from UKHSA reports:

| Season | wk47 | wk49 | Gain |
|---|---|---|---|
| 2024-25 | 70.3% [5] | 72.2% [4] | +1.9 |
| 2025-26 | 69.6% (question text) | 71.7% [6] | +2.1 |

Applying a gain of +1.9 to +2.1 pp to 67.6% gives 69.5–69.7%. This season's gap to last season has held at 2.0 pp for two weeks: 65.8 vs 67.8 at week 46 and 67.6 vs 69.6 at week 47 (question text and [1]). That gap had been narrowing earlier, from 5.2 pp at week 42 to 3.3 at week 43 [2]. Last season reached 71.7 at week 49, so a constant gap points to 69.7. I found only two clean comparison seasons, so I have widened the tails.

### Inside view

- **Increments are decaying.** The last five weekly gains were +9.5, +5.5, +4.0, +2.7 and +1.8 pp. Continuing that geometric decay gives about +1.2 and then +0.8, which is +2.0 in total.
- **Upside from the epidemic.** Flu is rising early and steeply. Positivity reached 17.8% and admissions 8.98 per 100,000 in week 47, up from 5.03 [1]. On 30 November UKHSA published a direct appeal to over-65s [3]. This could slow the decay a little. However, last season was also early and saw heavy media coverage, and its gain was still only +2.1.
- **The "just under 70%" wording.** The blog's phrase [3] fits a figure of about 68.5–69.5 for week 48, using the latest unpublished data. Read that way, it supports a week-49 value of around 69.5–70 and does not point higher.
- **Downside.** Weekly increments could fall faster: the run-up to Christmas sees fewer people coming forward.

I set the median at 69.7, the IQR at 69.4–70.1, and the 5th–95th percentile range at 68.9–70.8.

### Evidence

- The week 48 report of 26 November 2026 gives 67.6% for the period to the end of week 47, positivity of 17.8% and admissions of 8.98 per 100,000 [1].
- The week 43 report of 22 October 2026 gives 44.1% against 49.3% last season. The week 44 report gives 53.6% against 56.9% [2].
- The UKHSA blog of 30 November 2026 says "just under 70%" of over-65s are vaccinated and that flu admissions rose by almost 80% in a week [3].
- In 2024-25, uptake was 70.3% at week 47 and 72.2% at week 49 [5][4].
- In 2025-26, uptake was 71.7% at week 49, as published in the 11 December 2025 report [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-01 | |

### What would change my mind

- **The week-48 value in the 3 December report.** A value of 68.9 or more would mean the epidemic is driving demand and would move the median above 70. A value of 68.6 or less would move it to about 69.3.
- **A data revision or a pharmacy-data catch-up.** Pharmacy data were incomplete earlier in this season.

### Sources

1. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-26-november-2026-week-48 (accessed 2026-12-01)
2. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-22-october-2026-week-43 (accessed 2026-12-01; search snippet)
3. https://ukhsa.blog.gov.uk/2026/11/30/flu-is-rising-early-why-getting-vaccinated-matters-especially-for-over-65s/ (accessed 2026-12-01)
4. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2024-to-2025-season/national-flu-and-covid-19-surveillance-report-12-december-week-50 (accessed 2026-12-01)
5. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2024-to-2025-season/national-flu-and-covid-19-surveillance-report-28-november-week-48 (accessed 2026-12-01)
6. https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2025-to-2026-season/national-flu-and-covid-19-surveillance-report-11-december-2025-week-50 (accessed 2026-12-01)

**Question**: [What will cumulative flu vaccine uptake among adults aged 65 and over in England be in UKHSA's report published on 10 December 2026?](https://www.metaculus.com/questions/46887/)
**Date**: 2026-12-01
**Forecast**: Median 69.7%, IQR [69.4%, 70.1%]
**Thesis**: In the last two seasons, 65+ uptake rose by +1.9 and +2.1 pp from week 47 to week 49 (UKHSA reports). This season has run a steady 2.0 pp behind last season, which points to about 69.7% from 67.6%. The early, steep flu wave and UKHSA's 30 November appeal add a little upside. The forecast is most sensitive to the week-48 value due on 3 December.

## Resolution — 2026-12-13

Resolved **70.3** (synced from the Metaculus API). The bot's forecast was 69.7 [69.4, 70.1]. Official spot peer score: +5.03.
