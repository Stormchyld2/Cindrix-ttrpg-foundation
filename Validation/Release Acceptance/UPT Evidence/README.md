# UPT Evidence: Universal Progress Tracking

Desk verification of [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) (decisions CF-051 and CF-052). **Self-verification by the implementing agent; not independent verification, not a playtest, not calibration.** The checks run a reference implementation of the written procedure against the Foundation's existing D100 degree rules, so they show the text is internally consistent, computable and compatible with the unchanged existing rules. They do not show that the sizes, increments or tracker lengths are balanced.

Result: 41 of 41 checks pass (third run, after Atlas's review of `d17c6c2` and the CF-053 corrections; the earlier runs were 30 before the owner decisions of 2026-12-23 21:33Z and 38 after them).

| ID | Check | Result | Detail |
|---|---|---|---|
| U-01 | Standard sizes are exactly 4, 6, 8 and 12; sizes 3, 5, 7, 10 are not standard trackers | Pass |  |
| U-02 | Numerical and segmented records are interchangeable: all progress values 0..size for all four sizes convert both ways without loss (5+7+9+13 = 34 states including zero) | Pass | 34 states |
| U-03a | Advancement over all 99 targets x 100 rolls: failure and critical failure 0; standard and strong +1; exceptional and critical +2 (no new threshold used) | Pass |  |
| U-03b | Degree probabilities from the rules sum to 1 for every target; critical success and critical failure are 1% each (matches Resolution's published table formulas) | Pass |  |
| U-03c | Computed degree distribution equals Resolution's published formula (exceptional, strong, standard, failure) for every target 1..99 | Pass |  |
| U-03d | Expected progress per interval at T=50: mapping A (provisional) 0.60; mapping B 0.75; R02 table 0.86 | Pass | (0.6, 0.75, 0.86) |
| U-04 | Failure and critical failure leave accumulated progress unchanged (no default setback) | Pass |  |
| U-05 | Assured routine work adds +1 per completed interval with no roll: 3 intervals -> 3/4 | Pass |  |
| U-06a | Assisted work: one check, helpers +5 each maximum +10 (skill 55, difficult -20, two helpers = 45; three helpers still 45) | Pass |  |
| U-06b | Assisted work awards the result of the one lead check once to the one tracker (roll 30 vs 45 = standard -> +1; helpers add no progress) | Pass |  |
| U-07a | Parallel work: capacity 3 with four qualified workers -> the fourth cannot contribute (1+0+1 = 2/6, not 4/6) | Pass |  |
| U-07b | Parallel work: further interval 2+1+1 = 4 reaches 6/6 (Example 1); completion with no further check | Pass |  |
| U-07c | Exclusivity: a person assisting a lead in an interval cannot also contribute in parallel in the same interval; one method per person per interval | Pass |  |
| U-08a | Voluntary breaks, session boundaries and suspension retain progress; suspended work adds nothing | Pass |  |
| U-08b | Deterioration removes only the affected progress (3 -> 1) and never below 0 | Pass |  |
| U-09a | Completion at the size with no extra check; excess progress (7+2-8 = 1) is discarded and not carried | Pass |  |
| U-09b | Staged project 8+6+6: stages complete in order; only the current stage is tracked; excess of one stage does not feed the next | Pass |  |
| U-10 | Milestones are optional: none declared -> none triggered; declared 4 of 8 triggers once | Pass |  |
| U-11 | Danger tracker (sizes 4/6/8/12) advances only on its declared trigger: three failed progress checks leave it at 0; four trigger events complete it and fire its consequence once | Pass |  |
| U-12 | Simultaneous completion: both outcomes apply unless one logically prevents the other | Pass |  |
| U-13a | Example 1 reproduced: 2/6 then +4 = 6/6 complete | Pass |  |
| U-13b | Example 2 reproduced: 3/8, then roofing destroyed 2 -> 1/8 | Pass |  |
| U-13c | Example 3 reproduced: 5/8, suspension keeps 5, completes exactly at 8/8 | Pass |  |
| C-01 | Superseded R02 extended-task numbers no longer appear in the active rules and all are preserved in the archive | Pass | checked 5 provisions |
| C-01b | Archive integrity: SHA-256 of every archived original matches its text | Pass | 22 entries |
| C-01c | Undo-reconstruction: reversing the recorded replacements reproduces the 8 touched files at the pre-consolidation revision exactly, including the closeout entries (nothing else changed) | Pass | 8 files, 6 closeout entries |
| C-01d | Retained R02 provisions present in Resolution: helpers +5 maximum two, retries, optional push, pushing clarification, combined skills lead or lowest | Pass |  |
| C-02 | Faction progress clocks 4/6/8/12 and their rules are present and untouched | Pass |  |
| C-03 | Crafting labor hours, elapsed time and Investigation alert marker remain | Pass |  |
| C-04 | Module states: no tracker for ordinary tasks, no compulsory danger tracker, one representation only, no duplicate authoritative record | Pass |  |
| C-05 | Genre neutrality: no setting names or game-specific canon | Pass |  |
| C-06 | Module records the four owner decisions (OQ-25 to OQ-28) as resolved by CF-052 and states the consolidation; no pending-decision wording remains | Pass |  |
| C-08 | Investigation grades 1 to 4 now 4, 6, 8, 12; difficulty modifiers 0, -10, -20, -30, grade 0 and the three-step alert marker unchanged | Pass |  |
| C-09 | Game Foundations, Optional Rules, Game Master Rules and Resolution summaries point to the single framework | Pass |  |
| C-10 | Resolution worked example 4 and Game Master example reproduce: standard, strong, failure, exceptional, standard, strong = 1+1+0+2+1+1 = 6 progress in six intervals | Pass |  |
| C-11 | Investigation application (module Example 4): grade 3 size 8; 1,0,1,2 = 4/8; retained while suspended | Pass |  |
| C-13 | Whole-tree scan of every active file (outside Archive, Research, Validation and the registers' history) finds none of 14 stale extended-task phrasings | Pass | [] |
| C-14 | Investigation summary and both grade tables (the F15 table and the physical and system table) show 4, 6, 8, 12; intervals and difficulties unchanged | Pass |  |
| C-15 | Specialized investigation targets preserved unchanged and labelled: complex objective 2, 3, 3, 5 (half the former figure rounded up: ceil(3/2), ceil(6/2), ceil(6/2), ceil(10/2)); defender trace 3 and 6 | Pass |  |
| C-12 | Critical failure: progress unchanged and no automatic loss; only an explicit causal loss reduces it | Pass |  |
| C-07 | Required elements present: exceptional success does not satisfy training hours; both outcomes apply on simultaneous completion; excess not transferred | Pass |  |

## Baseline reconciliation findings

| Existing mechanic | Finding |
|---|---|
| Resolution R02 extended tasks | The existing equivalent: targets 3/6/10, progress 0 to +4 by degree, critical failure setback (normally -1 progress), routine +1 per interval, no overflow, retention on stop and resume, parallel contributors use assistance. Overlaps the new module; four differences (sizes, increments, setback, parallel). **Conflict resolved by the owner (OQ-25 to OQ-28, CF-052): consolidated into the module; the superseded provisions are archived intact.** |
| Game Foundations, Optional Rules, Investigation | Summaries and the F15A and F15B grade table (3, 6, 6, 10) restate R02. Affected if R02 is consolidated (OQ-25, OQ-28). Unchanged. |
| Factions and Followers progress clocks | Already 4, 6, 8, 12; advance on evidenced milestones; same sizes, no conflict. Unchanged. |
| Crafting, Construction | Labor hours, elapsed time, one D100 per stage are authoritative; no second tracker. No conflict. |
| Advancement and Training | Credited hours and assessments authoritative; exceptional success credits nothing. No conflict. |
| Investigation F15A alert marker (three steps) | Existing threat mechanic; preserved and reused instead of a danger tracker. |
| Psychology pressure, F22C deterioration, F24 events | Existing threat mechanics; reused as danger. No conflict. |
| Assistance (R02, F11A Help) | Reused unchanged for assisted work. The R02 sentence that parallel contributors use assistance conflicts with the owner-approved parallel method (OQ-25). |

## Corrections after Atlas's independent review (CF-053)

Atlas's review of `d17c6c2` (reported by the owner, 2026-12-24) confirmed the approved progress framework, the success mapping, the failure consequences, the cooperation procedures and all 16 archived original passages, and found residual stale wording and one counting error in this evidence. All are corrected:

- **U-02 count.** The four tracker sizes have **34** progress states including zero (5 + 7 + 9 + 13: each size contributes size + 1). The earlier text said 42, an arithmetic error (it added 3 to each size). The check now asserts 34.
- **Stale statements in the active rules** (not found by the earlier checks, which scanned only some files and some phrasings): the Investigation summary (targets3/6/6/10), the physical and system grade table (progress 3, 6, 6, 10), the R02 reference in the abstract security checks, one "R02 extended progress" label in Optional Rules, and the Resolution summary line (targets3/6/10, progress4/3/2/1/0). All now state the standard sizes; the superseded wording is archived as entries 17 to 22 with SHA-256. Check C-13 now scans **every active file** for 14 stale phrasings, and C-14 and C-15 check the grade tables and the preserved specialized targets.
- **Earlier claim withdrawn.** The statement in verification section 29 that no superseded figure remained in the active rules was not accurate when written; it is corrected there.
- **Specialized investigation targets.** The complex-objective rule was written as "half grade target rounded up". It is now stated with its approved values (2, 3, 3, 5 for grades 1 to 4) so it is **not** silently recalibrated to the new grade sizes (which would give 2, 3, 4, 6); the defender trace targets (3 and 6) are likewise unchanged. They are labelled as specialized targets, not standard tracker sizes. Whether they should scale with the new sizes is noted for the owner and is not decided here.

## Playtesting and calibration considerations: change in expected task duration

Recorded as considerations only; **no corrective modifier has been introduced** (owner direction). Exact expected work intervals to complete the task, one check per interval, no assistance and no routine work. Each cell is *old R02 (targets 3, 6, 10; progress +1 to +4)* to *consolidated module (sizes 4, 6, 8, 12; +1 standard and strong, +2 exceptional and critical)*.

| Investigation grade | T=30 | T=50 | T=70 |
|---|---|---|---|
| Grade 1 (size 3 to 4) | 6.8 to 11.6 | 4.1 to 6.9 | 2.9 to 5.0 |
| Grade 2 (size 6 to 6) | 12.6 to 17.1 | 7.6 to 10.3 | 5.5 to 7.3 |
| Grade 3 (size 6 to 8) | 12.6 to 22.7 | 7.6 to 13.6 | 5.5 to 9.7 |
| Grade 4 (size 10 to 12) | 20.3 to 33.8 | 12.3 to 20.3 | 8.8 to 14.5 |

Size 6 alone, to isolate the increment change:

| Case | T=30 | T=50 | T=70 |
|---|---|---|---|
| Size 6, old increments to new | 12.6 to 17.1 | 7.6 to 10.3 | 5.5 to 7.3 |

Effect: tasks take longer than under R02 because strong, exceptional and critical results now add less (a strong success +1 instead of +2, exceptional +2 instead of +3, critical +2 instead of +4) and, for grades 1, 3 and 4, the sizes are larger.

## Not verified

Human playtesting; calibration of sizes, increments and work intervals (including the longer expected durations above); practical paper usability at a table; independent verification (Atlas's targeted verification is pending and is not claimed here).
