# What will TSMC's consolidated net revenue for December 2026 be, in NT$ billions?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47369/ |
| **Tournament** | minibench — one shot, window 2026-12-28T11:52:44Z -> 2026-12-28T14:52:44Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 598, IQR [577, 617] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the December row of TSMC's "2026 Monthly Revenue" table (NT$ millions, divided by 1,000), as first published, due 8 January 2027 at 13:30 Taipei time. The last published period is November (NT$561.907bn) [1], so the target is exactly one period ahead. Both bounds (400 and 700) are open.

The arithmetic hinges on the exchange rate. Q4 guidance is US$52.3–54.3bn at an assumed NT$31.8 [2], but the central bank's average closing rates were 32.18 in October, 32.88 in November and 33.04 in December to date [3]. At those rates October plus November is about US$35.33bn. December then needs about NT$561bn for the low end of guidance, 594bn for the midpoint and 627bn for the top. The widely quoted 514 / 546 / 578 use the outdated 31.8 rate.

### Outside view

The reference class is TSMC's last 11 quarters (1Q24–3Q26), predicting the third month from US$ guidance, the actual exchange rate and the first two months.

- US$ revenue beat the guidance midpoint in all 11 quarters, by +0.5% to +4.4% (mean +2.5%). The latest beats were +2.8% (4Q25), +2.0% (1Q26), +1.5% (2Q26) and +3.4% (3Q26) [2][4][5][6].
- Leave-one-out misses on the third month:

| Predictor | Mean absolute miss | RMSE (root mean square error) | Applied to December 2026 |
|---|---|---|---|
| Guidance, adjusted for the first two months' pace | 1.9% | 2.4% | NT$624bn |
| Guidance midpoint + average beat | 3.1% | 3.9% | NT$639bn |
| Average third-month share of the quarter (33.0%) | 7.8% | 10.3% | NT$565bn |
| Average month-on-month change | 9.0% | 12.7% | not used |

- Signed misses of the best predictor, 1Q24 to 3Q26: +0.1, +2.0, +1.6, -3.7, -4.1, -1.1, -0.5, -0.2, +3.1, -0.6, +3.5%.
- Against this, December fell from November in 8 of the 10 years 2016–2025 [7].
- The 11 quarters are all from an upcycle. In a weak quarter, 4Q22, revenue was only US$19.93bn [8]; I could not confirm that quarter's guidance range from the source.

### Inside view

I start from NT$624bn and make two adjustments:

1. **US export rule of 19 November (about -NT$16bn).** TSMC reportedly paused shipments at 16nm and below to Chinese customers without licences [9][10]. This came after the October guidance, and December would carry a full month of it. China was about 5% of Q3 revenue [11], only part of it affected. November's figure already reflects some of the effect.
2. **Analyst estimates sit lower (about -NT$10bn).** Goldman has NT$572.6bn for December [12], and the 26-analyst Q4 average of NT$1.71tn implies about 561bn [13]. I give these limited weight. Goldman's US$54.1bn equivalent for the quarter only works at about 31.8, so it seems to ignore the weaker NT dollar.

The result is a median of NT$598bn, equal to a quarter of about US$53.4bn, just above the guidance midpoint. The interval is wider than the backtest suggests, because the export rule has no precedent in the sample. The lower tail is longer for the same reason.

### Evidence

- 2026 monthly revenue: October 586.890, November 561.907 (-4.3% month on month) [1].
- 3Q26 revenue was US$46.72bn against guidance of US$44.6–45.8bn [2][5].
- NT$ per US$ was 33.031 on 28 December, and December closes ranged from 32.94 to 33.12 [3].
- Bernstein (10 December): if December follows its usual seasonal pattern, Q4 lands about 2% below the guidance midpoint, or close to 4% without the exchange-rate help. It links this to the China halt and calls it temporary [9].
- Analysts cited by Focus Taiwan said TSMC "remains on track" to meet guidance and expected limited export-rule impact [14].
- I found no report of a December earthquake or power disruption, and none of licences being granted.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-28 | no matching market in search results |
| Goldman Sachs | NT$572.6bn for December | 2026-12-10 | Q4 NT$1.721tn [12] |
| Analyst average (26) | Q4 NT$1.71tn, range 1.65–1.78tn | accessed 2026-12-28 | implies December ~561bn, range ~501–631bn [13] |
| Bernstein | Q4 ~2% below guidance midpoint | 2026-12-10 | implies December ~512bn if measured in NT$, ~558bn if in US$ (my arithmetic) [9] |

