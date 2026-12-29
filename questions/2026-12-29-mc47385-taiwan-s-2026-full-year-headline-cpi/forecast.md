# Will Taiwan's 2026 full-year headline CPI inflation be reported at 2.09% or higher?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47385/ |
| **Tournament** | minibench — one shot, window 2026-12-29T04:09:59Z -> 2026-12-29T07:09:59Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 17.0%, IQR [11.0%, 24.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The release by Taiwan's statistics office (DGBAS) on 8 January 2027, 16:00 Taipei, must state the January–December 2026 average change in the headline consumer price index (CPI) as 2.09% or higher; 2.08% is NO, and later revisions do not count. The last published period is November 2026 and the target adds one month, December.

**Arithmetic.** The November index is 112.95 and the January–November average is 111.77 [1]. The 2025 average is 109.60 and the December 2025 index is 110.25 [4]. A published 2.09% needs a 2026 average of 111.89 (111.88 gives 2.08%), so December must be about 113.17–113.19. That is **+0.2% month on month, or about 2.65–2.67% year on year**. The question text estimates +0.1% and 2.6%, which looks too low. The published 2.04% year-to-date figure is rounded: the eleven monthly rates (0.71, 1.75, 1.20, 1.72, 2.19, 2.56, 2.52, 2.05, 2.76, 2.35, 2.53) average only 2.03% [1].

### Outside view

December month-on-month changes I could find, not seasonally adjusted:

| December | m/m | At least +0.2%? |
|---|---|---|
| 2019 | +0.04% [9] | no |
| 2020 | +0.03% [10] | no |
| 2022 | +0.16% (search result only) | no |
| 2024 | −0.02% [6] | no |
| 2025 | +0.07% [4] | no |

That is 0 of 5, with a mean of +0.06%. I could not establish 2021 or 2023; one unclear item shows +0.29% for a December. Allowing for the small sample, the base rate is roughly 10–20%.

### Inside view

I simulated index levels consistent with the published monthly rates, rounding and the 2025 average (`model.py`), allowing small revisions to September–November. With December m/m centred on +0.08% and a standard deviation of 0.13 points, YES comes out at 22%. The range is 9% to 34% across centres of +0.04% to +0.12% and standard deviations of 0.10 to 0.16. The standard deviation is my judgement, not a measured forecast error.

- **Centre.** DGBAS expects December's annual rate to be similar to November's 2.53%, which means about +0.08% m/m.
- **Upward.** Eggs, handsets and dining out are rising, and fuel is flat this December after falling last December.
- **Downward.** Vegetables are easing after the October typhoon, and the airline fuel surcharge was cut by about 19%.

I settle at 17%, a little below the central run, because the central bank's 2.07%, made with November data in hand, implies a December rate of only about 2.4–2.5%.

### Evidence

- 8 Dec: DGBAS said December's annual rate should be similar to November's and the full year close to its 2.07% forecast [2][3].
- 17 Dec: the central bank raised its 2026 forecast from 2.03% to 2.07% [5].
- November's +0.03% m/m included vegetables +3.40% and fruit +2.57% from typhoon effects; core CPI fell 0.10% m/m [1].
- Petrol was unchanged at NT$32.7 per litre through November and December [11].
- The fuel surcharge on international routes was cut from 7 December [7]; egg prices rose on 7 December [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-29 | |
| Central bank | 2.07% full year | 2026-12-17 | made after the November release |
| DGBAS | 2.07% full year | 2026-11-27 | reaffirmed as close on 8 December |
| Cathay/National Taiwan University, BofA, HSBC | 2.10% full year | December 2026 | as listed in the question text; the main argument for YES |

### What would change my mind

The forecast is most sensitive to December's m/m change. Evidence of retail vegetable prices holding up, or a jump in travel and handset prices, would push it towards +0.2% and make this close to even. An upward revision of September–November totalling about 0.1 index points would lower the bar by the same amount.

### Sources

1. https://ws.dgbas.gov.tw/001/Upload/463/relfile/10980/236918/newstotal11511.pdf (accessed 2026-12-29)
2. https://cna.com.tw/news/afe/202612080251.aspx (accessed 2026-12-29)
3. https://ec.ltn.com.tw/article/breakingnews/5666720 (accessed 2026-12-29)
4. https://ws.dgbas.gov.tw/001/Upload/463/relfile/10980/235723/newstotal11412.pdf (accessed 2026-12-29)
5. https://www.cbc.gov.tw/tw/dl-231276-b46faf92bd19407b90203fcd0d1950f8.html (accessed 2026-12-29)
6. https://ec.ltn.com.tw/article/paper/1686233 (accessed 2026-12-29)
7. https://www.ey.gov.tw/Page/88F151FFCE5C741E/9eebd076-25fa-4d56-be38-c9b67f71b0e6 (accessed 2026-12-29)
8. https://www.ettoday.net/news/20261208/3285424.htm (accessed 2026-12-29)
9. https://www.focus-economics.com/countries/taiwan/news/inflation/inflation-accelerates-in-december (accessed 2026-12-29; search result only)
10. https://www.focus-economics.com/countries/taiwan/news/inflation/inflation-stable-in-december (accessed 2026-12-29; search result only)
11. https://vipmbr.cpc.com.tw/mbwebs/ShowHistoryPrice_oil.aspx (accessed 2026-12-29)

**Question**: [Will Taiwan's 2026 full-year headline CPI inflation be reported at 2.09% or higher?](https://www.metaculus.com/questions/47385/)
**Date**: 2026-12-29
**Forecast**: Median 17.0%, IQR [11.0%, 24.0%]
**Thesis**: A published 2.09% needs December CPI up about 0.2% on the month (about 2.65% on the year), more than in any of the five recent Decembers I could find. DGBAS guides to a December rate similar to November's 2.53%, and the central bank projects 2.07% for the year. The forecast is most sensitive to December's month-on-month change.
