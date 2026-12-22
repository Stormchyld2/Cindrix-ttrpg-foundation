# Phase 2 Execution Record

Continuation record for Phase 2 mechanical validation (authorized 2026-12-13). Read with the [Validation Matrix](Phase%202%20Validation%20Matrix.md). Findings and decisions are in the [Migration Register](../Migration%20History/Migration%20Register.md), "Phase 2 findings and decision register". Phase 2 is not closed; Phase 3 has not begun.

## Continuation point

**Phase 2 closed 2026-12-14** by owner authorization ("Close and go to 3"), on verified baseline `3692f83c090a16e56a7711fce7bf585e3002f880`. All 36 findings resolved; provisional and Proposed classifications are unchanged. The owner authorized Phase 3, character sheet reconciliation, in the same instruction. Phases 4 and 5 are not authorized. Nothing remains in Phase 2. Sections below are history.

## Work packages

| WP | Status | Commit |
|---|---|---|
| 1 Resolution, attributes, skills | Complete | see git log |
| 2 Character creation, occupations | Complete | see git log |
| 3 Competencies, advancement, assessment | Complete | see git log |
| 4 Inventory and load | Complete | see git log |
| 5 Encounters | Complete | see git log |
| 6 Economy and trade | Complete | see git log |
| 7 Crafting, construction, property | Complete | see git log |
| 8 Agriculture, survival, disease, travel | Complete | see git log |
| 9 Campaign layers | Complete | see git log |
| 10 Optional rules and GM procedures | Complete | see git log |
| 11 Cross-era desk walkthroughs | Complete | see git log |

Latest commit before this record: `8a187dfd91900f768f95997f28c5d8019784e0cc`.

## Verification evidence

Checks were run as desk walkthroughs and arithmetic recomputation. No human playtest.

### WP1

- R06 bands recomputed for every target 1 to 99; all eleven printed rows and six opposed-contest rows match enumeration.
- Attribute worked comparison (three methods, eight derived values each) and age-trade limits recomputed; all match.
- 30 skills, one governing attribute each, 30 example rows; six worked checks recomputed.

### WP2

- 346 occupation profiles with allocations: five distinct valid skills, correct era distribution, grant and target IDs in the 550 catalogue, targets at or above grants. Six status-only profiles carry no allocation by design. All have a primary attribute row summing to 5.
- Creation fixtures A to C recomputed.
- 17 native pregens: ledger 345 plus 5, derived values, carry, walk, skill ratings, caps. Ten Core sheets: competency costs total 10 and CDR matches.
- Boundary: ages under 18 have no trade band; 30 to 49 none; 50 and over reverse direction.

### WP3

- Skill-mark expected gains, the 10 to 100 mark propagation table and attribute pacing months recomputed; all match.
- Training hours for complexities 1 to 7 match the doubling formula and the MC-03 and Competencies tables; CDR and slot charts recomputed.
- 550 catalogue entries: 184 with prerequisites, no missing ID, no cycle, no prerequisite from a later-era group. 549 individual assessment rows plus the G-100 supporting record; 25 families.
- Language ratings, training hours (920 per modality, 3,680 for four), assessment outcomes, G-099 second application and CCDD-22 routes each have inputs, rule and outcome.

### WP4

- Band boundaries: exactly 50, 75 and 100 percent stay in the lower band; capacity examples for STR 30, 50 and 80 and the 1,058 oz boundary recomputed.
- All 352 occupations, ordinary and well-supported totals (mass in ounces and kilograms, price range) recomputed from catalogue items; 704 totals match. EQ-146 was unpriced at that check; D-P2-01 priced it later (see Author decisions).
- Seven era pregen kit masses recomputed from the heaviest catalogue model.

### WP5

- Opposed attack probability table (9 pairs), D20 harm means and ranges, and area-effect expected loss table (16 values) recomputed by enumeration; all match.
- Stress expected values at WIL target 50, band thresholds at resilience 50 and the F14A worked rows recomputed; all match. Initiative conversion bands and fall bands checked at boundaries.
- Weapon class profiles, range bands, load costs against capacities, and Press and Suppress tags are consistent. Range and cover modifiers are outside the -30 cap, which lists only injury, stress and condition penalties.
- GM desk reference examples (elapsed time, finances) recomputed; no conflicting encounter values.

### WP6

- All 198 household affordability and poor-year rows and 39 converted food price rows recomputed; 3 rows are unresolved or not applicable with stated reasons.
- F18C validation cases, lifestyle and financing examples, transaction fixtures and the cross-era paper reconciliation example recomputed; all match.
- Zero, exact and insufficient funds, stock limits, held barter, unavailable stock and financing each end in a defined money, stock and ownership state.

### WP7

