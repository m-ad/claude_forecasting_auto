# How many companies will be removed from the Nasdaq-100 Index in the December 2026 annual reconstitution?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46886/ |
| **Tournament** | minibench — one shot, window 2026-12-01T12:03:38Z -> 2026-12-01T15:03:38Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-12 |
| **Status** | resolved |
| **Current forecast** | Median 5.06, IQR [4.28, 5.95] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to the count of companies (not share classes) that Nasdaq's annual-changes press release, expected after the close on 2026-12-11, lists as removed effective before the open on 2026-12-21. Removals the release attributes to something else, such as a merger, are not counted. If the release gives one combined list, every name on it counts. The range is 0–12 with an open upper bound. The ranking date, the 2026-11-30 close, is already past, so the outcome is fixed and only unknown to us. **Arithmetic:** the index holds 100 companies, so removals = additions. Any non-member ranked in the top 75 is added automatically. The FactSet/IBD ranking at the 11-27 close puts four non-members there: Anthropic ($1,228bn, entering through fast entry at this reconstitution), Hilton ($82.3bn), GM ($71.9bn) and Kimberly-Clark ($67.0bn). That forces **at least 4 removals**. Removals = members outside the top 125 (automatic) + members ranked 101–125 that were outside the top 100 at the December 2025 reconstitution and were not added since. Candidates in the first group: Alnylam ($21.8bn on 11-30), CoreWeave and Nebius (the cut line is about $27.5bn). Candidates in the second group: Old Dominion ($36.3bn), Microchip ($32.9bn) and DexCom ($31.8bn). Strategy ($34.5bn) is protected.

### Outside view

December deletions were 6 in 2023, 3 in 2024 and 6 in 2025. Nasdaq says about 6 a year over the past decade. Reference class: mean about 5–6, range about 3–10. Since May 2026, quarterly reviews also remove members ranked below 125 and add non-members in the top 75 (June 2026: 5 in, 5 out). That likely trims December turnover a little.

### Inside view

The four top-75 entrants give a floor of 4, with high confidence. Removal probabilities I assign, by name:

| Member | Removal probability |
|---|---|
| Alnylam | about 0.97 (more than $5bn below the cut line) |
| CoreWeave | about 0.8 (needed more than 10% on 11-30; up 10.4% intraday; one report says it fell short) |
| Nebius | about 0.15 (needed about 5%; up 10.5%) |
| Old Dominion | about 0.55 (ORTEX: 60% deletion, 3.8% below the line) |
| Microchip | about 0.8 |
| DexCom | about 0.8 |
| Any other name | about 0.3 |

The sum is about 4.4, and with the floor at 4 the median is about 5. ORTEX gives eBay a 99% chance of addition, which implies 5 or more removals and supports 5. Distribution: P(≤3) = 4%, P(4) = 27%, P(5) = 34%, P(6) = 22%, P(7) = 8%, P(≥8) = 5%. The low tail covers the case where the four "forced" additions are not all in the top 75 under Nasdaq's own share counts.

### Evidence

- 2026-11-29: IBD analysis of FactSet data at the 11-27 close (summarised by FourWeekMBA):
  - outside the top 125: Nebius ($26.2bn), CoreWeave ($24.6bn), Alnylam ($21.8bn)
  - outside the top 100 for a second year: ODFL, MCHP, DXCM
  - additions: Anthropic, Hilton, GM, KMB, plus Medline, eBay or Natera depending on slots [4]
- 2026-11-30: ORTEX gives eBay a 99% chance of addition ($49.8bn, 11.4% above the threshold) and ODFL a 60% chance of deletion [7].
- 2026-11-30 intraday: Nebius was up 10.5% and CoreWeave up 10.4% [6]. Reports from 2026-12-01 say CoreWeave goes, Nebius likely stays [2, 5].
- Alnylam closed at $162.63 on 11-30, a market cap of $21.78bn [8].
- Base rate from the 2023–2025 releases: 6, 3 and 6 removals [1, 9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-01 | |
| ORTEX Rebalance Radar | eBay addition 99%; ODFL deletion 60% | 2026-11-30 | implies ≥5 |
| Question text | "plausible range 4–8" | 2026-12-01 | |

### What would change my mind

- The final 11-30 ranks of ODFL, MCHP and DXCM against the 100th place, and whether they really were outside the top 100 in December 2025. These three names drive most of the spread between 4 and 7.
- Whether CoreWeave closed above the 125th place.

### Sources

1. https://www.nasdaq.com/press-release/annual-changes-nasdaq-100-indexr-2025-12-13 (accessed 2026-12-01)
2. https://en.sedaily.com/world/2026/12/01/coreweave-faces-nasdaq-100-removal-in-year-end-rebalancing (accessed 2026-12-01)
3. https://finance.biggo.com/news/cc6816d1-dbef-4e03-85e6-43c5b9c64eff (accessed 2026-12-01)
4. https://fourweekmba.com/ai-nebius-coreweave-sit-below-nasdaq-100s-27-5b-cut-line/ (accessed 2026-12-01)
5. https://247wallst.com/investing/2026/11/30/nebius-and-coreweave-gain-6-despite-nasdaq-100-removal-risk-iren-surges-9/ (accessed 2026-12-01)
6. https://x.com/Sam_Badawi/status/2127420992326967415 (accessed 2026-12-01; search snippet only)
7. https://ortex.news/articles/227214/index-crunch-and-ai-capex-drive-monday-action (accessed 2026-12-01)
8. https://stockanalysis.com/stocks/alny/market-cap/ (accessed 2026-12-01; search snippet only)
9. https://www.nasdaq.com/articles/looking-nasdaq-100-index-adds-and-deletes (accessed 2026-12-01; search snippet only)
10. https://www.stocktitan.net/news/NDAQ/nasdaq-100-index-june-2026-quarterly-ogjaijvz3vmg.html (accessed 2026-12-01; search snippet only)

**Question**: [How many companies will be removed from the Nasdaq-100 Index in the December 2026 annual reconstitution?](https://www.metaculus.com/questions/46886/)
**Date**: 2026-12-01
**Forecast**: Median 5.06 companies, IQR [4.28, 5.95]
**Thesis**: Four non-members (Anthropic, Hilton, GM, Kimberly-Clark) rank in the top 75 at the 11-27 close, so at least 4 removals are forced. Alnylam and probably CoreWeave fall below 125th, while Nebius likely recovered on 11-30, and ODFL, MCHP and DXCM sit outside the top 100 for a second year (IBD/FactSet, ORTEX). The count hinges on those three names' 11-30 ranks against the 100th place.

## Resolution — 2026-12-13

Resolved **5.0** (synced from the Metaculus API). The bot's forecast was 5.06 [4.28, 5.95]. Official spot peer score: +15.75.
