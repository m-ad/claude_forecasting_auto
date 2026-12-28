# What will NVIDIA's (NVDA) closing share price be on January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47365/ |
| **Tournament** | minibench — one shot, window 2026-12-28T10:47:13Z -> 2026-12-28T13:47:13Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 138.4, IQR [130.8, 146] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to NVDA's regular-session close on Friday 8 January 2027, in dollars, from the "Close" column (not "Adj Close") of Yahoo Finance's historical table; Stock Analysis is the fallback. The last close is $141.83 (24 December) [1]. Markets are closed on 1 January [7], so nine sessions remain: 28–31 December and 4–8 January. The question range is $100–190 with both bounds open; from $138.2 pre-market, those bounds are −28% and +37% away.

### Outside view

The reference class is a liquid stock over nine sessions, which behaves close to a random walk from its latest price. The last price is therefore the predictor, and volatility sets the width. The last five non-overlapping nine-session windows, computed from the price table [1]:

| Window | From | To | Miss |
|---|---|---|---|
| 21 Oct – 3 Nov | 221.97 | 206.69 | −6.9% |
| 3 Nov – 16 Nov | 206.69 | 156.14 | −24.5% |
| 16 Nov – 30 Nov | 156.14 | 152.55 | −2.3% |
| 30 Nov – 11 Dec | 152.55 | 127.53 | −16.4% |
| 11 Dec – 24 Dec | 127.53 | 141.83 | +11.2% |

The median absolute miss is 11.2%. These windows span the CEO's resignation and reinstatement, so they overstate normal conditions. Four of the five were negative, but I do not extrapolate that: past price direction is a weak guide to the next two weeks.

### Inside view

- **Centre: $138.4.** I start from the pre-market price of about $138.2 rather than the last close, a 2.4% cut. News on the export bill and Cuba is already in that price, so I make no further deduction.
- **Width: about ±5.5% for the IQR.** Options expiring on 8 January imply 45% annualised volatility, with an expected move of ±$10.25 [2]. Realised 20-session volatility is about 69%. I weight the options heavily, because they look forward and price in the holidays, but use about 50–55% to allow for legal and policy headlines.
- **Model.** A simulation with fat-tailed daily moves, started at $137.8, gave a 5–95% range of $117.6–161.2 at 50% volatility and $115.8–163.8 at 55%. My percentiles sit close to the first.

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Price ($) | 117.8 | 123.0 | 130.8 | 138.4 | 146.0 | 154.6 | 160.8 |

Two of the five past windows fall outside this 5–95% range. That is deliberate: both contained scandal shocks, and options do not price a repeat.

### Evidence

- 28 Dec, 06:12–06:15 ET: NVDA pre-market at $138.20–138.29, down about 2.5% [1][3].
- 28 Dec: Nasdaq-100 futures were down 1.18% early on, after a US strike on Cuba and Trump's statement that he would let the chip export bill become law unsigned [4][5].
- 23 Dec: The New York Times reported that SpaceX plans about $250 billion of Nvidia chip purchases in 2027. It rests on one unnamed source, and neither company has confirmed it [8].
- December: SEC and state investigations of Nvidia continue, along with DOJ and Commerce inquiries into Megaspeed-related matters [9]. Singapore was due to charge Megaspeed, not Nvidia, on 28 December.
- Implied volatility has cooled from roughly 61–63% in mid-December to about 46–48% on 24 December [2][6].
- Inside the window: Fed minutes on 30 December, CES from 5 January, and the US jobs report on the morning of 8 January. No Nvidia earnings are due, per the question text.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| NVDA options, 8 Jan expiry | $127.94–148.44 | 2026-12-28 | Expected move, 45.28% implied volatility [2] |
| Polymarket / Kalshi / Manifold | no 8 January market found | 2026-12-28 | |
| Analysts | median target about $200 | Dec 2026 | 12-month view, not used |

### What would change my mind

- **Width:** the forecast is most sensitive to whether the options market's calmer outlook holds. If December's realised volatility persisted, the IQR should be about half as wide again.
- **Upside above $160:** confirmation of the SpaceX purchases, or a policy reversal on China sales.
- **Downside below $119:** charges against Nvidia or its executives, Huang's departure, or Chinese retaliation. I found no scheduled date for any of these.

### Sources

1. Stock Analysis, NVDA price history — https://stockanalysis.com/stocks/nvda/history/ (accessed 2026-12-28)
2. OptionCharts, NVDA expected move — https://optioncharts.io/expected-move/NVDA (accessed 2026-12-28)
3. CoinGlass, NVDA quote — https://www.coinglass.com/stocks/NVDA (accessed 2026-12-28)
4. CNBC, live market updates — https://www.cnbc.com/2026/12/27/stock-market-today-live-updates.html (accessed 2026-12-28)
5. CNBC, Trump and the chip export bill — https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html (accessed 2026-12-28)
6. Market Chameleon, NVDA implied volatility — https://marketchameleon.com/Overview/NVDA/IV/ (accessed 2026-12-28)
7. Market holidays 2027, search summary only — https://www.heygotrade.com/en/news/us-stock-market-holidays-2027/ (accessed 2026-12-28)
8. SpaceX chip report, search summary only — https://americanbazaaronline.com/2026/12/23/spacex-plans-250b-nvidia-chip-purchase-in-2027-report-says-495232/ (accessed 2026-12-28)
9. CNBC on Nvidia's delayed 10-Q, search summary only — https://www.cnbc.com/2026/12/09/nvidia-files-delayed-10-q-after-jensen-huang-return.html (accessed 2026-12-28)

**Question**: [What will NVIDIA's (NVDA) closing share price be on January 8, 2027?](https://www.metaculus.com/questions/47365/)
**Date**: 2026-12-28
**Forecast**: Median $138.4, IQR [$130.8, $146.0]
**Thesis**: Over nine sessions NVDA is close to a random walk, so the forecast centres on the 28 December pre-market price of about $138, not the $141.83 last close. The width follows options for 8 January (about 45% implied volatility), widened because December's realised volatility was near 69%; it is most sensitive to whether that calmer outlook holds.
