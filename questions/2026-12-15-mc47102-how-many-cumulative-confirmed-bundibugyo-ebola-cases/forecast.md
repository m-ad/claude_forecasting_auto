# How many cumulative confirmed Bundibugyo Ebola cases will the DRC's INSP bulletin for 23 December 2026 report?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47102/ |
| **Tournament** | minibench — one shot, window 2026-12-15T01:48:47Z -> 2026-12-15T04:48:47Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 13905, IQR [13850, 13960] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves to the national DRC cumulative **confirmed** Bundibugyo case count in the ebola-tracker.org summary of the INSP bulletin whose "situation as of" date is 23 Dec 2026. If that summary is not up by 25 Dec 23:59 UTC, the latest earlier summary is used. The latest published bulletin is No. 212 (situation as of 12 Dec 2026), at **13,210** [1]. The target is No. 223, **11 daily bulletins ahead**. At 60–66 cases a day that adds 660–726, giving 13,870–13,936. If the fallback is triggered (no 23 Dec summary within two days, which is plausible over Christmas), the result is roughly one day's worth (about 60 cases) lower. The question's own scale runs from 13,600 to 14,800 and is open at both ends.

### Outside view

The reference class is this outbreak's own plateau. Cumulative increments over 11 days, taken from the tracker table [1]:

| Window | Increase |
|---|---|
| 18–29 Oct | 799 |
| 29 Oct–9 Nov | 691 |
| 9–20 Nov | 720 |
| 20 Nov–1 Dec | 722 |
| 1–12 Dec | 726 |

These run from 690 to 800, with a median of about 720. In the 2019 Kivu outbreak, daily counts also fluctuated a lot during plateaus while the weekly averages held steady [6]. Added to the last value of 13,210, the raw reference is about 13,930.

### Inside view

- **Pace is slightly softer.** The last three days added 52, 53 and 68. The 7-day pace is 64.6 a day, against 65.2 over 30 days. Africa CDC describes a plateau, at about 59 a day in early December [3]. Taking 62–63 a day gives a median of about 13,905.
- **Upside risk.** WHO warned on 8–9 Dec that insecurity could drive a surge. Nord-Kivu now accounts for more than half of new cases, and infections in Mabalako have doubled [4][5]. That fattens the upper tail.
- **Downside risks.** The fallback rule (a missing or late bulletin over Christmas), occasional gaps in the bulletin series (Nos. 142 and 172 are absent from the tracker), and blocked sample transport around Bunia all fatten the lower tail.
- **Width.** The 11-day sums had a spread of about ±50 around 720, ignoring the 799 outlier. Over the 11-day horizon I add uncertainty about the trend itself.

Resulting percentiles: p5 13,750, p10 13,790, p25 13,850, p50 13,905, p75 13,960, p90 14,020, p95 14,065.

### Evidence

- 12 Dec bulletin No. 212: 13,210 confirmed cases and 6,598 deaths. Bulletin 211: 13,158. Bulletin 210: 13,105 [1].
- Press reports on 11 Dec still cited 13,037 (as of 9 Dec) [2].
- ECDC on 10 Dec: 12,956 confirmed cases as of 8 Dec. Ituri 8,491, Nord-Kivu 3,716 [7].
- WHO, 8–9 Dec: fighting is expected to push cases up, and a truce was requested [4][5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Manifold (DRC cases by 31 Dec, buckets) | ~20% each | 2026-12-15 | apparently unpriced; ignored |
| Kalshi / Polymarket | no count market found | 2026-12-15 | |

### What would change my mind

- A sustained jump to 80 or more cases a day in the 13–16 Dec bulletins, for example from Nord-Kivu insecurity or a dump of delayed lab results, would move the median toward 14,050.
- Two or more bulletins missing around 23–25 Dec would shift resolution to an earlier date and lower the number by 60–120.

### Sources

1. ebola-tracker.org bulletin summaries (INSP SitReps), https://ebola-tracker.org/en/letter (accessed 2026-12-15)
2. Al Jazeera, "DR Congo Ebola cases top 13,000 as insecurity plagues affected areas", https://www.aljazeera.com/news/2026/12/11/dr-congo-ebola-cases-top-13000-as-insecurity-plagues-affected-areas (accessed 2026-12-15)
3. Contagion Live, "Ebola outbreak nears 12,700 cases", https://www.contagionlive.com/view/ebola-outbreak-nears-12-700-cases-as-drc-confirmed-deaths-reach-6289 (accessed 2026-12-15)
4. Al Jazeera, "Ebola outbreak set to worsen in DRC amid ongoing clashes, WHO warns", https://aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns (accessed 2026-12-15)
5. Benin Web TV, "Ebola in DRC: New infections double in Mabalako following violence", https://beninwebtv.bj/en/ebola-in-drc-new-infections-double-in-mabalako-following-violence/ (accessed 2026-12-15)
6. WHO Disease Outbreak News, Ebola DRC 2019 (DON323), https://www.who.int/emergencies/disease-outbreak-news/item/2019-DON323 (accessed 2026-12-15)
7. ECDC update, 10 Dec 2026, https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-10 (accessed 2026-12-15)

**Question**: [How many cumulative confirmed Bundibugyo Ebola cases will the DRC's INSP bulletin for 23 December 2026 report?](https://www.metaculus.com/questions/47102/)
**Date**: 2026-12-15
**Forecast**: Median 13905 cases, IQR [13850 cases, 13960 cases]
**Thesis**: The 12 Dec INSP bulletin reports 13,210 confirmed cases, and the outbreak has added a steady 690–800 cases per 11 days since October [1]. A slightly softer recent pace (about 62/day) puts the 23 Dec figure near 13,905. The forecast is most sensitive to whether Nord-Kivu's insecurity-driven rise [4][5] lifts the national daily count above about 70.

## Resolution — 2026-12-26

Resolved **13875.0** (synced from the Metaculus API). The bot's forecast was 13905 [13850, 13960]. Official spot peer score: +41.57.
