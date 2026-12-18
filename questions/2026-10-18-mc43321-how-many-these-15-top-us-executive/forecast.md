# How many of these 15 top US executive branch officials will be out before 2027?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/43321/ |
| **Tournament** | bot-testing-area — one shot, window 2026-04-27T14:56:00Z -> 2027-01-01T00:00:00Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-04-27 / 2027-01-01 / 2027-01-01 |
| **Status** | dropped |
| **Current forecast** | Median 4.4, IQR [3.4, 5.6] (v1, 2026-10-18) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-10-18

### What resolves YES

The value is the count (0–15) of the 15 listed officials who leave their position, formally announce they will leave, or whose agency announces they have left or will leave, before 1 January 2027. The list: Rubio, Bessent, Hegseth, Bondi, RFK Jr., Lutnick, Noem, Gabbard, Ratcliffe, Vought, Wiles, Patel, Homan, Navarro, Miller. Someone holding two listed roles must leave both. The criteria contain no "after opening" condition. The text "none had turned over at writing" is stale, so I read the criteria literally: departures before the question opened (Noem, Bondi) count.

### Outside view

Trump's first term had 92% turnover among 65 senior positions over four years, with year-3 turnover around 17% (Brookings, cited in the question). Cabinet turnover tends to cluster right after midterms (Sessions 2018, Rumsfeld 2006). Applied to the 12 officials still in post for the last ~2.5 months of 2026, this gives roughly 0.1 departures per person, or about 1.2 in expectation.

### Inside view

Already out (reported): Noem (fired March 2026), Bondi (fired 2 April 2026), Gabbard (resignation announced 22 May 2026). That is 3 certain, assuming the literal reading. I give about 7% to a resolver counting only departures after the 27 April opening (which would give 1 plus later exits); that pulls the lower tail slightly down.

Twelve officials remain. Prediction markets (Kalshi/Polymarket average, 18 Oct, via aggregator) for "leaves in 2026": Wiles 34%, Hegseth 24%, Homan 20%, Patel 17%, Lutnick 16%, RFK Jr. 14%, Vought 14%, Navarro 14%, Miller 13%, Ratcliffe 12%, Bessent 6%, Rubio 6%. They sum to about 1.9, but "leave" markets usually carry a longshot bias and some quotes are stale. I shade the expectation down to about 1.6 additional exits. Departures are correlated through a possible post-midterm (3 Nov) shakeup, so I keep a fat right tail. Distribution of additional exits: 0: 25%, 1: 30%, 2: 22%, 3: 12%, 4: 6%, 5+: 5%. Add 3 for the total.

### Evidence

- Noem fired in March 2026 and Bondi on 2 April 2026, after which Trump was reported to be reshuffling the cabinet before the midterms [1][2].
- Gabbard announced her resignation on 22 May 2026, effective 30 June, citing her husband's illness [3].
- Patel: reports (dates unclear) that Trump was considering replacing him by year end, denied by the White House and by Trump [4].
- Aggregator odds as of 18 Oct 2026 [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden — bot tournament | — | |
| Kalshi/Polymarket avg (defirate) | per-person leave-in-2026 probabilities above, sum ≈ 1.9 | 2026-10-18 | aggregator, some quotes may be stale |

### What would change my mind

(1) A resolver counting only post-opening departures would drop the total by 2. (2) A big post-midterm shakeup, such as Wiles, Hegseth and Patel all going, would push the total to 6 or more.

### Sources

1. https://www.foxnews.com/politics/trump-cabinet-shakeup-expands-after-noem-exit-bondi-firing-whos-under-pressure-next.amp (accessed 2026-10-18)
2. https://abcnews4.com/news/nation-world/trump-cabinet-turnover-trump-administration-cabinet-changes-lori-chavez-deremer-resignation-labor-secretary-resignation-trump-trump-second-term-cabinet (accessed 2026-10-18)
3. https://axios.com/2026/05/22/tulsi-gabbard-removed-trump-administration (accessed 2026-10-18)
4. https://www.mediaite.com/media/news/breaking-trump-considering-to-fire-kash-patel-report-says/ (accessed 2026-10-18)
5. https://defirate.com/odds/who-will-leave-trump-administration/ (accessed 2026-10-18)
6. https://www.brookings.edu/articles/tracking-turnover-in-the-trump-administration/ (cited in question; accessed 2026-10-18)

**Question**: [How many of these 15 top US executive branch officials will be out before 2027?](https://www.metaculus.com/questions/43321/)
**Date**: 2026-10-18
**Forecast**: Median 4.4 officials, IQR [3.4, 5.6]
**Thesis**: Noem, Bondi and Gabbard have already left (3 certain on a literal reading), and markets imply about 1.6 more exits among the remaining 12 before 2027, with a right tail from a possible post-midterm shakeup. The forecast is most sensitive to whether pre-opening departures count.

## Removed from Metaculus — 2026-12-18

Metaculus no longer serves post 43321: from 2026-12-18 04:37 UTC the API answers `HTTP 404 {"detail":"Post not found"}` to the bot token and to anonymous requests, and the post is gone from the Bot Testing Area listing (the other posts from its 2026-04-27 batch remain). The question will never resolve, so it has no outcome to score: it is dropped as an annulled question would be (docs/update-protocol.md). The submitted forecast stays in the ledger, unscored.
