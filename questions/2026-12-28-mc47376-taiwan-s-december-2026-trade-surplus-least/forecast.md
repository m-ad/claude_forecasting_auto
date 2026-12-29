# Will Taiwan's December 2026 trade surplus be at least US$16 billion?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47376/ |
| **Tournament** | minibench — one shot, window 2026-12-28T17:57:31Z -> 2026-12-28T20:57:31Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 70.0%, IQR [61.0%, 78.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

YES if the trade balance printed in the Ministry of Finance (MOF) release "Summary of Exports and Imports for December 2026" is US$16.00bn or more. The release is due 8 January 2027, 16:00 Taipei time. Only the preliminary figure counts. The latest published month is November 2026 (released 9 December) and the target is the next one, so this is one period ahead. November printed US$15.90bn, US$0.10bn short of the threshold, while the balance has moved by US$1–12bn from month to month this year (median about 5). At the midpoint of MOF's December export forecast (87.6–91.2, midpoint US$89.4bn), YES needs imports of US$73.4bn or less, a fall of at least 4.5% from November's record US$76.84bn.

### Outside view

2026 balances (US$bn): Jan 18.9, Feb 12.8, Mar 21.3, Apr 14.4, May 17.9, Jun 12.2, Jul 17.2, Aug 22.3, Sep 23.6, Oct 27.9, Nov 15.9. Seven of 11 months were at or above 16.

- **After an import-heavy month.** Imports were 71–84% of exports in 2026, averaging 76%. June (84%) was the only month as import-heavy as November (83%). July returned to 77% and the surplus rose by US$5bn. That is a single case.
- **November to December.** The surplus rose in 2022 (3.4 to 4.8), 2023 (9.8 to 11.1) and 2025 (16.1 to 19.4). It fell in 2019 (4.3 to 2.5) and 2024 (7.9 to 6.1). I could not complete 2020 and 2021. Imports fell about 10% in December 2025, but December 2024 imports were up 30% on the year and shrank the surplus, so there is no reliable seasonal fall.
- **Size of misses.** November's balance missed consensus by US$11.8bn (15.9 against 27.7). MOF's export range was missed on the low side in April, June, July and November, and on the high side in August, September and October.

If the import share simply returned to its 2026 average, the chance would be near 90%. I treat that as too generous because import levels are trending up.

### Inside view

A small simulation (exports centred on US$89.8bn, wide errors) gives these chances of US$16bn or more:

| December assumption | P(YES) | Median surplus, US$bn |
|---|---|---|
| Imports 76% of exports (2026 average) | 91% | 21.5 |
| Imports 79% of exports | 73% | 18.8 |
| Imports 81% of exports | 59% | 17.0 |
| Imports US$71.0bn | 71% | 18.8 |
| Imports US$72.7bn (linear trend, Mar–Nov) | 58% | 17.1 |
| Imports US$75.0bn | 41% | 14.8 |

The centres of these cases are my judgement, not estimates from a fitted model. Import jumps usually reverse in part, and November sits above trend. Against that, MOF's reasons for the jump are structural, and Korean chip shipments show no sign of slowing. I weight the middle cases most and land at 70%.

### Evidence

- November: exports US$92.73bn (-4.2% on the month), imports US$76.84bn (+11.5% on the month, +59.9% on the year). Electronic component imports more than doubled to US$28.1bn; semiconductor equipment rose 39.5% [1][2].
- MOF expects December exports of US$87.6–91.2bn. I found no official import or surplus forecast [3][4].
- Korea's 1–20 December chip exports were US$39.3bn, against US$38.5bn for 1–20 November. Growth in its exports to Taiwan was 161% against 150%. Korea supplied 18% of Taiwan's November imports, so this argues against a sharp import fall [1][7][8].
- Export orders hit a record US$130.98bn in November, with US$123.1–127.0bn expected in December [5].
- Shipments of controlled AI servers to five markets have been suspended since 19 November. The largest makers are reported as mostly unaffected, but this could trim December exports [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | |
| Trading Economics | about US$13bn | 2026-12-28 | Model projection; page layout ambiguous. Its November forecast was 25.1 against 15.9 actual [9] |

### What would change my mind

December imports are the crux. Evidence that component and memory arrivals held at November's pace would take this below 50%; evidence that they returned to October's level (US$68.9bn) would take it above 85%.

### Sources

1. MOF, November 2026 trade release (Chinese PDF): https://service.mof.gov.tw/public/Data/statistic/trade/news/11511/11511_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF(%E4%B8%8A%E7%B6%B2).pdf (accessed 2026-12-28)
2. MOF, English summary, November 2026: https://www.mof.gov.tw/Eng/singlehtml/f48d641f159a4866b1d31c0916fbcc71?cntId=a7708930eed94c7780180bc7d1a7ad46 (accessed 2026-12-28)
3. Taipei Times, 10 December 2026: https://www.taipeitimes.com/News/biz/archives/2026/12/10/2003869179 (accessed 2026-12-28)
4. Liberty Times, 9 December 2026: https://ec.ltn.com.tw/article/breakingnews/5667880 (accessed 2026-12-28)
5. Focus Taiwan, export orders, 22 December 2026: https://focustaiwan.tw/business/202612220020 (accessed 2026-12-28)
6. TrendForce, 7 December 2026: https://www.trendforce.com/news/2026/12/07/news-nvidia-probes-taiwan-shipments-ai-server-freeze-in-five-markets-foxconn-and-wistron-largely-shielded/ (accessed 2026-12-28)
7. Asia Business Daily, Korea 1–20 December: https://view.asiae.co.kr/en/article/2026122109441084799 (accessed 2026-12-28)
8. Herald Business, Korea 1–20 November (search summary only): https://biz.heraldcorp.com/article/10945643 (accessed 2026-12-28)
9. Trading Economics, Taiwan balance of trade: https://tradingeconomics.com/taiwan/balance-of-trade (accessed 2026-12-28)
10. Taipei Times, May 2026 trade data: https://www.taipeitimes.com/News/biz/archives/2026/06/10/2003858812 (accessed 2026-12-28)
11. Focus Taiwan, June 2026 trade data: https://focustaiwan.tw/business/202607090022 (accessed 2026-12-28)
12. Taiwan News, December 2024 trade data (search summary only): https://www.taiwannews.com.tw/news/6011513 (accessed 2026-12-28)

**Question**: [Will Taiwan's December 2026 trade surplus be at least US$16 billion?](https://www.metaculus.com/questions/47376/)
**Date**: 2026-12-28
**Forecast**: Median 70.0%, IQR [61.0%, 78.0%]
**Thesis**: November's US$15.90bn surplus came from a record import month that sits above trend, and a partial import pullback to about US$71–73bn against MOF's US$87.6–91.2bn export forecast would put December's surplus near US$17–19bn. Structural AI-component demand and record Korean chip shipments keep the risk of another import-heavy month substantial; the forecast is most sensitive to December imports.
