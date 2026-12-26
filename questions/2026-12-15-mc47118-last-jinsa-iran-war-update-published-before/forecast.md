# Will the last JINSA Iran War Update published on or before 25 December 2026 report at least 800 Iranian missiles and drones launched since 7 July 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47118/ |
| **Tournament** | minibench — one shot, window 2026-12-15T14:36:53Z -> 2026-12-15T17:36:53Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 40.0%, IQR [30.0%, 50.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves YES if the most recent JINSA "Iran War Update" published on or before 25 Dec 2026 (as listed on jinsa.org) gives a headline figure of "At least N" with N ≥ 800 for Iranian missiles and drones launched since 7 July. The latest update, published 14 Dec (information as of 10:30 am ET, 14 Dec), reports **at least 762 (10 on December 13–14)** [1]. So the count needs **38 more**. Publication cadence: JINSA has published every 2–3 days, roughly Mon/Wed/Fri (2, 4, 7, 9, 11, 14 Dec) [2]. The likely remaining updates are 16, 18, 21 and 23 Dec, plus possibly 24 Dec. 25 Dec is a Friday and Christmas Day, so an update that day is unlikely. The resolving update most likely covers the period through about 23 Dec, which is **~9 days** from the 14 Dec reading (7 days if the last one comes on 21–22 Dec, 10 if on 24 Dec). The required pace is 38 / 9 ≈ **4.2 launches per day** (3.8/day over 10 days, 5.4/day over 7 days).

### Outside view

These are the series' own past increments [1][3][question background]:

| Period | Launches added | Days | Launches per day |
|---|---|---|---|
| 27 Jul → 2 Nov | 366 → 609 | 98 | ~2.5 |
| 2 Nov → 13 Nov | 609 → 624 | 11 | ~1.4 |
| 13 Nov → 30 Nov | 624 → 692 | 17 | ~4.0 (spike of +44 on 13–18 Nov) |
| 30 Nov → 14 Dec | 692 → 762 | 14 | ~5.0 |
| 2 Dec → 14 Dec | 709 → 762 | 12 | ~4.4 |

The base rate of a 9-day increment ≥ 38 is clearly below 50% over the whole series: the long-run average is about 2.5–3.6 per day. Over the last two weeks, though, it has been at or slightly above the required pace. The pace is very lumpy and changes between regimes: one stretch of about two months had almost no attacks on Gulf bases (PBS, 18 Nov [6]).

### Inside view

- The current regime is active. On 13–14 Dec Iran launched missiles and drones at Ali Al Salem air base in Kuwait in retaliation for a strike on the Hengam Island tower; that alone added 10 in about a day [1][4][5]. Tanker and mine incidents in Hormuz are continuing [7].
- The talk is escalatory. On 13 Dec Trump said the US "may go offensive and just finish it all up" [8]. A Trump–Eisenkot meeting at Mar-a-Lago is expected in the week of 21 Dec, with possible strikes discussed, though reports point to January [9]. A US or Israeli strike before about 22 Dec would bring a retaliatory salvo, which could put the count over 800 by itself. A meeting in the week of 21 Dec probably comes too late to matter.
- Diplomacy has stalled. The IRGC rejected the US offer of a 72-hour shipping pause in exchange for medicine [10], and Qatar and Pakistan are still relaying messages [11]. A ceasefire inside the window looks unlikely (≤ 10–15%).
- Model (`uv run python -c`, negative binomial): a 7/9/10-day window with probabilities 0.1/0.6/0.3, and a mixture of launch-rate regimes (1.3/3.5/5.5/12 per day with weights 0.3/0.4/0.2/0.1). It gives P(≥ 38) = 0.34, with a median increment of 25. The last two weeks were faster than the model's central regime and upward revisions do happen, so I shade the result up to **~40%**.

### Evidence

- JINSA 14 Dec update: at least 762 as of 14 Dec, 10:30 am ET [1].
- JINSA listing: last update 14 Dec, cadence of every 2–3 days [2].
- 27 Jul count of 366; the 12 Nov–4 Dec counts confirm the series in the question background [3].
- IRGC missile and drone strike on the Kuwait base on 14 Dec [4][5].
- Trump's "go offensive" remark and NDAA veto threat, 13 Dec [8]. Eisenkot meeting expected in the week of 21 Dec [9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | — |
| Polymarket "US x Iran effective ceasefire begins by Dec 31" (14-day pause in US strikes) | ~93% (snippet, date of snapshot unclear) | 2026-12-15 | Measures US strikes, not Iranian launches. Indirect evidence |
| Kalshi | no matching market | 2026-12-15 | Kalshi does not list strike markets |

### What would change my mind

- A US or Israeli strike on Iran before about 21 Dec, which would bring a retaliation salvo and push the probability to 75% or more.
- The 16 and 18 Dec updates adding fewer than 8 between them, which would cut it to 20% or less; adding 20 or more would raise it to over 60%.
- JINSA publishing on 24 Dec, or announcing a pause before Christmas, which moves the window by ±1–2 days.

### Sources

1. JINSA, Iran War Update: December 12–14, 2026 — https://jinsa.org/wp-content/uploads/2026/12/Iran-War-Update-12.14.26.pdf (accessed 2026-12-15)
2. JINSA homepage listing of updates — https://jinsa.org/ (accessed 2026-12-15)
3. JINSA, Iran War Update 27 July 2026 — https://jinsa.org/wp-content/uploads/2026/07/Iran-War-Update-7.27.26.pdf (accessed 2026-12-15; search snippet)
4. Tribune (PK), IRGC says it targeted US drone communication centre in Kuwait — https://tribune.com.pk/story/2645508/irans-irgc-says-it-targeted-us-drone-communication-centre-in-kuwait (accessed 2026-12-15; search snippet)
5. Bloomberg, Iran targets US center at Kuwait base — https://bloomberg.com/news/articles/2026-12-14/iran-targets-us-center-at-kuwait-base-for-aiding-oil-smuggling (accessed 2026-12-15; search snippet)
6. PBS, Iran widens Gulf attacks by targeting U.S. air base in Kuwait and sites in Bahrain — https://www.pbs.org/newshour/world/iran-widens-gulf-attacks-by-targeting-u-s-air-base-in-kuwait-and-sites-in-bahrain (accessed 2026-12-15; search snippet)
7. Gulf News, Middle East conflict live — https://gulfnews.com/world/gulf/middle-east-conflict-trump-threatens-fresh-iran-attacks-as-tanker-hit-off-oman-kuwait-intercepts-drones-1.500782639 (accessed 2026-12-15; search snippet)
8. Benzinga, 'Just finish it all up' — https://www.benzinga.com/news/politics/26/12/64107532/just-finish-it-all-up-trump-hints-at-renewed-us-offensive-against-iran-threatens-to-veto-war-powers-curbs (accessed 2026-12-15; search snippet)
9. KVOA/AP, Eisenkot expected to meet Trump at Mar-a-Lago — https://www.kvoa.com/news/national/israeli-prime-minister-eisenkot-expected-to-meet-with-trump-at-mar-a-lago-next-week/article_d6522364-fc4e-5efe-a628-d878da2008ff.html (accessed 2026-12-15; search snippet)
10. ANI, Iran rejects $300 million US humanitarian aid offer — https://www.aninews.in/news/world/us/iran-rejects-300-million-us-humanitarian-aid-offer-despite-growing-health-crisis20261212055747/ (accessed 2026-12-15; search snippet)
11. Polymarket, US x Iran effective ceasefire begins by — https://polymarket.com/event/us-x-iran-effective-ceasefire-begins-by-2-week-pause-20261108/us-x-iran-effective-ceasefire-by-december-31-20261108 (accessed 2026-12-15; search snippet)

**Question**: [Will the last JINSA Iran War Update published on or before 25 December 2026 report at least 800 Iranian missiles and drones launched since 7 July 2026?](https://www.metaculus.com/questions/47118/)
**Date**: 2026-12-15
**Forecast**: Median 40.0%, IQR [30.0%, 50.0%]
**Thesis**: JINSA's count stood at 762 on 14 Dec, so it needs 38 more by the last update before Christmas (likely 23 Dec, about 9 days). That takes about 4.2 launches a day, slightly below the last two weeks' 4.4–5 but well above the series' long-run 2.5–3.6. The pace is lumpy and shifts between regimes, so the outcome hinges on whether the current Kuwait-strike tempo holds or a US or Israeli strike triggers a retaliation salvo before about 22 Dec.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 40.0% [30.0%, 50.0%]. Official spot peer score: +27.75.
