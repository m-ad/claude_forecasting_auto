# Will the S&P 500 close above 7,000 on 24 December 2026 (NYSE/Nasdaq early-close session)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47071/ |
| **Tournament** | minibench — one shot, window 2026-12-14T03:37:23Z -> 2026-12-14T06:37:23Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 64.0%, IQR [58.0%, 69.0%] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

YES if the "Close" for Thursday 24 December 2026 (early close, 1:00 p.m. ET) on Yahoo Finance's ^GSPC history page is strictly **above 7,000.00**. Credible sources are the fallback if Yahoo has no row; if the session is cancelled, the question is annulled. Arithmetic: the last close was 7,066.17 on Fri 2026-12-11 [1], so 7,000 is 0.94% below it (66 points). Nine sessions remain (Dec 14, 15, 16, 17, 18, 21, 22, 23, 24). S&P futures were +0.4% to +0.7% in Sunday/Asia trading on 2026-12-14 [2][3], which puts the effective start near ~7,100 and the cushion near 1.4%. At VIX 23.25 [4] (~1.45% a day), the 9-session 1σ is about 4.0–4.4%, so the cushion is about 0.35σ.

### Outside view

Reference class: the probability that a random walk for 9 trading days stays above a level 1–1.5% under the start. With lognormal σ of 3.5–4.5% over the window and seasonal drift of +0.3%, P(close > 7,000) is 61–64% from 7,066 and 65–69% from ~7,100 (my calculation, with a fat-tailed t check about 1 pp lower). Seasonality: the second half of December has been positive in about 78–80% of years since 1950, averaging +1.2% to +1.7% [5]. The big exception is 2018, after a hawkish December hike: the index fell 7.7% from 18 to 24 December [6].

### Inside view

- **+** Futures rebounding about 0.5% after a 3.2% weekly loss, with Asia rallying on tech (Nikkei +2%) [2][3]. A stopgap funding bill averted a government shutdown [2].
- **+** Seasonality and year-end flows. The window ends in the first Santa-rally session.
- **−** The setting looks like 2018: a hawkish hike (to 4.00–4.25%, with about 80% odds of a January hike priced in), AI-financing stress (Nscale pausing a data-centre project), and the index below its 200-day average (~7,300+) [4][6][7]. BTIG sees a possible break below 7,000 toward 6,600, with breadth not yet washed out [8].
- **±** Several catalysts fall inside the window: Oracle reports Monday after the close (options imply a ~15% stock move, a direct AI-capex/financing read) [9], PPI is out Tuesday [10], and Micron reports and triple witching land on Thu/Fri [10].
- Options as of 2026-12-10 priced a Dec-24 SPX move of ±3.15% (IV 20%) [11]. Implied vol is usually above realised vol, which slightly favours staying above a nearby strike.

Net: 64%. Starting from a 66–67% model value at ~7,100, I shade down for momentum and fat left tails in a hawkish, AI-credit-stress regime, and for the chance that the Sunday futures bounce fades.

### Evidence

- Close of 7,066.17 on 2026-12-11; 7,046.57 on 2026-12-10 (−2.91%); week −3.2% [1].
- ES futures +0.4–0.6% on Sunday 2026-12-13 and +0.48–0.72% in the Asia session on 2026-12-14 [2][3].
- VIX 23.25 on 2026-12-11, down from 26.23 [4].
- Second half of December positive about 78–80% of the time since 1950 [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Kalshi / Polymarket | no Dec-24 contract found | 2026-12-14 | year-end Kalshi pages stale |
| SPX options | ±3.15% expected move to Dec 24 | 2026-12-10 | [11] |

### What would change my mind

How Oracle's results land on Monday night. A second AI-financing shock that sends the index back toward 7,000 within the first two sessions would bring the forecast close to a coin flip. A hold above 7,150 by midweek would push it to about 75–80%.

### Sources

1. https://portfolio-terminal.com/markets/stock-market-close/december-11-2026 (accessed 2026-12-14)
2. https://www.cnbc.com/2026/12/13/stock-market-today-live-updates.html (accessed 2026-12-14)
3. https://bloomberg.com/news/articles/2026-12-13/stock-market-today-dow-s-p-live-updates (accessed 2026-12-14)
4. https://www.insiderfinance.io/vix (accessed 2026-12-14)
5. https://finance.yahoo.com/news/p-500-looks-headed-strong-130102801.html (accessed 2026-12-14)
6. https://www.investing.com/news/stock-market-news/weekly-market-drivers-fed-hikes-and-ai-funding-doubts-drag-indexes-3-lower-93CH-5082595 (accessed 2026-12-14)
7. https://www.cnbc.com/2026/11/18/sp-500-falls-below-200-day-moving-average.html (accessed 2026-12-14)
8. https://seekingalpha.com/news/4681672-btig-sees-more-downside-for-sp-500-as-complacency-returns (accessed 2026-12-14)
9. https://chipdispatch.com/articles/oracle-braces-for-biggest-earnings-swing (accessed 2026-12-14)
10. https://www.schaeffersresearch.com/content/news/2026/12/10/the-week-ahead-inflation-data-final-triple-witching-of-2026 (accessed 2026-12-14)
11. https://optioncharts.io/options/$SPX/expected-move (accessed 2026-12-14)

**Question**: [Will the S&P 500 close above 7,000 on 24 December 2026 (NYSE/Nasdaq early-close session)?](https://www.metaculus.com/questions/47071/)
**Date**: 2026-12-14
**Forecast**: Median 64.0%, IQR [58.0%, 69.0%]
**Thesis**: The index (7,066 on Dec 11, futures ~+0.5% on Dec 14) has roughly a 1–1.4% cushion over 7,000 with 9 sessions left. At ~4% window volatility plus favourable late-December seasonality, a random-walk model gives about 66%. I shade it down for the hawkish-Fed and AI-financing sell-off regime (2018 analogue, below the 200-day average). The forecast is most sensitive to how Oracle's Dec 14 earnings land on AI-financing fears.

## Resolution — 2026-12-26

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 64.0% [58.0%, 69.0%]. Official spot peer score: +4.32.
