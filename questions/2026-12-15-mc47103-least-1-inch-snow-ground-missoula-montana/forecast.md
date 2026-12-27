# Will at least 1 inch of snow be on the ground at Missoula Montana Airport on the morning of December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47103/ |
| **Tournament** | minibench — one shot, window 2026-12-15T02:11:56Z -> 2026-12-15T05:11:56Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 37.0%, IQR [28.0%, 47.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves YES if the "Snow Depth 12z" value for KMSO (Missoula/Bell Field) on **December 25, 2026** in the IEM-parsed NWS CF6 table is **≥ 1 inch**. A 0 or a "T" (trace) resolves NO. If the CF6 value is missing, the CLI "SNOW DEPTH" for Dec 25 is used instead; if neither exists, the question is annulled. **The gap today:** the CLI for Dec 14 reports a depth of **T**, so there is no snowpack to carry forward. YES needs at least 1 in of new snow to fall between now and Dec 24 and survive to the 12Z (05:00 MST) observation on Christmas morning. That is 10 days out.

### Outside view

- NOAA's 1991–2020 normals give KMSO a **56%** chance of ≥ 1 in on Dec 25 (weathertally, 56.2%).
- Station compilations give 19 of 30 years (1996–2025), about **63%**.
- Recent years: 2023, 2024 and 2025 all missed, the longest streak since 1955.

I use **~58%** as the unconditional prior. Much of that climatological rate comes from years when a snowpack was already in place by mid-December. Starting from bare ground 10 days out lowers it materially. I found no published conditional rate, so that cut is judgement.

### Inside view

- **Bare ground (−18 pp).** December has been mild and dry: 0.25 in of precipitation month to date against a normal 0.48, and 2.0 in of snowfall. The Dec 11 and Dec 14–15 valley-snow events (advisories for 1–4 in) left only a trace by the evening of Dec 14 [1].
- **Near term (+5 pp).** The NWS forecast calls for rain and snow on Dec 18–20 with highs of 38–40 °F, which mostly does not accumulate. A colder push follows: a low near 19 on Sunday night, then a chance of snow on Dec 21 with a high near 24 [2][3]. Ensembles flag a significant mountain snow round for Dec 19–20 [2]. A 1–3 in valley snowfall on Dec 20–21, followed by valley inversions, is the main YES path.
- **Week 2 (−8 pp).** CPC's 8–14 day outlook (Dec 22–28) favours above-normal temperature and normal precipitation for western Montana, with downstream ridging over the Northern Rockies; this is a strong El Niño winter [4][5]. Ridging can also trap cold air in the valley and preserve existing snow, which is why this cut is modest.

Net: 58 − 18 + 5 − 8 ≈ **37%**. The IQR is wide because valley snow-level forecasts this far out are weak.

### Evidence

- CLI MSO, Dec 14 2026: snow depth T; snowfall MTD 2.0 in; high/low 35/26 °F (normal 31/18) [1].
- NWS point forecast, Dec 14 5:31 PM MST: Dec 15 rain and snow, under 0.5 in new; Dec 16–17 highs mid-30s; Dec 18–20 rain and snow, highs 38–39; Dec 21 chance of snow, high 24 [3].
- NWS AFD, Dec 14: cold fronts Dec 15 and 17; a significant mountain snow round next weekend, low confidence [2].
- CPC, Dec 14: 6–10 day W MT temperature near normal, precipitation above; 8–14 day temperature above, precipitation near normal [4].
- 4070weather lists Missoula at 73% (Dec 13) against a usual 62%. Its method is opaque and it likely predates the trace reading, so I give it little weight [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-15 | |
| Kalshi | no Missoula market | 2026-12-15 | 11-city Christmas *snowfall* markets only |
| Polymarket | no 2026 market found | 2026-12-15 | |
| 4070weather | 73% | 2026-12-13 | blended climatology plus forecast; opaque |

### What would change my mind

- Whether the Dec 20–21 cold push delivers ≥ 2 in to the valley floor. If it does and a valley inversion follows, YES becomes more likely than not.
- Conversely, a warm, wet Pacific system on Dec 23–24 (rain at the valley floor) would almost close YES.

### Sources

1. https://mesonet.agron.iastate.edu/wx/afos/p.php?pil=CLIMSO (accessed 2026-12-15)
2. https://forecast.weather.gov/product.php?site=MSO&issuedby=MSO&product=AFD (accessed 2026-12-15)
3. https://forecast.weather.gov/MapClick.php?lat=46.92&lon=-114.09&unit=0&lg=english&FcstType=text&TextType=1 (accessed 2026-12-15)
4. https://tgftp.ncep.noaa.gov/data/raw/fx/fxus06.kwbc.pmd.mrd.txt (accessed 2026-12-15)
5. https://rollingout.com/2026/12/13/white-christmas-2026-el-nino-snow/ (accessed 2026-12-15; search snippet)
6. https://4070weather.com/white-christmas (accessed 2026-12-15)
7. https://weathertally.com/white-christmas/ (accessed 2026-12-15; search snippet)
8. https://dailyinterlake.com/news/2025/dec/24/most-of-montana-misses-out-on-white-christmas/ (accessed 2026-12-15; search snippet)
9. https://mesonet.agron.iastate.edu/nws/cf6table.php?station=KMSO&year=2026 (accessed 2026-12-15; fetch failed)

**Question**: [Will at least 1 inch of snow be on the ground at Missoula Montana Airport on the morning of December 25, 2026?](https://www.metaculus.com/questions/47103/)
**Date**: 2026-12-15
**Forecast**: Median 37.0%, IQR [28.0%, 47.0%]
**Thesis**: Climatology gives Missoula ~56–63% for a white Christmas, but the ground was bare (trace) on Dec 14 after a mild, dry December, and CPC favours above-normal temperatures for Dec 22–28. The main path to YES is a cold Dec 20–21 snow event surviving under valley inversions; how much of that snow reaches the valley floor is the key unknown.

## Resolution — 2026-12-27

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 37.0% [28.0%, 47.0%]. Official spot peer score: -19.52.
