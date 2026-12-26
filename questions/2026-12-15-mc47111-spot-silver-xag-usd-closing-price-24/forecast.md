# What will the spot silver (XAG/USD) closing price be on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47111/ |
| **Tournament** | minibench — one shot, window 2026-12-15T10:06:21Z -> 2026-12-15T13:06:21Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 42.6, IQR [40.5, 44.8] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves to the "Price" (close/last) in the row dated 24 Dec 2026 on Investing.com's XAG/USD historical-data page, in $/oz. The range is $30–60 and both bounds are open. The latest row, fetched today, is 15 Dec 2026: 42.7345, intraday and +1.89% [1]. Investing.com also publishes Sunday rows (for example 13 Dec). From the current print to the 24 Dec close there are about 7.3 trading sessions left: the rest of 15 Dec, then 16, 17, 18, 21, 22, 23 and 24 Dec. Metals trade on 24 Dec, closing early (COMEX at 12:45 CT) [8], so the "no trading" fallback should not apply. A move to $50 needs +17% and a move to $38 needs −11%.

### Outside view

I model the price as a random walk on log price at the current spot. CME Silver CVOL, the 30-day implied volatility, was about 54% on 14 Dec [4]. Realised 1-month volatility has averaged about 57% in 2026 [6]. A daily σ of about 3.4% over about 7.5 sessions gives a horizon σ of about 9.3%. December's realised daily moves (−8.2%, +4.3%, −4.6%, +5.3%) fit that figure [1]. I use σ ≈ 9.5% with a Student-t (4 degrees of freedom) for fat tails. Sanity check against past misses: over windows of 7 sessions, "last value" missed by +6% (2–9 Dec), −10% (9–15 Dec) and +2% (24 Nov–2 Dec) [1]. All three fall inside the p5–p95 band and roughly half inside the IQR.

### Inside view

I make no drift adjustment. The bearish case is the momentum: dollar index at a 21-month high (105.87), Fed hawkish with two more hikes pencilled in for 2027, ECB/BoE/BoJ hikes this week [2][7]. The bullish case is that speculators are already net short [5], silver sits near its 24 Nov low of $40.92 [9], and it has just had a −10% six-session drop. These roughly cancel, and drift over 7 sessions is small relative to σ anyway. The median stays at the current spot, $42.6 (spot printed $41.9–42.9 today). Ahead are PPI (15 Dec), retail sales (16 Dec) and PCE plus GDP (23 Dec) [7]. These are vol events already priced into CVOL. The thin Christmas Eve close adds a little noise.

### Evidence

- Investing.com XAG/USD closes [1]: 15 Dec 42.73 (intraday), 14 Dec 41.94, 11 Dec 43.82, 10 Dec 43.15, 9 Dec 47.02, 4 Dec 46.24, 26 Nov 41.54.
- Fed hiked 25bp to 4.00–4.25% on 9 Dec; silver +4.2% that day, then gave it all back [2][7].
- On 14–15 Dec silver hit ~$42 as the dollar index (DXY) reached a 21-month high; analysts cite support at $40 and bear targets of $35–37.5 [2].
- Managed money in COMEX silver held a net short of 3,400 contracts on 8 Dec, small relative to open interest [5].
- Gold was ~$3,690 on 15 Dec, putting the gold/silver ratio at ~86 [10].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-15 | |
| Kalshi silver 31 Dec | ~62% above $43.99 | undated snapshot, likely before 10 Dec | low volume (~$17.7k); different date |
| CME Silver CVOL | ~54% annualised | 2026-12-14 | implies σ ≈ 9% to 24 Dec |
| Polymarket | none found | 2026-12-15 | |

### What would change my mind

The forecast depends mostly on the volatility assumption. A volatility regime like January's, with CVOL above 100, would double the width. A sharp break in the dollar trend, such as a soft PCE on 23 Dec, could quickly push silver back to $46–47, as happened on 9 Dec.

### Sources

1. https://www.investing.com/currencies/xag-usd-historical-data (accessed 2026-12-15)
2. https://finscans.com/news/2026/12/14/silver-slips-to-4227-as-us-dollar-hits-21-month-high-of (accessed 2026-12-15)
3. https://www.fxleaders.com/news/2026/12/15/silver-price-forecast-xag-usd-holds-41-73-as-funds-pile-into-shorts-before-ppi/ (accessed 2026-12-15)
4. https://www.cmegroup.com/markets/metals/precious/silver/quotes/options (accessed 2026-12-15)
5. https://ad-hoc-news.de/boerse/news/unternehmensnachrichten/silver-s-rebound-meets-a-triple-test-producer-prices-fed-bets-and-a-shrinking-demand-outlook/70673968 (accessed 2026-12-15)
6. https://www.bullionvault.com/gold-news/gold-price-news/gold-silver-volatility-jobs-120420261 (accessed 2026-12-15)
7. https://www.kitco.com/news/article/2026-12-09/gold-jumps-nearly-2-silver-surges-over-4-after-fed-rate-hike-kitco-pm (accessed 2026-12-15)
8. https://futuresclock.com/en/contracts/comex-si/ (accessed 2026-12-15)
9. https://meltvalue.com/silver-price-crash-history (accessed 2026-12-15)
10. https://wisevoter.com/world/2026/12/15/gold-rises-to-3695-95-an-ounce (accessed 2026-12-15)
11. https://kalshi.com/category/commodities/metals (accessed 2026-12-15)

**Question**: [What will the spot silver (XAG/USD) closing price be on 24 December 2026?](https://www.metaculus.com/questions/47111/)
**Date**: 2026-12-15
**Forecast**: Median 42.6 $/oz, IQR [40.5, 44.8] $/oz
**Thesis**: A random walk from today's Investing.com print (~$42.7), with no drift, as the dollar and Fed bearishness roughly offsets the oversold, net-short positioning. The width comes from CME silver implied volatility (~54%, σ ≈ 9.5% over about 7 sessions) with fat tails. The forecast is most sensitive to the volatility regime and to the 23 Dec PCE print.

## Resolution — 2026-12-26

Resolved **42.46** (synced from the Metaculus API). The bot's forecast was 42.6 [40.5, 44.8]. Official spot peer score: +15.36.
