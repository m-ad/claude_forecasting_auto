# How many combat clashes will the Ukrainian General Staff report on December 25, 2026 — the middle day of the proposed Christmas ceasefire?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47117/ |
| **Tournament** | minibench — one shot, window 2026-12-15T13:29:46Z -> 2026-12-15T16:29:46Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 120, IQR [99, 142] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves to the full-day count of "combat clashes / combat engagements" for **25 December 2026** in the General Staff's 08:00 Kyiv update of **26 December 2026**. The 16:00 and 22:00 partial counts on the 25th do not count, and neither do separate tallies of ceasefire "violations". It is a single day, 10 days after today. The range is 0–300 with an open upper bound. Arithmetic: the last five full-day values found for December 2026 are about 117, 149, 164, 110 and 132 (mean ≈ 134, range 110–164). On 25 Dec 2025, a Christmas with no truce, the count was 121 (115 at 22:00). The Dec 24–26 truce is **not agreed**. On Dec 11 Trump said it was "being considered by both sides", and only the Dec 31–Jan 2 and Jan 6–8 windows are confirmed. Read literally, the title's "proposed Christmas ceasefire" may never take effect.

### Outside view

- **Reference class 1, ordinary days in December 2026:** roughly 110–165 clashes a day. Mean about 134, day-to-day standard deviation about 20–25.
- **Reference class 2, declared truces:**
  - Easter 2026 (agreed by both sides): truce-day counts of 101–120 and 107, against a spring baseline of about 150–180, a ratio of about 0.65–0.75. ACLED measured 36 % fewer frontline events.
  - Victory Day 2025 (one-sided): full-day counts of 147–193, essentially no reduction.
- **Christmas with no truce:** 2025 showed only a mild dip (121, against about 150 in mid-December).

### Inside view

I model two scenarios:

| Scenario | Probability | Model | Median |
|---|---|---|---|
| A: no truce, or a truce that is not observed | 65 % | lognormal, sd ≈ 20 % | ~132 |
| B: truce agreed by both sides and partly observed, Easter-like | 35 % | lognormal, sd ≈ 25 % | ~95 |

- **Why 35 % for B:** Putin already agreed to two other windows, and the US asked for this one explicitly. Against that, the Kremlin rejected a Christmas truce in 2025, and I found no 2026 acceptance.
- **Mixture (Monte Carlo):** p5 72, p10 81, p25 99, p50 120, p75 142, p90 163, p95 178.
- **Tails:** kept wide because single-day counts are noisy (110 → 164 within two days).

### Evidence

- 2026-12-11/12: Trump said Putin agreed to the Dec 31–Jan 2 and Jan 6–8 truces. Dec 24–26 is only "being considered", and Zelensky backs it [1][2][3].
- December 2026 General Staff counts: 149 (Dec 8), 164 (Dec 9), 110 (Dec 10), 132 (Dec 12) [4].
- Easter 2026 truce: 120 and 107 clashes on truce days; ACLED counted 36 % fewer frontline events [5][6].
- Christmas 2025, no truce: 121 full-day [7].
- Victory Day 2025: about 147–193 clashes a day; the truce did little [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket, ceasefire by 31 Dec 2026 | ~9.5 % | 2026-11-05 | a permanent ceasefire, not a holiday truce [9] |
| Kalshi | none found | 2026-12-15 | |

### What would change my mind

- **Russia formally accepts Dec 24–26, with both General Staffs ordering a halt:** median to about 95–100.
- **Kremlin rejection, or a major offensive surge in the run-up:** median to about 135–140.

### Sources

1. https://aljazeera.com/news/2026/12/12/russia-ukraine-agree-holiday-ceasefire-will-it-hold (accessed 2026-12-15)
2. https://www.ibtimes.co.uk/kremlin-putin-proposed-ukraine-ceasefires-new-year-christmas-1838306 (accessed 2026-12-15)
3. https://thedefensepost.com/2026/12/12/russia-ukraine-back-holiday-ceasefires-over-new-year-orthodox-christmas/ (accessed 2026-12-15)
4. https://www.ceskenoviny.cz/ukrinform/cesky/zprava.php?id=1471544 (accessed 2026-12-15)
5. https://acleddata.com/update/ukraine-war-situation-update-11-17-april-2026 (accessed 2026-12-15)
6. https://censor.net/en/photonews/3610163/107-engagements-on-the-front-line-in-24-hours-the-general-staff-has-assessed-the-ceasefire (accessed 2026-12-15)
7. https://www.pravda.com.ua/eng/news/2025/12/26/8013440 (accessed 2026-12-15)
8. https://english.nv.ua/russian-war/russia-intensified-attacks-during-its-own-declared-truce-deepstate-50512998.html (accessed 2026-12-15)
9. https://www.riotimesonline.com/ukraine-ceasefire-odds-fall-polymarket-2026/ (accessed 2026-12-15)

**Question**: [How many combat clashes will the Ukrainian General Staff report on December 25, 2026 — the middle day of the proposed Christmas ceasefire?](https://www.metaculus.com/questions/47117/)
**Date**: 2026-12-15
**Forecast**: Median 120 clashes, IQR [99, 142]
**Thesis**: December 2026 daily counts are about 110–165 (mean ≈ 134), and an agreed truce (Easter 2026) cut them by about 30 %. The Dec 24–26 truce is only "being considered", so I give it ~35 % weight. The forecast is most sensitive to whether Russia formally accepts the Christmas window.

## Resolution — 2026-12-26

Resolved **74.0** (synced from the Metaculus API). The bot's forecast was 120 [99, 142]. Official spot peer score: -10.68.
