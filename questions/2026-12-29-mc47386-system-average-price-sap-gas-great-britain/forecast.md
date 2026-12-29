# Will the System Average Price (SAP) of gas in Great Britain exceed 5.10 p/kWh on 7 January 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47386/ |
| **Tournament** | minibench — one shot, window 2026-12-29T04:28:55Z -> 2026-12-29T07:28:55Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 60.0%, IQR [51.0%, 68.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

YES if National Gas Transmission's first-published System Average Price (SAP, the average price of gas traded on the within-day market) for gas day 7 January 2027, a Thursday, is strictly above 5.10 p/kWh. At 29.3071 kWh per therm that is 149.5 p/therm. The fallback is the daily table at businessenergyexpert.com. The latest published value is 5.066 p/kWh for 27 December (148.5 p/therm), which is 0.034 p/kWh, or 0.7%, below the threshold. A typical daily move this month was about 2.4%, so the gap is smaller than one day's noise. The target is 11 gas days after that value.

### Outside view

The reference class is the change in a daily spot gas price over 11 days. The 30 published values from 28 November to 27 December give a daily standard deviation of 2.4%, or about 8% over 11 days. A walk with no drift from 5.066 finishes above 5.10 about 46% of the time.

Past turns of the year point in both directions, using weekly changes in the day-ahead price:

| Winter | Week to about 5 January | Following week |
|---|---|---|
| 2023/24 | +9.4% to 87.50 p/therm | -8.6% to 80.00 |
| 2024/25 | +8.0% to 124.23 | -7.4% to 115.05 |
| 2025/26 | not found | -7.5% to 73.20 |

These come from search summaries of Team Energy's weekly reviews. Prices rose into the new year and then gave it back, and 7 January falls between the two weeks.

### Inside view

- **The forward price sits above spot.** The UK benchmark was quoted at 158.77 p/therm on 28 December and 164.00 on 29 December, or 5.42 to 5.60 p/kWh. Another feed shows January at 156.99.
- **Spot trades at a discount to it.** Day-ahead gas was below the January contract by 1.7% on 1 December, 3.5% on 10 December, 5.6% on 21 December and 9.6% on 24 December (log differences). The gap widened as the weather turned mild and the holidays cut demand. I expect it to narrow to roughly 5% on a normal working day.
- **Simulation.** I assumed about 12% total uncertainty with fat tails. A front month of 159 to 162 p/therm and a 5% discount gives a median SAP of 5.16 to 5.26 and a 55% to 62% chance of exceeding 5.10. Across all the inputs I tried (155 to 165 p/therm, 3% to 8% discount) the range is 33% to 76%.
- **Weather trims this slightly.** The cold start to January is expected to give way to windier, less cold Atlantic weather at about the target date.

The final figure is 60%.

### Evidence

- SAP fell from 5.862 on 20 December to 4.847 on 25 December, then rose to 4.988 and 5.066 over the holiday weekend [1].
- On 24 December day-ahead gas settled at 149.00 p/therm and January at 164.04, with January near 162 the next morning [4].
- One feed lists day-ahead at 145.75 p/therm for 28 December. Its dates are inconsistent, so I gave it limited weight [3].
- The European benchmark (TTF) rose about 3% on 28 December on colder forecasts and was near €67/MWh on 29 December [5].
- The Met Office outlook for 2 to 11 January starts cold and showery, then brings Atlantic lows, stronger winds and temperatures recovering towards normal [6]. A 28 December report calls the cold snap short-lived [7].
- Supply is comfortable for now, with 13 US cargoes due in Britain over the two weeks from 22 December [8]. EU storage is only about 55% full, and tanker attacks around Hormuz continue [4][9].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | — | hidden — bot tournament |
| NBP front month | 158.77 to 164.00 p/therm (5.42 to 5.60 p/kWh) | 28–29 Dec | Trading Economics quote, not SAP |
| NBP January 2027 | 156.99 p/therm (5.36 p/kWh) | 28 Dec feed | month average, not one day |
| Kalshi / Polymarket | none found | 29 Dec | Kalshi lists TTF contracts, nothing on GB SAP |

### What would change my mind

- **The spot discount.** If it stays near 8% to 10% in January, SAP lands near or below 5.10 even with the front month at 160 p/therm, and the forecast drops to 45% to 50%.
- **Wind and temperature on 7 January.** A cold, still day would push the probability above 75%. A mild, windy one would push it below 45%.
- **Hormuz.** A new strike or a reopening could move the whole price curve by more than 10%.

### Sources

1. Business Energy Expert, daily SAP table — https://www.businessenergyexpert.com/market-data/wholesale-gas-prices (accessed 2026-12-29)
2. Trading Economics, UK natural gas — https://tradingeconomics.com/commodity/uk-natural-gas (accessed 2026-12-29)
3. Purely Energy, market data — https://www.purelyenergy.co.uk/tools/market-data (accessed 2026-12-29)
4. Prestige Business Solutions, 24 December report — https://www.prestigebusiness.energy/marketreports/energy-market-update24-dec2026 (accessed 2026-12-29)
5. Trading Economics, EU natural gas — https://tradingeconomics.com/commodity/eu-natural-gas (accessed 2026-12-29)
6. Met Office long-range forecast — https://weather.metoffice.gov.uk/long-range-forecast (accessed 2026-12-29)
7. Report on the UK cold snap, 28 December — https://www.ghanamma.com/2026/12/28/colder-air-to-return-to-uk-this-week-with-chances-for-snow/ (accessed 2026-12-29)
8. Catalyst, 22 December report — https://www.catalyst-commercial.co.uk/works/uk-energy-market-report-22-december-2026/ (accessed 2026-12-29)
9. CNBC on Iran and tanker attacks — https://www.cnbc.com/2026/12/29/us-trump-iran-war-oil.html (accessed 2026-12-29)
10. Team Energy, weekly review 6 January 2025 (read via search summary) — https://www.teamenergy.com/discover/uk-wholesale-electricity-prices-category/energy-wholesale-market-review-6-january-2025/ (accessed 2026-12-29)

**Question**: [Will the System Average Price (SAP) of gas in Great Britain exceed 5.10 p/kWh on 7 January 2027?](https://www.metaculus.com/questions/47386/)
**Date**: 2026-12-29
**Forecast**: Median 60.0%, IQR [51.0%, 68.0%]
**Thesis**: SAP was 5.066 p/kWh on 27 December, just under the 5.10 threshold, and a driftless walk gives about 46%. The NBP front month at roughly 159 to 164 p/therm implies a higher working-day price in January even after a typical 5% spot discount. The forecast is most sensitive to whether that discount narrows after the holidays.
