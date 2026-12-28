# What will the high discount rate be at the January 7, 2027 4-week Treasury bill auction?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47342/ |
| **Tournament** | minibench — one shot, window 2026-12-28T00:27:10Z -> 2026-12-28T03:27:10Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 4.267, IQR [4.243, 4.29] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the High Rate (discount rate, not the Investment Rate) of the 4-week bill auctioned Thursday 7 January 2027, as shown on TreasuryDirect. That bill settles 12 January and matures 9 February 2027 [3]. The last published auction is 24 December (4.165%, maturing 26 January) [1]; one more comes on 31 December, so the target is **two auctions ahead**. The FOMC decides on 27 January and a hike would take effect on 28 January, so 12 of the target bill's 28 days fall after it. The 24 December bill has none. Both range bounds (3.75 and 4.75) are open and far from plausible values. Results come in steps of 0.005.

### Outside view

**Turn of the year.** From the last December auction to the second one after it, the 4-week rate moved +3.5 bp (2017-18), -2 (2018-19), -4.5 (2023-24) and -1.5 (2024-25). In 2025-26 it moved -4 bp to the 8 January auction. The exception is 2022-23, at +54 bp, when a hike on 1 February was entering the bill's window [4]. The turn itself is therefore worth about zero, and hike coverage is what moves the rate.

**Predictor and its past misses.** Same-day 4- and 8-week auctions imply a forward rate for the 4-week bill sold four weeks later. Over 16 pairs from July to December 2026 the miss averaged -1 bp with a standard deviation of 10.6 bp [1][4]. The latest four:

| 8-week auction | Implied | Outcome | Miss |
|---|---|---|---|
| 5 Nov | 4.060 | 4.100 | +4.0 bp |
| 12 Nov | 4.205 | 4.105 | -10.0 bp |
| 19 Nov | 4.170 | 4.135 | -3.5 bp |
| 25 Nov | 4.125 | 4.165 | +4.0 bp |

For the target bill, the 10 December pair (4.200 and 4.105) implies 4.295. The remaining horizon is ten days rather than four weeks, so I use a narrower spread than 10.6 bp.

### Inside view

- **Hike premium: about +9 bp.** 25 bp × 87% × 12/28 = 9.3 bp. Added to 4.165, that gives 4.258.
- **Curve cross-check: +1 bp.** Removing the hike premium from the 6-week (4.23) and 8-week (4.295) bills leaves a base near 4.194, which points to 4.287. I move about a third of the way, because longer bills usually carry some extra yield.
- **Supply is roughly neutral.** Paydowns and a smaller $90bn offering hold the rate down; an expected January rebuild in sizes pushes it up.

A simple simulation (`model.py`, with judgemental inputs) gives a median of 4.265 and a 5–95% range of 4.195–4.33. I widened the low tail slightly.

### Evidence

- 4-week high rates: 4.100 (3 Dec), 4.105 (10 Dec), 4.135 (17 Dec), 4.165 (24 Dec) [1].
- 8-week high rates: 4.160, 4.200, 4.245, 4.295 on the same dates. The 10 December 8-week bill matures on 9 February, the same date as the target bill [1].
- Secondary market on 24 December, bank discount: 4-week 4.16, 6-week 4.23, 8-week 4.29 [2].
- November core PCE was 3.4% year over year [5].
- Year-end repo was priced near 4.34%, and J.P. Morgan saw nearly $110bn of bill paydowns (18 December) [7].
- FOMC minutes are due 30 December. The December jobs report comes on 8 January, after the auction [6][8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| CME FedWatch | 85% January hike | 2026-12-23 | via press [5] |
| Kalshi | 88% January hike | 2026-12-23 | via press; live page not retrieved [5] |
| Polymarket | about 87.5% January hike | 2026-12-24 | via press [6] |

I found no market on the auction rate itself.

### What would change my mind

- **Hike odds.** Each 10 points moves the fair rate by about 1.1 bp, so a fall to 50% would take it to roughly 4.22.
- **The 31 December auction.** That bill has 5 days after the meeting, so about 4.20–4.21 would fit this forecast. A print at or below 4.17 would point to about 4.23.

### Sources

1. TreasuryDirect auction data API — https://www.treasurydirect.gov/TA_WS/securities/auctioned?type=Bill&days=60 (accessed 2026-12-28)
2. US Treasury, daily bill rates, December 2026 — https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_bill_rates&field_tdr_date_value_month=202612 (accessed 2026-12-28)
3. US Treasury, tentative auction schedule (read via search summary) — https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.pdf (accessed 2026-12-28)
4. FiscalData auctions query, 2017–2026 — https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query (accessed 2026-12-28)
5. CEO Economy, January hike odds, 23 December — https://ceoeconomy.com/article/fed-rate-hike-odds-for-january-surge-to-85-88-after-hot-inflation-stro (accessed 2026-12-28)
6. FinancialMarkets.com, week ahead — https://www.financialmarkets.com/article/fed-minutes-a-chip-bill-deadline-and-183-billion-in-notes-close-out-2026-with-hike-bets-near-87-5-ce (accessed 2026-12-28)
7. Reuters via KFGO, year-end funding, 18 December — https://kfgo.com/2026/12/18/us-funding-markets-face-modest-year-end-stress-but-debt-ceiling-risks-loom/ (accessed 2026-12-28)
8. BLS release schedule, January 2027 — https://www.bls.gov/schedule/2027/01_sched_list.htm (accessed 2026-12-28)

**Question**: [What will the high discount rate be at the January 7, 2027 4-week Treasury bill auction?](https://www.metaculus.com/questions/47342/)
**Date**: 2026-12-28
**Forecast**: Median 4.267%, IQR [4.243%, 4.290%]
**Thesis**: The last 4-week auction cleared at 4.165% with no days after the 27 January FOMC meeting; the 7 January bill has 12 of 28, which adds about 9 bp with a hike priced near 87%. The 6- and 8-week bills point slightly higher, and the forecast is most sensitive to those hike odds and to the level of bill rates after year-end.
