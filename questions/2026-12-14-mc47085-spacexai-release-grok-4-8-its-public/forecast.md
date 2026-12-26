# Will SpaceXAI release Grok 4.8 to its public API before December 26, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47085/ |
| **Tournament** | minibench — one shot, window 2026-12-14T11:55:19Z -> 2026-12-14T14:55:19Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 23.0%, IQR [16.0%, 31.0%] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

YES only if a model named Grok 4.8 (any variant, e.g. `grok-4.8`, `grok-4.8-fast`, beta or preview labels included) can be called by any ordinary SpaceXAI API account **before 00:00 UTC on 26 Dec 2026**, as shown on docs.x.ai (now redirecting to docs.grok.com) /developers/models or in a release-notes entry dated 25 Dec or earlier. App-only, Grok Bot-only, subscription-only, waitlist or enterprise-only access → NO. Window arithmetic: today is 14 Dec, which leaves **~11.5 days** (14 Dec 12:00 UTC → 26 Dec 00:00 UTC), including the Christmas holiday. Status today (fetched 2026-12-14): the models page lists grok-4.7 as the newest text model and has no grok-4.8. The release notes' newest entries are from November (grok-build-0.1 end of life on 19 Nov), and the last model launch there is Grok 4.7 in September. So a model launch **and** same-window API availability are both needed.

### Outside view

- **Musk timelines slip.** On 10 Nov, "this week". On 17 Nov, "a week or two of polish". On 19 Nov, "several variants in beta, not decided". On 4 Dec, a teaser that people read as 9 Dec. All four passed. Grok 4.7 also missed early-September targets before shipping on 21 Sep. Base rate: once a Musk "week or two" has lapsed, the chance of shipping in any given ~12-day window is about 25–35%.
- **API timing given a release.** Grok 4.5 and 4.7 reached the API on launch day [6]. Grok 4.7 Fast never reached the public API, and Musk said 4.8 would go to Grok Bot users first. P(API before 26 Dec | public release in the window) ≈ 0.65–0.75.
- Prior: ≈ 0.30 × 0.7 ≈ **21%**.

### Inside view

- The release-date markets (thin, below) put a public release of any kind (app counts) by 22–25 Dec at about 37–54%. That is above my base rate, and those markets do not require the API. Adjusted for the API condition, they imply about 25–35%.
- The 13 Dec weekly roundup still reports limited testing only, with no API ID, price or context window [5]. There are no leaks of a date and no new Musk promise. That argues against an imminent launch.
- The "merry christmas" teaser caption keeps a holiday launch plausible, but the 9 Dec reading of the same teaser already failed. xAI has shipped over holidays before; the Grok 4.20 timing was Christmas-adjacent.
- Overall: P(release in window) ≈ 0.35 × P(API | release) ≈ 0.68 ≈ **24%**. I shade toward the base rate because the markets are thin and inconsistent.

### Evidence

- 2026-12-14, docs.grok.com models page: newest text model grok-4.7; no grok-4.8 [1].
- 2026-12-14, release notes: no Grok 4.8 entry; newest entries are from November [2].
- 2026-12-13, Big Hat Group weekly: "xAI had not announced a general-release date, API model ID, price, or context window"; "Preview access is not general availability" [5].
- 2026-11-10/11: Musk said 4.8 is "not as good" as Claude Opus 5.5 and pointed to Grok 5 in 2–3 months [4].
- 2026-12-06: TestingCatalog read the teaser as 9 Dec; nothing shipped [3].
- 2026-09-21: Grok 4.7 was on the API the same day it launched [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| Decrypt (Polymarket-style) "Next Grok 4.8+ released by" | Dec 15: 7%, Dec 22: 37%, Dec 31: 50% | page fetched 2026-12-14 | ~$56k total; any public release counts, not API-specific |
| Public.com "When will SpaceX release Grok 4.8+" | Before Dec 25: 54%; before Jan 1: 45% (inconsistent) | fetched 2026-12-14 | ~$1.2k volume, buckets not monotone; heavy discount |
| Manifold | stale snapshots (85% "before Dec 2026", already wrong) | undated | discount |

### What would change my mind

- A dated Musk or SpaceXAI post naming a launch day before 25 Dec, or a grok-4.8 ID showing up on OpenRouter or in the API model list → up sharply.
- A launch limited to Grok Bot or SuperGrok with "API coming soon" → near zero.

### Sources

1. https://docs.grok.com/developers/models (accessed 2026-12-14)
2. https://docs.grok.com/developers/release-notes (accessed 2026-12-14)
3. https://testingcatalog.com/grok-4-8-teaser-hints-at-december-9-release-date (accessed 2026-12-14)
4. https://www.forklog.com/en/musk-calls-claude-opus-5-5-a-masterpiece-admits-grok-4-8-lagging-behind/ (accessed 2026-12-14)
5. https://www.bighatgroup.com/blog/xai-weekly-2026-12-07/ (accessed 2026-12-14)
6. https://www.testingcatalog.com/spacexai-releases-grok-4-7-for-coding-and-knowledge-work/ (accessed 2026-12-14)
7. https://decrypt.co/predict/next-grok-model-4-8-released-by--pmt7t (accessed 2026-12-14)
8. https://public.com/prediction-markets/when-will-spacex-release-grok-4-8-h821f2y (accessed 2026-12-14)
9. https://emergent.sh/news/grok-4-8-release-date (accessed 2026-12-14)

**Question**: [Will SpaceXAI release Grok 4.8 to its public API before December 26, 2026?](https://www.metaculus.com/questions/47085/)
**Date**: 2026-12-14
**Forecast**: Median 23.0%, IQR [16.0%, 31.0%]
**Thesis**: Grok 4.8 has slipped past every Musk-stated date since 10 Nov (as of 13 Dec, still limited testing with no API ID), and Musk said it would reach Grok Bot users first. Thin release markets give ~37–54% for any public release by 22–25 Dec. Requiring callable public-API access within ~11 days, over Christmas, cuts that to ~23%. The forecast is most sensitive to whether xAI repeats Grok 4.7's same-day API launch.

## Resolution — 2026-12-26

Resolved **no** (synced from the Metaculus API). The bot's forecast was 23.0% [16.0%, 31.0%]. Official spot peer score: +11.37.
