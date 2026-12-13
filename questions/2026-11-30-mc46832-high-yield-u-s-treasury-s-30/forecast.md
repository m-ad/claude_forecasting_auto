# What will the high yield be at the U.S. Treasury's 30-year bond reopening auction on December 10, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46832/ |
| **Tournament** | minibench — one shot, window 2026-11-30T17:48:26Z -> 2026-11-30T20:48:26Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-10 |
| **Status** | resolved |
| **Current forecast** | Median 5.32, IQR [5.215, 5.43] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the **high yield**, in percent, that TreasuryDirect publishes for the 30-year bond reopening auctioned on Thu 2026-12-10 (closes 13:00 ET). This is a reopening of the 5.375% bond due 2056-11-15. It is not the coupon, the median yield or the secondary-market yield. The question is annulled if the auction is not held by 2026-12-12. Arithmetic: the latest Treasury 30-year par yield is 5.33% on 2026-11-27, and the question text puts the 30-year at about 5.30–5.31% on 2026-11-30. That leaves **8 trading days** to the auction (Dec 1–4 and 7–10). Range 5.0–5.8 with both bounds open; November's 5.441% would resolve as 5.441.

### Outside view

The predictor is a random walk: the current 30-year yield plus the usual auction tail. Realised daily changes in the 30-year par yield over November 2026 had a standard deviation of about 5 bp. Over 8 trading days that gives σ ≈ 14 bp. Past 8-trading-day misses of the "today's yield" predictor in November 2026 [1]:

| From | To | Signed miss |
|---|---|---|
| 11/03 (5.32) | 11/13 (5.47) | +15 bp |
| 11/09 (5.26) | 11/19 (5.40) | +14 bp |
| 11/12 (5.43) | 11/24 (5.30) | −13 bp |
| 11/17 (5.46) | 11/27 (5.33) | −13 bp |
| 11/02 par 5.28 | 11/12 auction 5.441 | +16 bp |

The misses run in both directions, roughly ±13–16 bp. 2026 auction tails against the when-issued yield have been small: Apr +0.5, May +0.5, Sep −2.7, Oct +0.1 and Nov +0.4 bp [2][5].

### Inside view

- **Median 5.32%**: the current yield of about 5.31%, plus about 1 bp for the typical tail after the soft November sale (bid-to-cover 2.36, the lowest since June). No directional drift. The December hike is about 90%+ priced, and the long end has recently traded on term premium and supply.
- **Width**: I raise σ to about 16 bp because three binary events fall in the window: the November jobs report (Dec 4), the FOMC decision and Summary of Economic Projections (Dec 9), and November CPI on auction morning (Dec 10). The tails are fat.
- **Skew**: slightly to the upside. 28 of 30 strategists see risks to yields tilted higher [6], and the October 2026 auction printed 5.618% in a selloff.
- **Resulting distribution**: p5 5.06, p10 5.12, p25 5.215, p50 5.32, p75 5.43, p90 5.53, p95 5.59. About half of the past misses land inside the IQR and all of them inside p5–p95.

### Evidence

- 30-year par yield [1]: 5.43 on 11/12, a peak of 5.47 on 11/13, 5.31 on 11/20, 5.24 on 11/25 and 5.33 on 11/27. The 10-year was 4.94 on 11/27.
- November 12 auction [2]: $25bn at 5.441% against a when-issued yield of 5.437%, a 0.4 bp tail. Bid-to-cover was 2.36 and dealers took 11.4%.
- Fed pricing: Polymarket had a 25 bp December hike at 87.5% and 50+ bp at 9.3% (synced 2026-11-16) [4]. Citi expects a December hike [3].
- Supply: the November refunding kept coupon auction sizes unchanged, with December cuts limited to bills [7]. Treasury has doubled its long-end buybacks since September 2026 [8].
- No November CPI consensus is published yet. October CPI rose 0.4% month on month, with core flat [9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Kalshi | no contract found on the Dec 10 30-year level | 2026-11-30 | |
| Polymarket (Fed, December) | 25 bp hike 87.5% | 2026-11-16 | via CryptoSlate |
| Reuters strategist poll | 10-year ~5% in 3 months, risks higher | ~Nov 2026 | |

### What would change my mind

The forecast is most sensitive to the November CPI print on auction morning and to the tone of the December 9 FOMC Summary of Economic Projections. A hot core CPI (≥0.4% month on month) combined with a hawkish dot plot could push yields 20+ bp higher, toward the October level of about 5.6%. A soft print plus a "one and done" signal would move them toward 5.1%.

### Sources

1. U.S. Treasury, Daily Treasury Par Yield Curve Rates, November 2026 — https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611 (accessed 2026-11-30)
2. Newsquawk, "US sells USD 25bln of 30-year bonds; Tail 0.4bps" — https://www.newsquawk.com/headlines/us-sells-usd-25bln-of-30-year-bonds-tail-04bps- (accessed 2026-11-30)
3. investingLive, "Citi now expects a December Fed rate hike" — https://investinglive.com/central-banks/icymi-citi-now-expects-a-december-fed-rate-hike-after-hotter-september-us-inflation/ (accessed 2026-11-30)
4. CryptoSlate Polymarket tracker, "Fed Decision in December?" — https://cryptoslate.com/predictions/market/fed-decision-in-december-2026/ (accessed 2026-11-30)
5. investingLive, "US treasury sells $22 billion of 30 year bonds at a high yield of 5.618%" — https://investinglive.com/news/us-treasury-sells-22-billion-of-30-year-bonds-at-a-high-yield-of-5-618/ (accessed 2026-11-30)
6. roic.ai / Reuters poll, "Treasury yields seen falling but forecasts rise sharply" — https://www.roic.ai/news/treasury-yields-seen-falling-but-forecasts-rise-sharply-reuters-poll-10-07-2026 (accessed 2026-11-30)
7. U.S. Treasury, TBAC recommended financing table, Nov 2026 — https://home.treasury.gov/system/files/221/TBACRecommendedFinancingTableByRefundingQuarter-11042026.pdf (accessed 2026-11-30)
8. CME Group, "Can Treasury buyback reverse bearish sentiment in bonds" — https://www.cmegroup.com/insights/economic-research/2026/can-treasury-buyback-reverse-bearish-sentiment-in-bonds.html (accessed 2026-11-30)
9. CFO Dive, October CPI — https://www.cfodive.com/news/inflation-unexpectedly-falls-shutdown-crimped-measurement-Fed-Federal-Reserve/808325/ (accessed 2026-11-30)

**Question**: [What will the high yield be at the U.S. Treasury's 30-year bond reopening auction on December 10, 2026?](https://www.metaculus.com/questions/46832/)
**Date**: 2026-11-30
**Forecast**: Median 5.32%, IQR [5.215%, 5.43%]
**Thesis**: The forecast is a random walk from the ~5.31% 30-year yield on Nov 30 (Treasury par curve), plus the ~1 bp typical 2026 auction tail. The width comes from November's ~5 bp/day realised volatility over 8 trading days, widened for the jobs report, FOMC and same-morning CPI. It is most sensitive to the Dec 10 CPI print and the Dec 9 FOMC dots.

## Resolution — 2026-12-13

Resolved **5.3** (synced from the Metaculus API). The bot's forecast was 5.32 [5.215, 5.43]. Official spot peer score: +4.79.
