# U21 Final Reconciliation and Independent Verification

> **U21 was formally accepted by the owner and closed on 2026-12-24 (CF-103), after Atlas's independent verification at `b2c1fa5`.** See [Final Independent Verification and Formal Owner Acceptance](Formal%20Owner%20Acceptance.md). Statements below that verification or acceptance is pending describe the position before that.

Recorded 2026-12-24 (CF-101, CF-102) from the owner's directive of 17:22Z.

## 1. Status

| Kind of assurance | Status |
|---|---|
| Implementation | Performed (CF-079 to CF-100) |
| Claude's self-verification | Performed; recorded in [Implementation and Verification](Implementation%20and%20Verification.md) and [Combat Timing Correction](Combat%20Timing%20Correction.md) |
| Atlas's independent verification | Completed for `3c76dd44a9bcce7af6e87c25de99e188a5b3525b`, as reported by the owner (section 4) |
| This final reconciliation | Implemented and self-verified; **awaiting Atlas's read-back** |
| Formal owner acceptance | **Not yet given. U21 is not closed** |
| Human playtesting, numerical calibration, paper-play usability | **Not performed; outstanding** |

Atlas recommends that the owner accept U21 once this editorial reconciliation is successfully completed.

## 2. The discrepancy

Atlas found an older summary paragraph in [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-time-and-action-procedure), line 227, that still called the approved actions proposed and joining provisional, and that described surprise, Delay and Ready as if they were in use. The authoritative rules in F11 and F11A were already correct.

**Original:**

> One campaign clock; calendars setting-defined, day86400 seconds, months setting-specific. Session gaps do not advance time automatically. Round six seconds unless shorter interval recorded by GM. Main, movement and reaction each round; main converts to second movement, not reaction. Incidental feasible actions free; no banking. Initiative I=floor((effective DEX+PER)/2), modifier floor((I−50)/10), D20 once; descending by rolled initiative score; ties higher Initiative stat then effective PER then simultaneous. Retain original die on changes. Walking max1 floor(M/5) metres for mobile characters; immobile0. Narrative positions and distances only. Preserve approved assisted movement OD32/F36: >150% load restrictions, >200% immobility, shared load counted once, slowest carrier. Existing attack/grapple/move/dash/stand/defend/observe/stabilize actions retained. F11A aim+10, help+5 max10, hide opposed, cover−10/−20, hunker main, item/interact variable remain proposed where originally proposed. Surprise first round loses actions, not extra round; delay/ready optional advanced, joiners provisional. New spell, channel, command, activation and movement modes require explicit profiles. Concurrent time union, exclusive work cannot overlap, passive processes not active training; interruptions preserve earned progress. Six configurations, Quick Start/Casual details retain proposal status; initiative calibration playtest pending.

**Corrected, complete:**

