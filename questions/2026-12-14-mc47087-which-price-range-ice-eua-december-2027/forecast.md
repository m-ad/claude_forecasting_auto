# In which price range will the ICE EUA December 2027 futures settle on 24 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47087/ |
| **Tournament** | minibench — one shot, window 2026-12-14T12:04:42Z -> 2026-12-14T15:04:42Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-24 |
| **Status** | resolved |
| **Current forecast** | Median 22.0%, IQR [17.0%, 27.0%] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The bin holding the ICE Endex daily settlement of the EUA Dec-2027 future (CKZ27) for Thursday 24 Dec 2026, as shown with a trailing "s" on Barchart's CKZ27 price-history page. Bins are €2 wide from €80 to €92, with open-ended bins below €80 and at or above €92. The lower edge belongs to the bin. Last known settlement: €84.98 on Fri 11 Dec. The 24 Dec session settles early (13:50–14:00 CET). From the 14 Dec session to 24 Dec is 8 trading sessions (14, 15, 16, 17, 18, 21, 22, 23 Dec, then 24 Dec). On 10 Dec the Dec26–Dec27 spread was 85.28 − 82.22 = €3.06. The benchmark (Dec-26) was at about €80.5 on 14 Dec, which puts CKZ27 at about 80.5 + 3.0 ≈ **€83.5**. That is in the €82–84 bin, €0.5 below the €84 edge. A typical daily move of 2.5 % is about €2.1, roughly one bin a day.

### Outside view

I model the price as a random walk (no drift) from the latest level. EUA realised volatility runs 40–45 % a year, and at-the-money implied volatility has averaged about 50 % over the long run [5]. At 40 % a year over 8 sessions, the log standard deviation is ≈ 7.1 %, about €6. Big moves are common: CKZ27 fell 11 % in 5 sessions in November (94.22 → 83.09) [1]. With a standard deviation of €6 and €2 bins, no bin should get much more than ~18 %.

### Inside view

- **Centre: €83.5, not the €85 Friday settlement.** On the night of 11–12 Dec, the Environment Council talks on ETS reform (the EU Emissions Trading System) collapsed: Italy and Poland held a blocking minority [3][4]. The question background says ministers agreed a general approach; that is wrong. Monday's benchmark trades about −2.6 % [2]. Italy's main industry lobby, Confindustria, is calling for a price cap [7].
- **Other drivers lean bearish:** TTF gas is at a two-month low (~€73.5/MWh, 12 Dec) [6]; fund net longs are light (~23 m EUAs) [8]; primary auctions are expected to pause over the holidays.
- **Other drivers lean bullish:** gas storage is only 59 % full, so a cold snap could lift gas and carbon; the market rallied in a thin December 2024 [9]; the price is near November's lows.
- **Model** (`model.py`): Student-t on the log price, 4 degrees of freedom, standard deviation 7.2 %, centred at €83.5. I kept its output, rounded.

### Evidence

- CKZ27 settled €84.98 on 11 Dec; ICE last trade €84.90 [1].
- The benchmark closed €82.65 on 11 Dec [3] and traded at €80.45–80.52 on 14 Dec (−2.6 %) [2].
- EEX spot auctions cleared at €83.92 (3 Dec) and €83.37 (8 Dec) [10].
- ETS reform talks collapsed on 12 Dec. The file passes to the Lithuanian presidency, and the European Parliament (EP) plenary vote is postponed [3][4].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | 2026-12-14 | |
| Polymarket / Kalshi | none found | 2026-12-14 | |
| ABN AMRO | Q4 2026 average €86/t | in question text | |
| OPIS (Mark Lewis) | €75–90 range over six months, downside risk dominant | in question text | |

### What would change my mind

The 14 Dec close itself. My centre rests on an intraday read of Trading Economics' generic contract plus an assumed €3 calendar spread; if CKZ27 actually settles near €82 or €85, shift one bin. A cold snap that lifts TTF gas, or headlines of a price cap or reform restart, would fatten the tails.

### Sources

1. https://www.ice.com/products/197/EUA-Futures/data?marketId=6234062 (accessed 2026-12-14)
2. https://tradingeconomics.com/commodity/carbon (accessed 2026-12-14)
3. https://serbia-energy.eu/eu-ministers-stall-ets-reform-into-2027-as-carbon-holds-near-e82-65-t/ (accessed 2026-12-14)
4. https://gazewire.com/energy-climate/climate-tech/eu-carbon-market-reform-stalls-as-italy-poland-coalition-blocks-deal (accessed 2026-12-14)
5. https://www.nber.org/system/files/working_papers/w32937/w32937.pdf (accessed 2026-12-14)
6. https://serbia-energy.eu/market-news-roundup-cw50 (accessed 2026-12-14)
7. https://easternherald.com/2026/12/13/italy-confindustria-orsini-ets-carbon-market-price-cap/ (accessed 2026-12-14)
8. https://www.embapower.ro/2026/12/04/speculative-funds-bets-on-higher-carbon-prices-stabilise-following-a-sharp-decline-in-the-previous-week/ (accessed 2026-12-14)
9. https://www.cemnet.com/News/story/178475/eua-prices-driven-sharply-up-by-ttf-gas-and-contract-shift-limited-liquidity-in-december.html (accessed 2026-12-14)
10. https://www.tradingview.com/news/reuters.com,2026-12-08:newsml_APNBXWJW6:0-european-union-auctions-2-792-mln-spot-carbon-permits-at-83-37-eur-t/ (accessed 2026-12-14)

| Option | Probability |
|---|---|
| Less than €80.00 | 22.0% |
| €80.00 to less than €82.00 | 15.0% |
| €82.00 to less than €84.00 | 18.0% |
| €84.00 to less than €86.00 | 16.0% |
| €86.00 to less than €88.00 | 11.5% |
| €88.00 to less than €90.00 | 7.0% |
| €90.00 to less than €92.00 | 4.0% |
| €92.00 or more | 6.5% |

**Question**: [In which price range will the ICE EUA December 2027 futures settle on 24 December 2026?](https://www.metaculus.com/questions/47087/)
**Date**: 2026-12-14
**Forecast**: Median 22.0% (Less than €80.00), IQR [17.0%, 27.0%]
**Thesis**: CKZ27 settled at €84.98 on 11 Dec, but EU ETS reform talks collapsed on 12 Dec and the benchmark is down ~2.6% today, which puts CKZ27 near €83.5. Over 8 sessions at about 40% annual volatility (±€6, one standard deviation), the mass spreads across bins centred on €82–86, with a fat lower tail. The forecast is most sensitive to where CKZ27 actually settles today.

## Resolution — 2026-12-26

Resolved **€88.00 to less than €90.00** (synced from the Metaculus API). The bot's forecast was 0.22 [0.17, 0.27]. Official spot peer score: -23.87.
