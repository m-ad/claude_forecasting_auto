# Skills index

Project skills live in `.claude/skills/<name>/SKILL.md` and load automatically when their
description matches. This file is the human-readable map.

| Skill | Use when | Entry point |
|---|---|---|
| **tournament-forecast** | One bot-tournament question (one-shot), unattended in CI or as its local debug path. Never submits. | `.claude/skills/tournament-forecast/SKILL.md` |
| **forecast-workflow** | An individual (non-tournament) question needs a forecast from scratch. | `.claude/skills/forecast-workflow/SKILL.md` |
| **forecast-update** | An individual question needs revisiting, or resolved and needs a post-mortem. Refuses one-shot questions. | `.claude/skills/forecast-update/SKILL.md` |

Subagent: **research-scout** (`.claude/agents/research-scout.md`) — one narrow evidence
stream, read-only, returns a dated digest and the queries it ran. Up to five per tournament
question.

## Slash commands

| Command | Does |
|---|---|
| `/forecast <url or question text>` | Full new-question workflow: scaffold, research, forecast, log. |
| `/update <slug>` | Tripwire-driven Bayesian update of an existing individual question. |
| `/resolve <slug> <outcome>` | Record resolution, score it, write the post-mortem. |
| `/status` | Triage: what is due for review, what resolves soon, what is stale. |
| `/postmortem [--since D]` | Learn from resolved questions: worst forecasts plus type-matched controls, one analyst subagent each, replay of distribution rules (`docs/postmortem.md`). |

## Scripts

| Script | Does |
|---|---|
| `scripts/metaculus_api.py` | The only Metaculus client: official API, bot token, typed errors, redaction. CLI: `whoami`, `post`, `open`, `tournament`. |
| `scripts/new_question.py` | Scaffold a question folder (from the API for Metaculus), cache the question text to `raw/`; `--tournament` for bot questions, `--reuse` for the sweep. |
| `scripts/log_forecast.py` | Append a forecast (with `--distribution`), a resolution, or (from the submit script) a submission/late comment to `ledger/forecasts.jsonl`. Refuses a second forecast on a one-shot question, and the first until its research log (`raw/research-log-<date>.json`) shows ≥ 15 searches (`$RESEARCH_MIN_SEARCHES`; 6 in lean mode) across the required categories, a disconfirmation search that names the assumption it `tests`, and an `adjustments` list that counts each underlying event once (waived in the last 8 minutes before `$FORECAST_DEADLINE`). |
| `scripts/submit_metaculus.py` | Submit to Metaculus. One-shot questions: guards, forecast, private comment, ledger record (run by the sweep, the only submission path). Others: manual use only, nothing automated. |
| `scripts/tournament_poll.py` | The sweep's no-LLM gate: allowance (mode and cap), budget, token, open unforecast questions in priority order, each tagged with the sweep's `mode`. |
| `scripts/allowance.py` | Estimates the Claude subscription's 5-hour and 7-day use from `ledger/usage.jsonl` and decides the sweep's mode (`deep`/`lean`), how many sessions it may start, or that it starts none until a reset. `replay` shows the decision before each past sweep run; `status` also prints the allowance points per dollar measured from the CLI's readings (what to re-fit `ALLOWANCE_*_USD_EQUIV` to). No network. |
| `scripts/tournament_sync.py` | Daily reconcile: missed windows, comment retries, resolutions with official scores, `INDEX.md`. |
| `scripts/tournament_registry.py` | Read/write `tournaments/registry.yaml` (maintainer only). |
| `scripts/record_usage.py` | Token/cost record per Claude run (`ledger/usage.jsonl`: cost, turns, searches, subagents spawned, denied tools; the resolved model and CLI version, the allowance telemetry of the CLI's rate-limit events, `usage_limit` for a refused session, and with `--config` the run's settings from an explicit allowlist) and the rolling spend report. Merges the per-turn results of a `stream-json` session. `--summary` also lists the URLs of the pages and PDFs the session fetched (the run's Step Summary), never their text. |
| `scripts/pdf_text.py` | PDF (URL or path) → Markdown in `questions/<slug>/raw/local/<name>-<date>.md` (gitignored, like the fetched pages below), tables kept (pymupdf4llm). The forecaster's way to read a PDF resolution source: `uv run python scripts/pdf_text.py <url> <slug> [--pages 1-5]`. |
| `scripts/fetch_text.py` | Web page (also CSV, JSON, plain text) → its own text, tables kept, in `questions/<slug>/raw/local/<name>-<date>.md`; `WebFetch` returns only a summary. The folder is **gitignored**: the pages are other people's work and this repository is public. `uv run python scripts/fetch_text.py '<url>' <slug> [--links] [--name stem]`. |
| `scripts/ci_commit.sh` | The workflows' commit step: validate, commit, rebase-push with backoff. |
| `scripts/ci_guard.py` | After the forecaster session: undo every change outside its question folder and its own ledger lines (stdlib only, run from `HEAD`). |
| `scripts/status.py` | List questions by urgency; `--index` regenerates `INDEX.md`. |
| `scripts/calibration.py` | Brier / log score, calibration buckets. |
| `scripts/postmortem.py` | Read-only post-mortem tools: `pit` (where outcomes fell in the submitted CDF), `replay` (rebuild resolved submissions under alternative interpolation/floor rules, Δ log score), `sample` (worst N + type-matched random controls), `report` (markdown; the daily sync appends it to its run summary). |
| `scripts/build_page.py` | The results page (`index.html` + `results.json`): closed and resolved questions linked to Metaculus, forecast, outcome, Brier score (ranked probability score for numeric/discrete), official peer score, API-equivalent cost, estimated allowance, model, effort and mode; the bot's leaderboard rank per tournament (live, read-only, fails soft). |
| `scripts/page_usage.py` | The results page's Bot usage section, inline SVG: every MiniBench session by index (cost, turns, searches; model; refusals), each round's question windows (submitted or missed, refusals shaded), the CLI's last five allowance readings (a table), and a per-round table. |
| `scripts/page_hist.py` | The results page's per-question distributions: histograms of the peer score, the Brier score (by kind: binary, numeric, multiple choice), turns, web searches and API-equivalent cost, with median and quartile lines, in a tabbed box (plain HTML and CSS, fluid on a phone). |
| `scripts/page_calib.py` | The results page's calibration section, inline SVG: a reliability diagram of the binary forecasts (tenths of probability, with a count strip) and the numeric equivalent (the share of outcomes below each quantile of the submitted CDF), each point with the 90 % consistency bar of a calibrated forecaster (exact Poisson-binomial / binomial), and a table under each. |

All Python scripts run under `uv run <path>`.

## Workflows

| Workflow | When | Does |
|---|---|---|
| `tournament-sweep.yml` | every 30 min (opt-in: `SWEEP_ENABLED=true`), or manually | gate → one job per open question: scaffold, forecast, submit, commit |
| `tournament-sync.yml` | daily 03:23 UTC, or manually | deterministic reconcile, full test suite, commit |
| `tests.yml` | pull requests, pushes to `main` | ruff + pytest |
| `publish-page.yml` | after each tournament-sync run, data pushes to `main` (opt-in: `PAGE_ENABLED=true`), or manually | build the results page, deploy to GitHub Pages |
