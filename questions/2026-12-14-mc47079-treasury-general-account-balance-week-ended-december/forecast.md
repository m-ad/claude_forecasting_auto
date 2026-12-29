# What will the Treasury General Account balance be for the week ended December 23, 2026, as reported in the H.4.1 released December 24, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47079/ |
| **Tournament** | minibench — one shot, window 2026-12-14T06:29:25Z -> 2026-12-14T09:29:25Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 835, IQR [800, 868] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the Wednesday level (not the week average) of "U.S. Treasury, General Account" in Table 1 of the Fed's H.4.1 for the week ended Wednesday, December 23, 2026. That release comes out on Thursday, December 24. The value is in $bn: 823,025 million resolves as 823.025. The bounds of 600–1,200 are open. The H.4.1 Wednesday figure equals the Daily Treasury Statement close for that date. Arithmetic: the last published Wednesday is December 9, 2026, at 823.0. The target is exactly 2 weeks, or 14 days, later. Between the two dates comes the December 15 (Tuesday) corporate estimated-tax date plus the mid-month coupon settlement. The question closes before any of those flows are known.

### Outside view

The reference class is the change from the second Wednesday of December to the Wednesday about 2 weeks later, December 20–25, in each of the last 4 years (FRED WDTGAL [1]):

| Year | Pre-tax Wed | Target-like Wed | Change |
|---|---|---|---|
| 2025 | Dec 10: 805.8 | Dec 24: 801.5 | −4 |
| 2024 | Dec 11: 711.4 | Dec 25: 735.0 | +24 |
| 2023 | Dec 6: 667.7 / Dec 13: 630.6 | Dec 20: 732.7 | +65 / +102 |
| 2022 | Dec 7: 410.9 | Dec 21: 434.9 | +24 |

The median change is about +24 and the spread runs from −4 to about +100. The mid-month tax bump (Dec 17, 2025: +56; Dec 18, 2024: +93) mostly unwinds by the following Wednesday. Treasury's planning assumption for end-December was not far off in recent years: 2025 assumed 850 and came in at 873. The pre-Christmas Wednesday usually sits below the December 31 level (2025: 802 vs 873).

### Inside view

- Start from Dec 9 at 823. A Kalshi/Public contract implied a Dec 11 balance of about 815 (>800 at ~75–85%, >825 at ~17–32%) [4]. The base is therefore about 815–823.
- Treasury is cutting short-bill auction sizes in December around the tax receipts and will raise them in January [3]. That limits how far the tax inflow can build the balance, which favours a moderate rise.
- Treasury expects about 850 at end-December [2], and December 31 tends to sit above the December 23 level.
- Median: 835 (+12 vs Dec 9).
- IQR [800, 868] covers roughly half the historical changes (−4…+100) applied to the base. The tails go to 735 and 935 (p5/p95), because two-week moves of ±100 happen (Dec 2–9, 2026 alone was −122).

The recent years carry more weight than 2022–23, because 2024–25 came under the Fed's current regime of ending runoff and buying bills for reserve management.

### Evidence

- TGA Wednesday levels: Dec 2, 2026 at 944.7 and Dec 9, 2026 at 823.0. DTS closes: Nov 30 at 1,031.8, Dec 8 at 860.6 (question text; FRED [1], retrieved 2026-12-14).
- Treasury Nov 2, 2026 borrowing estimate assumes an $850bn end-December cash balance [2].
- Refunding statement: shorter-dated bill sizes are cut during December, then raised in January [3].
- End-December 2025 came in at 873 vs the 850 assumed [5].
- No DTS for Dec 10–11, 2026 could be retrieved (PDF returned 503).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| Kalshi / Public (Dec 11 DTS balance) | >800: ~75–86%, >825: ~17–32% | 2026-12-14 snapshot | implies Dec 11 ≈ 815; no Dec 23 market found |
| Treasury guidance | 850 end-Dec | 2026-11-02 | planning assumption |

### What would change my mind

- The size of the December 15 tax and coupon-settlement inflow, and how fast it drains. A strong corporate-tax take with continued bill paydowns could keep the balance near 880–900 into Dec 23.
- A large bill paydown or heavy pre-holiday outlays could push it to the mid-700s.

### Sources

1. FRED, WDTGAL weekly Wednesday TGA level — https://fred.stlouisfed.org/series/WDTGAL (accessed 2026-12-14)
2. U.S. Treasury, Marketable borrowing estimates, Nov 2, 2026 — https://home.treasury.gov/news/press-releases/sb0675 (accessed 2026-12-14)
3. U.S. Treasury, Quarterly refunding statement, Nov 4, 2026 — https://home.treasury.gov/news/press-releases/sb0678 (accessed 2026-12-14)
4. Public.com, US Treasury cash balance on December 11, 2026 — https://public.com/prediction-markets/us-treasury-cash-balance-on-december-11-2026-sm0ym66 (accessed 2026-12-14)
5. Kitco/Reuters, Treasury trims Q1 borrowing outlook as larger cash balance offsets weaker flows — https://www.kitco.com/news/off-the-wire/2026-02-02/us-treasury-trims-q1-borrowing-outlook-larger-cash-balance-offsets (accessed 2026-12-14)
6. Federal Reserve, December 2026 calendar — https://www.federalreserve.gov/newsevents/2026-december.htm (accessed 2026-12-14)
7. Daily Treasury Statement Dec 11, 2026 — https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20261211.pdf (accessed 2026-12-14; fetch failed)

**Question**: [What will the Treasury General Account balance be for the week ended December 23, 2026, as reported in the H.4.1 released December 24, 2026?](https://www.metaculus.com/questions/47079/)
**Date**: 2026-12-14
**Forecast**: Median 835 $bn, IQR [800 $bn, 868 $bn]
**Thesis**: In 2022–2025 the TGA moved −4 to +100bn (median about +24) from the second Wednesday of December to the pre-Christmas Wednesday. The mid-December tax bump mostly unwinds by then. Applied to the Dec 9 level of 823 and anchored by Treasury's 850 end-December guidance, that gives about 835. The forecast is most sensitive to how much of the Dec 15 tax and settlement inflow is still in the account on Dec 23.

## Resolution — 2026-12-29

Resolved **872.5** (synced from the Metaculus API). The bot's forecast was 835 [800, 868]. Official spot peer score: +14.03.
