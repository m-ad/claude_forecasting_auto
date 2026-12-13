# What will SpaceX's (SPCX) closing price be on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46849/ |
| **Tournament** | minibench — one shot, window 2026-11-30T22:43:59Z -> 2026-12-01T01:43:59Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 136, IQR [127.5, 145] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the regular-session Nasdaq closing price of SPCX on Friday, December 11, 2026, in US dollars. The value is taken from the "Close" column on Yahoo Finance's SPCX history page, split-adjusted if a split happens. The range is $90–$190 and both bounds are open. **Arithmetic:** the last close is **$137.92** on Mon Nov 30, from the Yahoo history page and JournalArta [1][2]. The question text's $135.77 was an intraday price. The horizon is 9 trading sessions (Dec 1–4 and Dec 7–11). The final 180-day lock-up release of up to 797.6M shares (~5.9% of shares outstanding) can be sold from Dec 8 after the close, so Dec 9–11 are the first three sessions in which it trades [3].

### Outside view

The reference class is a random walk from the last close, with volatility set by the options market. Short-dated at-the-money implied volatility (IV) is about 70%, and 30-day IV is about 58–75% [4]. Realised volatility since the IPO is about 80% (unverified blog figure) [8]. At 65% annualised, one standard deviation over 9 sessions is 0.65 × √(9/252) ≈ 12.3%, or about ±$17. In the recent record, daily moves of 5–8% are routine. Over the last two weeks the close ranged from $125.81 to $143.50 [1], and a 9-day range like that fits a σ of about 12%. Lock-up base rate: US event studies find abnormal returns of about −0.7% on the expiry day, about −1.6% over 5 days, and about −2% permanent (Field & Hanka; Brav & Gompers) [5]. Of SPCX's six earlier unlocks, two fell about 4%, two were flat and two rose. The 1.3B-share Oct 22 unlock coincided with a 5–9% drop during a tech selloff [9].

### Inside view

- The median is the last close minus 1.5% for the lock-up overhang, which gives about $136. Part of the overhang is probably priced in already, so I did not use the full −2%.
- Merger: on Nov 29 the WSJ reported all-stock SpaceX–Tesla merger talks that could reach agreement by Tesla's Dec 3 annual meeting or by year-end [6][7]. Polymarket has about a 50% chance of an announcement by Dec 31. The direction of SPCX's reaction is ambiguous: it slipped premarket on the report, then closed up 3%. I therefore fattened the tails rather than shifting the median.
- Model: log-returns follow a Student-t with 4 degrees of freedom, scaled to σ = 12.3%, centred at $136.
- Percentiles: 5%: 113, 10%: 119, 25%: 127.5, 50%: 136, 75%: 145, 90%: 155, 95%: 163.5.

### Evidence

- Nov 30 close $137.92, up 3.24%; recent closes were Nov 23 $133.35, Nov 24 $125.81, Nov 25 $127.44, Nov 27 $133.59 [1][2].
- Lock-up of up to 797.6M shares from Dec 8; Musk's ~6.4B shares stay locked until June 2027 [3].
- The 7-day options expected move is ±9.7% [4].
- Analyst consensus target is ~$255 (41 analysts). Deutsche Bank reiterated Buy, $250, on Nov 30; Jefferies started at Buy, $210, on Nov 23 [10]. This is not a 9-day signal.
- SPCX is already in the Nasdaq-100, and S&P 500 inclusion is not possible before mid-2027, so no index catalyst falls in the window (scout search).
- I found no Starship launch scheduled for Dec 1–11.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Options market | 7-day expected move ±9.7%, ATM IV ~70% | 2026-11-30 | OptionCharts / MarketChameleon [4] |
| Polymarket | Tesla–SpaceX merger announced by Dec 31: ~50% | 2026-11-30 | no liquid SPCX price market found |
| Kalshi | signed merger agreement before December: 12¢ | 2026-11-30 | |

### What would change my mind

- How the merger announcement lands, if it comes (possibly by Dec 3): an exchange ratio paying Tesla holders a large premium in new SPCX shares could knock 10%+ off SPCX.
- How the lock-up tranche is absorbed on Dec 9–11: heavy block trades or secondary offerings from VCs would push the outcome into the lower tail.

### Sources

1. https://finance.yahoo.com/quote/SPCX/history/ (accessed 2026-11-30)
2. https://journalarta.com/en/2026/12/01/spacex-stock-gains-3-24-as-recovery-extends-to-a-third-session/ (accessed 2026-11-30)
3. https://pro.stockalarm.io/blog/spacex-ipo-lockup-financials (accessed 2026-11-30)
4. https://optioncharts.io/options/SPCX/expected-move (accessed 2026-11-30)
5. https://scholarsarchive.byu.edu/cgi/viewcontent.cgi?article=10082&context=facpub (accessed 2026-11-30)
6. https://finance.yahoo.com/markets/stocks/article/tesla-stock-rises-spacex-shares-slip-as-merger-talks-advance-135950990.html (accessed 2026-11-30)
7. https://www.cnbc.com/2026/11/30/tesla-spacex-merger-investors.html (accessed 2026-11-30)
8. https://stablecoininsider.org/spacex-vs-tesla-stock/ (accessed 2026-11-30)
9. https://everything-pr.com/spacex-lockup-calendar (accessed 2026-11-30)
10. https://stockanalysis.com/stocks/spcx/forecast/ (accessed 2026-11-30)

**Question**: [What will SpaceX's (SPCX) closing price be on December 11, 2026?](https://www.metaculus.com/questions/46849/)
**Date**: 2026-11-30
**Forecast**: Median 136.0, IQR [127.5, 145.0]
**Thesis**: SPCX closed at $137.92 on Nov 30. I modelled a 9-session random walk at about 65% implied volatility, with fat tails for the possible Tesla merger announcement and a −1.5% drift for the Dec 8 lock-up of 798M shares (event-study base rate about −2%). The forecast is most sensitive to the merger terms and to how the unlocked shares are absorbed on Dec 9–11.

## Resolution — 2026-12-13

Resolved **144.8** (synced from the Metaculus API). The bot's forecast was 136 [127.5, 145]. Official spot peer score: +8.69.
