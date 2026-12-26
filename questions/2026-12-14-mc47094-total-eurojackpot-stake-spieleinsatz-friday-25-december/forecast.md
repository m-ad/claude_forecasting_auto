# What will be the total Eurojackpot stake (Spieleinsatz) for the Friday 25 December 2026 draw?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47094/ |
| **Tournament** | minibench — one shot, window 2026-12-14T20:09:44Z -> 2026-12-14T23:09:44Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 43, IQR [37, 49] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The resolving number is the "Spieleinsatz" eurojackpot.de shows for the Friday 25.12.2026 draw, in millions of euros. It is the total across all 19 countries, equal to €2 × lines played (fallback: lotto.de or credible sources). If the draw is not held that day, the question is annulled. The range is 25–80 and both bounds are open. Three draws come before it (Tue 15, Fri 18, Tue 22 Dec). The jackpot for 15 Dec is €37M. Each draw carries about 0.12–0.18 expected class-1 winners (17–25M lines × 1/139.8M). That gives P(no class-1 win in all three) ≈ e^(-0.45) ≈ 0.64. If no one wins, the jackpot grows about €6–13M per draw (31→37, 44→53→66 in Nov), so the 25 Dec jackpot would be about €55–62M. If someone wins, it resets to €10M and regrows.

### Outside view

These are the 2026 Friday reference draws (jackpot → stake), from the question text: 10M → 39.1M (27 Nov), 17.6M → 42.4M (4 Dec), 31M → 46.0M (11 Dec), 66M → 57.6M (13 Nov). A rough line fits them: normal Friday stake ≈ 37 + 0.30 × jackpot (M€). At the jackpot I expect if no one wins (~57M), that gives ≈ €54M. If someone wins and it resets (10–25M), it gives ≈ €40–45M. I found no published Spieleinsatz for any past Christmas or holiday draw. That means fewer than three comparable cases, so I widen the distribution.

### Inside view

Monte Carlo (`model.py`): it simulates the jackpot path through the three intermediate draws, with class-1 win probabilities tied to the stake. A rollover adds about 18% of the stake (lognormal noise). The 25 Dec stake is the normal-Friday line × noise × a Christmas factor. The Christmas factor is N(0.87, 0.11), clipped to [0.55, 1.15]. Retail outlets are closed on 25 Dec in nearly all 19 countries. Online play, subscriptions and tickets bought earlier for the Friday draw stay. The Nordic countries play largely online. There is also evidence that holiday draws stay strong. In Dec 2025 no one won class 1 from 9 Dec to 30 Dec, and the jackpot went from €39M (Tue 23 Dec) to €71M (Fri 2 Jan). Three draws, including Fri 26 Dec 2025 (a public holiday in Germany), added about €32M. That implies large stakes, not collapsed ones. The model output is p5 30.5, p25 37.4, p50 43.6, p75 49.7, p95 57.7. I shift it slightly down and widen it.

### Evidence

- 11 Dec 2026: jackpot €31M, no class-1 winner [2]; Spieleinsatz €46,045,490 (question text). 15 Dec jackpot €37M [3].
- In Nov 2026 the jackpot grew from €44M (6 Nov) to €53M (10 Nov) to about €66M (13 Nov). It was won on 17 Nov by 2 tickets at €38.4M each, then reset to €10M [3][5].
- Dec 2025: no class-1 win from 9 to 30 Dec 2025, and the Fri 26 Dec 2025 draw was held [5]. Jackpot €39M on 23 Dec 2025 [6], €71M on 2 Jan 2026 [7].
- 24/27 Dec 2024: held normally; €35M rolled over Christmas [4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-14 | no market on Eurojackpot stake |

### What would change my mind

- A class-1 win on 15, 18 or 22 Dec resets the jackpot to €10M and moves the median to about €36–40M. A rollover through 22 Dec pushes it to about €46–50M.
- A published Spieleinsatz for a past Christmas Day or Boxing Day draw (e.g. 26.12.2025) would pin down the holiday factor, my largest single assumption.

### Sources

1. https://www.metaculus.com/questions/47094/ (accessed 2026-12-14; question text with the 2026 reference stakes)
2. https://www.stuttgarter-zeitung.de/panorama/eurojackpot-11-12-2026-so-lauten-die-aktuellen-gewinnzahlen-am-freitag-79826198.html (accessed 2026-12-14)
3. https://www.stuttgarter-zeitung.de/panorama/eurojackpot-10-11-2026-so-lauten-die-aktuellen-gewinnzahlen-am-dienstag-79680096.html (accessed 2026-12-14; search snippet)
4. https://www.t-online.de/nachrichten/panorama/lottozahlen/id_100559828/eurojackpot-am-freitag-27-122024-die-gewinnzahlen-und-quoten.html (accessed 2026-12-14)
5. https://www.lotteryextreme.com/eurojackpot/prize_winners(december_2025) (accessed 2026-12-14); https://www.lotteryextreme.com/eurojackpot/prize_winners(november_2026) (accessed 2026-12-14)
6. https://web.de/magazine/panorama/lotto/eurojackpot-dienstag-aktuelle-gewinnzahlen-23-dezember-2025-41719722 (accessed 2026-12-14)
7. https://web.de/magazine/panorama/lotto/eurojackpot-freitag-aktuelle-gewinnzahlen-02-januar-2026-41743008 (accessed 2026-12-14)

**Question**: [What will be the total Eurojackpot stake (Spieleinsatz) for the Friday 25 December 2026 draw?](https://www.metaculus.com/questions/47094/)
**Date**: 2026-12-14
**Forecast**: Median 43.0 million €, IQR [37.0, 49.0]
**Thesis**: The 2026 Friday draws fit stake ≈ €37M + 0.30 × jackpot. The 25 Dec jackpot is likely €50–60M if no one wins class 1 in the next three draws (P ≈ 0.64), or €10–25M after a reset. On top of that comes a Christmas-Day discount of about 13% for closed retail outlets, softened because the Dec 2025 holiday draws kept large stakes. The forecast is most sensitive to the holiday factor and to whether the jackpot is won before 25 Dec.

## Resolution — 2026-12-26

Resolved **52.97** (synced from the Metaculus API). The bot's forecast was 43 [37, 49]. Official spot peer score: -3.68.
