# How many HPAI cases in poultry and other captive birds will England have confirmed in the 2026-27 season by 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47073/ |
| **Tournament** | minibench — one shot, window 2026-12-14T03:57:57Z -> 2026-12-14T06:57:57Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 30, IQR [28, 32.5] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the cumulative number of HPAI cases in poultry or other captive birds in England announced by Defra/APHA in the 2026-27 season (from 1 Oct 2026) on or before 24 Dec 2026 (UK date). That is in practice the England "Total" on the GOV.UK situation page. Cases withdrawn after announcement still count, so the count cannot fall. **Arithmetic:** the page, last updated 12 Dec 2026, shows England = **24** (the sixth Driffield premises, AIV2026/46, was confirmed on 12 Dec) [1]. That is already one more than the question's 23 of 11 Dec. The window still open is 13–24 Dec inclusive, **12 days**. The floor is 24, and the open lower bound at 22.5 is irrelevant.

### Outside view

Here is the recent rate, taken from the case list [1]. The count was 9 on 18 Nov and 24 on 12 Dec: 15 cases in 24 days, or about 0.63 a day. From 29 Nov (count 18) to 12 Dec it was 6 in 13 days, about 0.46 a day. The burst from 8 to 12 Dec was 6 in 5 days. Over the whole season (1 Oct to 12 Dec) it was 0.33 a day, though the season only started in earnest in mid-November. Comparable mid-to-late December windows:
- 2024-25: about 6 England H5N1 cases in mid-December, rising to about 11–15 by the end of December, so +5 to +9 in about 10–14 days [4].
- 2025-26 (a big season): England about 56 in mid-December, rising to 65 by the end of December, so about +9 in about 2 weeks [3].

A rate of 0.4–0.65 a day over 12 days gives 5–8 more. Clustering (linked premises inside zones) makes the count overdispersed relative to a Poisson process.

### Inside view

The Driffield (6) and Northallerton (2) clusters are still producing linked cases. Defra rates the wild-bird risk "very high" [5], and I found no sign of a slowdown since the 13 Nov housing order [6]. Europe as a whole is having its slowest season since 2020 [2], which argues against a surge. APHA confirms and publishes cases over weekends and holidays, so Christmas week does not stop the count before the 24th. I used a negative-binomial-like spread with a mean of about 6–7 more cases, which puts the median at 30. There is about a 3–5 % chance of zero or one more case (total 24–25). The upper tail reaches the high 30s if a new cluster ignites, or if H5N5 reaches English poultry.

### Evidence

- The England total was 24 on 12 Dec 2026. Recent confirmations: 8 Dec (1), 9 Dec (2), 11 Dec (2), 12 Dec (1) [1].
- No 13 Dec case had been indexed by search as of 14 Dec 04:10 UTC (weak evidence; the index lags).
- 2025-26 December pace: England went from about 56 to 65 in late December [3]. 2024-25: from 6 to about 11–15 over the latter half of December [4].
- EU and UK farm outbreaks numbered 51 by 23 Nov, against 330 a year earlier (Reuters, via [2]).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-14 | no UK HPAI count markets |

### What would change my mind

- A new multi-premises cluster, or H5N5 in English poultry, would push the total towards 35+.
- A visible pause, with no confirmations from 13 to 18 Dec, would pull the median down to about 27.

### Sources

1. https://www.gov.uk/guidance/bird-flu-avian-influenza-latest-situation-in-england (accessed 2026-12-14)
2. https://www.devdiscourse.com/article/international/4013147-slow-bird-flu-season-offers-relief-for-europes-poultry-sector (accessed 2026-12-14)
3. https://www.poultrynews.co.uk/health-welfare/avian-flu-cases-rise-to-80-across-the-uk.html (accessed 2026-12-14)
4. https://thestar.com.my/news/world/2024/12/25/multiple-bird-flu-cases-detected-across-england (accessed 2026-12-14)
5. https://assets.publishing.service.gov.uk/media/6b05539e87fd9efe822cc2a3/HPAI_Europe__12_November_2026.pdf (accessed 2026-12-14)
6. https://gov.uk/government/news/national-housing-order-declared-to-protect-birds-from-avian-influenza (accessed 2026-12-14)
7. https://www.gov.uk/animal-disease-cases-england/bird-flu-near-billinghay-north-kesteven-lincolnshire-aiv2026-slash-45 (accessed 2026-12-14)

**Question**: [How many HPAI cases in poultry and other captive birds will England have confirmed in the 2026-27 season by 24 December 2026?](https://www.metaculus.com/questions/47073/)
**Date**: 2026-12-14
**Forecast**: Median 30 cases, IQR [28 cases, 32.5 cases]
**Thesis**: England had 24 confirmed cases on 12 Dec 2026 (GOV.UK situation page), and 12 days remain. At the recent confirmation rate of about 0.45–0.65 a day, driven by the Driffield and Northallerton clusters, that adds about 6 more, with overdispersed tails. The forecast is most sensitive to whether a new cluster ignites before Christmas.

## Resolution — 2026-12-26

Resolved **25.0** (synced from the Metaculus API). The bot's forecast was 30 [28, 32.5]. Official spot peer score: +4.30.
