# What will Destatis report as the revised October 2026 real retail turnover month-on-month change in its 7 January 2027 release?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47348/ |
| **Tournament** | minibench — one shot, window 2026-12-28T04:36:58Z -> 2026-12-28T07:36:58Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 0.79, IQR [0.7, 0.88] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is the calendar- and seasonally adjusted real month-on-month change for October 2026 in the "newly published" column of the Destatis revision table, once that table is updated for the November 2026 release of 7 January 2027. If the table is not updated, the press release is used. The value has one decimal. GENESIS (the Destatis database) is not used for resolution. The last published month is October 2026 (first print +0.5, 30 November); the target is the same month, one release later, so this is a pure revision question. The range −0.5 to +1.5 is open at both ends.

### Outside view

Reference class: first print → figure in the next month's release. Values are in % and changes in percentage points (pp).

| Month | First | Next release | Change |
|---|---|---|---|
| Sep 2025 | +0.2 | +0.3 | +0.1 |
| Oct 2025 | −0.3 | +0.3 | +0.6 |
| Nov 2025 | −0.6 | −0.5 | +0.1 |
| Dec 2025 | +0.1 | +1.2 | +1.1 |
| Jan 2026 | −0.9 | −1.1 (search summary only) | −0.2 |
| Feb 2026 | −0.6 | −0.3 | +0.3 |
| Mar 2026 | −2.0 | −0.3 | +1.7 |
| Apr 2026 | −0.3 | −0.4 | −0.1 |
| Jun 2026 | −0.7 (corrected from −1.1) | 0.0 | +0.7 |
| Jul 2026 | −3.4 | −3.2 | +0.2 |
| Aug 2026 | +1.3 | +1.2 | −0.1 |
| Sep 2026 | −2.0 | −1.8 | +0.2 |

Nine of these twelve were revised upward, with a median change of about +0.2 pp. From +0.5, the first print alone would point to roughly +0.7 with a wide spread. The question background calls 2026 revisions small, but its figures for months before September are only the latest change in the table, not the first revision.

### Inside view

- **The update has largely been seen already.** Destatis refreshes the series about 45 days after month-end and says those updates appear as revisions in the next press release. The Eurostat copy, updated 23 December, shows October at **+0.8** and September at −1.5. The September value matches the GENESIS figure quoted in the question. The Bundesbank copy has the same index levels (98.6 → 99.4, or +0.81%). This moves the centre from +0.5 to +0.8.
- **What can still change.** On 7 January, November data enter the seasonal adjustment and more late reports arrive. In the 30 November table, 12 of the 22 months before September 2026 moved, each by exactly 0.1 pp. The most recent month should move somewhat more.
- **Width.** I found no earlier mid-month vintage of a newest month, so I could not measure the miss of this predictor directly. I therefore set the tails wider than the 0.1 pp steps suggest. Judgemental probabilities: about 27% on +0.8 and about 60–65% on +0.7 to +0.9.

### Evidence

- 30 Nov 2026: October +0.5 real; September revised from −2.0 to −1.8 [1][2].
- 4 Dec 2026: the Eurostat release still showed Germany at +0.5 for October and −1.8 for September, so the change came afterwards [6].
- 23 Dec 2026: Eurostat database, October +0.8, September −1.5, August +1.2, all provisional [3].
- Bundesbank series, fetched 28 Dec 2026: September 98.6, October 99.4 (2021 = 100) [4].
- A new reporting sample applies from the September 2026 reporting month, retroactive to January 2026. Destatis blamed the previous year's sample change for the large October 2025 revision [1][5].
- The release calendar confirms 7 January 2027; it lists the release as No. 005 rather than 004, which does not affect resolution [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | |
| Analyst consensus for the revision | none found | 2026-12-28 | Consensus for the first print was about +1.6 [8] |

### What would change my mind

- A past case where the mid-month database value differed from the next release by 0.3 pp or more would justify wider tails.
- Evidence that the press release is built from a separate vintage from the database would pull the centre back towards +0.5.

### Sources

1. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_415_45212.html (accessed 2026-12-28)
2. https://www.destatis.de/DE/Themen/Wirtschaft/Grosshandel-Einzelhandel/Methoden/Revisionstabellen/einzelhandel-ksb.html (accessed 2026-12-28)
3. https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_trtu_m?format=JSON&geo=DE&nace_r2=G47&s_adj=SCA&unit=PCH_PRE&sinceTimePeriod=2026-01 (accessed 2026-12-28)
4. https://api.statistiken.bundesbank.de/rest/data/BBDE1/M.DE.Y.GUA1.N2G470000.A.C.I21.A?startPeriod=2026-01&detail=dataonly&format=sdmx_csv (accessed 2026-12-28)
5. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/01/PD26_004_45212.html (accessed 2026-12-28)
6. https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-04122026-ap (accessed 2026-12-28)
7. https://www.destatis.de/DE/Presse/Wochenvorschau/_inhalt.html (accessed 2026-12-28)
8. https://tradingeconomics.com/germany/retail-sales (accessed 2026-12-28)
9. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_346_45212.html (accessed 2026-12-28) — July 2026 revision
10. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_383_45212.html (accessed 2026-12-28) — August 2026 revision
11. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/03/PD26_070_45212.html (accessed 2026-12-28) — December 2025 revision
12. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/06/PD26_183_45212.html (accessed 2026-12-28) — March 2026 revision

**Question**: [What will Destatis report as the revised October 2026 real retail turnover month-on-month change in its 7 January 2027 release?](https://www.metaculus.com/questions/47348/)
**Date**: 2026-12-28
**Forecast**: Median 0.79%, IQR [0.70%, 0.88%]
**Thesis**: Destatis's mid-December update, visible in the Eurostat and Bundesbank databases, already moves October 2026 from +0.5 to +0.8, and such updates normally feed into the next press release. The remaining uncertainty is late reports and the seasonal re-estimation once November is added. The forecast is most sensitive to whether the 7 January table follows that database vintage.
