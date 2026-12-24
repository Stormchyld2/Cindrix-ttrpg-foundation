# E03 Part 1: Universal Ability Framework. Baseline Review and Owner Decision Package

**For:** Jay and Atlas. **Date:** 24 December 2026. **Revision reviewed:** Cindrix `main` at `0251f02fbfafdcfb4d228b85a39cc855c18944bf`. **Status:** read-only review. No repository file was changed, nothing here is approved, and nothing is implemented. This package covers E03 Part 1 only, which the plan calls milestone E03-M1. It does not cover E03 Part 2 (talents, traits, advantages and disadvantages, E03-M2).

**Boundary statements.** Wave 0 is **not closed**: CF-142 authorizes closure only after Atlas's independent verification, which has not been supplied. This review does not start Wave 1, does not implement E01 or E03, does not reopen any accepted U-series package, and does not claim Foundation v1.0 readiness. Stage 1 (recording the final Wave 0 rulings) was done in a separate thread; its commits are visible at the reviewed revision (`f0e619c` and `6797ede`, entries CF-138 to CF-142), and its own report carries the commit SHA.

---

> **Owner approval record (2026-12-24 19:40Z, recorded under CF-143 to CF-161).** The owner formally approved **Option A for all eighteen decisions, E03-D01 to E03-D18**, approving Atlas's recommendations, subject to **six binding clarifications** (D05, D09, D10, D11, D16, D18). The clarifications are marked in place as "Owner clarification" and "Reconciled by owner clarification" notes and **take precedence** over any conflicting text of the package. The package is preserved in full: eighteen decisions, seventeen baseline findings (BF01 to BF17) and twenty-six acceptance criteria (AC01 to AC26), with the affected criteria updated in place and five supplementary criteria (AC27 to AC31) added in section 11A. The existing-mechanics inventory, research mapping and cross-package dependency analysis are unchanged. **The approval records decisions only. It does not authorize E03 Part 1, E03 Part 2 or E01 implementation or Wave 1, does not perform the implementation-stage core compatibility check, and does not close Wave 0, which waits for Atlas's independent verification (CF-142).** No mechanic or numerical value is approved by this record. The original review text, including its "read-only review" and "nothing here is approved" status lines, is retained as written below. **Record distinction preserved:** the authoritative development record is the approved 25-field record (D04); the compact table reference is the play-time form that carries what play needs plus any qualification needed to resolve it (AC03). They are never merged or counted as one. See the [Decision Register](DECISION-REGISTER.md), CF-143 to CF-161.

> **Implementation record (2026-12-24, CF-165).** The owner authorized E03 Part 1 implementation at 20:48Z. The fifteen-topic compatibility check found no genuine conflict (`39db8ec`); Part 1 is implemented in [Abilities and Talents](../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) and the [Ability template](../Templates/ABILITY.md) (`50a144a`), self-verified against AC01 to AC31 ([report](../Validation/Release%20Acceptance/E03%20Evidence/Implementation%20and%20Verification.md)). Atlas's independent verification and the owner's acceptance are outstanding. The package text below is preserved unchanged, including its statements that nothing is implemented, which were true when it was written and are superseded for Part 1 by this record.

## 1. Summary

**E03 Part 1 has no rule to build on, but it has an unusually complete design brief.** No ability rule exists today (MI-010 reads "None. Not yet developed"). What exists is a set of owner-approved research decisions that already specify most of the framework: RD-005 (the 25-field ability record and five activation types), RD-011 (action economy exceptions), RD-012 (contextual balance), RD-013 (shared magic architecture), RD-014 (counteracting), RD-019 (access gates) and RD-021 (maintenance and interruption). The review's task is therefore to join those decisions into one coherent framework, check them against the rules that already exist, and name the few places where a decision is still needed.

**Recommended design.** One optional module, off by default, that defines **how an ability is specified, gated, activated, resolved, sustained, interrupted, stacked, resisted, countered, balanced and recorded**, and nothing about what any ability does. It adds no die, pool, action type, cooldown, statistic or number. Every effect is applied through a rule that already owns it (harm, exposure, stress, conditions, modifiers, recovery, items, extended work). A game with no abilities writes nothing, and a game with only ordinary talents uses the same framework without any magic.

**What the review found.** Seventeen findings (section 6): two are label collisions, ten are gaps that a decision closes, three are sequencing or scope limits, and two are reuse confirmations. **No finding contradicts an accepted U-series rule, so none reopens a U package.** The six that most need your attention:

- **BF03, BF04, BF05:** the framework meets three real gaps in the existing rules. A reactive ability would share the one reaction per round with Defend. Nothing bounds positive modifiers from several abilities except the 1 to 99 clamp. No approved resistance procedure exists for a single-target effect that is neither an attack, an area effect, an exposure nor a pressure event. **[Clarifications 3 and 4 govern the way these gaps are met: no universal modifier cap, and non-harm resistance procedures are owner-approved extensions.]**
- **BF07, BF08:** two things RD-012 and RD-021 forbid assuming (a mandatory pool; an unlimited number of sustained effects) are also things no approved rule yet supplies, so the framework must say who supplies them without writing a number.
- **BF02:** the identifiers R01 to R06 already mean three different things in the repository (research topics, Resolution rules, and a Resolution OD-32 section), which will cause citation errors once E03 text cites them.

| Decision | Question | Recommended (A) |
|---|---|---|
| D01 | What does E03 Part 1 own? | The framework and non-normative neutral examples. No abilities, no catalogues, no numbers |
| D02 | Is it optional? | Yes. One elective module, off by default, in every preset |
| D03 | What is an ability, and when is a record required? | Anything beyond a use of a skill or competency that creates an effect or exception; skills, competencies and F11A actions are not abilities |
| D04 | What does the ability record contain? | The approved 25 fields, unchanged, with required sub-entries inside existing fields |
| D05 | How do abilities activate and resolve? | One sequence reusing R01 and F11; five activation types as labels; one roll at most; effects applied through the owning rule **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| D06 | How do abilities use the action economy? | Existing budget by default; exceptions are named, narrow, individually approved; Part 1 approves none |
| D07 | How are costs recorded? | Name an existing resource owner; no universal pool; no new spending amounts |
| D08 | How do duration, maintenance and interruption work? | RD-021's lifecycle, in existing time units, with no maintenance roll unless uncertain |
| D09 | How many sustained effects at once? | No universal limit; each module states capacity; F11's exclusive-activity rule applies **[Reconciled by owner clarification 2: no universal limit; every ability or module states maintenance, capacity and compatibility before it is available for play; silence is never unlimited.]** |
| D10 | How do stacking and overlap work? | Existing limits apply where they apply; each record answers the eight RD-005 questions; no blanket rule **[Reconciled by owner clarification 3: existing restrictions take precedence; each ability defines its stacking; silence grants no accumulation; combinations assessed collectively; the 1 to 99 clamp is not evidence of balance; no new universal modifier cap.]** |
| D11 | How do resistance, immunity and vulnerability connect? | The record names the existing resistance procedure; E01-D10 owns protection, cap 3 **[Reconciled by owner clarification 4: resistance checks decide whether an effect affects a target; harm protection and its cap of 3 apply only to harm; non-harm resistance gaps need an owner-approved procedure.]** |
| D12 | How do counteracting, suppression and dispelling work? | RD-014's procedure; potency stated on the existing R03 ladder; no potency scale |
| D13 | How do access and acquisition work? | RD-019's five gates over existing creation, training and unlock rules; no ability ledger |
| D14 | How is balance reviewed? | RD-012's twelve questions as a development checklist; no score |
| D15 | What goes on character and GM records? | Name, source, state when it matters, and the compact reference; no new sheet page |
| D16 | How do profiles and presets treat abilities? | Profile validation per RD-018; identical rules in every preset **[Reconciled by owner clarification 5: preserved state does not authorize continuing benefits; re-enabling does not restore expired effects, refund resources or reset durations.]** |
| D17 | Where do the rules live, and how are labels handled? | One new file plus one template; qualified identifiers; stale cross-references corrected |
| D18 | Where does the core topic check run? | As the first step of E03-M1 implementation, reported before any rule is written **[Reconciled by owner clarification 6: all fifteen topics are evaluated in full against approved scope before any new rule is written; the touchpoint review is not the check.]** |

---

## 2. Authority, status and limits of this review

**Governing instructions consulted:** AGENTS.md; Governance (Rules Development Standards, Development Governance, Decision Management, Audit and Validation Protocols); Foundation Integration Guide; Game Foundations (FP-01 to FP-20, guardrails G01 to G20, binding documentation governance of 2020-12-20); Mechanical Index; Optional Rules (F25, F27, F28, module configuration table); Campaign Profiles; Catalogue Interfaces; Universal Character Sheet Architecture.

**Owner decisions consulted:** Approved Research Decisions RD-003, 005, 006, 008, 011 to 016, 018 to 022, 030, 031 and the topic entries R05, R10, R25, R26, R51; Comparative Research Register (design principles DP-01 to DP-10 and topics R01 to R29, R40, R42, R51, R52, R55, R58, R59); Comparative SRD Research entries 011 and 012 (comparative lens only, nothing adopted); the Expansion Register FEX-01 to FEX-41 (FEX-05, FEX-11, FEX-17 especially); Planning Decisions 1 to 5 (approved); E01 decisions D01 to D18 and the four clarifications (approved, CF-117 to CF-135, accepted CF-141); Wave 0 rulings CF-138 to CF-142.

**Existing rules consulted:** Time and Actions (F11, F11A), Resolution (R01 to R06, GM-01), Combat (F12, F12A, F12B, F12C, U08), Injuries and Recovery (F13), Psychology (F14), Attributes, Skills, Competencies, Advancement and Training (F10, U06), Character Creation (F07, F07A), Inventory Rules (F17), Resource Depletion and Availability, Universal Progress Tracking, Factions and Followers (F23A), Social Interaction, Investigation, Game Master NPCs, the Characters folder and the Templates folder.

**What this review did not do.**

- It did not run the full core topic check that Planning Decision 5 and milestone E03-M1 assign to Wave 1. It made a **touchpoint check** only: for each of the fifteen core topics, whether abilities touch it (section 6, BF15). The full check is a decision (D18), not something done here.
- It did not design magic, psychic powers, technology, or any other downstream subsystem, and it proposes no numerical value.
- It did not re-audit any accepted U package. Rules were read to find what E03 must reuse, not to test them.
- Nothing was played or calibrated. Every status below is the status the repository itself records.

**Provisional ground.** The framework sits on rules that are themselves working procedures awaiting playtest (F11 section 4 numbers; the Proposed Ready and Delay procedures, section 4.3). The framework is only as settled as they are, and this package never promotes them.

---

## 3. Existing approved mechanical inventory

"Reuse" says what E03 Part 1 takes from the rule without changing it. Status words are the repository's own. All numbered rows were read at `0251f02`; line numbers are for that revision.

### 3.1 Time, action and resolution

