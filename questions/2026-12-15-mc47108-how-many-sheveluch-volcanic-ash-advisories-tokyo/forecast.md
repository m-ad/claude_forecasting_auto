# How many Sheveluch volcanic ash advisories will Tokyo VAAC itself issue between 00:00 UTC on 24 December and 23:59 UTC on 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47108/ |
| **Tournament** | minibench — one shot, window 2026-12-15T05:56:13Z -> 2026-12-15T08:56:13Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 2.4, IQR [0.3, 4.8] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The answer is the number of entries on the Tokyo VAAC list (https://www.data.jma.go.jp/vaac/data/vaac_list.html) where Volcano = SHEVELUCH, the Date Time falls in [24 Dec 00:00Z, 26 Dec 00:00Z), and the text reads "VAAC: TOKYO". That is 48 hours, two UTC days. Anchorage relays (`_AN_` files, VAAC: ANCHORAGE) do not count. Amended advisories with new numbers count. The range is 0–20, with an open upper bound. The forecast date is 15 Dec, so the window starts 9–11 days out.

### Outside view

The resolution list gives these counts of Tokyo-originated Sheveluch advisories per UTC day for 1–14 December 2026 [1]: 2, 0, 0, 6, 0, 4, 2, 4, 0, 3, 0, 4, 1, 3. That is 33 advisories in 14 days, about 2.4 a day. Zero-advisory days were 5 of 14. The seven non-overlapping two-day windows held 2, 6, 4, 6, 3, 4 and 4 advisories, so none was zero. November was much quieter [3]: Tokyo advisories clustered on about 7 days, many two-day windows had zero, and the whole Tokyo all-volcano sequence ran only 365→380 over the month. Aug–Sep 2026 included a lull of about a month [4]. The year-average Tokyo all-volcano rate is about 1.2 a day, mostly Sheveluch. The reference class is two-day Sheveluch windows in 2026. They range from about 0 in lull months to about 4.7 in the current phase.

### Inside view

The current phase has been explosive since 4 Dec, with repeated plumes to 9–11 km [2][5]. The last advisory, 2026/415 (14 Dec 11:50Z), reads "VA not identifiable … NO FURTHER ADVISORIES" [1]. Tokyo issues a fresh advisory only for new ash, and the window is 9–11 days away. The main uncertainty is regime: (a) the December phase continues, giving a two-day count of about Poisson-plus-clustering with mean around 4; (b) a lull like November's or Aug–Sep's, with mean below 1 and frequent zeros. I weight (a) at about 55% and (b) at about 45%, which gives P(0) ≈ 30% and a median around 2–3. Counts are clumpy: one explosion yields 3–6 advisories (initial, 6-hourly follow-ups, a final), so the right tail is heavy.

| Count | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | ≥9 |
|---|---|---|---|---|---|---|---|---|---|---|
| P | 30% | 10% | 11% | 11% | 10% | 8% | 6% | 4% | 3% | 7% |

### Evidence

- On the Tokyo VAAC list, 1–14 Dec, there were 33 Tokyo Sheveluch advisories; the latest is 2026/415 (14 Dec 11:50Z), which says no further advisories (accessed 2026-12-15) [1].
- There were explosions on 4 Dec (about 10 km, aviation code red), 8 Dec and 10 Dec (9.1 km). The 12 Dec advisories show a possible eruption at 09:30Z with ash at FL280 [2][5].
- November 2026 Tokyo advisories were sparse and clustered [3]. A pause of about a month occurred around September 2026 [4].
- KVERT kept the aviation colour code at orange; I found no downgrade [2].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-15 | only global VEI markets |

### What would change my mind

The forecast is most sensitive to whether the December explosive phase is still producing fresh ash plumes around 20–23 Dec. If it is, the median moves to about 4. A KVERT downgrade to yellow, or a week of no Tokyo advisories, would push P(0) above 50%.

### Sources

1. Tokyo VAAC, Volcanic Ash Advisories list, https://www.data.jma.go.jp/vaac/data/vaac_list.html (accessed 2026-12-15); advisory 2026/415 text, https://www.data.jma.go.jp/vaac/data/TextData/2026/20261214_30027000_0415_Text.html (accessed 2026-12-15)
2. NatureWorldNews, Shiveluch erupts sending ash about 10 km high, https://www.natureworldnews.com/articles/74247/20261204/kamchatkas-shiveluch-volcano-erupts-sending-ash-about-10-kilometres-high-triggering-red.htm (accessed 2026-12-15; search snippet)
3. Tokyo VAAC advisory 2026/380, https://www.data.jma.go.jp/vaac/data/TextData/2026/20261119_30027000_0380_Text.html (accessed 2026-12-15; search snippet)
4. vulkane.net, "Vulkan Shiveluch eruptiert nach einmonatiger Pause", https://www.vulkane.net/blogmobil/?p=890581 (accessed 2026-12-15; search snippet)
5. vulkane.net, "Shiveluch eruptiert Aschewolke bis auf 9,1 km Höhe", https://www.vulkane.net/blogmobil/shiveluch-eruptiert-aschewolke-bis-auf-91-km-hoehe/ (accessed 2026-12-15; search snippet)
6. Tokyo VAAC advisory 2026/408, https://www.data.jma.go.jp/vaac/data/TextData/2026/20261212_30027000_0408_Text.html (accessed 2026-12-15; search snippet)

**Question**: [How many Sheveluch volcanic ash advisories will Tokyo VAAC itself issue between 00:00 UTC on 24 December and 23:59 UTC on 25 December 2026?](https://www.metaculus.com/questions/47108/)
**Date**: 2026-12-15
**Forecast**: Median 2.4 advisories, IQR [0.3, 4.8]
**Thesis**: In the active December phase, Tokyo issued about 2.4 Sheveluch advisories a day (33 in 1–14 Dec), so a two-day window would hold about 4–5. But November's sparse rate, and a month-long lull earlier in 2026, show the phase can end within the 9–11 days before the window. The mixture gives P(0) ≈ 30% and a heavy right tail. The forecast is most sensitive to whether explosions continue into the week of 20 Dec.

## Resolution — 2026-12-27

Resolved **5.0** (synced from the Metaculus API). The bot's forecast was 2.4 [0.3, 4.8]. Official spot peer score: +8.23.
