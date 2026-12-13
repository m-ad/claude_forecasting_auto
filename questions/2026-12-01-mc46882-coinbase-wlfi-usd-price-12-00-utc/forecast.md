# What will the Coinbase WLFI/USD price be at 12:00 UTC on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46882/ |
| **Tournament** | minibench — one shot, window 2026-12-01T09:47:13Z -> 2026-12-01T12:47:13Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 0.0126, IQR [0.0101, 0.0157] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The value is the "open" (4th element) of Coinbase Exchange's WLFI-USD one-hour candle stamped 2026-12-11 12:00:00 UTC. Fallbacks: Binance WLFIUSDT 12:00 open if Coinbase is delisted or suspended/limit-only that hour; the prior candle's close if no trades occur; CoinGecko after that. Arithmetic: the latest Coinbase candle (2026-12-01 10:00 UTC) opened at $0.01323, and the target is about 10.1 days (242 hours) later. Range $0.002–$0.05, both ends open. The all-time low is ~$0.0123 (Nov 30). The disclosed liquidation levels sit at $0.0085 (AI Financial loan, a Bitquery estimate) and ~$0.0063 (World Liberty's own position, later estimated nearer $0.003). Those are −36% and −52% from the current price. A Coinbase delisting would only move resolution to Binance, which trades at essentially the same price, so it changes little mechanically.

### Outside view

A random walk from the last price, $0.0132. WLFI is in a crash regime: −65% in a week, and Coinbase hourly candles swing 3–12% (e.g. 01:00–03:00 UTC Dec 1, $0.0129 → $0.0156 → $0.0148). I take daily volatility at ~9–11% in log terms, or ~150–200% annualised, above the 90–110% that Amberdata reported for major altcoins in crash weeks [7]. Over 10 days that gives a log σ ≈ 0.30–0.35, plus fat tails. Past misses: I found fewer than three comparable predictor/outcome cases, so I widened. The 2026 trend runs strongly down ($0.080 Apr → $0.055 Aug → $0.036 Nov 27 → $0.013 Dec 1) [5].

### Inside view

- **Downside:** WLFI has been in a persistent downtrend. Related wallets are still selling ETH and SOL [6], and the AI Financial loan is liquidatable near $0.0085 [4]. Political scrutiny is building [8]. I shade the median about 5% below the last print, to $0.0126. That is one adjustment.
- **Upside:** Funding is deeply negative and open interest is large against the market cap (~$140M vs ~$400M), which makes a squeeze possible (a Feb 2026 precedent [9]). The project keeps defending its collateral, and no exchange has acted on Justin Sun's delisting call [3].
- **Distribution:** lognormal-ish, σ ≈ 0.33 at the quartiles, widening to ~0.40 in the 5/95 tails. Percentiles: p5 0.0065, p10 0.0080, p25 0.0101, p50 0.0126, p75 0.0157, p90 0.0200, p95 0.0243.

### Evidence

- **Coinbase 1h candles [1]** (fetched 2026-12-01 ~10:10 UTC): 10:00 open 0.01323; 09:00 open 0.01344; 02:00 high 0.01561; Nov 30 16:00 low 0.01228.
- **The crash [2][3]:** a >50% fall on Nov 28 was driven by the Dolomite loan. World Liberty sold ETH, consolidated collateral and cut its liquidation price to ~$0.0063. The Dolomite USD1 pool was drained.
- **Bitquery [4]:** the AI Financial $28M loan becomes liquidatable at ~$0.0085, not yet executed. World Liberty's threshold was later estimated at ~$0.0030.
- **Dec 1 reports [6][8]:** price ~$0.013–0.0138; wallets sold $8.4M of ETH and SOL; TD Cowen expects Democratic investigations.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi | none found | 2026-12-01 | no WLFI price market |

### What would change my mind

- **Upward:** a decisive short squeeze, or a buyback or treasury announcement.
- **Downward:** a break below $0.0085 that triggers the AI Financial liquidation, or an exchange delisting cascade (Binance/Coinbase acting on the delisting calls), which would push the price toward $0.006 or lower.

### Sources

1. https://api.exchange.coinbase.com/products/WLFI-USD/candles?granularity=3600 (accessed 2026-12-01)
2. https://www.theblock.co/news/defi/2026-11-28-wlfi-plunges-to-record-low-as-trump-backed-project-props-up-loan-on-protocol-co-founded-by-its-cto-447602 (accessed 2026-12-01)
3. https://www.nacionale.com/en/articles/will-wlfi-be-delisted-justin-sun-world-liberty-usd1-binance-crash (accessed 2026-12-01)
4. https://www.bitquery.io/investigations/usd1-dolomite-pool-stuck-lenders (accessed 2026-12-01)
5. https://www.coindesk.com/markets/2026/04/10/trump-backed-wlfi-token-drops-12-to-record-lows-after-team-defends-multi-million-lending-position (accessed 2026-12-01)
6. https://www.thecoinrepublic.com/2026/12/01/wlfi-price-near-0013-as-wallets-sell-84m-in-eth-and-sol-today/ (accessed 2026-12-01)
7. https://blog.amberdata.io/crypto-markets-in-capitulation-as-volatility-and-fear-spike (accessed 2026-12-01)
8. https://theblock.co/news/business/2026-11-30-td-cowen-democrats-investigate-world-liberty-financial-wlfi-clarity-act-448119 (accessed 2026-12-01)
9. https://decrypt.co/358382/wlfi-jumps-double-digits-ahead-of-mar-a-lago-world-liberty-forum (accessed 2026-12-01)

**Question**: [What will the Coinbase WLFI/USD price be at 12:00 UTC on December 11, 2026?](https://www.metaculus.com/questions/46882/)
**Date**: 2026-12-01
**Forecast**: Median 0.0126 $, IQR [0.0101 $, 0.0157 $]
**Thesis**: A random walk from Coinbase's $0.0132 print (10:00 UTC Dec 1), with crash-regime volatility (log σ ≈ 0.33 over 10 days) and a slight downward tilt for the persistent downtrend, the ongoing treasury selling and the $0.0085 AI Financial liquidation overhang. The forecast is most sensitive to whether $0.0085 breaks (a cascade) or crowded shorts get squeezed.

## Resolution — 2026-12-13

Resolved **0.00675** (synced from the Metaculus API). The bot's forecast was 0.0126 [0.0101, 0.0157]. Official spot peer score: -0.11.
