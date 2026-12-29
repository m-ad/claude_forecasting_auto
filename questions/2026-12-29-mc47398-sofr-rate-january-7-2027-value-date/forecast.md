# What will the SOFR rate be for the January 7, 2027 value date?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47398/ |
| **Tournament** | minibench — one shot, window 2026-12-29T11:27:54Z -> 2026-12-29T14:27:54Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 4.17, IQR [4.156, 4.186] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the Secured Overnight Financing Rate (SOFR), in percent to two decimals, that the New York Fed publishes for the 7 January 2027 value date, due about 8:00 a.m. ET on 8 January. A later revision supersedes the first print. The latest published value is 4.22 for 24 December [1]. The target is eight fixings later: 28, 29, 30 and 31 December, then 4, 5, 6 and 7 January. So 7 January is the fourth business day of the month. Interest on reserve balances (IORB) is 4.15 [6], so the latest print is 7 basis points (bp) above it. Both bounds (4.05 and 4.30) are open. No Fed meeting falls before the target date.

### Outside view

The reference class is SOFR on the fourth business day of a month, compared with its level roughly two weeks earlier, before the month-end or year-end pressure. All values are from the New York Fed [1][2][3][4][5].

| Turn | Earlier level | Fourth business day | Change |
|---|---|---|---|
| Year-end 2018 | 2.40 (21 Dec) | 2.41 (7 Jan) | +1 bp |
| Year-end 2024 | 4.30 (20 Dec) | 4.27 (7 Jan) | -3 bp |
| Year-end 2025 | 3.68 (22 Dec) | 3.65 (7 Jan) | -3 bp |
| June 2026 | 3.61 (22 Jun) | 3.62 (7 Jul) | +1 bp |
| October 2026 | 3.90 (22 Oct) | 3.92 (5 Nov) | +2 bp |
| November 2026 | 3.92 (23 Nov) | 3.91 (4 Dec) | -1 bp |

The mean change is -0.5 bp and the mean absolute change 1.8 bp. These are six hand-picked turns, so the sample is small. Applied to 4.17 on 22 December, it points to about 4.17.

### Inside view

I keep the outside view at 4.17, 2 bp above IORB. Two considerations roughly offset, so I make no separate adjustment:

- **Lower:** year-end pressure has faded by the fourth business day in each recent case. In January 2026 SOFR went from 3.87 on 31 December to 3.65 on 7 January.
- **Higher:** Treasury plans larger bill auctions in January and is rebuilding its cash balance, and several bills settle on 7 January itself.

I set the tails wider than the past changes alone imply, with 5th to 95th percentiles of 4.13 to 4.22, because the sample is small and the year-end turn has not happened yet.

### Evidence

- Recent fixings: 4.17 (21 and 22 December), 4.19 (23 December), 4.22 (24 December) [1].
- Repo covering the year-end turn was quoted at about 4.30 to 4.35, last trade 4.32 [7]. Curvature Securities expected the premium to shrink toward 4.25 [8].
- Reserve balances averaged $2,995.7 billion and the Treasury's cash account $849.7 billion in the week to 16 December (search summary of the Fed release) [9].
- The Fed is buying about $10 billion of Treasuries between mid-December and mid-January. JPMorgan expected about $110 billion of bill redemptions in the weeks after mid-December [8].
- Treasury's November refunding statement anticipated larger bill auctions in January and a cash balance peaking near $1.025 trillion in late January [10].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-29 | hidden — bot tournament |
| Kalshi | none found | 2026-12-29 | daily SOFR series exists; page fetch failed, no price for this date |
| Polymarket | none found | 2026-12-29 | no matching market in search |
| SOFR futures | not used | 2026-12-29 | only undated, apparently stale quotes found |

### What would change my mind

The forecast is most sensitive to whether funding pressure clears after year-end. Fixings still at 4.22 or higher on 5 and 6 January would point to about 4.20. A fast drop to IORB by 5 January would point to 4.14 or 4.15.

### Sources

1. New York Fed, SOFR last 60 fixings: https://markets.newyorkfed.org/api/rates/secured/sofr/last/60.json (accessed 2026-12-29)
2. New York Fed, SOFR December 2025 to January 2026: https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2025-12-15&endDate=2026-01-20&type=rate (accessed 2026-12-29)
3. New York Fed, SOFR December 2024 to January 2025: https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2024-12-16&endDate=2025-01-17&type=rate (accessed 2026-12-29)
4. New York Fed, SOFR December 2018 to January 2019: https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2018-12-17&endDate=2019-01-18&type=rate (accessed 2026-12-29)
5. New York Fed, SOFR March to July 2026: https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2026-03-20&endDate=2026-07-15&type=rate (accessed 2026-12-29)
6. Federal Reserve implementation note, 9 December 2026, read through a search summary: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm (accessed 2026-12-29)
7. Longbridge / Zhitong Finance, 22 December 2026: https://longbridge.com/en/news/309498870 (accessed 2026-12-29)
8. BigGo Finance on year-end funding: https://finance.biggo.com/news/81ed0ae6-a6c2-440d-ba44-117a4542f684 (accessed 2026-12-29)
9. Federal Reserve H.4.1, 17 December 2026, read through a search summary: https://www.federalreserve.gov/releases/h41/20261217/ (accessed 2026-12-29)
10. US Treasury, Quarterly Refunding Statement, 4 November 2026: https://home.treasury.gov/news/press-releases/sb0678 (accessed 2026-12-29)

**Question**: [What will the SOFR rate be for the January 7, 2027 value date?](https://www.metaculus.com/questions/47398/)
**Date**: 2026-12-29
**Forecast**: Median 4.170%, IQR [4.156%, 4.186%]
**Thesis**: By the fourth business day after six past month- and year-end turns, SOFR was within 3 bp of its level about two weeks earlier, which points to about 4.17, 2 bp above the 4.15 rate on reserves. The forecast is most sensitive to whether the year-end pressure behind the 4.22 print on 24 December clears by 7 January.
