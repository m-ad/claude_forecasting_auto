# Will an M4.0 or larger earthquake occur within 175 km of the 30 November 2026 M7.4 Aleutian epicenter between 2026-12-24 00:00 UTC and 2026-12-25 12:00 UTC?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47084/ |
| **Tournament** | minibench — one shot, window 2026-12-14T11:25:48Z -> 2026-12-14T14:25:48Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 54.0%, IQR [45.0%, 63.0%] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

YES if USGS ComCat (FDSN query, `minmagnitude=4.0`, `maxradiuskm=175` around 51.769°N 177.149°E, `eventtype=earthquake`) lists ≥ 1 event with origin time in [2026-12-24 00:00, 2026-12-25 12:00) UTC, checked no earlier than 25 Dec 18:00 UTC. That is a 36-hour window. Mainshock was 2026-11-30 03:07:41 UTC, so the window covers 24.87 to 26.37 days after it. Today the sequence is 14.4 days old. Catalogued magnitude must be ≥ 4.0 (an M3.9 does not count), and a later magnitude revision across 4.0 can flip the result.

### Outside view

There are two components. (a) **Background:** before the sequence, the same 175-km circle had 46 M4+ events between Jan 2025 and Feb 2026 (≈0.11/day). Between Sep and Nov 2026 it had 12 in 89 days (≈0.135/day). That gives ≈0.2 expected events in 36 h, or P ≈ 18% on its own. The question's background claim ("well under 1%") understates this by an order of magnitude, because the circle is 175 km, not 100 km, and the region was already active. (b) **Aftershocks:** the USGS operational aftershock forecast (OAF), issued 2026-12-14 about 04:00 UTC, uses a sequence-specific Reasenberg-Jones model (a = −2.25, b = 1.0, p = 1.11, c = 0.018). Integrating it over days 24.87–26.37 gives ≈0.58 expected M4+ (rate ≈14.1·t^−1.11 per day). Combined with the background that is λ ≈ 0.78, so Poisson P ≈ 54%.

### Inside view

- Observed M4+ daily counts are Dec 3–8: 2, 4, 3, 3, 5, 3. Dec 9–13: 2, 1, 3, 0, 1. The OAF fit predicts ≈4.5 M4+ for Dec 9–13 and 7 were observed, so the late tail runs slightly hot. Part of that is the M5.4 on 13 Dec at 19:45 UTC, which brings its own small aftershock sequence.
- An empirical extrapolation from the Dec 9–13 rate (≈1.4/day at t≈12 d) with p between 1.1 and 1.35 gives 0.45–0.6 aftershocks/day at t≈25.6 d. That is 0.7–0.9 in the window, or λ ≈ 0.9–1.1 with background (P 60–67%).
- Blending this with the OAF gives λ ≈ 0.85, so Poisson P ≈ 57%. Aftershocks cluster, which makes zero-count windows more likely than Poisson predicts, so I take off ≈3 pp: **54%**.
- The IQR reflects uncertainty in the decay exponent: p = 1.35 with a quiet tail gives ≈45%, and a fresh M5+ before the window would push it to ≈65%+.

### Evidence

- 46 M4+ events in the circle from 1 to 13 Dec, latest M5.4 on 2026-12-13 19:45 UTC at 51.74°N 176.66°E; no M4+ on Dec 12 [1].
- 78 M4+ events on 30 Nov [1].
- OAF (2026-12-14): next-day M4+ 52% (median 1), next-week 97% (median 4), next-month median 11, 123 M4+ observed so far [2].
- Background rates: 2025 to Feb 2026, 46 events in about 13.9 months; Sep–Nov 2026, 12 in 89 days [3][4].
- The AEC expects aftershocks to continue for months with gradual decline [5]. The typical Alaskan Omori p is ≈1.1 [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| USGS OAF (model) | ≈44% aftershock-only for the window (my integration of its parameters) | 2026-12-14 | its own 1-day M4+ probability for 14–15 Dec is 52% |
| Polymarket/Kalshi/Manifold | none found | 2026-12-14 | |

### What would change my mind

- Whether another M5+ occurs between now and 24 Dec. One would restart local activity and push the forecast toward 65–70%. A run of quiet days through 20 Dec would point to faster decay (≈40%).
- Magnitude revisions near 4.0. Many events in this sequence are catalogued at exactly 4.0–4.2, so the threshold sits in the bulk of the distribution.

### Sources

1. USGS FDSN event query, M4+ within 175 km, 2026-11-30 to 2026-12-14: https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2026-12-01T00:00:00&endtime=2026-12-14T12:00:00&minmagnitude=4.0&latitude=51.769&longitude=177.149&maxradiuskm=175&eventtype=earthquake&orderby=time (accessed 2026-12-14)
2. USGS operational aftershock forecast for us6000uee5: https://earthquake.usgs.gov/product/oaf/us6000uee5/us/1797218266053/forecast.json (accessed 2026-12-14)
3. USGS FDSN query, M4+ within 175 km, 2025-01-01 to 2026-02-28: https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2025-01-01T00:00:00&endtime=2026-02-28T00:00:00&minmagnitude=4.0&latitude=51.769&longitude=177.149&maxradiuskm=175&eventtype=earthquake&orderby=time (accessed 2026-12-14)
4. USGS FDSN query, M4+ within 175 km, 2026-09-01 to 2026-11-29: https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2026-09-01T00:00:00&endtime=2026-11-29T00:00:00&minmagnitude=4.0&latitude=51.769&longitude=177.149&maxradiuskm=175&eventtype=earthquake&orderby=time (accessed 2026-12-14)
5. Alaska Public Media, tsunami alert canceled after M7.4: https://alaskapublic.org/news/public-safety/2026-11-30/tsunami-alert-canceled-for-western-aleutians-after-m7-4-earthquake (accessed 2026-12-14)
6. USGS OAF background (Reasenberg-Jones model): https://earthquake.usgs.gov/data/products/oaf/background.php (accessed 2026-12-14)
7. Alaska Earthquake Center, Buldir sequence: https://earthquake.alaska.edu/mysterious-earthquake-sequence-near-buldir-island (accessed 2026-12-14)

**Question**: [Will an M4.0 or larger earthquake occur within 175 km of the 30 November 2026 M7.4 Aleutian epicenter between 2026-12-24 00:00 UTC and 2026-12-25 12:00 UTC?](https://www.metaculus.com/questions/47084/)
**Date**: 2026-12-14
**Forecast**: Median 54.0%, IQR [45.0%, 63.0%]
**Thesis**: The USGS aftershock forecast's Reasenberg-Jones fit (p=1.11) gives ~0.6 expected M4+ aftershocks in the 36-h window on days 25-26. A non-trivial background (~0.13 M4+/day in this 175-km circle) and a recent tail running slightly above the model (M5.4 on 13 Dec) put the total near 0.85. The outcome hinges on the decay rate and on whether another M5+ re-energises the sequence before 24 Dec.

## Resolution — 2026-12-26

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 54.0% [45.0%, 63.0%]. Official spot peer score: +23.71.
