# What will the Deribit BTC_USD index settlement price be at the 25DEC26 expiry (08:00 UTC on 25 December 2026)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47106/ |
| **Tournament** | minibench — one shot, window 2026-12-15T04:25:35Z -> 2026-12-15T07:25:35Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 44650, IQR [41000, 48500] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

Numeric. Resolves to the `delivery_price` of the record dated 2026-12-25 in Deribit's
`public/get_delivery_prices?index_name=btc_usd` endpoint: the BTC_USD index settlement for
the 08:00 UTC 25 Dec 2026 quarterly expiry (Deribit computes it as a 30-minute average of the
index before 08:00 UTC, so a brief spike barely matters). Fallback: the same price from
credible sources, then the index value at 08:00 UTC. Bounds $30k–$70k are open on both sides.
Arithmetic: index $44,657 at 05:10 UTC on 15 Dec [1]; the target is 10.1 days away. The
latest daily delivery price was $47,344.76 (14 Dec 08:00 UTC) [2], so BTC has already fallen
~5.7% since then. The question text's "max pain ~$64k" is +43% from spot.

### Outside view

Reference class: BTC log returns over ~10 days with a random walk from spot. The dated
BTC-25DEC26 future, which cash-settles on exactly this number, trades at $44,636 [3], a
≈0.05% discount to the index: the market's own median is spot. DVOL (30-day implied vol)
is 70.5 [4], i.e. σ ≈ 0.70·√(10.1/365) ≈ 11.7% for the horizon, giving a lognormal IQR of
about ±7.9%. Past calibration checks: (a) Kalshi's 13 Dec year-end IQR, 43.5k–52.8k around a
48.0k spot [5], is ±9.5% for 18 days, consistent with this σ; (b) BTC moved −31%/+25% in
3–4 day swings in early December (40.8k low 5 Dec → 51.1k 9 Dec) [6], i.e. realised moves
have exceeded implied; (c) daily delivery prices swung 43.9k→48.5k (+10%) between 6 and
10 Dec [2]. So tails must be fatter than lognormal.

### Inside view

- No drift: extreme-fear readings (F&G 5–6) predict only a small, insignificant edge (30-day
  median +1.9%, 90-day median −4%) [7]. Max-pain pinning is weak and failed at the June 2026
  expiry [8]; I give the $64k max pain no pull.
- Bearish drivers: Fed hiked 9 Dec with more hikes guided; ECB/BoE (17 Dec) and BoJ (18 Dec)
  expected to hike [9]; ETF outflows −$7.8B over six weeks [10]; price below all daily MAs.
- Bullish drivers: the quantum scare is fading — Prince said 13 Dec developers are "mostly"
  responding, nine core devs pledged PQ proposals by end-January [11]; leverage is flushed
  (Binance OI lowest since Sep 2024, funding near neutral) [12], which reduces cascade risk and
  favours squeezes like the 5–9 Dec one.
- Strong put skew ($40k put IV 105.6% vs $54k call 89.2%) [13], and 21Shares' call that a
  lost $48k support points to ~$38.8k [16] → I fatten the left tail (p5 $34.5k) and use
  σ ≈ 13% rather than 11.7%.

Distribution: p5 34,500 · p10 37,000 · p25 41,000 · p50 44,650 · p75 48,500 · p90 53,000 ·
p95 56,000.

### Evidence

- 15 Dec 05:10 UTC: Deribit BTC_USD index $44,656.91; BTC-25DEC26 mark $44,635.82 [1][3].
- Daily delivery prices 5–14 Dec: 44,858; 43,861; 47,948; 47,547; 48,235; 48,491; 46,465;
  47,510; 48,576; 47,345 [2].
- DVOL 70.5 on 15 Dec (peak 139 on 4–5 Dec) [4][13].
- 14 Dec: BTC −2.4% to ~$46.4k, then ~$45k Monday evening ET on Fed-hike pricing [14].
- Polymarket: "dip to $45k by Dec 31" ~72% (third-party report, 14 Dec) [15].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-15 | — |
| Deribit BTC-25DEC26 future | $44,636 | 2026-12-15 05:10 UTC | settles on this exact number; deep liquidity |
| Kalshi BTC year-end | median $48.0k, IQR 43.5k–52.8k | 2026-12-13 (spot 48.0k) | stale by a 7% drop; width consistent |
| Polymarket dip-to-45k by Dec 31 | ~72% | 2026-12-14 | third-party report, unverified |

