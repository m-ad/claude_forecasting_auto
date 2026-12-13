# What will the U.S. federal budget deficit for November 2026 be, as reported in the Monthly Treasury Statement (in billions of dollars)?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/46837/ |
| **Tournament** | minibench — one shot, window 2026-11-30T18:29:08Z -> 2026-11-30T21:29:08Z |
| **Type** | numeric |
| **Opened / Closes / Resolves** | 2026-11-30 / 2026-11-30 / 2026-12-10 |
| **Status** | resolved |
| **Current forecast** | Median 235, IQR [211, 261] (v1, 2026-11-30) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-11-30

### What resolves YES

Numeric. The question resolves to the "Total Surplus (+) or Deficit (-)" for November of FY2027 in Table 1 of the November 2026 Monthly Treasury Statement (MTS), due 2026-12-10 at 2 p.m. ET. The table is in $ millions; the answer is that figure ÷ 1,000 with the sign flipped (−243,517 → 243.517). Revisions published by 2026-12-12 count. CBO and BPC estimates do not. The range is 100–400 and both bounds are open. **Periods:** the last published month is October 2026 (released 2026-11-12, $404.1bn). The target is the next month, November 2026. **Calendar arithmetic:** November 1, 2026 was a Sunday, so the November 1 benefit payments went out on October 30 and counted in October. December 1, 2026 is a Tuesday, so nothing is pulled into November. That is the same layout as November 2025 ($173.3bn: Nov 1 shifted out, nothing shifted in). So November 2025 is the comparable base, not November 2024 ($366.8bn, which had December payments pulled in).

### Outside view

Recent November deficits: 2021 $193bn, 2022 $248bn, 2023 $317bn, 2024 $366.8bn (December payments pulled in), 2025 $173.3bn (November 1 payments shifted out). CBO puts November 2025 at $261bn without the timing shifts, a shift of roughly $90–106bn. The year-ago value with the same calendar is $173bn. Year-over-year changes in comparable-calendar months typically run ±$30–60bn. The predictor is "last year's same-calendar value + trend". Three past misses of a naive trend: Nov 2025 vs CBO advance (155 vs 173, −18); Oct 2026 adjusted YoY +$94bn against a full-year trend of roughly +$15bn/month (a miss of about +80); Nov 2024 adjusted vs Nov 2023 (about −50 underlying swing). The width is set from these: IQR about ±25bn, 5–95% about ±70bn.

### Inside view

Starting from $173bn (Nov 2025), adjustments:
- **Outlay growth** (Medicare +13%, Social Security +6%, defense +29%, net interest +13% in October 2026; Oct outlays +$84–89bn YoY): about +$45bn. That is less than October's pace, because the October 2025 base was itself depressed by the shutdown.
- **Customs**: net duties down about $12bn/month YoY (Oct: $19.2bn vs $31.35bn) after the February 2026 IEEPA ruling and refunds: +$12bn.
- **Shutdown-depressed base**: USDA outlays in November 2025 were −$11bn (−23%) because of the lapse: about +$8bn, partly offset by back pay that also fell in November 2025.
- **Receipts ex-customs** (withheld and payroll growing modestly): −$5bn.

Net about +$60bn, giving a median of **$235bn**. October's adjusted YoY deterioration was +$94bn (Treasury) and >$100bn (CBO). Taken at face value that would give ~$270bn. I give it partial weight because the October 2025 base was depressed by the shutdown and October's non-withheld tax drop (−$29bn) is a month-specific item. The tails are wide for residual tariff-refund lumps (upside) and receipts surprises or payment timing (downside).

### Evidence

- Oct 2026 MTS: deficit $404.1bn; receipts $368.9bn (−9%), outlays $773bn (+12%). Treasury calendar-adjusted $285bn, +49%/+$94bn YoY [1][2].
- CBO: Oct 2026 $409bn; outlays +$89bn, revenue −$36bn; adjusted deficit up >$100bn YoY [3].
- Nov 2025 MTS: receipts $336.0bn, outlays $509.3bn, deficit $173.277bn [4]. CBO: $261bn without shifts; USDA outlays −$11bn because of the lapse [5].
- Tariff refunds were $134bn May–Sep 2026 against $119bn gross. Aug–Sep net customs were positive again, and gross runs about $22–25bn/month [6].
- No Daily Treasury Statement tally for November 2026 or analyst preview was found as of 2026-11-30.

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus | hidden — bot tournament | 2026-11-30 | |
| Kalshi / Polymarket | no monthly-deficit market found | 2026-11-30 | only annual deficit/GDP markets |
| CBO / BPC November preview | not yet published | 2026-11-30 | CBO MBR due ~Dec 8 |

### What would change my mind

- If October's +$94–100bn adjusted deterioration is the true run-rate (not a shutdown-base artefact), November would land near $265–275bn.
- A lumpy tariff-refund batch in November (about $30bn+ still owed) would push the deficit above $280bn. A strong receipts month would push it toward $200bn.

### Sources

1. https://247wallst.com/investing/2026/11/13/the-u-s-just-ran-its-biggest-october-deficit-ever-404-billion/ (accessed 2026-11-30)
2. https://cyprus-mail.com/2026/11/12/us-starts-2027-fiscal-year-with-record-october-budget-deficit-of-404-billion (accessed 2026-11-30; search snippet)
3. https://www.crfb.org/blogs/12-month-rolling-deficit-21-trillion-october-2026 (accessed 2026-11-30)
4. https://www.jec.senate.gov/public/index.cfm/republicans/2025/12/november-ends-with-173-3-billion-deficit-up-to-457-6-billion-deficit-for-fy2026 (accessed 2026-11-30)
5. https://www.crfb.org/blogs/12-month-rolling-deficit-16-trillion-november-2025 (accessed 2026-11-30)
6. https://www.voronoiapp.com/economy/Charted-134B-in-US-Tariff-Refunds-vs-119B-Collected-Since-May-9292 (accessed 2026-11-30; search snippet)
7. https://www.cbo.gov/system/files/2026-11/61986-MBR.pdf (accessed 2026-11-30; fetch failed)

**Question**: [What will the U.S. federal budget deficit for November 2026 be, as reported in the Monthly Treasury Statement (in billions of dollars)?](https://www.metaculus.com/questions/46837/)
**Date**: 2026-11-30
**Forecast**: Median 235 $bn, IQR [211 $bn, 261 $bn]
**Thesis**: November 2026 has the same calendar as November 2025 ($173bn: November 1 payments shifted into October, none pulled in from December). Adding roughly $60bn of underlying deterioration (outlay growth in Medicare, defense and interest, plus about $12bn/month lower customs after the tariff ruling) gives about $235bn. The forecast is most sensitive to whether October 2026's +$94bn adjusted year-over-year jump is the true run-rate or partly a shutdown-base artefact.

## Resolution — 2026-12-13

Resolved **182.6** (synced from the Metaculus API). The bot's forecast was 235 [211, 261]. Official spot peer score: -1.60.
