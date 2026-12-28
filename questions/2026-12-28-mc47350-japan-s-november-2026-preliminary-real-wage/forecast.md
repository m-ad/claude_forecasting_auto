# What will Japan's November 2026 preliminary real wage growth be, year-on-year?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47350/ |
| **Tournament** | minibench — one shot, window 2026-12-28T05:23:18Z -> 2026-12-28T08:23:18Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 0, IQR [-0.6, 0.5] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the year-on-year change in the real wage index for total cash earnings, deflated by the consumer price index (CPI) excluding imputed rent, as printed in the labour ministry's (MHLW) **preliminary** November 2026 release, due 7 January 2027 at 08:30 JST [10]. It has one decimal, and a decrease is negative. The final figures (22 January), the all-items-CPI series and the common-establishment series do not count. The last published period is October 2026 (preliminary +0.9%, final +0.7% [1]), so the target is one month ahead. The arithmetic that matters: the November 2026 *preliminary* is compared with the November 2025 *final* level of 313,531 yen (special earnings 22,915 yen [2]), not with that month's preliminary 310,202 yen (19,293 yen [3]). With a deflator near 2.95%, zero real growth needs nominal pay of about 322,800 yen.

### Outside view

Reference class: past November preliminaries. Special earnings (mostly bonuses) print low in the November preliminary and are revised up in the final, most likely because some firms' winter-bonus reports arrive late. Real wage growth, % y/y [2][3][5][6][7][8][9]:

| November | Preliminary | Final | Prelim minus final | Special earnings, prelim -> final |
|---|---|---|---|---|
| 2019 | -0.9 | -0.6 | -0.3 | -3.9 -> +3.6 |
| 2020 | -1.1 | -0.7 | -0.4 | -22.9 -> -12.8 |
| 2021 | -1.6 | -0.8 | -0.8 | -7.9 -> +6.9 |
| 2022 | -3.8 | -2.5 | -1.3 | -19.2 -> +3.1 |
| 2023 | -3.0 | -2.5 | -0.5 | -13.2 -> -3.9 |
| 2024 | -0.3 | +0.5 | -0.8 | +7.9 -> +24.9 |
| 2025 | -2.8 | -1.6 | -1.2 | -17.0 -> -1.5 |

The preliminary was low in all seven years; 2018 went the other way, by 0.3. Using the October final as the predictor, the November preliminary missed by -0.9 (2021), -0.9 (2022), -0.7 (2023), +0.1 (2024) and -2.0 (2025). Applied to October 2026's +0.7, that gives a range of -1.3 to +0.8, centred near -0.2.

### Inside view

I built the figure from its components in a small simulation:

- **Special earnings (7.3% of the base).** The preliminary has captured on average 87% of the final level (range 78-93%, 2019-2025). With underlying growth of about 4%, special earnings print near -10%, which takes about 0.7 percentage points (pp) off nominal growth.
- **Regular pay (92.7%).** It grew 3.4% in the October final and 3.7% in the October preliminary, and 3.7-3.9% in July-September [1]. By my own calendar count, November 2026 has 19 working days against 18 a year earlier, while October had one fewer. Regular pay growth in November 2025 was also soft, at +1.9% [2]. I assume +3.95%, which is a judgement; it adds about 3.7 pp.
- **Deflator.** CPI excluding imputed rent rose 2.9% in November, up from 2.7% in October [4]. The ministry printed 2.8% for October, so I use 2.95%.

Nominal growth comes out near +2.9% and real growth near 0.0%. The simulated middle half is -0.6 to +0.5, and the 5-95% range is -1.4 to +1.4. The width comes mainly from the capture ratio and from volatile November bonuses. I widened the lower tail slightly because of the 2025 miss.

### Evidence

- October 2026 final (23 December): nominal +3.5%, regular pay +3.4%, special earnings +3.8%, real +0.7% [1].
- November 2025 final: nominal +1.7%, real -1.6%, against +0.5% and -2.8% in the preliminary [2][3].
- November 2026 CPI (18 December): all items +2.5%, excluding imputed rent +2.9%, electricity +10.2% [4].
- Against the thesis: 2026 revisions outside November went both ways. September special earnings were revised down from +32.6% to +23.0% (secondary source [12]), so preliminaries do not always understate. I found no announced change in processing for 2026, but could not rule one out.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus community | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | no market on this release |
| Economist consensus | none found | 2026-12-28 | for November 2025 the consensus was +2.3% nominal and the print was +0.5% [11] |

### What would change my mind

- The special-earnings print decides most of this. At about -20% real wages fall near -0.7%. At about +3% they rise near +0.9%; 2024 showed this can happen, with a preliminary of +7.9%.
- Evidence that bonus reporting improved for the November preliminary would move the median towards +0.7%.

### Sources

1. MHLW, October 2026 final: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r08/2610r/dl/pdf2610r.pdf (accessed 2026-12-28)
2. MHLW, November 2025 final: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r07/2511r/dl/pdf2511r.pdf (accessed 2026-12-28)
3. MHLW, November 2025 preliminary: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r07/2511p/dl/pdf2511p.pdf (accessed 2026-12-28)
4. Statistics Bureau, November 2026 CPI: https://www.stat.go.jp/data/cpi/sokuhou/tsuki/pdf/zenkoku.pdf (accessed 2026-12-28)
5. MHLW, November 2024 preliminary: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r06/2411p/dl/pdf2411p.pdf (accessed 2026-12-28)
6. MHLW, November 2023 preliminary: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r05/2311p/dl/pdf2311p.pdf (accessed 2026-12-28)
7. MHLW, November 2022 preliminary: https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/r04/2211p/dl/pdf2211p.pdf (accessed 2026-12-28)
8. Japan Institute for Labour Policy and Training (JILPT), November 2021 preliminary and final: https://www.jil.go.jp/kokunai/statistics/saikin/2022/202201.html (accessed 2026-12-28)
9. JILPT, same monthly series for the other years, e.g. November 2022: https://www.jil.go.jp/kokunai/statistics/saikin/2023/202301.html (accessed 2026-12-28)
10. e-Stat release calendar: https://www.e-stat.go.jp/release-calendar/detail/00450071/202701070830 (accessed 2026-12-28)
11. Monex on the November 2025 preliminary: https://media.monex.co.jp/articles/-/28547 (accessed 2026-12-28)
12. September 2026 revision (secondary): https://media-gov.printemps.tokyo/items/0fa48ed78d67 (accessed 2026-12-28)

**Question**: [What will Japan's November 2026 preliminary real wage growth be, year-on-year?](https://www.metaculus.com/questions/47350/)
**Date**: 2026-12-28
**Forecast**: Median 0.0%, IQR [-0.6%, 0.5%]
**Thesis**: November preliminaries understate bonuses: real wages printed 0.3-1.3 pp below the final in every year from 2019 to 2025, while the year-earlier base is a final figure. That and a deflator near 2.95% pull real growth from October's +0.7% to about zero, despite regular pay rising nearly 4%. The forecast is most sensitive to the special-earnings print.
