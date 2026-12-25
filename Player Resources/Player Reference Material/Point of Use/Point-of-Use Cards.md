# Point-of-Use Cards (Player and Shared)

```
Aid: Point-of-Use Cards | Kind: cards (each card is one self-contained block that may be cut out; US Letter portrait; digital render 4 pages; not a physical print test)
Audience: Player (no GM-only passage). GM-audience cards (NPC preparation, campaign administration) are delivered by the Gamemaster Reference Toolkit, not here.
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Ruleset revision (Character Creation 7.1.16): 2026-12-25 | Aid revision: CP2-1 (2026-12-25)
Controlling rules: named on each card (qualified references CAN-nnn#anchor from the Canon Rule-Level Index)
Modules required: Core, except the cards marked [module]. Leave out the cards of modules your table has not turned on.
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it. Proposed and Superseded mechanics are not shown as active.
This aid is derived. It is not rules authority.
```

**State is written once.** Each card says where the real record lives (your character sheet, the campaign's Universal Progress Tracking record, the Resource Availability record, the clock). Do not copy that state onto the card.

**Organized by table activity:** A character action · B combat · C travel · D resource use · E recovery · F project work. (GM preparation and administration cards: see the Gamemaster Reference Toolkit.)

---

## A. Character action

### A1. Make an uncertain check
| | |
|---|---|
| **Prerequisite** | The GM has said the action is **uncertain** and has stated the stakes. Routine actions succeed and impossible ones fail without a roll. |
| **Cost** | The action or time the GM declares before the roll. |
| **Resolution** | Choose **skill** if learned technique matters, otherwise the **full effective attribute** for raw capacity. Target = base + one difficulty (+30 to −40 in steps of 10) + distinct modifiers + highest competency bonus once. Clamp 1 to 99. Roll D100 at or under the target. |
| **Outcome** | 01 critical success; strong/exceptional/critical are fictional extra benefits only (no numeric bonus); failure means the intent is not achieved and a declared consequence applies; 100 critical failure adds a complication. |
| **Restrictions** | One difficulty per task; each modifier once; no repeating an unchanged failed attempt. Your effective attribute is Base plus its signed temporary modifier, read once. |
| **State lives in** | Your character sheet (attributes, skills, competencies). |
| **Source** | [Resolution R01](../../../Rules%20and%20Mechanics/Resolution.md#r01-direct-attribute-checks), [R03](../../../Rules%20and%20Mechanics/Resolution.md#r03-difficulty-and-modifier-handling), [D100 bands](../../../Rules%20and%20Mechanics/Resolution.md#d100-outcome-bands-r06), [Reading results](../../../Rules%20and%20Mechanics/Resolution.md#table-communication-and-reading-results) |

### A2. Help a teammate
| | |
|---|---|
| **Prerequisite** | You can materially contribute (within reach of the task; engaged range for physical help). Not where space, knowledge or circumstances prevent it. |
| **Cost** | Your **main action** in a round (this is the Help action, an approved working procedure, **[PROVISIONAL]**). |
| **Resolution** | No roll. The ally's **next check before your next turn** gets **+5**. |
| **Outcome** | Up to **two** helpers, **+10 total**. You share the consequences the helper rules give helpers. |
| **Restrictions** | Does not raise a reaction already declared. No contribution counted twice. |
| **Source** | [F11A 3.2](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#32-help); [Resolution R02](../../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks) |

### A3. Retry or push a failed check
| | |
|---|---|
| **Prerequisite** | A failed check. **Retry** needs changed circumstances, new information, new resources or meaningful extra time with a declared cost. |
| **Resolution** | **Optional push:** once per failed **noncritical** check, if plausible, declare the extra risk and cost, then roll again at the same target. A second failure brings the declared consequence. |
| **Restrictions** | No push after a critical failure, for instantaneous irreversible events, or in opposed checks (unless a new contest). A push **never** gives an extra combat action or a free extended-task interval. No essential clue is gated behind a retry. |
| **Source** | [Resolution R02](../../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks) |

### A4. Use an item or operate something
| | |
|---|---|
| **Cost** (approved working defaults, **[PROVISIONAL]**) | Item already in hand: free if incidental. Draw or switch a ready item: **movement**. Retrieve from a pack, or anything complex: **main action**. Operate or interact (open an unlocked door, work a lever, hand something over): **movement** if brief, **main action** if it needs strength, care or two steps. |
| **Resolution** | A check only if the task is uncertain, using the check the owning system names. |
| **Restrictions** | Using an item creates no extra action. A locked or secured barrier is not "interaction". The equipment entry or the GM may state a different cost. |
| **Source** | [F11A 3.5](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#35-use-item), [3.6](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md#36-operate-or-interact) |

### A5. A pressure event (stress)
| | |
|---|---|
| **Prerequisite** | The GM has set a meaningful, distinct pressure event, its intensity (low 5, moderate 10, high 20) and the stakes. Routine or unchanged repeated stimuli do not trigger repeated checks. |
| **Resolution** | One **WIL** check on the ordinary ladder. |
| **Outcome** | Ordinary success adds **floor(intensity / 2)** stress; strong, exceptional or critical success adds **0**; failure adds **the intensity**; critical failure adds **intensity + 5**. Stress stays 0 to 100. |
| **Restrictions** | No separate pressure die. Penalties only where pressure materially affects the task; highest band once. You keep control of your character's responses. |
| **State lives in** | Your stress record on the character sheet. |
| **Source** | [Psychology, Pressure and resilience](../../../Rules%20and%20Mechanics/Psychology.md#pressure-and-resilience); [Bands](../../../Rules%20and%20Mechanics/Psychology.md#bands-and-functional-effects) |

---

## B. Combat

### B1. Take a turn
**One main action, one movement, one reaction per six-second round.** Attack = D100 against your target, defender declares evasion or Close Combat before dice, attacker must succeed and strictly win; harm = one D20 as on the Player Combat Sheet. **State lives in** your HP, stamina, injury and condition records and the encounter record the GM keeps. **Source:** [Player Combat Sheet](../../../Player%20Resources/Player%20Reference%20Material/Combat/Player%20Combat%20Sheet.md). Conditions: [Condition Reference](../../../Player%20Resources/Player%20Reference%20Material/Combat/Condition%20Reference.md).

---

## C. Travel

### C1. A travel segment
| | |
|---|---|
| **Prerequisite** | The GM has declared the segment's mode, terrain, speed and exertion budget before departure. |
| **Cost** | Elapsed time = distance / speed, plus explicit stops and detours, rounded up once to whole seconds. Zero speed means **blocked**, not infinite time. Foot travel with a burden: **×0.75** speed if burdened, **×0.5** if heavily burdened, **×1** if normal, applied once and never to vehicle travel. |
| **Resolution** | No mandatory roll per mile. Hazards use ordinary checks and F12/F13 effects. |
| **Outcome** | Interrupt at a meaningful hazard or deadline; completed distance is kept and the remaining route recalculated. |
| **Restrictions** | Exertion can drop stamina to zero and then stops strenuous activity; it never converts to HP loss. Daily food and water are not charged a second time as a travel cost. A weather or terrain label causes no damage by itself. |
| **State lives in** | The campaign clock and your stamina and supplies records. |
| **Source** | [Travel and Environment F19](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19-travel-and-environment) (F19B pace and exertion tables there) |

### C2. A hazard comes up
| | |
|---|---|
| **Prerequisite** | The GM describes a warning, who is threatened, a feasible way to avoid it, its harm profile and the next exposure interval **before** resolution. |
| **Resolution** | Routine avoidance needs no roll. If an uncertain attempt can prevent exposure, make the ordinary D100 skill check; failure leaves you exposed. Ongoing internal exposure uses a **CON resistance check** each interval: strong or better, no harm; standard, half of the single D20 harm result (rounded down); failure, the full result. |
| **Restrictions** | No degree bonus on environmental harm; armor counts only where it genuinely protects. Do not charge the same exposure twice. The exposure interval may not be shortened after the result. |
| **Source** | [F19C Core Environmental Hazards](../../../Rules%20and%20Mechanics/Travel%20and%20Environment.md#f19c--core-environmental-hazards); [F13 exposure](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#poison-toxins-and-illness-d100-resistance-d20-harm) |

---

## D. Resource use

### D1. Daily needs
| | |
|---|---|
| **Rule** | Each character needs **1 food unit and 1 water unit per eligible day** unless the GM declares altered demand before the interval. Available stock is allocated once; unmet demand records a **shortage** (never negative stock). Review once per category per day. |
| **Outcome** | The current deprivation reference governs shortage consequences (stamina loss within available stamina; no automatic HP loss or mortality clock). |
| **State lives in** | The physical inventory record and the supply record; do not keep a second stock. |
| **Source** | [Survival F20](../../../Rules%20and%20Mechanics/Survival.md#f20-survival-and-resources) (see "Current deprivation reference") |

### D2. A depleting supply **[module: Resource Depletion and Availability]** **[PROVISIONAL values]**
| | |
|---|---|
| **Prerequisite** | The game has elected depletion for this resource (off by default in every preset). |
| **Stage and die** | 5 = D12, 4 = D10, 3 = D8, 2 = D6, 1 = D4, 0 = depleted. |
| **Resolution** | At the end of a **qualifying interval** in which the pool was used, roll the pool's **current die once per check owed**. On a **1 or 2** the pool drops one stage. |
| **Replenishment** | Only from supplies actually acquired, never from time alone; the game declares the quantity Q that restores one stage. |
| **Restrictions** | An expenditure is charged to **exactly one** account; a die cannot supply what is known not to exist. Fixed pools (a magazine, a charge count) stay as their own rules state. |
| **State lives in** | The pool record (stage, carried tally, remainder). |
| **Source** | [RDA Part 1](../../../Rules%20and%20Mechanics/Resource%20Depletion%20and%20Availability.md#part-1-stepped-resource-depletion) |

---

## E. Recovery

### E1. Rest and recovery
| | |
|---|---|
| **HP** | Stable, eligible rest per 24 hours restores **1 HP** (**2** if recovery value R = floor((2 × CON + WIL) / 3) is 60 or more). One qualified care assessment per 24 hours can add **1** on a strong or better success with adequate resources. Maximum **3 HP per interval**, never above maximum HP. **No recovery while unstable.** |
| **Injury penalty** | Ends only when **HP is back at maximum and** the minimum eligible rest has passed (minor 1, moderate 3, severe 7, critical 14 days). |
| **Stamina** | Quiet eligible rest restores max(1, floor(Smax / 4)) per hour (Smax = floor((CON + WIL) / 2)); adequate eight-hour sleep restores the rest, **instead of** the hourly amount for the same hours. |
| **Stress** | A safe, eligible quiet hour reduces stress by **5**; adequate eight-hour sleep by **20** instead of the hourly amount; consensual supportive interaction with appropriate skill may reduce a further 5 once a day on success. No recovery during an ongoing acute threat. |
| **State lives in** | Your HP, stamina and stress records on the character sheet. |
| **Source** | [F13 Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery), [Stamina](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#stamina-and-fatigue); [Psychology, Recovery](../../../Rules%20and%20Mechanics/Psychology.md#recovery-and-support) |

---

## F. Project work

### F1. A multi-interval task (progress tracker)
| | |
|---|---|
| **Prerequisite** | The GM has declared **before work begins**: goal and completion conditions, **size (4, 6, 8 or 12)**, work interval, lead competency and prerequisites, difficulty, any deadline or danger. |
| **Cost** | One work interval of actual in-game time and the resources the task needs. |
| **Resolution** | One check per work interval (by the lead, or by each parallel worker for a divisible task). |
| **Outcome** | Failure **0**; standard or strong success **+1**; exceptional or critical success **+2**; assured routine work (qualified, equipped, no real uncertainty) **+1 with no roll**. The task completes when progress **reaches its size**, with **no extra completion check**. |
| **Restrictions** | A participant contributes by **only one method** each interval (lead, helper or parallel worker). Failure does not erase progress; progress is lost only for a causal reason in the fiction. Excess progress does not carry over. Exceptional success does not satisfy training hours, labor or resource requirements. Keep **one** representation (5/8 or boxes), not both. |
| **State lives in** | The one tracker for the task. |
| **Source** | [Universal Progress Tracking 3](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#3-advancing-progress), [5](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#5-cooperation), [6](../../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#6-interruptions-retention-and-completion) |