- All 50 proposed Core recipes checked: inputs, tools, output definitions, lead competencies and failure handling resolve. CR-BP-045 stays blocked from inventory as recorded.
- Workmanship distribution at target 60 for levels 1 to 5 recomputed; all rows total 100.
- Facility hours, 6.3b elapsed days, repair and restoration examples, maintenance backlog sequences, material budget table, capacity worked checks and rent table recomputed.
- Partial days (7.03125), missing materials, unqualified lead, unusable property and storage reservation have defined outcomes (D8, D9, D10).

### WP8

- Ration conversions, livestock annual water, reference farm scenarios, poor-year, store and deprivation day counts, the fourteen household cases, indivisible-share carry and labor-budget figures recomputed; consistent within stated rounding.
- Packaged ration energy figures, animal stamina and load, foot travel day table, fractional exertion lookup, planning example and example journey times recomputed.
- Zero supplies, competing claims, seller stock, horse water (36 quarts), load-band change while travelling, epidemic clock completion and disease intervals have defined outcomes.

### WP9

- Standing bands cover every integer from -10 to +10; project targets 4/6/8/12 and the untiered 5-step case are defined; command limit and helper figures recomputed; era eligibility counts match the twelve indicators and four essentials.
- Missed clue, barrier, intrusion, operation, social approach, legal consequence, faction project and world turn walked through; each clock and project now has one advance per cause and a defined end.

### WP10

- Twelve NPC archetypes: attribute totals, derived values and tier targets recomputed; eleven D20 tables cover 1 to 20; GM-17 bands and joint probability recomputed.
- Presets, optional modules, layer precedence, incompatible pairs, mid-campaign change and Resolve empty, full and refresh states walked through.

### WP11

- One walkthrough per era and one era transition recorded in Phase 2 Walkthroughs.md; earlier scenario findings PP-003, PP-004, PP-010 and PP-011 regression-checked against Human Playtest.

### Author decisions (2026-12-13, commit 97e26c7fe832721d38894dbd3fb7cac6e7126dca)

- D-P2-01: (6000, 18000) cents for 96 oz scaled to 60 oz = 3750 to 11250, rounded to 4000 to 12000; midpoint 8000. O-080 totals 16500–49000 and 24500–72000 plus the kit give $205–$610 and $285–$840. Shared product and listing counts 2,060 and 2,146.
- D-P2-03: 15 quick-reference journey rows recomputed as distance / speed.
- D-P2-06: no automatic-infection wording remains; D-08 contagion reads Standard (0).
- D-P2-09: 346 fixed profiles carry the fixed label; six status-only profiles choose once. The existing documented, GM-approved listed alternative skill is kept.
- D-P2-11: every vehicle in the F12B Hull table has a cargo row; EQ-117 trailer added.
- Delegated choices: highway 90 km/h; farm tractor 20/10 km/h; off-road 5 km/h; cargo figures; default treatment once per illness; one exposure per continuous condition.

## Carried to later phases

- Phase 3: the supplementary creation worksheet named in Character Creation 7.1.16 is not yet produced.
- Non-mechanical: History, Worldbuilding and some rules files keep relative links to source-repository documents that were not migrated (mostly History provenance links). They do not supply rules; not changed in Phase 2.

## Independent verification • 2026-12-14 • Codex

Tested main at `6a29c475f6e94291e77aade6d31eb000d41bc296` including the dispositions after 97e26c7. This section supersedes the earlier all-pass recommendation. **Recommend holding Phase 2 open.** No rule changes, authority changes, phase closure or advancement.

I compared the matrix and scenario record with the current owners and the Phase 2 changes, then varied inputs at the boundaries below. Tests use paper records and fictional outcomes. I reused the Execution Record for unaffected exhaustive kit, encounter-table, recipe, NPC and affordability checks. Independent tests below check the dependencies and changed examples. A pass applies to the stated criterion, with existing approval status preserved. Numerical balance, human trials, layout and source-history cleanup are outside this decision.

### Work packages and individual dispositions

In each row the three-digit numbers are P2 finding suffixes. Every listed resolution passes unless marked **reopen**. A proposed procedure can pass for executability without adoption. Apply across Core, Signal Lost and Dead Zone unless the row specifies an era or optional setting.

