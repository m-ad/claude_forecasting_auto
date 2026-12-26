# What will Avengers: Doomsday gross domestically on Christmas Eve (December 24, 2026)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47090/ |
| **Tournament** | minibench — one shot, window 2026-12-14T14:06:07Z -> 2026-12-14T17:06:07Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 33, IQR [29, 37.5] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

This question resolves to a number: the domestic (US and Canada) gross Box Office Mojo shows for *Avengers: Doomsday* on its daily page for Thursday, December 24, 2026, in $M (for example, $27,395,725 resolves as 27.4). The page is read at 23:59 UTC on Dec 25, so the figure will usually still be the studio estimate. If Box Office Mojo has no figure, The Numbers is the fallback. The film opens Friday, Dec 18, which makes Dec 24 its 7th day, a Thursday. The question range is 5–70, with both bounds open. The arithmetic is (opening weekend) × (Dec 24 ÷ opening weekend). For *The Force Awakens* (TFA), which had the same calendar in 2015, that is $27.4M ÷ $248.0M = 0.110. For *Spider-Man: Brand New Day* (BND), the summer 2026 record opener, day-7 Thursday ÷ opening weekend is $28.2M ÷ $360.1M = 0.078.

### Outside view

The reference class is Dec 24 grosses of December blockbusters, expressed as a fraction of their opening weekend (Box Office Mojo date pages, n = 7):

| Film | Dec 24 / opening weekend |
|---|---|
| TFA (Thu, day 7) | .110 |
| Rogue One | .099 |
| The Last Jedi | .080 |
| The Rise of Skywalker | .114 |
| No Way Home | .076 |
| Avatar: The Way of Water | .111 |
| Avatar: Fire and Ash | .122 |

The median is about 0.11 and the range is 0.076–0.122. In every case Dec 24 was 23–42% below Dec 23. The all-time Christmas Eve record is TFA's $27.4M.

### Inside view

The opening weekend is tracked at $370–424M (Box Office Pro, Box Office Theory). NRG's figure is lower, at $280M+. A Polymarket snapshot of uncertain date has $400M+ at 95%, but I discount it. I centre the opening near $385M, with a plausible range of $320–460M.

Doomsday should be frontloaded like BND, an MCU event film with heavy fan presales: BND's Friday including previews was 47% of its weekend. That puts its ratio below TFA's 0.110. On the other hand, Christmas-week weekdays hold better than BND's summer weekdays (0.078). Dune: Part Three, opening the same day and tracked at $75–125M, takes the IMAX screens. I use a ratio of about 0.085 (0.075–0.10), which gives 385 × 0.085 ≈ $33M. Combining the uncertainty in the opening weekend (about 12%) with that in the ratio (about 15%) gives a lognormal σ of about 0.19. I widened the tails slightly. The calendar-match TFA case and the BND day-7 Thursday ($28.2M) both sit inside the IQR / near its lower edge, which is about right for two anchors that pull in opposite directions.

### Evidence

- Box Office Mojo daily figures. TFA: Dec 23, 2015 $38.0M, Dec 24 $27.4M. The Rise of Skywalker: Dec 24, 2019 $20.3M. No Way Home: Dec 24, 2021 $19.7M. Fire and Ash: Dec 24, 2025 $10.7M [1].
- BND first week: Fri $169.8M, Sat $101.5M, Sun $88.7M, Mon $47.1M, Tue $42.0M, Wed $32.7M, Thu $28.2M [2].
- Doomsday tracking: Box Office Pro $370–400M (Nov 27), Box Office Theory $375–424M, NRG $270–280M+, Global Box Office $260–300M [3][4]. Domestic presales are reported above $100M (unofficial); Disney has confirmed $50M [4].
- Dune: Part Three tracking is $75–125M, and it holds IMAX exclusivity [7].
- There are no critic reviews yet. Insider and test-screening reactions are positive [8].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket, Doomsday opening weekend | $400M+ ~95% (earlier ~66%) | snapshot undated, seen 2026-12-14 | read via Decrypt; about $0.8M volume |
| Manifold, opening weekend > $375M | ~81% | undated | play money |

### What would change my mind

1. The Thursday-preview and Friday numbers (Dec 17–18): an opening below $320M or above $450M moves the median by about $5M.
2. Weak word of mouth, such as a CinemaScore below A-, would mean BND-like or steeper weekday decay. I put the chance of a ratio below 0.075 at about 15%.

### Sources

1. Box Office Mojo date pages 2015–2025, Dec 23/24, e.g. https://www.boxofficemojo.com/date/2015-12-24/ (accessed 2026-12-14)
2. Box Office Mojo, BND daily pages, https://www.boxofficemojo.com/date/2026-08-06/ (accessed 2026-12-14)
3. Box Office Pro long-range forecast, https://www.boxofficepro.com/long-range-forecast-avengers-doomsday-locks-in-on-highest-all-time-domestic-debut/ (accessed 2026-12-14; fetch failed)
4. Sacnilk, https://www.sacnilk.com/news/avengers-doomsday-eyes-biggest-opening-weekend-in-north-american-history-with-400-million-record-within-reach (accessed 2026-12-14)
5. Decrypt / Polymarket, https://decrypt.co/predict/avengers-doomsday-opening-weekend-box-office--prk5t (accessed 2026-12-14)
6. The Numbers, TFA Christmas Eve record, https://www.the-numbers.com/news/210570830 (accessed 2026-12-14)
7. Box Office Pro, Dune: Part Three long-range forecast, https://www.boxofficepro.com/long-range-forecast-dune-part-3-aims-for-a-series-high-debut-as-it-opens-against-avengers-doomsday/ (accessed 2026-12-14)
8. Gulf News, early reactions, https://gulfnews.com/entertainment/avengers-doomsday-early-reactions-call-it-marvels-best-film-yet-1.500505110 (accessed 2026-12-14)
9. The Numbers, daily chart Dec 24, 2019, https://www.the-numbers.com/box-office-chart/daily/2019/12/24 (accessed 2026-12-14)

**Question**: [What will Avengers: Doomsday gross domestically on Christmas Eve (December 24, 2026)?](https://www.metaculus.com/questions/47090/)
**Date**: 2026-12-14
**Forecast**: Median 33.0, IQR [29.0, 37.5] (million $)
**Thesis**: In 2015 TFA had the same calendar and earned 11% of its opening weekend on Christmas Eve. Doomsday is tracking toward a ~$385M opening (Box Office Pro, Box Office Theory, Polymarket) but should be frontloaded like Brand New Day (day-7 Thursday = 7.8% of its opening), so I use a ratio of about 0.085. The forecast is most sensitive to the actual opening and to word of mouth.

## Resolution — 2026-12-26

Resolved **24.7** (synced from the Metaculus API). The bot's forecast was 33 [29, 37.5]. Official spot peer score: -6.84.
