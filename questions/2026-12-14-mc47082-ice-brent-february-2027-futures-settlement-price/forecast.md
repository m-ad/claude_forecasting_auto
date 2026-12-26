# What will the ICE Brent February 2027 futures settlement price be on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47082/ |
| **Tournament** | minibench — one shot, window 2026-12-14T08:38:15Z -> 2026-12-14T11:38:15Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 85, IQR [80.6, 89.6] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the ICE daily settlement of the Brent February 2027 contract (Barchart CBG27) for the Thursday 24 December 2026 session, an early-close half day, as Barchart's historical-prices page shows it. If Barchart lacks it, commoditypriceapi's "Latest settlement" dated 24 Dec counts, then credible reports of the front-month settle. CBG27 expires 30 Dec, so it is still front month on 24 Dec. The last known settle is **$84.77 on Fri 11 Dec** [1]. On Mon 14 Dec it was trading at about $84–85.7 [2][3]. From 14 Dec to the target there are **8.5 sessions**: the rest of 14 Dec, then 15–18 and 21–24 Dec. The range is $65–110 with both ends open.

### Outside view

This is a random walk from the current price, about $85. Implied volatility: OVX 37–43 in early December [4]. Brent realized volatility: 33 % over 10 days, 55 % over 30 days [5]. I use about 48 % annualized, which is about 8.8 % (≈$7.5) over 8.5 sessions, with fat tails because the market is driven by war headlines. The contract's recent daily moves exceed 5 %, so it would take only two such days to reach the quartiles. Christmas Eve sessions themselves are usually quiet (2024 +1.2 %, 2025 −0.2 %) [6]. The direction of December moves is about a coin flip [6].

### Inside view

I keep the median at about the current price, **$85.0**. Pulling it higher: the Houthis claim strikes on Saudi Arabia's East-West pipeline and Jeddah port on 12–13 Dec (unverified), and tanker attacks around Hormuz continue [3][7]. Published forecasts are higher too: EIA expects a December average of about $95, Morgan Stanley $95 for Q1 [8]. Pulling it lower: the risk premium is being priced out after the House voted to curb the Iran war and Netanyahu was ousted [7]. The 2027 glut narrative is also bearish: JPM sees the high $70s, ING $77, Rystad and BofA $80 [9]. Options have been put-skewed [10]. These cancel out. The futures price already reflects public analyst forecasts, so I put no weight on the $95 numbers. Rather than shift the median, the Houthi escalation widens the upper tail. Quartiles are ±$4.5, and p5/p95 are $72.5/$98.

### Evidence

- Feb-27 Brent settled $84.77 on 11 Dec, down 6.0 %, the lowest since August. The previous settle was $90.18 [1].
- On 14 Dec, Brent rebounded to about $85.5–85.7 on Houthi attacks [2][3].
- A Kalshi daily Brent contract for 14 Dec had a median of about $82.8 [11].
- EIA's December STEO: Brent about $95 in Dec-26 and $85 average in 2027 [8].
- No FOMC (Federal Open Market Committee) or OPEC+ meeting falls before 24 Dec [12].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Kalshi Brent daily (Dec 14) | median ~$82.8 | 2026-12-14 | via aggregator; thin |
| Kalshi Brent Dec 31 | median ~$92 | undated | likely stale |
| EIA STEO | Dec avg ~$95 | 2026-12-08 | fundamentals, lagging |

### What would change my mind

- Confirmed damage to Saudi pipeline or export capacity, or a new closure of Hormuz → upper tail ($95–105).
- A US–Iran ceasefire agreement → a gap down toward $75–78 (the April ceasefire caused a 13 % one-day drop [7]).

### Sources

1. https://financefeeds.com/oil-price-today-brent-84-77-sunday-futures-reopen-lowest-settle-since-august-bull-90-bear-79/ (accessed 2026-12-14)
2. https://hdfcsky.com/news/brent-crude-oil-price-today-december-14-2026-brent-rises-0-8percent-to-85-5-after-four-month-low-houthi-attacks-stoke-supply-concerns (accessed 2026-12-14)
3. https://finscans.com/news/2026/12/14/brent-rallies-to-8571-as-houthi-attacks-target-saudi (accessed 2026-12-14)
4. https://en.macromicro.me/charts/21526/ovx (accessed 2026-12-14)
5. https://www.dealplexus.com/markets/crude-oil-price-today (accessed 2026-12-14)
6. https://www.rigzone.com/news/wire/oil_holds_steady_in_thin_christmas_eve_trade-24-dec-2025-182611-article/ (accessed 2026-12-14)
7. https://www.cnbc.com/2026/12/11/oil-wti-brent-hormuz-iran-israel.html (accessed 2026-12-14)
8. https://www.rigzone.com/news/eia_further_reduces_2026_oil_crunch_forecast-09-dec-2026-185269-article/ (accessed 2026-12-14)
9. https://invezz.com/nz/news/2026/12/10/oil-price-forecast-could-brent-fall-into-the-dollar70s-despite-the-iran-conflict/ (accessed 2026-12-14)
10. https://allweatherfinance.com/an-unusual-phenomenon-has-emerged-in-the-crude-oil-market-despite-high-oil-prices-funds-are-frantically-buying-put-options/ (accessed 2026-12-14)
11. https://www.frenzycap.com/predictions/event/kalshi/KXBRENTD-26DEC1417 (accessed 2026-12-14)
12. https://fedgazette.com/fomc-meetings/ (accessed 2026-12-14)

**Question**: [What will the ICE Brent February 2027 futures settlement price be on 24 December 2026?](https://www.metaculus.com/questions/47082/)
**Date**: 2026-12-14
**Forecast**: Median 85.0 $/bbl, IQR [80.6, 89.6]
**Thesis**: Random walk from the 11 Dec settle of $84.77 and Monday's ~$85, with about 48 % annualized volatility over 8.5 sessions (OVX 37–43, 30-day realized 55 %). Upside risk from the Houthi strikes on Saudi infrastructure and downside risk from the fading Iran-war premium roughly cancel. The outcome depends most on whether a US–Iran ceasefire arrives or Gulf export capacity is hit.

## Resolution — 2026-12-26

Resolved **90.8** (synced from the Metaculus API). The bot's forecast was 85 [80.6, 89.6]. Official spot peer score: +3.05.
