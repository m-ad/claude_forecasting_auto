# As of December 11, 2026, will NASA report that Voyager 1 is again transmitting science or engineering data?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46895/ |
| **Tournament** | minibench — one shot, window 2026-12-01T16:33:09Z -> 2026-12-01T19:33:09Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 10.0%, IQR [6.0%, 16.0%] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

The question resolves YES if, at 23:59 UTC on 11 December 2026, the **most recent** NASA reporting says Voyager 1 is again transmitting science and/or engineering data, meaning frame sync has been regained. Engineering data alone is enough. "NASA reporting" means the Voyager blog, JPL news releases, official @NASAVoyager accounts, or NASA/JPL officials quoted by credible media. It resolves NO if that latest reporting still describes a carrier with no data, a loss of contact, or garbled data. DSN Now is excluded.

The arithmetic: the outage began on 14 Nov. That is 17 days before today (1 Dec) and 27 days before the deadline, leaving 10 days. A command-and-response cycle takes about 48 hours, so about five cycles remain, and NASA would also need to publish the recovery inside the window. Today's status is NO: the newest blog post (18 Nov) and the newest JPL release (19 Nov) both describe carrier only.

### Outside view

These are the Voyager data-loss anomalies, with the time until data returned:

| Anomaly | Time to data |
|---|---|
| 2023 Voyager 1 FDS memory corruption (the same failure signature: carrier present, no usable frames) | ~158 days to engineering data |
| 2022 Voyager 1 AACS garbled telemetry | ~3 months |
| 2024 Voyager 1 X-band fault protection | contact ~3 days, full operations 38 days |
| 2023 Voyager 2 antenna mispointing | ~14 days |
| Oct 2026 Voyager 1 silence | 48 hours, self-resolved |

The quick recoveries were all lost-signal or pointing faults. The fault here is in the flight data subsystem (FDS, the onboard computer that formats data for transmission), and that class (n=2) took months. The question is conditional on the outage still running at day 17. For a fault that has outlasted the quick-transient mode, the chance of recovery between day 17 and day 27 looks like about 10–20%.

### Inside view

- **Against YES:**
  - NASA said on 18 Nov that diagnosing the cause "may take weeks or longer".
  - There has been no NASA update since 19 Nov.
  - On 1 Dec the press still reports no data.
  - Nothing suggests a diagnosis has been made. Commands go up only weekly.
  - Even a fix found late would need a NASA post before 11 Dec.
- **For YES:**
  - The team calls the anomaly "not unseen before" and is confident it can fix it.
  - The 2023 experience gives the team a playbook, including memory-readout tools.
  - A transient cause (an FDS reset, or a mode or flag error linked to the October fault-protection event) could clear with one simple command or on its own, as the October silence did.

Net: about 10%. That is a little below the ~15% prior, because no news in two weeks suggests no quick fix has been found.

### Evidence

- 18 Nov 2026: the Voyager blog says data stopped on 14 Nov, a carrier was received at Canberra, and the FDS is suspected. The cause is not determined, and diagnosis "may take weeks or longer" [1].
- 19 Nov 2026: JPL's one-light-day release; the distance was confirmed from the carrier signal and trajectory [2].
- 24 Nov 2026: a JPL spokesperson told CNN the issue was "still ongoing" (question background; CNN fetch blocked) [5].
- ~29 Nov–1 Dec 2026: the press still reports only an empty carrier. Dodd: "We listen to Voyager 1 every day and send commands to the spacecraft weekly" [4].
- Precedent: in 2023–24, engineering data returned on 20 Apr 2024 after the fault began in Nov 2023 [3].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi | none found | 2026-12-01 | |
| Manifold | no 2026 market found | 2026-12-01 | only resolved 2024 FDS markets |

### What would change my mind

- **Upward:** a NASA post saying the cause has been identified and commands are going up. With about five 48-hour cycles left, that would put this near 40–50%.
- **Downward:** a post saying the team needs a memory readout ("poke") or a code relocation like 2024's, which would mean months.

### Sources

1. https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day (accessed 2026-12-01)
2. https://www.jpl.nasa.gov/news/ (accessed 2026-12-01)
3. https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth (accessed 2026-12-01)
4. https://www.newsbeep.com/us/935367/ (accessed 2026-12-01)
5. https://www.cnn.com/2026/11/24/science/voyager-1-nasa-communication-breakdown-data-glitch (accessed 2026-12-01; fetch failed)
6. https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/ (accessed 2026-12-01)
7. https://www.npr.org/2023/08/02/1191341035/nasa-voyager-2-spacecraft-contact (accessed 2026-12-01)

**Question**: [As of December 11, 2026, will NASA report that Voyager 1 is again transmitting science or engineering data?](https://www.metaculus.com/questions/46895/)
**Date**: 2026-12-01
**Forecast**: Median 10.0%, IQR [6.0%, 16.0%]
**Thesis**: Voyager 1 has sent only a carrier since 14 Nov 2026. NASA's last update (18–19 Nov) gives no diagnosis and says it "may take weeks or longer", and the only comparable flight-data-subsystem fault (2023) took about 5 months to recover engineering data. A quick fix inside the remaining 10 days, about five command cycles, and its announcement are possible but unlikely; the forecast is most sensitive to whether a simple, transient cause has already been found.

## Resolution — 2026-12-13

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 10.0% [6.0%, 16.0%]. Official spot peer score: -47.87.
