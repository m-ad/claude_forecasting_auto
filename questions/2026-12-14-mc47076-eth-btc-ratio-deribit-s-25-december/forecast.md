# What will the ETH/BTC ratio be at Deribit's 25 December 2026 quarterly settlement?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47076/ |
| **Tournament** | minibench — one shot, window 2026-12-14T04:51:57Z -> 2026-12-14T07:51:57Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 0.031, IQR [0.0298, 0.0322] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

Numeric. The value is Deribit's `eth_usd` delivery price dated 2026-12-25 divided by its `btc_usd` delivery price for the same date (the 08:00 UTC quarterly settlement), both read from `public/get_delivery_prices`. The range is 0.020–0.045 and both bounds are open. If a record is missing, credible reports of the settlement prices are used instead; if none exist, the question is annulled. The live Deribit `eth_btc` index was **0.031125** at about 05:10 UTC on 14 Dec [1]. The delivery-price ratios were 0.03073 on both 12 and 13 Dec (1,459.85/47,510.43 and 1,492.61/48,575.61) and 0.03094 on 11 Dec [2]. The horizon is about 11.1 days, from 14 Dec 05:10 to 25 Dec 08:00 UTC. A move of ±1 typical daily standard deviation (about 2%) is about ±0.0006.

### Outside view

The reference class is the random walk of the ETH/BTC ratio itself. I computed its volatility from 60 Deribit delivery prices (15 Oct–13 Dec 2026, `model.py`):

| Measure | Value |
|---|---|
| Daily log standard deviation, full 59 days | 1.6% |
| Daily log standard deviation, last 20 days (post-crash) | 2.3% |
| Overlapping 11-day changes: standard deviation | 5.0% |
| Overlapping 11-day changes: range | −6.9% to +13.0% |

At 2% a day over 11 days, σ is about 6.7%. I use about 7.5% with Student-t (4 degrees of freedom) fat tails, because implied volatility is still elevated: the 25 Dec ETH ATM IV was about 74% on 9 Dec [6]. The no-drift median is the current level, about 0.0311.

### Inside view

- **Drift arguments cancel out.**
  - The case for BTC: ETH is the higher-beta asset in a fragile post-crash market. ETH ETFs have had a record 10-week outflow streak (about $3.4bn through 4 Dec) [3], and ETH is down about 20% against BTC over 2026 [7].
  - The case for ETH: the ratio has bounced off about 0.028 twice (8 Nov and 1 Dec) [4]. In 2021 and 2023 ETH/BTC rose during crashes [5].
- **Catalysts:** I found no ETH-specific mainnet catalyst before 25 Dec. Glamsterdam reaches the Hoodi testnet on 15 Dec, which is minor [6].
- **Adjustment:** I make one small tilt down, to a median of 0.0310, and give the left tail slightly more weight.

### Evidence

- The ratio over the last 10 Deribit settlements: 0.03038, 0.03141, 0.03181, 0.03103, 0.03026, 0.02980, 0.03058, 0.03094, 0.03073, 0.03073 [2].
- ETH fell from $1,699 (1 Dec) to $1,493 (13 Dec). Over the same dates BTC fell from $60,568 to $48,576 [2].
- The 3–7 Dec crash: $2bn in leveraged liquidations and quant selling (Talos data, via a secondary report) [8]. About $604M of ETH liquidations on 5 Dec [3].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket | ETH ≤ $1,500 by 31 Dec: 45% | 2026-12-01 | USD level only, no ratio market |
| Deribit ETH options | 25 Dec ATM IV about 74% | 2026-12-09 | consistent with a wide band |

### What would change my mind

- A renewed broad crypto leg down. ETH's higher beta would push the ratio toward 0.028.
- An ETH-specific shock: a large ETF flow reversal, or quantum-security headlines that hit ETH and BTC differently.

### Sources

1. https://www.deribit.com/api/v2/public/get_index_price?index_name=eth_btc (accessed 2026-12-14)
2. https://www.deribit.com/api/v2/public/get_delivery_prices?index_name=eth_usd&count=60 and ...index_name=btc_usd&count=60 (accessed 2026-12-14)
3. https://beincrypto.com/ethereum-etfs-record-outflow-streak-bitcoin/ (accessed 2026-12-14)
4. https://coinpaper.com/39669/ethereum-price-prediction-can-eth-outperform-bitcoin-in-december (accessed 2026-12-14)
5. https://www.fxstreet.com/cryptocurrencies/news/three-reasons-the-ether-bitcoin-ratio-rose-to-3-1-2-year-highs-as-crypto-crashed-202112061213 (accessed 2026-12-14)
6. https://coinstats.app/news/49ceee136a0494e1c2cbae65daa4d237bba1837a91667bda867b18683799ce8c_Ether-fear-gauge-falls-from-135-to-76-Ethereum-price-fights-for-1500-before-the-Fed/ (accessed 2026-12-14)
7. https://ambcrypto.com/could-ethereum-outperform-bitcoin-in-2026-key-divergence-suggests/ (accessed 2026-12-14)
8. https://ffnews.com/news/btc-crash-meets-fomc-what-broke-who-sold-and-what-comes-next-talos-data-089b0f75 (accessed 2026-12-14)

**Question**: [What will the ETH/BTC ratio be at Deribit's 25 December 2026 quarterly settlement?](https://www.metaculus.com/questions/47076/)
**Date**: 2026-12-14
**Forecast**: Median 0.0310, IQR [0.0298, 0.0322]
**Thesis**: The forecast is a random walk from the live Deribit ETH/BTC index of 0.0311 (14 Dec). Its width comes from realised post-crash volatility of about 2% a day, which gives σ ≈ 7.5% over 11 days, with fat tails. ETH's higher beta and its ETF outflows add only a slight downward tilt. The forecast is most sensitive to whether crypto takes another leg down before the 25 Dec expiry.

## Resolution — 2026-12-26

Resolved **0.03164** (synced from the Metaculus API). The bot's forecast was 0.031 [0.0298, 0.0322]. Official spot peer score: +26.93.
