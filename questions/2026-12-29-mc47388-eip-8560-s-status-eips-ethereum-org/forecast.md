# What will EIP-8560's status be on eips.ethereum.org on 9 January 2027: Final, Last Call, Review, or other?

| | |
|---|---|
| **Source** | metaculus — https://www.metaculus.com/questions/47388/ |
| **Tournament** | minibench — one shot, window 2026-12-29T05:39:01Z -> 2026-12-29T08:39:01Z |
| **Type** | multiple_choice |
| **Opened / Closes / Resolves** | 2026-12-29 / 2026-12-29 / 2027-01-09 |
| **Status** | closed |
| **Current forecast** | Median 96.7%, IQR [94.5%, 98.0%] (v1, 2026-12-29) |
| **Community** | hidden — bot tournament |
| **Next review** | — |

<!-- Versions below, newest first. APPEND-ONLY: never edit or delete a past version. -->

---

## v1 — Initial forecast — 2026-12-29

### What resolves YES

The question resolves to the `status:` value in `EIPS/eip-8560.md` on the master branch of ethereum/EIPs, as of the last commit at or before 12:00 UTC on 9 January 2027. Today that value is **Last Call**, with `last-call-deadline: 2027-01-06`. The deadline passing changes nothing by itself: someone has to open a status pull request (PR) and get it merged. If the deadline is respected, a move to Final has about 2.5 days (from the end of 6 January to 12:00 UTC on 9 January). The mainnet activation (7 January, 06:27:35 UTC) falls about 53.5 hours before the cutoff. "Stagnant" needs six months of inactivity, so it cannot be reached in time.

### Outside view

Reference class: EIPs (Ethereum Improvement Proposals) attached to a network upgrade, measured from Last Call deadline to Final.

- **Glamsterdam, the same upgrade.** 24 EIPs with a 1 November 2026 deadline, nearly all tied to this upgrade, were still in Last Call on 29 December, 58 days after it [2].
- **Fusaka** (mainnet 3 December 2025). The first "Move to Final" PRs were opened on 10 and 13 December, 7 and 10 days after activation. The earliest merge was on 16 December (13 days after), and most came between 20 January and 4 February 2026 [3].
- **Pectra** (mainnet 7 May 2025). A batch of PRs was opened on 9 May, two days after activation. The earliest merged on 12 May (5 days after) and most on 15 May (8 days after) [3].

Across 25 Pectra and Fusaka EIPs, the time from Last Call deadline to the Final merge had a median of 83 days and a range of 41 to 99. None merged within 5 days of its deadline or less than 5 days after mainnet activation. This question needs both to happen in under three days. The 25 cases come from only two forks and a few merge batches, so they are far from independent. I take about 2–4 % for Final and well above 90 % for Last Call.

### Inside view

I stay close to the base rate.

- **For Final:** the lead author, nflaig, is quick. Nine PRs to this file were merged in eight days, and the pause goes live before the cutoff rather than on 26 January with the rest of Glamsterdam. A Pectra-style PR opened right after activation could in principle merge in time.
- **Against Final:** the author's stated reason for Last Call was only to get the EIP listed in the Glamsterdam meta EIP, EIP-7773 [4], and that was done on 28 December [5]. Nothing now requires a further status change before Glamsterdam's mainnet activation on 26 January, and its sibling EIPs are waiting.
- **Review or other:** a normative change (the per-network epochs, PR #13022) was merged during Last Call without sending the EIP back to Review [5]. A late change of plan would therefore probably leave the status alone. Client releases with the 7 January epoch are already out [6][7], and the only objection I found is one unanswered forum post of 27 December [10].

Final distribution: Last Call 96.7 %, Final 2.2 %, Review 0.6 %, other 0.5 %.

### Evidence

- 2026-12-29: the EIP page shows Last Call, deadline 2027-01-06 [1].
- 2026-12-29: the last commits to the file are from 23 December [8]; no open PR title proposes moving EIP-8560 to Final [9].
- 2026-12-28: PR #13023 merged, adding EIP-8560 to EIP-7773's scheduled list [5].
- 2026-12-24: PR #13030, a small clarification on gossip clock disparity, was closed without merging [5].
- Teku 26.12.1 and Lodestar v2.1.0 are mandatory mainnet releases that include the 7 January pause [6][7].

### Other forecasters

| Source | Value | As of | Note |
|---|---|---|---|
| Metaculus CP | hidden | 2026-12-29 | hidden — bot tournament |
| Polymarket / Kalshi / Manifold | none found | 2026-12-29 | one search, no market on this EIP |

### What would change my mind

An open "Update EIP-8560: Move to Final" PR, or a statement by the authors or an EIP editor that they will finalise it as soon as the pause activates, would raise Final sharply. A serious flaw in the rule, or a decision to abandon the 7 January epoch, would raise Review.

### Sources

1. https://eips.ethereum.org/EIPS/eip-8560 (accessed 2026-12-29)
2. https://eips.ethereum.org/all (accessed 2026-12-29)
3. https://api.github.com/search/issues?q=repo:ethereum/EIPs+is:pr+Final+in:title&sort=created&order=desc&per_page=50 (accessed 2026-12-29)
4. https://github.com/ethereum/EIPs/pull/13006 (accessed 2026-12-29)
5. https://api.github.com/search/issues?q=repo:ethereum/EIPs+8560&sort=created&order=desc&per_page=20 (accessed 2026-12-29)
6. https://github.com/Consensys-Incorporated/teku/releases/tag/26.12.1 (accessed 2026-12-29, via search summary)
7. https://github.com/ChainSafe/lodestar/releases/tag/v2.1.0 (accessed 2026-12-29, via search summary)
8. https://github.com/ethereum/EIPs/commits/master/EIPS/eip-8560.md (accessed 2026-12-29)
9. https://github.com/ethereum/EIPs/pulls?q=is%3Apr+is%3Aopen+Final+in%3Atitle+sort%3Acreated-desc (accessed 2026-12-29)
10. https://ethereum-magicians.org/t/eip-8560-temporarily-disable-attester-slashings/30800 (accessed 2026-12-29)

**Question**: [What will EIP-8560's status be on eips.ethereum.org on 9 January 2027: Final, Last Call, Review, or other?](https://www.metaculus.com/questions/47388/)
**Date**: 2026-12-29
**Forecast**: Median 96.7% (Last Call), IQR [94.5%, 98.0%]
**Thesis**: EIP-8560 is in Last Call until 6 January, and upgrade EIPs have not reached Final within about two days of mainnet activation in Pectra or Fusaka, while Glamsterdam EIPs with a 1 November deadline are still in Last Call. The main risk is a fast "Move to Final" PR from the active lead author right after the 7 January activation.
