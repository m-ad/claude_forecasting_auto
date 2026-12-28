# What will Eurostat's first estimate of euro area annual industrial producer price inflation (domestic market, total industry) for November 2026 be?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47344/ |
| **Tournament** | minibench — one shot, window 2026-12-28T02:03:09Z -> 2026-12-28T05:03:09Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 13.08, IQR [12.98, 13.18] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the euro area annual rate of change in industrial producer prices (PPI; domestic market, total industry) for November 2026, to one decimal, as first published by Eurostat on 7 January 2027. The latest published month is October 2026 (13.1%, released 3 December), so the target is exactly one month ahead. The arithmetic is (1.131 × (1 + November m/m)) / (1 + November 2025 m/m) − 1.

The question text gives the base month as +0.5%, which was the first print. Eurostat later revised it to +0.7% for the 20-country euro area and +0.8% for the current 21-country area. The annual rate therefore stays at 13.1% only if November 2026 rises about +0.8% m/m, not +0.5%. A +0.5% month would give about 12.8%. The displayed range is 11–15 with open bounds.

### Outside view

- Naive reference: the last value, 13.1%. Recent monthly steps in the annual rate were +2.4, +2.9 and +1.9 pp, but national November data show that momentum has stopped.
- Better reference: a bridge from member-state figures to the euro area figure. I fitted country weights to 16 months of Eurostat tables (July 2025 – October 2026) and predicted each month with that month left out. The root-mean-square error was 0.06 pp on the monthly change.

| Month | Bridge, m/m | Actual, m/m | Miss (actual − bridge) |
|---|---|---|---|
| Aug 2026 | 1.86 | 1.9 | +0.04 |
| Sep 2026 | 2.63 | 2.6 | −0.03 |
| Oct 2026 | 1.72 | 1.7 | −0.02 |
| Mar 2026 (largest miss) | 3.27 | 3.4 | +0.13 |

This backtest uses revised data for all countries. The live forecast lacks several small countries, so its error should be larger.

### Inside view

| Country | Approx. weight (fitted) | Nov m/m | y/y Oct → Nov |
|---|---|---|---|
| Germany | 30% | +0.4 | 8.1 → 8.5 |
| Italy (domestic) | 21% | +0.3 | 20.6 → 19.4 |
| France (home market) | 15–16% | +2.6 | 8.1 → 7.8 |
| Spain | 12% | −0.9 | 20.1 → 19.6 |
| Ireland | 1.3–1.7% | about +13 (my estimate) | 23 → low 30s (my estimate) |
| Others | about 20% | mixed; NL, AT and GR not yet published | about flat |

- The big four together lower the euro area annual rate by about 0.2 pp. Italy does most of that, because its base month was +1.3%.
- Ireland offsets most of it. Its wholesale electricity index jumped 46.7% on the month, and in earlier months electricity has driven the Irish PPI.
- With these inputs the model gives November at about +0.75% m/m and an annual rate of 13.0–13.1% across the weight assumptions.
- I add 0.03 pp because Eurostat revised the previous month up by 0.1 pp in each of its last two releases.
- I set the spread wider than the model's own (5–95% range of about 12.85–13.25). It has to cover rounding of the 13.1% starting point, revisions to October, and my guesses for the Netherlands, Austria, Greece and Ireland.

### Evidence

- Eurostat, 3 December: October +1.7% m/m and +13.1% y/y; energy +4.6% m/m; excluding energy +0.2% [1].
- Eurostat, 4 February: November 2025 base revised from +0.5% to +0.7% (+0.8% for 21 countries) [2].
- Germany, 18 December: +0.4% m/m, +8.5% y/y [3].
- France, 21 December: home market +2.6% m/m, +7.8% y/y; refined products −14.1% m/m [4].
- Italy, 22 December: domestic market +0.3% m/m, +19.4% y/y [5].
- Spain, 23 December: −0.9% m/m, +19.6% y/y, down from 20.1% [6].
- Ireland, 22 December: wholesale electricity +46.7% m/m, +142.2% y/y; energy fuels −10.1% m/m [7].
- Belgium, from an aggregator: 14.0% y/y after 14.8% [9]. Portugal: −0.3% m/m, 10.0% y/y [10].
- The September first print was 11.1%, later revised to 11.2% [1, 8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-28 | only euro area consumer inflation markets; Manifold not searched separately |
| Trading Economics | 13.3% | 2026-12-28 | calendar figure; the page does not say if it is a model forecast or a consensus [11] |
| Analyst consensus | none found | 2026-12-28 | for October, analysts expected 12.6% and the outcome was 13.1% [12] |

### What would change my mind

- **Ireland's Eurostat figure.** If the electricity jump does not feed through, the annual rate is nearer 12.9%. If it feeds through more strongly, it is nearer 13.2%.
- **A revision to October.** It would move the November annual rate almost one for one.
- **Netherlands, Austria and Greece.** Their November figures are still to come. Strong gas and power pass-through would add up to about 0.1 pp.

### Sources

1. https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-03122026-ap (accessed 2026-12-28)
2. https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-04022026-bp (accessed 2026-12-28)
3. https://www.destatis.de/EN/Press/2026/12/PE26_447_61241.html (accessed 2026-12-28)
4. https://insee.fr/fr/statistiques/9207874 (accessed 2026-12-28)
5. https://www.istat.it/en/press-release/industrial-and-construction-producer-prices-november-2026/ (accessed 2026-12-28)
6. https://www.ine.es/dyngs/Prensa/IPRI1126.htm (accessed 2026-12-28)
7. https://www.cso.ie/en/releasesandpublications/ep/p-wpi/wholesalepriceindexnovember2026/ (accessed 2026-12-28)
8. https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-05112026-ap (accessed 2026-12-28)
9. https://countryeconomy.com/prices/producer/belgium?dr=2026-11 (accessed 2026-12-28)
10. https://eco.sapo.pt/2026/12/16/precos-na-industria-sobem-10-em-novembro-com-energia-a-disparar-378/ (accessed 2026-12-28)
11. https://tradingeconomics.com/euro-area/producer-prices-change (accessed 2026-12-28)
12. https://investinglive.com/news/eurozone-october-ppi-1-7-vs-1-5-m-m-expected/ (accessed 2026-12-28)
13. https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-05082026-ap (accessed 2026-12-28)

**Question**: [What will Eurostat's first estimate of euro area annual industrial producer price inflation (domestic market, total industry) for November 2026 be?](https://www.metaculus.com/questions/47344/)
**Date**: 2026-12-28
**Forecast**: Median 13.08%, IQR [12.98%, 13.18%]
**Thesis**: A bridge from member-state producer prices to the euro area figure (leave-one-out error 0.06 pp on the monthly change) puts November at about +0.75% m/m, almost matching the revised base month of +0.8%, so the annual rate stays near October's 13.1%. Lower annual rates in Italy, Spain and France are offset by Germany and a 46.7% jump in Irish wholesale electricity prices. The forecast is most sensitive to how much of that Irish jump reaches Eurostat's index and to any revision of October.
