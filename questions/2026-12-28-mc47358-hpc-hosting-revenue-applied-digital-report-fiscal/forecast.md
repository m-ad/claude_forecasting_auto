# What HPC Hosting revenue will Applied Digital report for fiscal Q2 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47358/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:37:29Z -> 2026-12-28T09:37:29Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 250, IQR [213, 287] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to total HPC (high-performance computing) Hosting revenue, in $ million, as stated in Applied Digital's fiscal Q2 2027 earnings release, due after the close on January 7, 2027. The total is base rent + tenant fit-out + tenant recoveries. Bitcoin hosting and ChronoScale are excluded, and there are no non-GAAP adjustments. The last published quarter ended August 31, 2026 and the target quarter is the next one (September 1 – November 30, 2026), so this is one period ahead. Last value: 65.8 + 183.5 + 13.3 = 262.6. The question range is 100–330 with both bounds open, so values outside it are possible.

### Outside view

The reference class is this segment's own quarterly history. Fit-out (building work billed to the tenant at a margin of about 4%) drives the variance.

| Quarter ended | Fit-out ($M) | Change from prior quarter ($M) |
|---|---|---|
| Aug 2025 | 26.3 | — |
| Nov 2025 | 73.0 | +47 |
| Feb 2026 | 18.9 | −54 |
| May 2026 | 152.4 | +134 |
| Aug 2026 | 183.5 | +31 |

"Same as last quarter" has therefore missed by 31 to 134, with a median miss of about 50. That is only four cases, so the interval needs to be wide. Analyst consensus for total revenue has been too low in each of the last five quarters, mostly because it leaves out fit-out.

### Inside view

- **Base rent, about $99M.** Last quarter averaged 150 MW in service (100 in June, 175 in July–August) and earned $65.8M, or $0.44M per MW. This quarter averages 225 MW (175 in September, 250 in October–November). The first 25 MW at Polaris Forge 2 arrived on November 24 and adds under $1M.
- **Recoveries, about $19M,** at $0.08–0.09M per MW.
- **Fit-out, about $130M, with a plausible range of $45–240M.** The 10-Q's customer table gives a clue to the split. Customer C (11% of $341.9M = $38M) matches the bitcoin hosting segment ($37.8M). Customers A (56%, $191M) and B (21%, $72M) together equal HPC Hosting revenue ($263M against $262.6M).
  - My inference is that A is CoreWeave: $79M of rent and recoveries plus about $112M of fit-out. B is then the Polaris Forge 2 hyperscaler, which paid no rent yet, so its $72M was all fit-out.
  - Polaris Forge 2 fit-out was therefore already running at about $72M a quarter before its first hall was delivered. Work continued through this quarter: one 25 MW hall was finished and 50 MW more was moving into fit-out. I assume about $85M.
  - CoreWeave fit-out should fall sharply, because Building 2 was completed on October 1. I assume about $45M for the tail of that job and early work on Building 3.
- **Total:** 99 + 19 + 130 ≈ 248, which I round to a median of 250. The width is a judgement based on the past quarterly changes above, not a model output.

### Evidence

- 2026-10-07: Q1 FY2027 HPC Hosting revenue was $262.6M: rent 65.8, fit-out 183.5, recoveries 13.3 [1].
- 2026-08-31: deferred revenue was $39.3M, up from $4.7M, mainly advance billings for fit-out and power. It is typically recognised shortly after quarter-end. Contract assets were $103.1M, up from $43.1M [2].
- 2026-10-01: the second 75 MW of Building 2 entered service. Building 3 (150 MW) is due in calendar 2027 [1][2].
- 2026-11-24: the first 25 MW hall at Polaris Forge 2 was fitted out and ready for service. The other 50 MW of that phase "can now advance through fit-out and customer delivery" [3].
- 2026-10-07 call: no guidance on next-quarter fit-out. The CEO said fit-out has become "a larger dollar amount for our customers" [4].
- 2026-09-08: a company post said fit-out was under way at Polaris Forge 1. A search summary places it in Building 3, but I could not open the post to confirm [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | — |
| Equibles Research | HPC Hosting $198.6M (rent 100.4, fit-out 80.0, recoveries 18.2) | 2026-12-15 | Fit-out scenarios of $20M, $80M and $160M; assumes about $41M from Polaris Forge 2 [5] |
| Analyst consensus | $162.1M total company revenue (range 118.8–199.8) | 2026-12-10 | Was $124.6M before last quarter's $341.9M [5] |
| Polymarket / Kalshi | none found | 2026-12-28 | — |

### What would change my mind

The forecast is most sensitive to whether Customer B's $72M really was Polaris Forge 2 fit-out. If it was not, or if that work was mostly finished by August, fit-out drops toward $60–80M and the total toward $180–200M. If Building 3 fit-out was already at scale this autumn, the total would exceed $300M.

### Sources

1. https://ir.applieddigital.com/news-events/press-releases/detail/163/applied-digital-reports-fiscal-first-quarter-2027-results (accessed 2026-12-28)
2. https://ir.applieddigital.com/sec-filings/all-sec-filings/content/0001144879-26-000059/0001144879-26-000059.pdf (accessed 2026-12-28)
3. https://www.stocktitan.net/news/APLD/applied-digital-achieves-initial-25-mw-ready-for-service-in-harwood-ojd7ypupdxtu.html (accessed 2026-12-28)
4. https://www.fool.com/earnings/call-transcripts/2026/10/08/applied-digital-apld-q1-2027-earnings-call-transcript/ (accessed 2026-12-28)
5. https://equibles.com/research/applied-digital-apld-q2-fy27-earnings-preview-and-forecast (accessed 2026-12-28)
6. https://x.com/APLDdigital/status/2097356306395087201 (accessed 2026-12-28; fetch failed)
7. https://ir.applieddigital.com/news-events/press-releases/detail/159/applied-digital-reports-fiscal-fourth-quarter-and-full-year (accessed 2026-12-28)
8. https://finance.yahoo.com/markets/stocks/articles/applied-digital-q3-earnings-call-221321446.html (accessed 2026-12-28)

**Question**: [What HPC Hosting revenue will Applied Digital report for fiscal Q2 2027?](https://www.metaculus.com/questions/47358/)
**Date**: 2026-12-28
**Forecast**: Median $250M, IQR [$213M, $287M]
**Thesis**: Base rent and recoveries should reach about $118M on 225 MW of average capacity, so tenant fit-out decides the outcome. The 10-Q customer table suggests Polaris Forge 2 fit-out was already about $72M last quarter, which should partly offset the end of CoreWeave's Building 2 work and keep fit-out near $130M, above the $80M Equibles assumes. The forecast is most sensitive to that reading of the customer table.
