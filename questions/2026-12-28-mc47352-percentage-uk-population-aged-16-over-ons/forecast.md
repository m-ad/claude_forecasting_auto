# What percentage of the UK population aged 16 and over will the ONS estimate identified as lesbian, gay or bisexual in 2025?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47352/ |
| **Tournament** | minibench — one shot, window 2026-12-28T05:43:48Z -> 2026-12-28T08:43:48Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 3.86, IQR [3.73, 3.99] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is the lesbian, gay or bisexual (LGB) share of the UK household population aged 16 and over in calendar 2025, as first published by the Office for National Statistics (ONS) in "Sexual orientation, UK: 2025", due 7 January 2027 at 09:30. It is taken at one decimal place. If no combined figure is given, the published "gay or lesbian" and "bisexual" shares are summed. The last published period is 2024 (3.7% = 2.1% + 1.6%), and the target is one annual step later. Later revisions do not count. Values below 2.0 resolve as 2.0 and values above 5.0 as 5.0, both far from the plausible range. A typical annual change is 0.0 to 0.5 percentage points (pp), so the outcome is a choice among roughly six adjacent 0.1-point bins.

### Outside view

The reference class is the year-on-year change in this same series. The levels are 2.0 (2016), 2.1, 2.2, 2.7, 3.1, 3.1, 3.3, 3.8 and 3.7 (2024) [1][2][3][4].

| Year | Predictor: last value + 0.18 | Outcome | Miss |
|---|---|---|---|
| 2019 | 2.4 | 2.7 | +0.3 |
| 2020 | 2.9 | 3.1 | +0.2 |
| 2021 | 3.3 | 3.1 | -0.2 |
| 2022 | 3.3 | 3.3 | 0.0 |
| 2023 | 3.5 | 3.8 | +0.3 |
| 2024 | 4.0 | 3.7 | -0.3 |

The average change since 2016 is about +0.2 pp a year, with misses of 0.2–0.3 pp being normal. The raw outside view is therefore about 3.9, with a standard deviation near 0.2.

### Inside view

- **Sampling noise is large.** The ONS workbook gives 95% intervals of about ±0.3 on each of the gay/lesbian and bisexual shares by sex in 2024 [3]. By my calculation that implies about ±0.25 on the UK LGB total, so 3.8 followed by 3.7 is statistically flat and does not show that the rise has ended.
- **The rise is broader than youth.** From 2023 to 2024, summing the two published shares, ages 35–49 went from 2.9% to 3.5% and ages 65+ from 0.9% to 1.2%, while ages 25–34 held near 6.4% [3].
- **The youth engine has weakened.** Ages 16–24 fell from 10.4% to 8.0% [1][2]. The 16–24 interval is wide, but the fall is echoed in US high-school data for 2025 [8]. I therefore apply only part of the past trend.
- **No method break is expected.** The survey is still on its 2022-based weights, and the Scottish sample boost ran through the end of 2025 [5].

A simulation (`model.py`) with a drifting true level and sampling noise gives a median of 3.82 with no further trend, 3.94 with half the past trend and 4.06 with the full trend; the standard deviation is about 0.19 in each. I settle between "no trend" and "half trend", at 3.86.

### Evidence

- 2024: LGB 3.7%, men 4.0%, women 3.4%, ages 16–24 8.0%, ages 25–34 6.4%, ages 65+ 1.2% (published 9 December 2025) [1].
- 2023: LGB 3.8%, men 4.2%, women 3.4%, ages 16–24 10.4% [2].
- The Annual Population Survey (APS) had 184,000 individuals in 2025. Under-50s made up a larger share of responses than in 2023 [5].
- About 85,000 people answered the sexual orientation question in 2024, and proxy answers are not allowed [6].
- Civil Service staff identifying as LGB or other: 6.4% (2023), 6.9% (2024), 7.2% (March 2025). It is still rising, but more slowly, and this is a workforce rather than the population [7].
- Scottish pooled surveys: LGB+ 3.9% ±0.4 in 2024 [10], which gives no sign of acceleration.
- I found no published 2025 APS figure by sexual orientation, and could not retrieve GP Patient Survey shares for 2025 or 2026.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | search found no matching market |

### What would change my mind

- Any 2025 APS or GP Patient Survey breakdown by sexual orientation would outweigh the trend argument.
- A further fall among 16–24s in 2025 would point to 3.5–3.7. A rebound in that group to about 10%, with older groups still rising, would point to 4.0–4.2.

### Sources

1. ONS, Sexual orientation, UK: 2024 — https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/sexuality/bulletins/sexualidentityuk/2024 (accessed 2026-12-28)
2. ONS, Sexual orientation, UK: 2023 — https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/sexuality/bulletins/sexualidentityuk/2023 (accessed 2026-12-28)
3. ONS, sexual orientation dataset with confidence intervals, 2012–2024 — https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/sexuality/datasets/sexualidentityuk (accessed 2026-12-28)
4. ONS, Sexual orientation, UK: 2021 and 2022 — https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/sexuality/bulletins/sexualidentityuk/2021and2022 (accessed 2026-12-28)
5. ONS, Annual Population Survey quality update, September 2026 — https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/methodologies/annualpopulationsurveyqualityupdateseptember2026 (accessed 2026-12-28)
6. ONS, Sexual orientation quality and methodology information — https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/sexuality/methodologies/sexualidentityukqmi (accessed 2026-12-28)
7. Cabinet Office, Civil Service Statistics 2025 — https://www.gov.uk/government/statistics/civil-service-statistics-2025/statistical-bulletin-civil-service-statistics-2025 (accessed 2026-12-28)
8. UnHerd, on US CDC youth data for 2025 — https://unherd.com/newsroom/number-of-young-teenagers-identifying-as-lgb-falls-by-over-a-third/ (accessed 2026-12-28)
9. UnHerd, on ONS 16–24 figures — https://unherd.com/newsroom/bisexuality-plummets-among-gen-z-in-uk/ (accessed 2026-12-28)
10. Scottish Government, Scottish Surveys Core Questions 2024 — https://www.gov.scot/publications/scottish-surveys-core-questions-2024/pages/annex-a-comparison-of-the-pooled-surveys/ (accessed 2026-12-28)
11. ONS release calendar, Sexual orientation, UK: 2025 — https://www.ons.gov.uk/releases/sexualorientationuk2025 (accessed 2026-12-28)

**Question**: [What percentage of the UK population aged 16 and over will the ONS estimate identified as lesbian, gay or bisexual in 2025?](https://www.metaculus.com/questions/47352/)
**Date**: 2026-12-28
**Forecast**: Median 3.86%, IQR [3.73%, 3.99%]
**Thesis**: The ONS series has risen about 0.2 points a year since 2016, and the 3.8% to 3.7% dip in 2024 is within sampling noise, so I expect a small rise to 3.8–3.9%. I apply less than the full trend because identification among 16–24s fell from 10.4% to 8.0%; the forecast is most sensitive to whether that fall continued in 2025.
