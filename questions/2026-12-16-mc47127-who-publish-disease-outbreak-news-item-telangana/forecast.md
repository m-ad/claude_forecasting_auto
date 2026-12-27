# Will WHO publish a Disease Outbreak News item on the Telangana Nipah outbreak before 27 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47127/ |
| **Tournament** | minibench — one shot, window 2026-12-16T20:11:45Z -> 2026-12-16T23:11:45Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-16 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 30.0%, IQR [20.0%, 40.0%] (v1, 2026-12-16) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-16

### What resolves YES

YES if, when checked at 23:59 UTC on 26 Dec 2026, the WHO DON index (who.int/emergencies/disease-outbreak-news) lists an item dated on or before 26 Dec 2026 whose title contains "Nipah" and whose text mentions Telangana, Jagtial or Karimnagar. A Kerala or Bangladesh Nipah item does not count. The timing arithmetic: initial cases were confirmed 2 Dec and officially announced 7 Dec. On 16 Dec (today) the DON API's newest items are DON635 (a GPHI annual report, 15 Dec), DON632 (Ebola DRC, 4 Dec) and DON631 (arboviruses, 3 Dec), and none is about Nipah. That puts us 14 days after confirmation and 9 days after the official announcement. The window still open is 17–26 Dec, i.e. 10 days, ending on 24 days after confirmation and including Christmas.

### Outside view

The reference class is Indian Nipah events in 2018–2026. WHO wrote DONs for 2018, 2019, 2021, 2023, 2025 (DON577, which bundled cases from several months) and twice in 2026 (DON593 and DON609). It wrote none for the two single-case Malappuram events in 2024. So roughly 7 of 9–10 events got a DON (~65–75%). The time from confirmation to DON varied:
- 2018: ~11 days
- 2023: DON490 on 3 Oct, ~19–21 days after confirmation
- West Bengal 2026: 4 days after notification
- Kerala 2026: DON609, ~14 days
- 2025: DON577, months later

Given that no DON has appeared by day 14, the cases that remain have lags of roughly 2–4 weeks or never. Only part of that range falls inside the next 10 days.

### Inside view

Points in favour of a DON: it is the first Nipah outbreak in a new state, and it is larger (6 confirmed cases, 5 deaths) than the single Kerala case that got DON609. It has also drawn international attention (an ECDC page, Hong Kong's CHP).

Points against:
- The outbreak looks contained. There have been no new cases since about 9 Dec, and the 13 Dec bulletin showed 75 samples negative. That makes it more likely WHO waits, or bundles the event into a later item.
- DON output slows over Christmas. In late Dec 2025 there was a single DON (MERS, 24 Dec) after 10 Dec.
- 14 days have already passed with nothing.

Starting from a ~65% chance that a DON is ever published, and conditioning on silence so far plus the holiday slowdown, I get ~30%.

### Evidence

- DON API, 16 Dec 2026: latest items are DON635 (15 Dec, GPHI report) and DON632 (4 Dec, Ebola). Nothing on Nipah or Telangana [1][2].
- Telangana: 6 confirmed, 5 deaths per the 9 Dec bulletin. No new cases on 10–13 Dec. 579 contacts under monitoring with a 21-day quarantine. The NJORT (central outbreak response team) says the situation is under control [4][5].
- ECDC event page, 10 Dec: risk to the EU/EEA is very low [3].
- Lags: DON490 came 3 Oct 2023 for cases from 12–15 Sep [6]. DON609 came about 2 weeks after confirmation [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-16 | |
| Polymarket / Kalshi | none found | 2026-12-16 | |
| Manifold | no market on this question | 2026-12-16 | only "WHO declares a Nipah pandemic before 2028" at 5% |

### What would change my mind

- New cases or spread outside Jagtial/Karimnagar would push this up.
- A WHO SEARO or WHO India statement on Telangana would suggest a DON is close.
- A confirmed holiday freeze, or a WHO answer bundled into another product (a WER item, a situation report), would push it down.

### Sources

1. https://www.who.int/api/news/diseaseoutbreaknews (accessed 2026-12-16)
2. https://www.who.int/emergencies/disease-outbreak-news (accessed 2026-12-16; fetch failed)
3. https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00042/2026-12-10 (accessed 2026-12-16)
4. https://telanganatoday.com/no-new-nipah-cases-in-telangana (accessed 2026-12-16)
5. https://thesouthfirst.com/telangana/telangana-reports-6-confirmed-nipah-cases-including-five-deaths-njort-says-situation-under-control/ (accessed 2026-12-16)
6. https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON490 (accessed 2026-12-16)
7. https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON609 (accessed 2026-12-16)
8. https://www.who.int/southeastasia/outbreaks-and-emergencies/disease-outbreak-news/item (accessed 2026-12-16)

**Question**: [Will WHO publish a Disease Outbreak News item on the Telangana Nipah outbreak before 27 December 2026?](https://www.metaculus.com/questions/47127/)
**Date**: 2026-12-16
**Forecast**: Median 30.0%, IQR [20.0%, 40.0%]
**Thesis**: WHO has written DONs for most Indian Nipah events, usually 4–21 days after confirmation. This outbreak is 14 days past confirmation with no DON (DON API checked 16 Dec), it looks contained, and the window left is 10 days over Christmas, when DON output slows. The forecast is most sensitive to whether WHO is already drafting an item, the way it did for DON609 on a ~2-week lag.

## Resolution — 2026-12-27

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 30.0% [20.0%, 40.0%]. Official spot peer score: -68.62.
