# Universal Progress Tracking

- Record ID: UPT (decision CF-051)
- Owner / authority: owner-approved design in [Comparative SRD Research, section 018](../Research/External%20References/Comparative%20SRD%20Research.md#018--owner-approved-universal-progress-tracking-2026-12-23); implementation authorized by the owner on 2026-12-23 15:03Z.
- Approval classification: the design is owner-approved (section 018). Its integration with the existing R02 extended-task rules is **not decided**: four owner decisions (OQ-25 to OQ-28) are open in the [UPT Owner Decision Package](../Validation/Release%20Acceptance/UPT%20Evidence/Owner%20Decision%20Package.md). Until they are decided this module is **elective** and R02 in [Resolution](Resolution.md) is unchanged (see [Relationship to R02](#relationship-to-r02-and-open-decisions)). The outcome mapping in section 3 is a **provisional conservative reading** pending OQ-26. Nothing has been playtested; playtesting and calibration obligations are preserved.
- Related records: [Resolution](Resolution.md) (D100 degrees, R02 assistance and extended tasks, consequences), [Time and Actions](Time%20and%20Actions.md) (F11, F11A Help), [Crafting](Crafting.md), [Construction](Construction.md), [Investigation](Investigation.md), [Advancement and Training](Advancement%20and%20Training.md), [Factions and Followers](Factions%20and%20Followers.md) (progress clocks), [Psychology](Psychology.md) (pressure), [World Simulation](World%20Simulation.md) (F24).

## 1. Purpose and applicability

A **progress tracker** records accumulated progress toward a task that cannot reasonably be resolved by one check and whose progress is **not already recorded** by an authoritative measure. It is genre-neutral and paper-first: a pencil and a line on a record suffice. D100 remains the primary resolution mechanic; this module adds no die, pool, currency or resolution engine.

- **Ordinary tasks use no tracker.** Routine and impossible actions need no roll; a single uncertain act is one check; where an existing resolution procedure is sufficient, it is used.
- **Use a tracker** only for an extended task: sustained work where progress accumulates over several work intervals (examples: constructing, crafting, repairing, researching, investigating, medical recovery, performing a ritual, infiltrating, developing a settlement, negotiating, containing an emergency), and only where the owning subsystem's rules allow it.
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

**Outcome terminology (provisional reading, pending OQ-26).** This module introduces no success threshold. It reads the existing D100 degrees in [Resolution](Resolution.md): a check that yields a **standard or strong** success is an **ordinary success**; a check that yields an **exceptional or critical** success is an **exceptional success**. A failure or a critical failure advances no progress.

- **One check per work interval** is made by the person the method of section 5 makes responsible. The check is made at the difficulty and with the modifiers of the existing ladder. No extra roll is made for the same work interval.
- **Assured routine work.** If the worker is qualified, has the equipment and materials and faces no meaningful uncertainty (the Foundation's existing definition of routine), the completed interval adds +1 with no roll. Any separate check the owning subsystem requires for quality or consequence is still made as that subsystem says.
- **Failure does not erase accumulated progress.** A failure has the consequence the existing resolution rules and the circumstances justify (lost time, wasted materials, detection, instability, actual damage), declared in advance where the risk could be perceived. A consequence removes accumulated progress **only** where it would cause that loss in the fiction (for example a collapse that destroys the work done). No setback is applied by default.
- **Requirements are not bypassed.** Competency, tool, material, resource and time requirements of the task still apply, and each interval consumes them as the owning rules say. **Exceptional success advances abstract task progress only.** It does not satisfy mandatory training hours, required physical labor, resource expenditure or an established assessment requirement.

## 4. Declared before work begins

The GM establishes, before work starts: the goal and **completion conditions**; the **size**; the **work interval** (an actual span of in-game time, chosen for the task and not imposed on unrelated activities); the lead competency and prerequisites; the difficulty; and any **danger trigger** (section 7). The work interval is **not subdivided** later to generate extra progress. It changes only if circumstances materially change, and the change is recorded.

## 5. Cooperation

Two distinct methods. Choose one for each participant for each work interval.

**Assisted work.** One **qualified lead** performs the task. Others help under the existing assistance mechanics ([Resolution](Resolution.md) R02: up to two eligible helpers, +5 each, total +10; F11A Help). **One check** is made. The result gives the interval's progress to the one tracker. Helpers make no check and add no progress of their own. Typical: a task where one person must do the delicate work while others support (disarming an explosive, repairing a small engine, surgery).

**Parallel work.** Several **qualified participants** each perform a **divisible portion** of the task during the same work interval. Each participant makes **their own check** (or earns assured routine progress) and the progress from each is added to the **one shared tracker** when their interval is completed. Typical: constructing a building, searching a large building, harvesting a field.
- The GM declares the task's **divisibility** and its **parallel capacity**: the number of participants the task can usefully take at once, set by the portions available, the workspace, the equipment, the materials and the qualified personnel. Participants beyond the capacity cannot contribute through parallel work.
- Each parallel participant must satisfy the task's competency, tool and material requirements.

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
| Investigation and research (R02 extended tasks, F15A and F15B grades, alert marker) | See [Relationship to R02](#relationship-to-r02-and-open-decisions). The three-step alert marker is an existing threat mechanic and is preserved. |
| Factions and Followers (progress clocks of 4, 6, 8 and 12 steps) | The faction project clocks already use these sizes. Their rules (advance only on evidenced milestones, cap at target, completion needs real prerequisites, standing tiers) are unchanged; they are the same sizes, not a second system. |
| Injuries, disease, medical recovery | Existing recovery rules own recovery time; a tracker is used only where an extended treatment has no such record. |
| Rituals, exploration, negotiation, settlement development | A tracker may be used under the owning rule; the owning rule's prerequisites and costs still apply. |
| Time and Actions (F11, F11A) | Work intervals are F11 time; assistance is F11A Help and R02. |
| Resolution | Outcomes use the existing degrees and consequences; no threshold is added. |
| Pressure, hazards, deterioration, alerts | Reused as danger instead of a duplicate tracker (section 7). |

## Relationship to R02 and open decisions

[Resolution](Resolution.md) (R02) already defines extended tasks with default targets 3, 6 and 10 and progress 0 to +4. This module is the owner-approved universal framework and differs from R02 in four places: tracker sizes, the progress awarded by degree, the default setback after a critical failure, and the treatment of parallel contributors (R02 says parallel contributors use assistance). The open decisions are: OQ-25, whether this module replaces or consolidates R02 (including the R02 text on parallel contributors, the Game Foundations summary and the Optional Rules matrix); OQ-26, the outcome mapping; OQ-27, the default setback after a critical failure; OQ-28, the sizes in the Investigation grade table, which currently use 3, 6, 6 and 10. The owner has not yet decided whether this module replaces or consolidates R02. **Until OQ-25 to OQ-28 are decided: R02 is unchanged and remains authoritative wherever a game does not elect this module; a game that elects this module uses it, and only it, for the tasks it elects, and never both on one task.** Each open decision, its alternatives and the recommendation is in the [Owner Decision Package](../Validation/Release%20Acceptance/UPT%20Evidence/Owner%20Decision%20Package.md).

## 10. Worked examples

Fixtures only; no example is canon or a default.

**Example 1, modern: rewiring a building (moderate, size 6, parallel).** The GM sets size 6, a work interval of half a day, and a parallel capacity of 3 (three separable circuits, tools for three). Three qualified electricians each make a check per interval. Interval 1: results ordinary, failure, ordinary: +1 +0 +1 = 2 (2/6). A fourth qualified helper cannot contribute: capacity is 3. Interval 2: one exceptional (+2), two ordinary (+1 each): 4 more (6/6). The task completes with no further check. Had interval 2 produced 5, the extra 1 would be discarded, not carried to another job.

**Example 2, survival: building a shelter (substantial, size 8, assisted lead, danger 4).** Weather is closing in. The GM declares a work interval of half a day, a danger tracker of 4 that advances one box for each full day the shelter stays unroofed (elapsed time is the declared trigger), and the consequence "soaked and chilled" on completion. The lead makes one check per interval, with two helpers (+10) on a −10 task. Intervals 1 to 3: ordinary (+1), failure (0), exceptional (+2): 3/8. One full day has passed: danger 1/4. A voluntary night's rest keeps 3/8 (progress is retained); the rest is elapsed time, so the danger follows its declared trigger and nothing else. A storm that tears off the roof removes the roofing progress (the GM states that 2 of the 3 progress were roofing): 1/8.

**Example 3, fantasy: a ritual (major, size 12 in stages 8 and 4).** A warding ritual of two stages. Stage 1 (size 8): the officiant makes one check per interval; assured routine work applies to a practiced preliminary chant (+1, no roll) while the exacting phases are rolled. The component supply is exhausted at 5/8: work is suspended; progress is kept, with no bookkeeping, until components are brought. Stage 1 completes at exactly 8/8; stage 2 (size 4) starts empty. An exceptional success on stage 1 does not satisfy the ritual's required hours of attendance, which are recorded and still owed.

**Example 4, simultaneous completion (repair against failure).** A reactor-style repair of size 8 and a danger tracker of 6 (overheating), both completing in the same interval. The repair completing prevents the failure the filled danger would cause (the fiction supports it), so only the repair outcome applies. If the repair instead finishes a task that cannot undo the damage already done (the filled danger is a flood already begun), both apply.

## Verification reference

The executed checks and the open decision numbers are in the [UPT Evidence](../Validation/Release%20Acceptance/UPT%20Evidence/README.md). They are the implementing agent's desk verification, not independent verification or playtesting.