| # | Mechanic | Owner and location | Status as recorded | E03 reuses it for |
|---|---|---|---|---|
| M01 | Shared clock; scales (scene, encounter, travel, downtime); declared duration; elapsed time advanced once | Time and Actions, F11 sections 1 to 3 (line 247 on) | Delegated working rules | Every duration, expiry and upkeep boundary. No second clock |
| M02 | Round of six seconds; one main action, one movement allowance, one reaction; main may become a second movement, never a reaction; no banking; awareness limits reactions; brief speech and dropping an item incidental | F11 section 4 (line 309) | Working; values provisional pending playtest | Action cost of every ability; the reaction shared with Defend |
| M03 | Rolled initiative, D20 plus IM, once per encounter | F11 4.1 | Approved by Jason 2026-12-01; IM values need playtest | Turn order for abilities used in an encounter |
| M04 | Joining and returning: the round owns the budget; reacting before the first turn | F11 4.4 | Approved working procedure (U21-D10, CF-088, CF-097, CF-098) | Reactive abilities used by a joiner; no restored budget |
| M05 | Surprise round; Delay and Ready | F11 4.2, 4.3 | **Proposed**, in no preset | Not used. Reactive abilities must not depend on them |
| M06 | Standard actions: Help, Take cover, Use item, Operate or interact | F11A sections 2, 3.2, 3.4 to 3.6 | Approved working (U21-D10) | Default action cost for item-borne abilities (Use item: free, movement or main) |
| M07 | Aim, Hide, Hunker down | F11A | **Proposed** | Not used |
| M08 | Concurrent activity: independent actors in parallel, one actor cannot overlap exclusive active work; interruptions retain eligible completed progress | F11 section 5 (line 374) | Delegated working rules | Maintenance and sustained-effect overlap (D09) |
| M09 | Direct checks with Base plus Modifier; skill if learned technique matters, else full effective attribute; routine and impossible resolved without a roll; clamp 1 to 99 after summing | Resolution R01 (line 189) | Delegated working rules, playtest required | The one roll an uncertain ability uses |
| M10 | Assistance: one lead, up to two helpers, +5 each, cap +10; retries need changed circumstances; optional push; a push never grants a combat action | Resolution R02 (line 193) | Delegated working; clarification 2026-12-15 | Ability retries and group abilities |
| M11 | Difficulty ladder +30 to −40; one difficulty per task plus distinct situational modifiers; no universal cap except the specific limits | Resolution R03 (line 199) | Delegated working | Passive resistance and counteraction difficulty (D11, D12) |
| M12 | Degrees of success from the final target; critical 01, exceptional, strong, standard, failure, critical failure; "reading a success" gives fictional benefits only | Resolution R06 (line 224), GM-01 | Delegated working | Outcome variations of an ability |
| M13 | Opposed checks: strictly win by category then margin; a tie keeps the status quo; both fail means neither achieves intent | Resolution R06 table; Combat section 1 | Delegated working | Active opposition to an ability or a counteraction |
| M14 | Optional circumstance D20 (R04); GM chance roll | Resolution (lines 201, 204) | Optional; GM chance roll in every profile | Not used by Part 1. An ability never needs a second roll for being an ability |
| M15 | Penalty order and cap: feasibility on raw penalties (over −40 infeasible), then injury plus stress plus conditions capped at −30 in Quick Start, Casual and Standard, then difficulty, then bonuses, then clamp | GM-01 (line 294); F12B section 1; U21-D07 | Author decision 2026-12-10; Custom per U21-D07 | How ability penalties and bonuses enter a target |
| M16 | Competency bonus: highest applicable only, 0/5/10/15/20, never summed | Resolution GM-01; Competencies | Existing approved values | Ability access through competency level; no duplicate bonus |
| M17 | Extended tasks: sizes 4, 6, 8, 12; progress +1 or +2; independent danger tracker; no overflow | Universal Progress Tracking (CF-051 to CF-054) | Owner-approved structure | Extended activation and rituals; no new tracker |

### 3.2 Harm, protection, conditions and health

| # | Mechanic | Owner and location | Status as recorded | E03 reuses it for |
|---|---|---|---|---|
| M18 | Attack and defense: declare, D100 opposed, defender's reaction declared before the roll, D20 harm quarter bands, profile Low/Moderate/High/Extreme (+0 to +3), degree bonus (+0 to +3), armor subtracted once, no minimum harm | Combat F12 sections 1 and 2 (line 13) | Approved 2026-11-30; playtest required | Offensive abilities; Combat states the same procedure "can resolve ... offensive spells and other applicable abilities" |
| M19 | Armor rating 0 to 3; stacked armor capped at 3; counts only where it protects against that harm | Combat F12 (line 295); U08-06, U08-08, U08-18 | Approved by Jason 2026-11-30 | Protective abilities. Combat section 5 states future modules "must explicitly define how additional protection interacts with this cap" |
| M20 | Area effects: Contained, Wide, Massive; one harm roll; DEX evasion as the reaction; strong or better none, standard half, failure full; rider | F12B section 2 (line 526) | Approved 2026-11-30 | Area of effect and the resistance of area abilities |
| M21 | Conditions: prone, dim, dark, blinded, deafened, dazed, burning, held, suppressed, exhausted, helpless, unconscious; the same condition never stacks with itself; distinct conditions combine under R03; "future conditions must have explicitly defined causes, effects, durations, removal requirements and stacking behavior" | F12B section 1 (line 497); Combat U08 section 7 (line 195) | Approved 2026-11-30; unconscious rule approved 2026-12-15 | Ability-imposed states. A new condition needs the five defined elements |
| M22 | HP, injury severity, stamina Smax = floor((CON+WIL)/2), quarter-per-hour recovery, zero stamina blocks strenuous activity; noninjurious effects spend stamina not HP | Injuries and Recovery F13 (lines 156 to 170); Combat (line 295) | Retained U09 mechanics | Effects that heal, harm or tire. The owning rule applies them |
| M23 | Exposure: route, onset, potency (Low to Extreme), interval, one CON resistance check, strong or better none, standard half, failure full | F13 exposure (line 310) | Retained U09-10 | Resistance for poison-like, affliction-like abilities |
| M24 | Stress and pressure: D100 WIL check by intensity; resilience floor((WIL+CON)/2); each distinct event once; supernatural restricting conditions "will be developed separately, with explicit resistance, duration and removal mechanics" | Psychology F14 (lines 25 to 31, 169) | Retained U10 | Mental and fear effects; the stated expectation of explicit resistance, duration and removal |
| M25 | Effective Attribute = Base + Modifier; temporary effects change only Modifier; each effect counted once; "apply the governing stacking restrictions" | Attributes (lines 97 to 119, 180 to 185) | Retained U02-08 | Any temporary attribute change an ability causes |

### 3.3 Character, acquisition, equipment and configuration

| # | Mechanic | Owner and location | Status as recorded | E03 reuses it for |
|---|---|---|---|---|
| M26 | Creation sequence with stage 13 "Optional traits, talents and abilities", configurable; one primary advantage with no combat bonus, reroll or free resource; no creation budget for abilities | Character Creation (lines 29, 195, 364) | Approved; U04-07 supports optional classes, talents and abilities | Acquisition at creation. Part 1 adds no budget |
| M27 | Competency unlocks: classes may define ability eligibility and unlocks through competency attainment or separately approved training; not every ability is a five-level competency; no second ledger; CDR is not a currency | Competencies (line 59); Advancement and Training section 6 (line 144), U06-08, U06-10 | Approved | Acquisition and prerequisites |
| M28 | Learning credit once; no duplicate credit; training states and slots | Advancement and Training (F10) | Approved | Learning an ability is credited once |
| M29 | Item records, properties, stock, transfers conserve goods; equipment extensions for enchanted, cybernetic and advanced items are "proposed equipment extensions, not approved item mechanics"; U12-23 requires explicit balancing | Inventory Rules (lines 250 to 262, 310) | Mixed; section 10 proposed | Item-borne abilities; the proposed status is respected |
| M30 | Resource depletion and availability: exact, fixed, abstract and dice tracking; optional module | RDA (CF-048 to CF-050) | Structure approved; values provisional | Resource cost recording (DP-07) |
| M31 | Optional Resolve module: pool 0 to 3, Edge +10 as a distinct R03 modifier | Optional Rules F28A (line 721) | Optional working standards; disabled in every preset | Not used. Noted because E03 must not create a competing pool |
| M32 | Helper command limit max(1, floor(PRE/25)); helpers take their own turns | Factions and Followers F23A (line 145) | Approved working (OD-29, U18-01) | The only approved capacity limit on directed beings; referenced by RD-015 and Planning Decision 14, not by Part 1 |
| M33 | Campaign profiles and independent configuration domains; catalogue interface rules (a rule offering alternatives is satisfied by the universal alternative); module configuration table with kinds Conditional core, Preset detail, Elective, Custom only, Proposed, Undeveloped | Campaign Profiles (line 7 on); Catalogue Interfaces (line 7 on); Optional Rules (line 584) | Approved structure; module table owner-approved (U21-D13) | Availability and module gating (D02, D16) |
| M34 | Module continuity: disabling suspends future scheduled effects without erasing identity, visibility or history; re-enabling does not resume automatically | Optional Rules after the module table | U21 | Switching abilities off mid-campaign |
| M35 | Layer resolution and homebrew records: stable namespaced IDs, versions, explicit replacement | Optional Rules F27 (line 114) | Approved working | Ability identifiers and game-specific overrides |
| M36 | Universal Character Sheet Architecture: each module owns its record fields; sheet records and presents, never calculates; printable templates wait until after E01 to E18 | Characters/Universal Character Sheet Architecture.md | Owner-approved direction 2026-12-24 | Character and GM record fields (D15) |
| M37 | Anomaly dossier (F25): GM-only, optional, "effects use only existing rules"; hazard record (RD-006, E17); disease profiles (F20A) | Optional Rules (lines 54 to 112); Game Master/Disease Profiles.md | Optional; RD-006 record format outstanding | Three neighbouring formats that E03 must not replace (BF12) |
| M38 | Individual Rule template (record ID, owner, approval classification, revision, references) and Template Inventory entry "Spells and abilities: Outstanding" | Templates/INDIVIDUAL-RULE.md; Templates/TEMPLATE-INVENTORY.md (line 54) | Template; ability template outstanding | The development-record header and the missing ability template |

### 3.4 What does not exist

No file defines an ability, a talent, a trait with a mechanical effect, an activation type, a sustained effect, a counteraction, or a stacking rule for extraordinary effects. The module table's row E01-E10 reads "No rule exists. Not available". The only existing ability-like content is the illustrative class-ability interface in Skills (lines 340 to 375), which says its examples "establish no ... class ability balance, or final catalogue contents".

---

## 4. Research decision mapping

"Part 1 treatment" is how this package uses the decision. A decision is **approved direction**; none of the research entries below approves a number, an ability or an implementation.

