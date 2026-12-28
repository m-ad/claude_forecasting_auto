# Will total UK retail footfall in December 2026 fall by at least 4.0% year-on-year?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47357/ |
| **Tournament** | minibench — one shot, window 2026-12-28T06:33:18Z -> 2026-12-28T09:33:18Z |
| **Type** | binary |
| **Opened / Closes / Resolves** | 2026-12-28 / 2026-12-28 / 2027-01-08 |
| **Status** | closed |
| **Current forecast** | Median 71.0%, IQR [60.0%, 80.0%] (v1, 2026-12-28) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-28

### What resolves YES

The first-published headline "Total UK footfall" year-on-year change for December 2026 in the BRC-Sensormatic Footfall Monitor, due 8 January 2027, must be −4.0% or lower. A published −4.0% counts as YES and −3.9% as NO. The last published period is 1–28 November 2026 (−4.0%), so December is the next release, one period ahead. It should cover five weeks, about 29 November 2026 to 2 January 2027 (my inference from last year's 30 November to 3 January). The latest value sits exactly on the threshold, and monthly moves are typically 1–3 points. About four of the five weeks have already happened.

### Outside view

- The reference class is the monthly BRC total. Of the ten 2026 months found (February is missing), three were −4.0% or lower: April (−10.7%, Easter-affected), October (−4.7%) and November (−4.0%).
- November is a noisy guide to December. The December-minus-November change was −4.3 points in 2023, +2.3 in 2024 and −2.1 in 2025 (the 2023 figures come from search summaries). 2022 (+11.4) is distorted by the pandemic base.
- Starting from about −4.0% to −4.3% with that noise, the prior is close to 50%.

### Inside view

- **Up:** Sensormatic, which supplies the BRC data, said on 27 December that only one day in December so far (8 December) had beaten 2025. With 27 of about 28 days down, the average fall to date is probably near 5%.
- **Down:** the published days are mostly peak days and overstate the month. In December 2025 six published days averaged about −6.6%, yet the month came in at −2.9%. The five published days this year average −5.9%.
- **Unknown:** no reading exists for 27 December to 2 January. The base is tough, since the BRC said the week after Christmas 2025 was the only one with a significant uplift. Against that, 28 December is an extra bank holiday this year, which should help.
- A simple simulation (`model.py`), whose inputs are my judgement, gives a median near −4.7% and a 68% chance of −4.0% or lower. I go slightly higher because the tough last-week base is only partly reflected in it.

### Evidence

| Sensormatic, year-on-year | Total | High street |
|---|---|---|
| Sat 12 Dec 2026 | −7.8% | −10.6% |
| Sun 13 Dec 2026 | −2.7% | −2.8% |
| Sat 19 Dec 2026 | −6.5% | −8.9% |
| Wed 23 Dec 2026 | −5.8% | −6.6% |
| Sat 26 Dec 2026 | −6.5% | −13.5% |

- MRI Software, a separate tracker, is milder: −2.3% for 6–12 December, +3.6% on 20 December, −3.8% on 22 December and −9.4% on Boxing Day [8, 9, 10, 11].
- MRI also ran milder than the BRC in November 2026 (−1.7% against −4.0%), so its −2.3% week is consistent with a BRC figure beyond −4% [4, 12].
- The −5.6% / −3.2% / −0.9% location split quoted in the question background matches MRI's data for 22 December alone, not a full pre-Christmas week [10].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-28 | |
| Polymarket, Kalshi, Manifold | none found | 2026-12-28 | one search |

### What would change my mind

- A Sensormatic full-week figure for 29 November to 5 December, or for the week after Christmas, showing falls of 2% or less would push this below 50%.
- Evidence that ordinary weekdays were down only 1–3% would do the same, because the published days are mostly peaks.

### Sources

1. https://retailrewired.co.uk/2026/12/27/sensormatic-downbeat-december-sees-boxing-day-footfall-lose-its-sparkle-down-6-5-yoy/ (accessed 2026-12-28)
2. https://retailrewired.co.uk/2026/12/14/footfall-sees-slow-festive-build-up-2-4-heading-to-super-saturday-but-store-traffic-still-trails-2025/ (accessed 2026-12-28)
3. https://retailrewired.co.uk/2026/12/24/festive-footfall-drags-its-heels-down-5-8-yoy-as-shoppers-hold-back-for-boxing-day-discounts/ (accessed 2026-12-28)
4. https://retailrewired.co.uk/2026/12/04/weak-black-friday-dampens-november-footfall/ (accessed 2026-12-28)
5. https://brc.org.uk/news-and-events/news/corporate-affairs/2026/ungated/footfall-falters-as-shoppers-hold-out-for-sales/ (accessed 2026-12-28)
6. https://www.asiantrader.biz/boxing-day-footfall-slips-year-on-year-despite-strong-weekly-uplift (accessed 2026-12-28)
7. https://www.insightdiy.co.uk/news/brc-retail-footfall-faltered-in-december/15965.htm (accessed 2026-12-28)
8. https://www.insightdiy.co.uk/news/mri-high-street-visits-grew-faster-than-shopping-centres-last-week/17132.htm (accessed 2026-12-28)
9. https://www.insightdiy.co.uk/news/mri-mixed-picture-for-super-saturday-footfall/17151.htm (accessed 2026-12-28)
10. https://www.drapersonline.com/news/pre-christmas-footfall-dips-despite-late-surge (accessed 2026-12-28)
11. https://retailtechinnovationhub.com/home/2026/12/27/uk-high-street-retailers-hit-hard-as-boxing-day-footfall-drops-94-mri-software (accessed 2026-12-28)
12. https://homeofdirectcommerce.com/news/november-footfall-2026-mri/ (accessed 2026-12-28)
13. https://retailrewired.co.uk/2026/12/20/super-saturday-fails-to-supercharge-footfall-down-6-5-yoy-as-retailers-hope-for-final-festive-rush/ (accessed 2026-12-28)
14. https://brc.org.uk/news-and-events/news/corporate-affairs/2026/ungated/mounting-pressure-on-retail-as-footfall-takes-sharp-decline/ (accessed 2026-12-28)

**Question**: [Will total UK retail footfall in December 2026 fall by at least 4.0% year-on-year?](https://www.metaculus.com/questions/47357/)
**Date**: 2026-12-28
**Forecast**: Median 71.0%, IQR [60.0%, 80.0%]
**Thesis**: November's −4.0% sits exactly on the threshold, so the prior is near 50%. Sensormatic's report that only one December day to 26 December beat 2025 points to a fall nearer 5%, tempered by the fact that published peak days overstated the monthly fall in 2025. The forecast is most sensitive to the unpublished ordinary weekdays and the week after Christmas.
