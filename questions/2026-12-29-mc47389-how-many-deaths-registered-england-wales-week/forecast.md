# How many deaths will be registered in England and Wales in the week ending 11 December 2026, according to the ONS release of 8 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47389/ |
| **Tournament** | minibench — one shot, window 2026-12-29T05:47:38Z -> 2026-12-29T08:47:38Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 12375, IQR [12200, 12550] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the first-published ONS count of deaths **registered** in England and Wales (including non-residents) in week 50 of 2026, 5–11 December. ONS publishes it at 09:30 on 8 January 2027. The last published period is week 49 (ending 4 December): 11,938. The target is therefore exactly **one week ahead**. The bounds, 10,000 and 14,500, are open and far from the plausible range. A typical one-week move at this time of year is +300 to +650.

### Outside view

The reference class is the change in registrations from ONS week 49 to week 50, taken from ONS workbooks, the dashboard and bulletins [1–5]:

| Year | Week 49 | Week 50 | Change |
|---|---|---|---|
| 2012 | 9,844 | 10,388 | +5.5% |
| 2013 | 9,908 | 10,033 | +1.3% |
| 2014 | 10,267 | 10,550 | +2.8% |
| 2015 | 10,365 | 10,269 | −0.9% |
| 2016 | 11,223 | 10,533 | −6.1% |
| 2017 | 10,781 | 11,217 | +4.0% |
| 2019 | 10,816 | 11,188 | +3.4% |
| 2020 | 12,303 | 12,292 | −0.1% |
| 2021 | 11,930 | 12,400 | +3.9% |
| 2022 | 11,694 | 12,389 | +5.9% |
| 2023 | 11,318 | 11,960 | +5.7% |
| 2024 | 11,508 | 11,949 | +3.8% |
| 2025 | 11,376 | 11,654 | +2.4% |

I did not extract 2018. Across these 13 years the median change is +3.4%, the mean +2.4%, and the middle half runs from +1.3% to +4.0%. Applied to 11,938, the median change gives about 12,350. Mixing revised and first-published values makes only a few deaths' difference here.

### Inside view

- **Scotland and Northern Ireland have already reported week 50, and both rose sharply.** Scotland went from 1,351 to 1,438 (+6.4%) and Northern Ireland from 366 to 417 (+13.9%) [7, 8]. Both series are small and noisy, and Scotland's week ends two days later. I add about 0.4 points to the median change for this.
- **Flu supports a rise but does not add a separate adjustment.** Admissions in England peaked around weeks 49–50, and registrations lag deaths by about a week, so week 50 should still catch the climb [9, 10].
- **Week 49 does not look like a spike.** It was only 0.5% above week 48. The 2016 fall followed a 7.5% jump in week 49, so that pattern is less likely to repeat.
- **ONS expected deaths rose 4.6–4.7% between these weeks in 2024 and 2025** [1]. I have not seen the 2026 week-50 expected figure.

The median is 12,375 (+3.7%). The middle half is close in width to the historical one. The lower tail is longer because of 2015, 2016 and 2020; a repeat of 2016 (about 11,200) would fall below my 5th percentile.

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Deaths | 11,780 | 11,980 | 12,200 | 12,375 | 12,550 | 12,730 | 12,870 |

### Evidence

- Recent weeks: 11,143 (13 Nov), 11,537 (20 Nov), 11,879 (27 Nov), 11,938 (4 Dec). Week 49 was 296 above the expected 11,642 [1, 2].
- Flu admissions per 100,000 in England: 12.72 (week 48), 15.72 (week 49, revised), 14.37 (week 50, revised), 12.60 (week 51) [9–11].
- UKHSA found no high-mortality signal in England or Wales up to 29 November [12].
- Searches found no registrar strike, IT outage or major storm in the target week. That is absence of evidence, not proof.
- The release page confirms 8 January 2027 and shows the figure as not yet published [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-29 | one search |

### What would change my mind

- A registration disruption or an administrative dip in 5–11 December would point to 11,800 or lower.
- Evidence that England's registrations rose as fast as Scotland's (+6.4%) would point to about 12,700.

### Sources

1. ONS weekly deaths dashboard: https://www.ons.gov.uk/visualisations/weeklydeathsdashboard (accessed 2026-12-29)
2. ONS weekly deaths dataset, 2026 edition (week 49) and the 2012–2017, 2019 and 2021–2023 editions: https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/deaths/datasets/weeklyprovisionalfiguresondeathsregisteredinenglandandwales (accessed 2026-12-29)
3. ONS bulletin, week ending 11 December 2020: https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/deaths/bulletins/deathsregisteredweeklyinenglandandwalesprovisional/weekending11december2020 (accessed 2026-12-29)
4. ONS bulletin, week ending 13 December 2024: https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/deaths/bulletins/deathsregisteredweeklyinenglandandwalesprovisional/weekending13december2024 (accessed 2026-12-29)
5. ONS bulletin, week ending 23 December 2022: https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/deaths/bulletins/deathsregisteredweeklyinenglandandwalesprovisional/weekending23december2022 (accessed 2026-12-29)
6. ONS release page, week ending 11 December 2026: https://www.ons.gov.uk/releases/deathsregisteredweeklyinenglandandwalesprovisionalweekending11december2026 (accessed 2026-12-29)
7. National Records of Scotland, weekly deaths, week 50 workbook: https://www.nrscotland.gov.uk/publications/deaths-registered-weekly-in-scotland/ (accessed 2026-12-29)
8. NISRA, week ending 11 December 2026: https://www.nisra.gov.uk/news/weekly-registered-deaths-417-week-ending-11-december-2026 (accessed 2026-12-29)
9. UKHSA flu and COVID-19 report, 24 December 2026: https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-24-december-2026-week-52 (accessed 2026-12-29)
10. UKHSA flu and COVID-19 report, 17 December 2026: https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-17-december-2026-week-51 (accessed 2026-12-29)
11. UKHSA flu and COVID-19 report, 10 December 2026: https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-10-december-2026-week-50 (accessed 2026-12-29)
12. UKHSA all-cause mortality surveillance, data to week 48 2026: https://www.gov.uk/government/statistics/weekly-all-cause-mortality-surveillance-2026-to-2027/weekly-all-cause-mortality-surveillance-week-52-2026-report-up-to-week-48-2026-data (accessed 2026-12-29)

**Question**: [How many deaths will be registered in England and Wales in the week ending 11 December 2026, according to the ONS release of 8 January 2027?](https://www.metaculus.com/questions/47389/)
**Date**: 2026-12-29
**Forecast**: Median 12,375 deaths, IQR [12,200, 12,550]
**Thesis**: Registrations rose from week 49 to week 50 in 10 of 13 years checked, with a median change of +3.4%, which takes 11,938 to about 12,350. Sharp week-50 rises already published for Scotland and Northern Ireland move the median slightly higher. The forecast is most sensitive to one-week registration noise, as in 2016 when the count fell 6%.
