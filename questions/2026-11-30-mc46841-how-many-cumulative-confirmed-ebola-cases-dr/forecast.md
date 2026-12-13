# How many cumulative confirmed Ebola cases will DR Congo's INSP report for 9 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46841/ |
| **Tournament** | minibench — one shot, window 2026-11-30T19:06:36Z -> 2026-11-30T22:06:36Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 13100, IQR [13035, 13170] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the national cumulative count of **confirmed** Ebola (Bundibugyo) cases in the banner of the INSP daily SitRep whose reporting date is **9 December 2026** (expected N°209). If INSP issues a corrected version before 15 Dec, that version counts. If the bulletin is missing, the ebola-tracker.org DRC value for 9 Dec is used instead. Arithmetic: the last published bulletin is N°197, dated 27 Nov 2026, at **12,254** [1]. From 27 Nov to 9 Dec is **12 daily steps**, and N°197 + 12 = N°209, which matches the question. At the recent ~70/day, 12,254 + 12 × 70 ≈ **13,094**. The question's range of 12,400–13,700 has open bounds on both sides, so the lower bound is already effectively passed.

### Outside view

I treat the series as a random walk with drift. The national cumulative series [2] gives these 12-day increments: 2→14 Nov +770, 4→16 Nov +763, 9→21 Nov +779, 11→23 Nov +758, 14→26 Nov +800, 15→27 Nov ≈ +830. That is **760–830, or 63–69/day**, and very stable. Single days are noisy, from +39 to +109 between 16 and 27 Nov, but the noise averages out over 12 days. In the 2018–20 Kivu outbreak, weekly confirmed counts held at 68–91 for months, with occasional week-to-week swings of about 40% (127→73) [5]. The current outbreak is likewise slowly drifting, not turning sharply.

### Inside view

The last 7 days (20→27 Nov) averaged 70.3/day, slightly above early November's ~64/day. WHO AFRO reported a 21-day count up 6% from the prior period. Nord-Kivu is rising while Ituri is declining [4]. No backlog dump, lab outage or downward reclassification of confirmed cases was found. WHO's reclassification work concerns suspected cases only [4]. I used a central rate of ~70/day, giving a median of 13,100. The IQR is ±~68, about ±5.7/day over the window, which is roughly the spread of 12-day increments seen in November. The tails cover 52–90/day, plus some room for reporting artefacts (a corrected bulletin, missing days) and for conflict disruption by the ADF (Allied Democratic Forces) [3].

### Evidence

- INSP via ebola-tracker: N°194–197 (24–27 Nov) 12,021 / 12,089 / 12,176 / 12,254; daily increments +66, +68, +87, +78 [1].
- National series from the ebola-tracker database: 2 Nov 10,606; 9 Nov 11,042; 16 Nov 11,504; 20 Nov 11,762; 25 Nov 12,089 [2].
- ECDC: 11,504 confirmed as of 17 Nov, with figures "under continuous review" [3].
- WHO AFRO: transmission "sustained", "no sign of decline"; 21-day count +6% [4].
- Africa CDC, 15 Nov: "still not under control"; insecurity hampers contact tracing [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Polymarket / Kalshi | none found | 2026-11-30 | no market on this count |
| Manifold | DRC confirmed by 31 Dec market exists; price not retrieved | 2026-11-30 | low volume, discounted |

### What would change my mind

- Bulletins N°198–200 showing a regime shift (sustained >90/day or <50/day).
- A bulletin gap or a corrected bulletin that restates the cumulative total.

### Sources

1. https://ebola-tracker.org/en/reports (accessed 2026-11-30)
2. https://ebola-tracker.org/data/ebola-drc-database.csv (accessed 2026-11-30)
3. https://www.ecdc.europa.eu/en/public-health-events/2026-EIP-00026 (accessed 2026-11-30)
4. https://afro.who.int/countries/democratic-republic-congo/news/response-efforts-slowing-down-democratic-republic-congo (accessed 2026-11-30; search snippet)
5. https://www.who.int/emergencies/disease-outbreak-news/item/2019-DON202 (accessed 2026-11-30; search snippet)
6. https://www.aljazeera.com/amp/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control (accessed 2026-11-30)
7. https://github.com/INRB-UMIE/BDBV2026-Data (accessed 2026-11-30)

**Question**: [How many cumulative confirmed Ebola cases will DR Congo's INSP report for 9 December 2026?](https://www.metaculus.com/questions/46841/)
**Date**: 2026-11-30
**Forecast**: Median 13100 cases, IQR [13035 cases, 13170 cases]
**Thesis**: The cumulative count has risen a very steady 760–830 per 12 days throughout November (INSP via ebola-tracker), and the last week ran ~70/day. Twelve steps from 12,254 on 27 Nov gives ~13,100. The forecast is most sensitive to whether the daily rate shifts away from ~70 before 9 Dec.

## Resolution — 2026-12-13

Resolved **13037.0** (synced from the Metaculus API). The bot's forecast was 13100 [13035, 13170]. Official spot peer score: +11.23.
