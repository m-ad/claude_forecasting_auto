# What will Argentina's dólar blue sell rate be on December 11, 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46877/ |
| **Tournament** | minibench — one shot, window 2026-12-01T07:18:34Z -> 2026-12-01T10:18:34Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-12 |
| **Status** | resolved |
| **Current forecast** | Median 1700, IQR [1665, 1740] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

This is a numeric question. It resolves to the "Cierre" (close) value for **11 December 2026** in Rava Bursátil's Q4-2026 dólar blue history table. That value equals the blue *venta* (sell) quote. If Rava has no value, the fallback is dolarhistorico.com's Venta for 11/12/2026, then the latest value dated 10 or 11 Dec. The range is 1,550–1,900 ARS, open at both ends.

The latest value on the source is Cierre **1,695 for 30/11/2026** (the rows for 27–29/11 also show 1,695; accessed 2026-12-01). From Monday 30 Nov to Friday 11 Dec there are 9 trading sessions: 1, 2, 3, 4, 7, 9, 10 and 11 Dec, plus 30 Nov itself. 8 Dec is a holiday, so that leaves **8 new sessions** after the last close.

Quotes move on a 5-peso grid, and a typical day moves 0–35 ARS. The run from 10 to 25 Nov added 155 ARS in 11 sessions.

### Outside view

The reference value is the last close, 1,695, carried forward 8 sessions.

- **Volatility:** Cronista puts the blue's annualised volatility at about 18–21%, or about 1.2% per day [6]. Over 8 sessions that gives a standard deviation of about 3.4%, roughly 55 ARS. Returns are fat-tailed: the blue moves in jumps and then sits flat for several days.
- **Past 8–9-session changes**, using the last value as predictor (from Rava [1][2]):

| Start | Value | ~9 sessions later | Value | Change |
|---|---|---|---|---|
| 1 Nov 2026 | 1,565 | 12 Nov | 1,565 | 0 |
| 10 Nov 2026 | 1,555 | 20 Nov | 1,675 | +120 (+7.7%) |
| 16 Nov 2026 | 1,600 | 26 Nov | 1,700 | +100 (+6.3%) |
| 19 Nov 2026 | 1,640 | 30 Nov | 1,695 | +55 |

  October 2026 as a whole moved +0.6%.
- **December seasonality:** the blue rose 9.8% over December 2024 and 5.9% over December 2025 (range 1,430–1,540) [4].

The misses lean upward, but they come from the strongest month of the year.

### Inside view

Arguments for upside:

- December demand for dollars, as the year-end bonus (aguinaldo) and holidays put pesos in people's hands [4].
- Country risk at a 15-month high, around 1,100–1,200 basis points [7].
- Economists arguing that the peso still has to depreciate.

Arguments for downside or flat:

- The nine-session rally stalled from 26 to 30 Nov: 1,710 → 1,700 → 1,695.
- The blue (1,695) now sits *above* the MEP rate (about 1,658, per the question text), which is unusual and invites some arbitrage back down.
- The official retail rate is 1,625.
- An IMF Board approval of the third review, expected in early December (~US$900m), would calm the market [5].
- In October the gap to the official rate was about 1% [5], so the blue can fall back toward the official rate.

Net: I put the median slightly above the last value, at 1,700. The distribution is right-skewed because a second leg of the November run fits the seasonal pattern. The IQR is ±~38, which contains about half of the past misses. p5–p95 runs from 1,600 to 1,820, which covers the +120 case and a ~5.5% drop.

| p5 | p10 | p25 | p50 | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 1,600 | 1,628 | 1,665 | 1,700 | 1,740 | 1,785 | 1,820 |

### Evidence

- Rava, 30/11/2026: blue Cierre 1,695; 26/11: 1,700; 25/11 peak close: 1,710; 10/11: 1,555 (accessed 2026-12-01) [1][2].
- dolarhoy.com, 18 Nov 2026: blue at a nominal record of 1,605. iProUP, 19 Nov: blue 1,640, CCL 1,735.58 [3].
- Forbes Argentina, 27 Oct 2026: staff-level agreement on the third review; Board expected in early December; ~US$900m [5].
- Seasonality: December 2024 +9.8%; December 2025 +5.9% [4].
- No news yet about the blue on 1 Dec 2026 (searched 2026-12-01).

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-01 | — |
| Polymarket, official wholesale rate at end-2026 | snapshots inconsistent | 2026-12-01 | covers the official rate, not the blue; thin volume (~$21.5k) |
| Kalshi / Manifold | none found | 2026-12-01 | — |

### What would change my mind

- **Upside:** a renewed run, such as the IMF Board vote slipping, country risk passing 1,200 bp, or a change to the FX band. Any of these would put 1,750–1,850 in play.
- **Downside:** a quick IMF approval plus aguinaldo peso demand pulling the blue back under the MEP rate, toward 1,620–1,650.

### Sources

1. https://www.rava.com/cotizaciones/historico/dolar-blue/2026/Q4/ (accessed 2026-12-01)
2. https://www.rava.com/cotizaciones/historico/dolar-blue/2026/11/ (accessed 2026-12-01)
3. https://dolarhoy.com/dolar/el-dolar-blue-cerro-en-1-605-un-record-nominal-y-la-brecha-llega-a-su-pico-en-dos-meses-2026111812160 ; https://www.iproup.com/finanzas/73282-precio-dolar-hoy-a-cuanto-cerro-el-billete-este-jueves-19-de-noviembre (accessed 2026-12-01; search snippets)
4. https://www.rava.com/cotizaciones/historico/dolar-blue/2025/12 ; https://www.bloomberglinea.com/latinoamerica/argentina/a-que-se-debe-la-suba-del-dolar-blue-el-mep-y-el-ccl-en-argentina-este-diciembre-2024/ (accessed 2026-12-01; search snippets)
5. https://www.forbesargentina.com/money/el-fmi-alcanzo-acuerdo-tecnico-argentina-tercera-revision-espera-aval-girar-us-900-millones-n101221 (accessed 2026-12-01; search snippet)
6. https://www.cronista.com/tema/volatilidad/ (accessed 2026-12-01; search snippet)
7. https://www.cronista.com/finanzas-mercados/fuerte-castigo-a-los-bonos-acciones-y-adr-el-riesgo-pais-supero-los-1200-puntos (accessed 2026-12-01; undated search snippet)
8. https://polymarket.com/event/argentina-official-usd-exchange-rate-end-of-2026-higher-brackets (accessed 2026-12-01; search snippet)

**Question**: [What will Argentina's dólar blue sell rate be on December 11, 2026?](https://www.metaculus.com/questions/46877/)
**Date**: 2026-12-01
**Forecast**: Median 1700 ARS, IQR [1665 ARS, 1740 ARS]
**Thesis**: The forecast takes the last Rava close (1,695 on 30 Nov) forward 8 sessions, with an 8-session standard deviation of about 3.4% and fat tails. The November rally stalled with the blue above the MEP rate, while December seasonality and high country risk skew the risk upward. The forecast is most sensitive to whether the IMF Board approval arrives quickly or the November run resumes.

## Resolution — 2026-12-13

Resolved **1680.0** (synced from the Metaculus API). The bot's forecast was 1700 [1665, 1740]. Official spot peer score: +5.68.