| WP | Result | Independent evidence and finding dispositions |
|---|---|---|
| 1 Resolution | Pass | 001 R01/R02 and the pressure handoff now route capacity, extended work and stress to present owners. 002 R03 and Combat penalty order agree. At skill 60, raw −40 and difficulty −10 yield 20 in Standard, 10 in Advanced. Raw −60 stops before the cap. Enumerated D100 at targets 1–99 and the six R06 contests using category then signed margin. At 50 vs 50 each wins 3,725 of 10,000, with 50 successful ties and 2,500 double failures. Base 68 with temporary +3 gives 71 and skill foundation 34. |
| 2 Creation | Exception • 032 | 003 F07 and Pregenerated Characters step 1 agree on distinct history-relevant 10/5/5 and secondary-only excess. 004 Callum’s G-027 now matches Search (PER). Point spending 210+135, array sum 345 and three complementary pairs +45 all reach 350 with one primary award. Checked 352 five-point rows and 346 fixed sequences in profile order. At 15+3 an age debit fails protection. Transition retains the original allocation. See WP11 for the alternative conflict. |
| 3 Advancement | Pass | 005 F09 roster and 006 MC-07 now route to the actual level and F10 adaptation rules. Joined 550 unique IDs to 550 resource and 550 assessment entries. 549 use numbered families and G-100 has its own record. No dangling ID or cycle. 181 rows name prerequisite IDs, two language gates and DZ-G-021’s practice note explain why a nonempty-field count is different. Recomputed all 35 complexity/level rows including cumulative active days rounded up at 16 effective hours/day. Complexity 7 V uses 2,880 hours, 11,200 incremental CDR, 21,700 total. On failure retain credited time and require corrective practice. On approval post once and release the slot. A second G-099 application cannot repeat CDR for a level. |
| 4 Load | Pass | 007 floor(50 × 1.10231 × 16 × 1.15) = 1,014 oz. 961/1,014 = 94.77%. 008 at 2,028 oz the movement restriction applies, at 2,029 unaided movement stops. Exactly 50/75/100% remain in the lower bands. Dropping stock recomputes immediately. 009 record unknown mass once under F17A before classification. 033 cargo and trailer tests below. O-080 checked independently. |
| 5 Encounters | Pass | 010 F12B and R03 give 65 from 55 and one proposed +10, capped at 99 from 95. F11 Initiative 49 gives −1 and 50 gives 0. A held response consumes its declared action, with no extra turn. Carried forward the abstract encounter tables and Phase 1 cost precedence. F13 D20 face 12 at High gives 5, severe before HP clamp. F14 moderate pressure on ordinary success adds 5, eligible quiet hour removes 5. Distinguish HP recovery from penalty release as in WP11. |
| 6 Economy | Pass | 011 GM-10 and F18C use 0.75/1/1.25/1.5/2 and no ordinary purchase when unavailable. 012 financing, category limit, merchant rate and property references reach F18B, F18C and F22G respectively. Shortage 649 cents becomes 974 half-up. Exactly 974 settles one available unit to zero, 973 cannot settle that cash offer. Without R permission or stock no transfer. Means excludes financing defaults. Held barter requires explicit agreement and one delivery entry. |
| 7 Production | Pass | 013 GM ladder 4/8/12–20 matches F22D scale selection. 014 F22G residence 991→644 falls 35.0%, barn 4,791→4,271 falls 10.85%. 015 hut 225 ÷ 32 = 7.03125 days and 10% = 22.5 hours. At T60 level III, rolls 6/7/39/40/51/52/60/61 give Exceptional/Superior/Superior/Standard/Standard/Basic/Basic/failure. A held input cannot be spent. Losing required supervision pauses the stage with prior issues retained. |
| 8 Agriculture, travel and illness | Exception • 018 and 028 | 016 F19B distance checks below. 017 wagon placeholder restores seven cells and team requirements. **018 reopen** D-04 conflict below. 019 default removes one once, 020 D-08 uses one Standard infection check, superseding the earlier automatic wording. 021 Agriculture §17 now handles seller stock and disputed claims. With 35 paid and 2 maintenance days only 2.78 remain from 39.78. Four ceilings total 159.12 within 159.6, with no extra quarterly allowance. Declare activities before the quarter, no late planting credit. Four horse-days need 144 quarts at reference conditions, less actual local supply drawn when computing carried demand. Half supply counts as supplied in Standard. |
| 9 Campaign | Pass | 022 F15 routes to existing procedures. 023 proposed Noticed and return to Quiet plus one preparation step allow the scene to progress without inventing a modifier. A missed clue can use the alternative route. 024 and 035 F16 legal step 5 uses 4 only for an escalated minor case, 6 serious, 8 grave. At target minus one a recorded milestone reaches judgment once on evidence and hearing results. Withdrawal ends it without judgment. 025 use local comparable pay then F22G by level, e.g. DZ III = 5 BVU/day before applicable terms. 026 distribute once and withhold disputed assets. 027 clamp 6+1 to 6 and 0−1 to 0. A→B→A blocks the repeat pending recorded disposition. |
| 10 Modules and GM | Exception • 028 | **028 reopen** F28.9 versus F19B worked example below. 029 Resolve B correctly reaches §5. 034 named clocks and four omitted controls now have fallbacks. Tested dependencies below. GM can retain one NPC record per actor and schedule events without a new turn economy. |
| 11 Walkthroughs | Exception • 032 and new 036 | 030 GM-14 checklist includes Quick Start, Casual, Standard, Advanced, Simulation and Custom. 031 F18A records a player proposal within band after GM agreement. **032 reopen** fixed schedules pass, but the alternative exception conflicts. **036** severe injury state is lost at handoff. See replay below. |

