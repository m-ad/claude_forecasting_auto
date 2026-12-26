# How many distinct organizations will be represented among the top 5 models in OpenRouter's daily token rankings for December 25, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47121/ |
| **Tournament** | minibench — one shot, window 2026-12-15T21:19:16Z -> 2026-12-16T00:19:16Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-15 / 2026-12-16 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 4, IQR [3.75, 4.4] (v1, 2026-12-15) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-15

### What resolves YES

The question resolves to the number of distinct author slugs (the text before the first "/" in `model_permaslug`) among the rows with rank 1–5 for `date` = 2026-12-25 in OpenRouter's `rankings-daily` export dated 2026-12-26. If that export is missing, the earliest later export that contains the date is used. The result is an integer from 1 to 5. Dated snapshots and `:free` variants share their author slug, so DeepSeek's two V4.1 Flash snapshots count once. The latest day in the question text is 2026-12-10, with top 5 = deepseek, meta, deepseek, anthropic, z-ai, which is **4**. The target day is 15 days after that and 10 days from today. Thresholds: the count rises to 5 if the second DeepSeek snapshot (5.13 %) falls below the fifth-placed model; it was only 0.19 pp ahead of #5 GLM (4.94 %), and Kimi at #6 had 4.1 %. It falls to 3 if a second model from any organization already in the top 5 climbs in.

### Outside view

The reference class is recent daily top-5 counts from the same dataset. The export I fetched [1] covers 2026-11-14 to 11-23, and the question adds 12-09 and 12-10. All **12 of 12** observed days had exactly 4 distinct organizations, because DeepSeek held two slots every day. This held through a major shock: Tencent's Hy4 Flash went to 39–45 % share on Nov 17–20 and the count stayed at 4. The 0910 DeepSeek snapshot held 4–7.5 % share and ranked #2–#4 throughout, so it was rarely the marginal #5 model. A persistence prior puts about 75–80 % on 4.

### Inside view

- **Toward 5:** the second DeepSeek snapshot is now near the cut-off (#3 at 5.13 % against 4.94 % for #5). New launches inside the window (Meta's Muse Ember free, launched 12-08; Qwen4 35B A3B, 12-04; the stealth model Tinsel Alpha, 12-04 [2][4][5]) could each push it below #5. A stealth model would count under its own `stealth` slug. Baseten retires its own DeepSeek V4.1 Flash on Dec 23 [3], which may shave traffic from the older snapshot (speculative).
- **Toward 3:** Anthropic, OpenAI or Z.ai could get a second model in. Christmas-day traffic mix is unknown, and a holiday lull in business use could favour free and roleplay models.
- **Neutral:** if Muse Ember's free route ends (Meta's own free access ran to Dec 15 [2]), Meta probably drops out. The #6 model, Kimi from moonshotai, is a different organization, so the count stays 4.

Final distribution: P(1)=0.5 %, P(2)=2 %, P(3)=14 %, P(4)=62 %, P(5)=21.5 %.

### Evidence

- On 2026-11-14 to 11-23 every daily top 5 contained both deepseek-v4.1-flash-20261017 and -20260910, so the count was 4 on each day [1].
- On 2026-12-10, per the question text: DeepSeek 1017 had 30.8 %, Muse Ember free 6.6 %, DeepSeek 0910 5.1 %, Opus 5.5 5.0 %, and GLM 5.3 Flash 4.9 %. Next were Kimi K3.1 Pro (4.1 %) and GPT-6 Luna (3.3 %).
- I found no OpenRouter deprecation notice for the 0910 slug [3], and no new DeepSeek model has been announced as of Dec 7 [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-15 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-15 | only LMArena "best model" markets exist |

### What would change my mind

The main thing is whether DeepSeek's 0910 snapshot holds a top-5 slot on Christmas Day. It is about 0.2 pp from the cut-off, so a new free or stealth launch that takes more than about 5 % of daily tokens would move most of the mass from 4 to 5. A second Anthropic or Z.ai model in the top 5 would mean 3.

### Sources

1. OpenRouter rankings-daily export 2026-12-14: https://openrouter.ai/api/v1/datasets/exports/rankings-daily/2026-12-14.json (accessed 2026-12-15)
2. OpenRouter, Muse Ember 1.1 (free): https://openrouter.ai/models/meta/muse-ember-1.1:free (accessed 2026-12-15)
3. Baseten model API deprecations, Dec 23 2026: https://www.baseten.co/resources/changelog/model-api-deprecations-december-23-2026/ (accessed 2026-12-15)
4. OpenRouter, Qwen4 35B A3B: https://openrouter.ai/qwen/qwen4-35b-a3b (accessed 2026-12-15)
5. Kingy.ai on Tinsel Alpha: https://kingy.ai/blog/tinsel-alpha/ (accessed 2026-12-15)
6. DeepSeek V5 rumours: https://penchan.co/en/ai/deepseek-v5/ (accessed 2026-12-15)
7. OpenRouter dataset docs: https://openrouter.ai/docs/api/api-reference/datasets/daily-token-totals-for-top-50-models (accessed 2026-12-15)

**Question**: [How many distinct organizations will be represented among the top 5 models in OpenRouter's daily token rankings for December 25, 2026?](https://www.metaculus.com/questions/47121/)
**Date**: 2026-12-15
**Forecast**: Median 4.0 orgs, IQR [3.75 orgs, 4.4 orgs]
**Thesis**: All 12 observed recent days (Nov 14–23 export, Dec 9–10) had exactly 4 organizations, because DeepSeek holds two snapshots in the top 5. The forecast is most sensitive to whether DeepSeek's older 0910 snapshot (5.1 %, 0.2 pp above the #5 cut-off) is pushed out by new free launches, which would make the count 5 (about 21 %).

## Resolution — 2026-12-26

Resolved **3.0** (synced from the Metaculus API). The bot's forecast was 4 [3.75, 4.4]. Official spot peer score: -24.18.
