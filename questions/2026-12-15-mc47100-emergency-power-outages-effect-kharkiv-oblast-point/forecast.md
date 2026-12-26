# Will emergency (аварійні) power outages be in effect in Kharkiv Oblast at any point on December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47100/ |
| **Tournament** | minibench — one shot, window 2026-12-15T01:23:37Z -> 2026-12-15T04:23:37Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-15 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 45.0%, IQR [35.0%, 55.0%] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

YES if, at any moment from 00:00 to 23:59 Kyiv time (UTC+2) on 25 December 2026, Ukrenergo (t.me/s/Ukrenergo) or Kharkivoblenergo (t.me/s/kharkivenergy) announces an emergency outage regime (аварійні відключення / графіки аварійних відключень / ГАВ) that names Kharkiv Oblast, Kharkiv city or a district of the oblast. If neither operator addresses it, credible media reporting such an announcement can be used. A regime that started earlier counts if it is reported as still in effect on the 25th. Hourly schedules (ГПВ) and local de-energisation (знеструмлення) caused by shelling do not count. The horizon is 10 days from today (15 Dec) to the target date, and one emergency announcement on that day is enough.

### Outside view

The reference class is the share of December 2026 days on which Kharkiv Oblast was under an announced emergency regime. The question text and our own fetches show one on 3, 4, 5, (~6), 7, 8, 9, 10 and 11 December, roughly 9 of the 14 days (~60%). Both operators' Telegram channels show no emergency regime on 12, 13, 14 or 15 December, only hourly schedules running 00–24. Last winter the regime also recurred in Kharkiv: on 24 December 2025 after explosions, and on 8, 12, 15 and 23 January 2026. Emergency regimes come in clusters, each typically set off by a strike that damages equipment or depresses voltage. A cluster lasts several days, followed by a few calm days.

### Inside view

- The regime ended about 11 December. A 10-day horizon is longer than the gaps typically seen between clusters, so the current calm says little about the 25th. It does pull the estimate below the 60% day frequency, because the grid is currently stable enough for hourly schedules alone.
- Factors for YES: Russia strikes the grid regularly, and Kharkiv is near the front line. Christmas has drawn strikes before (the Christmas-night attacks of 2024 and 2025 both hit Kharkiv). The grid is already degraded, and the regime can trigger on low voltage alone. A single announcement at any point in the day is enough.
- Factors for NO: holiday demand is low. An energy-truce push is under way (EU summit on 17–18 Dec), but nothing has been agreed. The resolver is an LLM and may fail to find a short or early-morning notice. Some Kharkiv outages are reported only as знеструмлення, which does not count.
- Net: about 45%, with wide uncertainty.

### Evidence

- 9–11 Dec 2026: Ukrenergo posts name Kharkiv Oblast under emergency outages; the last is 11 Dec at 08:19, "due to equipment damage" [1].
- Kharkivoblenergo posted five "ЗАСТОСОВАНО ГРАФІКИ АВАРІЙНИХ ВІДКЛЮЧЕНЬ" notices around 7–11 Dec. Its notices for 13, 14 and 15 Dec announce only ГПВ running 00–24 [2].
- 14 Dec: Ukrenergo reports Kharkiv consumers without power after attacks, with no emergency regime [1].
- 10–11 Dec: media report the regime was in place "until further notice" because of equipment damage and low voltage [3][4].
- 24–25 Dec 2025: Kharkivoblenergo imposed emergency outages after explosions on 24 Dec, and a Christmas-night strike de-energised consumers in Kharkiv Oblast [5][6].
- No energy truce is agreed; the EU is pressing for one at the 17–18 Dec summit [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket/Kalshi | no matching market | 2026-12-15 | an energy-ceasefire-by-31-Dec market exists; its reading could not be verified |

### What would change my mind

- A large Russian strike on the grid between 20 and 24 Dec, or a cold snap in the week before Christmas, would push this above 65%.
- An energy truce taking effect, or a week of calm before the 25th, would push it toward 25%.

### Sources

1. https://t.me/s/Ukrenergo (accessed 2026-12-15)
2. https://t.me/s/kharkivenergy (accessed 2026-12-15)
3. https://www.objectiv.tv/objectively/2026/12/11/na-harkovshhine-nachalis-avarijnye-otklyucheniya/ (accessed 2026-12-15)
4. https://glavred.net/energy/do-3-5-chergi-bez-svitla-cilodobovo-shcho-chekaye-na-ukrajinciv-10-grudnya-10819592.html (accessed 2026-12-15)
5. https://www.objectiv.tv/?p=493593 (accessed 2026-12-15; search snippet)
6. https://www.mev.gov.ua/sites/default/files/2025-12/situaciya-v-energosistemi-na-25-grudnya.pdf (accessed 2026-12-15; fetch failed)
7. https://www.eurointegration.com.ua/eng/news/2026/12/8/7251642/ (accessed 2026-12-15; search snippet)
8. https://www.ukrinform.net/rubric-economy/4193709-russian-attacks-leave-consumers-without-power-in-five-regions-ukrenergo.html (accessed 2026-12-15; cited in question)

**Question**: [Will emergency (аварійні) power outages be in effect in Kharkiv Oblast at any point on December 25, 2026?](https://www.metaculus.com/questions/47100/)
**Date**: 2026-12-15
**Forecast**: Median 45.0%, IQR [35.0%, 55.0%]
**Thesis**: Kharkiv Oblast was under an announced emergency regime on about 9 of the first 14 December days, in strike-driven clusters, but none on 12–15 Dec (Ukrenergo/Kharkivoblenergo Telegram). With 10 days to go, the outcome hinges on whether a new strike or a voltage drop around Christmas restarts the regime, set against low holiday demand and a strict operator-announcement standard.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 45.0% [35.0%, 55.0%]. Official spot peer score: +15.14.
