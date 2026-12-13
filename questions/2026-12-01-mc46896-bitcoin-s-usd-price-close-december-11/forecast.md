# What will Bitcoin's USD price be at the close of December 11, 2026 (UTC)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46896/ |
| **Tournament** | minibench — one shot, window 2026-12-01T17:49:19Z -> 2026-12-01T20:49:19Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-12 |
| **Status** | resolved |
| **Current forecast** | Median 60000, IQR [56800, 63400] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The resolution value is the "Close" for the row "Dec 11, 2026" in CoinMarketCap's BTC historical-data table, i.e. the price at 00:00 UTC on 12 Dec 2026 (for example, $61,254 resolves as 61254). Credible sources are the fallback. Forecast time is about 18:10 UTC on 1 Dec 2026, so the horizon is about 10.25 days. Spot is about $60,330 (CoinGecko, 18:09 UTC, +3.0% over 24 h) [1]. The last CMC close was $59,959 on 29 Nov (question text). The question's range runs from $40k to $80k with both bounds open, so tail mass can fall outside it.

### Outside view

I treat BTC over 10 days as a near-martingale (no predictable drift), with fat tails. Implied vol is about 53–56% annualised (Deribit, per CoinDesk 30 Nov [2]). The 10.25-day sigma is 0.55 × √(10.25/365) ≈ 9.2% in log terms, so a normal IQR would be ±6.2% and a normal 5–95 range ±15%. Daily returns have kurtosis of about 6 and approach Gaussian only over several weeks [5]. So I make the IQR slightly narrower than the normal one and the tails fat. December seasonality gives a median Dec return of −3.2% since 2013, but the sample is small and unreliable [6]. I could not find three comparable cases of a predictor's past misses: the predictor here is spot plus implied vol, and its width comes from IV.

### Inside view

- **Bearish side:** the skew is bearish (puts about 8 vol points over calls, largest OI at the Dec 4 $58k put [2]). There were 8 straight weekly declines, ETF outflows and the Binance hack aftermath [7]. A Fed hike on 9 Dec is about 98% priced (question text; 78% on 29 Oct [8]). CPI lands on 10 Dec, inside the window. Liquidation clusters sit below $55–56k [9].
- **Bullish side:** a +3% relief bounce on 1 Dec, with Glassnode saying selling pressure is fading [3], and extreme fear (F&G about 20), which is contrarian-bullish.
- **Net:** I set the median at $60,000, slightly under spot, and gave the left tail a little more room.

| pct | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| $ | 50,800 | 53,200 | 56,800 | 60,000 | 63,400 | 67,300 | 69,800 |

### Evidence

- 2026-12-01: CoinGecko $60,334, +3.0% over 24 h [1]. Other venues quoted $58.0k–61.0k on the day; Decrypt reported BTC back above $61K [3].
- 2026-11-30: November fell about 23%. Deribit IV was 53–56%, puts traded 4,704 BTC against 2,560 BTC of calls through Dec 11, and puts carried about an 8 vol-point premium [2].
- Kalshi's year-end market had the $60–65k band most likely (24%) [4]. That is consistent with a centre near $60k, but it is a different date.
- Binance $6.3bn hack on 29 Oct 2026, followed by $4.72bn of net withdrawals [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi year-end BTC range | $60–65k band 24% | late Nov 2026 | different date (Dec 31) |
| Deribit options | IV 53–56%, bearish skew | 2026-11-30 | implies a 1σ 10-day move of about ±9% |
| Polymarket Dec 11 | none found | 2026-12-01 | |

### What would change my mind

- A hot November CPI (10 Dec) or a 50 bp hike with hawkish dots (9 Dec) breaking $58k and triggering put-hedging cascades would put the outcome below p10.
- A renewed capitulation flow (Binance, ETFs) would do the same. A short squeeze through $62–65k would push the outcome toward p90.

### Sources

1. CoinGecko simple price API — https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd (accessed 2026-12-01)
2. CoinDesk, "Bitcoin set for November drop as stocks rebound, options traders turn to puts" — https://www.coindesk.com/markets/2026/11/30/bitcoin-set-for-november-drop-as-stocks-rebound-options-traders-turn-to-puts (accessed 2026-12-01)
3. Decrypt, "Bitcoin 'Looks Like a Market Near a Bottom' as It Reclaims $61K" — https://decrypt.co/384297/bitcoin-looks-like-a-market-near-a-bottom-as-it-reclaims-61k (accessed 2026-12-01; search snippet only)
4. Kalshi bitcoin price prediction — https://kalshi.com/crypto/bitcoin-price-prediction (accessed 2026-12-01; search snippet only)
5. Takaishi, "Statistical properties and multifractality of Bitcoin" — https://arxiv.org/pdf/1707.07618 (accessed 2026-12-01; search snippet only)
6. Motley Fool, "Here's what history says to expect for Bitcoin in December" — https://www.fool.com/investing/2025/11/30/heres-what-history-says-to-expect-for-bitcoin-in-d (accessed 2026-12-01; search snippet only)
7. Decrypt, FBI blames North Korea for Binance hack — https://decrypt.co/382316/fbi-blames-north-korea-for-6b-binance-hack-as-exchange-reopens-withdrawals (accessed 2026-12-01; search snippet only)
8. Cointelegraph, "Bitcoin faces fresh pressure after Fed's hawkish rate hold" — https://cointelegraph.com/news/bitcoin-faces-fresh-pressure-after-feds-hawkish-rate-hold-analysts (accessed 2026-12-01; search snippet only)
9. Cointelegraph, "Bitcoin bounces off 21-month low…" — https://cointelegraph.com/news/bitcoin-bounces-off-21-month-low-but-leverage-data-signals-caution-was-57k-the-bottom (accessed 2026-12-01; search snippet only)

**Question**: [What will Bitcoin's USD price be at the close of December 11, 2026 (UTC)?](https://www.metaculus.com/questions/46896/)
**Date**: 2026-12-01
**Forecast**: Median 60000 $, IQR [56800 $, 63400 $]
**Thesis**: A random walk from spot of about $60.3k (CoinGecko, 1 Dec) over 10.25 days, with width set by Deribit implied vol of about 55% (1σ ≈ ±9%) and fat tails. Bearish options skew and the FOMC/CPI on 9–10 Dec shade the median to $60k and fatten the left tail. The forecast is most sensitive to how the market reacts to the Fed and CPI.

## Resolution — 2026-12-13

Resolved **46930.0** (synced from the Metaculus API). The bot's forecast was 60000 [56800, 63400]. Official spot peer score: -5.35.
