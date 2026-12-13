# What will USD1's circulating supply be on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46873/ |
| **Tournament** | minibench — one shot, window 2026-12-01T06:21:06Z -> 2026-12-01T09:21:06Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 2.1, IQR [1.86, 2.3] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to DefiLlama's `totalCirculating.peggedUSD` for USD1 (stablecoin ID 262) at the entry closest to 2026-12-11 00:00 UTC (Unix 1796947200), in billions. CoinGecko is the fallback only if DefiLlama drops USD1. Latest value [1]: **2.4426B on 2026-12-01 00:00 UTC** (Unix 1796083200). That leaves **10 daily steps** to the target. Recent daily changes: Nov 28→29 −258M, 29→30 −73M, Nov 30→Dec 1 −77M. Continuing at −75M/day gives 1.69B; at −30M/day, 2.14B; flat, 2.44B. The range is 0.5–3.5 with both bounds open.

### Outside view

The reference class is fiat-backed stablecoins in the weeks after a depeg or confidence shock. The peg came back within days for both USDT (May 2022) and USDC (March 2023), yet supply kept shrinking for weeks afterwards: USDC lost about 14% (−5.9B) in roughly a month [3]. USD1 has fallen about 37% in 30 days, and its contraction has been under way since February (peak 5.39B [1]). Over the month its average decline was about 50M/day, with some stale flat days in DefiLlama (Nov 22–27). Over 10 days the base case is a continued but slowing decline.

### Inside view

- The run is fresh: holders lost their peg on Nov 28, and the WLFI token fell more than 50% the same day.
- Direct redemption is limited to BitGo clients. Arbitrageurs who bought at a discount have already redeemed.
- Outflows of about 75M/day on each of the last two days show no sign of stopping yet.
- Political scrutiny is expected in January, and crypto is in extreme fear. Both weigh on supply.
- Upside: WLFI has made large discretionary mints before (+205M in Aug 2025; Binance promotions [4]). A stabilising mint or a partner inflow could hold supply flat or lift it.
- More pressure in the last 72 hours [7]:
  - On Nov 28, Justin Sun publicly urged exchanges to delist USD1.
  - About $91–105M of USD1 lent on Dolomite is frozen.
  - WLFI hit a record low ($0.012) on Nov 30.
  - About 87–93% of USD1 sat in Binance wallets as of Feb 2026 [8], so a single venue's decision dominates flows.
- I assume the outflow decays from about 75M/day to about 20M/day, which gives a median near 2.10B. The lower tail is fattened for a renewed run.
- The tails are wide in both directions:
  - a renewed run, or large holders such as an exchange treasury exiting, could take supply to about 1.5B;
  - a stop to redemptions plus a modest mint could put it at 2.5B or above.

### Evidence

- DefiLlama series, fetched 2026-12-01 [1]:
  - Nov 17: 2.985B
  - Nov 21: 2.856B
  - Nov 22–27: 2.847–2.851B (partly stale)
  - Nov 28: 2.851B
  - Nov 29: 2.592B
  - Nov 30: 2.519B
  - Dec 1: 2.443B
- Mid-November reporting: supply fell 11% in a week to below 3B. October's redemption wave was about $400M, mostly through BitGo [2].
- I found no December 2026 news of new mints or of outflows stopping (searches 2026-12-01).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-01 | no USD1 supply market |

### What would change my mind

- Daily DefiLlama changes in the first days of December. A return to about 0 would point to a median of about 2.4B; continued drops of more than 75M/day would point to about 1.7B.
- Any announcement of a large mint or exchange integration by WLFI, or of a large holder exiting.

### Sources

1. DefiLlama stablecoin chart API, USD1 (ID 262), https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=262 (accessed 2026-12-01)
2. Cointelegraph, "World Liberty USD1 stablecoin market cap drops $400 million", https://cointelegraph.com/news/world-liberty-usd1-stablecoin-market-cap-drops-400-million (accessed 2026-12-01)
3. The Block, "USDC supply stabilizes following Silicon Valley Bank woes", https://www.theblock.co/post/225635/usdc-stablecoin-supply-stabilizes (accessed 2026-12-01)
4. CoinMarketCap Academy, "USD1 Supply Jumps 9% as World Liberty Mints $205M", https://coinmarketcap.com/academy/article/usd1-supply-jumps-9percent-as-world-liberty-mints-dollar205m (accessed 2026-12-01)
5. edgeX news, "USD1 Stablecoin Supply Falls 11% in a Week to Below $3 Billion", https://pro.edgex.exchange/en-US/news/article/usd1-stablecoin-supply-drops-11-below-3-billion (accessed 2026-12-01)
6. Decrypt, "Tether supply plummeted $7.4B amid depegging concerns", https://decrypt.co/100648/tether-supply-plummeted-8b-depegging-concerns-terra-collapse-glassnode (accessed 2026-12-01)
7. CNBC, "Trump-backed World Liberty had a $105 million crypto pool that now leaves lenders with almost nothing", https://www.cnbc.com/2026/11/30/world-liberty-crypto-pool-lender-withdrawal-crunch.html (accessed 2026-12-01; search snippet); Crypto Briefing, "Justin Sun accuses World Liberty Financial of investor fraud", https://cryptobriefing.com/justin-sun-accuses-world-liberty-financial-fraud/ (accessed 2026-12-01; search snippet)
8. crypto.news, "Binance Trump USD1 stablecoin concentration", https://crypto.news/binance-trump-usd1-stablecoin-concentration-2026/ (accessed 2026-12-01; search snippet)

**Question**: [What will USD1's circulating supply be on December 11, 2026?](https://www.metaculus.com/questions/46873/)
**Date**: 2026-12-01
**Forecast**: Median 2.10 B USD1, IQR [1.86, 2.30] B USD1
**Thesis**: DefiLlama shows 2.443B at Dec 1 00:00 UTC, after a post-depeg run of about 75M/day. Past stablecoin depegs (USDC 2023, USDT 2022) kept shrinking for weeks after the peg returned. Justin Sun's delisting call and the frozen Dolomite pool add pressure, so I project a continued but decaying outflow over the 10 days. The forecast is most sensitive to whether redemptions stop or a discretionary WLFI mint arrives.

## Resolution — 2026-12-13

Resolved **2.097** (synced from the Metaculus API). The bot's forecast was 2.1 [1.86, 2.3]. Official spot peer score: +16.90.
