# Will Norse Atlantic ASA's (OSE: NORSE) closing share price on 11 December 2026 be at or above NOK 0.020?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46875/ |
| **Tournament** | minibench — one shot, window 2026-12-01T06:45:43Z -> 2026-12-01T09:45:43Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-01 / 2026-12-01 / 2026-12-12 |
| **Status** | resolved |
| **Current forecast** | Median 65.0%, IQR [50.0%, 78.0%] (v1, 2026-12-01) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-01

### What resolves YES

YES if NORSE's official Euronext Oslo closing price for the 11 Dec 2026 session is ≥ NOK 0.020; the fallback source is Yahoo Finance. **Fine print:** if trading is suspended or the shares are delisted so that no 11 Dec close is published, the question resolves on the most recent close published before trading stopped. The arithmetic: the last close is NOK 0.0237 (30 Nov), which is 18.5% above the threshold. That close came **before** the listed parent filed for bankruptcy at 19:58 CET that evening. So there are two paths. (a) If Oslo Børs suspends NORSE before any trade on 1 Dec and the suspension holds until delisting, the fallback gives 0.0237, which already resolves **YES**. (b) If the shares keep trading after the parent's bankruptcy filing, they are an equity claim on a bankrupt holding company. It is very unlikely to close at ≥ 2 øre (NOK 0.02) when it already traded down to 0.7–1.06 øre on the subsidiary's filing (27 Nov). That path is almost surely **NO**.

### Outside view

The question is really about one thing: does Oslo Børs suspend trading when a listed company files for bankruptcy? Recent Oslo precedents all point to suspension: Flyr (it announced bankruptcy on the evening of 31 Jan 2023 and asked for a suspension, which ran from 1 Feb until removal on 14 Feb with no resumption), Circa Group (2024, suspended the same day) and TECO 2030 (Dec 2024, suspended on the company's announcement). I found no counter-example within the time I had, though my search was short (n≈3–4). Base rate for suspension: about 70–80%. If shares do keep trading after a parent bankruptcy, the base rate for them closing above the last pre-filing price is under 10%.

### Inside view

- The parent filed at Agder tingrett (the district court) on the evening of 30 Nov, after the 0.0237 close [1][2][3]. That fixes the reference close on the YES side of the threshold.
- On 27 Nov, when only the operating subsidiary filed, Oslo Børs halted NORSE for just a few minutes and trading resumed [4]. The exchange had already put the stock in the Recovery Box, its segment for shares that may keep trading despite highly uncertain pricing. That is the main reason this is not ~85%: the exchange may let the stock trade on with a warning. In that case the first trade on 1 Dec would likely be well under 2 øre.
- When I checked, around 08:10 CET on 1 Dec, Euronext showed no suspension notice yet [5]. That is still before the open, and Oslo notices usually come out shortly before 09:00 CET, so this is weak evidence either way.
- Model: P(suspended before any trade, and it holds) ≈ 0.68 × P(YES|suspension) 0.93 (risk that the resolver misreads or a suspension is lifted) + P(trading continues or is suspended late) 0.32 × P(YES) 0.07 ≈ **0.65**.

### Evidence

- 30 Nov 2026, 19:58 CET: "Norse Atlantic ASA: Filing for bankruptcy". The board filed for oppbud (voluntary bankruptcy) at Agder tingrett, having found no source of enough liquidity [1][2][3].
- 30 Nov close NOK 0.0237 (range 0.0121–0.0271); 27 Nov close 0.0106 (question text, [7]).
- 27 Nov: trading halted about 1 minute after the open, then resumed around 09:05 CET; the stock traded as low as 0.7 øre [4].
- Flyr (2023): bankruptcy announced the evening before, suspended the next day, delisted after the estate consented [6].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-01 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-01 | no market on NORSE |

### What would change my mind

- An Oslo Børs "trading suspension" notice for NORSE on 1 Dec before the open would mean ~90% YES. If NORSE trades normally at the open on 1 Dec (Recovery Box), it would mean ~5% YES.
- A suspension that is later lifted so trading resumes before 11 Dec, or a resolver that reads a missing 11/12 row as NO.

### Sources

1. Euronext company news list for NORSE: https://live.euronext.com/en/listview/company-press-release/254218 (accessed 2026-12-01)
2. E24, "Norse begjærer konkurs": https://e24.no/boers-og-finans/i/g3Wwv1/norse-redning-gikk-i-vasken-konsernet-begjaerer-oppbud (accessed 2026-12-01)
3. OSLOAIRPORTS.COM, "Ingen redning for Norse: Morselskapet begjærer oppbud": http://www.osloairports.com/2026/11/ingen-redning-for-norse-morselskapet.html (accessed 2026-12-01)
4. Nettavisen, "Norse Atlantic-aksjen stuper 72 prosent etter konkursbeskjeden": https://www.nettavisen.no/norse/konkurs/aksjer/norse-atlantic-aksjen-stuper-72-prosent-etter-konkursbeskjeden/s/80-95-287663 (accessed 2026-12-01; search snippet only)
5. Euronext NORSE quote page: https://live.euronext.com/en/product/equities/NO0012885252-XOSL (accessed 2026-12-01)
6. Oslo Børs, Flyr start of delisting: https://live.euronext.com/en/products/equities/company-news/2023-02-10-start-delisting (accessed 2026-12-01; search snippet only)
7. Investing.com, "Norse Atlantic shares rebound 23% after flight halt": https://www.investing.com/news/stock-market-news/norse-atlantic-shares-fall-18-as-flight-halt-raises-bankruptcy-risk-5052227 (accessed 2026-12-01; search snippet only)

**Question**: [Will Norse Atlantic ASA's (OSE: NORSE) closing share price on 11 December 2026 be at or above NOK 0.020?](https://www.metaculus.com/questions/46875/)
**Date**: 2026-12-01
**Forecast**: Median 65.0%, IQR [50.0%, 78.0%]
**Thesis**: The listed parent filed for bankruptcy after the 30 Nov close of NOK 0.0237, above the threshold. Oslo Børs usually suspends shares on a bankruptcy filing (Flyr, Circa, TECO 2030), and under the fine print a suspension would freeze resolution at that close, giving YES. The forecast hinges on whether the exchange suspends NORSE before it trades again, rather than letting it trade on in the Recovery Box, where it would almost surely close under 2 øre.

## Resolution — 2026-12-13

Resolved **yes** (synced from the Metaculus API). The bot's forecast was 65.0% [50.0%, 78.0%]. Official spot peer score: +55.39.
