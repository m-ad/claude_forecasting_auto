# Will Minneapolis–St. Paul International Airport report at least 1 inch of snow depth on December 25, 2026 (a 'white Christmas')?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47098/ |
| **Tournament** | minibench — one shot, window 2026-12-14T23:49:14Z -> 2026-12-15T02:49:14Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 33.0%, IQR [24.0%, 43.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves YES if the "SNOW DEPTH" in the NWS Twin Cities CLI for MSP, climate date **December 25, 2026**, is ≥ 1 inch (latest or corrected issuance; fallback is IEM CLIMSP). A trace or 0 resolves NO. The value is the morning snow-on-ground observation (whole inches). **Arithmetic:** the question text is outdated. 1.2 in fell at MSP on Dec 12, and the Dec 14 CLI shows **SNOW DEPTH 1**, exactly at the threshold, with a high of 34 °F [1]. NWS adds 0.5–1 in on Wed–Thu Dec 16–17, then highs in the 30s to near 40 on Dec 19–20 [2]. That leaves about 10 days of melt and refill before Christmas morning. A 1–2 in pack is unlikely to survive a weekend near 40 °F.

### Outside view

Climatology: 71% of 125 years were white Christmases (MN DNR [5]); NOAA normals put it at about 74%. Conditioning on a strong El Niño gives 3 of 8 years white (KEYC [5]), about 40%. A better reference class is "nearly bare ground about 6 days before Christmas, in a warm pattern." For that class, YES needs about ≥ 1 in of fresh snow between Dec 20 and 25 that lasts to the morning of the 25th. In late December MSP gets a ≥ 1 in snowfall day roughly once every 8–10 days, so the chance of one in a 5-day window is about 35–45% before accounting for warmth (rough estimate, my speculation).

### Inside view

- The current 1 in pack very likely melts in the Dec 19–20 warmup (highs upper 30s to low 40s [2][7]). I give it about 10% to survive, through a weaker warmup or Wednesday snow adding depth.
- CPC Dec 20–24: above-normal temperature and **above-median precipitation**. Dec 22–28: above-normal temperature [3]. Wet and mild means some precipitation could fall as rain. Late-December "above normal" at MSP still means highs around the low 30s, though, so snow can stick.
- AccuWeather (Dec 14) raised Minneapolis to 40–75% [4]. The ECMWF is more generous than the GFS with Upper Midwest snow cover on Christmas [6]. That is the main argument for YES.
- Combined: P(pack survives) ≈ 0.08 + P(fresh ≥ 1 in Dec 21–25 that lasts | melted) ≈ 0.25–0.30, for a total of about 33%. AccuWeather's range pulls this slightly up. The persistent warm signal, WCCO's pessimism and the El Niño analogues pull it down. Median **33%**.

### Evidence

- CLI Dec 14: depth 1 in, month snowfall 1.2 in, max 34 / min 24 [1].
- NWS MPX AFD Dec 14: 0.5–1 in Wed–Thu; Sat highs 30s to near 40; no long-term section [2].
- CPC outlooks issued Dec 14 (see above) [3].
- WCCO (Dec 14): Wednesday snow "gone by Thursday," upper 30s next weekend [4][7].
- Strong El Niño winters: 3 of 8 white Christmases in the Twin Cities [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Kalshi KXSNOWXMASMSP | ~42% | 2026-12-13 | different criterion (measurable snowfall *on* Dec 25); thin volume; secondhand report |
| Manifold multi-city | ~66% | 2026-12-14 | 3 traders, uses the same 1 in depth criterion; discounted |
| AccuWeather | 40–75% | 2026-12-14 | via news report |
| WeatherBug / 4070weather | ~60% | ~2026-12-10 | climatology adjusted for El Niño |

### What would change my mind

Model consensus on a snowstorm across southern Minnesota on Dec 22–24, followed by highs at or below freezing, would move this to 70%+. A weaker Dec 19–20 warmup that leaves ≥ 1 in on the ground would also raise it. A persistent ridge with highs in the upper 30s through Christmas Eve would drop it below 15%.

### Sources

1. https://forecast.weather.gov/product.php?site=NWS&issuedby=MSP&product=CLI (accessed 2026-12-15)
2. https://forecast.weather.gov/product.php?site=NWS&issuedby=MPX&product=AFD (accessed 2026-12-15)
3. https://www.cpc.ncep.noaa.gov/products/predictions/610day/fxus06.html (accessed 2026-12-15)
4. https://www.audacy.com/wccoradio/news/weather/winter-showed-up-white-christmas (accessed 2026-12-15; search snippet)
5. https://www.dnr.state.mn.us/climate/summaries_and_publications/white_christmas.html and https://www.keyc.com/2026/12/10/look-back-el-nio-white-christmases/ (accessed 2026-12-15; search snippets)
6. https://www.foxweather.com/weather-news/first-white-christmas-forecast-models-snow-2026 (accessed 2026-12-15; search snippet)
7. https://www.startribune.com/monday-forecast-a-glimmer-of-hope-for-minnesotas-snow-lovers/601937317 (accessed 2026-12-15; search snippet)
8. https://rollingout.com/2026/12/13/white-christmas-2026-el-nino-snow/ (accessed 2026-12-15; search snippet)
9. https://manifold.markets/herzog/which-of-these-us-cities-will-have (accessed 2026-12-15; search snippet)

**Question**: [Will Minneapolis–St. Paul International Airport report at least 1 inch of snow depth on December 25, 2026 (a 'white Christmas')?](https://www.metaculus.com/questions/47098/)
**Date**: 2026-12-15
**Forecast**: Median 33.0%, IQR [24.0%, 43.0%]
**Thesis**: MSP has exactly 1 in on the ground (CLI Dec 14), but NWS forecasts highs near 40 °F on Dec 19–20. CPC favours above-normal temperatures through Christmas week with above-median precipitation. So YES needs fresh snow of about 1 in or more around Dec 21–25 that lasts, which is well below the 71% climatology. The forecast is most sensitive to whether a Christmas-week storm comes in as snow.

## Resolution — 2026-12-27

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 33.0% [24.0%, 43.0%]. Official spot peer score: +12.30.