| Decision | Subject | Status as recorded | Part 1 treatment |
|---|---|---|---|
| RD-005 (R51) | Ability record, five activation types, table reference versus development record, interaction boundaries, no cooldown, no blanket stacking rule | Owner approval verbatim: "i do like this approuch". Implementation deferred; no new abilities or values authorized | The core of D03 to D05, D10, D15. The 25 fields and five types are kept exactly |
| RD-011 (R42) | Action economy exceptions | Owner response b (controlled exceptions). No allowance, trigger or numerical exception approved. Balance verification pending | D06. Part 1 provides the record of an exception and approves none |
| RD-012 (R52) | Contextual balance, twelve dimensions, thirteen restrictions | Owner response b. Calibration and playtest mandatory | D14. Twelve questions become a development checklist |
| RD-013 (R53) | Magic paradigms shared architecture | Delegated design direction; specifics deferred to FEX development | Used only for the shared contract (items 6, 7, 8, 12). Paradigms themselves are E04 |
| RD-014 (R55) | Counteracting | Delegated design direction; FEX-11 approves potency and thresholds | D12. FEX-11 sits inside Part 1 (Planning Decision 3), so D12 is where numerical potency is decided; the recommendation adds none |
| RD-015, 016 (R56, R57) | Summoning, binding, transformation | Delegated design direction; E08 | Not designed. Used to test that the framework fits (section 10.3) |
| RD-018 (R40) | Availability by genre, profile validation | Delegated direction; implementation deferred; "FEX-01 owns implementation" | D16. The abilities part of profile validation |
| RD-019 (R59) | Ability access and restrictions | Delegated design direction; FEX-05 | D13 |
| RD-020 (R54) | Collaborative rituals | Delegated direction; E05 | Used as a test of extended activation reuse; not designed |
| RD-021 (R58) | Maintenance and interruption | Delegated direction; FEX-11 approves any new maintenance limit or numerical cost | D08, D09 |
| RD-022 (R62) | Operator versus equipment resources | Delegated direction; E14 | D07. The owner of a cost is the actual owner (operator or asset) |
| RD-008 (R24) | Emergency exertion | Owner-approved design, costs need approval, optional module, off by default | D07. Not implemented, so no Stamina spending schedule exists |
| RD-006 | Hazard and exposure record | Mechanics satisfied by F13 and F19C; record format outstanding (E17) | Boundary only (BF12) |
| RD-003 | Integration directory, complexity ratings | Partly implemented | Part 1 adds Mechanical Index rows at implementation |
| Topics R05, R10, R25, R26 | Modifier stacking; common rules and exceptions; reliability versus sustainability; condition interactions | Reconcile | D10, D06, D08, D10 |
| DP-04, 05, 07, 08, 09, 10 | Disclosure; causal accumulation; purpose-driven tracking; shared architecture; controlled exceptions; contextual balance | Explicit owner approval | Design constraints throughout. **DP-08 is the governing sentence:** "Use common interfaces for activation, action costs, targeting, resolution, duration, maintenance, interruption, resistance and termination ... do not require separate resolution engines or identical mechanics." |
| Planning Decisions 3, 4, 5, 11 | Framework first inside E03; provisional numbers with a few neutral worked examples; compatibility check once in wave 1; disadvantages | Approved (1 to 5, 2026-12-24 18:43Z); 11 is E03-M2 | D01, D18. Decision 11 is not touched |
| E01-D08, D10, D13 and clarifications | Innate abilities conform to the E03 framework; one resistance procedure inside cap 3; per-mode movement exceptions | Approved 2026-12-24 19:07Z, accepted CF-141 | D06, D11, section 9 |
| FEX-05, FEX-11, FEX-17 | Abilities; sustained effects and counteraction; resistance, immunity, vulnerability | Register entries; acceptance tests in the plan | Acceptance criteria AC01 to AC26 **[Amended by CF-163: acceptance criteria AC01 through AC31.]** |

---

## 5. Domain coverage

The assignment names eleven domains the one framework must support. The framework supports each by supplying the shared contract and leaving everything below the line to the owning package.

| Domain | Owning package | What the shared framework supplies | What the domain package must supply (Part 1 does not) |
|---|---|---|---|
| Innate species abilities | E01-M2 | Record; innate access gate; same activation and stacking rules | Which abilities a species has |
| Talents and learned abilities | E03-M2, E02-M1 | Record; acquisition and unlock gates over F10 | Talent list policy, disadvantages, class grants |
| Magic and spellcasting | E04-M1 | Record; counteraction; sustained lifecycle | Paradigms, learning, resources, spells |
| Divine abilities | E06-M1 | Record; "a source with stated terms" as the access gate | Sources, obligations, intervention |
| Psychic abilities | E07-M1 | Record; resistance interface; limits on information effects | Powers, mental limits |
| Rituals and enchantments | E05-M1, E05-M2 | Extended activation reuses UPT; item-borne ability record | Ritual contract details, enchanting rules |
| Summoning | E08-M1, E08-M2 | Lifecycle, termination, action rule; no extra actions | Entity contract, control limit |
| Transformation | E08-M2 | Substitution and reversion as lifecycle states; continuity of character state | Form specifications |
| Technological abilities | E14-M1, E14-M2 | Operator versus device resource owner; installed-equipment gate | Device record, power, levels |
| Cybernetics and augmentation | E15-M1 | Same, plus continuing activation requirements | Compatibility, installation, upkeep |
| Extraordinary creature abilities | E10-M2 | Record at compact, NPC-sized detail | Creature records, scaling above 100 |

---

## 6. Findings: gaps and conflicts

Findings are numbered BF01 to BF17 ("baseline finding") so they cannot be confused with the F-numbered rule modules such as F11 or F13. Each finding has an id, a type (**Gap**, **Label**, **Sequencing**, **Reuse**), the evidence, and the decision that closes it.

| # | Type | Finding | Evidence | Closed by |
|---|---|---|---|---|
| BF01 | Gap | **No ability rule exists.** The module table, Mechanical Index and Template Inventory all say so. F07 stage 13 is "Configurable" with nothing behind it | MI-010; Optional Rules row E01-E10; Template Inventory line 54; Character Creation line 195 | D01 to D17 as a whole |
| BF02 | Label | **R01 to R06 name three things.** The research topics R01 to R06 (meaningful dice rolls to cooperation); the Resolution rules R01 to R06 (R04 circumstance die, R05 psychological pressure); and a third R01 in Resolution, "Sensory access and obscured information (OD-32)". The research topic R05 is "Modifier stacking", but Resolution R05 removes the pressure die. E03 cites R05, R10, R25, R42, R51 and R52 as research topics | Research Register lines 11 to 16; Resolution lines 189 to 226 and 360 | D17 |
| BF03 | Gap | **One reaction a round, shared.** A reactive ability can only use the same single reaction that Defend uses, and the proposed Ready response also uses it. RD-011 approves exceptions in principle but approves none, so a record has nowhere to state one | F11 section 4 (line 309); F11 4.3; RD-011 | D06 |
| BF04 | Gap | **Positive modifiers from abilities have no bound** except specific limits (assistance +10, competency highest once, protection 3, the −30 penalty cap) and the final 1 to 99 clamp. Attributes says to "apply the governing stacking restrictions" to the temporary Modifier but states none specific to it. RD-005 explicitly declines a blanket stacking rule | Resolution R03 (line 199); Attributes line 181; RD-005 section 5 | D10 |
| BF05 | Gap | **No resistance procedure for a single-target, non-harm effect.** Existing resistances are by channel: attack and defense (F12), DEX evasion for area effects (F12B), CON for exposure (F13), WIL for pressure events (F14), opposed checks (R01). An ability that imposes a condition or an impairment on one target without an attack roll has none. Social Interaction states success never compels belief ("no mind control") and that "supernatural influence requires its own explicit rules and limitations" | Combat sections 1, 8; F13 line 310; F14; Social Interaction lines 154, 193, 221 | D11 |
| BF06 | Sequencing | **The resistance interface points at E01 work not yet written.** E01-D10 owns the single resistance procedure and the cap of 3, but E01-M1 and E03-M1 are both wave 1 and run in parallel, and E03-M1 "needs none". Part 1 can cite the approved decision and the existing cap, but its link to the E01 rule file must be added when E01-M1 exists | Plan section 9; E01-D10 | D11, D17 |
| BF07 | Gap | **No approved cost to spend.** Stamina has a pool and a recovery rate but no approved spending amounts; RD-008 (emergency exertion, optional, off) is unimplemented; Resolve is optional and disabled in every preset; RDA is optional. RD-012 and RD-013 forbid a mandatory universal ability pool. A record can name an owner of a cost but no module has approved any quantity | Injuries lines 156 to 170; RD-008; Optional Rules F28A; RD-012; RD-013 item 8 | D07 |
| BF08 | Gap | **No limit on simultaneous sustained effects.** RD-021 forbids assuming unlimited simultaneous maintenance and forbids a universal limit without approval. The only approved capacity limits are the helper command limit (F23A) and the exclusive-activity rule (F11 section 5) | RD-021 item 10; F11 section 5; F23A | D09 |
| BF09 | Gap | **Extraordinary conditions have an approved shape but no approved content.** Combat requires explicit causes, effects, durations, removal and stacking for any future condition, and Psychology expects explicit resistance, duration and removal for supernatural conditions. No template exists to carry them | Combat line 195; Psychology line 169 | D04, D05 |
| BF10 | Label | **Collisions with existing words.** *Trait*: F07A personality traits carry no modifiers, but E03's title says "traits". *Advantage*: F07 stage 15 primary advantage, a bounded benefit. *Edge*: Resolve spend. *Condition*: a state (F12B), an item's condition (F17), and the retired Condition Rating. *Profile*: campaign, harm, species and economic profiles. *Resistance*: CON exposure check, natural armor (E01-D10), and Resilience (Psychology). *Recovery*: an RD-005 field and F13 recovery. Part 1 must avoid a new meaning for any of these | Character Creation lines 364, 195; Character Sheets line 55; Resolution N-011 (line 251); Combat; Psychology | D03, D17 |
| BF11 | Gap | **No ability template and no character-record field list.** The Individual Rule template has a header (ID, owner, approval classification, revision, references) but no ability fields; the sheets have no ability section; Sheet Architecture leaves fields to each module | Templates/INDIVIDUAL-RULE.md; Character Sheets; Sheet Architecture sections 2B, 4 | D04, D15 |
| BF12 | Reuse | **Three neighbouring formats exist and should stay separate:** the F25 anomaly dossier (GM-only phenomena), the RD-006 hazard record (E17), and the F20A disease profile. All use trigger, limits, discovery and counterplay vocabulary. They describe things that happen to characters, not capabilities of characters. An ability that causes an affliction hands off to the exposure and disease rules | Optional Rules lines 54 to 112; RD-006; Disease Profiles | D01 |
| BF13 | Reuse | **Existing machinery already fits most of the brief.** Combat says its attack procedure can resolve "offensive spells and other applicable abilities"; F11A Use item gives item-borne abilities a default cost; Competencies and U06-10 give unlocks; UPT gives extended activation; Campaign Profiles gives module gating | Combat line 28; F11A section 3.5; Competencies line 59; UPT | D05, D13, D16 |
| BF14 | Gap | **No-clue and player-agency limits must carry into abilities.** Investigation says magical investigation has "defined information limits rather than automatically revealing every answer" and essential conclusions have independent routes; Social says success never compels belief; the plan's topic table says corruption "never forces a player's choice". No framework sentence says this holds for every ability | Investigation lines 65, 126; Social line 377; Plan row 16 | D05 |
| BF15 | Sequencing | **The core topic check is not done.** Planning Decision 5 (approved) and milestone E03-M1 place it in Wave 1. This review's touchpoint check (table below) shows ten of the fifteen topics touch abilities and five do not. Nothing found conflicts with accepted rules | Plan sections 5 and 9 | D18 |
| BF16 | Gap | **Planning Decision 4 and this assignment's "no unapproved numerical values" must be reconciled.** Decision 4 allows Provisional working defaults with a few neutral worked examples per package. RD-005 authorizes no balancing values. Part 1 needs no number of its own, so the tension disappears if Part 1 adds none | Plan Decision 4; RD-005 | D01, D14 |
| BF17 | Sequencing | **Wave 0 is open and Wave 1 has not started.** CF-142 requires Atlas's independent verification before closure. This package is therefore a design review ahead of an authorized start, not part of Wave 1 | CF-142; Roadmap (Wave 0 section) | Section 12 |

**Core topic touchpoint check (not the Decision 5 check).** For each topic, "Touched" means an ability can change how the existing rule is applied.

