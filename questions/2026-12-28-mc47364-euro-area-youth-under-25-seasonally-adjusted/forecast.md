# What will the euro area youth (under-25) seasonally adjusted unemployment rate be in November 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47364/ |
| **Tournament** | minibench — one shot, window 2026-12-28T09:36:38Z -> 2026-12-28T12:36:38Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 15.73, IQR [15.61, 15.86] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the euro area (EA21, 21 members) unemployment rate for people under 25, both sexes, seasonally adjusted, for November 2026, as **first published** by Eurostat on 7 January 2027 (11:00 CET). It is a one-decimal number, and later revisions do not count. The last published reference month is October 2026 (15.7%, released 2 December), so the target is one month ahead. The resolution grid runs from 15.0 to 16.6 with both ends open; 15.7 sits seven steps above the bottom. Because only first prints count, the relevant comparison is first print to first print. That change has two parts: the revision of October in the January release, and the October-to-November change stated in that release.

### Outside view

Reference class: the change between consecutive first prints of this rate. The predictor is the previous month's first print [1–7].

| Month | Previous first print | First print | Miss |
|---|---|---|---|
| Nov 2025 | 14.8 | 14.6 | -0.2 |
| Dec 2025 | 14.6 | 14.3 | -0.3 |
| Jan 2026 | 14.3 | 14.8 | +0.5 |
| Feb 2026 | 14.8 | 14.9 | +0.1 |
| Mar 2026 | 14.9 | 14.9 | 0.0 |
| Apr 2026 | 14.9 | 14.7 | -0.2 |
| May 2026 | 14.7 | 14.7 | 0.0 |
| Jun 2026 | 14.7 | 14.8 | +0.1 |
| Jul 2026 | 14.8 | 14.9 | +0.1 |
| Aug 2026 | 14.9 | 15.0 | +0.1 |
| Sep 2026 | 15.0 | 15.4 | +0.4 |
| Oct 2026 | 15.4 | 15.7 | +0.3 |

Over these 12 months the mean miss is +0.08 and the root-mean-square miss is about 0.24. Seven of the 12 misses are within 0.1. The base case is therefore about 15.7–15.8, with a 90% range of roughly ±0.35.

### Inside view

- **Revisions push up (+0.10).** Eurostat raised the previous month's first print in six of the seven reference months from March to September 2026, usually by 0.2. September went from 15.4 to 15.6. A similar revision would put October at 15.8–15.9 in the January release.
- **The month-on-month change pulls down (-0.07).** Within a single release, the newest month is often equal to or below the month before. For November the stated change was -0.3 in 2023, 0.0 in 2024 and -0.2 in 2025.
- **Early national data are flat to slightly up.** They cover only small countries, so I made no separate adjustment.
- **Italy is the main source of noise.** Its youth rate jumped 0.8 points to 21.8% in October. It could fall back, but September was itself revised from 19.9% to 21.0%.

The net result is a median of 15.73. The most likely prints are 15.7 and 15.8, followed by 15.6 and 15.9.

### Evidence

- 2 Dec 2026: euro area youth rate 15.7% in October, 15.6% in September, 15.4% in July and August. Young unemployed rose by 23,000 on the month to 2.542 million [1].
- 30 Oct 2026: the September first print was 15.4% and August was 15.1%; both were later revised up [2].
- 22 Dec 2026 (latest database update): October is still 15.7%, with no euro area value for November. November is available for the Netherlands (9.3%, from 9.2%), Finland (26.9%, from 26.3%) and Ireland (11.7%, from 11.6%) [9].
- Spain: registered unemployment under 25 fell 1.10% in November 2026 [10], against a 2.83% fall in November 2025 [11]. The figures are not seasonally adjusted, but the smaller fall hints at a slightly higher adjusted level.
- Italy: youth unemployment was 21.8% in October. The November figure is due on 7 January, the same day as Eurostat's release, so it gives no advance signal [12].
- France and Germany: I found no seasonally adjusted youth figure for November.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | one search; only US and German unemployment markets turned up |
| Trading Economics | about 15.5% | 2026-12-28 | model value for the end of the quarter, not a forecast for this release [13] |

### What would change my mind

- **Lower (15.5 or below):** evidence that Italy's October jump was reversed or revised away, or that the January release revises October down.
- **Higher (16.0 or above):** a rise in French or Spanish youth unemployment in November on top of the usual upward revision to October.

### Sources

1. Eurostat, Unemployment October 2026 — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-02122026-ap (accessed 2026-12-28)
2. Eurostat release for September 2026, reproduced by Kurzy.cz — https://zpravy.kurzy.cz/880000-euro-area-unemployment-at-6-5/ (accessed 2026-12-28)
3. Eurostat, Unemployment August 2026 — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-01102026-ap (accessed 2026-12-28)
4. Eurostat, Unemployment July 2026 — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-01092026-bp (accessed 2026-12-28)
5. Eurostat, Unemployment June 2026; the January–May 2026 and October 2025 releases were read in the same series — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-30072026-bp (accessed 2026-12-28)
6. Eurostat, Unemployment November 2025 — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-08012026-ap (accessed 2026-12-28)
7. Eurostat, Unemployment November 2024 — https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-07012025-bp (accessed 2026-12-28)
8. Eurostat, Unemployment November 2023 (figures from a search summary; PDF not opened) — https://ec.europa.eu/eurostat/documents/2995521/18278350/3-09012024-AP-EN.pdf (accessed 2026-12-28)
9. Eurostat dataset une_rt_m, under 25, updated 2026-12-22 — https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/une_rt_m?format=JSON&lang=EN&s_adj=SA&age=Y_LT25&unit=PC_ACT&sex=T&sinceTimePeriod=2026-08 (accessed 2026-12-28)
10. Spanish government, registered unemployment November 2026 — https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/trabajo14/paginas/2026/021226-datos-paro-registrado-noviembre.aspx (accessed 2026-12-28)
11. Spanish government, registered unemployment November 2025 (search summary) — https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/trabajo14/paginas/2025/021225-paro-noviembre.aspx (accessed 2026-12-28)
12. ISTAT, employment and unemployment October 2026 (search summary) — https://www.istat.it/comunicato-stampa/occupati-e-disoccupati-dati-provvisori-ottobre-2026/ (accessed 2026-12-28)
13. Trading Economics, euro area youth unemployment rate — https://tradingeconomics.com/euro-area/youth-unemployment-rate (accessed 2026-12-28)

**Question**: [What will the euro area youth (under-25) seasonally adjusted unemployment rate be in November 2026?](https://www.metaculus.com/questions/47364/)
**Date**: 2026-12-28
**Forecast**: Median 15.73%, IQR [15.61%, 15.86%]
**Thesis**: The last first print was 15.7% (October 2026), and consecutive first prints usually differ by 0.1–0.3 points. Eurostat's habit of revising the previous month up by about 0.1–0.2 is mostly offset by November prints that tend to come in at or below October in the same release. The forecast is most sensitive to how October is revised, especially Italy's volatile youth rate.
