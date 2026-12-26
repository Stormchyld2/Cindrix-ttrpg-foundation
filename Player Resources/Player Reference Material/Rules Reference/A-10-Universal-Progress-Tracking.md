# Rules Reference A-10: Universal Progress Tracking (Extended Tasks)

```
Aid: Rules Reference A-10 Universal Progress Tracking | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-094 Universal Progress Tracking (UPT; CF-051, CF-052) — see each entry
Modules required: none (core). A tracker is used only for an extended task the owning subsystem permits.
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Universal Progress Tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md). Owner-approved design and integration (CF-052); sizes, increments and work intervals are working values **not playtested** [PROVISIONAL calibration]. This module is the **single authoritative extended-task framework**; it consolidates R02's extended-task provisions (see [A-02 §6](A-02-Resolution.md)). The rule is the authority.

## 1. When to use a tracker
**Source:** [CAN-094#universal-progress-tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#universal-progress-tracking) (section 1 content). A progress tracker records accumulated progress toward a task that cannot reasonably be resolved by one check and whose progress is **not already recorded** by an authoritative measure. D100 stays the primary resolution; no die, pool, currency or resolution engine is added. **Ordinary tasks use no tracker** (routine and impossible need no roll; a single uncertain act is one check; use an existing procedure where it suffices). Use a tracker for an extended task: sustained work where progress accumulates over several work intervals (constructing, crafting, repairing, researching, investigating, medical recovery, performing a ritual, infiltrating, developing a settlement, negotiating, containing an emergency), where the owning subsystem allows it. One framework only; where a subsystem already tracks labor hours, training hours or project stages, that record stays authoritative and no second tracker is kept. No tracker, danger tracker, software, grid or hex is mandatory.

## 2. Sizes and records
**Source:** [CAN-094#2-tracker-sizes-and-records](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#2-tracker-sizes-and-records).
| Scope | Size (progress required) |
|---|---|
| Minor extended task | 4 |
| Moderate extended task | 6 |
| Substantial extended task | 8 |
| Major extended task | 12 |
- The GM sets the size **before work begins** with the completion conditions and work interval. A particularly large project has several **stages**, each a standardized tracker (example: three stages of 8, 6, 6); only the current stage is tracked and a completed stage is removed.
- Two interchangeable representations: *numerical* (5/8) or *segmented* (a row of boxes of that size with the first five marked). **Keep one; never both.**
- Four independent things: *scope* (size), *difficulty* (the existing ladder), *work interval* (time per attempt), *accumulated progress*. One tracker per task; several workers share it; no individual progress trackers.

## 3. Advancing progress
**Source:** [CAN-094#3-advancing-progress](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#3-advancing-progress) (OQ-26, CF-052).
| Result of the interval | Progress |
|---|---|
| Failure (and critical failure) | 0 |
| Ordinary success (standard or strong) | +1 |
| Exceptional success (exceptional or critical) | +2 |
| Assured routine work (no roll) | +1 per completed work interval |
- All D100 thresholds are unchanged; other fictional effects of a degree apply as the resolution rules say.
- **One check per work interval**, by the person the cooperation method makes responsible, at the difficulty and modifiers of the existing ladder; no extra roll for the same interval.
- **Assured routine work:** the worker is qualified, has equipment and materials and faces no meaningful uncertainty: +1 with no roll. Any separate quality or consequence check the owning subsystem requires is still made.
- **Failure does not erase progress; a critical failure removes none automatically.** A failure has the consequence the rules and circumstances justify (lost time, wasted materials, detection, instability, actual damage), declared in advance where the risk could be perceived. A critical failure keeps its declared consequence and complication. Progress is removed only where the consequence would cause that loss in the fiction (a collapse that destroys the work). No progress is lost by default.
- **Retries and pushes** apply to the interval's check as in Resolution; a push never provides a free work interval or more than the one result of the interval.
- **Requirements are not bypassed:** competency, tool, material, resource and time requirements still apply and each interval consumes them. Exceptional success advances abstract task progress only; it does not satisfy mandatory training hours, required labor, resource expenditure or an established assessment.

## 4. Declared before work begins
**Source:** [CAN-094#4-declared-before-work-begins](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#4-declared-before-work-begins). The GM establishes before work starts: the goal and **completion conditions**; the **size**; the **deadline** and consequences where there is one; the **work interval** (an actual span of in-game time chosen for the task, not imposed on unrelated activities); the lead competency and prerequisites; the difficulty; and any **danger trigger**. The work interval is not subdivided later to generate extra progress; it changes only if circumstances materially change, and the change is recorded.

## 5. Cooperation
**Source:** [CAN-094#5-cooperation](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#5-cooperation). Choose one method per participant per work interval.
- **Assisted work:** one **qualified lead** performs the task; others help under R02 (up to two eligible helpers, +5 each, +10 total; the Help action). **One check** is made; the result gives the interval's progress to the one tracker; helpers make no check and add no progress. Typical: disarming an explosive, repairing a small engine, surgery.
- **Parallel work:** several **qualified participants** each perform a **divisible portion** in the same interval; each makes **their own check** (or earns assured routine progress); each result is added to the **one shared tracker**. Typical: constructing a building, searching a large building, harvesting a field. The GM declares the task's **divisibility** and **parallel capacity** (participants it can usefully take at once, set by portions, workspace, equipment, materials and qualified personnel); participants beyond capacity cannot contribute in parallel. Each parallel participant must meet the competency, tool and material requirements. A hired work crew contributes as parallel workers under the same limits, or through a labor-hour record where one governs the work; employing a crew does not use an employer's command limit.
- **Exclusivity:** in one work interval a participant contributes by **only one method** (lead, helper or parallel worker). No contribution is counted twice; no extra cooperation bonus or teamwork mechanic exists beyond R02.

## 6. Interruptions, retention and completion
**Source:** [CAN-094#6-interruptions-retention-and-completion](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#6-interruptions-retention-and-completion).
- **Retention:** progress is kept by default, through voluntary breaks, between sessions and while suspended; real-world session boundaries change nothing.
- **Suspension:** work is suspended while required materials, equipment or qualified personnel are unavailable; no additional bookkeeping unless active deterioration warrants it.
- **Loss** only for a causal reason: environmental damage or deliberate destruction removes the **affected** progress (the GM states how much); an interruption of a time-sensitive process applies that process's established consequences. Elapsed time and resources keep their existing records; no second clock or ledger.
- **Completion:** the task is complete when progress **reaches its size**; **no additional completion check** (mandatory assessments, inspections and qualification requirements of the owning subsystem stay). **Excess progress is discarded**: nothing carries to another task or stage. A completed tracker is removed.
- **Milestones** are optional; declare one only where it yields a meaningful result.

## 7. Independent danger tracking (optional)
**Source:** [CAN-094#7-independent-danger-tracking](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#7-independent-danger-tracking). A danger tracker (same sizes 4, 6, 8, 12) represents a genuine **escalating threat** attached to the work (a failing structure, a rising alarm, a spreading hazard). Use one only when such a threat exists; none is compulsory. The GM declares before work: the threat, its size, **what advances it** (established events, elapsed time or consequences of actions) and its **predetermined consequence** on completion. It does **not** advance whenever a progress check fails, unless the declared trigger applies. Reuse existing threat mechanics (psychological pressure, an investigation alert marker, deterioration, a scheduled world event) instead of adding a duplicate danger tracker. On completion the predetermined consequence occurs. If progress and danger complete in the same interval, **both outcomes apply** unless one logically prevents the other; the GM judges from the fiction; no fixed order.

## 8. Minimal bookkeeping
**Source:** [CAN-094#8-minimal-bookkeeping](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#8-minimal-bookkeeping). No tracker for ordinary tasks; none compulsory for danger; no duplicate numerical and segmented records; no duplicate time or resource records; no separate progression currency; no check for assured routine work; no mandatory milestones; no tracking of suspended projects without deterioration; no universal work interval. **Record only:** the task, size, current progress (one representation), work interval, who may contribute in parallel (if used), the danger tracker with trigger and consequence (if used), and the prerequisite or suspension reason.
Tracker line: task | size | progress (5/8 or boxes) | interval | method (assisted or parallel, capacity) | danger (size, n, trigger, consequence) | notes.

## 9. Integration with other subsystems
**Source:** [CAN-094#9-integration-with-existing-subsystems](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#9-integration-with-existing-subsystems).
| Subsystem | Treatment |
|---|---|
| Crafting and Construction | Their hours, stages and checks remain authoritative; no tracker for work whose progress those records measure; a tracker may represent work with no such record (a repair with no hour figure). Exceptional success does not shorten required labor hours. |
| Advancement and Training | Training hours and assessments remain authoritative; no exceptional success credits hours. |
| Investigation and research | Grades 1 to 4 use tracker sizes 4, 6, 8 and 12; difficulty modifiers, work intervals, essential clue access and the alert procedure are unchanged. Specialized investigation procedures keep their approved values (complex-objective targets 2, 3, 3, 5 for grades 1 to 4; defender trace targets 3 at grades 1 and 2, 6 at grades 3 and 4); the three-step alert marker is preserved. |
| Factions and Followers | Faction project clocks already use sizes 4, 6, 8 and 12; one tracker per project; advance by evidenced milestones, checks and routine intervals, or both, crediting each accomplishment once; cap at target and real prerequisites, costs, labor, time and standing tiers unchanged. A separate danger tracker is permitted only for a declared escalating threat. |
| Injuries, disease, medical recovery | Existing recovery rules own recovery time; a tracker only for extended treatment with no such record. |
| Rituals, exploration, negotiation, settlement development | A tracker may be used under the owning rule; its prerequisites and costs still apply. |
| Time and Actions | Work intervals are mechanical time; assistance is the Help action and R02. |
| Resolution | Outcomes use existing degrees and consequences; no threshold added. |
| Pressure, hazards, deterioration, alerts | Reused as danger instead of a duplicate tracker. |

## 10. Consolidation of R02 and worked example
**Source:** [CAN-094#consolidation-of-r02-cf-052](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#consolidation-of-r02-cf-052) (Mixed in the index; the Approved parts shown). The old R02 extended-task provisions (default targets 3, 6 and 10; progress +1 to +4; default loss of progress on critical failure; parallel contributors using assistance) are replaced; R02 assistance, retries, pushes and combined skills remain in Resolution except where section 5 applies to extended tasks. A change in expected task length compared with the old figures is a playtesting and calibration consideration; no corrective modifier was introduced.
*Worked example (fixture only; not canon or a default).* Rewiring a building, moderate size 6, parallel, half-day interval, parallel capacity 3. Interval 1: ordinary, failure, ordinary = 2 (2/6). A fourth qualified helper cannot contribute (capacity 3). Interval 2: one exceptional (+2) and two ordinary (+1 each) = 4 more (6/6). Complete with no further check; any extra progress is discarded.
