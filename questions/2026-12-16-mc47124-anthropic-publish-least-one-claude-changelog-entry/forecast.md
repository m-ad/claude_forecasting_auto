# Will Anthropic publish at least one Claude changelog entry dated December 24 or 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47124/ |
| **Tournament** | minibench — one shot, window 2026-12-16T03:10:08Z -> 2026-12-16T06:10:08Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-16 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 12.0%, IQR [7.0%, 19.0%] (v1, 2026-12-16) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-16

### What resolves YES

The question resolves YES if the default, unfiltered listing at https://claude.com/changelog, as it stands on Dec 26, 2026 (UTC), shows at least one entry whose date label reads Dec 24, 2026 or Dec 25, 2026. Any entry type counts. The RSS feed is used only if the page will not load. Claude Code release notes that appear only in their own feed do not count. The window is two days: Thursday Dec 24 (Christmas Eve) and Friday Dec 25 (Christmas Day). Labels look like US-time dates. For example, an item with an RSS time of Dec 14 02:59 GMT is labelled Dec 13. So the window is two US holidays, not two ordinary weekdays.

### Outside view

Raw cadence: about 160 entries from Nov 5 to Dec 15, 2026, roughly 4 per calendar day. Most ordinary weekdays have at least one entry; the exceptions are Nov 11 and the Thanksgiving days. At that rate two ordinary weekdays would resolve YES almost surely. The better reference class is **US holidays on this changelog**:

- Veterans Day (Wed Nov 11): 0 entries.
- The Thanksgiving stretch (Wed Nov 25 to Sun Nov 29): 0 entries in 5 days. The Nov 24 batch of 8 is followed directly by the Nov 30 batch of 7.

That is 0 of 3 weekday holidays or bridge days, and the Thanksgiving gap includes the day before the holiday. The 2025 precedent points the same way. The Claude Platform release notes had no entry from Dec 19, 2025 to Jan 5, 2026. The last Claude Code release was v2.0.76 on Dec 22, 2025. The newsroom had no item between Dec 20 and Jan 10. Base rate for a holiday day: low, about 5–10 % per day.

### Inside view

- **Pull toward NO.** Christmas Eve and Christmas Day are deeper holidays than Thanksgiving Wednesday, which already had nothing. Weekends had entries only once (Dec 12–13) out of six weekends. Entries come in weekday batches, so a launch prepared for late December would most likely be dated Dec 21–23.
- **Paths to YES:**
  1. A holiday promotion. In 2025 a 2x usage bonus started Dec 25 00:00 UTC, which is Dec 24 in US time, and was announced right around then. A repeat posted to the changelog on Dec 24 would count. No 2026 promotion has been announced, and one may land on Dec 22–23 instead.
  2. A model launch. Polymarket is about 52 % on a new Opus by Dec 25 (secondary report, Dec 13), but a launch on Christmas Eve itself is unlikely.
  3. A scheduled entry, such as a retirement or a pricing change that takes effect that day, or a backdated recap.
  4. Labelling quirks. Page dates and RSS times already disagree by a day on the Dec 12 recap.

Together these give roughly 10–15 %. I put the median at 12 %, wider on the upside because the promotion path is real.

### Evidence

- The changelog posts very frequently: Dec 9: 10 entries, Dec 14: 6, Dec 15: 7. The weekend entries on Dec 12–13 were a weekly recap and one feature [1][2].
- Nothing is dated Nov 25–29, and nothing on Nov 11 [1].
- The 2025 holiday usage promotion ran Dec 25–31, 2025 and was a Help Center article [3][4].
- Claude Code releases in Dec 2025 ran up to Dec 22, then paused [5].
- Polymarket: 52 % on a new Opus by Dec 25 and 57.2 % by Dec 31. These are second-hand from FourWeekMBA, read Dec 13; the page returned 403 when I tried to fetch it [6].
- Anthropic's S-1 says usage is seasonal around winter holidays. Spend fell about 20 % in the two weeks to Jan 2, 2026 [7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-16 | |
| Polymarket (new Opus by Dec 25) | 52 % | 2026-12-13 | second-hand; an adjacent event, not this question |
| Kalshi / Manifold on this question | none found | 2026-12-16 | |

### What would change my mind

- A 2026 holiday usage promotion announced for Dec 24–25 would move me toward 40 %+.
- Any changelog entry dated on a Christmas-adjacent weekday in a past year.
- Evidence that Anthropic stays open over Christmas, or that it plans a launch for the 24th.

### Sources

1. https://claude.com/changelog (and ?page=2–8) (accessed 2026-12-16)
2. https://claude.com/changelog/rss.xml (accessed 2026-12-16)
3. https://support.claude.com/en/articles/13163666-holiday-2025-usage-promotion (accessed 2026-12-16; search result only)
4. https://www.theregister.com/2026/01/05/claude_devs_usage_limits/ (accessed 2026-12-16; search result only)
5. https://www.havoptic.com/releases/claude-code/2025/12 (accessed 2026-12-16; search result only)
6. https://fourweekmba.com/ai-opus-5-6-by-christmas-traders-say-52-the-rumor-checked/ (accessed 2026-12-16; fetch failed)
7. https://fourweekmba.com/ai-anthropic-ipo-filing-holiday-spend-fell-20-in-two-weeks/ (accessed 2026-12-16; search result only)

**Question**: [Will Anthropic publish at least one Claude changelog entry dated December 24 or 25, 2026?](https://www.metaculus.com/questions/47124/)
**Date**: 2026-12-16
**Forecast**: Median 12.0%, IQR [7.0%, 19.0%]
**Thesis**: The Claude changelog posts nearly every ordinary weekday but went fully dark on US holidays: nothing on Veterans Day and nothing Nov 25–29 around Thanksgiving. The 2025 release feeds also paused from about Dec 19–22 until early January. The main path to YES is a repeat of the Dec 25 holiday usage promotion, or a model launch dated inside the window.

## Resolution — 2026-12-27

Resolved **no** (synced from the Metaculus API). The bot's forecast was 12.0% [7.0%, 19.0%]. Official spot peer score: +24.54.
