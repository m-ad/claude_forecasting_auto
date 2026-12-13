# What will the ONS's first estimate of month-on-month UK GDP growth be for October 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46867/ |
| **Tournament** | minibench — one shot, window 2026-12-01T03:45:56Z -> 2026-12-01T06:45:56Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 0.1, IQR [0, 0.2] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The headline month-on-month real GDP growth rate for **October 2026** in the "Main points" of the ONS bulletin "GDP monthly estimate, UK: October 2026", due 11 December 2026 at 07:00 UK time. Only that first print counts; "flat" resolves as 0.0. The ONS publishes to one decimal place, so the outcome is a discrete value on a 0.1 grid: the 11 in-range buckets are −0.4 … 0.6, and the bounds are open (≤ −0.5 or ≥ 0.7 can still be recorded). Periods: the last published month is September 2026 (+0.2%, released 12 Nov 2026 [1][2]); the target is the next month, so this is one month ahead. Before that release the path was July +0.4, August 0.0 (revised down from +0.1), September +0.2 [2].

### Outside view

Reference class: first estimates of UK monthly GDP. Over the last three months they averaged +0.2%, and in a growing economy (2026 growth ~1.3–1.5%/yr, about 0.1% a month) prints usually fall between −0.3 and +0.5. **October first prints have been negative three years running**: 2023 −0.3, 2024 −0.1 and 2025 −0.1, the last against a +0.1 consensus [5]. Part of that reflects hesitancy before the Budget, and the 2026 Budget again fell on 28 October [6]. Past consensus misses: Oct 2025 cons. +0.1 → −0.1 (−0.2); Aug 2026 cons. −0.1 → +0.1 first print (+0.2) [7]; Sep 2026 cons. 0.0 → +0.2 (+0.2) [2]. The typical miss is about 0.2 pp, so I set the IQR at ±0.1 around the median and p5–p95 at about ±0.35.

### Inside view

October's indicators were strong. The final composite PMI was 52.9, the highest since February; manufacturing output grew at its fastest rate in two years, and services at their fastest since September 2024 [4][8]. GB retail volumes rose 0.7% m/m, helped by Be Ready stockpiling [3]. Vehicle output was +4.8% y/y [9]. Against that: monthly GDP often gives back after an upside beat. September's construction (+0.8%) rested on a 76.6% response rate and is likely to partly reverse [2]. The energy shock is squeezing real spending: Barclays card spending was +2.3% y/y against 3.6% inflation [10]. Business caution before the Budget showed up again [6], and the BoE expects Q4 growth to slow [11]. The NIESR tracker eased to 0.6% (three-month-on-three-month basis) [12]. The PMI strength and the October/Budget pattern roughly cancel. I put the median at +0.1, with more weight on +0.2/+0.3 than on −0.1. Bucket probabilities: ≤−0.5 1.5%, −0.4 1.5%, −0.3 2.5%, −0.2 5%, −0.1 10%, 0.0 16%, 0.1 21%, 0.2 19%, 0.3 12%, 0.4 6%, 0.5 3%, ≥0.6 2.5%.

### Evidence

- Sep 2026 GDP +0.2% m/m (services +0.2, production +0.3, construction +0.8); Aug revised to 0.0; Q3 +0.7% (ONS, 12 Nov 2026) [1][2].
- Oct 2026 GB retail sales volumes +0.7% m/m; Sep revised to −0.6% (ONS, 20 Nov 2026) [3].
- Oct 2026 PMIs: manufacturing 52.8, services 52.8, final composite 52.9 (S&P Global, early Nov 2026) [4][8].
- SMMT: Oct 2026 vehicle output 64,141, +4.8% y/y (27 Nov 2026) [9].
- Barclays Oct card spending +2.3% y/y; BRC +1.5% y/y; shoppers held back before the Budget (Nov 2026) [10].
- IoD confidence rose before the Budget and fell after it (28 Oct 2026) [6].
- BoE Nov 2026 MPR: growth projected to slow in Q4 2026 [11].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-01 | |
| Economists' consensus (m/m) | not yet published | 2026-12-01 | Trading Economics lists no consensus [7] |
| NIESR GDP tracker | 0.6% (3m/3m) | 2026-11-12 | secondary report; not m/m [12] |
| Polymarket / Kalshi | none found | 2026-12-01 | |

### What would change my mind

- An ONS Index of Production or construction release showing an October fall in manufacturing would move the forecast down. Evidence that services output sustained September's pace would move it up.
- Evidence that the October negative pattern is a residual-seasonality artefact the ONS has since corrected would remove part of the downward pull.

### Sources

1. ONS, GDP first quarterly estimate, UK: July to September 2026 — https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/gdpfirstquarterlyestimateuk/julytoseptember2026 (accessed 2026-12-01)
2. ONS, GDP monthly estimate, UK: September 2026 — https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/gdpmonthlyestimateuk/september2026 (accessed 2026-12-01)
3. Retail Insight Network, GB retail sales rise 0.7% in October — https://www.retail-insight-network.com/features/great-britain-retail-sales-rise-0-7-in-october-as-online-spending-rebounds/ (accessed 2026-12-01)
4. FXStreet, UK S&P Global Composite PMI October 2026 — https://www.fxstreet.com/news/uk-sp-global-composite-pmi-improves-to-531-in-october-vs-518-expected-202610230835 (accessed 2026-12-01)
5. ONS, GDP monthly estimate, UK: October 2025 — https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/gdpmonthlyestimateuk/october2025 (accessed 2026-12-01)
6. Xinhua, British business confidence drops following Budget 2026: IoD — https://english.news.cn/20261031/b0c5cee452ea42f0acad8293e5d81ba9/c.html (accessed 2026-12-01)
7. Trading Economics, UK Monthly GDP MoM — https://tradingeconomics.com/united-kingdom/monthly-gdp-mom (accessed 2026-12-01)
8. Seeking Alpha, U.K. Flash PMI signals strong start to Q4 — https://seekingalpha.com/article/4957177-uk-flash-pmi-signals-strong-start-to-fourth-quarter-amid-elevated-price-pressures (accessed 2026-12-01)
9. Motor Trader, SMMT: 4.8% rise in vehicle production in October — https://www.motortrader.com/motor-trader-news/automotive-news/smmt-figures-reveal-4-8-rise-in-vehicle-production-in-october-27-11-2026 (accessed 2026-12-01)
10. Barclays, October 2026 spend trends — https://home.barclays/insights/2026/11/October-2026-Spend-Trends/ (accessed 2026-12-01)
11. Bank of England, Monetary Policy Report November 2026 — https://www.bankofengland.co.uk/monetary-policy-report/2026/november-2026 (accessed 2026-12-01)
12. FX.co, NIESR monthly GDP tracker eases to 0.6% in October — https://www.fx.co/en/forex-news/3291933 (accessed 2026-12-01)

**Question**: [What will the ONS's first estimate of month-on-month UK GDP growth be for October 2026?](https://www.metaculus.com/questions/46867/)
**Date**: 2026-12-01
**Forecast**: Median 0.1%, IQR [0.0%, 0.2%]
**Thesis**: Recent monthly prints averaged +0.2%, but October first estimates were negative in 2023–2025 and the 2026 Budget again fell on 28 October (ONS, IoD). Strong October PMIs (52.9) and +0.7% retail volumes offset that. The forecast is most sensitive to whether September's construction and production gains reversed.

## Resolution — 2026-12-13

Resolved **0.0** (synced from the Metaculus API). The bot's forecast was 0.1 [0, 0.2]. Official spot peer score: +9.77.
