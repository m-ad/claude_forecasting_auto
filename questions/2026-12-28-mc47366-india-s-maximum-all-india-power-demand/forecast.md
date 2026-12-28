# What will India's maximum all-India power demand met be on 7 January 2027, in GW?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47366/ |
| **Tournament** | minibench — one shot, window 2026-12-28T11:00:45Z -> 2026-12-28T14:00:45Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 255.3, IQR [252.2, 258.4] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The question resolves to the all-India "Max Demand Met during the day (MW)" in Grid-India's daily Power Supply Position (PSP) report for Thursday 7 January 2027, divided by 1,000. FactIQ mirrors the series, and the Grid-India report governs if they differ. This is the highest demand at any time of day, not the evening-peak figure, which is far lower. The latest value I could read is 247.432 GW for Saturday 26 December 2026 [1], so the target is 12 daily reports ahead. Both bounds (235 and 280 GW) are open. The lower bound is 12.4 GW below the latest value.

### Outside view

The reference class is the same date in the last four winters, using Grid-India's daily series [2]. The predictor is the mean of 25 and 26 December, adjusted for weekday (Saturday −1 %, Sunday −3.5 %, Monday −0.5 %; these factors are my approximations).

| Winter | 25–26 Dec mean (GW, raw) | 7 Jan (GW, raw) | Adjusted ratio, 7 Jan | Adjusted ratio, mean of 5–10 Jan | 7 Jan miss vs a +2 % rule |
|---|---|---|---|---|---|
| 2022–23 | 195.1 | 203.7 (Sat) | 1.033 | 1.034 | +1.3 % |
| 2023–24 | 208.2 | 203.0 (Sun) | 1.008 | 1.006 | −1.2 % |
| 2024–25 | 219.4 | 228.1 (Tue) | 1.039 | 1.033 | +1.9 % |
| 2025–26 | 237.5 | 238.3 (Wed) | 1.003 | 1.011 | −1.7 % |

Demand usually rises about 2 % from Christmas to 7 January. The four misses run from −1.7 % to +1.9 %, or about −4 to +5 GW at today's level. They fall on both sides, so they do not call for a shift in the median.

### Inside view

- **Level.** 25 December was 250.8 GW and 26 December 247.4 GW, about 250.3 GW on a weekday basis. Applying the 5–10 January ratios gives a median of 255.9 GW, with a middle half of 252–259.
- **Alternative base.** Using all five known days (16, 18, 19, 25 and 26 December) gives about 260.6 GW. I give this little weight, because the 16–19 December days were quoted as highs. The average daily peak for 1–21 December was only 241 GW [5].
- **Year-on-year check.** Growth was 10–11 % on 16–19 December but 5–6 % on 25–26 December, because last winter's demand was already climbing by then. Early January 2026 weekdays ran at about 239–240 GW. Growth of 5–8 % on that gives about 251–259 GW. This takes 0.6 GW off the median.
- **Weather.** Late December was unusually mild and wet in the north, and a sharp cooling is forecast from 29 December, which supports demand. A new western disturbance (a rain-bearing system from the west) is expected from 3 January [6]. If it brings widespread rain to the plains, irrigation pumping would fall. I left the median alone and widened the lower tail.
- **Result.** Median 255.3 GW, with 5th and 95th percentiles of 246 and 264 GW. The range is wider than the four past misses because four winters is a small sample.

### Evidence

- 26 December 2026: 247,432 MW, down 3,326 MW from 25 December [1].
- The question text lists 246.4 GW (16 Dec), 253.1 (18 Dec, the winter high), 250.3 (19 Dec) and 250.8 (25 Dec).
- Last winter: 238.3 GW on 7 January 2026, 238.8 on 8 January and 245.4 on 9 January [2].
- 1–8 December 2026: average daily peak 236.62 GW, up 11 % on a year earlier [3].
- Energy demand grew 7.3 % year on year over 1–19 December. ICRA cites industry, winter-crop irrigation, heating and a low base [4].
- Reservoir storage was 66.76 % of last year's level on 17 December, which raises groundwater pumping. Coal stocks were 44 % of the norm, and a 22 million unit shortage was reported on 19 December, a small risk to demand *met* [7].
- Rain can cut demand sharply: the daily series fell from 218.6 GW on 26 December 2024 to 197.7 GW on 28 December 2024 [2]. That rain caused this fall is my inference.
- Forecast after 28 December: minimum temperatures in the northwest fall 6–8 °C, with dense fog to 2 January [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus community | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | only Texas peak-demand markets |
| Question writer's text | "around 250–265 GW" | 2026-12-28 | extrapolates December growth |
| Official January 2027 projection | none found | 2026-12-28 | |

### What would change my mind

- Widespread rain over the northern and central plains on 4–7 January would point to 245–250 GW.
- A dry cold wave after the 3 January system, with weekday peaks already above 255 GW by 31 December, would point to 260 GW or more.
- I found no values for 20–24 or 27 December. If those weekdays were well below 250 GW, my starting level is too high.

### Sources

1. FactIQ, India maximum demand met during the day: https://www.factiq.com/series/mospi%3A%3Amospi-gridindia%3Amax_demand_met_all-india (accessed 2026-12-28)
2. R. Andrew, compilation of Grid-India daily reports, column "India: MaximumDemand": https://robbieandrew.github.io/india/data/POSOCO_data.csv (accessed 2026-12-28)
3. BigMint, 10 December 2026: https://www.bigmint.co/insights/detail/india-power-demand-rebounds-in-early-dec26-despite-winter-cooling-816946 (accessed 2026-12-28)
4. ICRA, 21 December 2026: https://www.icra.in/Research/ViewResearchReport/7260 (accessed 2026-12-28)
5. BigMint, 1–21 December average (search snippet only; article paywalled): https://www.bigmint.co/insights/detail/india-power-demand-strengthens-even-as-coal-stocks-rise-820919 (accessed 2026-12-28)
6. The Week, 28 December 2026: https://www.theweek.in/news/india/2026/12/28/imd-weather-update-jammu-and-kashmir-intense-snowfall-set-to-improve-from-january-2.html (accessed 2026-12-28)
7. Asianet Newsable: https://newsable.asianetnews.com/business/behind-india-record-december-power-usage-depleted-reservoirs-active-factories-and-tight-coal-stocks-articleshow-gbfqlhf (accessed 2026-12-28)
8. Business Today, 27 December 2026: https://www.businesstoday.in/india/story/blinding-fog-snow-hailstorms-brutal-cold-imd-issues-weather-alerts-across-india-till-new-year-575794-2026-12-27 (accessed 2026-12-28)

**Question**: [What will India's maximum all-India power demand met be on 7 January 2027, in GW?](https://www.metaculus.com/questions/47366/)
**Date**: 2026-12-28
**Forecast**: Median 255.3 GW, IQR [252.2 GW, 258.4 GW]
**Thesis**: In the last four winters, demand in early January ran about 2 % above the 25–26 December level, which is now about 250 GW on a weekday basis. Year-on-year growth of 5–8 % on last January's 239–240 GW gives a similar range. The forecast is most sensitive to whether rain from the western disturbance due on 3 January cuts irrigation load in the plains.