| Topic | Subject | Touched? | Note |
|---|---|---|---|
| R01 | Meaningful dice rolls | Yes | An ability needs no roll if routine or impossible (D05) |
| R02 | Single-roll efficiency | Yes | One roll per use; no separate casting roll (RD-013 item 7) **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| R03 | Graduated outcomes | Yes | Outcome variations use the existing degrees (D05) |
| R04 | Opposed resolution | Yes | Counteraction and active resistance reuse ties and mutual failure (D12) |
| R06 | Cooperation | Yes | Group abilities use R02 assistance, no cumulative bonus (D05) |
| R07 | Risk versus effectiveness | Yes | A risky ability is declared before rolling |
| R08 | Consequential failure | Yes | Declared consequence on failure; no new failure table |
| R09 | Resolution granularity | No | No new granularity needed |
| R13 | Competing objectives | No | Not touched |
| R22 | Competence versus readiness | Yes | Temporary inability is not loss of an ability (RD-019 item 9) |
| R23 | Recovery versus safety | No | Recovery gates stay with F13 |
| R26 | Condition interactions | Yes | Ability-imposed conditions follow F12B (D10) |
| R28 | Fatigue and carrying capacity | No | Not touched by the framework |
| R29 | Injury and death spirals | No | Not touched; an ability's costs are the designer's, reviewed under D14 |
| R40 | Genre-specific availability | Yes | D16 |

Topics R05 (stacking), R10 (exceptions) and R25 (sustainability) belong to the framework itself, not to the check list, and are addressed by D10, D06 and D08.

---

## 7. Proposed universal ability architecture

### 7.1 Three layers

1. **Framework (E03 Part 1, universal).** How an ability is specified, gated, activated, resolved, sustained, interrupted, stacked, resisted, countered, balanced and recorded. Contains no ability and no number.
2. **Domain modules (E01-M2, E04 to E09, E10-M2, E14-M2, E15 and others, optional).** Which abilities exist in a domain, their resources, paradigm and distinctive limits, written as ability records.
3. **Game content (derived games).** Catalogues, values, names, setting.

**The governing principle** is RD-005's: *standardize how abilities are defined, not what abilities are capable of doing.*

### 7.2 The record

One authoritative record per ability, with two presentations of the same record (RD-005 section 4): the **development record** (complete, authoritative) and the **table reference** (what play needs). The 25 approved fields, grouped here for reading only. The groups are not extra fields.

| Group | Fields (RD-005, unchanged) |
|---|---|
| Identity (5) | Ability ID; Name; Category; Description; Examples |
| Access (2) | Prerequisites; Acquisition |
| Use (7) | Activation; Trigger; Action cost; Resource cost; Target; Range; Area of effect |
| Resolution (4) | Resolution; Effect; Outcome variations; Scaling |
| Lifecycle (4) | Duration; Maintenance; Termination; Recovery |
| Interfaces (3) | Restrictions; Interactions; Dependencies |

Not every ability needs every field. An inapplicable field is marked so in the development record and omitted from the table reference.

**Required content inside existing fields** (no field is added or renamed):

| Field | What it must state when applicable |
|---|---|
| Category | One of RD-005's illustrative categories or a game's own. A label only |
| Prerequisites, Acquisition | The gates in D13; the existing training, unlock or creation route; any continuing activation requirement, kept apart from permanent acquisition |
| Activation | One or more of the five types: passive, active, reactive, triggered, sustained |
| Trigger | The qualifying event; where it falls relative to the triggering event (before it, in place of it, or after it); the awareness needed |
| Action cost | The F11 allowance used (main, movement, reaction, incidental, none) or an **action exception**: the rule overridden, scope, trigger, duration, restrictions, interactions, and the approval reference |
| Resource cost | The actual owner of the resource (operator or asset, RD-022), the consumption boundary, and the existing tracking method (DP-07). Charged once |
| Target, Range, Area | Existing abstract bands only: engaged, near, far, out of reach; Contained, Wide, Massive |
| Resolution | Routine, uncertain or impossible; the skill or the full effective attribute (R01); active opposition or a passive R03 step; the single check |
| Effect | The owning-rule procedure applied: harm profile and D20 harm (F12), exposure (F13), stress event (F14), a condition from F12B or a new condition defined with its cause, effect, duration, removal and stacking, a temporary Modifier (Attributes), recovery (F13), an item state (F17) |
| Outcome variations | Which degrees change the result. Fictional benefits only unless the owning rule gives a number |
| Duration | Instantaneous; until the end of a stated turn; a number of rounds; declared elapsed time; or until a defined event. No new unit |
| Maintenance | Who, what attention, what action, what resource, what interval |
| Termination | What ends it, including incapacitation, equipment loss, separation, depletion, counteraction and voluntary cessation, as relevant |
| Recovery | Only where an ability genuinely needs one. There is no universal cooldown |
| Restrictions | Limitations, exceptions (each naming the rule it overrides), and immunities per E01-D10 |
| Interactions | The eight RD-005 questions (D10), plus the existing resistance procedure (D11) and the counteraction statement (D12) |
| Dependencies | Stable identifiers of the authoritative mechanics used |

**Development metadata is not a field.** Approval classification, version, balance-review result and owner approval reference sit where governance already puts them: the rule header of the Individual Rule template and the registers. The ability record itself stays at 25 fields.

**The table reference** shows only what play needs (RD-005 section 4): name, activation, cost, target and range, resolution, effect, duration, applicable restrictions, **plus any qualification needed to resolve the ability correctly**. It is a view of the same ability, not a second version.

### 7.3 One sequence for every use of an ability

This reuses F11 section 3 and F12's six steps; it adds no step to either.

1. **Gates.** The ability exists in the profile, the character is eligible, has acquired it, is permitted to activate it, and the intent is feasible. Meeting one gate does not satisfy another (RD-019 item 1).
2. **Declare.** Intent, target, timing, action cost, resources and any foreseeable consequence are stated before uncertainty is resolved (F11 section 3; RD-014 item 7).
3. **Validate.** Awareness, action availability, resources, target, range and environment are checked. An impossible action does not become possible by rolling (R01; RD-019 item 5).
4. **Resolve once.** Routine: no roll. Impossible: no roll. Uncertain: one D100 under R01, opposed or against a passive R03 step. Degrees come from R06. No extra roll is required merely because an effect is extraordinary (RD-013 item 7). **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]**
5. **Apply.** The effect is applied through the owning rule. Consequences and costs are applied once.
6. **Run.** If the effect persists: onset, active duration, maintenance, suspension, termination, recovery, in whichever of those the ability uses (RD-021 item 1). Start, expiry and next upkeep are recorded only if needed, against the existing clock or round (RD-021 item 12).
7. **End.** Termination removes the continuing effect and its authorized modifiers. Completed harm, expenditure and obligations persist (RD-014 item 8; RD-021 item 11).

### 7.4 Who owns what

| Subject | Single owner | E03 Part 1's role |
|---|---|---|
| Elapsed time, rounds, action budget, reaction | F11 | Records the cost; never changes the budget |
| Dice, difficulty, degrees, opposed contests | Resolution | One roll at most; no new die |
| Harm, protection cap, area, conditions | F12, F12B; E01-D10 for resistance | Names the harm kind and condition; never a second protection rule |
| HP, stamina, exposure, recovery | F13 | Applies through it; no new pool |
| Stress and pressure | F14 | One event per distinct occurrence |
| Learning, unlocks, credit | F10, U06 | Names the route; no ability ledger |
| Items, stock, charges | F17, RDA, F21 | Names the owner of the resource |
| Extended activation and danger | UPT | Reused; no ability tracker |
| Command of other beings | F23A, E08 | Not touched |
| Which modules and entries exist | Campaign Profiles, Catalogue Interfaces, Optional Rules | Module gating only |
| Record fields on sheets | Sheet Architecture; each module | Lists the Part 1 fields (D15) |
| **What an ability is, its record, gates, activation, sustain, interruption, stacking, counteraction, balance review** | **E03 Part 1** | **The whole of the module** |

### 7.5 The fourteen requirements and where each lands

| # | Requirement | Where the architecture meets it | Reused rule | Left to modules |
|---|---|---|---|---|
| 1 | Standardized ability records | 7.2; D03, D04 | RD-005; Individual Rule template header | The abilities |
| 2 | Access, acquisition, prerequisites | Five gates; D13 | F07 stage 13; F10; U06-10; Competencies | Specific prerequisites and grants |
| 3 | Activation and resolution | 7.3; D05 | R01 to R06; F12 six steps | Specific checks **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| 4 | Action economy | D06 | F11 section 4; F11A; M04 | Any approved exception |
| 5 | Costs and resources | D07 | F13; RDA; F17; DP-07; RD-022 | Amounts and resource types |
| 6 | Duration and sustained effects | D08 | F11 clock; RD-021 | Durations |
| 7 | Maintenance and interruption | D08, D09 | F11 section 5; RD-021 | Triggers and capacity **[Reconciled by owner clarification 2: no universal limit; every ability or module states maintenance, capacity and compatibility before it is available for play; silence is never unlimited.]** |
| 8 | Stacking and overlap | D10 | F12B; R03; M15; M16 | Compatibility answers **[Reconciled by owner clarification 3: existing restrictions take precedence; each ability defines its stacking; silence grants no accumulation; combinations assessed collectively; the 1 to 99 clamp is not evidence of balance; no new universal modifier cap.]** |
| 9 | Resistance, immunity, vulnerability | D11 | F12, F12B, F13, F14; E01-D10 | Which procedure each ability uses **[Reconciled by owner clarification 4: resistance checks decide whether an effect affects a target; harm protection and its cap of 3 apply only to harm; non-harm resistance gaps need an owner-approved procedure.]** |
| 10 | Counteracting, suppression, dispelling | D12 | RD-014; R01 opposition; R03 | Methods and stages |
| 11 | Contextual balance and counterplay | D14 | RD-012; DP-10 | Calibration |
| 12 | Character and GM record fields | D15 | Sheet Architecture | Domain fields |
| 13 | Dependencies and ownership | 7.4; section 9 | Mechanical Index; Integration Guide | Domain dependencies |
| 14 | Optional modules and presets | D02, D16 | Optional Rules; Campaign Profiles; RD-018 | Module-specific options **[Reconciled by owner clarification 5: preserved state does not authorize continuing benefits; re-enabling does not restore expired effects, refund resources or reset durations.]** |

---

## 8. Owner decisions

All eighteen recommend option A. The options are alternatives to the **recommended design**, not to settled rulings. None changes an accepted U-series package. None adds a numerical value. Answer by number, for example "D01 A, D09 B".

### E03-D01. What does E03 Part 1 own?

- **A. The framework and a few neutral worked examples.** Part 1 defines the how. It writes no ability, no catalogue and no number. Worked examples are illustrations, marked non-normative, that show the framework running across genres. The anomaly dossier, the hazard record and the disease profile stay as they are.
- **B. The framework with no examples.** Less to approve. Nothing to test against, and Planning Decision 4 already approved neutral worked examples.
- **C. The framework plus a starter list of abilities.** Faster for a first game. Duplicates what E04 to E09 own and breaks RD-005's boundary.