### Decisions and accepted implementation choices

| D-P2 | Independent check | Disposition |
|---|---|---|
| 01 | EQ-146 uses the accepted range, midpoint 8,000 cents and 60 oz. O-080 ordinary lines before bundle sum to 198 oz and $165–490, supported 232 oz and $245–720. After one bundle the totals are 258 oz and $205–610, 292 oz and $285–840. DZ 52 + 5.62 = 57.62 BVU. Compared all 2,146 shared seller listings across 2,060 IDs by access, overlay code and reference stock. No mismatches. | Verified. No additional DZ listing implied. |
| 02 | Engaged modifier applied once. 95 + 10 stops at 99. | Verified, Proposed. |
| 03 | Recomputed all 15 distance/time rows. For 180 km the motor sequence is 2, 3, 6 and 18 hours. Bad conditions move each of the first three one place only. Tractor 40 km at 20/10 takes 2/4 hours. Suitable off-road difficult travel 10 km at 5 takes 2. | Verified, provisional choices retained. The separate burden example concerns 08. |
| 04 | Disease §5 permits one daily attempt, failed days continue even with earlier progress. After success the first new progress ends it or both remaining days run. Catalogue line 58 also orders an immediate stop. | Incomplete across references, P2-018. |
| 05 | Default from two remaining gives one, repeat success gives no second reduction. From one reaches zero and stops. D-03 instead halves remaining harm. D-09 timely success prevents onset and post-onset uses default. | Verified. |
| 06 | D-08 at CON 50 on an unmodified 50 avoids infection. Continuous exposure does not reroll. A separate later exposure at 51 infects. No new check while incubating or ill. | Verified, provisional parameters. |
| 07 | Legal, wage, split and blocked event traces in WP9. Disputed stock cannot be spent on either side. Scheduled work needs actual prerequisites even at clock completion. | Verified, Proposed. |
| 08 | Read all 27 F28.9 rows against preset and owner limits. The off rule is explicit but one Standard travel example produces the opposite result. | Incomplete across references, P2-028. |
| 09 | Checked 145/86/121 profiles by era. B-2 Medicine 25 plus secondary 10 caps at 30, with only the excess 5 redirected. O-315 uses five approved choices at 30/25/20/15/10. O-001 listed Surveillance can replace a slot at unchanged points. Unlisted relevant Communications is accepted by F07 but outside the recorded exception. | Fixed weights verified, substitution boundary incomplete, P2-032. |
| 10 | A $3,800 proposal is within Skilled $3,000–4,500. Record after approval. $4,501 fails that band. No automatic later-era salary. | Verified. |
| 11 | Pickup with three people accepts 23,999 and 24,000 oz of cargo, refuses 24,001. Trailer independently accepts 16,000 oz, no people. Moving a lot changes location once. Unknown mass must be recorded first. A GM exception records vehicle, revised figure and reason. With F17A off use feasibility only. | Verified, passenger and cargo figures provisional. |

**Module interactions.** Quick Start and Casual keep compact records. Standard uses the core floor. Advanced and Simulation may track exact load. Custom retains the prerequisites of its choices. With Push and circumstance off, keep the original result. A failed noncritical check alone can enter the Push route subject to R02. Gentle death and No death require preagreement and cannot combine. Without disuse review, optional lingering injury or persistent psychological detail, retain ordinary development, F13 and stress. Disabling ready, minor groups and clashes returns ordinary turns and individual NPCs. Without the standing modifier or rank table, use context and GM assignment. Helpers off leaves ordinary NPCs and R02. Without optional mounted numbers declare pace, care and capacity. Without granular hazard, exploration or F15C procedures use the ordinary owner checks. Financing defaults off requires terms per offer. Business demand off pays actual trades only.

**Clock cross-check.** With F20A selected, five unchecked weeks and five contested weeks leave both clocks at five. Only one can advance in week eleven. Outbreak first suspends named services until containment and actual operating inputs permit recovery. F23 off substitutes declared milestones for named clocks, including legal step 5. With F20A off use the declared exposure and F13 interval route and F24 scheduled outbreak events, without running a second outbreak clock. No consent means no anomaly module. Collapse is optional and no forced transition follows. Competing same-layer homebrew blocks activation. Resolve off remains off under Forgiving. Under agreed individual Resolve, zero cannot spend, refresh raises zero to two and leaves three at three. Team is mutually exclusive. Suspend future module effects without replaying awards or erasing existing facts.

