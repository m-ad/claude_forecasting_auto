# Will Oracle's 5-year CDS spread be at or above 400 basis points on 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46840/ |
| **Tournament** | minibench — one shot, window 2026-11-30T18:52:34Z -> 2026-11-30T21:52:34Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 23.0%, IQR [16.0%, 32.0%] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

YES if the "Price" in Investing.com's "Oracle Corporation CDS 5 Year USD" historical table for **10 December 2026** is ≥ 400.000 bp (fallback: the 11 Dec Price if 10 Dec is missing by 17 Dec; S&P Global MI only if the page dies). Latest Price I could fetch today: **364.250 on 26 Nov 2026** [1] (no 27 Nov row shown yet). Gap: +35.75 bp, i.e. **+9.8 %** (ln 0.094). Trading days from 26 Nov to 10 Dec: 27 Nov, 30 Nov, 1–4 Dec, 7–10 Dec = **10**. Typical daily move in November: ~2.8 % (log std of the 19 daily changes 30 Oct–26 Nov) [1], so the gap is ~1.1 ten-day standard deviations.

### Outside view

Random walk with no drift: σ(10 d) ≈ 2.8 % × √10 ≈ 8.9 %; P(log change ≥ 0.094) ≈ 15 %. CDS series are fat-tailed and jumpy (one +9.7 % day on 24 Nov alone), which pushes the tail probability up somewhat; spikes after a fast run-up also tend partly to mean-revert. Reference: the series' own November moves; no wider reference class with a published base rate found.

### Inside view

- Momentum: +23 % in two weeks (296 → 364) and a record 367.5 on 25 Nov [1]; the AI-credit stress theme (CoreWeave ~1,155 bp, record hyperscaler CDS) is ongoing [2][3]. +5 pp.
- Catalyst risk: Oracle IR (per the question) lists Q2 FY27 earnings for 14 Dec, after the target date, but third-party calendars mention 9–10 Dec [5]. Last December's results moved the CDS sharply wider [6]. Small weight: +3 pp.
- Against: no news found of a fresh Oracle-specific shock after 26 Nov; ratings were affirmed 2 Nov [4]; the 26 Nov print already ticked down from the record; the 24 Nov jump may partly reverse.

Net: ~23 %.

### Evidence

- Investing.com table: 293.0 (30 Oct), 296.0 (13 Nov), 329.0 (23 Nov), 362.5 (24 Nov), 367.5 (25 Nov), 364.25 (26 Nov); 52-week range 78.589–372.5 [1] (fetched 2026-11-30).
- Early Nov 2026: Oracle CDS ~305 bp per IFR/S&P GMI; CoreWeave ~1,155 bp on 6 Nov [2][3].
- S&P cut Oracle to BBB- on 9 Jul 2026; Moody's Baa2 negative [4].
- Q2 FY27 earnings date unconfirmed in search results; calendars Dec 9/10/14 [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Polymarket / Kalshi / Manifold | none found | 2026-11-30 | |

### What would change my mind

The 27 Nov–1 Dec prints: a move above ~380 would make 400 roughly a coin flip; a drop back toward 340 would make it ~5 %. An Oracle announcement moving earnings to on/before 10 Dec, or a rating action, would dominate.

### Sources

1. https://www.investing.com/rates-bonds/oracle-corporation-cds-5-year-usd-historical-data (accessed 2026-11-30)
2. https://www.ifre.com/topic-codes/2509450/cds-market-flashes-warning-on-ai-ratings-downgrades (accessed 2026-11-30)
3. https://fourweekmba.com/ai-coreweave-cds-is-8x-nvidias-139bp-as-credit-prices-ai-risk/ (accessed 2026-11-30)
4. https://thenextweb.com/news/oracle-sp-downgrade-ai-spending-junk-risk (accessed 2026-11-30)
5. https://www.investorsignals.com/?p=52500 (accessed 2026-11-30)
6. https://www.roic.ai/news/oracles-5-year-cds-surges-to-139-bps-signaling-heightened-credit-risk-perception-amid-strong-fundamentals-12-11-2025 (accessed 2026-11-30)
7. https://primexbt.com/news/oracles-credit-default-swap-spread-hits-295-basis-points-as-investors-weigh-down/ (accessed 2026-11-30)

**Question**: [Will Oracle's 5-year CDS spread be at or above 400 basis points on 10 December 2026?](https://www.metaculus.com/questions/46840/)
**Date**: 2026-11-30
**Forecast**: Median 23.0%, IQR [16.0%, 32.0%]
**Thesis**: Investing.com's series last printed 364.25 bp (26 Nov), ~10 % below 400 with 10 trading days left and ~2.8 % daily volatility, giving ~15 % on a driftless walk; strong recent momentum, fat tails and a small chance Oracle's earnings land before 10 Dec lift that to ~23 %. Most sensitive to the late-Nov/early-Dec prints.

## Resolution — 2026-12-13

Resolved **no** (synced from the Metaculus API). The bot's forecast was 23.0% [16.0%, 32.0%]. Official spot peer score: +16.19.
