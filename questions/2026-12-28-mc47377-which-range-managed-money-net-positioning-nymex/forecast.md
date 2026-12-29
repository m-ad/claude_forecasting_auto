# Which range will managed-money net positioning in NYMEX WTI crude oil futures fall into in the CFTC Commitments of Traders report released January 8, 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47377/ |
| **Tournament** | minibench — one shot, window 2026-12-28T21:59:17Z -> 2026-12-29T00:59:17Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 43.0%, IQR [36.0%, 49.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The option containing managed-money long minus short for "WTI-PHYSICAL" (NYMEX, code 067651) in
the CFTC Disaggregated **futures-only** report covering Wednesday January 6, 2027, due January 8.
Spreading positions and the futures-and-options figure are excluded. If that report is late, it
still resolves the question.

- **Latest published value:** 150,200 - 140,520 = **+9,680**, as of Monday December 21 [1].
- **Horizon:** December 21 to January 6 is 16 calendar days, or about 11 trading days. The
  question text calls the unknown "narrow" (January 5-6 flow only), but that holds only for
  someone who has seen the January 4 data. This forecast is made on December 28.
- **Reports in between:** December 30 (as of December 28), January 4 (as of December 30, my
  inference) and January 6 (as of January 4) [3].
- **Distance to the edges:** 9,680 down to zero, 5,320 up to +15,000, 20,320 up to +30,000 and
  24,680 down to -15,000. The median one-week absolute change since January 2025 is about 11,000.

### Outside view

Reference class: changes in this same series, from the CFTC public reporting data [2].

| Sample | n | Standard deviation | Note |
|---|---|---|---|
| Two-week change, last 60 weekly reports | 58 | 21,000 | median absolute change 15,700 |
| Two-week change, last 26 weekly reports | 24 | 18,500 | mostly the September-October sell-off |
| Two-week change when net started within ±35,000 (since January 2025) | 23 | 20,000 | the closest regime |

Applying the 23 near-flat-start changes to +9,680 gives 13% / 26% / 26% / 22% / 13% across the five
options, lowest to highest.

Using the last value as the predictor, late December to early January missed as follows:

| Year-end | Start | End | Miss |
|---|---|---|---|
| 2021-22 | 216,913 | 233,355 | +16,442 |
| 2022-23 | 162,672 | 138,840 | -23,832 |
| 2023-24 | 87,328 | 66,563 | -20,765 |
| 2024-25 | 186,914 | 253,879 | +66,965 |
| 2025-26 | 11,360 | 24,528 | +13,168 |

Over the last eight year-ends, four rose and four fell, so there is no reliable seasonal direction.

### Inside view

I centre on about +9,000 with a standard deviation of about 15,000-16,000 and fat tails (my
judgement, checked against a Student-t grid in `model.py`).

- **Narrower than the raw history.** Gross longs have stayed between 140,000 and 154,000 since
  November 10. Net has stayed between about -8,000 and +16,000 in the seven reports since
  November 17. Part of the window is thin holiday trading.
- **Price since the last report: about -4,000.** Net has recently moved with price: -7,675 on
  December 14 (WTI 77.52), -645 on December 16 (78.34) and +9,680 on December 21 (81.67). WTI then
  rose to 84.34 on December 22 and fell back to 79.89 by December 28. That suggests a net somewhat
  below +9,680 now. It rests on three points, so I give it modest weight.
- **Short covering: about +3,000.** Kpler said trend followers had begun covering shorts on
  December 21. At the 2025-26 year-end, which started from a similar level, shorts fell from
  135,446 to 124,243 in two weeks.

| Option | Probability |
|---|---|
| Below -15,000 | 5% |
| -15,000 to under 0 | 21% |
| 0 to under +15,000 | 43% |
| +15,000 to under +30,000 | 23% |
| +30,000 or more | 8% |

### Evidence

- Managed-money net, futures only: November 10 +25,714; November 17 +15,814; November 24 +11,914;
  December 1 +11,962; December 8 -5,920; December 14 -7,675; December 16 -645; December 21 +9,680 [1][2].
- WTI settled at 81.67 on December 21 [5], 81.29 on December 23 after falling 3.62% [6], and 79.89
  on December 28, down 1.3% on a stronger dollar in thin trading [7].
- The CFTC moved to twice-weekly reports in December 2026. The January 8 release fits the rule that
  Friday reports cover the previous Wednesday [3][4].
- I found no OPEC+ meeting scheduled before January 6. US-Iran diplomacy and attacks on tankers
  near Hormuz are the main sources of a sudden price move.
- The Bloomberg Commodity Index cuts its WTI weight from 6.64% to 6.41% in the January roll [8]. I
  made no adjustment, because index flows sit mostly outside managed money.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Kalshi | none found | 2026-12-28 | no market on positioning or on WTI in January 2027 |
| Polymarket (via an aggregator) | WTI touches $85 in December 12%; touches $75 9.3% | about 2026-12-28 | price only; $31.3K volume [9] |
| OVX (oil volatility index) | 36.79 | 2026-12-24 | about 6-8% one-standard-deviation price move over the horizon [10] |

### What would change my mind

- **The December 28 positions, due December 30.** A net above +15,000 would show short covering
  outlasted the price drop and make +15,000 to +30,000 the leading option. A negative net would make
  the -15,000 to 0 range about as likely as the current favourite.
- **A break in WTI from its recent $76-84 range.** An attack on Gulf export facilities would favour
  the +30,000 tail, and a US-Iran agreement would favour the net-short options.

### Sources

1. CFTC, Disaggregated futures-only petroleum report, https://www.cftc.gov/dea/futures/petroleum_lf.htm (accessed 2026-12-28)
2. CFTC public reporting API, disaggregated futures-only data, https://publicreporting.cftc.gov/resource/72hh-3qpy.json (accessed 2026-12-28)
3. CFTC release schedule, https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm (accessed 2026-12-28)
4. CFTC Release 9336-26, https://www.cftc.gov/PressRoom/PressReleases/9336-26 (accessed 2026-12-28; read by a research scout)
5. Rigzone, December 21 oil report, https://www.rigzone.com/news/wire/oil_extends_gains_as_supply_risks_mount-21-dec-2026-185368-article/ (accessed 2026-12-28)
6. CNBC, December 23 oil report, https://www.cnbc.com/2026/12/23/oil-price-today-wti-brent-hormuz.html (accessed 2026-12-28)
7. Rigzone, December 28 oil report, https://www.rigzone.com/news/crude_falls_as_stronger_dollar_limits_gains-28-dec-2026-185416-article (accessed 2026-12-28)
8. Bloomberg Commodity Index 2027 target weights, https://www.morningstar.com/news/pr-newswire/20261029ny83870/bloomberg-commodity-index-2027-target-weights-announced (accessed 2026-12-28; search summary only)
9. Polymarket December WTI market via an aggregator, https://polymarkets.co.il/en/market/what-price-will-wti-hit-in-december-2026/ (accessed 2026-12-28; read by a research scout)
10. FRED, OVX series, https://fred.stlouisfed.org/series/OVXCLS (accessed 2026-12-28; read by a research scout)

**Question**: [Which range will managed-money net positioning in NYMEX WTI crude oil futures fall into in the CFTC Commitments of Traders report released January 8, 2027?](https://www.metaculus.com/questions/47377/)
**Date**: 2026-12-28
**Forecast**: Median 43.0% (Zero or net long by under 15,000 contracts (net from 0 to under +15,000)), IQR [36.0%, 49.0%]
**Thesis**: Managed money was net long 9,680 contracts on December 21, and two-week changes in this series typically have a standard deviation near 20,000, so the 0 to +15,000 range leads without dominating. Lower WTI prices since then roughly offset signs of short covering. The forecast is most sensitive to the December 28 positions, due December 30.
