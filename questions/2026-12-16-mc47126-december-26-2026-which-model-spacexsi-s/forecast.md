# On December 26, 2026, which model will SpaceXSI's (formerly xAI) developer docs list as its flagship model?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47126/ |
| **Tournament** | minibench — one shot, window 2026-12-16T16:19:53Z -> 2026-12-16T19:19:53Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-16 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 80.0%, IQR [72.0%, 86.0%] (v1, 2026-12-16) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-16

### What resolves YES

The option is set by the Grok text model that the Models page at docs.x.ai/developers/models labels "flagship" at 23:59 UTC on 26 Dec 2026. docs.x.ai now 301-redirects to docs.grok.com, which is the named mirror. If several models are called flagship, the highest-numbered one wins. If the word is missing, the model in the "Code" row of the "Which model should I choose?" table wins, and failing that, the first text model in the pricing table. A beta, preview or fast label still counts. Today's state (fetched 2026-12-16): the newest text model is `grok-4.7` and the Code row says Grok 4.7. My fetch summary did not find the word "flagship". The question text (11 Dec) and other sources quote "Our flagship model for code and everything else" for Grok 4.7. Every path gives the same answer, so **the status quo resolves "Grok 4.7 (any variant)"**. The question is whether a newer Grok text model reaches the docs and takes the flagship label within the next 10 days (16–26 Dec), a window that includes Christmas.

### Outside view

Grok 4.7 has been flagship since 21 Sep, 86 days ago. The earlier cadence was a new model every 5–6 weeks (4.5 on 8 Jul, 4.6 on 12 Aug, 4.7 on 21 Sep). That cadence has broken: 4.8 is already about 6 weeks past Musk's "week or two" estimate of 17 Nov, and also missed the 9 Dec date that observers read into a teaser. xAI's record on dates Musk announces is poor. For example, Grok 3 was promised for "end of year" 2024 and shipped on 18 Feb 2025. A naive cadence prior gives about a 20–25% chance of a release in any given 10-day window. Discounting for the clear slippage and the holidays, and requiring the model to appear in the API docs with the flagship label (not only in the app), gives a status-quo prior of roughly 85–90% for Grok 4.7.

### Inside view

- Markets (Polymarket-style market mirrored on Decrypt): a public Grok 4.8+ release by 22 Dec is priced at 14% and by 31 Dec at 30%. The "released on" market puts 70% on "no release by Dec 31". Interpolating gives about 18–20% for a public release by 26 Dec. Those markets count a release in the app, which can come before the API listing. In past launches the docs were updated the same day, so the gap is small but real. That puts the chance of a new flagship on the page about 16–18%.
- On 14 Dec Musk said an unreleased "1.7T" model already beats the 2.5T Grok 4.8, and that a looped 1.8T will be better still. An EU filing names a "Grok 1.6T" as placed on the market on 11 Dec (one secondary report). This is evidence of activity, so I do not cut the release probability further. But the name is unclear: the next release might not be called "4.8". Musk has called 4.8 "several variants", so a 1.7T model could still ship as a 4.8 variant. A jump to 4.9, or an odd name, is a real minority case, and I move about 3–4 pp of the change mass to 4.9 and "other".
- Grok 5 is roughly 2–3 months away by Musk's 10 Nov estimate, and Kalshi prices a Grok 5 release before 1 Jan at about 8%. Arriving by 26 Dec and also in the docs: about 1%.
- Final: Grok 4.7 80%, 4.8 12%, 4.9 3%, Grok 5 1%, other 4%.

### Evidence

- 2026-12-16: the docs Models page lists text models up to grok-4.7, and the Code and Chat rows point to Grok 4.7. There is no grok-4.8 [1].
- 2026-12-16: the newest release-note entries are "Ramp limits" (December) and the grok-build-0.1 end of life (19 Nov). No model launch since Grok 4.7 [2].
- Dec 3–10: trackers say 4.8 is in limited beta with Grok Bot users only. The window from Musk's 17 Nov "week or two" estimate expired around 1 Dec, and the 9 Dec teaser date passed [7][8].
- 2026-12-14: Musk posted that "1.7T (not released yet) is our best model so far, beating our 2.5T by a significant margin." No dates were given [5].
- 2026-12-11: an EU filing names "Grok 1.6T" as placed on the market. It is not on the docs page as of 14 Dec, and only a secondary source reports it [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-16 | |
| Polymarket via Decrypt, "Next Grok (4.8+) released by" | Dec 22: 14%; Dec 31: 30%; Jan 15: 49% | fetched 2026-12-16 | about $63k volume; counts any public release, not the docs |
| Polymarket via Decrypt, "released on" | No release by Dec 31: 70% | fetched 2026-12-16 | about $8k volume |
| Kalshi, Grok 5 | about 8% before Jan 1 | undated snapshot | |
| Manifold | stale (85% before Dec 2026) | undated | discounted |

### What would change my mind

- A firm, dated launch announcement from Musk or SpaceXSI for 4.8, or for a named 1.7T model, before 24 Dec. That would move Grok 4.7 down to about 40%.
- Confirmation of the name the 1.7T model will ship under. That decides how the change mass splits between 4.8, 4.9 and "other".

### Sources

1. https://docs.grok.com/developers/models (accessed 2026-12-16)
2. https://docs.grok.com/developers/release-notes (accessed 2026-12-16)
3. https://decrypt.co/predict/next-grok-model-4-8-released-by--pmt7t (accessed 2026-12-16)
4. https://decrypt.co/predict/next-grok-model-4-8-released-on--pvzdd (accessed 2026-12-16)
5. https://wccftech.com/elon-musk-teases-1-8t-parameter-looped-grok-model-as-bill-ackman-says-he-wouldnt-bet-against-elon-on-any-aspect-of-his-business/ (accessed 2026-12-16)
6. https://fourweekmba.com/ai-eu-filing-shows-spacex-put-grok-1-6t-on-market-on-dec-11/ (accessed 2026-12-16; search snippet only)
7. https://aitoolsrecap.com/Blog/grok-4-8-release-date (accessed 2026-12-16)
8. https://testingcatalog.com/grok-4-8-teaser-hints-at-december-9-release-date (accessed 2026-12-16; search snippet only)
9. https://techcrunch.com/2025/01/02/xais-next-gen-grok-model-didnt-arrive-on-time-adding-to-a-trend (accessed 2026-12-16; search snippet only)
10. https://www.dimers.com/prediction-markets/insights/when-will-xai-release-grok-5 (accessed 2026-12-16; search snippet only)

**Question**: [On December 26, 2026, which model will SpaceXSI's (formerly xAI) developer docs list as its flagship model?](https://www.metaculus.com/questions/47126/)
**Date**: 2026-12-16
**Forecast**: Median 80.0% (Grok 4.7 (any variant)), IQR [72.0%, 86.0%]
**Thesis**: Grok 4.7 has been the docs flagship since 21 Sep, and Grok 4.8 has slipped repeatedly past every date Musk or observers gave. Polymarket-style markets price a public Grok 4.8+ release by 26 Dec at only about 18–20%, and a launch also has to reach the API docs over the Christmas week. The forecast is most sensitive to a surprise launch in the week before Christmas, possibly of Musk's newer "1.7T" model under an uncertain name.

## Resolution — 2026-12-27

Resolved **Grok 4.7 (any variant)** (synced from the Metaculus API). The bot's forecast was 0.8 [0.72, 0.86]. Official spot peer score: +14.93.
