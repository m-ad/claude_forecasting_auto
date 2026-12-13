# What will be the highest report number in the IACR ePrint 2026 archive published before December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46839/ |
| **Tournament** | minibench — one shot, window 2026-11-30T18:50:05Z -> 2026-11-30T21:50:05Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 3246, IQR [3229, 3264] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the largest N such that report 2026/N exists on the IACR Cryptology ePrint Archive on 11 Dec 2026 and its own page shows an "approved" date (UTC) on or before **10 Dec 2026**. Numbers are assigned in submission order, so what matters is how many submissions arrive between now and roughly 8–9 Dec. Approval usually follows within 0–3 days (examples: 3027 took 3 days, 3080 took 2, 3090 took 1). Arithmetic: the current top is **2026/3090**, received 28 Nov and approved 29 Nov ([1], fetched 2026-11-30). If submissions approved by 10 Dec run up to about 8.5 Dec, that is about **10.5 days of new submissions**. At 13.5 per day that gives 3090 + 142 = **3232**; at 15 per day **3248**; at 18 per day **3279**; at 12 per day **3216**. Gaps in the numbering do not matter, because only the highest number counts. Both bounds are open.

### Outside view

**The pace from the archive's own pages:**

| Period | Pace |
|---|---|
| 2026: 2766 (received 4 Nov) → 2900 (15 Nov) | 12.2/day |
| 2026: 2900 → 3000 (23 Nov) | 12.5/day |
| 2026: 3000 → 3090 (28 Nov) | 18/day |
| 2026: average for 4–28 Nov | **13.5/day** |

**Seasonality in past years.** Neither past year slowed down in early December:

| Year | Reports (received date) | Pace |
|---|---|---|
| 2024 | 1900 (22 Nov) → 1950 (2 Dec) | 5.0/day |
| 2024 | 1950 (2 Dec) → 2000 (11 Dec) | 5.6/day |
| 2025 | 2050 (6 Nov) → 2150 (25 Nov) | 5.3/day |
| 2025 | 2150 → 2200 (5 Dec) | 5.0/day |
| 2025 | 2200 → 2250 (15 Dec) | 5.0/day |

So early December has run at about 0.95–1.1× the November pace. Using the 24-day average of 13.5/day gives about 3232.

**How far off can a pace-based prediction be?** Over 10-day windows, the observed paces vary by about ±15–25%. That is ±20–35 reports over this horizon.

### Inside view

- **Volume keeps growing through 2026.** The archive has already received over 3,000 reports this year, against 2,337 in all of 2025 [3]. That points to a rate at or above the November average rather than below it.
- **The 23–28 Nov spike may be partly temporary.** PKC 2027 sent its decisions on 26 Nov [5], and accepted papers tend to be posted afterwards.
- **A possible small bump ahead.** Eurocrypt 2027 sent early-rejection notices on 30 Nov [4], and the ToSC deadline is 1 Dec.

I put the median at about 15 per day, which gives **3246**. For the IACR-style 2025 pattern I found no holiday slowdown before mid-December.

The distribution below is skewed slightly to the upside because the series has been accelerating:

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Report number | 3202 | 3212 | 3229 | 3246 | 3264 | 3282 | 3295 |

The 5th percentile (about 11/day) and the 95th (about 19.5/day) cover every pace observed this November.

### Evidence

- 2026-11-30: the 7-day listing shows the highest report is 2026/3090 (updated 29 Nov), and 3081–3089 are dated 27 Nov [1].
- Single report pages for 2026, 2025 and 2024 give the received dates used in the pace tables above [2].
- The browse-by-year page counts 3,012 papers for 2026 (a snapshot), 2,337 for 2025 and 2,100 for 2024 [3].
- I found no new approval-delay policy and no outage. The IACR news feed was still posting ePrint items on 29 Nov [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Polymarket / Kalshi / Manifold | none found | 2026-11-30 | |
| Question text's own pace scenarios | 3220–3290 | 2026-11-30 | 12–18 per day |

### What would change my mind

- **Lower:** a backlog in approvals around 10 Dec, so that the last approved report was received earlier than expected; or the pace dropping back to the early-November 12/day.
- **Higher:** the 18/day pace of late November lasting, or a pre-holiday surge (2026 has broken every past volume pattern).

### Sources

1. https://eprint.iacr.org/days/7 (accessed 2026-11-30)
2. https://eprint.iacr.org/2026/2766 , https://eprint.iacr.org/2026/2900 , https://eprint.iacr.org/2025/2150 , https://eprint.iacr.org/2025/2200 , https://eprint.iacr.org/2025/2250 , https://eprint.iacr.org/2024/1950 , https://eprint.iacr.org/2024/2000 (accessed 2026-11-30)
3. https://eprint.iacr.org/byyear (accessed 2026-11-30; via search snippet)
4. https://eurocrypt.iacr.org/2027/ (accessed 2026-11-30; via search snippet)
5. https://www.iacr.org/events/?by=submit (accessed 2026-11-30; via search snippet)
6. https://iacr.org/news/item/30756 (accessed 2026-11-30; via search snippet)

**Question**: [What will be the highest report number in the IACR ePrint 2026 archive published before December 11, 2026?](https://www.metaculus.com/questions/46839/)
**Date**: 2026-11-30
**Forecast**: Median 3246, IQR [3229, 3264]
**Thesis**: The top report is 2026/3090 (received 28 Nov). Reports approved by 10 Dec will cover about 10.5 more days of submissions. November's pace was 13.5/day on average and 18/day in the last week, and neither 2024 nor 2025 slowed in early December, so I project about 15/day. The forecast is most sensitive to whether the late-November surge lasts.

## Resolution — 2026-12-13

Resolved **3229.0** (synced from the Metaculus API). The bot's forecast was 3246 [3229, 3264]. Official spot peer score: +22.49.
