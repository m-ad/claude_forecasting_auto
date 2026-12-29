# Will TD SYNNEX's fiscal Q4 2026 GAAP gross margin be below 6.50%?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47374/ |
| **Tournament** | minibench — one shot, window 2026-12-28T15:34:14Z -> 2026-12-28T18:34:14Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 64.0%, IQR [54.0%, 73.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

YES if the consolidated GAAP "Gross margin" percentage in TD SYNNEX's fiscal Q4 2026 earnings release (quarter September to November 2026, due January 7, 2027 before the market opens) is below 6.50%. A printed 6.50% resolves NO. The last published quarter is fiscal Q3 (June to August 2026) at 6.61%, so the target is one quarter ahead and margin must fall by 12 basis points (bp, hundredths of a percentage point) or more. A typical quarterly move is 24 bp. At the revenue guidance midpoint of $22.2B, the threshold equals gross profit of $1,443M, against $1,425M in Q3.

### Outside view

The reference class is TD SYNNEX's own quarter-on-quarter change in gross margin.

- **Size of moves:** over 14 changes from Q2 FY23 to Q3 FY26, the mean absolute change is 24 bp and the root-mean-square is 27.5 bp.
- **Q3 to Q4 only (n = 3):** +11 bp in FY23, +3 bp in FY24 and -35 bp in FY25. One of three fell by 12 bp or more.
- **Base rate:** with no drift, a fall of at least 12 bp has a probability of about 33-35%.

Gross margin can be split into gross profit per dollar of gross billings, divided by the share of billings that becomes revenue. The rest is "netted": third-party costs are deducted before revenue is reported, so less netting means a lower margin percentage. Netting guidance at the midpoints has been a fair predictor:

| Quarter | Guided netting | Actual | Miss |
|---|---|---|---|
| Q4 FY25 | 28.1% | 28.6% | +0.5 pt |
| Q1 FY26 | 33.2% | 33.4% | +0.2 pt |
| Q2 FY26 | 34.3% | 32.2% | -2.1 pt |
| Q3 FY26 | 32.9% | 32.3% | -0.6 pt |
| **Q4 FY26** | **30.4%** | ? | |

### Inside view

- **Less netting (+30 points).** The CFO guided to netting of "approximately 30%", against 32.3% in Q3. If gross profit stays at 4.48% of billings, margin falls to about 6.44%. Staying at or above 6.50% would need gross profit of about 4.52% of billings, or more netting than guided. The same shift happened last year, when netting fell from 31.1% to 28.6% and margin fell 35 bp.
- **Peer guidance (+3 points).** Ingram Micro's December-quarter guidance implies a margin of about 6.1-6.2%, down from 6.55%.
- **Profit guidance (-3 points).** Net income guidance, with overhead costs near the Q3 level, implies a margin of about 6.5-6.6%. That is a rough estimate and depends on the overhead assumption.

A simple simulation (`model.py`) with gross profit at 4.47% ± 0.12 of billings and netting at 30.6% ± 1.1 gives a median margin of 6.44% and a 61% chance of landing below 6.50%. The chance is 35% if netting stays at 32%, 42% if gross profit recovers to 4.55% of billings, and 78% if mix worsens to 4.40%. These input spreads are my judgement. I settle at 64%, slightly above the central run, because gross profit per dollar of billings has fallen for four straight quarters.

### Evidence

- Q3 FY26: revenue $21,558M, gross profit $1,425M, margin 6.61%, netting 32.3%. Q4 guidance: revenue $21.8-22.6B, netted costs $9.6-9.8B, billings $31.4-32.4B [1].
- Gross profit as a share of billings: 4.97%, 4.91%, 4.86%, 4.64%, 4.48% from Q3 FY25 to Q3 FY26 [3].
- PCs and other endpoint products are netted at only about 10%, against 41% for Advanced Solutions and 46% for Hyve. Last year endpoint billings rose from $8.9B in Q3 to $10.3B in Q4, which lowers total netting [3].
- The CFO expects Hyve billings to rise again in Q4. He attributed the Q3 margin fall to large infrastructure deals and an AI server program, and said Hyve margins have stabilized, with new programs "neutral to accretive" [2].
- On the Q2 call, inventory gains from rising prices were put at 5-10 bp of Distribution margin and described as likely to dissipate [7].
- Ingram Micro: Q3 margin 6.55%; Q4 guidance is gross profit of $1,075-1,115M on sales of $17.5-17.9B [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Polymarket, Kalshi | none found | 2026-12-28 | no market on this report surfaced |
| Analyst consensus | EPS about $6.01, revenue about $22.25B | late December 2026 | search snippet only, page not opened; no gross margin consensus found |

### What would change my mind

- **Netting.** If it stays near 32%, as in the last two quarters, NO becomes the more likely outcome.
- **Product mix.** A richer mix of software and networking, or further inventory gains from memory prices, could lift gross profit above 4.52% of billings. A large beat driven by servers and PCs would push the other way.

### Sources

1. TD SYNNEX Q3 FY26 earnings release — https://www.sec.gov/Archives/edgar/data/0001177394/000162828026063314/ex991-fy26q3pressrelease.htm (accessed 2026-12-28)
2. TD SYNNEX Q3 FY26 earnings call transcript — https://s21.q4cdn.com/109490932/files/content_files/TD-SYNNEX-Corporation-Q3-2026-Earnings-Call-Sep-24-2026.pdf (accessed 2026-12-28)
3. TD SYNNEX Q3 FY26 supplemental financials — https://s21.q4cdn.com/109490932/files/content_files/FQ326-SNX-Supplemental-Financial-vFinal.pdf (accessed 2026-12-28)
4. TD SYNNEX Q2 FY26 earnings release — https://www.sec.gov/Archives/edgar/data/0001177394/000162828026045349/ex991-fy26q2pressrelease.htm (accessed 2026-12-28)
5. TD SYNNEX Q1 FY26 earnings release — https://www.sec.gov/Archives/edgar/data/1177394/000162828026022204/ex991-fy26q1pressrelease.htm (accessed 2026-12-28)
6. TD SYNNEX Q4 FY25 earnings release — https://www.sec.gov/Archives/edgar/data/1177394/000162828026001271/ex991-fy25q4pressrelease.htm (accessed 2026-12-28)
7. TD SYNNEX Q2 FY26 earnings call transcript — https://s21.q4cdn.com/109490932/files/doc_financials/2026/q2/TD-SYNNEX-Corporation-Q2-2026-Earnings-Call-vFinal.pdf (accessed 2026-12-28)
8. Ingram Micro Q3 2026 earnings release — https://www.sec.gov/Archives/edgar/data/0001897762/000162828026068232/earningsreleaseq326.htm (accessed 2026-12-28)
9. TD SYNNEX Q3 FY25 earnings release — https://www.sec.gov/Archives/edgar/data/1177394/000162828025042687/ex991-fy25q3pressrelease.htm (accessed 2026-12-28)
10. TD SYNNEX Q4 FY24 earnings release — https://www.sec.gov/Archives/edgar/data/1177394/000117739425000002/ex991-fy24q4pressrelease.htm (accessed 2026-12-28)

**Question**: [Will TD SYNNEX's fiscal Q4 2026 GAAP gross margin be below 6.50%?](https://www.metaculus.com/questions/47374/)
**Date**: 2026-12-28
**Forecast**: Median 64.0%, IQR [54.0%, 73.0%]
**Thesis**: Quarterly margin moves average 24 bp, so a 12 bp fall from 6.61% starts near one in three. Guidance for less netting (about 30% of billings, against 32.3% in Q3) implies a margin near 6.44% if gross profit per dollar of billings holds. The forecast is most sensitive to actual Q4 netting.
