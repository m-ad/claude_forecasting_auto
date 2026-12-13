# What will Bolivia's official exchange rate (BCB TCO, Bs/USD) be on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46844/ |
| **Tournament** | minibench — one shot, window 2026-11-30T19:35:32Z -> 2026-11-30T22:35:32Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 11.96, IQR [11.84, 12.08] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The question resolves to the BCB's Tipo de Cambio Oficial (TCO, Bs per USD, two decimals) whose *vigencia* covers Friday 11 December 2026, normally the quote with cut-off Thursday 10 December, as shown on bcb.gob.bo [1]. Latest value: **11.90** (cut-off Fri 27 Nov, in force 28–30 Nov) [1]. Business-day cut-offs from 30 Nov to 10 Dec inclusive: 30 Nov, 1, 2, 3, 4, 7, 8, 9, 10 Dec = **9 daily fixings** between the last known value and the resolving one (8 December, Immaculate Conception, is not a Bolivian bank holiday as far as I know; if a holiday intervenes, one fewer fixing). Range is 11.50–12.30 with open bounds; mass beyond either bound is allowed.

### Outside view

Random walk from the last value 11.90. Under the float the TCO has moved Bs 0.03–0.15 per day, with direction changes; observed 9-business-day changes in Oct–Nov ranged roughly −0.30 (12.09 on 1–3 Nov → 11.75 on 10 Nov... and 11.68 on 19 Nov) to +0.22 (11.68 → 11.90, 19–27 Nov) [1][3]. September showed a larger excursion to 12.26–12.58 [4][5], so the tail above 12.3 is real. Fewer than three clean predictor-vs-outcome cases; a 9-day standard deviation of about 0.18 Bs with fat tails is my estimate.

### Inside view

- Momentum: eight sessions rising, 11.68 → 11.90 (19–27 Nov) [1].
- Parallel P2P dollar at ~12.00–12.06 (question text), about 1% above official: a mild pull upward.
- December seasonality: aguinaldo (Christmas bonus) liquidity and year-end import demand historically raise dollar demand [6][7]; monthly inflation 2.07% (question text) keeps nominal depreciation pressure.
- Downside: a second IMF disbursement expected Nov–Dec [8], BCB's power to sell dollars to smooth volatility (RD 117/2026) [9], USD 438m being returned to banks from 13 Nov [9].
Net: median shifted from 11.90 to **11.96**, slightly right-skewed.

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Bs/USD | 11.62 | 11.70 | 11.84 | 11.96 | 12.08 | 12.22 | 12.33 |

### Evidence

- BCB TCO 11.90 in force 28–30 Nov (cut-off 27 Nov); daily: 11.70 (17 Nov), 11.75, 11.68, 11.75, 11.78 (24), 11.83, 11.86, 11.85, 11.90 [1] (accessed 2026-11-30).
- TCO 12.06 on 4 Nov 2026 (aggregator, secondary) [3]; 11.84 on 23 Oct, "tendencia al alza" [4]; 12.26 on 2 Sep and 12.58 at cut-off 4 Sep (regime high) [5].
- IMF EFF USD 1.9bn approved 2 Oct; USD 211m first tranche; second expected Nov–Dec [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Polymarket / Kalshi / Manifold | none found | 2026-11-30 | |
| P2P parallel dollar | ~12.00–12.06 | late Nov 2026 | from question background; not independently verified |

### What would change my mind

A fresh leg up like September's (parallel pulling away above 12.2) would push the outcome to 12.2–12.5; a large IMF tranche or BCB dollar sales could push it back to the 11.6–11.75 floor seen mid-November.

### Sources

1. https://www.bcb.gob.bo/bcb_tco_publico_ultima_cotizacion.php (accessed 2026-11-30)
2. https://www.bcb.gob.bo/tiposDeCambioHistorico/pdf.php?anio=2026 (accessed 2026-11-30; fetch failed)
3. https://allratestoday.com/es/central-bank-rates-api/bcbol/ (accessed 2026-11-30)
4. https://correodelsur.com/economia/20261023/el-dolar-oficial-mantiene-su-tendencia-al-alza.html (accessed 2026-11-30)
5. https://correodelsur.com/economia/20260901/el-dolar-sube-a-bs-12-26-el-valor-mas-alto-desde-el-inicio-del-regimen-cambiario-flexible.html (accessed 2026-11-30)
6. https://correodelsur.com/economia/20240905/dolar-sigue-estable-pero-temen-alza-a-fin-de-ano.html (accessed 2026-11-30)
7. https://eju.tv/?p=5078690 (accessed 2026-11-30)
8. https://www.imf.org/en/news/articles/2026/10/02/pr26317-bolivia-imf-approves-36-month-eff-arrangement (accessed 2026-11-30)
9. https://www.bcb.gob.bo/webdocs/files_noticias/NP%2027-13%20NOVIEMBRE.pdf (accessed 2026-11-30)

**Question**: [What will Bolivia's official exchange rate (BCB TCO, Bs/USD) be on December 11, 2026?](https://www.metaculus.com/questions/46844/)
**Date**: 2026-11-30
**Forecast**: Median 11.96 Bs/USD, IQR [11.84, 12.08]
**Thesis**: A random walk from the latest TCO of 11.90 (BCB, cut-off 27 Nov) over nine daily fixings, nudged up by an eight-session rising streak, a parallel rate ~1% above official and December dollar demand, and held back by expected IMF inflows and BCB smoothing. The result is most sensitive to whether a September-style surge toward 12.3–12.6 repeats.

## Resolution — 2026-12-13

Resolved **12.0** (synced from the Metaculus API). The bot's forecast was 11.96 [11.84, 12.08]. Official spot peer score: +13.72.
