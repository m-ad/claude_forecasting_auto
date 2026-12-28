# How many sixes will be hit across the two BBL|16 matches on 7–8 January 2027 (Stars v Sixers at the MCG, Heat v Scorchers at the Gabba)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47355/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:13:08Z -> 2026-12-28T09:13:08Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 19.4, IQR [14.7, 24.4] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The answer is one count: all sixes in the batters' "6s" columns on the Cricket Australia scorecards for Stars v Sixers (MCG, 7 January 2027) plus Heat v Scorchers (Gabba, 8 January 2027). ESPNcricinfo is the fallback. Super Over sixes do not count. A shortened match counts as recorded, a match abandoned without a ball or postponed past 8 January adds 0, and the question is annulled only if both are lost. The range is 0 to 50 with an open top. Arithmetic: long-run venue means of 8.1 (MCG) and 12.8 (Gabba) sum to 20.9. If one match is lost, the total is just the other match, about 8 or 13.

### Outside view

The reference class is completed BBL matches at each ground. Since 2023 the MCG has averaged 8.1 sixes and the Gabba 12.8, over 17 games each [1]. The five-season figures are 8.3 (27 games) [2] and 12.1 [3]. The sum is about 20.5–21.

How far single matches have landed from those means (8.1 and 12.8):

| Match | Sixes | Miss |
|---|---|---|
| MCG, 18 Dec 2025, Stars v Hurricanes | 5 | −3 |
| MCG, 4 Jan 2026, Stars v Renegades | 12 | +4 |
| MCG, 8 Jan 2026, Stars v Sixers | 7 | −1 |
| MCG, 13 Jan 2026, Stars v Strikers | 3 | −5 |
| MCG, 18 Dec 2026, Stars v Strikers | 3 | −5 |
| Gabba, 19 Dec 2025, Heat v Scorchers | 36 | +23 |
| Gabba, 27 Dec 2025, Heat v Strikers | 14 | +1 |
| Gabba, 2 Jan 2026, Heat v Stars | 14 | +1 |
| Gabba, 10 Jan 2026, Heat v Thunder | 14 | +1 |
| Gabba, 18 Jan 2026, Heat v Sixers | 6 | −7 |
| Gabba, 15 Dec 2026, Heat v Sixers | 20 | +7 |

Single matches vary a lot, so the two-match total needs a wide interval.

### Inside view

- **MCG: mean 7.6.** I shade the venue average down slightly because the last five games averaged 6.0. The shift is small: five games is few, and both sides have power (Allen, Maxwell, Edwards, Davies, Seifert). Stoinis is out.
- **Gabba: mean 13.2.** This is slightly above the venue average after the 20-six opener. The 36-six game is one outlier; the other five games in the table averaged 13.6. Matt Renshaw, joint-top six-hitter at the ground over five seasons, is away with the Test squad.
- **League rate: normal.** I summed 14 BBL|16 scorecards and got 180 sixes, or 12.9 a match. That gives no reason to shift the venue averages.
- **Lost overs.** I assume a 3% chance of a washout at the Gabba and 1.5% at the MCG, plus 8% and 5% chances of a shortened match. These are my judgement; I found no published rate.

A simulation with overdispersed counts for each match (`model.py`) gives a mean of 19.8, a median of 19 and a standard deviation of 7.4. The distribution leans right, so the median sits below the sum of the averages.

### Evidence

- The BBL|16 MCG game had 3 sixes: Strikers 155/5, Stars 157/5 [5][6].
- The BBL|16 Gabba game had 20 sixes: Sixers 225/4, Heat 169 [4]. The question text places this match at the SCG with a 27-run margin. The scorecard shows the Gabba and 56 runs, so the background understates recent Gabba six-hitting.
- Other BBL|16 games ranged from 5 sixes (Adelaide, 23 December) to 21 (SCG, 22 December).
- Last season's Stars v Sixers game at the MCG had 7 sixes [7].
- Allen and Seifert are expected to be available for the season. Marsh, Hardie and Connolly were in the predicted Scorchers side for 26 December [8]. Connolly's availability for 8 January is unconfirmed.
- No day-specific weather forecast was found. A Gabba BBL match was washed out on 1 January 2024 [9] (seen in a search summary only).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | No market on this total turned up |
| Paddy Power / Betfair | Sixers under 5.5 sixes at 10/11 | January 2026 | Last season's MCG fixture; shows the ground is priced as low-six [10] |

### What would change my mind

- **Rain or a washout at the Gabba**, which supplies almost two thirds of the expected total.
- **Pitch evidence from the next games at both grounds** (Gabba on 28 December and 1 January, MCG on 1 January). Another MCG game near 3 sixes, or a Gabba game near 30, would move the median by one or two.

### Sources

1. https://findtheedge.ai/blog/bbl16-grounds (accessed 2026-12-28)
2. https://cbtfmytube.com/articles/mcg-pitch-report-bbl-stats-average-score-and-toss-498 (accessed 2026-12-28)
3. https://cbtfmytube.com/articles/gabba-pitch-report-bbl-stats-average-score-and-toss-492 (accessed 2026-12-28)
4. https://www.mykhel.com/cricket/x-scorecard-m272331/ (accessed 2026-12-28) — Heat v Sixers, Gabba; the other BBL|16 scorecards are m272330 to m272343 on the same site
5. https://www.mykhel.com/cricket/x-scorecard-m272334/ (accessed 2026-12-28) — Stars v Strikers, MCG
6. https://cricket.com.au/news/4625562/match-report-melbourne-stars-v-adelaide-strikers-bbl16-stats-highlights-latest-news (accessed 2026-12-28)
7. https://www.mykhel.com/cricket/melbourne-stars-vs-sydney-sixers-2026-match-27-scorecard-64636/ (accessed 2026-12-28) — other BBL|15 scorecards used: 64614, 64622, 64629, 64631, 64638, 64643, 64649
8. https://honeyball.com.au/2026/12/27/round3-bbl16-predicted-line-ups-with-supercoach-explanations/ (accessed 2026-12-28)
9. https://www.cricket.com.au/news/3845784/brisbane-heat-v-sydney-sixers-bbl13-new-years-day-big-bash-report-scores-highlights-gabba-rain-washout (accessed 2026-12-28; search summary only)
10. https://www.sportinglife.com/cricket/news/big-bash-cricket-betting-tips-melbourne-stars-v-sydney-sixers-match-preview-and-best-bets/229658 (accessed 2026-12-28)

**Question**: [How many sixes will be hit across the two BBL|16 matches on 7–8 January 2027 (Stars v Sixers at the MCG, Heat v Scorchers at the Gabba)?](https://www.metaculus.com/questions/47355/)
**Date**: 2026-12-28
**Forecast**: Median 19.4 sixes, IQR [14.7, 24.4]
**Thesis**: Venue averages since 2023 (about 8 sixes at the MCG, 13 at the Gabba) sum to roughly 21; right-skewed match counts, recent low MCG totals and some rain risk bring the median to about 19. The forecast is most sensitive to the Gabba match, where recent totals ran from 6 to 36.
