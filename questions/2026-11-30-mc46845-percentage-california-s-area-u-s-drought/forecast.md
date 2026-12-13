# What percentage of California's area will the U.S. Drought Monitor map released on December 10, 2026 show as abnormally dry or in drought (D0–D4)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46845/ |
| **Tournament** | minibench — one shot, window 2026-11-30T20:03:20Z -> 2026-11-30T23:03:20Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 17, IQR [11, 24] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the California "D0-D4" percent-area value in the USDM statistics table for the map with data valid **Tuesday 2026-12-08** (released Thu 2026-12-10). Latest published map: data valid 2026-11-24, D0–D4 = 32.52 % (D0 28.8 %, D1 3.7 %, D2+ 0 %) [1][2]. Between them lie **two** weekly maps: valid 2026-12-01 (covers precipitation to Tue 12z Dec 1) and the target valid 2026-12-08 (precipitation through Tue 12z Dec 8). So two more USDM revisions. Recent weekly moves: 72.12 → 47.67 (−24.5) → 32.52 (−15.2). Floor in practice is the D1 area (3.7 %) unless D1 is also cut; a range of 0–100 with closed bounds.

### Outside view

Persistence: the last value (32.5 %) is the naive reference. In wet regimes USDM removes D0 step-wise with lag, and decrements shrink as the remaining area becomes the hardest, longest-deficit regions (e.g. D0 lingered in Del Norte in Feb 2026 despite wet weather [7]; in 2023's AR series USDM peeled categories roughly one per week). Over two weeks in a wet pattern, typical outcome is a further drop of 10–25 pp; with a dry interlude, ~0–5 pp. Fewer than three directly comparable cases with exact numbers found, so tails are widened.

### Inside view

- Wet pattern continues across the window: Weather West (Nov 28) flags a high-impact SoCal storm Tue Dec 1 (2–5+ in locally), NorCal rain from Sunday Nov 29, Sierra snow later in the week, active pattern through mid-December [4]. USDM's own 7-day QPF for Nov 24–Dec 1 had 2–5+ in for NorCal [3]; CPC (issued Nov 30) favours above-normal precipitation statewide Dec 6–10 [5]. That drives the median well below persistence.
- But the remaining ~32 % is the stubborn part: likely NE California/Great Basin edge (Modoc record dry Jan–Jun 2026, Lassen D1; northern Nevada D3–D4) and interior desert areas [6][8], where precipitation is lighter and long-term deficits slow removal. Several hydrological indicators lag.
- Model (judgement): Dec 1 map ~22–27 %, Dec 8 map ~12–22 %. Median 17 %; p5 4.5 (near D1-only), p95 33 (no further change).

### Evidence

- 2026-11-24 map: D0 28.8 %, D1 3.7 %, D2–D4 0 [2], matching the 32.52 % in the question.
- USDM 11-24 narrative: 90-day precip >150 % normal in much of CA; SWE 350 % of median; heavy QPF NorCal into Dec 1 [3].
- USDM 11-17 narrative: improvements across SE California; heavy precip NW California [9].
- Weather West 2026-11-28: Tuesday SoCal storm, statewide active pattern [4].
- CPC 6–10/8–14 day (2026-11-30): Dec 6–10 above normal all CA; Dec 8–14 NorCal above, SoCal near normal [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-11-30 | |
| Kalshi / Polymarket / Manifold | none found | 2026-11-30 | no USDM-California contract |

### What would change my mind

Where the remaining D0 sits: if it is mostly in SoCal deserts/interior hit by the Dec 1 storm, outcome could be <10 %; if mostly NE California/Modoc plateau with lighter totals, USDM may hold it near 25–32 %. A stall of the storm track (ridge) would keep the value near 30 %.

### Sources

1. Metaculus question text, raw/metaculus-question-2026-11-30.json (accessed 2026-11-30)
2. https://www.drought.gov/states/california (accessed 2026-11-30)
3. https://droughtmonitor.unl.edu/services/data/summary/html/usdm_summary_20261124.html (accessed 2026-11-30)
4. https://weatherwest.com/ (accessed 2026-11-30)
5. https://www.cpc.ncep.noaa.gov/products/predictions/610day/fxus06.html (accessed 2026-11-30)
6. https://www.drought.gov/drought-status-updates/drought-status-update-california-nevada-2026-10-16 (accessed 2026-11-30; search snippet)
7. https://www.yahoo.com/news/articles/despite-wet-weather-one-corner-194428107.html (accessed 2026-11-30)
8. https://www.drought.gov/sector-outlooks/southern-california-drought-early-warning-outlook-november-5-2026 (accessed 2026-11-30)
9. https://droughtmonitor.unl.edu/services/data/summary/html/usdm_summary_20261117.html (accessed 2026-11-30)
10. https://droughtmonitor.unl.edu/CurrentMap/StateDroughtMonitor.aspx?CA (accessed 2026-11-30; table not rendered)

**Question**: [What percentage of California's area will the U.S. Drought Monitor map released on December 10, 2026 show as abnormally dry or in drought (D0–D4)?](https://www.metaculus.com/questions/46845/)
**Date**: 2026-11-30
**Forecast**: Median 17.0%, IQR [11.0%, 24.0%]
**Thesis**: From 32.5% on the Nov 24 map, two more weekly USDM revisions fall in a wet pattern (Dec 1 SoCal storm, NorCal rain and Sierra snow, CPC wet Dec 6–10), so further D0 removal is likely; the remaining dryness is the stubborn NE/interior part, so decrements shrink. Most sensitive to where the residual D0 lies and how fast USDM removes long-term deficits.

## Resolution — 2026-12-13

Resolved **19.6** (synced from the Metaculus API). The bot's forecast was 17 [11, 24]. Official spot peer score: +8.65.
