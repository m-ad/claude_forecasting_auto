# Which nation will win the women's World Cup downhill in Val di Fassa on 9 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47382/ |
| **Tournament** | minibench — one shot, window 2026-12-29T02:13:31Z -> 2026-12-29T05:13:31Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 37.5%, IQR [32.0%, 43.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The option matching the national ski association code of the first-placed athlete in the official FIS (International Ski and Snowboard Federation) classification of the women's downhill at Val di Fassa on 9 January 2027 (race id 131658). If the race is not held and completed there on that date, the question is annulled, so weather risk does not favour any option. A cross-nation tie for first goes to the lower bib number. On 29 December the FIS page listed the race with no start list or results [1]. This is the third downhill of the season: two have been held (11 and 12 December), and no other women's downhill is scheduled before it.

### Outside view

Reference class: the 17 women's World Cup downhills from December 2024 to December 2026 [2][3][7][8].

| Nation | Wins | Wins by athletes still racing |
|---|---|---|
| Italy | 7 | 5 (Pirovano 3, Goggia 1, Nicol Delago 1) |
| Austria | 5 | 5 (all Hütter) |
| Germany | 2 | 2 (Aicher) |
| United States | 2 | 0 (both Vonn, who is injured) |
| Switzerland | 1 | 1 (Suter) |
| Czechia | 0 | 0 |

Among the 13 wins by athletes still racing, Italy and Austria each have 38%, Germany 15% and Switzerland 8%. The sample is small. All four World Cup downhills held in Italy in these two seasons went to Italians, but Breezy Johnson (USA) won the Olympic downhill in Cortina.

### Inside view

I ran a Monte Carlo simulation of the race (`model.py`). Each athlete has a judgemental average time gap, based on the last two Val di Fassa and two Beaver Creek downhills. Across three assumptions about race-to-race noise it gave:

| Nation | Model range | Forecast |
|---|---|---|
| Italy | 31–34% | 37.5% |
| Austria | 26–31% | 32.0% |
| Germany | 9–10% | 7.5% |
| Czechia | 7–8% | 7.5% |
| Switzerland | 7–8% | 6.5% |
| United States | 8–11% | 6.5% |
| Any other nation | 4–7% | 2.5% |

I moved both leaders above the model, towards their share of recent wins, because the model spreads too much probability over athletes who have rarely or never won. Italy gets extra weight for a December training block in Val di Fassa. Goggia's poor March results on this course offset part of that. Hütter is the most likely individual winner, but Austria depends heavily on her, while Italy has two main contenders and more depth behind them.

### Evidence

- **Val di Fassa, March 2026:** Pirovano (ITA) won both downhills by 0.01 s. Hütter was 5th (+0.34) and 2nd (+0.01), Aicher 2nd and joint 12th, Suter 8th and 3rd (+0.05), Johnson 3rd and 4th, Ledecká 14th and 8th, and Goggia 17th and 11th [4][5].
- **Beaver Creek, 11 December 2026:** Hütter won from Mollin (+0.12), Ledecká (+0.21) and Goggia (+0.34). Pirovano was 6th (+0.64) [2].
- **Beaver Creek, 12 December 2026:** Hütter won from Ledecká (+0.22), Goggia (+0.37), Rädler (+0.43) and Pirovano (+0.78) [3].
- **Super-G form:** Goggia won at Beaver Creek on 13 December. At St. Moritz on 18 December Macuga won a fog-affected race from Hütter, Goggia and Pirovano [9][10].
- **Preparation:** Goggia, Pirovano and Bassino were due to train in Val di Fassa until 23 December [6].
- **Fitness:** searches found no December injury to Hütter, Pirovano, Goggia, Aicher or Suter. That does not prove they are all fit. Mollin crashed on 12 December and skipped the next day's super-G; no injury was reported.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-29 | — |
| Polymarket, Kalshi, Manifold, bookmakers | none found | 2026-12-29 | no market on this race turned up |

### What would change my mind

- An injury to or absence of Hütter would cut Austria to roughly 12%. The same for Pirovano would cost Italy about 12 points.
- Training runs on 7 and 8 January showing Hütter clearly fastest, or Goggia still slow on this course, would make Austria the favourite.

### Sources

1. FIS race page, https://www.fis-ski.com/DB/general/results.html?sectorcode=AL&raceid=131658 (accessed 2026-12-29)
2. FIS results, Beaver Creek downhill 11 December 2026, https://www.fis-ski.com/DB/v2/download/competition-attachment/86534630-91ff-45ab-949d-574c7f206d9e.pdf (accessed 2026-12-29)
3. Sportschau, Beaver Creek downhill 12 December 2026, https://www.sportschau.de/live-und-ergebnisse/ma12539460/ergebnisse (accessed 2026-12-29)
4. Sportschau, Val di Fassa downhill 6 March 2026, https://www.sportschau.de/live-und-ergebnisse/ma11898010/ergebnisse (accessed 2026-12-29)
5. Sportschau, Val di Fassa downhill 7 March 2026, https://www.sportschau.de/live-und-ergebnisse/ma11587403/ergebnisse (accessed 2026-12-29)
6. OA Sport, 21 December 2026, https://www.oasport.it/2026/12/sci-alpino-tre-azzurre-in-allenamento-in-val-di-fassa/ (accessed 2026-12-29)
7. Wikipedia, 2025–26 women's downhill, https://en.wikipedia.org/wiki/2026_Alpine_Skiing_World_Cup_%E2%80%93_Women%27s_downhill (accessed 2026-12-29)
8. Wikipedia, 2024–25 women's downhill, https://en.wikipedia.org/wiki/2025_Alpine_Skiing_World_Cup_%E2%80%93_Women%27s_downhill (accessed 2026-12-29)
9. Sportschau, Beaver Creek super-G 13 December 2026, https://www.sportschau.de/live-und-ergebnisse/ma12539463/ergebnisse (accessed 2026-12-29)
10. Sportschau, St. Moritz super-G 18 December 2026, https://www.sportschau.de/live-und-ergebnisse/ma12539478/ergebnisse (accessed 2026-12-29)

**Question**: [Which nation will win the women's World Cup downhill in Val di Fassa on 9 January 2027?](https://www.metaculus.com/questions/47382/)
**Date**: 2026-12-29
**Forecast**: Median 37.5% (Italy), IQR [32.0%, 43.0%]
**Thesis**: Italy (37.5%) is a narrow favourite over Austria (32%): Pirovano won both Val di Fassa downhills in March 2026, Goggia is in form, and the Italians trained in the valley in December. Hütter, who won both downhills this season and was 5th and 2nd here in March, is the likeliest single winner, so the forecast is most sensitive to her form.
