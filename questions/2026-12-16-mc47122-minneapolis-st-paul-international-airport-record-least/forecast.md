# Will Minneapolis–St. Paul International Airport record at least 0.1 inch of snowfall on December 24 or December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47122/ |
| **Tournament** | minibench — one shot, window 2026-12-15T23:18:42Z -> 2026-12-16T02:18:42Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 34.0%, IQR [26.0%, 42.0%] (v1, 2026-12-16) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-16

### What resolves YES

YES if the "SNOWFALL (IN)" row, labelled "YESTERDAY", in the NWS Twin Cities climate summary (CLI) for MSP shows at least 0.1 inch for December 24, 2026 **or** for December 25, 2026. Corrected reports override earlier ones. A trace ("T") does not count, and snow on the ground does not count. That makes this stricter than both the classic "white Christmas" (at least 1 inch on the ground) and Kalshi's Christmas market (any trace, Dec 25 only). Starting point: the Dec 15 CLI shows 0.0 snowfall that day, 1.2 inches for the month to date (all of it on Dec 12) and a trace on the ground [1]. The resolution days are 8–9 days after the question opened.

### Outside view

MSP averages 7.9 December days with at least 0.1 inch of snow (DNR, 1891–2011) [5], about a 25% chance on any given day. Two adjacent days are correlated because one storm can cover both. With P(no snow day 2 | no snow day 1) ≈ 0.80, P(neither day) ≈ 0.75 × 0.80 = 0.60, which puts climatology at about 38–40% for "at least one of the two days". The 71% white-Christmas rate [4] measures snow depth, not new snowfall, so it does not apply here.

### Inside view

- **Warm regime (−6 pp).** It is a strong El Niño year with a record-warm autumn. The DNR finds about 24% less snow at MSP in El Niño winters [6]. On Dec 15 the Climate Prediction Center (CPC) favoured above-normal temperatures for Minnesota over both Dec 21–25 and Dec 23–29 [3]. Warmth reduces the share of precipitation that falls as snow.
- **Active pattern (+2 pp).** The same CPC issuance favours above-normal precipitation for Minnesota on Dec 21–25 [3]. The NWS Area Forecast Discussion (AFD) of Dec 15 describes next week as low-confidence, with three scenarios [2]: a system passing southeast (dry), a powerful low tracking across Minnesota (rain, a dry slot, possible wrap-around snow), or a hybrid. A wrap-around snow on the back of a low could easily drop 0.1 inch on Dec 24 or 25. Timing is unknown.
- **Net:** about 34%. The two adjustments rest on different facts (temperature versus storminess), so neither is double-counted.

### Evidence

- CLI for Dec 15, 2026: 0.0 inch that day, 1.2 inches for the month, trace on the ground [1].
- First measurable snow of the season was 1.2 inches on Dec 12, a record-late date. A cold midweek followed, then a warm-up into the weekend of Dec 19–20 [7].
- NWS AFD, issued 5:34 PM CST Dec 15: highs in the low 40s by the weekend; next week has "a plethora of solutions", with "no convincing evidence" for any one of them [2].
- CPC Dec 15: Minnesota above normal for both temperature and precipitation on Dec 21–25, and above normal for temperature with near-normal precipitation on Dec 23–29 [3].
- Seasonal context: Fox 9 (Nov 13) said "Super El Niño … make a brown Christmas more likely" [8]. KTTC (Dec 8) cited Euro and GFS runs showing little snow before Christmas [9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-16 | |
| Kalshi (KMSP, snow on Christmas) | ~45% | snapshot, date unknown | trace counts, Dec 25 only. A looser and a narrower event at once; I could not fetch the live price (HTTP 429) [10] |
| Polymarket / Manifold | none found | 2026-12-16 | |

Translating Kalshi to this question: a trace alone accounts for a large share of December snow days. Converting 45% for any snow on Dec 25 to at least 0.1 inch on Dec 25 gives roughly 25–30%. Adding Dec 24 brings it to roughly 38–42%. That is a bit above my number, and it is part of why I don't go lower.

### What would change my mind

The one thing that matters is the track and timing of next week's storm. A powerful low passing northwest of MSP around Dec 23–24, with cold air wrapping in behind it, would push this toward 60%. A system passing southeast, or warm rain on both days, would push it toward 15%.

### Sources

1. NWS Twin Cities Daily Climate Report (CLI), MSP, Dec 15 2026 — https://forecast.weather.gov/product.php?site=MPX&issuedby=MSP&product=CLI (accessed 2026-12-16)
2. NWS Twin Cities Area Forecast Discussion, Dec 15 2026 — https://forecast.weather.gov/product.php?site=MPX&issuedby=MPX&product=AFD (accessed 2026-12-16)
3. CPC 6–10/8–14 day prognostic discussion, Dec 15 2026 — https://tgftp.ncep.noaa.gov/data/raw/fx/fxus06.kwbc.pmd.mrd.txt (accessed 2026-12-16)
4. Minnesota DNR, Historical chances of a white Christmas — https://dnr.state.mn.us/climate/summaries_and_publications/white_christmas.html (accessed 2026-12-16)
5. Minnesota DNR, Twin Cities snow event counts — https://dnr.state.mn.us/climate/twin_cities/snow_event_counts.html (accessed 2026-12-16)
6. Minnesota DNR, Strong El Niño and winter in the Twin Cities — https://dnr.state.mn.us/climate/journal/1508_el_nino.html (accessed 2026-12-16)
7. MPR News Updraft, Dec 13 2026 — https://mprnews.org/story/2026/12/13/twin-cities-see-first-measurable-snowfall-blustery-winds-and-cold-to-follow (accessed 2026-12-16)
8. Fox 9, Will Minnesota have a white Christmas? (Nov 13 2026) — https://www.fox9.com/weather/will-minnesota-have-white-christmas-2026 (accessed 2026-12-16)
9. KTTC, White Christmas 2026 and El Niño (Dec 8 2026) — https://www.kttc.com/2026/12/08/white-christmas-2026-how-el-nio-could-impact-minnesota-iowa-snow-chances/ (accessed 2026-12-16; via search snippet)
10. Kalshi Christmas snow markets — https://kalshi.com/christmas (accessed 2026-12-16; fetch failed, figure from search snippet)

**Question**: [Will Minneapolis–St. Paul International Airport record at least 0.1 inch of snowfall on December 24 or December 25, 2026?](https://www.metaculus.com/questions/47122/)
**Date**: 2026-12-16
**Forecast**: Median 34.0%, IQR [26.0%, 42.0%]
**Thesis**: Climatology gives about 38–40% for at least 0.1 inch of snow on one of the two days (7.9 measurable-snow December days at MSP). A strong El Niño and the CPC's warm Christmas-week outlook trim that, while an active but low-confidence storm pattern next week (NWS AFD) keeps it from falling far. The track and timing of that storm is the swing factor.

## Resolution — 2026-12-27

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 34.0% [26.0%, 42.0%]. Official spot peer score: +16.45.