**Era replays and WP11 exception.** Core Dana starts at 350, Search 55, Initiative 52. Score 14. HP 9→4→9 after five eligible days. Posted purchase and month leave $3,363.01. Two hours at Steady cost 4 and one eligible quiet hour restores to cap. A valid mark with 72 then 13 raises Search to 58. Signal Lost B-2 after the stated secondary has Research 57, Communications 47, Science 52. Assuming permission for restricted stock, $1,500 less $37.50 and $9.74 gives $1,452.76. Absent permission the restricted sale cannot post. The detour exhausts water without shortage on that last day. Roll 40 consumes the Medicine mark without gain. Dead Zone C-1 with secondary choices outside the tested skills has 240.2/970 = 24.76% before purchases, 91 BVU after the stated exchange, and 24,000 movement seconds cost 14 stamina before rest. Four daily draws from six leave two. Survival 52→53. On transition Computing 50 with deficits 15 then 25 yields 35 then 25, two qualifying milestones bring the latter to 35. No new starting assets.

**Failed carry test.** Resume immediately after each stated HP recovery with no extra eligible rest. F13 A-7 keeps Dana at 5/7 and C-1 at 2/7 toward severe clearance. B-2 is still injured at 5 HP before recovery. Full HP alone cannot remove the applicable penalty. Without the injury and rest entries another GM cannot reconstruct clearance from the closing balances. Record the conditional remaining time separately from elapsed travel. This is a walkthrough evidence failure, not a proposed change to F13.

**Progress.** Began with zero reported open. Independently upheld 32 resolutions, reopened three and found one new exception. No remediation or closures in this verification. Four open, net reduction −4. No additional design choice identified. Use the existing [findings register](../Migration%20History/Migration%20Register.md) for targeted correction and retest. The earlier handoff’s automatic D-08 shorthand is historical only. The later decision and both operative entries agree. No human or print test is a closure condition.

## Targeted remediation • 2026-12-13

Corrections `58a9dfe0c2ec4d52f4a2656c55305a09f37a365e`. Started with 4 outstanding; resolved 4; none new or reopened; 0 outstanding. Only the four corrections and their immediate dependencies were checked: the D-04 catalogue and procedure; F19B, the F28.9 row and preset rows; F07 and Occupations substitution text; F13 A-7 against all three walkthroughs. Character sheets already record severity, penalty and minimum rest; elapsed eligible days go in the condition record, with no layout change. Other evidence is reused.

## P2-036 final correction • 2026-12-14

Correction `3b27e2eb4e5619cf302999aa2d53c99433622b62`. Dana Endurance 25 + 0 + 10 = 35, injured 15; B-2 Endurance 25 + 10 + 15 = 50, injured 30; C-1 Athletics 27 + 5 + 0 = 32, injured 12 (half governing Base + primary occupation + personal general). Each returns to 35, 50 and 32 when the injury clears. Recalculated from the pregenerated sheets. Full HP before time, time before full HP, both met, interrupted and resumed cases rechecked in the walkthrough table. Only four walkthrough lines changed; statistics, advancement, competencies, inventory, finances and resources are untouched.

## Phase 2 entry evidence

Historical scope and exclusions from the retired Phase 2 brief at `1bed9798e5c032b48da767cfe17d8a480181065c`. Later dispositions control.

## Phase 1 closure

- Status: closed under the author's conditional authorization of 2026-12-13.
- Closure commit: `08016bd9448e814f6d7bcb5135a8fc57899a8203`. The original brief followed closure.
- Evidence: [Migration Register](../Migration%20History/Migration%20Register.md), "Phase 1 formal closure" and the "Phase 1" sections before it.

## Source hierarchy and precedence

1. Explicit owner rulings and the AGENTS.md directives.
2. This vault on `main`: one authoritative file per subject.
3. Among approved provisions, the later explicitly approved specification controls a conflicting earlier one.
4. Approved material controls Proposed material. Proposed material never overrides or is promoted by use.
5. The source repository `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89` is provenance. Do not read it without new owner authorization. Earlier read permissions were specific to their assignments.

Established determinations:

| Matter | Ruling |
|---|---|
| Suppress load cost | F12A (6 loads) supersedes F12's six-load non-adoption; automatic free attack stays not adopted |
| Standard-mode ammunition | The vault carries F12A's one abstract use per firing encounter. F12's Press paragraph also lets the GM require an extra use; it was not transferred, and the later F12A governs |
| Low CDR | Does not by itself block a training project (PP-007 clarification) |
| Condition Rating | Retired (N-011) |
| G-063 prerequisite | CCDD-22 adopted |
| Occupational attributes | Primary occupation only |

## Authoritative documents

