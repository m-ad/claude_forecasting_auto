# How many combined total yards will the Packers and Bears gain in their Christmas Day game on December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47069/ |
| **Tournament** | minibench — one shot, window 2026-12-14T02:15:00Z -> 2026-12-14T05:15:00Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 676, IQR [612, 740] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the sum of the two "Total Yards" figures in ESPN's team-stats box score for Green Bay at Chicago on 2026-12-25 (game ID 401873141). Total yards are net: passing yards after sacks plus rushing yards. Overtime yards count. If ESPN is unavailable, NFL.com or other credible sources are used. If the game is not completed by 23:59 ET on 2026-12-26, the question is annulled. The range is 450–950 with open bounds, so values outside it are possible. Arithmetic from the question's season averages:
- Chicago expected ≈ (377.8 offense + 327.7 allowed by GB) / 2 = 353.
- Green Bay expected ≈ (334.2 offense + 324.9 allowed by CHI) / 2 = 330.
- Naive sum ≈ 683.

### Outside view

**Reference class.** Combined net yards in an NFL game. The league average is about 330–340 yards per team, so about 660–680 combined (from memory, not verified this session). Single-game spread: SD about 90–100 yards, with a right skew from shootouts and overtime.

**Predictor misses.** The same matchup's recent results, against a ~680 baseline:

| Game | Combined yards | Miss vs ~680 |
|---|---|---|
| 2025-01-05 | 591 | −89 |
| 2025-12-07 | 652 | −28 |
| 2025-12-20 (OT) | ~757 | +77 |
| 2026-01-10 (wild card, Soldier Field) | 866 | +186 |
| 2026-10-11 | 674 | −6 |

The mean of these five is ~708. Half of the misses fall within ±~60–80 yards, and all of them within about −90 / +190.

### Inside view

I start from the 683 team-average sum and make two adjustments:
- **Cold and wind:** −12 yards. Covers' study of 2,834 outdoor games puts the coldest temperature band only ~13 yards below the 50–69°F band. CBS gives freezing games 657 combined yards versus 674 in other games. The bigger effect from wind (15+ mph) only shows up in scoring.
- **Rivalry history:** +5 yards, plus a fatter right tail. Recent meetings ran high, including 866 in the January 2026 playoff game at Soldier Field. Chicago's 2026 games can also explode: 1,050 combined yards at Detroit on Nov 26.

Two other factors pull in opposite directions:
- Chicago's league-leading time of possession lowers the play count.
- A total of ~47 points is roughly league average.

The result is a median of 676 with IQR 612–740 (±64, about 0.7 × SD). The tails are 515 (p5) to 850 (p95), with the right tail wider because of the possibility of overtime or a shootout.

### Evidence

- **Oct 11 2026 meeting** at Lambeau: GB 428, CHI 246 = 674 combined, in a 31-7 blowout [1].
- **Nov 26 2026, Bears 39-35 at Detroit:** CHI 491, DET 559 [2].
- **Jan 2025 meeting:** 591 combined. **Jan 2026 wild card at Soldier Field:** 866 combined [3].
- **Weather:** freezing games lose only ~10–20 combined yards, while wind cuts scoring more [4].
- **Betting lines:** total 47.5, Bears −1.5 (opening, DraftKings Aug 2026) [5]. The question text says ~47.
- **Bears injuries:** QB Caleb Williams is playing through a finger injury, and TE Colston Loveland has been out in recent weeks [6].
- **Unknown:** the Dec 13 results (GB–BUF, CHI–MIA) could not be found.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| DraftKings O/U | 47.5 points | 2026-08-11 | opening line; ~47 per question text |
| Yardage markets | none found | 2026-12-14 | |

### What would change my mind

- **Christmas Day weather:** strong wind (20+ mph) or snow would cut the median by ~30–40 yards.
- **Quarterbacks:** a QB injury (Williams's finger, or Love's status) would lower it.
- **Overtime:** an overtime game adds ~50–90 yards.

### Sources

1. https://www.teamrankings.com/nfl/matchup/bears-packers-week-5-2026/box-score (accessed 2026-12-14)
2. https://legionreport.com/?p=54011 (accessed 2026-12-14)
3. https://www.packers.com/game-day/2025/post/packers-at-bears/ (accessed 2026-12-14)
4. https://www.covers.com/nfl/how-temperature-impacts-nfl-games (accessed 2026-12-14)
5. https://www.foxsports.com/stories/nfl/2026-nfl-christmas-odds-lines-spreads-what-know-all-4-games (accessed 2026-12-14)
6. https://chicago.suntimes.com/bears/2026/12/09/box-checked-bears-qb-caleb-williams-shows-his-toughness-by-playing-well-regardless-of-injuries (accessed 2026-12-14)
7. https://www.cbssports.com/nfl/news/nfl-week-16-weather-a-complete-guide-to-how-games-will-be-impacted-by-winter-storm (accessed 2026-12-14)

**Question**: [How many combined total yards will the Packers and Bears gain in their Christmas Day game on December 25, 2026?](https://www.metaculus.com/questions/47069/)
**Date**: 2026-12-14
**Forecast**: Median 676 yards, IQR [612 yards, 740 yards]
**Thesis**: The two teams' season averages sum to ~683 combined yards, and recent Bears–Packers meetings averaged ~708 (591–866). I trimmed ~12 yards for a cold lakefront game, since data across thousands of outdoor games show cold cuts yardage only slightly. The forecast is most sensitive to Christmas Day wind and to quarterback health.

## Resolution — 2026-12-26

Resolved **527.0** (synced from the Metaculus API). The bot's forecast was 676 [612, 740]. Official spot peer score: +5.75.
