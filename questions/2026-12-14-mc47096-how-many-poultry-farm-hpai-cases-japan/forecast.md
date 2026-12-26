# How many poultry-farm HPAI cases will Japan have reported in the 2026–27 season by 25 December 2026?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47096/ |
| **Tournament** | minibench — one shot, window 2026-12-14T20:37:24Z -> 2026-12-14T23:37:24Z |
| **Type** | discrete |
| **Opened / Closes / Resolves** | 2026-12-14 / 2026-12-14 / 2026-12-25 |
| **Status** | resolved |
| **Current forecast** | Median 9.6, IQR [8.4, 11] (v1, 2026-12-14) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-14

### What resolves YES

The question resolves to the highest 国内N例目 number among poultry-farm (家きん) HPAI suspected cases that MAFF has announced for the 令和8年 (2026–27) season by 25 December 2026, JST. The announcement date counts, not the confirmation date. Related facilities (関連施設), wild birds and kept birds do not count. The range is 7–22 and the top is open. The lowest possible value is 7, because 7 cases have already been announced (case 7: Miyakonojo, Miyazaki, 5 Dec). On 14 Dec I found no case 8 in news or MAFF searches, so the count is 7 [1][2][3]. **Arithmetic:** the window for new cases runs from 15 Dec to 25 Dec JST, which is 11 days, and MAFF announces on any day of the week. Resolution value = 7 + number of new cases in those 11 days. The season averaged about 0.29 cases/day over 12 Nov–5 Dec, which would give about 3.2 new cases. Since then there have been 9 days with no case.

### Outside view

The reference class is how many farm cases MAFF announced over 15–25 December in recent seasons:

| Season | Count around 14 Dec | Count at 25 Dec | Increase | Source |
|---|---|---|---|---|
| 2025–26 | 6 | 10 | +4 | [5] |
| 2024–25 | ~13 | 15 (on 24 Dec) | ~+2 | [6] |
| 2023–24 (light season) | ~5–6 | ~7–8 | ~+1–3 | [7] |
| 2022–23 (record season) | ~40 | 47 | ~+6–8 | [8] |

The median increase is about +3, and the spread runs from +1 to +8. This season is tracking close to 2025–26: 7 cases by 14 Dec, against 6 in 2025–26.

### Inside view

- **Lull.** No case for 9 days, 6–14 Dec. Case counts are clustered (overdispersed), so a lull is weak evidence of a lower rate. I took 0.5 case off the analogue.
- **Virus still circulating.** Wild-bird positives stood at 46 on 4 Dec, and new prefectures reported later: a falcon in Mie on 9 Dec and a suspected egret in Niigata on 11 Dec [4]. Migratory waterfowl numbers peak in late December. Both point to more cases.
- **Model.** I used a negative binomial with a mean of about 2.6 new cases. This gives P(no new case) ≈ 13%, P(1–3 new cases) ≈ 50%, and P(≥6 new cases) ≈ 10–12%. Resulting median is about 9.6 (between 9 and 10), with IQR 8.4–11.0.

### Evidence

- 14 Dec: the MAFF season table page was updated on 14 Dec. Its case listing is mostly images, so I could not read the cases from the text [1].
- The latest farm case found in any news source is case 7, Miyakonojo, 5 Dec [2][3]. Searches for 12–14 Dec turned up no new farm case or rapid-test positive.
- In 2025–26 the cases came on 16, 20, 24 and 25 Dec, taking the count from 6 to 10 [5].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-12-14 | |
| Polymarket / Kalshi / Manifold | none found | 2026-12-14 | |

### What would change my mind

- A cluster forming inside an existing restriction zone, or several rapid-test positives within days of each other, as in 2022–23. That would push the outcome toward 13 or more.
- The lull lasting past about 20 Dec. That would push it toward 7–8.

### Sources

1. MAFF, 令和8年度 鳥インフルエンザに関する情報, https://www.maff.go.jp/j/syouan/douei/tori/r8_hpai_kokunai.html (accessed 2026-12-14)
2. JAcom, 宮崎県で鳥インフル 国内7例目, https://www.jacom.or.jp/articles/b6j876905jJ1drTUxxalU (accessed 2026-12-14)
3. Malay Mail, Japan confirms first bird flu outbreak in Kyushu this season, seventh nationwide, https://www.malaymail.com/news/world/2026/12/05/japan-confirms-first-bird-flu-outbreak-in-kyushu-this-season-seventh-nationwide/246088 (accessed 2026-12-14)
4. Ministry of the Environment, 高病原性鳥インフルエンザに関する情報, https://www.env.go.jp/nature/dobutsu/bird_flu/ (accessed 2026-12-14); NHK 三重県 (9 Dec), https://news.web.nhk/newsweb/na/nd-20261209de89142 (accessed 2026-12-14)
5. Japan Poultry Association bulletins for 16 and 24 Dec 2025, https://www.jpa.or.jp/news/general/nikkei/2025/20251216_01.pdf and https://www.jpa.or.jp/news/general/nikkei/2025/20251224_01.pdf (accessed 2026-12-14; via search); 秋田魁新報 editorial, https://www.sakigake.jp/news/article/20251213AK0003/ (accessed 2026-12-14)
6. MAFF, 家畜の伝染性疾病の発生状況について (December 2024), https://www.maff.go.jp/j/council/seisaku/tikusan/attach/pdf/241225-7.pdf (accessed 2026-12-14; via search); JPA 14例目, https://www.jpa.or.jp/news/general/nikkei/2024/20241219_01.pdf (accessed 2026-12-14; via search)
7. MAFF, 2023–24 epidemiological report, https://www.maff.go.jp/j/syouan/douei/tori/attach/pdf/r5_hpai_kokunai-157.pdf (accessed 2026-12-14; via search)
8. MAFF, Ibaraki case 47 (22 Dec 2022), https://www.maff.go.jp/j/press/syouan/douei/221222_1.html (accessed 2026-12-14; via search)

**Question**: [How many poultry-farm HPAI cases will Japan have reported in the 2026–27 season by 25 December 2026?](https://www.metaculus.com/questions/47096/)
**Date**: 2026-12-14
**Forecast**: Median 9.6 cases, IQR [8.4 cases, 11.0 cases]
**Thesis**: As of 14 Dec there are 7 cases and 11 days remain. In recent seasons MAFF announced about +3 farm cases over 15–25 Dec (+4 in 2025–26; the range is +1 to +8) [5][6][8]. Widespread wild-bird positives argue for more cases, and the 9-day lull since 5 Dec argues for fewer. The forecast is most sensitive to whether a local cluster starts before Christmas.

## Resolution — 2026-12-26

Resolved **7.0** (synced from the Metaculus API). The bot's forecast was 9.6 [8.4, 11]. Official spot peer score: +5.22.
