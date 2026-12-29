# What will Stable's total DeFi TVL be on January 7, 2027, according to DefiLlama?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47378/ |
| **Tournament** | minibench — one shot, window 2026-12-28T22:08:25Z -> 2026-12-29T01:08:25Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 408,000,000, IQR [379,000,000, 439,000,000] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is the `tvl` field, in US dollars, of DefiLlama's daily record for the Stable chain dated 2027-01-07 00:00 UTC (epoch 1799280000), read after that day has ended. Total value locked (TVL) is the dollar value of assets deposited in the chain's lending and trading contracts. The latest published record is epoch 1798416000, which is December 28: $403,740,083. The target is therefore exactly 10 daily records ahead (864,000 seconds). The latest record appears to be live: it matches an ETH price of about $1,557, not the $1,578 at the start of the day. The question's range of $150m to $800m is open at both ends; the bounds are -63% and +98% from the latest value.

### Outside view

The reference class is 10-day changes in TVL on young chains after they first passed $300m: Katana, Monad and Plasma, 33 non-overlapping windows [3]. The median change is +1.5%, with 17 rises and 16 falls. Eight windows fell more than 10% (six of them Plasma) and seven rose more than 10%.

"No change" as a predictor has missed as follows:

| Case | Signed miss over 10 days |
|---|---|
| Katana, first four windows after $300m | +8.7%, +21.2%, +13.5%, +5.7% |
| Monad, first four windows after $300m | +7.9%, +13.8%, +5.4%, -23.1% |
| Stable, Dec 18 to Dec 28 | +5.9% |

These young-chain misses lean upward, but the later windows on the same chains do not.

### Inside view

**Stable's TVL is mostly a holding of ETH.** Morpho Blue is over 99% of the total. The chain has only about $50m of stablecoins [5], so most of the value must be collateral. The Galaxy-curated PYUSD market takes only weETH, a staked-ETH token, as collateral [6]. I infer the mix from this; I could not read the token breakdown directly.

Dividing TVL by the ETH price supports it:

| Date | TVL | ETH price | TVL in ETH |
|---|---|---|---|
| Dec 3 | $262.9m | $1,645 | 160k |
| Dec 6 | $217.5m | $1,328 | 164k |
| Dec 17 | $360.7m | $1,359 | 265k |
| Dec 20 | $375.5m | $1,563 | 240k |
| Dec 22 | $390.3m | $1,485 | 263k |
| Dec 25 | $405.5m | $1,560 | 260k |
| Dec 28 | $403.7m | $1,557 | 259k |

- The 17% fall in early December was entirely the ETH price; deposits in ETH terms rose slightly.
- Deposits in ETH terms have been flat at about 260k since December 22, and are 2% lower than on December 18. The recent dollar gains came from ETH, not new deposits.

**Model.** I simulated the ETH price with 62% annualised volatility and fat tails, a little under the 68% implied by options [7]. I combined that with three deposit scenarios, whose weights are my judgement:

| Scenario | Weight |
|---|---|
| Deposits stay flat | 62% |
| New inflow, averaging about 14% | 23% |
| Outflow, averaging about 16% | 15% |

The simulation gives a median of $408m and a middle half of $379m to $441m. I rounded these lightly.

### Evidence

- 2026-12-28: latest record $403.7m; the peak was $411.1m on December 26 [1].
- 2026-12-28 22:15 UTC: ETH at $1,557.24 [2].
- The rewards on the $166m PYUSD vault are funded from December 24 until January 7, 19:00 UTC, at the same daily rate as before [4]. No scheduled reward cut falls before the January 7, 00:00 timestamp.
- Morpho on Stable had $154.3m borrowed on December 28 [8], a modest amount against its collateral, so mass liquidation needs a large ETH fall.
- No announced new vault, cap increase, security incident or large withdrawal turned up in searches. The identity of the large depositors is unknown.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | no market on Stable's TVL found | 2026-12-28 | |
| Polymarket, ETH price on January 1 | 44% on $1,500–1,600; 25% on $1,600–1,700; 19% on $1,400–1,500 | 2026-12-28 | Only $733 of volume [9] |
| Deribit ETH volatility index | 67.8% annualised | 2026-12-28 | About ±11% (one standard deviation) over 10 days [7] |

### What would change my mind

- **A move by one large depositor.** Deposits have jumped 20–30% within days before, and an exit could be equally abrupt. This is the main source of both tails.
- **A sharp ETH move.** Each 10% change in ETH moves the answer by roughly $38m.

### Sources

1. DefiLlama, Stable chain TVL series: https://api.llama.fi/v2/historicalChainTvl/Stable (accessed 2026-12-28)
2. Coinbase ETH-USD price: https://api.exchange.coinbase.com/products/ETH-USD/ticker (accessed 2026-12-28); daily prices: https://api.exchange.coinbase.com/products/ETH-USD/candles?granularity=86400 (accessed 2026-12-28)
3. DefiLlama series for comparison chains: https://api.llama.fi/v2/historicalChainTvl/Katana (accessed 2026-12-28); https://api.llama.fi/v2/historicalChainTvl/Monad (accessed 2026-12-28); https://api.llama.fi/v2/historicalChainTvl/Plasma (accessed 2026-12-28)
4. Merkl reward campaigns on Stable: https://api.merkl.xyz/v4/opportunities?chainId=988&items=50 (accessed 2026-12-28)
5. DefiLlama, stablecoins on Stable: https://stablecoins.llama.fi/stablecoincharts/Stable (accessed 2026-12-28)
6. Launch release for the Galaxy-curated vault: https://chainwire.org/2026/11/25/stable-expands-native-pyusd-utility-with-lending-vault-on-morpho-curated-by-galaxy/ (accessed 2026-12-28)
7. Deribit ETH volatility index: https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=ETH&start_timestamp=1797984000000&end_timestamp=1798500000000&resolution=43200 (accessed 2026-12-28)
8. DefiLlama protocol list: https://api.llama.fi/lite/protocols2?b=2 (accessed 2026-12-28)
9. Polymarket, ETH price on January 1: https://polymarket.com/event/ethereum-price-on-january-1-2027 (accessed 2026-12-28)

**Question**: [What will Stable's total DeFi TVL be on January 7, 2027, according to DefiLlama?](https://www.metaculus.com/questions/47378/)
**Date**: 2026-12-28
**Forecast**: Median $408,000,000, IQR [$379,000,000, $439,000,000]
**Thesis**: Stable's TVL is almost entirely ETH-based collateral in one lending market, and in ETH terms it has been flat at about 260k since December 22. The forecast therefore stays close to the latest $403.7m, with width from ETH volatility and a small upward lean for possible new deposits. It is most sensitive to the ETH price and to any single large depositor moving.
