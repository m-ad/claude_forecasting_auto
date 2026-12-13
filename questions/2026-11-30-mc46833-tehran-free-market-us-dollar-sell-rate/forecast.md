# What will the Tehran free-market US dollar sell rate be, in rials, on 10 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46833/ |
| **Tournament** | minibench — one shot, window 2026-11-30T17:48:53Z -> 2026-11-30T20:48:53Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-11 |
| **Status** | resolved |
| **Current forecast** | Median 3,050,000, IQR [2,950,000, 3,180,000] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

The answer is the US-dollar price that Alanchand's daily archive (https://alanchand.com/en/currencies-price/archive/usd) lists for **10 December 2026**, in rials. The archive shows **one price per day**; I fetched it on 30 Nov and found no separate buy/sell columns, so that single number is the answer [1]. Values in toman are multiplied by 10. If the market is quoted in redenominated rials, the question is annulled. The archive's last row is 29 Nov at 3,034,000 IRR, and its "Today" header read 2,985,000 on 30 Nov [1]. The question text cites 2,992,000 sell and an all-time high of 3,052,000. Those are live quotes, not archive values: the archive has 3,034,000 for 29 Nov. **Arithmetic:** 10 Dec is 10 calendar days after the latest value, about 2,990,000. A 10-day move of ±5% spans 2.84M to 3.14M. The question's range is 2.3M–4.3M, open at both ends.

### Outside view

This is a random walk from the last value with an upward drift.
- **Drift:** in 2026 the rate went from about 1,351,000 (1 Jan) to about 2,990,000 (30 Nov). That is about +2.4% per 10 days (model.py).
- **Volatility:** from the archive for 31 Oct–29 Nov, the daily log-change standard deviation is 1.4%, which is about 4.4% over 10 days if moves are independent. Regime shifts make the real spread wider.
- **Past misses of the "last value" predictor**, as 10-day changes in the archive [1]:
  - 31 Oct → 10 Nov: −3.7%
  - 9 Nov → 19 Nov: +2.5%
  - 13 Nov → 23 Nov: +0.9%
  - 19 Nov → 29 Nov: +11.8%
- **Earlier episodes** from news reports:
  - 2 Sep → 29 Sep: about +14% (2.2M → 2.5M) [3]
  - after the October central-bank cash-dollar offer, roughly flat to slightly down for about three weeks (2.70–2.74M in early November) [1][4]

### Inside view

- **Upside:** momentum is strong, with +11.8% over the last 10 days.
- **Upward drivers, all ongoing:** the war (month 10), the US naval blockade of oil exports, exchange-house sanctions, and CPI inflation of about 88.7% year on year [5]. Analysts expect continued weakness unless a deal is reached [6].
- **Downside:**
  - the 30 Nov dip from the high (archive 3,034,000 on 29 Nov → about 2,985,000–2,992,000 on 30 Nov);
  - the Central Bank of Iran says it is ready to intervene, and its October $2 billion cash offer held the rate flat for about three weeks [4];
  - past crackdowns on dealers [7].

  These make a short pullback plausible. No ceasefire or deal news appears imminent; talks are stalled [8].
- **Model:** start 2,990,000, drift +2%, Student-t (df 4) with a 10-day scale of 6.5%. Result: p25 2.95M, p50 3.05M, p75 3.16M, p5 2.77M, p95 3.36M.
- **Final adjustment:** I widened the upper tail because the recent misses are skewed upward (two of the six were +12–14%), giving p90 3.33M and p95 3.44M.

### Evidence

- **Alanchand archive** (fetched 30 Nov) [1]:
  - 31 Oct: 2,716,000
  - 10 Nov: 2,616,000
  - 19 Nov: 2,714,000
  - 23 Nov: 2,747,000
  - 24 Nov: 2,849,000
  - 25 Nov: 2,951,000
  - 28 Nov: 2,999,000
  - 29 Nov: 3,034,000
  - "Today" on 30 Nov: 2,985,000
- Bonbast, per the question text: 298,500 toman (2,985,000 rials) on 30 Nov.
- **Earlier levels:** 2.2M on 2 Sep and above 2.5M on 29 Sep (AP via PBS) [3]. In October the central bank offered up to $2 billion in cash dollars when the rate was near 2.7M (Iran International) [4].
- **Inflation:** October CPI was 88.7% year on year, per the Statistical Center of Iran as reported by NCRI, a secondary source [5].
- **Diplomacy:** Rubio called Iran's demands "unacceptable"; only indirect talks continue (CBS live blog, undated) [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-11-30 | — |
| Polymarket "USD x Iranian rials end of December" (Bonbast, 31 Dec) | 3.0–3.5M bracket led at 28% | 2026-09-29 (stale) | ~$54K volume; no current price found [2] |

### What would change my mind

- **Downward:** a ceasefire or deal breakthrough, or a large, credible central-bank dollar injection. Either could take the rate back to 2.7–2.8M within days.
- **Upward:** new escalation or panic buying, which would push it toward 3.3M+.
- **Source risk:** the archive's daily value may lag the live quote, or use a different time of day. That adds noise of about 1–2%.

### Sources

1. https://alanchand.com/en/currencies-price/archive/usd (accessed 2026-11-30)
2. https://predscope.com/event/usd-x-iranian-rials-end-of-december (accessed 2026-11-30)
3. https://www.pbs.org/newshour/amp/world/irans-currency-hits-a-new-record-low-as-war-erodes-the-countrys-economic-stability (accessed 2026-11-30)
4. https://www.iranintl.com/en/202610076990 (accessed 2026-11-30)
5. https://www.ncr-iran.org/en/news/economy/irans-inflation-hits-88-7-as-officials-warn-of-job-losses-winter-shortages-and-social-unrest/ (accessed 2026-11-30)
6. https://gulfnews.com/business/banking/iranian-rial-in-free-fall-how-future-looks-for-the-currency-economy-1.500406283 (accessed 2026-11-30)
7. https://english.aawsat.com/node/1462326 (accessed 2026-11-30)
8. https://cbsnews.com/live-updates/iran-war-trump-us-ceasefire-talks-ongoing (accessed 2026-11-30)

**Question**: [What will the Tehran free-market US dollar sell rate be, in rials, on 10 December 2026?](https://www.metaculus.com/questions/46833/)
**Date**: 2026-11-30
**Forecast**: Median 3,050,000 IRR, IQR [2,950,000 IRR, 3,180,000 IRR]
**Thesis**: The forecast is a random walk from Alanchand's latest value of about 2.99M, plus the 2026 drift of about +2.4% per 10 days, with fat tails taken from the archive's recent 10-day moves (−4% to +12%). The war, the blockade and inflation of about 89% keep the risk skewed upward. Central-bank intervention or any deal news is the main path to a pullback below 2.9M.

## Resolution — 2026-12-13

Resolved **2939000.0** (synced from the Metaculus API). The bot's forecast was 3,050,000 [2,950,000, 3,180,000]. Official spot peer score: +18.93.
