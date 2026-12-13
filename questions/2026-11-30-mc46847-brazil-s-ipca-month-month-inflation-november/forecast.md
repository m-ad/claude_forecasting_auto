# What will Brazil's IPCA month-on-month inflation be for November 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46847/ |
| **Tournament** | minibench — one shot, window 2026-11-30T21:31:50Z -> 2026-12-01T00:31:50Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-12-01 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 0.26, IQR [0.18, 0.34] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the first-published monthly change ("variação mensal") of the IPCA general index for **November 2026**, in percent. IBGE publishes it on 11 Dec 2026, 09:00 Brasília time. Prices for it are collected from 31 Oct to 1 Dec. The last published IPCA is October 2026 at +0.14% (released 12 Nov), so November is the next release, one period ahead. The best predictor is the November IPCA-15 (IBGE's mid-month preview of the same index), published 26 Nov at +0.22%. Its collection window runs from roughly mid-October to late November, so about half of its window overlaps November's. The question's range is −0.10 to 0.50, with both bounds open, and resolves in 0.01 steps. 0.22 sits mid-range: a miss larger than 0.28 pp beyond the IPCA-15 would be needed to fall outside the bounds.

### Outside view

The predictor is the November IPCA-15. Past Novembers, IPCA-15 → IPCA (signed miss of the IPCA against the IPCA-15):

| Year | IPCA-15 | IPCA | Miss |
|---|---|---|---|
| 2025 | 0.20 | 0.18 | −0.02 (IBGE [3]) |
| 2024 | 0.62 | 0.39 | −0.23 (IBGE [4]) |
| 2023 | 0.33 | 0.28 | −0.05 (IBGE [4]) |
| 2022 | 0.53 | 0.41 | −0.12 (IPCA from memory, unverified) |
| 2021 | 1.17 | 0.95 | −0.22 (IPCA from memory, unverified) |
| 2020 | 0.81 | 0.89 | +0.08 (IPCA from memory, unverified) |
| 2019 | 0.14 | 0.51 | +0.37 (IPCA from memory, unverified; beef shock) |

The mean absolute error is about 0.15 pp. In most years the full-month IPCA came in below the IPCA-15, consistent with Black Friday discounts. In 2026, October also landed below its preview (IPCA-15 0.32 vs IPCA 0.14). The analysts' consensus is a second predictor: Focus put November at 0.35% (13 Nov, before the preview) [2], and XP revised to 0.31% after it (question text).

### Inside view

I start from the IPCA-15 (0.22) and the post-preview analyst forecast (≈0.31) and land on a median of **0.26**. That sits between them.

- **Arguments for going above 0.22:** food at home was still accelerating at +2.02% in the IPCA-15, with tomatoes up 39%. Late-October electricity tariff revisions in SP, DF and GO enter the November index more fully. Water, sewage and piped-gas increases also enter. The federal fuel-tax relief is partly expiring.
- **Arguments for going below 0.22:** this November has the green tariff flag, as October did. Fuel and airfares were falling (transport −0.71%). Black Friday discounts on goods are captured more fully in the full month. In 2026 and in most recent Novembers, the full-month IPCA came in below the IPCA-15.

The IQR half-width of 0.08 is about 0.55× the historical mean absolute error. It is narrower than the history alone would give, because the analysts' forecasts help pin the median. p5–p95 (0.05–0.46) covers all past misses except 2019's.

### Evidence

- The November IPCA-15 was +0.22%, below all ~24 forecasts (median 0.36–0.37%). Food was +1.51% and transport −0.71% (released 26 Nov 2026; question text).
- October IPCA was +0.14%: energy −1.92% under the green flag, gasoline −0.56%, food +1.04% [5].
- ANEEL kept the green flag for November [5].
- Focus (13 Nov) put the November IPCA at 0.35% and December at 0.61% [2].
- Times Brasil (12 Nov) says utility tariffs and weather could pressure November and December inflation [6].
- Nov 2025 IPCA was 0.18% against an IPCA-15 of 0.20%. Black Friday discounts held down food and goods prices [3].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Focus survey median | 0.35% | 2026-11-13 | before the IPCA-15 |
| XP | 0.31% (from 0.42%) | ~2026-11-26 | after the IPCA-15; question text |
| Fecomércio-RS | 0.38% | before 2026-11-26 | question text |
| Kalshi / Public Brazil Nov inflation | no usable price found | 2026-11-30 | [7] |

### What would change my mind

- **Food in the last week of November.** Food-at-home ran +2% in the IPCA-15. If produce prices reversed (tomatoes after a 39% jump), the print falls toward 0.15. If beef and produce kept climbing, it moves toward 0.35+.
- **Electricity.** Whether the late-October tariff revisions add more in the full month than they did in the IPCA-15.

### Sources

1. Metaculus question 46847, text and criteria (cached in raw/metaculus-question-2026-11-30.json) — https://www.metaculus.com/questions/46847/ (accessed 2026-11-30)
2. Paraíba Business, "Focus reduz IPCA de 2026 para 5,11%" — https://paraibabusiness.com.br/focus-reduz-ipca-de-2026-para-511-e-eleva-o-de-2027-para-5/ (accessed 2026-11-30)
3. IBGE Agência de Notícias, "IPCA fica em 0,18% em novembro" (2025) — https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/45420-ipca-fica-em-0-18-em-novembro-2.html (accessed 2026-11-30)
4. IBGE Agência de Notícias, "IPCA foi de 0,39% em novembro" (2024; table includes Nov 2023 0.28%) — https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/42144-ipca-foi-de-0-39-em-novembro.html (accessed 2026-11-30)
5. SBT News, "Inflação desacelera para 0,14% em outubro, diz IBGE" — https://sbtnews.sbt.com.br/noticia/economia/inflacao-desacelera-para-0-14-em-outubro-diz-ibge (accessed 2026-11-30)
6. Times Brasil, tariffs and climate may pressure inflation — https://timesbrasil.com.br/brasil/economia-brasileira/tarifas-publicas-e-clima-podem-pressionar-inflacao-brasileira-e-ameacar-black-friday/ (accessed 2026-11-30)
7. Public.com, Brazil inflation rate in November market — https://public.com/prediction-markets/brazil-inflation-rate-in-november-whxy9z6 (accessed 2026-11-30)
8. IBGE Agência de Notícias, "IPCA-15 foi de 0,62% em novembro" (2024) — https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/41950-ipca-15-foi-de-0-62-em-novembro.html (accessed 2026-11-30)

**Question**: [What will Brazil's IPCA month-on-month inflation be for November 2026?](https://www.metaculus.com/questions/46847/)
**Date**: 2026-11-30
**Forecast**: Median 0.26%, IQR [0.18%, 0.34%]
**Thesis**: Anchored on the November IPCA-15 (+0.22%, released 26 Nov) and XP's post-preview call of 0.31%. Strong food prices and the late-October electricity tariff revisions push up; Black Friday discounts and falling fuel prices push down, as in most recent Novembers, when the full-month IPCA printed below the IPCA-15 (2023–2025 misses: −0.05, −0.23, −0.02 pp). The forecast is most sensitive to whether late-November food prices kept rising.

## Resolution — 2026-12-13

Resolved **0.36** (synced from the Metaculus API). The bot's forecast was 0.26 [0.18, 0.34]. Official spot peer score: +0.23.
