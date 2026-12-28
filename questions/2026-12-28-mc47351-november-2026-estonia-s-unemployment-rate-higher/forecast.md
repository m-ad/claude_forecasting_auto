# In November 2026, will Estonia's unemployment rate be higher than France's?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47351/ |
| **Tournament** | minibench — one shot, window 2026-12-28T05:33:37Z -> 2026-12-28T08:33:37Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-07 |
| **Status** | closed |
| **Current forecast** | Median 15.0%, IQR [9.0%, 23.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

YES if Eurostat's monthly dataset une_rt_m (seasonally adjusted, total, % of the labour force), as published on 7 January 2027, shows a November 2026 rate for Estonia (EE) **strictly higher** than for France (FR). A tie is No, and later revisions do not count. The last published month is October 2026: EE 8.2, FR 8.3 [1][2]. The target is one month ahead. The gap is -0.1 percentage points (pp) and YES needs at least +0.1, so Estonia must gain **0.2 pp on France**. If France stays at 8.3, Estonia must print 8.4 or more. The November cells were still empty in the dataset (last updated 22 December) [1].

### Outside view

- **Estonian monthly changes, 2018 to October 2026 (n = 105, current data):** the change was +0.2 or more in 35% of months. The mean absolute change is 0.30 pp. France moves by about 0.1 pp.
- **First prints compared with the previous release's first print:** the EE-FR gap changed by -0.4 (Nov 2025), -0.6 (Dec), 0.0 (Jan 2026), then -1.1 (Apr), +0.1 (May), +0.2 (Jun), +0.2 (Jul), +1.2 (Aug), -0.3 (Sep) and +0.4 (Oct). That is +0.2 or more in 4 of 10 cases, during a year when Estonian unemployment was rising. February and March 2026 are left out because I did not retrieve the February first print [2][4][5].
- A simulation from these changes with no drift gives about 36% YES and 10% tie. I start from **about 33%**.

### Inside view

**How Estonia's number is built matters most.** Eurostat publishes a three-month average of labour force survey months under the middle month, and the last of the three is a nowcast (an estimate made before the data exist) [3]. October's 8.2 therefore covers September, October and a guessed November. On 7 January the actual November survey month should replace that guess, so October is revised and November is printed close to the revised October level. In the 2026 releases I have, a new month's first print was within 0.2 pp of the month before it.

**The averages imply an August spike that is now dropping out.** July's average (June to August) was 1.0 pp above June's (May to July), so August alone was about 3 pp above May. The averages for July, August and September all contain August. October's does not. Backing out single months with a statistical model gives roughly 9.7% for August, 7.6% for September and 7.1% for October. These are my estimates, not published figures. For October to hold at 8.2, November alone would have to be near 10%.

**How far I trust this.** Taken at face value, the model puts revised October near 7.4 and YES near 1%. In a backtest on 75 months its predicted changes had a correlation of only 0.4 with actual ones, and about 60% of the predicted move materialised (remaining error 0.34 pp). The backtest uses revised data and full-sample parameters, which flatters it. Shrinking the signal accordingly puts Estonia's November print near 7.8, with YES at about 8%. I blend that with the 33% starting point, because the decomposition is indirect and Estonian revisions have reached 1.0 pp, and settle at **15%**.

**France** looks flat: INSEE, the French statistics office, forecasts 8.3% for Q4 2026 after 8.2% in Q3 [6]. A print of 8.2 to 8.4 is likely, which gives Estonia little help.

### Evidence

- 2 December release, July to October: EE 7.9, 7.9, 8.1, 8.2; FR 8.3, 8.2, 8.3, 8.3. France's September figure was revised down from 8.5 [2][4].
- First revisions of Estonia's newest month, March to September 2026: -0.6, +0.1, +0.2, +0.3, +1.0, -0.2, +0.1 pp [2][4][5].
- Statistics Estonia's survey rate was 7.9% in Q3 2026, up from 6.6% in Q2 [7].
- Registered unemployment in Estonia was about 37,890 in November against 37,570 in October [8]. The register is not an input to Eurostat's Estonian figure.
- Employers gave collective redundancy notices covering 981 people in November [9]. Notice periods mean most would not yet count as unemployed in November (my inference), so I made no adjustment for this.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden | 2026-12-28 | hidden — bot tournament |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | no matching market |
| INSEE | France 8.3% in Q4 2026, 8.4% in Q1 2027 | 2026-12-16 | quarterly rate, not the Eurostat monthly series [6] |

### What would change my mind

- Evidence that Estonia's November survey month was close to 10%, or that Eurostat's average does not work as described. Either would remove the main reason for being below the base rate.
- A French print of 8.1 or lower, which would let Estonia win without rising.

### Sources

1. Eurostat API, une_rt_m, EE and FR: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/une_rt_m?format=JSON&lang=EN&sex=T&age=TOTAL&unit=PC_ACT&s_adj=SA&geo=EE&geo=FR&sinceTimePeriod=2025-01 (accessed 2026-12-28)
2. Eurostat release, 2 December 2026: https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-02122026-ap (accessed 2026-12-28)
3. Eurostat metadata for une_rt_m, section 18.5: https://ec.europa.eu/eurostat/cache/metadata/en/une_rt_m_esms.htm (accessed 2026-12-28)
4. Eurostat release, 30 October 2026: https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-30102026-bp (accessed 2026-12-28)
5. Earlier Eurostat releases, December 2025 to October 2026, for example 8 January 2026: https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-08012026-ap (accessed 2026-12-28)
6. INSEE, Note de conjoncture, December 2026, pp. 37-38: https://www.insee.fr/fr/statistiques/fichier/9204521/ndc-dec-2026.pdf (accessed 2026-12-28)
7. Statistics Estonia, Q3 2026 unemployment: https://stat.ee/en/news/the-unemployment-rate-was-79-in-the-third-quarter (accessed 2026-12-28)
8. Trading Economics, Estonia unemployed persons (secondary source): https://tradingeconomics.com/estonia/unemployed-persons (accessed 2026-12-28)
9. ERR News on layoffs: https://news.err.ee/1610230621/christmas-layoff-wave-hits-estonia-with-over-1-200-jobs-cut-since-november (accessed 2026-12-28)

**Question**: [In November 2026, will Estonia's unemployment rate be higher than France's?](https://www.metaculus.com/questions/47351/)
**Date**: 2026-12-28
**Forecast**: Median 15.0%, IQR [9.0%, 23.0%]
**Thesis**: Estonia (8.2) must gain 0.2 pp on France (8.3) in one month, which happens about a third of the time. Estonia's figure is a three-month average, and an apparent August spike is leaving the window, so a downward revision is more likely than a further rise. The forecast is most sensitive to Estonia's unpublished November survey month.
