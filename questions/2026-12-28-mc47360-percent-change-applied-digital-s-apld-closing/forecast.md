# What will be the percent change in Applied Digital's (APLD) closing stock price from January 7, 2027 to January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47360/ |
| **Tournament** | minibench — one shot, window 2026-12-28T08:21:30Z -> 2026-12-28T11:21:30Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median -0.1, IQR [-6.5, 6.4] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The value is 100 × (C8 − C7) / C7, using the regular-session "Close" column on StockAnalysis.com for 7 and 8 January 2027. Results come out after the close on Thursday 7 January, so C7 is the last price before the results and C8 the first close after them. At the latest close of $11.76 (24 December), $1 is about 8.5%. The range is −35 to +35 with both bounds open, so larger moves are possible. After-hours prices do not count.

### Outside view

The reference class is APLD's own next-day earnings reactions: 17 listed since 2022 [2]. The predictor is "no change", so each move is its own miss:

| Report | Next-day move |
|---|---|
| Oct 2026 | +0.17% |
| Jul 2026 | +0.91% |
| Apr 2026 | −7.99% |
| Jan 2026 | +8.05% |
| Oct 2025 | +16.05% |
| Jul 2025 | +31.01% |
| Apr 2025 | −35.94% |
| Jan 2025 | −1.99% |
| Oct 2024 | −6.89% |

Across all 17, the median absolute move is about 7.0%. Eight were up, eight down and one flat, so there is no directional signal.

### Inside view

I keep the outside view: centre near zero, middle half about ±6.5%. Two considerations roughly offset:

- **Wider:** the stock is very volatile even without news. 30-day implied volatility is 108.5% [3], or about 6.8% per day, and recent sessions include −17.8% and +20.3% [1].
- **Narrower:** the last two reactions were under 1%, and the ±31–36% moves date from 2025, when the company was at an earlier stage.

My 5–95% range (−17.8% to +18.8%) deliberately leaves out the two 2025 extremes; they sit in the tails beyond it. This is a judgement, not a fitted model.

### Evidence

- The company confirmed the 7 January after-close release on 22 December [4]. I found no pre-announcement or date change.
- The question background says shares fell about 6% in the session after the October report. The sources disagree: the 6.04% fall to $23.81 came before the release [5], and the next-day move was +0.17% [2].
- Sentiment is driven by AI data-centre financing. The company recently priced $1.49 billion of 8.5% notes [6]. Short interest of about 26% of float (search summary, not opened) could amplify a move either way.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Options, January report | not found | 2026-12-28 | no implied earnings move located |
| Options, October report | ±9.69% | Oct 2026 | implied move through 9 October expiry [7]; actual +0.17% |
| Prediction markets | not searched directly | 2026-12-28 | none surfaced in the options searches |

### What would change my mind

- A live options-implied move for the 8 January expiry well away from roughly 10% would change the width.
- Results or guidance released before 7 January would remove much of the surprise and narrow the range.

### Sources

1. StockAnalysis, APLD price history: https://stockanalysis.com/stocks/apld/history/ (accessed 2026-12-28)
2. OptionsAI, APLD earnings moves: https://tools.optionsai.com/earnings/APLD (accessed 2026-12-28)
3. Market Chameleon, APLD implied volatility: https://marketchameleon.com/Overview/APLD/IV/ (accessed 2026-12-28)
4. Applied Digital press releases: https://ir.applieddigital.com/news-events/press-releases (accessed 2026-12-28)
5. Benzinga, October 2026 earnings, read as a search summary only: https://www.benzinga.com/markets/earnings/26/10/62234055 (accessed 2026-12-28)
6. Finviz, notes pricing, read as a search summary only: https://finviz.com/news/431496/applied-digital-announces-pricing-of-149-billion-of-senior-secured-notes-to-fund-a-data-center-at-delta-forge-1 (accessed 2026-12-28)
7. Webull, pre-October earnings analysis: https://www.webull.com/news/15703335388447744 (accessed 2026-12-28)

**Question**: [What will be the percent change in Applied Digital's (APLD) closing stock price from January 7, 2027 to January 8, 2027?](https://www.metaculus.com/questions/47360/)
**Date**: 2026-12-28
**Forecast**: Median -0.1%, IQR [-6.5%, 6.4%]
**Thesis**: January 8 is the earnings-reaction day, and APLD's 17 past reactions have a median absolute move of about 7% with no directional lean. Implied volatility near 108% supports wide tails; the forecast is most sensitive to the size of the earnings surprise.
