# How many cumulative suspected meningitis cases in Gaza since 1 October 2026 will OCHA's most recent situation report published before 12 December 2026 report?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46835/ |
| **Tournament** | minibench — one shot, window 2026-11-30T18:19:42Z -> 2026-11-30T21:19:42Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 800, IQR [705, 868] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the cumulative count of suspected meningitis cases in Gaza, counted from 1 October 2026 (WHO's Early Warning, Alert and Response System, EWARS). The count comes from the **latest OCHA oPt Humanitarian Situation Report published before 12 Dec 2026 00:00 UTC that states the figure**. If the report gives only viral and bacterial counts, they are added together. The latest value is **692** (report dated 26 Nov, data to 23 Nov) [2]. OCHA has published about one report a week: 29 Oct, 5 Nov, 8 Nov, 13 Nov, 18 Nov and 26 Nov [1]. So probably two more reports come out before the deadline: one around 3 Dec (data to about 30 Nov) and one around 10 Dec (data to about 7 Dec). The second could slip past 12 Dec. Not every report carries the figure: the 18 Nov report does not mention meningitis at all [3]. The arithmetic: October had 380 cases (12.3 a day) and 1–23 November had 312 (13.6 a day). At 13 a day, data to 30 Nov gives 692 + 7×13 ≈ **783**, and data to 7 Dec gives ≈ **874**. If no new report states the figure, the answer stays **692**.

### Outside view

The last value plus the current trend, over 7–14 days of extra data. Daily accrual held at 12–14 across October and November [2]. Enterovirus meningitis outbreaks usually last one to six months [8], and this one has been running for about eight weeks. No source published in this window is available to measure how far such extrapolations miss, so I widened the tails.

### Inside view

I mixed three scenarios:
- **No newer report with the figure (25%).** The answer stays at 692. This is likely enough because the 18 Nov report skipped meningitis entirely.
- **The last qualifying report is the ~3 Dec one (30%).** Centre 785, SD 40.
- **A ~10 Dec report qualifies (45%).** Centre 875, SD 65. The SD covers a rate of 9–18 a day and late EWARS reporting.

Result: median ≈ 800, IQR 705–868, p5–p95 688–960. The tails are open: a data date nearer 10 Dec, or faster accrual during the winter floods, could push the count past 950.

### Evidence

- 26 Nov OCHA report: 692 suspected cases, 1 Oct–23 Nov (476 viral, 216 bacterial). November was running at 13.6 cases a day [2].
- 13 Nov OCHA report: 413 probable cases in epidemiological weeks 40–44 (27 Sep–31 Oct) [4].
- 18 Nov OCHA report (published 20 Nov): no mention of meningitis [3].
- WHO on 13 Nov: winter rains "showed us what the coming months will bring" [5]. Early-November floods worsened conditions in the camps [6].
- No source shows the outbreak slowing in late November (searched; nothing found).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Polymarket / Kalshi / Manifold | none found | 2026-11-30 | no matching market |

### What would change my mind

- Whether OCHA's December reports repeat the since-1-October figure. If they skip it, the answer stays 692.
- The data date of the last report before 12 Dec. Each extra day adds about 13 cases.

### Sources

1. https://www.ochaopt.org/publications/situation-reports (accessed 2026-11-30)
2. https://www.ochaopt.org/content/humanitarian-situation-report-26-november-2026 (accessed 2026-11-30)
3. https://www.ochaopt.org/content/humanitarian-situation-report-18-november-2026 (accessed 2026-11-30)
4. https://www.ochaopt.org/content/humanitarian-situation-report-13-november-2026 (accessed 2026-11-30; search snippet)
5. https://www.al-monitor.com/originals/2026/11/respiratory-illnesses-rise-gaza-worst-come-winter-floods-arrive-who-says (accessed 2026-11-30; search snippet)
6. https://www.latintimes.com/gaza-meningitis-outbreak-storms-flood-displacement-camps-601481 (accessed 2026-11-30; search snippet)
7. https://www.ungeneva.org/en/news-media/press-briefing/2026/11/un-geneva-press-briefing-4 (accessed 2026-11-30; cited from question background, not fetched)
8. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm4929a5.htm (accessed 2026-11-30; search snippet)

**Question**: [How many cumulative suspected meningitis cases in Gaza since 1 October 2026 will OCHA's most recent situation report published before 12 December 2026 report?](https://www.metaculus.com/questions/46835/)
**Date**: 2026-11-30
**Forecast**: Median 800 cases, IQR [705 cases, 868 cases]
**Thesis**: OCHA's last count was 692 suspected cases through 23 Nov, accruing about 13 a day. One or two more roughly weekly reports should come before 12 Dec, giving about 785 (data to ~30 Nov) or about 875 (data to ~7 Dec). About 25% of the weight stays on 692 because OCHA's 18 Nov report left meningitis out entirely. The answer is most sensitive to which report is the last one carrying the figure.

## Resolution — 2026-12-13

Resolved **692.0** (synced from the Metaculus API). The bot's forecast was 800 [705, 868]. Official spot peer score: +114.53.