| Subject | Location |
|---|---|
| Dice, attributes, skills | [Resolution](../../Rules%20and%20Mechanics/Resolution.md), [Attributes](../../Rules%20and%20Mechanics/Attributes.md), [Skills](../../Rules%20and%20Mechanics/Skills.md), [Game Foundations](../../Rules%20and%20Mechanics/Game%20Foundations.md) |
| Character creation | [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md), [Occupations](../../Rules%20and%20Mechanics/Occupations.md), [Occupational Attribute Development](../../Rules%20and%20Mechanics/Occupational%20Attribute%20Development.md) |
| Competencies and advancement | [Competencies](../../Rules%20and%20Mechanics/Competencies.md), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md), [Competency Assessment Approval](../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md) |
| Encounters | [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md), [Combat](../../Rules%20and%20Mechanics/Combat.md), [Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Psychology](../../Rules%20and%20Mechanics/Psychology.md) |
| Equipment and economy | [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md), [Core Inventory](../../Inventory/Core%20Inventory.md), [Signal Lost Inventory](../../Inventory/Signal%20Lost%20Inventory.md), [Dead Zone Inventory](../../Inventory/Dead%20Zone%20Inventory.md), [Economics and Trade](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md) |
| Production and survival | [Crafting](../../Rules%20and%20Mechanics/Crafting.md), [Construction](../../Rules%20and%20Mechanics/Construction.md), [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Agriculture](../../Rules%20and%20Mechanics/Agriculture.md), [Survival](../../Rules%20and%20Mechanics/Survival.md), [Disease](../../Rules%20and%20Mechanics/Disease.md), [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) |
| Campaign layers | [Social Interaction](../../Rules%20and%20Mechanics/Social%20Interaction.md), [Investigation](../../Rules%20and%20Mechanics/Investigation.md), [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md), [World Simulation](../../Rules%20and%20Mechanics/World%20Simulation.md), [Optional Rules](../../Rules%20and%20Mechanics/Optional%20Rules.md) |
| Game master | [Game Master Rules](../../Game%20Master/Game%20Master%20Rules.md), [Campaign Management](../../Game%20Master/Campaign%20Management.md), [Human Playtest](../../Game%20Master/Human%20Playtest.md) |
| Sheets and pregens | [Character Sheets](../../Characters/Character%20Sheets.md), [Pregenerated Characters](../../Characters/Pregenerated%20Characters.md), `Characters/Printable/` |

## Classifications

- Approved and Proposed labels are stated beside the rule. Keep them.
- Proposed, accepted by the author as mechanically complete: 347 occupational practice links, 65 adaptation examples, playtest scene A2.2, 17 assessment family reassignments, and the barrier, intrusion and operation procedures in Investigation.
- Proposed or provisional by author decision: Resolve values, disease profile parameters, the 0 to 6 world indicator scale, general skill example difficulties.
- Approved rules may still say playtest required. That is not a missing specification.

## Verification to reuse

Do not repeat these without a material change or specific contradictory evidence. Details are in the Migration Register.

| Verified | Result |
|---|---|
| Competency records | 550 assessment records and 550 resource rows; 25 shared evidence families accepted |
| Occupations | 352 profiles match the source; 1,370 grants have practice links; 352 have adaptation examples |
| Grant arithmetic | Grants resolve to catalogue IDs; prerequisite levels and CDR totals checked (2026-12-12 entry) |
| DESIGN-NOTES | Clause comparison and method accepted |
| F12A and F12B | 24 firearm entries match; F12B differences reconciled; balance figures reproduced |

## Phase 2: dependencies and areas to validate

At entry the full validation was still pending. These are the known places to start; they are not Phase 1 findings.

- Attribute Base and Modifier feed skill bases, load capacity and derived values.
- Competency level, complexity, prerequisites, training hours, CDR and resources must agree across Competencies, Advancement and Training, and Occupations.
- Combat depends on Time and Actions, Resolution, Injuries and Recovery, and the F12A, F12B and F12C sections. Check ammunition, reload, conditions and area effects together.
- Load bands depend on item masses in the three inventories. Kit items without a catalogue row are listed in Inventory Rules.
- Crafting and Construction use non-transferable holds for unresolved packages; held barter needs an explicit agreed exchange. Confirm that play proceeds without them.
- "Open acceptance gates" listed in Construction, Optional Rules (including F27 precedence and F28 verification) and World Simulation.
- Era differences across Core, Signal Lost and Dead Zone, including transitional characters.

## Do not reopen without contradictory evidence

- Author decisions D1 to D13 and Q1 (Register, "Phase 1 remediation under author decisions").
- PP-029 permanent exclusions, and the targeted-remediation and AR-17 author dispositions.
- Excluded operational weapon, security and intrusion detail stays excluded. Use abstract game mechanics only.
- Five-page character sheet layout is frozen.
- Publication manuscripts, Quick Start, artwork, software and website work are suspended.
- Human playtesting and print testing belong to the owner and are not gates.

