# What will the LBMA Gold Price PM be on Friday, December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46892/ |
| **Tournament** | minibench — one shot, window 2026-12-01T15:53:15Z -> 2026-12-01T18:53:15Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-12 |
| **Status** | resolved |
| **Current forecast** | Median 3640, IQR [3490, 3790] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves to the LBMA Gold Price PM, which is the 15:00 London ICE auction, for Friday 11 December 2026, in USD per troy ounce. The value comes from the LBMA Precious Metal Prices page, with the World Gold Council as the fallback. Spot and COMEX prices do not count. The latest PM fix is $3,653.20 on 30 Nov 2026 [1]. Spot traded between $3,602 and $3,668 on 1 Dec [2][3]. From now to the target there are 8 London trading days (2, 3, 4, 7, 8, 9, 10 and 11 Dec). Three scheduled catalysts fall inside that window:
- US payrolls on 4 Dec
- the FOMC decision on 9 Dec, with a 25bp hike more than 90% priced [3][4]
- November CPI on 10 Dec [6]

The bounds are open at $3,000 and $4,500. Each is about 18–24% from spot, so very little mass lies outside them.

### Outside view

Over 8 trading days, gold is close to a random walk.
- **Implied volatility:** the CBOE gold volatility index (GVZ) was 30.3 on 30 Nov [5]. That is about 1.9% per day, or about 5.4% (≈ $195) over 8 days.
- **Realised volatility:** the PM fixes from 17 to 30 Nov moved between -4.3% and +3.3% a day [1]. Realised daily volatility was about 2.5–3%.

I blend the two to about 2.2% per day, which gives σ ≈ 6.2% ≈ $225. The IQR is ±0.67σ, widened slightly for fat tails.

### Inside view

I keep the median at current spot, about $3,640.
- The hike is fully priced, so the FOMC matters mainly through its guidance for January.
- Short-term analyst bias is bearish: the strong dollar, rejection at $3,700, and bearish options positioning [2][7][8].
- Against that, the Reuters poll median for 2026 is $4,495 [8], and there are buyers on dips (central banks, US ETF inflows).

Neither side gives a drift I can trust. I added no directional adjustment. The one adjustment is widening for event risk and realised volatility.

### Evidence

- LBMA PM fixes (2026) [1]:

  | Date | PM fix ($/oz) |
  |---|---|
  | 17 Nov | 3,858.10 |
  | 19 Nov | 3,709.50 |
  | 20 Nov | 3,569.80 |
  | 23 Nov | 3,667.55 |
  | 25 Nov | 3,466.35 |
  | 26 Nov | 3,578.90 |
  | 27 Nov | 3,634.50 |
  | 30 Nov | 3,653.20 |

- Spot on 1 Dec was about $3,602–3,668. The dollar was near a 20-month high, and gold fell 6.4% in November [2][3].
- GVZ peaked at 35.84 on 25 Nov and was 30.34 on 30 Nov [5].
- Cleveland Fed nowcast for November CPI: about flat month on month, 3.79% year on year [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi | no point market on the 11 Dec price found | 2026-12-01 | Kalshi weekly gold page unreachable |
| Reuters analyst poll | 2026 median $4,495 | 2026-10-28 | stale anchor, far above spot [8] |

### What would change my mind

1. A large move before close: the forecast is centred on spot.
2. A hawkish dot plot or hot CPI on 9–10 Dec that breaks the $3,454 low. That would push the distribution towards the lower tail.

### Sources

1. https://goldsilver.com/price-charts/historical-london-fix/ (accessed 2026-12-01)
2. https://www.fxstreet.com/news/gold-edges-higher-as-us-dollar-retreats-from-20-month-high-202612011100 (accessed 2026-12-01)
3. https://www.business-standard.com/markets/commodities/gold-falls-on-stronger-dollar-us-fed-rate-hike-fears-silver-mixed-126120100276_1.html (accessed 2026-12-01)
4. https://www.investing.com/news/commodities-news/golds-rebound-what-the-data-says-ahead-of-the-december-fomc-93CH-5059013 (accessed 2026-12-01)
5. https://fred.stlouisfed.org/data/GVZCLS.txt (accessed 2026-12-01)
6. https://www.bfcfinance.us/post/november-cpi-preview-december-10-2026-cleveland-fed-nowcast-flat-prices-business-loans (accessed 2026-12-01)
7. https://www.fxleaders.com/news/2026/12/01/gold-price-forecast-xau-usd-stalls-below-3703-as-dollar-posts-best-month-since-july-2025/ (accessed 2026-12-01)
8. https://investinglive.com/commodities/gold-heads-for-its-biggest-yearly-drop-in-11-years-as-the-iran-war-lifts-yields-and-the-dollar/ (accessed 2026-12-01)

**Question**: [What will the LBMA Gold Price PM be on Friday, December 11, 2026?](https://www.metaculus.com/questions/46892/)
**Date**: 2026-12-01
**Forecast**: Median 3640 $/oz, IQR [3490 $/oz, 3790 $/oz]
**Thesis**: I treat gold as a driftless random walk from spot of about $3,640 (LBMA PM $3,653.20 on 30 Nov), with no directional adjustment. Over 8 trading days I use σ ≈ $225, a blend of implied volatility (GVZ 30) and much higher realised November volatility, with payrolls, the FOMC and CPI all inside the window. The result is most sensitive to the hawkishness of the 9 Dec FOMC guidance.

## Resolution — 2026-12-13

Resolved **3692.0** (synced from the Metaculus API). The bot's forecast was 3640 [3490, 3790]. Official spot peer score: +1.97.
