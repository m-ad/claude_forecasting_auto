# Will US spot bitcoin ETFs record more than $400 million in net outflows on 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46888/ |
| **Tournament** | minibench — one shot, window 2026-12-01T14:19:02Z -> 2026-12-01T17:19:02Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 20.0%, IQR [14.0%, 28.0%] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

YES if Farside's BTC ETF flow table shows a Total for the 10 Dec 2026 row more negative than −400.0 ($m), i.e. a single-day aggregate net outflow above $400M across the twelve US spot bitcoin ETFs. Fallback is SoSoValue "Daily Total Net Inflow" if Farside is incomplete or inaccessible. Exactly −400.0 or anything smaller, or any inflow, resolves NO. 10 Dec 2026 is a Thursday and a normal trading day, so the target is one session, seven trading sessions after the last reported value (27 Nov: −389.0, just short of the bar). Latest known November average: −$304M/day; 4 of the last 8 listed sessions exceeded −$400M (19, 20, 23, 25 Nov).

### Outside view

The reference class is single-day aggregate flows in 2024–2026. Across that history, days with outflows above $400M are rare, a few percent of sessions. Even in heavy-outflow months (Feb 2025, Nov 2025) they made up perhaps 10–20%. The current regime is the most extreme on record: November 2026 was −$5.78B over 19 sessions, and the recent run was about 4/8 sessions beyond −$400M. Outflow regimes have faded after record months, though. December 2025, which followed the then-record November 2025, saw only −$1.09B for the whole month. Blending a regime-persistence rate (~30–40%) with a mean-reversion rate (~5–10%) gives a base of roughly 15–20%.

### Inside view

- **Up:** BTC is deep in a bear market (~$59.2k on 30 Nov, cycle low $55.5k on 21 Nov) with eight straight outflow sessions. The 10 Dec session follows the 9 Dec FOMC decision and coincides with the November CPI release. A hawkish surprise or a hot CPI print would make a large redemption day likely.
- **Down:** Seven sessions of mean reversion. Record-outflow months have historically been followed by calmer months. The bar sits above the November daily mean (−$304M), so even if outflows continue, a typical day misses it. A dovish outcome could flip flows to inflows.

The net is ~20%.

### Evidence

- November 2026 dailies and regime figures come from the question text, which cites Farside and SoSoValue [1].
- Farside and SoSoValue both returned HTTP 403 today [2][3].
- 2025 analog: record November 2025 outflows ($3.48B) ended with late-month inflows, and December 2025 outflows were only −$1.09B [4][5].
- No December 2026 coverage was found.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi | no ETF daily-flow market found | 2026-12-01 | BTC price ladders stale [6] |

### What would change my mind

- **Toward YES:** BTC breaking below the $55.5k cycle low before 10 Dec, or continued −$400M+ days in early December.
- **Toward NO:** Flows turning positive in the first week of December, as happened at the end of November 2025.

### Sources

1. Metaculus question text, https://www.metaculus.com/questions/46888/ (accessed 2026-12-01)
2. Farside BTC ETF flows, https://farside.co.uk/btc/ (accessed 2026-12-01; fetch failed)
3. SoSoValue US BTC spot ETF, https://sosovalue.com/assets/etf/us-btc-spot (accessed 2026-12-01; fetch failed)
4. The Block, Nov 2025 spot bitcoin ETF outflows, https://www.theblock.co/post/380847/spot-bitcoin-etf-outflow-november (accessed 2026-12-01)
5. Yahoo Finance, "Bitcoin ETFs lose record $4.57 billion in two months", https://finance.yahoo.com/news/bitcoin-etfs-lose-record-4-074537244.html (accessed 2026-12-01)
6. CryptoSlate Polymarket mirror, https://cryptoslate.com/predictions/market/will-bitcoin-reach-200000-by-december-31-2026-752-232-389/ (accessed 2026-12-01)

**Question**: [Will US spot bitcoin ETFs record more than $400 million in net outflows on 10 December 2026?](https://www.metaculus.com/questions/46888/)
**Date**: 2026-12-01
**Forecast**: Median 20.0%, IQR [14.0%, 28.0%]
**Thesis**: Days with outflows above $400M are rare overall but made up about half of late-November 2026 sessions in a record outflow regime. Outflow streaks after record months have historically faded (Dec 2025), and the bar sits above November's −$304M daily mean. The FOMC decision and CPI release around 10 Dec add variance, and the forecast is most sensitive to whether the outflow regime persists into December.

## Resolution — 2026-12-13

Resolved **no** (synced from the Metaculus API). The bot's forecast was 20.0% [14.0%, 28.0%]. Official spot peer score: +20.92.
