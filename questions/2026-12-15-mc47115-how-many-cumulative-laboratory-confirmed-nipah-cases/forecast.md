# How many cumulative laboratory-confirmed Nipah cases will Telangana have reported as of December 26, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47115/ |
| **Tournament** | minibench — one shot, window 2026-12-15T11:26:54Z -> 2026-12-15T14:26:54Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 7.3, IQR [6.89, 8.19] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves to the cumulative count of laboratory-confirmed Nipah cases in Telangana in the latest Director of Public Health and Family Welfare bulletin on or before 26 Dec 2026, 23:59 IST, as reported by credible media. The count only goes down if the state revises it. Each integer 6–12 is its own bin, and both ends are open. The question text gives 6 as of 11 Dec, but that figure is already stale: the **12 Dec bulletin added a seventh case**, a woman in institutional quarantine in Karimnagar since 8 Dec (307 tested, 7 positive). The 13 Dec bulletin had no new cases (382 tested, 375 negative, 7 positive) [1][2][3]. So the floor is effectively **7**. The window is 11 more days of bulletins, from 15 to 26 Dec. That is roughly one incubation period (4–14 days) after the last known exposures, around 8–12 Dec.

### Outside view

The reference class is Indian Nipah clusters. Kozhikode 2023 had 6 confirmed cases within 4 days and none after, with 1,288 contacts traced [4]. Kozhikode 2018 had 18 cases over about 4 weeks. Siliguri 2001 had 66 cases through hospital-based spread over about a month [5]. Most Kerala spillovers since 2019 have stopped at 1–2 cases. Once contacts are quarantined, the typical cluster adds 0–2 cases after its first week. A large hospital-driven outbreak like Siliguri is the rare tail.

### Inside view

- The 7th case was a contact already in quarantine (since 8 Dec). This shows person-to-person transmission, likely tied to the nurse cluster. It also shows the quarantine net works: her contacts were already isolated [2].
- 13 Dec had no new cases and 75 negatives. The NJORT (National Joint Outbreak Response Team) review called the situation under control. About 580 people were in home quarantine or hospital isolation as of 12 Dec [1][3].
- The one patient still under treatment is critical. A death would not change the case count.
- Remaining risk: further cases among already-quarantined contacts of the 7 cases (exposures up to about 12 Dec fall inside the window), plus possible new spillover if toddy tapping resumes before 26 Dec. The second is minor given the bat-to-toddy lag.

I put P(stays at 7) ≈ 62%, P(8) ≈ 18%, P(9) ≈ 9%, P(10) ≈ 5%, P(11–12) ≈ 4%, P(>12) ≈ 2%, P(≤6, via revision) ≈ 0.5%.

### Evidence

- 12 Dec bulletin: 98 tested, 1 positive, so the total is 7. 299 people in home quarantine, 280 in hospital isolation [1][2].
- 13 Dec bulletin: 75 tested, all negative; 382 tested cumulatively; 7 positive [3].
- I found no report dated 14–15 Dec of an 8th case or a pending suspect (searches on 15 Dec).
- Toddy restrictions are still in force in Jagtial and Karimnagar. Ministers say sales will resume soon [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-15 | |

### What would change my mind

- A positive result among the roughly 580 quarantined or isolated contacts in the next few days, especially a healthcare worker. That would signal a hospital chain and fatten the 9+ tail.
- A run of all-negative bulletins through 20 Dec would push P(7) above 80%.

### Sources

1. https://thesouthfirst.com/telangana/telangana-reports-seventh-nipah-case-as-woman-in-quarantine-tests-positive/ (accessed 2026-12-15)
2. https://www.siasat.com/telangana-reports-one-new-nipah-case-tally-rises-to-seven-3599328/ (accessed 2026-12-15)
3. https://www.siasat.com/no-fresh-nipah-cases-telangana-health-minister-visits-jagtial-3600410/ (accessed 2026-12-15)
4. https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON490 (accessed 2026-12-15)
5. https://wwwnc.cdc.gov/eid/article/12/2/05-1247 (accessed 2026-12-15)
6. https://www.deccanchronicle.com/amp/southern-states/telangana/cooperate-with-temporary-nipah-restrictions-toddy-sales-to-resume-soon-health-minister-2013639 (accessed 2026-12-15)
7. https://thesouthfirst.com/telangana/telangana-reports-6-confirmed-nipah-cases-including-five-deaths-njort-says-situation-under-control/ (accessed 2026-12-15)

**Question**: [How many cumulative laboratory-confirmed Nipah cases will Telangana have reported as of December 26, 2026?](https://www.metaculus.com/questions/47115/)
**Date**: 2026-12-15
**Forecast**: Median 7.3 cases, IQR [6.89, 8.19] (≈62% on exactly 7)
**Thesis**: The 12 Dec state bulletin already raised the count to 7, a quarantined Karimnagar contact, and 13 Dec brought no new cases. Indian Nipah clusters usually stop within one incubation period once contacts are isolated, so 7 is the modal outcome. The tail for 8+ rests on about 580 quarantined contacts still inside the incubation window, since person-to-person spread has already happened once.

## Resolution — 2026-12-26

Resolved **7.0** (synced from the Metaculus API). The bot's forecast was 7.3 [6.89, 8.19]. Official spot peer score: +14.38.
