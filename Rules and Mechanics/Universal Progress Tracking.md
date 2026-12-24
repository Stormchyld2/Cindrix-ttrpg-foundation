# Universal Progress Tracking

- Record ID: UPT (decisions CF-051 and CF-052)
- Owner / authority: owner-approved design in [Comparative SRD Research, section 018](../Research/External%20References/Comparative%20SRD%20Research.md#018--owner-approved-universal-progress-tracking-2026-12-23); implementation authorized by the owner on 2026-12-23 15:03Z; the four integration decisions (OQ-25 to OQ-28) were resolved by the owner on 2026-12-23 21:33Z and are recorded under CF-052.
- Approval classification: the design and its integration with the existing rules are **owner-approved** (section 018; CF-052). This module is the **single authoritative extended-task framework** and consolidates R02's extended-task provisions (see [Consolidation of R02](#consolidation-of-r02-cf-052)). Sizes, increments and work intervals are working values that have not been playtested; playtesting and calibration obligations are preserved.
- Related records: [Resolution](Resolution.md) (D100 degrees, R02 assistance and extended tasks, consequences), [Time and Actions](Time%20and%20Actions.md) (F11, F11A Help), [Crafting](Crafting.md), [Construction](Construction.md), [Investigation](Investigation.md), [Advancement and Training](Advancement%20and%20Training.md), [Factions and Followers](Factions%20and%20Followers.md) (progress clocks), [Psychology](Psychology.md) (pressure), [World Simulation](World%20Simulation.md) (F24).

## 1. Purpose and applicability

A **progress tracker** records accumulated progress toward a task that cannot reasonably be resolved by one check and whose progress is **not already recorded** by an authoritative measure. It is genre-neutral and paper-first: a pencil and a line on a record suffice. D100 remains the primary resolution mechanic; this module adds no die, pool, currency or resolution engine.

- **Ordinary tasks use no tracker.** Routine and impossible actions need no roll; a single uncertain act is one check; where an existing resolution procedure is sufficient, it is used.
- **Use a tracker** only for an extended task: sustained work where progress accumulates over several work intervals (examples: constructing, crafting, repairing, researching, investigating, medical recovery, performing a ritual, infiltrating, developing a settlement, negotiating, containing an emergency), and only where the owning subsystem's rules allow it.
- **One framework.** This is the only extended-task procedure in the Foundation; no other tracker is kept for the same work.
- **Do not duplicate an authoritative record.** Where a subsystem already tracks completed labor hours, training hours, project stages or another measurable progress, that record stays authoritative and no second tracker is kept for the same work (section 9).
- No tracker is mandatory, no danger tracker is compulsory, no software, grid or hex is needed.

## 2. Tracker sizes and records

| Scope | Size (progress required) |
|---|---|
| Minor extended task | 4 |
| Moderate extended task | 6 |
| Substantial extended task | 8 |
| Major extended task | 12 |

- The GM sets the size **before work begins**, with the task's completion conditions and work interval (section 4).
- A **particularly large project** consists of several **stages**, each a standardized tracker of one of these sizes representing a distinct necessary body of work (for example a major project of three stages: 8, 6, 6). Only the current stage is tracked; a completed stage tracker is removed.
- **Two interchangeable representations.** *Numerical*: written as progress over size, such as 5/8. *Segmented*: a row of boxes of that size with the first five marked. They mean the same thing. **Keep one; never maintain both** for the same tracker.
- **Four independent things.** *Scope* is how much work (the size). *Difficulty* is how hard each check is (the existing difficulty ladder). *Work interval* is the time one attempt takes. *Accumulated progress* is what has been achieved. Easy work can be lengthy (a large size, easy checks); hard work can be brief (a small size, hard checks).
- **One tracker per task.** Several workers on one task share one tracker (section 5). No individual progress trackers are kept.

## 3. Advancing progress

| Result of the interval | Progress |
|---|---|
| Failure | 0 |
| Ordinary success | +1 |
| Exceptional success | +2 |
| Assured routine work (no roll) | +1 per completed work interval |

**Outcome terminology (owner decision OQ-26, CF-052).** All existing D100 outcome thresholds and other outcome effects are preserved; this module adds no threshold. A **standard or strong** success is an **ordinary success** (+1 abstract progress). An **exceptional or critical** success is an **exceptional success** (+2). A failure or a critical failure advances no progress. Other effects of a degree (the fictional benefits of a strong, exceptional or critical result, and the consequences and complication of a critical failure) apply as the existing resolution rules say.

- **One check per work interval** is made by the person the method of section 5 makes responsible. The check is made at the difficulty and with the modifiers of the existing ladder. No extra roll is made for the same work interval.
- **Assured routine work.** If the worker is qualified, has the equipment and materials and faces no meaningful uncertainty (the Foundation's existing definition of routine), the completed interval adds +1 with no roll. Any separate check the owning subsystem requires for quality or consequence is still made as that subsystem says.
- **Failure does not erase accumulated progress; a critical failure removes none automatically (OQ-27, CF-052).** A failure has the consequence the existing resolution rules and the circumstances justify (lost time, wasted materials, detection, instability, actual damage), declared in advance where the risk could be perceived. A critical failure keeps its existing declared consequence and complication (R01). Accumulated progress is removed **only** where the consequence would cause that loss in the fiction (for example a collapse that destroys the work done). No progress is lost by default.
- **Retries and pushes.** R02 retries and the optional push apply to the interval's check as written in [Resolution](Resolution.md). A push never provides a free work interval and never advances progress beyond the one result of the interval.
- **Requirements are not bypassed.** Competency, tool, material, resource and time requirements of the task still apply, and each interval consumes them as the owning rules say. **Exceptional success advances abstract task progress only.** It does not satisfy mandatory training hours, required physical labor, resource expenditure or an established assessment requirement.

## 4. Declared before work begins

The GM establishes, before work starts: the goal and **completion conditions**; the **size**; the **deadline** and consequences where the task has one; the **work interval** (an actual span of in-game time, chosen for the task and not imposed on unrelated activities); the lead competency and prerequisites; the difficulty; and any **danger trigger** (section 7). The work interval is **not subdivided** later to generate extra progress. It changes only if circumstances materially change, and the change is recorded.

## 5. Cooperation

Two distinct methods. Choose one for each participant for each work interval.

**Assisted work.** One **qualified lead** performs the task. Others help under the existing assistance mechanics ([Resolution](Resolution.md) R02: up to two eligible helpers, +5 each, total +10; F11A Help). **One check** is made. The result gives the interval's progress to the one tracker. Helpers make no check and add no progress of their own. Typical: a task where one person must do the delicate work while others support (disarming an explosive, repairing a small engine, surgery).

**Parallel work.** Several **qualified participants** each perform a **divisible portion** of the task during the same work interval. Each participant makes **their own check** (or earns assured routine progress) and the progress from each is added to the **one shared tracker** when their interval is completed. Typical: constructing a building, searching a large building, harvesting a field.
- The GM declares the task's **divisibility** and its **parallel capacity**: the number of participants the task can usefully take at once, set by the portions available, the workspace, the equipment, the materials and the qualified personnel. Participants beyond the capacity cannot contribute through parallel work.
- Each parallel participant must satisfy the task's competency, tool and material requirements.
- A **hired work crew** contributes as parallel workers under these same limits, or through the labor-hour record where one governs the work. Employing the crew does not use an employer's F23A command limit ([Helpers and work crews](Factions%20and%20Followers.md#2a-helpers-and-work-crews-u18-08), U18-08).

**Exclusivity.** A participant contributes **by only one method in a work interval**: as the lead, as a helper, or as a parallel worker. A helper to a lead does not also contribute progress in parallel in that interval. No contribution is counted twice, and **no extra cooperation bonus or separate teamwork mechanic** exists beyond R02 assistance.

## 6. Interruptions, retention and completion

**Retention.** Accumulated progress is **kept by default**: during voluntary breaks, between sessions, and while a project is suspended. Real-world session boundaries change nothing.
**Suspension.** Work is **suspended** while required materials, equipment or qualified personnel are unavailable. A suspended project needs **no additional bookkeeping** unless active deterioration warrants it.
**Loss.** Progress is removed only for a causal reason: environmental damage or deliberate destruction removes the **affected** progress (the GM states how much of the work was affected); an interruption of a time-sensitive process applies the established consequences of that process.
**Elapsed time and resources** keep their existing records; progress adds no second clock or ledger.

**Completion.** The task is complete when accumulated progress **reaches its size**. There is **no additional completion check**. This prohibits only redundant checks introduced by this module: mandatory assessments, inspections and qualification requirements of the owning subsystem stay. **Excess progress does not automatically transfer** to another task or stage; nothing is carried over. A completed tracker is removed from active tracking.

**Milestones** are optional. Declare one only where it yields a meaningful result (a usable partial product, an access gained, an interim effect). No milestone is mandatory and none is tracked unless declared.

## 7. Independent danger tracking

An optional **danger tracker** of the same sizes (4, 6, 8, 12) represents a genuine **escalating threat** attached to the work (a failing structure, a rising alarm, a spreading hazard).
- Use one only when such a threat exists. **No danger tracker is compulsory.**
- The GM declares before work: the threat, its size, **what advances it** (established events, elapsed time or consequences of actions), and its **predetermined consequence** on completion.
- It **does not advance whenever a progress check fails**, unless the circumstances declared as its trigger apply.
- **Reuse existing threat mechanics.** Where an existing pressure, hazard, alert or deterioration mechanic already represents the threat (for example psychological pressure, an F15A alert marker, F22C deterioration, an F24 scheduled event), use that mechanic and do not add a duplicate danger tracker.
- When the danger tracker completes, its predetermined consequence occurs.
- **Simultaneous completion.** If progress and danger both complete in the same work interval, **both established outcomes apply** unless one logically prevents the other; the GM judges that from the fiction (for example completing the repair may prevent the failure that the filled danger would cause). No fixed order and no separate resolution is added.

## 8. Minimal bookkeeping

No tracker for ordinary tasks; no compulsory danger tracker; no duplicate numerical and segmented records; no duplicate time or resource records; no separate progression currency; no check for assured routine work; no mandatory milestones; no tracking of suspended projects without deterioration; no universal work interval. **Record only:** the task, size, current progress (one representation), work interval, who may contribute in parallel (if used), the danger tracker and its trigger and consequence (if used), and the prerequisite or suspension reason.

Tracker line: task | size | progress (5/8 or boxes) | interval | method (assisted or parallel, capacity) | danger (size, n, trigger, consequence) | notes.

## 9. Integration with existing subsystems

| Subsystem | Treatment |
|---|---|
| Crafting and Construction (labor hours, elapsed time, stages, one D100 per stage) | Their hours, stages and checks remain authoritative. Use no tracker for work whose progress those records already measure. A tracker may represent work with no such record (a repair with no hour figure, for example). Exceptional success does not shorten required labor hours. |
| Advancement and Training (credited hours, assessment) | Training hours and assessments remain authoritative; no tracker replaces them and no exceptional success credits hours. |
| Investigation and research (F15A and F15B grades, alert marker) | Grades 1 to 4 use tracker sizes 4, 6, 8 and 12 (OQ-28, CF-052); difficulty modifiers, work intervals, essential clue access and the alert procedure are unchanged. Specialized investigation procedures keep their approved values and are not standard tracker sizes: the complex-objective targets (2, 3, 3, 5 for grades 1 to 4) and the defender trace targets (3 at grades 1 and 2, 6 at grades 3 and 4). The three-step alert marker is an existing threat mechanic and is preserved. |
| Factions and Followers (progress clocks of 4, 6, 8 and 12 steps) | The faction project clocks already use these sizes. One tracker per project. It may advance by evidenced milestones, by this module's checks and routine intervals, or both, and each accomplishment is credited once ([Faction projects](Factions%20and%20Followers.md#faction-projects-u18-07), U18-07). The cap at target, real prerequisites, costs, labor, time and standing tiers are unchanged. A danger tracker may represent a declared threat to the project. |
| Injuries, disease, medical recovery | Existing recovery rules own recovery time; a tracker is used only where an extended treatment has no such record. |
| Rituals, exploration, negotiation, settlement development | A tracker may be used under the owning rule; the owning rule's prerequisites and costs still apply. |
| Time and Actions (F11, F11A) | Work intervals are F11 time; assistance is F11A Help and R02. |
| Resolution | Outcomes use the existing degrees and consequences; no threshold is added. |
| Pressure, hazards, deterioration, alerts | Reused as danger instead of a duplicate tracker (section 7). |

## Consolidation of R02 (CF-052)

The owner resolved the integration decisions on 2026-12-23: this module is the **single authoritative extended-task framework** (OQ-25). It replaces the R02 extended-task provisions (default targets 3, 6 and 10; progress +1 to +4; the default critical-failure loss of progress; and the statement that parallel contributors use assistance), which are archived intact in [Resolution R02 Extended-Task Progress](../Archive/Superseded%20Material/Resolution%20R02%20Extended-Task%20Progress.md). **Preserved in [Resolution](Resolution.md), and not superseded:** assistance (up to two eligible helpers, +5 each, +10 total), retries, the optional push and the pushing clarification of 2026-12-15, and combined skills; they are superseded only where the cooperation provisions of section 5 apply to extended tasks. Retained R02 extended-task provisions are carried into sections 3, 4 and 6: declared goal, prerequisites, lead skill, interval, size, deadline and consequences; actual time and resources per interval; completion at the size with no overflow; retention on stop and resume; no extra roll in a work interval; routine progress without a roll.

The change in expected task length (smaller increments than the old +1 to +4 for strong, exceptional and critical results, and different sizes) is a **playtesting and calibration consideration**; no corrective modifier has been introduced. The comparison is in the [UPT Evidence](../Validation/Release%20Acceptance/UPT%20Evidence/README.md).

## 10. Worked examples

Fixtures only; no example is canon or a default.

**Example 1, modern: rewiring a building (moderate, size 6, parallel).** The GM sets size 6, a work interval of half a day, and a parallel capacity of 3 (three separable circuits, tools for three). Three qualified electricians each make a check per interval. Interval 1: results ordinary, failure, ordinary: +1 +0 +1 = 2 (2/6). A fourth qualified helper cannot contribute: capacity is 3. Interval 2: one exceptional (+2), two ordinary (+1 each): 4 more (6/6). The task completes with no further check. Had interval 2 produced 5, the extra 1 would be discarded, not carried to another job.

**Example 2, survival: building a shelter (substantial, size 8, assisted lead, danger 4).** Weather is closing in. The GM declares a work interval of half a day, a danger tracker of 4 that advances one box for each full day the shelter stays unroofed (elapsed time is the declared trigger), and the consequence "soaked and chilled" on completion. The lead makes one check per interval, with two helpers (+10) on a −10 task. Intervals 1 to 3: ordinary (+1), failure (0), exceptional (+2): 3/8. One full day has passed: danger 1/4. A voluntary night's rest keeps 3/8 (progress is retained); the rest is elapsed time, so the danger follows its declared trigger and nothing else. A storm that tears off the roof removes the roofing progress (the GM states that 2 of the 3 progress were roofing): 1/8.

**Example 3, fantasy: a ritual (major, size 12 in stages 8 and 4).** A warding ritual of two stages. Stage 1 (size 8): the officiant makes one check per interval; assured routine work applies to a practiced preliminary chant (+1, no roll) while the exacting phases are rolled. The component supply is exhausted at 5/8: work is suspended; progress is kept, with no bookkeeping, until components are brought. Stage 1 completes at exactly 8/8; stage 2 (size 4) starts empty. An exceptional success on stage 1 does not satisfy the ritual's required hours of attendance, which are recorded and still owed.

**Example 4, investigation (grade 3 research, size 8).** A researcher reconstructs a damaged archive's record (Difficult, −20, the F15 grade 3 size 8, a work interval of an evening). Standard +1, failure 0, strong +1, exceptional +2: 4/8. The archive is closed for a week for reasons outside the work: the progress is retained and nothing is tracked while it is suspended. The independent route to the same essential fact stays open (essential clue access is unchanged). The hidden alert marker of a rival is not a progress tracker and is not advanced by the failure.

**Example 5, simultaneous completion (repair against failure).** A reactor-style repair of size 8 and a danger tracker of 6 (overheating), both completing in the same interval. The repair completing prevents the failure the filled danger would cause (the fiction supports it), so only the repair outcome applies. If the repair instead finishes a task that cannot undo the damage already done (the filled danger is a flood already begun), both apply.

## Verification reference

The executed checks and the open decision numbers are in the [UPT Evidence](../Validation/Release%20Acceptance/UPT%20Evidence/README.md). They are the implementing agent's desk verification, not independent verification or playtesting.