> One campaign clock; calendars setting-defined, day86400 seconds, months setting-specific. Session gaps do not advance time automatically. Round six seconds unless shorter interval recorded by GM. Main, movement and reaction each round; main converts to second movement, not reaction. Incidental feasible actions free; no banking. Initiative I=floor((effective DEX+PER)/2), modifier floor((I−50)/10), D20 once; descending by rolled initiative score; ties higher Initiative stat then effective PER then simultaneous. Retain original die on changes. Walking max1 floor(M/5) metres for mobile characters; immobile0. Narrative positions and distances only. Preserve approved assisted movement OD32/F36: >150% load restrictions, >200% immobility, shared load counted once, slowest carrier. Existing attack/grapple/move/dash/stand/defend/observe/stabilize actions retained. **Approved working procedures, playtest required (U21-D10, CF-097, CF-098):** Help (the R02 bonus, +5 per helper, max +10 in total); basic Take cover (movement, −10/−20, only from actual accessible cover); Use item and Operate or interact (variable, under their established costs and prerequisites); joining and returning to combat (the action budget belongs to the round, so returning never gives a second turn; [4.4](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#44-joining-and-leaving-mid-encounter)). **Proposed and inactive; no preset uses them:** Aim and its +10, the dedicated Hide action, the special surprise procedure, the hunker-down benefit, Delay and Ready. Ordinary Stealth, awareness and opposed checks remain approved and available; there is no extra round for surprise. New spell, channel, command, activation and movement modes require explicit profiles. Concurrent time union, exclusive work cannot overlap, passive processes not active training; interruptions preserve earned progress. All six configurations are owner-approved (U07-13); initiative calibration playtest pending.

The same paragraph said that Quick Start and Casual details keep proposal status. U07-13 approved all six configurations, so that clause is corrected too.

**Two confirmed repetitions in the same file:**

| Line | Was | Now |
|---|---|---|
| 234 | "provisional surprise/ready/delay status" | "the Proposed, inactive status of special surprise, Ready and Delay (U21-D10)" |
| 384 | Encounter tracker listed "awareness and surprised flag, readied response, delay" as ordinary entries | The three entries for Proposed procedures are marked as left blank unless the owner authorizes a playtest |

The other status references to these procedures in the rules, Game Master and character files already agreed and were left alone.

## 3. Source preservation

The complete originals are in [U21 Final Editorial Reconciliation](../../../Archive/Superseded%20Material/U21%20Final%20Editorial%20Reconciliation.md), pinned to `3c76dd44a9bcce7af6e87c25de99e188a5b3525b`. The 139 earlier entries are unchanged.

| Line | SHA-256 of the original |
|---:|---|
| 227 | `092348c18a44ea2e7588ffb9f9734bbcd01d274292b8bc57c81812a1edce0fe0` |
| 234 | `248891e8f45759586c043eed8dc89fc9663d01825e317b045410ca9837074236` |
| 384 | `ffe29141c0981779b52f7b83d7a48ce0fb859f2f9dde3c76a5d73d7109248bbf` |

These three entries are self-verified only, until Atlas compares them with the source.

## 4. Atlas's independent verification

As reported by the owner. Atlas retrieved repository content independently and compared pinned revisions through the GitHub connector.

**Repository**

- The implementation revision `e2e772e` descends from the accepted baseline `65730d2`, and the combat correction `3c76dd4` descends from `e2e772e`.
- The combat correction is two commits affecting eighteen files.
- Atlas reviewed the implementation evidence and all thirteen implementation judgments.
- U21 had not been prematurely marked closed.

**Archived passages, compared with their pinned original source files**

| Archive category | Exact matches |
|---|---:|
| Superseded and duplicated passages | 117/117 |
| Setting-specific configuration passages | 12/12 |
| Anomaly catalogue and specific ruling blocks | 4/4 |
| Combat timing correction passages | 6/6 |
| **Total** | **139/139** |

No textual discrepancies were found. The four anomaly blocks include the complete twelve-entry GM-only catalogue and its specific mechanical rulings.

**Resources.** The complete Resource Availability Reference Tables file and its Git blob identifier match the implementation baseline exactly. All 320 values are preserved.

**Mechanics.** Atlas inspected the authoritative Optional Rules, Survival and Time and Actions documents and confirmed:

- the round-based combat action budget;
- that leaving mid-turn counts as a taken turn;
- early reactions for arrivals and returning participants;
- that awareness preserves existing initiative;
- the Custom penalty cap and raw feasibility threshold;
- independent optional module selection and the authoritative module configuration table;
- conditional environmental hazards and conditional illness procedures;
- resource depletion and availability integration;
- the Survival conversion formula, and the reverse-transition and repeated-switch safeguards.

The only discrepancy remaining in that targeted review was the summary corrected in section 2.

## 5. Combat timing interpretations confirmed

Atlas confirms that both readings [submitted for checking](Combat%20Timing%20Correction.md#4-how-the-three-timing-issues-are-settled) are consistent with the owner's approved correction:

1. A turn during which a participant leaves combat counts as taken. Returning in the same round cannot grant another turn, even when some of the original action budget is unused.
2. A returning participant may react before their turn under the same awareness, eligibility and remaining reaction allowance conditions as a first-time arrival. Returning does not restore a spent reaction.

Both were already in F11 4.4. No further amendment was needed.

## 6. Reconciliation checks

Self-verification by the implementing agent.

| # | Check | Result |
|---:|---|---|
| 1 | The summary agrees with F11 and F11A | Pass |
| 2 | Joining and returning are not called provisional in it | Pass |
| 3 | Delay and Ready are not described as active in Advanced | Pass |
| 4 | The surprise procedure is not described as active | Pass |
| 5 | Approved basic actions and Proposed special actions are kept apart | Pass |
| 6 | No numerical value or mechanical procedure changed. Every number in the original remains; the only additions are decision and section references | Pass |
| 7 | The complete original is archived verbatim | Pass |
| 8 | Earlier archive files are unchanged | Pass |
| 9 | Links and anchors: none newly broken | Pass |

The fresh-clone read-back happens after the commit and is given in the report to the owner.

## 7. Limits

Atlas did not independently recompute every SHA-256 checksum, rerun every script or desk check, audit links across the repository, conduct human playtesting, complete numerical calibration or establish paper-play usability. Claude's results on checksums, scripts and links remain self-verification.

## 8. Outstanding

- Atlas's targeted read-back of this reconciliation, then formal owner acceptance.
- Human playtesting, numerical calibration and paper-play usability of U21.
