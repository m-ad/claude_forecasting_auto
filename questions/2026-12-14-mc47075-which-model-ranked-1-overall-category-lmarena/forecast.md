# Which model will be ranked #1 in the Overall category of LMArena's Text Arena leaderboard as of December 26, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47075/ |
| **Tournament** | minibench — one shot, window 2026-12-14T04:27:59Z -> 2026-12-14T07:27:59Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-26 |
| **Status** | resolved |
| **Current forecast** | Median 82.0%, IQR [75.0%, 88.0%] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The option matching the `model_name` with `rank` = 1 among `category = "overall"` rows of the
`text_style_control` subset of the HF dataset `lmarena-ai/leaderboard-dataset`, in the latest
publication dated **on or before 2026-12-26** (suffixes ignored; organisation decides the
catch-all options). The latest publication today (checked 2026-12-14) is dated **2026-11-22**:
Gemini 4 Carbon (High) 1526.5 [1516.9, 1536.2], 4,255 votes, rank 1; Argon (High) 1519.8, rank
2 (gap 6.7); Neon 1512.2; Muse Wonder (Meta) 1511.9; Claude Opus 5.5 1507.0 [1]. **If no Text
Arena publication appears between now and Dec 26 (12 days), the question resolves Carbon
already.** Other outcomes need (a) a new publication by Dec 26 *and* (b) a different #1 in it.
Note: Kalshi/Polymarket read the *raw* (non-style-controlled) board, where Carbon leads by ~11
(1539) [3][7] — a different but correlated board.

### Outside view

Rank-1 history from the dataset's `full` split [1]: Claude Fable 5 (to Sep 13) → Claude Opus
5.5 (Sep 25) → Gemini 4 Argon (Sep 30–Oct 22) → Gemini 4 Carbon (Oct 28–Nov 22, 8 consecutive
publications, rating 1525.9–1527.5). Every change of leader came from a **new frontier model
debuting**, never from re-rating of incumbents. About 3 changes in ~100 days ≈ one per 33 days;
over a 12-day window with a publication needed, a naive ~25–30% chance of a change, lower
given that a publication must occur and the new model must actually beat 1527.

### Inside view

- Carbon's rating is stable (votes ~4.3k and flat, ±1 point over 8 publications), so a pure
  re-rating that hands #1 to Argon (6.7 points behind, CIs overlap) is possible but unlikely
  (~5%).
- No Text Arena publication for 22 days, though the board historically republished every
  1–2 weeks [4]; I put ~60% on one landing by Dec 26.
- The main challenger is GPT-6.3 Astra (released Dec 11) [5]: #1 on WebDev (1829) and #2 on
  the Agent index, but only #5 on Arena's Chat Index [6], and OpenAI's Astra line has debuted
  weakly on text (GPT-6 Astra 1475, GPT-6.2 Astra ~1467, rank ~52–57) [8]. Needs +42 over
  OpenAI's best text entry (1485). ~3%.
- No new Gemini, Claude, or Muse frontier text model released in December so far [9][10][11];
  rumored Claude 5.6 models could land, but would need launch + Text Arena listing within 12
  days.
- Markets on related boards: Polymarket "best AI model on Dec 21" Carbon 86–87% (thin, $462)
  [7]; Google 84–89% for year-end on Kalshi/Polymarket [3][12].

Final: Carbon 82%, Argon 5%, Anthropic 3%, OpenAI 3%, Neon 2%, other Google 2%, Meta 2%,
other 1%.

### Evidence

- 2026-11-22 dataset publication, top 5 and CIs: see digest [1] (fetched 2026-12-14).
- Arena text page still shows "Nov 22, 2026", 9,241,799 votes, 427 models; GPT-6.3 Astra not
  listed [2] (2026-12-14).
- Arena changelog: December entries cover only Code, Agent, image/video boards; last Text
  addition Nov 22 [4].
- GPT-6.3 Astra: released Dec 11 [5]; WebDev #1 1829, Agent #2 1385, Chat Index #5 [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| Polymarket "Best AI model on Dec 21" | Carbon 86–87%, Argon ~9%, Neon ~5% | 2026-12-14 | raw board, $462 volume — thin |
| Polymarket "best AI model end of 2026" (company) | Google 86–89%, Anthropic 7–10%, OpenAI 2–5% | ~2026-12-12 | raw board, Dec 31 |
| Kalshi "Best AI at end of 2026" | Gemini 84–85%, Claude 9–12%, ChatGPT 3–5% | ~2026-12-12 | Dec 31, longer horizon |

### What would change my mind

A Text Arena publication before Dec 26 adding GPT-6.3 Astra (or a surprise Claude 5.6 /
new Gemini) with a style-controlled score above ~1527; or a republication where Carbon's
estimate drops below Argon's.

### Sources

1. Hugging Face, lmarena-ai/leaderboard-dataset, text_style_control latest and full splits via datasets-server, https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset (accessed 2026-12-14)
2. Arena, Text Arena leaderboard, https://arena.ai/leaderboard/chat/text (accessed 2026-12-14)
3. Kalshi, Best AI at the end of 2026? (Arena AI), https://kalshi.com/markets/kxllm1/yearend-top-llm/kxllm1-26dec31 (accessed 2026-12-14; fetch failed, figures from search snippets)
4. Arena, Leaderboard Changelog, https://arena.ai/company/leaderboard-changelog (accessed 2026-12-14)
5. CNBC, OpenAI announces GPT-6.3 Astra, https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html (accessed 2026-12-14)
6. Arena on X, GPT-6.3 Astra WebDev #1 / Agent #2, https://x.com/arena/status/2131473765905363080 (accessed 2026-12-14)
7. Polymarket, Best AI model on December 21?, https://polymarket.com/event/best-ai-model-on-december-21 (accessed 2026-12-14)
8. Stephan Miller, GPT-6.2 Astra is #2 on benchmarks and #57 on Arena, https://www.stephanmiller.com/model-buzz-roundup-week-of-1118/ (accessed 2026-12-14)
9. BeevR, AI Model Releases December 2026, https://beevr.ai/blog/ai-model-releases-december-2026 (accessed 2026-12-14)
10. Claudaily, Claude AI updates December 2026, https://www.claudaily.com/news/claude-ai-updates-december-2026 (accessed 2026-12-14)
11. BenchLM, Google model releases, https://benchlm.ai/model-updates/providers/google (accessed 2026-12-14)
12. Polymarket, Which company has best AI model end of 2026?, https://polymarket.com/event/which-company-has-best-ai-model-end-of-2026 (accessed 2026-12-14)

**Question**: [Which model will be ranked #1 in the Overall category of LMArena's Text Arena leaderboard as of December 26, 2026?](https://www.metaculus.com/questions/47075/)
**Date**: 2026-12-14
**Forecast**: Median 82.0% (Gemini 4 Carbon (Google, any reasoning level)), IQR [75.0%, 88.0%]
**Thesis**: Gemini 4 Carbon has been #1 in all 8 style-controlled Text Arena publications since Oct 28 with a flat rating, and the board in force (Nov 22) still shows it; leaders have changed only when a new frontier model debuts. The main risk is a pre-Dec-26 republication adding GPT-6.3 Astra (released Dec 11; strong on WebDev/Agent, but OpenAI's Astra line has been weak on text) or a re-rating that lifts Argon (6.7 points behind).

## Resolution — 2026-12-26

Resolved **Any OpenAI (GPT) model** (synced from the Metaculus API). The bot's forecast was 0.82 [0.75, 0.88]. Official spot peer score: +41.28.
