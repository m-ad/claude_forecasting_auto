# How many UKMTO 'Attack' alerts will be recorded with incident dates of 24 or 25 December 2026 in the UKMTO Voluntary Reporting Area?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47112/ |
| **Tournament** | minibench — one shot, window 2026-12-15T10:09:18Z -> 2026-12-15T13:09:18Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 1.31, IQR [0.39, 2.58] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The count of distinct UKMTO alert reference numbers on the Maritime Security Alerts dashboard (Reporting Area "UKMTO VRA") with category "Attack" and an **incident** date of 24 or 25 December 2026, published by 23:59 UTC on 26 December. That is a 48-hour window. Other categories (Suspicious Activity, Advisory, Attempted Boarding) don't count. An attack on the 23rd or 26th doesn't count either, even if the alert comes out inside the window. A late report of a 24/25 Dec incident counts only if it is published by 26 Dec. Arithmetic: the question states 26 Attack alerts in the 30 days to 10 Dec, which is 0.87/day, or 1.73 expected in 48 h at that rate. Reference numbers ran from 229-26 (2 Dec) to 242-26 (13/14 Dec): about 14 alerts in 12 days, most of them Attacks. The scale is 0–8 with an open upper bound.

### Outside view

Reference class: UKMTO VRA Attack alerts per 48 h during the current phase of the Iran war (Nov–Dec 2026). The rate is about 0.8–0.9/day. Attacks are strongly clustered: five anchored tankers were struck on 4–6 Dec, yet JMIC recorded only 2 attacks in the 72 h to 13 Dec. A Poisson model with mean 1.7 would give P(0) = 18%. Overdispersion (a negative binomial with k ≈ 2.5) raises that to about 28%. Fewer than three directly comparable "predictor vs outcome" cases exist, so I kept the tails wide.

### Inside view

- Tempo since 13 Dec is high: 242-26 (13 Dec), 241-26 (14 Dec, Limah), the Qatari LNG carrier Al Kharsaah (14 Dec), and another Hormuz strike on 15 Dec. I set the 2-day mean at about 1.8.
- No ceasefire is in force. The US proposal for a 72-hour halt on ship attacks was rejected by the IRGC, and markets give <1% to Hormuz reopening by 31 Dec. I gave about 8% weight to a lull or pause regime (mean ≈ 0.3). Christmas has no evident bearing on IRGC operations.
- The Houthis have not attacked a ship since August, but they are escalating against Saudi ports (Jeddah threats). That is a small right-tail add. Gulf of Aden piracy adds about 0.1–0.2 per 2 days (two skiff attacks on 8–11 Dec).
- Resulting mixture PMF: 0: 28%, 1: 27%, 2: 19%, 3: 12%, 4: 6%, 5: 3.5%, 6: 2%, 7: 1%, 8+: 1.5%.

### Evidence

- UKMTO warnings 229-26 to 242-26, 2–14 Dec: tanker strikes in Hormuz/Gulf of Oman on 2, 4, 5, 6, 7, 11, 13 and 14 Dec, plus Gulf of Aden skiff attacks on 8 and 11 Dec [1][2][3].
- JMIC Update 122 (13 Dec): threat level SEVERE; four Hormuz tanker strikes 1–11 Dec; 2 attacks in the 72 h to 13 Dec; no Red Sea attack since 24 Aug [2].
- Cyprus Mail, 14 Dec: the fifth tanker strike in Hormuz this month; 219 confirmed incidents since 1 Mar [4]. Bloomberg, 15 Dec: Qatari LNG tanker damaged [5].
- Talks are stalled, and Iran rejected the US 72-h halt proposal (reported 8–14 Dec) [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-15 | |
| Polymarket: Hormuz reopens by 31 Dec | <1% | ~2026-12-10 | via straits.live; supports no lull |
| Polymarket: US ends blockade by 31 Dec | ~6% | 2026-12-12 | |
| Direct market on alert count | none found | 2026-12-15 | |

### What would change my mind

- A US–Iran ship-attack halt or ceasefire agreed before 24 Dec. That would put most of the mass on 0.
- A resumed Houthi anti-ship campaign against Saudi-linked shipping. That would shift the distribution up by 1–2.

### Sources

1. https://www.ukmto.org/-/media/ukmto/products/20261214-ukmto_warning_241-26.pdf (accessed 2026-12-15; via search snippet)
2. https://www.ukmto.org/-/media/ukmto/products/update-122-jmic-advisory-13-dec.pdf (accessed 2026-12-15)
3. https://x.com/UK_MTO/status/2132426852816048389 (accessed 2026-12-15; UKMTO 242-26, via search snippet)
4. https://cyprus-mail.com/2026/12/14/fresh-tanker-attack-in-hormuz-puts-shipping-companies-on-alert (accessed 2026-12-15)
5. https://www.bloomberg.com/news/articles/2026-12-15/qatari-lng-tanker-damaged-after-attack-in-strait-hormuz (accessed 2026-12-15; via search snippet)
6. https://en.wikipedia.org/wiki/2026_Iran_war_ceasefire (accessed 2026-12-15)
7. https://straits.live/when-will-the-strait-of-hormuz-reopen (accessed 2026-12-15; via search snippet)
8. https://moderndiplomacy.eu/2026/12/15/the-houthis-have-reopened-the-red-sea-for-everyone-except-saudi-arabia/ (accessed 2026-12-15; via search snippet)
9. https://www.ukmto.org/recent-incidents (accessed 2026-12-15; fetch failed)

**Question**: [How many UKMTO 'Attack' alerts will be recorded with incident dates of 24 or 25 December 2026 in the UKMTO Voluntary Reporting Area?](https://www.metaculus.com/questions/47112/)
**Date**: 2026-12-15
**Forecast**: Median 1.31 alerts, IQR [0.39, 2.58]
**Thesis**: Iran's campaign against tankers produces about 0.8–0.9 UKMTO Attack alerts per day (JMIC Update 122, UKMTO 229–242-26), and the pace was high on 13–15 Dec with no ceasefire in sight. That gives about 1.8 expected alerts in the 48-hour window, but clustering leaves roughly a 28% chance of zero. The forecast is most sensitive to whether a ship-attack halt is agreed before 24 Dec.

## Resolution — 2026-12-27

Resolved **4.0** (synced from the Metaculus API). The bot's forecast was 1.31 [0.39, 2.58]. Official spot peer score: -5.33.