## Unresolved items

- No Phase 1 finding is open.
- Not findings, not re-audited: 2026-12-12 notes on further history and setting editorial comparison (overlapping GE03 accounts, name screening, corporate family continuity). See the note in the closure section.
- File banners such as "migration draft" or "reconciliation remains pending" date from migration; they do not change approval status.

## Phase 2 final verification evidence

**Phase 2 closed 2026-12-14** by owner authorization ("Close and go to 3"), on verified baseline `3692f83c090a16e56a7711fce7bf585e3002f880`. All 36 findings resolved; provisional and Proposed classifications are unchanged. The owner authorized Phase 3, character sheet reconciliation, in the same instruction. Phases 4 and 5 are not authorized. This handoff is kept as history.

- Baseline: `610bedd0e4ea2c28ea7cf1d838fe2cf4007fac08`
- Decision remediation: `97e26c7fe832721d38894dbd3fb7cac6e7126dca`
- Earlier Phase 2 work: commits `387f5e1` to `610bedd` (`git log --grep "Phase 2"`)

## Author decisions: final disposition

| ID | Question | Disposition | Affects |
|---|---|---|---|
| D-P2-01 | EQ-146 dollar price | Implemented: $40–$120, reference 8000 cents, Core and Signal Lost; DZ 5.62 BVU unchanged; O-080 totals updated | Inventory Rules; inventories; Character Creation |
| D-P2-02 | Attack on a vehicle at engaged range | Retained: +10, still Proposed. Consistent with R03: one difficulty step applied once, target clamped 1–99 | Combat F12B section 4 (no change) |
| D-P2-03 | Travel speeds | Implemented: F19B controls; highway 90, ordinary road 60, damaged 30, open rough 10 km/h; older mph tables removed or converted | Travel and Environment |
| D-P2-04 | Wound infection | Accepted and completed: one check a day until success, then two intervals; no natural end while untreated | Disease section 5 |
| D-P2-05 | Default illness treatment | Accepted: removes one interval once per illness; specific treatments take precedence; no negative count | Disease section 5 |
| D-P2-06 | Skin infestation in crowded quarters | Implemented: automatic infection removed; Standard (0) CON infection check | Disease catalogue and section 5 |
| D-P2-07 | Campaign procedures | Reviewed and retained as Proposed; legal clock (P2-035), wage fallback, splits/mergers and blocked events completed | Investigation; Social Interaction; Factions and Followers; World Simulation |
| D-P2-08 | Optional module fallbacks | Accepted; table reviewed and completed (P2-034) | Optional Rules F28.9 |
| D-P2-09 | Starting skill points | Implemented: primary allocation fixed; 346 profiles reworded | Occupations; Character Creation; Pregenerated Characters; Human Playtest |
| D-P2-10 | Income | Implemented: player proposes, GM approves within the band, amount recorded | Economics and Trade |
| D-P2-11 | Vehicle cargo | Implemented: abstract capacity by category, recorded GM exceptions, inventory accounting | Travel and Environment; Combat |

## Findings

36 findings: 33 original, P2-034 and P2-035 from decision remediation, and P2-036 from independent verification, which also reopened P2-018, P2-028 and P2-032. All are now resolved. The table's wording for those four is updated by the resolution section of the register. Full deficiency and evidence text is in the Migration Register. Where an original correction was interim wording, the decision above now governs.

