# U18 Closeout Corrections

Evidence for the U18 targeted closeout (CF-057, owner directive 2026-12-24 14:03Z) on baseline `a05c23a8bdc66a92c0bdf8b94a3227e47d1ee34c`, which was current main when work began. It supplements [Implementation and Verification](Implementation%20and%20Verification.md); it does not replace it. The approvals are recorded in full in the [Phase 1 Owner Approval Register](../../../Development/Phase%201%20Owner%20Approval%20Register.md#u18-closeout--additional-approvals-and-required-corrections-owner-directive-2026-12-24-1403z-cf-057).

## 1. Verification status

| Kind of verification | Status |
|---|---|
| Self-verification of this closeout by the implementing agent | Performed; sections 4 and 5 |
| Atlas's initial independent findings on U18 | Exist, as stated by the owner; recorded in section 2 only as far as the directive conveys them |
| Atlas's targeted independent verification of the U18 implementation and this closeout | **PASS** at `602eab1`, 2026-12-24, within the limits stated in the [Atlas report](Atlas%20Independent%20Verification%20Report.md) (CF-058) |
| Broader independent verification (every self-check, or Foundation-wide) | **Not performed and not claimed** |
| Numerical calibration, human playtesting, paper-play usability | **Not performed**; all requirements remain outstanding |

## 2. Atlas's initial independent findings

The owner's directive refers to Atlas's initial independent findings. Atlas's own report was not supplied to the implementing agent and is not in the repository, so its wording, scope, method and any positive results are not recorded here. What the directive conveys is three required corrections, listed below. It does not say which of them came from Atlas, so no attribution is made.

| Matter requiring correction | State at `a05c23a`, confirmed by the implementing agent | Correction |
|---|---|---|
| Faction standing and the Ferry Guild example disagree | Confirmed. F23 spoke only of the faction's own standing toward an audience; the clock rule said "that audience's standing" without saying toward whom; the example moved Lowmarket's standing toward the Guild. F16 let only a faction or NPC hold standing, although Lowmarket is a settlement. The GM step for two factions could also be read as moving both sides every time | Section 3, rows 5 and 6 |
| Continuity provisions incomplete | Confirmed. Dissolution was named, but nothing said what happens to assets, obligations or projects when no successor exists, and ownership was not separated from custody | Section 3, row 7 |
| Approved F23 provision labelled Proposed | Confirmed in Factions and Followers, the Canon Register and the Owner Approval Register | Section 3, row 4 |

The initial findings report itself has still not been supplied. Atlas's later verification report, which covers the corrected state, is recorded in full in the [Atlas report](Atlas%20Independent%20Verification%20Report.md).

## 3. Coverage and evidence locations

| # | Approval or correction | Owning text | Also reconciled |
|---|---|---|---|
| 1 | Review intervals configurable by campaign requirements and in-game elapsed time | [Settlement condition and review](../../../Rules%20and%20Mechanics/Construction.md#settlement-condition-and-review-u18-04), Review interval | [Independent actions](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#independent-actions), Campaign Profiles. Property and Facilities already points to the owning text |
| 2 | One evidenced milestone, one step, not already credited by another procedure | [Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07), table | Universal Progress Tracking and Optional Rules already agree; unchanged |
| 3 | Unused labor expires at the review boundary; work and progress kept; interval changes do not alter labor | [Available labor](../../../Rules%20and%20Mechanics/Construction.md#available-labor-u18-03), rule 2 and Changing the interval | Review steps, [GM review procedure](../../../Game%20Master/Game%20Master%20Rules.md#settlement-review-at-the-table-u18-02-to-u18-04) and its example, settlement sheet, Optional Rules, glossary |
| 4 | F23 splits, mergers and disputed assets approved | [Succession, splits, mergers and dissolution](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#succession-splits-mergers-and-dissolution); the approved paragraph's wording is unchanged | Canon Register, Owner Approval Register, notes on the earlier U18 evidence |
| 5 | Standing is directional, no automatic reciprocal change | [F23 Standing](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#standing); [F16 Standing](../../../Rules%20and%20Mechanics/Social%20Interaction.md#standing-numeric), which owns the scale | Glossary, Optional Rules, [GM faction procedure](../../../Game%20Master/Game%20Master%20Rules.md#faction-influence-and-projects-at-the-table-u18-05-to-u18-07) steps 4 and 5, faction record fields |
| 6 | Ferry Guild example | [Faction projects](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#faction-projects-u18-07), example | The +2 for a significant project and all progress figures are unchanged |
| 7 | Organizational continuity | [Succession, splits, mergers and dissolution](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md#succession-splits-mergers-and-dissolution) | Optional Rules (row and invariant), [Civic and organizational play](../../../Game%20Master/Game%20Master%20Rules.md#civic-and-organizational-play) |

The 32 changed lines are archived whole, with SHA-256, in [U18 Closeout Corrections](../../../Archive/Superseded%20Material/U18%20Closeout%20Corrections.md). All eight U18 decisions stand unchanged.

**Implementation readings.** Atlas confirmed readings 1 to 4 ([Atlas report](Atlas%20Independent%20Verification%20Report.md), CF-058); reading 5 is not among the four listed in that report, and Atlas confirmed it additionally, as reported by the owner on 2026-12-24 (CF-059):

1. The "applicable review boundary" is the scheduled end of the interval for which labor was declared. An extra review prompted by an event is not a boundary. Otherwise extra reviews would create or destroy labor.
2. A settlement or other community may hold standing, because the approved examples already use Lowmarket that way. No new scale or value follows.
3. Money, stock or debt may be listed in parts before a split, so that "each to exactly one successor" can be applied to them. The parts must add up to the original.
4. A faction that keeps its identity keeps its standing entries; a new one starts under F16. This follows from "standing changes only through its own recorded F16 events" and from preserving history.
5. For a no-successor case the order is ownership, agreement, authority, then disputed. The no-market claim ladder in F22E keeps its own Proposed status.

## 4. Worked cases

Walked through by hand from the written rules. Fixtures, not canon or defaults.

**A. Direction of standing.** The Ferry Guild stands at +1 toward Lowmarket; Lowmarket stands at 0 toward the Guild. The Guild completes its significant project and reopens the crossing. Lowmarket was helped, so Lowmarket toward the Guild moves 0 to +2. The Guild toward Lowmarket stays +1. Later Lowmarket seizes a ferry, which the GM judges major: the Guild toward Lowmarket moves +1 to -2, and Lowmarket's entry stays +2 because the seizure gave it no new reason to think worse of the Guild. If one brawl harms both sides, each has its own reason, and each entry moves once.

**B. Labor and intervals.** Four weeks from the same workers: one 28-day interval gives 60 labor-days; two 14-day intervals give 30 + 30 = 60. With a 28-day interval, 25 days used and a flood review on day 14, 35 remain and no new pool is declared. At day 28 anything unused is gone; the tracker and finished work stay as they are.

**C. Split.** The River League splits into North and South. It owns 100 coins and two barges, leases a dock, owes 40 and has a project at 5 of 8. Listed in parts: 60 coins to North and 40 to South (total 100), one barge each, the debt of 40 to North, the project to South at 5 of 8. The dock belongs to its landlord, whose lease allows no transfer, so it goes back. The creditor is still owed 40, now by North. Both factions claim the League's seal: disputed, and nobody uses it.

**D. Merger.** Two guilds merge. One has a warehouse already disputed with an outsider. The merged guild receives everything else; the warehouse stays disputed and unused. Their projects at 2 of 6 and 3 of 6 stay two trackers and do not become 5 of 6.

**E. Dissolution with no successor.** The Copper Lane Society example in the rule: 60 paid + 30 to the hospice = 90 owned; the borrowed press returns to its owner; the cart is disputed; the project continues at 3 of 4 under the hospice; the secret promise stays open on the GM's record only. If the Society had owned only 50 coins and its charter directed them to the merchant, 50 would be paid and 10 would remain owed on the closed record.

**F. Contested leadership.** A captain dies and two officers claim the post. The company still owns its ship and still owes its crew. A sale that needs the captain's authority waits; wages still fall due. The captain's own savings are not the company's.

## 5. Desk checks

Text comparison against the baseline and hand calculation. Self-verification only.

| ID | Check | Result |
|---|---|---|
| K-01 | 32 archive entries: every SHA-256 recomputes, every original equals its stated line at the baseline and every quoted replacement is active exactly once | Pass |
| K-02 | Undo check: restoring the archived originals reproduces every baseline line in order in all 7 touched rules and GM files; the only other difference is 37 inserted lines (the new continuity text and the interval paragraph) | Pass |
| K-03 | No number in any changed line differs from its original, apart from the removed Proposed date and decision label; F23A is byte-identical and Universal Progress Tracking is unchanged | Pass |
| K-04 | Ferry Guild arithmetic: 1, 3, 4, 4, 5, 6 of 6; one standing entry moves, by +2 | Pass |
| K-05 | Cases A to F give one result each under the written rules; assets and debts total the same before and after | Pass |
| K-06 | No active rule, GM or template text keeps the Proposed label on the F23 provision, a reciprocal standing instruction or the old labor wording | Pass |
| K-07 | Relative links and anchors in the active tree and the new archive file: no broken link in any file touched. Two broken anchors exist in the older IS-006 evidence copy of Property and Facilities; that file is unchanged by this work and out of scope | Pass |
| K-08 | Other examples that move standing (Bridge Wardens, Sister Vell, GM association example, legal ladder) name or imply a single direction and need no change | Pass |

## 6. Outstanding

- Human playtesting, calibration and paper-play usability of all U18 provisions, including every F23A number, morale at short intervals and faction project speed.

## 7. Formal acceptance (CF-059)

On 2026-12-24 (14:13Z) the owner formally accepted U18 as mechanically complete within its approved scope. Atlas's additional confirmation of the no-successor order of precedence is: (1) ownership; (2) valid agreement; (3) competent authority; (4) disputed status until legitimately resolved. No mechanical change was required. Mechanical acceptance is not full Foundation release acceptance, and every item in section 6 remains outstanding. U19 is not authorized and has not been started.
