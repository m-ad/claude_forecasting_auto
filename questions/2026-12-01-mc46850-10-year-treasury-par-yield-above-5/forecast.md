# Will the 10-year Treasury par yield be at or above 5.00% on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46850/ |
| **Tournament** | minibench — one shot, window 2026-11-30T23:34:38Z -> 2026-12-01T02:34:38Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 39.0%, IQR [33.0%, 45.0%] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

YES if the "10 Yr" column of Treasury's Daily Treasury Par Yield Curve Rates for **Friday 11 December 2026** reads 5.00 or higher. It resolves NO at 4.99 or lower, and is annulled if no value is published. The latest official value is **4.93 on 30 Nov 2026** [1]. The table rounds to two decimals, so YES needs an unrounded par yield of about ≥ 4.995%. That is a gap of about **+6.5 bp**.

The horizon runs from 1 Dec to 11 Dec: **9 trading days** with no holiday. It contains three event days: November payrolls (4 Dec), the FOMC decision (Federal Open Market Committee; 9 Dec) and November CPI (consumer price index) plus a $22B 30-year reopening auction (10 Dec).

In November 2026 the daily changes in the official series had a standard deviation of **6.2 bp** (n = 18) [1]. Over 9 days that gives about 6.2 × √9 ≈ **19 bp** of standard deviation. The gap is therefore about 0.34 σ.

### Outside view

Reference class: a bond yield modelled as a driftless random walk over a two-week horizon. Daily volatility comes from the official series itself: 6.2 bp/day in November 2026, against about 4–6 bp in calmer regimes. The MOVE index (a gauge of expected Treasury volatility) was 104.6 on 24 Sept [6], which also points to an elevated-volatility regime.

The yield needs a rise of at least 6.5 bp, against a 9-day σ of 19–21 bp. A normal distribution gives P ≈ 0.37. A fat-tailed Student-t with 4 degrees of freedom gives P ≈ 0.40.

The level has been volatile. It ran from 4.84 on 5 Nov to 5.15 on 13 Nov, then back down to 4.85 on 25 Nov [1]. A 7 bp move in nine days is routine.

### Inside view

- **Hawkish factors.** Fed hikes continue under Warsh. Inflation is sticky: September CPI was 3.7% and October core PCE (personal consumption expenditures index) 3.3% [3]. Long-end supply stress is visible in the Nov 12 30-year auction, which tailed with a bid-to-cover of 2.36 [5]. These raise the upside tail.
- **Why they add little drift.** The 9 Dec hike is already fully priced [3]. Much of the hawkishness is in the 4.93 level already.
- **Downside.** The yield fell about 30 bp from mid-November into 25 Nov, helped by an easing in oil prices [7]. This makes it clear that rallies of more than 20 bp happen too.
- **Market quote.** Trading Economics quoted about 4.96–4.97 on 30 Nov–1 Dec [3]. That is slightly above the official 4.93 close, but these market quotes run a few bp off the par series, so I give it little weight. I count it as roughly +1 pp.

I see no clear directional drift. The event-heavy window fattens the tails, so I take about the t-distribution value. Model: random walk from 4.93 with σ ≈ 19–22 bp, giving 37–41%. **Forecast 39%.**

### Evidence

- Official 10 Yr par yields [1]: 11/13 5.15; 11/19 5.04; 11/20 4.92; 11/24 4.91; 11/25 4.85; 11/27 4.94; 11/30 4.93.
- Trading Economics, 30 Nov–1 Dec [3]:
  - the 10-year at about 4.96%, second straight gain;
  - Q3 GDP (gross domestic product) revised up to 4.3%;
  - a 25 bp hike on 9 Dec is fully priced, and a 50 bp hike in January about 68% priced.
- 30-year auction on Nov 12 cleared at 5.441%, with a tail and weak bid-to-cover of 2.36 [5]. The December reopening is $22B (TBAC — Treasury Borrowing Advisory Committee — financing table).
- I found no strategist commentary from 20 Nov to 1 Dec and no consensus for November payrolls. Dow Jones: the 10-year was 5.051% on 19 Nov, its biggest four-day drop since 27 Oct [4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Kalshi KXNOTE10Y-26DEC31 (10Y ≥ 5% on Dec 31) | ~32% | undated snippet | unverified; different date [2] |
| Kalshi Fed Dec 9 hike | 71–87% (snapshots); ~96% per question text | undated / 2026-11-29 | the hike is largely priced [2] |

### What would change my mind

- A hot November payrolls print or CPI print, or a hawkish dot plot (a 50 bp path), would push the yield through 5%.
- A soft labour report, or a dovish Warsh press conference, would make 5% unlikely.
- The forecast is most sensitive to the realised volatility assumption (about 6 bp/day). With a calmer 4 bp/day the probability would fall to about 30%.

### Sources

1. U.S. Treasury, Daily Treasury Par Yield Curve Rates, Nov 2026 — https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611 (accessed 2026-12-01)
2. Kalshi fed-rate odds / 10Y note market — https://kalshi.com/fed-rate-odds ; https://kalshi.com/markets/kxnote10y/10y-ust/kxnote10y-26dec31 (accessed 2026-12-01; fetch failed, snippet only)
3. Trading Economics, US 10-year yield — https://tradingeconomics.com/united-states/government-bond-yield (accessed 2026-12-01)
4. Morningstar/Dow Jones, "10-Year Treasury Yield Falls to 5.051%" — https://www.morningstar.com/news/dow-jones/202611198503/10-year-treasury-yield-falls-to-5051-data-talk (accessed 2026-12-01; fetch failed, snippet only)
5. ROIC, 30-year auction tails, Nov 12 2026 — https://www.roic.ai/news/us-30-year-treasury-auction-tails-as-demand-weakens-11-12-2026 (accessed 2026-12-01)
6. Saxo options brief, MOVE index — https://www.home.saxo/en-mena/content/articles/options/bond-vol-overtakes-equity-vol---options-brief---25-september-2026-25092026 (accessed 2026-12-01)
7. The Star, "US yields ease as oil prices drop 3%" — https://www.thestar.com.my/business/business-news/2026/11/17/us-yields-ease-as-oil-prices-drop-3 (accessed 2026-12-01)

**Question**: [Will the 10-year Treasury par yield be at or above 5.00% on December 11, 2026?](https://www.metaculus.com/questions/46850/)
**Date**: 2026-12-01
**Forecast**: Median 39.0%, IQR [33.0%, 45.0%]
**Thesis**: The official 10 Yr par yield was 4.93% on 30 Nov, so it needs a rise of about 6.5 bp over 9 trading days. November's realised volatility of about 6 bp/day gives a 9-day σ of about 20 bp. A near-driftless random walk, with fat tails from payrolls, the FOMC and CPI inside the window, gives about 39%. The forecast is most sensitive to the volatility assumption and to whether the hawkish Fed path is already priced.

## Resolution — 2026-12-13

Resolved **no** (synced from the Metaculus API). The bot's forecast was 39.0% [33.0%, 45.0%]. Official spot peer score: +5.47.