| ID | WP | Verified resolution |
|---|---|---|
| P2-001 | 1 | Point to the owning files; no pending pointer remains |
| P2-002 | 1 | Cross-reference the cap from R03 |
| P2-003 | 2 | State it in the controlling creation rule |
| P2-004 | 2 | Match the catalogue; totals unchanged |
| P2-005 | 3 | State the completed, checked position; keep classifications |
| P2-006 | 3 | Remove the stale pending statement |
| P2-007 | 4 | 63 lb 6 oz, 94.8 percent |
| P2-008 | 4 | Cite C prime |
| P2-009 | 4 | State how mass is recorded, following the EQ-118 handling; labelled Proposed |
| P2-010 | 5 | Engaged uses the near value (+10), labelled Proposed |
| P2-011 | 6 | GM sheet shows the F18C states; old ranges marked superseded |
| P2-012 | 6 | Point to the in-file sections |
| P2-013 | 7 | Show ladder crews 4, 8 and 12 to 20 |
| P2-014 | 7 | State 35 percent for a residence and about 11 percent for the barn |
| P2-015 | 7 | 22.5 |
| P2-016 | 8 | F19B governs where it gives a speed, as F19D and the later approval state; older table kept for other modes |
| P2-017 | 8 | Add the cell |
| P2-018 | 8 | Catalogue treatment cell conformed; section 5 states that success never stops the illness at once and later checks change nothing |
| P2-019 | 8 | Proposed default: shorten by 1 interval |
| P2-020 | 8 | Superseded by D-P2-06: D-08 uses a Standard (0) infection check |
| P2-021 | 8 | Point to section 17 |
| P2-022 | 9 | Remove the stale references |
| P2-023 | 9 | Proposed clarification: Noticed definition, return to Quiet, one difficulty step |
| P2-024 | 9 | Proposed legal clock procedure |
| P2-025 | 9 | Proposed fallback to a comparable recorded wage |
| P2-026 | 9 | Proposed single-owner procedure |
| P2-027 | 9 | Proposed clamp and once-per-instant rule |
| P2-028 | 10 | F19B states when burden is in use; same-route comparison added; long example labelled burden-in-use; F28.9 row and GM quick line agree |
| P2-029 | 10 | Correct the reference |
| P2-030 | 11 | List all six |
| P2-031 | 11 | Proposed: player proposes, GM agrees, recorded |
| P2-032 | 11 | F07 rule and acceptance test conformed; Occupations overview and variation rule say one listed substitution |
| P2-033 | 4 | Proposed: GM declares and records capacity |
| P2-034 | 10 | Fallbacks completed and four rows added under D-P2-08 |
| P2-035 | 9 | Sizes 4/6/8 as in the step 5 row; judgment rests on recorded evidence and hearing results |
| P2-036 | 11 | All three walkthroughs keep severity, penalty, eligible days and HP; next-check rows and resume cases added |

## Files changed by the decision remediation (`97e26c7`)

- Characters/Pregenerated Characters.md
- Game Master/Human Playtest.md
- Inventory/Core Inventory.md
- Inventory/Signal Lost Inventory.md
- Rules and Mechanics/Character Creation.md
- Rules and Mechanics/Combat.md
- Rules and Mechanics/Disease.md
- Rules and Mechanics/Economics and Trade.md
- Rules and Mechanics/Factions and Followers.md
- Rules and Mechanics/Inventory Rules.md
- Rules and Mechanics/Investigation.md
- Rules and Mechanics/Occupations.md
- Rules and Mechanics/Optional Rules.md
- Rules and Mechanics/Social Interaction.md
- Rules and Mechanics/Travel and Environment.md
- Rules and Mechanics/World Simulation.md

The record files (the original verification brief, the matrix, scenario record, execution record and register) are in the commit that follows it.

## P2-036 final calculations

Dana Endurance 25 + 0 + 10 = 35, injured 15; B-2 Endurance 25 + 10 + 15 = 50, injured 30; C-1 Athletics 27 + 5 + 0 = 32, injured 12 (half governing Base + primary occupation + personal general). Each returns to 35, 50 and 32 when the injury clears. Recovery records: Dana 5 eligible days (2 outstanding), B-2 0 (7), C-1 2 (5).

The author confirmed on 2026-12-14 that Standard's declared burden is distinct from detailed F17A encumbrance.

## Author dispositions on delegated choices

These are settled. Verification should test that the text matches them, not reopen them.

| Item | Author disposition (2026-12-13) |
|---|---|
| Delegated implementation judgment calls | Accepted. Existing approval classifications unchanged |
| Alternative occupational skill | Retain the GM-approved substitution of one listed alternative skill. A controlled exception; it does not authorize redistributing fixed occupational allocations |
| Travel values (highway 90, farm tractor 20 and 10, off-road difficult terrain 5 km/h) | Accepted as provisional values |
| Vehicle cargo and passenger figures | Accepted as provisional values |
| Default illness treatment once per illness | Accepted |
| EQ-146 price $40–$120, reference 8000 cents | Accepted subject to consistency with catalogue conventions. Checked 2026-12-13: reference price is the range midpoint and masses agree, as for all 127 shared items with both rows; Signal Lost row present; price table row present. Dead Zone inventory carries only a subset of shared items, so no row was added; 5.62 BVU stays in Inventory Rules |

## Evidence that can be reused

Everything in the Execution Record not touched by these decisions: resolution bands, pregenerated characters, competency graph, kit totals other than O-080, combat tables, economy, recipes, agriculture, survival and NPC tables. Do not repeat the full validation.

## Known limits, not counted as findings

- No human playtest, print test or balance judgment.
- The check scripts were not committed; recompute from the text. Scenario entries are desk readings by the agent that made the corrections.
- Software and publication gates listed in source files are outside a paper rules check.
- Balance questions RF-69 to RF-74 and farming returns remain for publication review.
- Historical links to documents not migrated remain, mostly in History.
- The supplementary creation worksheet in Character Creation 7.1.16 belongs to Phase 3.