### What would change my mind

The forecast is centred on spot, so the sole driver is the path of BTC over the next ten
days. A renewed cryptography/quantum claim with technical substance, or a hawkish BoJ shock
unwinding yen carry, would push mass toward $35–40k; a sharp short squeeze like 5–9 Dec
(+25%) would put the settlement above $53k. Evidence that implied vol has collapsed would
narrow the interval.

### Sources

1. Deribit API, get_index_price btc_usd — https://www.deribit.com/api/v2/public/get_index_price?index_name=btc_usd (accessed 2026-12-15)
2. Deribit API, get_delivery_prices btc_usd — https://www.deribit.com/api/v2/public/get_delivery_prices?index_name=btc_usd&count=10 (accessed 2026-12-15)
3. Deribit API, ticker BTC-25DEC26 — https://www.deribit.com/api/v2/public/ticker?instrument_name=BTC-25DEC26 (accessed 2026-12-15)
4. Deribit API, DVOL index data — https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&resolution=3600 (accessed 2026-12-15)
5. Kalshi, Bitcoin price prediction 2026 — https://kalshi.com/crypto/bitcoin-price-prediction (accessed 2026-12-15)
6. Crypto Briefing / BigGo, December short-squeeze rebound — https://cryptobriefing.com/bitcoin-short-covering-rebound-drivers/ (accessed 2026-12-15)
7. DEV Community, 3,156 days of Fear & Greed data — https://dev.to/deanding/is-the-crypto-fear-and-greed-index-accurate-we-tested-3156-days-of-bitcoin-data-32lo (accessed 2026-12-15)
8. CoinDesk, "Forget max pain" (June 2026 expiry) — https://www.coindesk.com/markets/2026/06/25/forget-max-pain-bitcoin-is-well-below-the-usd72-000-magnet-ahead-of-usd10-billion-options-expiry (accessed 2026-12-15)
9. CoinDesk, Crypto Week Ahead (14 Dec 2026) — https://www.coindesk.com/markets/2026/12/14/ethereum-s-glamsterdam-test-central-bank-rate-decisions-crypto-week-ahead (accessed 2026-12-15)
10. StockAnalysis, Bitcoin ETF outflows — https://stockanalysis.com/news/bitcoin-etf-outflows-first-week-december-2026/ (accessed 2026-12-15)
11. Cryptonomist, Prince optimistic on post-quantum fork (13 Dec) — https://en.cryptonomist.ch/2026/12/13/bitcoin-post-quantum-fork/ (accessed 2026-12-15)
12. crypto.news, open interest capitulation — https://crypto.news/why-bitcoin-price-down-open-interest-capitulation (accessed 2026-12-15)
13. CryptoSlate, Christmas expiry downside premium — https://cryptoslate.com/bitcoins-8-6-billion-christmas-options-expiry-carries-a-downside-premium/ (accessed 2026-12-15)
14. Motley Fool, Crypto Market Today Dec 14 — https://www.fool.com/coverage/stock-market-today/2026/12/14/crypto-market-today-dec-14-crypto-slides-as-risk-off-mood-prevails/ (accessed 2026-12-15)
15. Shattered, Polymarket $45k odds — https://shattered.io/polymarket-bitcoin-45k-odds-quantum-fed-december/ (accessed 2026-12-15)
16. The Block, Bitcoin walks back gains as Fed hikes (9 Dec 2026) — https://theblock.co/news/markets/2026-12-09-bitcoin-ether-walk-back-gains-fed-raises-rates-despite-trump-demands-cuts-452807 (accessed 2026-12-15)

**Question**: [What will the Deribit BTC_USD index settlement price be at the 25DEC26 expiry (08:00 UTC on 25 December 2026)?](https://www.metaculus.com/questions/47106/)
**Date**: 2026-12-15
**Forecast**: Median $44,650, IQR [$41,000, $48,500]
**Thesis**: Random walk from the live Deribit index ($44,657) and the BTC-25DEC26 future ($44,636), which settles on this exact number, with width from DVOL 70 (~12% σ over 10 days) widened for December's realised swings and heavy put skew. Max pain at $64k is given no pull; the forecast is most sensitive to the next ten days' path amid central-bank hikes and a fading quantum scare.

## Resolution — 2026-12-26

Resolved **49700.0** (synced from the Metaculus API). The bot's forecast was 44650 [41000, 48500]. Official spot peer score: -4.93.