### What would change my mind

- **Lower (540–565):** evidence that the China halt is larger than about 3% of monthly revenue, or that October included shipments pulled forward from December.
- **Higher (625+):** evidence that licences came through in December or that freed capacity was refilled within the month, which would restore the usual 2–3% beat.

### Sources

1. TSMC 2026 monthly revenue — https://investor.tsmc.com/english/monthly-revenue/2026 (accessed 2026-12-28); backtest also uses the 2024 and 2025 tables on the same site
2. TSMC 3Q26 results and 4Q26 guidance, Form 6-K — https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm (accessed 2026-12-28)
3. Central bank NT$/US$ closing rates — https://www.cbc.gov.tw/en/lp-700-2-1-40.html (accessed 2026-12-28)
4. TSMC 1Q26 results and 2Q26 guidance, Form 6-K — https://www.sec.gov/Archives/edgar/data/1046179/000104617926000199/a1q26e_withguidancexfinal.htm (accessed 2026-12-28)
5. TSMC 2Q26 results and 3Q26 guidance, Form 6-K — https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000451/a2q26e_withguidancexfinal.htm (accessed 2026-12-28)
6. TSMC 1Q26 management report (4Q25 and 1Q26 actuals and exchange rates) — https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-04/5508a9df8981f587c73dbfaf9f577f142e22bbb1/1Q26ManagementReport.pdf (accessed 2026-12-28)
7. StockTitan, December revenue needed for guidance — https://www.stocktitan.net/articles/tsmc-november-2026-revenue-december-needed (accessed 2026-12-28)
8. TSMC 4Q22 results (search summary only) — https://pr.tsmc.com/english/news/2992 (accessed 2026-12-28)
9. Bernstein note, via Longbridge — https://longbridge.com/en/news/308346554 (accessed 2026-12-28)
10. TrendForce on paused Chinese shipments — https://www.trendforce.com/news/2026/12/08/news-new-u-s-curbs-hit-taiwans-asic-design-houses-as-tsmc-reportedly-pauses-chinese-shipments-wafer-starts-at-risk-in-1q27/ (accessed 2026-12-28)
11. China revenue share and licence status — https://www.vlsi.kr/en/tsmc-china-license-hold-asic-en/ (accessed 2026-12-28)
12. Goldman Sachs estimates, via KuCoin News — https://www.kucoin.com/news/flash/goldman-sachs-report-tsmc-november-revenue-surges-64-yoy-ai-and-advanced-nodes-drive-buy-rating (accessed 2026-12-28)
13. Yahoo Finance analyst estimates — https://finance.yahoo.com/quote/TSM/analysis/ (accessed 2026-12-28)
14. Focus Taiwan on November revenue — https://focustaiwan.tw/business/202612100011 (accessed 2026-12-28)

**Question**: [What will TSMC's consolidated net revenue for December 2026 be, in NT$ billions?](https://www.metaculus.com/questions/47369/)
**Date**: 2026-12-28
**Forecast**: Median NT$598bn, IQR [NT$577bn, NT$617bn]
**Thesis**: TSMC beat its US$ guidance midpoint in all of the last 11 quarters, and at the actual ~NT$33 exchange rate the midpoint alone needs about NT$594bn in December, well above the widely quoted 546bn. I shade the backtest's 624bn down for the 19 November US export rule that paused some Chinese shipments and for lower analyst estimates; the size of that halt is what the forecast is most sensitive to.
