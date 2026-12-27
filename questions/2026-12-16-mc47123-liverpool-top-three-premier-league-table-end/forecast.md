# Will Liverpool be in the top three of the Premier League table at the end of 26 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47123/ |
| **Tournament** | minibench — one shot, window 2026-12-15T23:23:52Z -> 2026-12-16T02:23:52Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 26.0%, IQR [19.0%, 33.0%] (v1, 2026-12-16) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-16

### What resolves YES

YES if Liverpool are 1st–3rd in the official Premier League table counting every match completed by 23:59 GMT on 26 Dec 2026. The order is points, then goal difference (GD), then goals scored. Two Liverpool games count: Spurs at home on 19 Dec and Hull away on 26 Dec. Every rival plays one or two games in the window: all of matchweek 16 (19–21 Dec) and the seven matchweek-17 games on 26 Dec. Chelsea and Arsenal's matchweek-17 games are on 27 Dec and do not count. **The question's snapshot is out of date.** After matchweek 15 (as of 16 Dec), Liverpool are **4th**: Arsenal 34, Man City 28 (+10), Brighton 27 (+17), Liverpool 26 (+6), Brentford 25 (+15), Hull 24 (+7), Leeds 24 (+7), Chelsea 23 (+3) [1][2][3]. Arsenal, on 34, cannot be caught: Liverpool can reach 32 at most. So Liverpool need at most one of City, Brighton, Brentford, Hull, Leeds, Chelsea, Villa, Newcastle and Bournemouth to finish above them. On goal difference Liverpool lose any tie on points with Brighton or Brentford.

### Outside view

There is no clean reference class. The closest one is "4th place, 1 point off 3rd, two games left, with a GD disadvantage against the teams directly above and below". On the raw position alone, a club 4th with two games to go is top 3 after those games roughly 25–35% of the time. Liverpool are a stronger side than most clubs in that spot, and they still have to pass Brighton or City while also holding off Brentford, Hull and Leeds.

### Inside view

I ran a Monte Carlo simulation (200,000 runs; Poisson goals, each match's expected goals set to fit the published odds) over all 14 matches that count (`model.py`). It gives **P(top 3) = 25.7%**. The distribution of teams finishing above Liverpool: one 7%, two 19%, three 33%, four 22%, five or more 9%.

- City are 83% to beat Hull [5] and Brighton 70% to beat Ipswich [6], so both are likely to pull further ahead.
- Liverpool would need to outscore Brighton in the two games (Brighton visit Fulham on 26 Dec) or overtake City (City visit Newcastle).
- Brentford (+15 GD) sit one point behind and play Newcastle at home, then Ipswich away.

The main risk to the model is Liverpool's form and injuries. They have one point from their last three games, Van Dijk is doubtful with a knee problem and Gravenberch is out [7]. The match odds already include this, so I make no separate cut. I round to 26%.

### Evidence

- 12 Dec: Liverpool 0-0 Leeds [1]. 13 Dec: Brighton 2-1 Everton, moving Brighton to 3rd [3]. Table as of 16 Dec in [2].
- Matchweek 16 fixtures: Brentford–Newcastle, City–Hull, Leeds–Fulham and Liverpool–Spurs on 19 Dec; Brighton–Ipswich on 20 Dec; Chelsea–Villa on 21 Dec [8].
- Liverpool v Spurs on Kalshi: Liverpool 54%, draw 23%, Spurs 23% [4].
- Van Dijk misses the 16 Dec cup tie; he is unclear for Spurs [7]. Liverpool also lost 2-1 to Porto on 9 Dec.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-16 | |
| Kalshi, Liverpool v Spurs | L 54 / D 23 / T 23 | 2026-12-15 | single match |
| Kalshi, City v Hull | 83 / 11 / 7 | 2026-12-15 | |
| Kalshi, Brighton v Ipswich | Brighton 70% | 2026-12-15 | |
| Bookmakers, season top 4 (Squawka) | Liverpool 1/3, Brighton 8/11, City 6/4, Brentford 7/4 | 2026-12-14 | season-long, not 26 Dec |

### What would change my mind

- **The Brighton and City results on 19–20 Dec.** If either drops points while Liverpool beat Spurs, P(top 3) roughly doubles.
- **Brentford's goal difference.** A Brentford win over Newcastle leaves Liverpool needing results from three clubs at once.

### Sources

1. https://www.espn.com/soccer/match/_/gameId/401878743 (accessed 2026-12-16)
2. https://sportnewsafrica.com/en/fixtures/premier-league/table/ (accessed 2026-12-16)
3. https://www.skysports.com/football/brighton-and-hove-albion-vs-everton/6340859074955926232 (accessed 2026-12-16)
4. https://kalshi.com/markets/kxeplgame/english-premier-league-game/kxeplgame-26dec19lfctot (accessed 2026-12-16)
5. https://kalshi.com/markets/kxeplgame/english-premier-league-game/kxeplgame-26dec19mcihul (accessed 2026-12-16)
6. https://kalshi.com/markets/kxeplgame/english-premier-league-game/kxeplgame-26dec20briips (accessed 2026-12-16)
7. https://dave.sport/news/virgil-van-dijk-injury-tottenham/ (accessed 2026-12-16)
8. https://www.vavel.com/en/data/premier-league/fixtures/ (accessed 2026-12-16)
9. https://www.squawka.com/en/outright-markets/premier-league-top-four-odds-14-12-2026/ (accessed 2026-12-16)
10. https://www.vavel.com/en-us/data/premier-league/standings/ (accessed 2026-12-16)

**Question**: [Will Liverpool be in the top three of the Premier League table at the end of 26 December 2026?](https://www.metaculus.com/questions/47123/)
**Date**: 2026-12-16
**Forecast**: Median 26.0%, IQR [19.0%, 33.0%]
**Thesis**: The question's snapshot is out of date. After matchweek 15, Liverpool are 4th (26 points, +6 goal difference), behind City (28) and Brighton (27, +17), and only one point ahead of Brentford (+15). A Monte Carlo over the 14 matches that count, set to fit the Kalshi odds, gives about 26%. The forecast is most sensitive to whether City (83% v Hull) or Brighton (70% v Ipswich) drop points on 19–20 Dec.

## Resolution — 2026-12-27

Resolved **no** (synced from the Metaculus API). The bot's forecast was 26.0% [19.0%, 33.0%]. Official spot peer score: +18.99.