**Why A:** it matches RD-005 ("standardize how abilities are defined, not what abilities are capable of doing") and approved Planning Decisions 3 and 4. It also removes finding BF16: with no number in Part 1, the Provisional-defaults tension never arises.
**Consequence:** every downstream package states its own values and brings them for approval. Part 1 can be accepted without any calibration.
**Boundary:** Part 1 must not design magic, psychic, divine, technological or other domain mechanics (the assignment's restriction).
**Evidence:** RD-005; Planning Decisions 3 and 4; Optional Rules lines 54 to 112 (F25); RD-006.

### E03-D02. Is the framework optional, and how does it switch on?

- **A. One elective module, off by default, available in every preset.** Switching it on never changes the preset's name. With it off there are no ability fields, rolls, resource tracking or reference material. A game that uses only ordinary talents switches it on and nothing else.
- **B. Conditional core.** Always in force, used whenever an ability appears. Simpler to state. A game with no abilities would still carry the vocabulary, and it conflicts with the "optional where appropriate" requirement.
- **C. Preset detail.** On by default in Advanced and Simulation. A hidden default cost, and makes Quick Start with talents Custom.

**Why A:** it matches the choice made for species in E01-D02, F07 stage 13 already being "Configurable", and the module-table definition of Elective. RD-018 item 5 requires that disabled modules impose nothing.
**Consequence:** the module table's row E01-E10 (Undeveloped) is split at implementation, for E03 only. The Mechanical Index gets a row.
**Evidence:** Optional Rules module table (line 584); Character Creation line 195; RD-018 item 5; E01-D02.

### E03-D03. What is an ability, and when does one need a record?

- **A. An ability is a capability that creates an effect, an access gate or an exception beyond ordinary use of the rules, and is written as a record.** Skills, competencies, standard actions (F11A) and ordinary equipment use are not abilities. "Category" (innate, learned, granted, item, and so on) is a label, not a separate system. Whether the talent, trait, advantage and disadvantage words each mean a different kind is settled in E03-M2. Part 1 uses only "ability" and the Category field. A record is required only where an ability adds something the ordinary rules do not already give.
- **B. Everything is an ability, including skills.** One list, but duplicates F09 and F10 and contradicts U06-10.
- **C. Define nothing; let each module decide.** Fastest, but is the duplication Planning Decision 3 rejected.

**Why A:** the Foundation already says not every ability is a competency (Advancement section 6) and that standard actions come from F11A. A threshold for needing a record keeps minimal bookkeeping.
**Consequence:** F10's "trait" (personality) and F07's "advantage" keep their meaning until E03-M2 decides otherwise (finding BF10).
**Boundary:** the E01-D08 clarification applies: a species ability is written in this format. Part 1 does not decide which abilities a species has.
**Evidence:** Advancement and Training line 166; Competencies line 59; Character Creation lines 364, 195; F11A; E01-D08.

### E03-D04. What does the ability record contain?

- **A. The approved 25 fields, unchanged.** Required content, such as the resistance statement, the counteraction statement and an action exception, goes inside existing fields (section 7.2). Approval class, version and balance-review result stay in the rule header and the registers. A compact table reference carries what play needs plus any qualification needed to resolve it.
- **B. Add fields** for Resistance, Counteraction, Action exception and Balance review (29 fields). Clearer to fill in. Departs from the approved 25-field record and the FEX-05 acceptance test.
- **C. A shorter record** of about a dozen fields. Easier on paper. Loses information RD-005 and RD-014 require.

**Why A:** the owner approved the 25 fields and the acceptance test names them. Each required statement already has a natural home: Interactions for resistance and counteraction, Action cost for an exception. A fixed count helps paper play and later digital use, because records stay stable.
**Consequence:** Interactions becomes the busiest field, so its required answers are listed as a checklist in the template. If testing shows it overloaded, the owner can add fields later by a separate decision.
**Boundary:** no printable ability cards; those stay optional Phase 4 (RD-005).
**Evidence:** RD-005 sections 2 to 4; plan row FEX-05; Templates/INDIVIDUAL-RULE.md.

### E03-D05. How do abilities activate and resolve?

- **A. One sequence, reusing the existing rules (section 7.3).** The five types are labels that may be combined. They add no action category, die, cooldown or resource. At most one D100 per use; routine and impossible uses need none. Every effect is applied through the rule that owns it, so an ability never creates a new damage die, HP scale or recovery rate. Two universal limits apply to every ability: an ability never makes an essential clue unnecessary to find by another route, and never compels a player's decision or a belief.
- **B. A separate ability resolution engine** with its own dice. Rejected in RD-005.
- **C. Types as action categories**, so a Reactive ability is a new kind of action. Rejected in RD-011 (no additional universal action categories).

**Why A:** RD-005, RD-011, RD-013 item 7 and DP-08 all say this. The F12 six-step procedure is already declared able to resolve "offensive spells and other applicable abilities".
**Consequence:** effects the owning rules cannot yet express (a harm kind not in the list, a new condition) must be defined by the ability's module with the five elements Combat requires (cause, effect, duration, removal, stacking).
**Evidence:** RD-005 section 3; RD-011; RD-013 item 7; DP-08; Combat line 28; Combat line 195; Investigation lines 65, 126; Social lines 154, 221, 377.

**Owner clarification 1 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** Require **one governing resolution procedure per activation** rather than a literal one-dice-roll restriction. Existing opposed checks, D20 harm rolls, extended-task checks and other components of an approved resolution procedure remain applicable. An ability must not introduce redundant activation checks merely because its effects are extraordinary. **Superseded passages (read in the clarified sense):** the summary row "one roll at most"; option A "At most one D100 per use"; section 7.3 step 4 "one D100"; the research touchpoint note "One roll per use" (R02); worked examples A and C; criterion AC06; and the scenario table.

### E03-D06. How do abilities use the action economy, and how are exceptions recorded?

- **A. Existing budget by default; exceptions are named and individually approved.** An ability states which F11 allowance it uses. A reactive ability uses the round's one reaction and competes with Defend. A triggered effect gives no action. A reaction cannot create further reactions. An interruption states whether it occurs before, in place of or after the triggering event. An action exception is written in the Action cost field with the rule overridden, scope, trigger, duration, restrictions and interactions. **Part 1 approves no exception.** Each needs owner approval and balance verification (RD-011).
- **B. Pre-approve a short menu of exceptions**, for example one extra reaction for a named kind of ability. Convenient. It is a new numerical allowance with no approval or calibration.
- **C. No exceptions at all.** Strictest, but the owner chose controlled exceptions over this in RD-011.

**Why A:** it is RD-011's approved governing list, restated as record content. E01-D13 (per-mode movement exceptions) and E01-D11 (natural attacks add no action) will use the same record.
**Consequence:** until an exception is approved, the framework cannot express something like "enhanced reflexes". That is intended.
**Boundary:** Ready and Delay stay Proposed, so no ability may depend on them. F11 4.4 applies unchanged to a joiner.
**Evidence:** RD-011; F11 sections 4, 4.3, 4.4; R02 clarification of 2026-12-15; E01-D11, D13.

### E03-D07. How are costs and resource consumption recorded?

- **A. Name the actual owner of each cost, from existing resources only.** An ability's cost may be action or time (F11), Stamina (F13), a count or condition of an item or consumable (F17, RDA), materials, or an obligation a module defines. The record says who owns the resource (operator or asset), when it is charged, and how it is tracked (DP-07). Charged once. **No universal ability pool, no concentration pool, no "ability points".** Stamina as a cost is allowed only in amounts that a module brings and the owner approves; Part 1 supplies none. RD-008 (emergency exertion) is unaffected.
- **B. An optional universal pool module** (a common energy resource). Easier to balance across domains. Rejected by RD-012 and RD-013 as a mandatory pool; as an option it is a new resource the design principles discourage.
- **C. Time only.** No resource questions at all. Rules out costs RD-013 item 8 explicitly allows (charges, materials, fatigue).

**Why A:** it is RD-012, RD-013 item 8, RD-022 and DP-07 together. It does not decide any amount, which is why it is safe before calibration.
**Consequence:** finding BF07 stays visible: a module cannot make an ability cost Stamina until its amounts are approved. The first module that needs one brings the number.
**Evidence:** RD-012; RD-013 item 8; RD-022; RD-008; DP-07; F13; F28A.

### E03-D08. How do duration, sustained effects, maintenance and interruption work?

- **A. RD-021's lifecycle, in existing time units.** The stages are preparation, activation, onset, active duration, maintenance, suspension, termination and recovery, and an ability uses only those it needs. Duration is stated as instantaneous, a stated turn boundary, a number of rounds, declared elapsed time, or until a defined event; start and expiry are recorded only if needed. Maintenance is stated by actor, attention, action cost, resource and interval, and needs a roll only where real uncertainty exists. A suspended effect keeps its recorded state and original expiry unless the record says it pauses. Termination removes only the continuing effect. Incapacitation, equipment loss, separation and depletion are stated where relevant.
- **B. A universal concentration rule**, with a roll when disrupted. Familiar. Adds a roll and a new interrupt concept rejected in RD-021.
- **C. Fixed duration classes with numbers.** Compact. New numerical values with no approval.

**Why A:** RD-021 items 1 to 12 and R25's separation of reliability from sustainability. It needs no new tracker: the campaign clock or the encounter round is the one record.
**Consequence:** an effect that lasts "for the scene" uses F11's declared duration. The GM, not the framework, decides how long a scene lasts.
**Evidence:** RD-021; F11 sections 1 to 3, 5; topic R25; F12B (end-of-turn wording).

### E03-D09. How many sustained effects can one being keep up?

- **A. No universal limit.** Each module and ability states compatibility and capacity. Where silent, F11 section 5 applies: one actor cannot give overlapping exclusive active attention. Part 1 sets no number. The first module that sustains effects (expected E04) must state its capacity, and playtesting must test it.
- **B. A universal cap** derived from an attribute, such as the helper command limit formula. Predictable. It is a new number and a new rule needing approval and calibration.
- **C. One sustained effect at a time.** Simplest. Excludes legitimate designs (a ward and a flight at once) and RD-021 does not prefer it.

**Why A:** RD-021 item 10 forbids assuming unlimited maintenance and forbids introducing a universal number without approval. Option A is the only choice that adds neither.
**Consequence:** the risk is a module that is silent. The acceptance criteria therefore require a capacity statement in every record that sustains an effect (AC11).
**Evidence:** RD-021 item 10; F11 section 5; F23A.

**Owner clarification 2 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** No universal numerical sustained-effect limit is approved. Every applicable ability or domain module must explicitly establish its maintenance requirements, capacity and compatibility before becoming available for play. Silence must never imply unlimited simultaneous sustained effects. **Superseded passage:** option A "Where silent, F11 section 5 applies" is no longer a fallback for availability; F11 section 5 remains the reused exclusive-activity rule, and capacity must be established before the ability is available. AC11 is strengthened accordingly. The existing exclusive-activity and time-management rules are reused; no separate maintenance engine is introduced.

### E03-D10. How do stacking and overlapping effects work?

- **A. Existing limits apply where they apply; each record answers eight questions; there is no blanket rule.** The existing limits are: the same condition never stacks with itself; distinct conditions combine under R03; injury and stress count the highest once; combined penalties follow the −30 cap in the lower presets; protection caps at 3 (E01-D10); assistance caps at +10; the highest competency bonus counts once; a temporary attribute effect is counted once in the Modifier. Where none of these covers an interaction, the record states it. The eight RD-005 questions are: same effect twice; different abilities with similar effects; reactivation refreshes, replaces or extends; interruptible; ended by incapacitation; dispelled or otherwise countered; same target repeatedly; interaction with existing conditions or resource limits. An ability that leaves one unanswered is incomplete.
- **B. A default for silence**: the same named effect never stacks with itself, and the stronger of two overlapping effects applies. Closes BF04 for any ability that forgets. It is a new universal stacking rule, which RD-005 chose not to adopt.
- **C. A universal modifier cap** on all positive bonuses from abilities. Stops runaway bonuses. A new number and a blanket rule.

**Why A:** RD-005 says "I would not introduce a blanket stacking rule at this point", and DP-05 says combine independent impairments and never duplicate one. The gap in BF04 is closed by requiring the question to be answered, not by supplying the answer for every future ability.
**Consequence:** unbounded positive bonuses are possible only if a designer states that they are. Option B stays available later if playtest shows silent records are common.
**Evidence:** RD-005 section 5; topic R05; DP-05; Resolution R03; F12B section 1; GM-01 line 294; Attributes line 181.

**Owner clarification 3 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** Binding requirements: existing stacking restrictions take precedence; every applicable ability explicitly defines its stacking behavior; unspecified stacking interactions do not constitute permission to accumulate benefits; ability combinations are evaluated collectively as well as individually; unrestricted action generation, resource loops and duplicate application of the same benefit remain prohibited; the existing 1 to 99 resolution clamp is not sufficient evidence of mechanical balance. No new universal numerical modifier cap is approved. **Superseded passage:** the Consequence "unbounded positive bonuses are possible only if a designer states that they are" is replaced by these requirements.

### E03-D11. How do resistance, immunity and vulnerability connect to the framework?

- **A. The record names an existing resistance procedure; E01 owns protection.** The record states which applies: the defender's reaction against an attack (F12), DEX evasion for an area effect (F12B), the CON exposure check (F13), the WIL pressure check (F14), an opposed check (R01), or a passive difficulty on the R03 ladder (RD-014 item 5), or none because the effect is harmless or cooperative. Protection from harm is the E01-D10 procedure: a rating of 0 to 3 for a named kind of harm, inside the cap of 3, vulnerability raising the harm profile one step, and exceptional immunity only through specifically approved modules or profiles. Where no existing procedure fits an effect (BF05), the module proposes one for owner approval; the framework forbids silent invention.
- **B. A universal saving throw for abilities.** One familiar rule. A second resolution engine that duplicates F12, F13 and F14.
- **C. Leave resistance wholly to modules.** Least work now. Reopens the duplication risk FEX-17 assigns to a single owner.

**Why A:** the owner approved one resistance procedure and a cap of 3 (E01-D10 with clarification), and RD-014 item 5 allows a passive R03 step. The framework adds the requirement to name the procedure, not a new procedure.
**Consequence:** BF06 is a sequencing note, not a block: Part 1 cites E01-D10 and Combat section 5 now, and the link to the E01 rule file is added when E01-M1 is written.
**Boundary:** "no mind control" (Social) stays. Any mental or information effect brings its own limits (E07 and E04).
**Evidence:** E01-D10 and clarification; FEX-17; Combat sections 1, 5, 8; F12B; F13 line 310; F14; RD-014 item 5; Social lines 154, 193, 221.

**Owner clarification 4 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** Resistance checks are explicitly distinguished from harm protection. Resistance checks determine whether an effect successfully affects a target. Harm protection reduces applicable harm through the existing protection procedure, including the approved cap of 3. The cap of 3 is not applied to unrelated resistance checks. Where an existing procedure cannot adequately resolve an effect, the owning module must propose an explicit procedure for owner approval before introducing that effect. Broadly reusable resistance procedures are incorporated into the shared framework through an approved extension rather than duplicated across downstream modules.

### E03-D12. How do counteracting, suppression and dispelling work?

- **A. RD-014's procedure as the shared rule.** Four outcomes are distinguished: interruption, suppression, removal and neutralization. An effect's record says whether it can be countered, by which methods, at which stages, and what success or failure does. Compatibility is decided before rolling. The operator's competence (skill, competency, ordinary modifiers) and the effect's potency (a passive step on the R03 ladder, or active opposition under R01) are separate and never double-counted. Routine counteraction needs no roll, impossible none, uncertain one D100. A reactive counteraction uses the authorized reaction. Suppression keeps the original duration unless stated and refunds nothing. Removal does not undo completed harm. A failed attempt costs its time and resources, and no retry without changed circumstances. There is no universal counterspell resource, potency scale or cancellation hierarchy.
- **B. A potency rating scale** (a number on each effect) compared with a counter rating. Tidy. New numbers and a statistic RD-014 rejects.
- **C. Counteraction only through physical means.** No new rule. Rules out dispelling entirely, which RD-013 and FEX-11 expect.

**Why A:** RD-014 is already detailed enough to restate. Planning Decision 3 places FEX-11 inside Part 1, so this is where "numerical potency" would be decided; the recommendation decides it by using the existing ladder, which adds no value.
**Consequence:** every ability designer picks a ladder step or an opposed check for potency, so the choice is provisional and for calibration.
**Evidence:** RD-014; R01; R03; R06 ties; F11 section 4; topic R04.

### E03-D13. How do access, acquisition and prerequisites work?

- **A. RD-019's five gates over the existing acquisition rules.** The gates are: it exists in the game's profile, the character is eligible to acquire it, has acquired it, is permitted to activate it, and the intended effect is feasible. Acquisition uses the existing creation allocation, advancement and unlock rules (F07 stage 13, F10, U06-10, competency level or separate instruction). Permanent acquisition prerequisites are kept apart from continuing activation requirements, so losing a focus or power source stops use without erasing what is learned. Temporary inability is not loss; regaining access does not refund resources or reset duration. A class, species, occupation or affiliation grants only what it explicitly authorizes. No eligibility score, permission currency or ability ledger. Part 1 adds no creation budget.
- **B. A separate ability advancement track.** Clear progression. Duplicates F10 and U06, and U06-10 rejected "hundreds of unnecessary independent advancement tracks".
- **C. Everything is a competency.** One mechanism. Rejected by U06-10 and the F09 structure.

**Why A:** RD-019 items 1 to 10 and R22 (competence versus readiness).
**Consequence:** duplicate acquisition is answered once: a second copy of the same ability is not a new ability; a different source gives access to the same record, not a second one. The record states whether a second source changes anything (D10).
**Evidence:** RD-019; U06-08, U06-10; Competencies line 59; Character Creation lines 195, 364; F10; topic R22.

### E03-D14. How is balance reviewed?

- **A. RD-012's twelve questions are a development checklist for every ability, with the thirteen restrictions as acceptance rules.** The questions are: access, investment, effectiveness, magnitude, versatility, action economy, resource cost, sustainability, risk, restrictions, counterplay and opportunity cost. They are not character statistics. The review result is development metadata (D04), not a record field and not a number. Passive abilities and combinations are included. The restrictions carry through: ordinary characters stay meaningful, no mandatory universal pool, no automatic level scaling, no unrestricted action generation or resource loops, and calibration and playtest are mandatory before acceptance.
- **B. A numerical balance score** per ability. Comparable across domains. A new numerical system RD-012 rejected (option A of RD-012).
- **C. Leave balance to each module.** Rejected by RD-012 (option C).

**Why A:** the owner chose contextual balance (option B) for this exact framework.
**Consequence:** a downstream package cannot be accepted on the checklist alone; calibration and playtesting still apply (FEX-40).
**Evidence:** RD-012; DP-10; topic R25; Comparative SRD Research 012 (comparative only).

### E03-D15. What goes on character records and GM records?

- **A. A minimal ability entry.** On the character record, for each ability held: its name or identifier, its source, and the state that actually matters in play (active, suspended, start, expiry, next upkeep) when it matters, plus the compact table reference. No new sheet page, no per-ability tracker, no required field when the module is off. The GM holds the development records by reference. Resource state is recorded once where the resource lives (the item, the character, the campaign clock). The printable layout waits, as the architecture requires, until after E01 to E18.
- **B. Ability cards** (RD-005 optional). Handy at the table. Deferred to Phase 4 by the owner.
- **C. The full development record on every sheet.** Complete. Heavy bookkeeping for players.

**Why A:** it follows Sheet Architecture sections 2B and 4 and RD-005 section 4.
**Consequence:** the field list is stated in prose and the paper layout is not designed. A game's own sheet decides placement.
**Evidence:** Sheet Architecture; RD-005 sections 4, 7; RD-021 item 12; RD-019 item 10.

### E03-D16. How do profiles and presets treat abilities?

- **A. Profile validation per RD-018; one rule set in every preset.** A game profile lists which abilities exist. Dependencies must resolve before an ability is enabled: if one needs an excluded skill, resource or module, the profile gives an approved alternative or excludes the ability. Nothing is silently granted. Changing the profile mid-campaign keeps earned qualifications, possessions and running effects; present feasibility is judged separately from retained knowledge (RD-018 item 7). Module continuity follows the existing rule: disabling suspends future scheduled effects, keeps identity and history, and re-enabling does not resume automatically. Presets change record detail only (the same ability itemized more finely in Advanced and Simulation), never outcomes (F11 section 7).
- **B. Preset-specific ability rules.** Tailored depth. Contradicts "same outcomes, detail adds no extra rewards".
- **C. No validation.** Least work. Allows an ability to be taken whose required skill does not exist in the game.

**Why A:** RD-018 items 1 to 9, the existing module continuity rule and F11 section 7.
**Consequence:** the abilities part of FEX-01 acceptance (a disabled module has no effect; a missing dependency is refused) can be tested at Part 1.
**Evidence:** RD-018; Optional Rules module table and continuity rule; Campaign Profiles; Catalogue Interfaces; F11 section 7; plan row FEX-01.

**Owner clarification 5 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** Disabling a module preserves acquired knowledge, possessions, historical consequences and necessary state records. Preservation of state does not automatically authorize continuing mechanical benefits from a disabled module. Re-enabling follows the existing module continuity rules and does not automatically restore expired effects, refund resources or reset durations.

### E03-D17. Where do the rules live, and how are labels handled?

- **A. One new rule file and one template.** Proposed: `Rules and Mechanics/Abilities and Talents.md` (the plan's proposed name), with Part 1 as its first part, and `Templates/ABILITY.md` built on the Individual Rule header. Research topic identifiers are always cited with their prefix ("research topic R05", or the RD number), never bare, so they cannot be read as Resolution rules (BF02). Stale cross-references that the framework makes inaccurate, and nothing else, may be corrected during implementation: the module table row E01-E10, MI-010, the Template Inventory row for abilities, Character Creation stage 13 pointer, the Combat future-module sentences (as pointers, not changes). Anything replaced is archived first, byte for byte with SHA-256.
- **B. Two files** (framework and talents). Cleaner separation, but E03-M2 would then need a new file link and would split one subject.
- **C. Put it inside Optional Rules.** Fewer files. That file is already 155 KB and holds many unrelated modules.

**Why A:** E01-D18 made the same choice for species, and the plan names the file.
**Consequence:** BF06 (the E01 link) is resolved by a pointer added when E01-M1 exists. No rule file outside the listed rows changes in Part 1.
**Evidence:** plan section 4 (E03); E01-D18; Optional Rules; Templates/TEMPLATE-INVENTORY.md; finding BF02.

### E03-D18. Where does the core topic check run, and how is Wave 1 sequenced?

- **A. As the first step of E03-M1 implementation, reported to the owner before any rule is written.** It covers the fifteen topics Planning Decision 5 lists, using the touchpoint table in section 6 as its starting point, limited to how abilities touch each topic. Its result is a short report; any real conflict with an accepted rule returns to the owner as a decision and does not become a silent change. Wave 1 does not start until Atlas verifies Wave 0 and the owner accepts it (CF-142).
- **B. A separate task before E03-M1 is authorized.** Gives an earlier warning. Adds a stage the approved plan does not have, and is a larger audit than "unrelated audits" allows today.
- **C. Skip it.** Fastest. Breaks the Research Register's condition for implementation and Planning Decision 5.

**Why A:** Planning Decision 5 option A, approved.
**Consequence:** the touchpoint table here is not the check; nothing in it is reported as the check having been done.
**Evidence:** Plan Decision 5, section 9 (E03-M1); CF-142; Research Register topics list.

**Owner clarification 6 (approved 2026-12-24 19:40Z; binding; takes precedence over any conflicting text of this decision, example, criterion or step).** The complete fifteen-topic compatibility check required by Planning Decision 5 must occur **before new mechanical rules are written**. Every topic is evaluated against its approved scope, and no topic is assumed irrelevant solely on the preliminary touchpoint review in section 6. Any genuine conflict with an accepted U-series rule returns to the owner for resolution; no silent mechanical correction is authorized. **Superseded passages:** the text limiting the check to "how abilities touch each topic" and treating the section 6 touchpoint table as its starting scope (including the five topics marked No). The check is an implementation-stage step and has not been performed.

---

## 9. Cross-package dependency analysis

### 9.1 What E03 Part 1 consumes

| Needs | From | Status | Effect on Part 1 |
|---|---|---|---|
| Action budget and reaction | F11 | Working; values provisional | Records cost only. Ready and Delay are not used |
| One resolution procedure | Resolution | Working | None |
| Harm, protection cap, area, conditions | F12, F12B, U08 | Approved; playtest required | Names harm and condition |
| Stamina, HP, exposure | F13 | Retained | Applies through it |
| Pressure | F14 | Retained | Applies through it |
| Acquisition and unlock | F07, F10, U06 | Approved | Names the route |
| Items, stock, charges | F17, RDA | RDA optional; F17 section 10 proposed | Item abilities wait on E16 and E14 for item properties |
| Extended activation | UPT | Approved | Reused |
| Single resistance procedure and cap 3 | E01-D10 | Approved decision; E01-M1 unwritten | Citation only (BF06) |
| Format for innate abilities | E01-D08 | Approved | Part 1 is that format |
| Profile and module gating | Campaign Profiles, Optional Rules | Approved | Module row |

### 9.2 What Part 1 supplies, and must not do

| Package and milestone | Part 1 supplies | Part 1 must not do | Needs back |
|---|---|---|---|
| E01-M2 innate abilities | Record, innate gate, stacking and exception rules | Choose species abilities | Nothing. E01-M1 can proceed in parallel **[Superseded in part by CF-163: E01-M1 also follows E03 Part 1 acceptance, so it cannot proceed in parallel; E01-M2 needs E03-M1 and E01-M1.]** |
| E02-M1 classes | Access and unlock contract; "refer to abilities by record" | Set class eligibility or cost (Decision 10) | Class grant list |
| E03-M2 talents and traits | Definition of ability; record | Decide trait, talent, advantage or disadvantage words (Decision 11) | Naming decision |
| E04-M1 magic | Record; counteraction; sustained lifecycle; shared effect contract (RD-013 item 6) | Define paradigms, spells, learning, resources | Capacity of sustained effects (D09); cost amounts (D07) |
| E05-M1, M2 rituals, enchantment | Extended-activation reuse; item ability record | Write ritual or enchantment rules | E16-M1 item limit |
| E06-M1 divine | "Source with stated terms" gate | Decide divine favor numbers (Decision 12) | Source definition |
| E07-M1 psychic | Resistance and information-effect limits | Define psychic powers | Resistance procedure for mental effects (BF05) |
| E08-M1, M2 summoning, transformation | Lifecycle, termination, action rule, character-state continuity | Write control or form specifications (Decisions 13, 14) | Entity contract |
| E09-M1, M2 alchemy, curses, corruption | Effect on a target uses the condition and exposure shape | Write corruption, duplicate exposure | E03 conditions; RD-006 |
| E10-M2 creature abilities | Compact record usable at NPC size | Scale above 100 (Decision 7) | Creature record |
| E14-M2, E15-M1 technology, augmentation | Operator versus device resource; installed-equipment gate | Define devices or implants | E14-M1 device record |
| E16-M1, M2 equipment | Item-borne ability record | Price or balance items | Item limits |
| E17-M2 threat check | Balance checklist; record | Rate threats | Final test pass |

### 9.3 Ordering

The plan puts E03-M1 in wave 1 with no dependency on any other E milestone, and it is the prerequisite of E01-M2, E02-M1, E03-M2, E04-M1, E06-M1, E07-M1, E08-M1, E09-M1, E09-M2, E10-M2, E14-M2 and E15-M1. This review finds **no circular dependency** (the E01 and E03 loop is already broken by E01-M2). It does find **one soft same-wave link** (BF06): Part 1 cites the E01-D10 decision, and the link to the E01 file is completed afterwards. It also finds that **three downstream gaps will fall to the first modules that need them**: cost amounts (D07, E04), sustained-effect capacity (D09, E04), and a mental-effect resistance procedure (D11, E07). Part 1 should list these as open items so they are not forgotten. **[Amended by CF-163: E03-M1 is also the prerequisite of E01-M1, because E01 implementation follows E03 Part 1 acceptance; E01-M1 moves to wave 2.]**

---

## 10. Neutral worked examples

Illustrations only. Not approved abilities, not game content, and they contain no numerical value other than those that already exist. "[game value]" marks something a game would supply.

### 10.1 Four compact records across genres

**A. Interposing guard (reactive, any genre with protective abilities).**

| Field | Entry |
|---|---|
| Activation | Reactive |
| Trigger | An attack the user is aware of, against the user or a character within reach. Used before the attack is resolved |
| Action cost | The reaction. If the user has already used it this round, the ability cannot be used |
| Resolution | Uncertain; one D100 on the stated skill **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| Effect | On success, protection of [game value] against the named harm kind for that one attack, counted inside the cap of 3 |
| Duration | The one attack |
| Interactions | Same effect twice: does not stack. Interruptible: no. Counteractable: no. Target hit again: new use needs the reaction again |
| Resistance, counteraction | Not applicable (defensive) |

*What it shows:* a reactive ability competes with Defend (F11 section 4), states its timing against the trigger (D06), uses the cap of 3 (D11), and needs one roll (D05). **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]**

**B. Servo-assisted lift (technological or augmented, sci-fi).**

| Field | Entry |
|---|---|
| Activation | Active, while powered |
| Prerequisites | A compatible installed augmentation; power available |
| Acquisition | Installed; use needs no additional training beyond the lift's governing skill |
| Action cost | The same action the lift would cost unaided |
| Resource cost | Power from the augmentation's own reserve (owned by the asset, not the character) |
| Effect | A temporary Modifier to the stated attribute for the declared task only |
| Termination | Power depleted; augmentation disabled |
| Recovery | The reserve recharges by the equipment's own rule |

*What it shows:* operator capability and device power are separate (RD-022). Losing power stops use without losing the ability (RD-019 item 4, D13). The attribute change is counted once in the Modifier (D10).

**C. Read the room (grounded investigative or psychic, modern or horror).**

| Field | Entry |
|---|---|
| Activation | Active |
| Action cost | Main action |
| Target, Range | One being, within near |
| Resolution | Uncertain; opposed by the target's relevant skill, or a passive step if the target is unaware **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| Effect | The user learns a general emotional state. Never thoughts, never certainty, never a fact an essential clue depends on |
| Outcome variations | Strong or better adds a small extra detail (R06 reading of degrees) |

*What it shows:* an information effect keeps its limits (D05), uses an existing opposition (D11), and does not replace an independent route to the essential conclusion (F15 evidence rules).

**D. Field improviser (nonmagical talent).**

| Field | Entry |
|---|---|
| Activation | Active |
| Prerequisites | A stated competency level in repair work |
| Action cost | The cost the repair would normally take; no exception |
| Effect | A repair made without the usual tools carries a stated fictional limit instead of a penalty. It never grants materials or time |
| Dependencies | F21 repair; F17 condition |

*What it shows:* a game with no magic uses the same record and unlock rules (D13), the module being on and everything else off (D02).

### 10.2 Two further examples

**E. Corrosive spit (extraordinary creature).** Active; uses the creature's main action. An ordinary attack check against the target's defense; on a hit the harm profile applies as for any attack, and a stated condition rider follows F12B, which states a cause, an effect, a duration, its removal and that the same condition never stacks with itself. Armor counts only if it protects against that harm kind. A creature immune to the effect is immune only under an approved profile (E01-D10). *Shows:* E10-sized records, existing attack and condition rules, no new dice.

**F. Sanctuary blessing (sustained, divine or magical).** Sustained; the maintainer must stay conscious, within near of the protected, and spend a stated attention (a main action each round is not required unless the record says so). A second source of the same blessing does not stack with the first (same effect). Suppression by an authorized counteraction keeps the original expiry. If the maintainer is incapacitated the record says whether it ends or is suspended. *Shows:* RD-021 lifecycle (D08), stacking (D10), counteraction (D12) and the sustained-capacity question left to the module (D09).

### 10.3 The framework against the remaining domains (fit tests, not designs)

| Domain | A single sentence that must remain true |
|---|---|
| Summoning (RD-015) | The summoner gains no extra personal action because another being exists; the being takes its own turn |
| Transformation (RD-016) | Form changes capabilities, not identity; HP and Stamina continue and a changed maximum refills nothing |
| Ritual (RD-020) | Collaborative work uses UPT and R02 assistance, not a new tracker |
| Psychic | An information effect never fully reveals the truth and never overrides player choice |
| Divine | Access comes from a source with stated terms, not from a belief system required by the Foundation |

### 10.4 Scenario tests

| Scenario | Expected result under the recommended framework |
|---|---|
| Reaction already used | A reactive ability cannot be used; no exception applies unless one is approved |
| Duplicate acquisition | A second source gives access to the same ability record; the record says whether anything changes |
| Lost prerequisite, then restored | The ability is not lost; activation is blocked while the requirement is missing; resources and expiry are not refunded when access returns |
| Two similar effects | Existing stacking limits apply; where silent the record must have answered; otherwise the record is incomplete |
| Non-magical game, talents only | Module on, no magical fields; no pool, no mana, no extra rolls **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| Module switched off mid-campaign | Future scheduled effects suspend; identity and history keep; re-enabling needs GM confirmation |
| Suppression then expiry | Suppressed effect keeps its original expiry; it does not pause unless stated |
| Maintainer incapacitated | The record's stated termination or suspension applies |
| A condition with no existing name | The module defines cause, effect, duration, removal and stacking |
| Item-borne ability, item destroyed | Item rules handle the item; whether the ability exists apart from it is in Prerequisites |

---

## 11. Acceptance criteria

Reviewed on paper, with dice and printed pages, no software.

| # | Criterion | From |
|---|---|---|
| AC01 | The record has the 25 approved fields, unchanged, and a game can mark inapplicable fields | RD-005; FEX-05 |
| AC02 | The five activation types are labels that can combine, and add no action, die or resource | RD-005; RD-011 |
| AC03 | A development record and a table reference exist for one ability and carry the same content | RD-005 section 4 |
| AC04 | A game with the module off has no ability field, roll, resource track or reference | RD-018 item 5; D02 |
| AC05 | A nonmagical game using only talents plays with the module on and nothing magical | Plan row E03 |
| AC06 | An uncertain use needs at most one D100; routine and impossible uses need none | R01; RD-013 item 7 **[Reconciled by owner clarification 1: one governing resolution procedure per activation; opposed, D20 harm, extended-task and other components of the approved procedure still apply; no redundant activation check.]** |
| AC07 | A reactive ability uses the round's one reaction and cannot be used when it is spent | F11 section 4; D06 |
| AC08 | Triggered effects grant no action; a reaction cannot generate a reaction; the interrupt timing is stated | RD-011 |
| AC09 | An action exception names the rule overridden, scope, trigger, duration, restrictions and approval; Part 1 contains none | RD-011; DP-09 |
| AC10 | Every cost names its owner, its charge boundary and its tracking, and is charged once; no universal pool exists | RD-012; RD-022; DP-07 |
| AC11 | Every record that sustains an effect states its capacity or compatibility | RD-021 item 10; D09 **[Reconciled by owner clarification 2: no universal limit; every ability or module states maintenance, capacity and compatibility before it is available for play; silence is never unlimited.]** |
| AC12 | Duration uses only existing units; start and expiry are recorded only when needed | RD-021 item 12 |
| AC13 | A suspended effect keeps its original expiry unless the record says otherwise | RD-021 item 8; RD-014 item 8 |
| AC14 | All eight interaction questions are answered or marked inapplicable in every record | RD-005 section 5 |
| AC15 | No blanket stacking rule exists; existing stacking limits are cited, not restated | RD-005; D10 **[Reconciled by owner clarification 3: existing restrictions take precedence; each ability defines its stacking; silence grants no accumulation; combinations assessed collectively; the 1 to 99 clamp is not evidence of balance; no new universal modifier cap.]** |
| AC16 | Every ability names its resistance procedure from the existing set, or states none is needed | D11; BF05 **[Reconciled by owner clarification 4: resistance checks decide whether an effect affects a target; harm protection and its cap of 3 apply only to harm; non-harm resistance gaps need an owner-approved procedure.]** |
| AC17 | Protection from any ability counts inside the cap of 3; immunity follows E01-D10 only | E01-D10; FEX-17 **[Reconciled by owner clarification 4: resistance checks decide whether an effect affects a target; harm protection and its cap of 3 apply only to harm; non-harm resistance gaps need an owner-approved procedure.]** |
| AC18 | Counteraction states compatibility, methods, stages and outcome type; competence and potency are not double-counted; no unlimited retry | RD-014; FEX-11 |
| AC19 | The five access gates are distinct; losing a continuing requirement does not erase a learned ability | RD-019 |
| AC20 | Learning is credited once and no ability ledger, creation budget or new currency exists | U06-10; F10 |
| AC21 | The twelve balance questions are a checklist, not a statistic; combinations and passive abilities are reviewed | RD-012 |
| AC22 | The character record needs only the minimal entry; no new sheet page | Sheet Architecture; D15 |
| AC23 | A profile with a missing dependency is refused; an excluded ability cannot be acquired | RD-018; FEX-01 **[Reconciled by owner clarification 5: preserved state does not authorize continuing benefits; re-enabling does not restore expired effects, refund resources or reset durations.]** |
| AC24 | No ability makes an essential clue unnecessary to find, compels a player decision or compels belief | Investigation; Social; Plan row 16 |
| AC25 | The framework contains no ability, no catalogue and no new numerical value | D01; assignment |
| AC26 | Citations never use a bare research-topic R-number | BF02; D17 |

Verification type for each is desk verification by Claude, independent verification by Atlas, and human playtesting later. Playtesting and calibration remain mandatory before final mechanical acceptance (FEX-40).

### 11A. Supplementary acceptance criteria arising from the owner clarifications

AC01 to AC26 above are the twenty-six original criteria, preserved. The following supplement them and do not replace any of them.

| # | Criterion | From |
|---|---|---|
| AC27 | Each activation has one governing resolution procedure; opposed checks, D20 harm rolls and extended-task checks that belong to it apply, and no ability adds an activation check only because its effect is extraordinary | Clarification 1; D05 |
| AC28 | No universal numerical sustained-effect limit exists; a record that sustains an effect states maintenance, capacity and compatibility before it is available for play; silence is never read as unlimited; no separate maintenance engine exists | Clarification 2; D09 |
| AC29 | Every ability defines its stacking behavior; silence grants no accumulation; combinations are assessed together; the 1 to 99 clamp is not cited as evidence of balance; no new universal modifier cap exists | Clarification 3; D10 |
| AC30 | Resistance checks and harm protection are kept distinct; the cap of 3 is applied only to harm protection; any non-harm effect without an adequate existing procedure waits for an owner-approved procedure, and a reusable one is added to the framework by approved extension | Clarification 4; D11 |
| AC31 | Disabling a module keeps knowledge, possessions, history and state records without continuing benefits; re-enabling does not restore expired effects, refund resources or reset durations; the fifteen-topic check is complete and precedes new rule text | Clarifications 5 and 6; D16, D18 |

---

## 12. Bounded implementation plan

**Not authorized.** Nothing below starts until all of these hold: (1) Atlas supplies independent verification of Wave 0 and the owner records Wave 0 closed (CF-142); (2) the owner decides D01 to D18; (3) the owner authorizes E03 Part 1 implementation in a separate message. Implementation of E01 is a separate authorization and follows Part 1's acceptance. **Status after owner approval (2026-12-24 19:40Z):** condition (2) is met (D01 to D18, Option A, with six clarifications), and the clarifications are incorporated in steps 3 and 4. Conditions (1) and (3) are not met: Wave 0 is open and implementation is not authorized.

| Step | Work | Output |
|---|---|---|
| 1 | Recheck the baseline against current `main`; list what changed since `0251f02` | Short note |
| 2 | Archive anything to be replaced, byte for byte with SHA-256 | Archive entries |
| 3 | **Core topic check (D18):** fifteen topics, how abilities touch each; report any conflict as a decision | Short report to owner before rules are written **[Reconciled by owner clarification 6: all fifteen topics are evaluated in full against approved scope before any new rule is written; the touchpoint review is not the check.]** **[Step 3 is a full fifteen-topic check, as clarified above; it precedes step 4, writing the rules.]** |
| 4 | Write the Part 1 rules in `Rules and Mechanics/Abilities and Talents.md`, following the owner's decisions exactly | Rule text |
| 5 | Write `Templates/ABILITY.md` on the Individual Rule header with the 25 fields and the Interactions checklist | Template |
| 6 | Add the module row and correct the listed stale cross-references only (module table row E01-E10, MI-010 and a new row, Template Inventory, Character Creation stage 13 pointer, Combat future-module pointers) | Cross-references |
| 7 | Add the neutral worked examples (section 10) as marked non-normative | Examples |
| 8 | Register entries: decision, change, development log, master and canon registers, with new CF, CH, DL and CM numbers; update the Integration Guide | Registers |
| 9 | Verification: scripted checks for AC01 to AC26, link check, a fresh-clone read-back | Evidence file **[Amended by CF-163: verification covers AC01 through AC31, the twenty-six original criteria and the five supplementary criteria AC27 to AC31 in section 11A.]** |
| 10 | Stop. Atlas independently verifies; the owner accepts | Report |

**Excluded.** E01 implementation; Part 2 (talents, traits, advantages, disadvantages); any ability, spell, power or catalogue; any numerical value; any action exception; any Stamina spending schedule; sustained-effect capacity numbers; printable ability cards or sheet layouts (Phase 4); software; reopening any U-series decision; Foundation v1.0 certification; the unrelated fourteen-of-fifteen portions of the core topic check beyond how abilities touch them. **[Reconciled with binding owner clarification 6 (D18) by CF-163: the exclusion of "the unrelated fourteen-of-fifteen portions of the core topic check beyond how abilities touch them" is superseded. The complete fifteen-topic compatibility check, every topic evaluated against its approved scope, is an included first step (step 3) and must precede any new mechanical rule. The wording is retained for traceability.]**

**Files expected to change at implementation:** one new rule file, one new template, one evidence file, and the cross-reference rows listed above. Expected: no change to F11, F12, F13, F14 or Resolution text.

---

## 13. What was and was not checked

- **Read in full or in relevant part:** the governing instructions, the Development Plan sections for E03 and the dependency, milestone and wave tables, the E01 package and its approval record, RD-005, RD-011 to RD-016, RD-018 to RD-022, RD-008, the DP principles and topic entries named above, Time and Actions F11 and F11A, Resolution R01 to R06 and GM-01, the Combat conditions, area and armor sections, Injuries stamina and exposure, Psychology resilience and the supernatural note, Attributes, Skills and Competencies unlock text, Advancement section 6, Character Creation stages and advantage, Inventory section 10, Optional Rules (F25, F27, module table, Resolve), Campaign Profiles, Catalogue Interfaces, the Sheet Architecture, and the templates.
- **Not read line by line:** the 550 competency records, the full Economics, Property, Crafting, Construction and Agriculture files, and the archive. None bears on the framework except where cited.
- **Revision note:** the rule files were read at `f3f8599` and are identical at `0251f02`. The intervening commits changed only registers, the Roadmap, the E01 package, one evidence file and the Rules Reference working design.
- **Not run:** any script, any playtest, any calibration. Findings are desk review.
- **Not checked:** the repository's own link integrity, which belongs to implementation step 9.
- **Fixed points relied on and not reopened:** U01 to U21 as accepted; Planning Decisions 1 to 5; E01-D01 to D18 and the four clarifications; CF-138 to CF-142.
- **One caution:** RD-013 to RD-022 are recorded as design recommendations authored under the owner's delegation, not sentence-by-sentence approvals. Where this package leans on them (D07 to D13), the owner's decision on the matching numbered item is what confirms the reading.

## 14. How to answer

Reply with the decision numbers and letters, for example "D01 to D18 A", or "A except D09 B". A letter with a note will be read as the letter plus the note. Silence on an item is not approval. Approval records decisions only; it does not authorize implementation. After your answer and Atlas's review, the package becomes a decision record, and E03 Part 1 implementation waits for Wave 0 closure and your separate authorization.

**Answer recorded 2026-12-24 19:40Z:** Option A for D01 to D18 with the six binding clarifications above. The approval is for the decisions only.

---

## 15. Outstanding downstream requirements recorded on approval

These are not resolved by Part 1 and are recorded so that no later package assumes them.

| # | Requirement | Owner of the work | Source |
|---|---|---|---|
| 1 | **Stamina expenditure:** no approved Stamina spending amount exists. A module may make an ability cost Stamina only in amounts it brings and the owner approves (D07, BF07). RD-008 is unaffected | The first domain module that needs one (expected E04) | D07; BF07 |
| 2 | **Sustained-effect capacity:** each domain module states maintenance, capacity and compatibility before its abilities are available; playtesting must test them. The first module that sustains effects (expected E04) is the first test | Each domain module; E04-M1 first | D09; clarification 2; AC11, AC28 |
| 3 | **Non-harm resistance procedures:** a single-target effect that is not an attack, area effect, exposure or pressure event has no approved procedure. The owning module proposes one for owner approval; a broadly reusable one is added to the shared framework by approved extension | Each owning module (E07-M1 for mental effects); owner approval | D11; clarification 4; BF05; AC30 |
| 4 | **Stacking definitions and combination review:** each ability defines its stacking; combinations are reviewed collectively; calibration and playtesting remain mandatory | Each domain module; E17-M2 final check | D10, D14; clarification 3; AC29 |
| 5 | **Module continuity wording:** the continuity rule in Optional Rules is cited, not changed, when the framework module row is written | E03-M1 implementation | D16; clarification 5 |
| 6 | **Fifteen-topic core compatibility check:** first implementation step, reported to the owner before any rule is written; real conflicts return to the owner | E03-M1 implementation (step 3) | D18; clarification 6; BF15 |
| 7 | **E01 link:** E01-D10 and Combat section 5 are cited now; the link to the E01 rule file is added when E01-M1 exists | E01-M1 | BF06 |
| 8 | **Action exceptions, trait wording, calibration and playtesting** remain with the downstream packages and FEX-40 | E03-M2, domain modules | D06, D03, D14 |
