# UPT Evidence: Universal Progress Tracking

Desk verification of [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) (decision CF-051). **Self-verification by the implementing agent; not independent verification, not a playtest, not calibration.** The checks run a reference implementation of the written procedure against the Foundation's existing D100 degree rules, so they show the text is internally consistent, computable and compatible with the unchanged existing rules. They do not show that the sizes, increments or tracker lengths are balanced.

Result: 30 of 30 checks pass.

| ID | Check | Result | Detail |
|---|---|---|---|
| U-01 | Standard sizes are exactly 4, 6, 8 and 12; sizes 3, 5, 7, 10 are not standard trackers | Pass |  |
| U-02 | Numerical and segmented records are interchangeable: all progress values 0..size for all four sizes convert both ways without loss (4+6+8+12 sizes, 7+9+11+15 = 42 states) | Pass |  |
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
| C-01 | R02 text unchanged: targets 3/6/10, standard +1 ... critical +4, critical failure setback (module does not modify R02) | Pass |  |
| C-02 | Faction progress clocks 4/6/8/12 and their rules are present and untouched | Pass |  |
| C-03 | Crafting labor hours, elapsed time and Investigation alert marker remain | Pass |  |
| C-04 | Module states: no tracker for ordinary tasks, no compulsory danger tracker, one representation only, no duplicate authoritative record | Pass |  |
| C-05 | Genre neutrality: no setting names or game-specific canon | Pass |  |
| C-06 | Open decisions OQ-25 to OQ-28 named and R02 stated as unchanged until decided | Pass |  |
| C-07 | Required elements present: exceptional success does not satisfy training hours; both outcomes apply on simultaneous completion; excess not transferred | Pass |  |

## Baseline reconciliation findings

| Existing mechanic | Finding |
|---|---|
| Resolution R02 extended tasks | The existing equivalent: targets 3/6/10, progress 0 to +4 by degree, critical failure setback (normally -1 progress), routine +1 per interval, no overflow, retention on stop and resume, parallel contributors use assistance. Overlaps the new module; four differences (sizes, increments, setback, parallel). **Conflict: OQ-25 to OQ-28.** |
| Game Foundations, Optional Rules, Investigation | Summaries and the F15A and F15B grade table (3, 6, 6, 10) restate R02. Affected if R02 is consolidated (OQ-25, OQ-28). Unchanged. |
| Factions and Followers progress clocks | Already 4, 6, 8, 12; advance on evidenced milestones; same sizes, no conflict. Unchanged. |
| Crafting, Construction | Labor hours, elapsed time, one D100 per stage are authoritative; no second tracker. No conflict. |
| Advancement and Training | Credited hours and assessments authoritative; exceptional success credits nothing. No conflict. |
| Investigation F15A alert marker (three steps) | Existing threat mechanic; preserved and reused instead of a danger tracker. |
| Psychology pressure, F22C deterioration, F24 events | Existing threat mechanics; reused as danger. No conflict. |
| Assistance (R02, F11A Help) | Reused unchanged for assisted work. The R02 sentence that parallel contributors use assistance conflicts with the owner-approved parallel method (OQ-25). |

## Expected work intervals to complete a tracker (exact, no assistance, one check per interval, no routine work)

These tables inform the owner decisions; they validate nothing about balance.

**Provisional mapping A (standard and strong = +1; exceptional and critical = +2). Columns: size 4, 6, 8, 12.**

| Target T | 4 | 6 | 8 | 12 |
|---|---|---|---|---|
| 30 | 11.6 | 17.1 | 22.7 | 33.8 |
| 50 | 6.9 | 10.3 | 13.6 | 20.3 |
| 70 | 5.0 | 7.3 | 9.7 | 14.5 |

**Alternative mapping B (standard = +1; strong, exceptional, critical = +2).**

| Target T | 4 | 6 | 8 | 12 |
|---|---|---|---|---|
| 30 | 9.6 | 14.1 | 18.5 | 27.4 |
| 50 | 5.8 | 8.4 | 11.1 | 16.4 |
| 70 | 4.1 | 6.0 | 7.9 | 11.7 |

**Existing R02 (progress 1/2/3/4 by degree), targets 3, 6, 10 for comparison.**

| Target T | 3 | 6 | 10 |
|---|---|---|---|
| 30 | 6.8 | 12.6 | 20.3 |
| 50 | 4.1 | 7.6 | 12.3 |
| 70 | 2.9 | 5.5 | 8.8 |

## Not verified

Human playtesting; calibration of sizes, increments and work intervals; practical paper usability at a table (the tracker line is a single line and judged by inspection only); interaction effects in a full campaign; independent verification.
