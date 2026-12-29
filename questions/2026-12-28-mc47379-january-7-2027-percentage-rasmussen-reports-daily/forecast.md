# On January 7, 2027, what percentage will Rasmussen Reports' daily presidential tracking poll show approving of President Trump's job performance?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47379/ |
| **Tournament** | minibench — one shot, window 2026-12-28T23:02:27Z -> 2026-12-29T02:02:27Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 41.7, IQR [40.6, 42.8] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the whole-number "Total Approve" in the row dated 07-Jan-27 of Rasmussen's second-term approval history table. The fallbacks are the dated 7 January release, then the most recent earlier row with a result. The latest row is 28-Dec-26 at **41%**, one point above the 40% (24 December) quoted in the question. If Rasmussen skips only 1 January, the target is 7 releases later (29, 30, 31 December; 4, 5, 6, 7 January). Last winter it skipped both 1 and 2 January. The poll is a five-day rolling average of 300 likely voters a night, so none of the interviews in today's number should still be in the 7 January number. 7 January is an ordinary Thursday, so the fallbacks are unlikely to matter; if they did, today's value would be 41. Bounds are open at 34 and 48, far from the current value.

### Outside view

The reference class is the change in this same series over 7 releases (my calculation from the history table [1]).

| Sample | Releases | Mean level | SD of 7-release change | Regression forecast from 41 |
|---|---|---|---|---|
| 2 Feb – 28 Dec 2026 | 232 | 43.1 | 1.95 | 42.4 (residual SD 1.6) |
| 1 Sep – 28 Dec 2026 | 81 | 42.2 | 1.67 | 42.0 (residual SD 1.25) |

When the series stood at 41 since September (20 overlapping cases, so far fewer independent ones), the value 7 releases later was 40 (5%), 41 (20%), 42 (40%), 43 (30%) or 44 (5%).

Past misses of "last value persists" over 7 releases: 16 Nov 41 → 25 Nov 41 (0); 25 Nov 41 → 8 Dec 43 (+2); 4 Dec 42 → 15 Dec 44 (+2); 16 Dec 44 → 28 Dec 41 (−3).

### Inside view

- **Partial mean reversion, about +0.7.** The readings of 40–41 since 22 December are at the low end of the autumn range of 39–45. Much of the movement in a 1,500-person sample is noise. I do not take the full regression pull to 42.0–42.4, because the four most recent readings (41, 41, 40, 41) agree with each other and other pollsters reported record lows in December.
- **US strike on Cuba, 28 December: median unchanged, tails slightly wider.** It came at 1:57 a.m. ET, so today's number contains essentially no reaction. The closest precedent, the Venezuela operation on 3 January 2026, moved this series only from 44 (31 December) to 45 (7 January). Force against Cuba is unpopular (17% support in August) and the Republican reaction is split, so the direction is unclear.

Resulting approximate probabilities: ≤38 4%, 39 6%, 40 14%, 41 22%, 42 23%, 43 16%, 44 9%, ≥45 6%.

### Evidence

- 28 Dec 2026: 41% approve, 57% disapprove, 24% strongly approve, 46% strongly disapprove [1][2].
- Recent path: 44 (11–18 Dec), 43 (21 Dec), 41 (22 and 23 Dec), 40 (24 Dec), no poll 25 Dec, 41 (28 Dec) [1].
- Last winter's holiday period was quiet: 44 on 29–31 Dec 2025, 45 on 5 Jan, 44 on 6 Jan, 45 on 7 Jan 2026 [1][3].
- The US struck a Havana shipyard on 28 Dec; Trump said "we're not finished" if talks fail [4]. Coverage describes a divided MAGA movement [5].
- YouGov, 14–17 Aug 2026: 17% support using military force to take control of Cuba, 58% oppose [6].
- Silver Bulletin's net approval was −23.1 on 27 Dec, described as "back up" [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | — |
| Polymarket | no matching market found | 2026-12-28 | its approval markets use Silver Bulletin |
| Kalshi | no matching market found | 2026-12-28 | approval markets found do not use Rasmussen |
| Manifold | no matching market found | 2026-12-28 | only "how low" markets on averages |

### What would change my mind

- A reading of 39 or lower on 30–31 December would suggest a real drop, not noise, and move my median to about 40.
- Follow-up strikes on Cuba, or US casualties, would widen the range. A clear Republican rally would move the median to about 43.

### Sources

1. Rasmussen Reports, Trump Approval Index History – Second Term: https://www.rasmussenreports.com/public_content/politics/trump_administration_second_term/trump_approval_index_history_second_term (accessed 2026-12-28)
2. Rasmussen Reports, Daily Presidential Tracking Poll, 28 Dec 2026: https://www.rasmussenreports.com/public_content/politics/trump_administration_second_term/prez_track_dec28 (accessed 2026-12-28)
3. iHeart, Trump's first 2026 approval rating (search excerpt only): https://www.iheart.com/content/2026-01-05-trumps-first-2026-approval-rating-revealed/ (accessed 2026-12-28)
4. CNBC, Trump press conference on the Cuba strikes: https://www.cnbc.com/2026/12/28/trump-cuba-strikes-press-conference.html (accessed 2026-12-28)
5. Yahoo News, Trump's Cuba strike leaves MAGA supporters divided (search excerpt only): https://www.yahoo.com/news/politics/articles/trumps-cuba-strike-leaves-maga-172626367.html (accessed 2026-12-28)
6. Economist/YouGov, 14–17 Aug 2026 (search excerpt only): https://yougov.com/en-us/articles/55392-republicans-divided-whether-use-military-to-take-over-cuba-and-panama-canal-august-14-17-2026-economist-yougov-poll (accessed 2026-12-28)
7. Silver Bulletin, Trump approval tracker: https://www.natesilver.net/p/trump-approval-ratings-nate-silver-bulletin (accessed 2026-12-28)
8. Newsweek, pollsters showing Trump at record lows (search excerpt only): https://newsweek.com/every-pollster-showing-donald-trumps-approval-rating-at-a-record-low-12831639 (accessed 2026-12-28)

**Question**: [On January 7, 2027, what percentage will Rasmussen Reports' daily presidential tracking poll show approving of President Trump's job performance?](https://www.metaculus.com/questions/47379/)
**Date**: 2026-12-28
**Forecast**: Median 41.7%, IQR [40.6%, 42.8%]
**Thesis**: Rasmussen's latest reading is 41% (28 December), and over 7 releases this series typically moves 1–2 points and drifts back toward its autumn mean of about 42. The US strike on Cuba adds uncertainty but no clear direction, since the Venezuela operation last January moved this poll by about one point. The forecast is most sensitive to whether the late-December drop from 44 is noise or a real decline.
