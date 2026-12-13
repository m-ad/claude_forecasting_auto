# What will the IEA's December 2026 Oil Market Report estimate for Russia's November 2026 crude oil production be?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46871/ |
| **Tournament** | minibench — one shot, window 2026-12-01T04:12:10Z -> 2026-12-01T07:12:10Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 8.53, IQR [8.43, 8.63] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to the number the IEA's December 2026 Oil Market Report (OMR, due 11 Dec 2026) prints for Russia's **crude oil** production (not total oil supply, not crude plus condensate) for **November 2026**, as first published, in mb/d (million barrels per day), read from the OPEC+ crude production table or credible reporting of it. Periods: the last published IEA value is October 2026 = 8.73 mb/d (November OMR, 13 Nov); the target is the next month, so this is a **one-month-ahead** projection. Scale 8.00–9.20 with both bounds open. Reference points: September 8.52, October 8.73, sustainable capacity 9.30, OPEC+ target 9.95. A return to the September level means −0.21 from October, and a typical IEA monthly move this year has been 0.1–0.3 mb/d.

### Outside view

Last value 8.73 mb/d (October). IEA's 2026 monthly series (secondary reports, partly unverified): Apr ~8.8, May ~8.7, Jun 8.86, Jul ~8.56, Aug ~8.36(?), Sep 8.52, Oct 8.73. Absolute month-to-month changes run ~0.1–0.3 mb/d, with an April drop of up to 0.4 during an earlier refinery-and-port strike wave. Persistence (8.73) with a ±0.2 IQR-scale spread is the naive prior. Past "predictor" misses (last value → next value): Jun 8.86 → Jul ~8.56 (−0.30); Sep 8.52 → Oct 8.73 (+0.21); May 8.7 → Jun 8.86 (+0.16). These set the width: IQR half-width ~0.10, p5–p95 roughly ±0.3.

### Inside view

The October rebound came during a lull in strikes (the "energy ceasefire" and the US sanctions relief in mid-October). From late October Ukraine resumed intensive strikes: 15–17 refineries hit in November (>3.6 mb/d design capacity), processing reported down ~45%, and Rystad has runs at 2.6–2.7 mb/d in late November. That removes roughly 1 mb/d of domestic crude offtake. Seaborne exports rose only partly (4-week average 3.92 mb/d to 22 Nov against a 3.65 year-to-date average; the latest week was 3.74), and storage is thin (Transneft about 11 days of output). Ust-Luga was also hit. Analysts (UBS, Energy Aspects) expect the October gain to reverse. Against that, the attacks ramped up through the month, so the November *average* loss is smaller than the late-month figure. The IEA's first estimates also tend to move gradually, and the sanctions relief supports export demand. Net: I shift the median −0.20 from 8.73 to **8.53**, about the September level, with a fatter downside tail (an April-style −0.4 to −0.5 gives ~8.25). Upside: if exports and storage absorbed the refinery loss, the figure is flat to slightly up (8.7–8.8).

### Evidence

- IEA Nov OMR: Russia crude +210 kb/d to 8.73 mb/d in October, the first rise since spring [1][2].
- OPEC secondary sources: October 8.668 mb/d (+41 kb/d). The US lifted sanctions and announced an energy ceasefire in mid-October [5].
- Reuters (19 Nov 2026): output "risks fresh decline". Processing is down 45% since late October; seven or more major refineries, Ust-Luga and pipelines were hit; Energy Aspects says a sustained recovery would need uninterrupted refinery operation [2].
- Bloomberg via UNN (25 Nov 2026): seaborne exports averaged 3.92 mb/d over the 4 weeks to 22 Nov; the week to 22 Nov was 3.74 (−0.70 w/w); 15 refineries were struck by 24 Nov [3].
- Earlier 2026 analogues: strikes forced output cuts of up to 400 kb/d (April); Transneft storage is about 100 mb [4][6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi / Polymarket | no market on Russian crude production | 2026-12-01 | Kalshi has an IEA Russia-exports series; no live November contract found |
| Rystad | 8.95 mb/d 2026 average; 8.6 in 2027 | mid-2026 | annual, not monthly |
| UBS / Energy Aspects | October rebound "may not last" | 2026-11-19 | qualitative |

### What would change my mind

- Evidence that November exports plus storage fully absorbed the refinery loss (e.g. OPEC's secondary-source figure for November, out on 14 Dec, after this closes; or Russian data showing flat output) → median back toward 8.7.
- Reports of forced well shut-ins in November → lower tail toward 8.2–8.3.

### Sources

1. https://oenergetice.cz/en/oil/oil-market-returns-to-surplus-as-gulf-exports-recover (accessed 2026-12-01)
2. https://hydrocarbonprocessing.com/news/2026/11/russia-oil-output-risks-fresh-decline-as-ukraine-steps-up-attacks/ (accessed 2026-12-01)
3. https://unn.ua/en/news/russian-oil-exports-are-pushing-the-global-market-further-toward-a-surplus-media (accessed 2026-12-01)
4. https://www.rystadenergy.com/news/russia-crude-production-constraint (accessed 2026-12-01; search snippet only)
5. https://www.aljazeera.com/news/2026/11/11/oil-production-near-pre-Iran-war-levels-opec-says (accessed 2026-12-01; search snippet only)
6. https://finance.yahoo.com/news/exclusive-russian-oil-output-cuts-105322351.html (accessed 2026-12-01; search snippet only)
7. https://iea.org/reports/oil-market-report-november-2026 (accessed 2026-12-01; fetch failed)

**Question**: [What will the IEA's December 2026 Oil Market Report estimate for Russia's November 2026 crude oil production be?](https://www.metaculus.com/questions/46871/)
**Date**: 2026-12-01
**Forecast**: Median 8.53 mb/d, IQR [8.43, 8.63] mb/d
**Thesis**: Starting from October's IEA figure of 8.73 mb/d, I shift down ~0.2 because Ukraine's renewed November strikes cut Russian refinery runs ~45%, while exports (4-week 3.92 mb/d) and thin storage only partly absorbed it (Reuters, Bloomberg). The forecast is most sensitive to how much of the lost refinery offtake was exported rather than shut in.

## Resolution — 2026-12-13

Resolved **8.06** (synced from the Metaculus API). The bot's forecast was 8.53 [8.43, 8.63]. Official spot peer score: -10.35.
