# What will Deribit's ETH-USD delivery price be on 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47072/ |
| **Tournament** | minibench — one shot, window 2026-12-14T03:56:26Z -> 2026-12-14T06:56:26Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 1465, IQR [1350, 1605] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the `delivery_price` in the record dated `2026-12-25` from Deribit's `get_delivery_prices?index_name=eth_usd` endpoint. That value is the time-weighted average of Deribit's ETH-USD index from 07:30 to 08:00 UTC on 25 Dec 2026, in USD per ETH. The range runs from $600 to $2,500 and both bounds are open. Arithmetic: the latest index reading is $1,472.53 at about 04:10 UTC on 14 Dec [1]. Settlement is about 11.2 days later (268 h), which is 0.0306 years. At the 73.9% at-the-money implied volatility for the 25 Dec expiry [3], one standard deviation is 0.739 × √0.0306 = 12.9% in log terms, or about ±$190.

### Outside view

The reference class is crypto prices over an 11-day horizon, where the best predictor is a driftless random walk from spot with volatility taken from options. Recent Deribit delivery prices [1]:

| Date | Price |
|---|---|
| 4 Dec | 1547.55 |
| 5 Dec | 1408.86 |
| 6 Dec | 1395.16 |
| 11 Dec | 1437.51 |
| 12 Dec | 1459.85 |
| 13 Dec | 1492.61 |

The month before the question opened saw a fall of about 30%, from $2,048 to $1,437. Realised 30-day volatility is about 79%. DVOL (Deribit's implied-volatility index) spiked to 135 on 4 Dec, then fell back to about 76 [3]. Over a horizon of about two weeks, ETH returns are still mildly fat-tailed [6]. The tails are therefore wider than a normal distribution and the IQR is slightly tighter.

### Inside view

I keep the median near spot at $1,465, a small shading for the lognormal median and the recent downtrend. Arguments on each side roughly cancel:

- **Lower:** a bear trend, a Fed that is hiking, and "one more leg lower" calls with targets at $1,100–1,250 [5].
- **Higher:** extreme fear (Fear & Greed index at 3–10), oversold RSI (Relative Strength Index), ETF inflows resuming on 9–10 Dec [4], and ETH holding up better than BTC [7].

For the width, I used an effective log volatility of about 0.14 rather than the 0.129 implied by options, because realised volatility runs above implied and I have no recent live options quote. Tails follow a Student-t shape. The result is p5/p95 of $1,140/$1,880, roughly −23%/+28%. The early-December low of $1,247 sits near p10.

### Evidence

- Deribit ETH index $1,472.53, 14 Dec about 04:10 UTC; delivery price $1,492.61 on 13 Dec [1].
- Fortune: ETH $1,450.43 at 8am ET on 11 Dec [2].
- At-the-money IV for the 25 Dec expiry 73.9%; DVOL down from 135 to 75.6 between 4 and 9 Dec [3].
- Ether ETFs: $6.1M inflow on 9 Dec and $19.1M on 10 Dec, ending a 16-session outflow streak [4].
- Bear targets of $1,000–1,100 if $1,250 breaks; a bull bounce target of about $1,800 [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | — | — |
| Deribit options | ATM IV 73.9% for 25 Dec | ~9 Dec 2026 | ±12.9% one standard deviation |
| Kalshi "ETH above $2,000 in Dec" | 11% | undated | stale, touch market |
| Polymarket "ETH hits $1,500 by Dec 31" | 45% | 1 Dec 2026 | stale |

### What would change my mind

The forecast is most sensitive to the volatility regime. A retest of the $1,250 low after a second capitulation leg, or a new quantum or macro shock, would fatten the left tail. A decisive break above $1,650–1,700 would shift mass toward the $1,800 bounce target. Nothing scheduled before 25 Dec obviously forces either move.

### Sources

1. https://www.deribit.com/api/v2/public/get_delivery_prices?index_name=eth_usd&count=10 and https://www.deribit.com/api/v2/public/get_index_price?index_name=eth_usd (accessed 2026-12-14)
2. https://fortune.com/article/price-of-ethereum-12-11-2026/ (accessed 2026-12-14)
3. https://coinstats.app/news/49ceee136a0494e1c2cbae65daa4d237bba1837a91667bda867b18683799ce8c_Ether-fear-gauge-falls-from-135-to-76-Ethereum-price-fights-for-1500-before-the-Fed/ (accessed 2026-12-14; via search summary)
4. https://en.coinotag.com/ethereum-etf-19-1m-net-inflow-december-10 (accessed 2026-12-14; via search summary)
5. https://www.kucoin.com/news/flash/ethereum-price-prediction-could-eth-drop-to-1-000 (accessed 2026-12-14; via search summary)
6. https://arxiv.org/html/2408.07653v3 (accessed 2026-12-14; via search summary)
7. https://coinstats.app/news/fb287d427772819f37f5d6c8347d7586334f94630d0b3442d108054ead5ae8e3_Ethereum-price-rebounds-to-1440-after-the-selloff-ether-holds-up-better-than-Bitcoin/ (accessed 2026-12-14; via search summary)

**Question**: [What will Deribit's ETH-USD delivery price be on 25 December 2026?](https://www.metaculus.com/questions/47072/)
**Date**: 2026-12-14
**Forecast**: Median 1465, IQR [1350, 1605]
**Thesis**: The forecast is a driftless random walk from Deribit's ETH index ($1,472.53 on 14 Dec), with width taken from the 73.9% implied volatility of the 25 Dec options (±13% one standard deviation over 11 days), widened for fat tails. Oversold, extreme-fear conditions and a bearish trend roughly cancel. The main risk is a second capitulation leg below the early-December $1,250 low.

## Resolution — 2026-12-26

Resolved **1572.0** (synced from the Metaculus API). The bot's forecast was 1465 [1350, 1605]. Official spot peer score: +7.06.
