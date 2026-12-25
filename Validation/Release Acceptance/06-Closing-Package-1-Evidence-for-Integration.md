# Closing Package 1 remediation — evidence for integration (read-only)

Prepared 2026-12-25 against Cindrix main `fa08e50` (parent `30147d4`), fresh read of the repository. **Nothing in the repository was edited.** Counts were produced by scripted greps run in this session; they are self-verification evidence, not independent verification. Historical figures are shown only for comparison.

Scope: the four items the coordinator requested: (1) D-1 catalogue counts, (2) competency counts, (3) U01 decision concordance, (4) U11 superseded baseline passages from `7e0d4a4`.

---

## 1. D-1 catalogue counts, rerun on `fa08e50`

Search scope for citations: `Rules and Mechanics`, `Game Master`, `Characters`, `Templates`, `Governance` (the active tree excluding `Archive`, `Development`, `Validation`, `Research`). Row source: `Rules and Mechanics/Inventory Rules.md`.

| Check | Historical | Verified now | Note |
|---|---|---|---|
| Distinct active EQ identifiers cited | 139 | **139** | grep of `EQ-nnn`, deduplicated |
| Distinct EQ archetype rows | 139 | **139** | table lines beginning `| EQ-nnn |` in Inventory Rules: 140 lines, 139 distinct ids |
| Duplicate rows | not stated | **0 duplicate archetype rows.** One id appears twice: **EQ-029** at line 905 (`| EQ-029 | PS-121 |`, a two-column kit-lookup mapping table) and line 1282 (`| EQ-029 | Claw hammer | 1 lb 8 oz | $15–$35 | 28 |`, the archetype reference table). They are two different tables, not a duplicated row | the 140th line |
| Active ids cited without a row | 0 | **0** | `comm` of cited ids against row ids |
| Rows cited nowhere in the active tree | not stated | **0** (every row id is cited in some active file; 55 distinct ids are cited outside Inventory Rules itself) | |
| Active source-game catalogue-key citations | "about 170" | **168 prefix mentions** (DZ 111, SL 43, CO 14); **107 citations of 61 distinct keys** in the record-key forms DZ-LOCAL, DZ-G, DZ-P, SL-G, SL-P, CR-BP, CO-BP | two counting methods; prefix count is the closer match to the historical figure |
| Distinct keys by family | not stated | DZ-LOCAL 27, DZ-G 11, SL-G 10, CR-BP 9, DZ-P 3, CO-BP 1 (total 61) | |
| Files carrying those keys | not stated | **9**, by lines carrying a key (65 lines in all, excluding Catalogue Interfaces): Construction 22, Crafting 15, Agriculture 10, Inventory Rules 8, Survival 4, Property and Facilities 2, Economics and Trade 2, Competency Assessment Approval 1, Advancement and Training 1. The 107 citations are the key occurrences on those lines | |
| Archived source-key resolution | not stated | **61 of 61** keys are present in `Archive/` | string presence; competency keys also resolve to the archived competency records (section 2 below); not a field-by-field comparison |
| Interface statement present | CF-031 | all 9 files carry a Catalogue Interfaces pointer or the "Catalogue interface (CF-031)" banner | |

**Unavailable game-specific data and active mechanical dependency.** I found no citation whose procedure cannot be executed without the source game's data. Each citation is one of: (a) an alternative listed beside a universal competency (Construction lines 263, 342, 346 to 347; Property and Facilities 405 to 406; for example "G-043 or DZ-G-051", "G-071 or … DZ-G-047"); (b) a catalogue record or worked example (Agriculture tables, Crafting recipe examples, Inventory Rules DZ-LOCAL-158 to 160 records); or (c) a catalogue-supplied datum under the CF-031 interface. The citations with the highest dependence risk, which Atlas should read first, are normative bullets or alias instructions that name a source key without a universal alternative: Survival lines 611 to 614 (DZ-LOCAL-042, 083, 073, 140), Economics and Trade lines 349 and 369 (DZ-LOCAL alias instructions), Competency Assessment Approval line 84 (assessment targets listed by SL-G and DZ-P keys). I did not execute those procedures; that is Atlas's and the playtest's job.

Limits: counts exclude `Development`, `Validation`, `Research` and `Archive`. The identifier greps use the patterns shown above.

**Classification input for D-1 as approved (for the repository thread).** Distinguish: generic archetype identity and function (Foundation); inherited game-specific values (weight, harm profile, price point, availability); approved universal mechanical procedures; approved universal numerical relationships; game-specific profile assignments. In the current rows, **price and availability are already profile slots** (the Inventory Rules header reads "Profile availability (slot…)" and "Profile price (slot…)"); weight and harm profile are fixed inherited values (example EQ-032: harm High, 5 lb, "Game-reference estimate, 2026-11-25"). Approved universal relationships that sit near equipment rows (for example the encumbrance bands and the approved calibration of 2026-11-25) are in Inventory Rules sections outside the archetype table and must not be downgraded.

---

## 2. Competency counts

Sources: `Rules and Mechanics/Competencies.md` at `fa08e50`; baseline `7e0d4a4:Rules and Mechanics/Competencies.md` (the byte copy of Blackbox `83ab535`); `Archive/Blackbox Reference/Configuration/Catalogues/Competencies - Era Competency Records.md`.

| Measure | Reported | Verified | How |
|---|---|---|---|
| Historical records (baseline) | 550 | **550** distinct `| G-nnn` / `| P-nnn` / `| DZ-G`, `DZ-P`, `SL-G`, `SL-P` ids at `7e0d4a4` (350 G/P plus 200 DZ/SL) | id extraction from the baseline file |
| Active Foundation records | 350 | **350** distinct ids in the active roster (G 200, P 150) | id extraction |
| Retained in the Blackbox reference configuration | 200 | **200** distinct ids in the archived record file (DZ-G 120, DZ-P 30, SL-G 35, SL-P 15) | id extraction |
| Active ids versus baseline G/P ids | identical | **0 differences** (`comm` of the two id lists is empty) | no active record was lost or added |
| Publication split in the active table | 355 general, 195 occupational, 550 | consistent: general 200 active + 155 archived = 355; occupational 150 active + 45 archived = 195 | arithmetic from the above |

**Result: all three reported counts are correct, and the 550 is the total (350 + 200), not the active count.** No competency is missing or added. **No substantive omission.**

**Documentary finding (not applied).** The active file's prose still says "550" as if all records were active: lines 29, 59, 66, 71 and 82 (table row "Total | 355 | 195 | 550") and line 588 ("These seven tables cover all 550 entries"), and the Advancement and Training and Competency Assessment Approval statements derived from it. The accurate wording is "550 historical records: 350 active Foundation records and 200 retained in the Blackbox reference configuration." Correcting wording changes no record. I read these lines but did not check every count statement in other files.

---

## 3. U01 decision concordance

Register of original approved decisions: `Development/Phase 1 Owner Approval Register.md`, section "U01 — Game Identity and Design Principles" (lines 337 to 360 at `fa08e50`), decisions U01-01 to U01-20. Owning file: `Rules and Mechanics/Game Foundations.md`.

**Documentary basis.** `Development/Phase 1 Source Recovery.md` line 62 states "FP-01–20 are the twenty U01 principles." The Game Foundations table in section 1, "Foundational design principles" (lines 17 to 40), lists FP-01 to FP-20 in the same order and with the same subjects as U01-01 to U01-20. The Substantive Verification Evidence finding F-1 reported zero identifier hits because the file uses the FP namespace, not the U01 namespace. **No FP-nn identifier is used outside Game Foundations and Phase 1 Source Recovery**, so nothing collides.

Primary location column = the FP row (identifier-level, exact topic match). "Supporting locations" are my judgment of where the same decision's detail lives, based on titles and headings; they are not identifier-level evidence.

| U01 decision (register) | Current identifier and primary location | Supporting locations (judgment) |
|---|---|---|
| U01-01 Universal identity | FP-01, Game Foundations §1, line 21 | §2 Foundation boundaries (line 42); "Foundation identity and boundaries" (line 196); F01.01 (line 235) |
| U01-02 Tabletop independence | FP-02, line 22 | F01.03 (line 241) |
| U01-03 D100/D20 | FP-03, line 23 | Resolution.md (R01 to R06) |
| U01-04 Seven attributes | FP-04, line 24 | Attributes.md |
| U01-05 Skill-based development | FP-05, line 25 | Skills.md; Advancement and Training.md |
| U01-06 Class, subclass, specialization, occupation, classless | FP-06, line 26 | F01.04 (line 244); Classes and Specializations.md |
| U01-07 Modular mechanics | FP-07, line 27 | F01.05, F01.06 (lines 247, 250); Optional Rules.md |
| U01-08 Six complexity configurations | FP-08, line 28 | Optional Rules.md presets |
| U01-09 Genre independence | FP-09, line 29 | F01.05 (line 247) |
| U01-10 Player agency | FP-10, line 30 | "Gamemaster and Player Authority" (line 401) |
| U01-11 GM authority | FP-11, line 31 | line 401 |
| U01-12 Persistent worlds | FP-12, line 32 | World Simulation.md |
| U01-13 Accessibility | FP-13, line 33 | F01.08 (line 256) |
| U01-14 Homebrew | FP-14, line 34 | F01.09 (line 259) |
| U01-15 Single authority | FP-15 "Mechanical consistency: one authoritative procedure", line 35 | AGENTS.md authority statements (not read for this table) |
| U01-16 Independent games | FP-16, line 36 | §2 boundaries (line 42) |
| U01-17 Independent worldbuilding | FP-17, line 37 | §2 boundaries |
| U01-18 Configurable realism | FP-18, line 38 | Optional Rules.md |
| U01-19 Version stability | FP-19, line 39 | F01.10 (line 262) |
| U01-20 Controlled development | FP-20, line 40 | §3 Treatment of existing Blackbox material (line 62); §5 acceptance requirements (line 126) |

Check performed: all 20 FP rows exist at lines 21 to 40 with the subjects above.

**Finding (classification wording, not applied).** The FP table's third column is headed "Proposed direction," although the register records U01 as owner approved. This is the same kind of marker ambiguity as decision F-1. Treat it under the F-1 convention (the controlling owner decision, here the Phase 1 register approval of U01, determines status); I do not change it.

Integration suggestion (documentation only): add this table to the Approval Register or the Foundation Integration Guide as the F-1 concordance the Substantive Verification Evidence asked for; keep U01-nn and FP-nn both.

---

## 4. U11 superseded baseline passages (from `7e0d4a4`), recovered verbatim

Baseline: commit `7e0d4a4` ("Duplicate complete Rules and Mechanics directory from Blackbox Protocol", 2026-12-16; source Blackbox-Tabletop `83ab535`). Files: `Rules and Mechanics/Investigation.md` blob `e95ec2bd97ca2aa57b7b61af046e54ba1dbd1b12` (145 lines) and `Rules and Mechanics/Social Interaction.md` blob `70a59536a9674125f84933eed16ea2453e63b95e` (200 lines). Line numbers are the baseline file's.

**Method.** Every baseline line longer than 12 characters was searched in every `.md` file of the current repository (active and archive). Investigation: 26 lines not found verbatim; Social Interaction: 2. Group A below is the set the Substantive Verification Evidence (F-5) names: the three Proposed procedures replaced by the owner-approved security-grade and operation procedures (U11-04, U11-06). The current text confirms the replacement: baseline "Resolving a barrier (Proposed, 2026-12-13; playtest required)" is now "Resolving a barrier (approved; playtest required)" with a security-grade table; "Resolving an intrusion" is now "Alert and system resolution (approved; playtest required)"; "Running an operation (Proposed, optional…)" is now "Running an operation (approved optional; playtest required)". Group B holds the other lines not found verbatim; they are status or wording variants, listed so nothing is lost, but I did not judge each one superseded.

### Group A: superseded Proposed procedures

### A1 Resolving a barrier (Proposed, 2026-12-13)
- Source: commit `7e0d4a4`, file `Rules and Mechanics/Investigation.md` (blob `e95ec2bd97ca2aa57b7b61af046e54ba1dbd1b12`), lines 39-48.
- Replaced in the current text by: `Rules and Mechanics/Investigation.md` lines 179-204 (U11-04 security grades and abstract security checks).
- SHA-256 of the lines joined by LF: `279e6e5188e384560a8a1d9307b7ff833d316b32570e4d10666ad3c9c4a87764`

~~~text
## Resolving a barrier (Proposed, 2026-12-13; playtest required)

The vault does not use the security-grade scale named above; this procedure stands without it.

1. The players state what they want to get past and what success gives them.
2. The GM states what failure will cost (time, noise, a damaged tool, lost trust or a response from people present) before any roll.
3. If the outcome is certain or impossible, say so without rolling.
4. Otherwise roll one D100 check on the relevant existing skill at an R03 difficulty chosen from the fiction, with existing competency modifiers. A barrier that needs sustained work uses an R02 extended task (targets 3, 6 or 10).
5. Guards and witnesses are handled through F16 and F12. Legal consequences are F16A.
6. Essential information always has another route (F15).
~~~

### A2 Resolving an intrusion and alert states (Proposed, 2026-12-13)
- Source: commit `7e0d4a4`, file `Rules and Mechanics/Investigation.md` (blob `e95ec2bd97ca2aa57b7b61af046e54ba1dbd1b12`), lines 71-75.
- Replaced in the current text by: `Rules and Mechanics/Investigation.md` lines 211-232 (U11-04 / Stage 1 alert scope).
- SHA-256 of the lines joined by LF: `dc1bc9d40734c9a91b298647cc144e75cd4a49c3aec7b8b858e633704332bb21`

~~~text
## Resolving an intrusion (Proposed, 2026-12-13; playtest required)

Use the barrier procedure above with the fitting existing skill (Computing, Electronics or Communications). The alert state starts at Quiet. When the fiction gives a plausible detection or response, move it one step, to Noticed and then Locked down. A failed check alone does not move it. While Locked down, that way in is closed until the situation changes; essential information keeps another route. No numerical alert modifier applies.

**Alert states (Proposed 2026-12-13, retained under D-P2-07; playtest required).** Noticed means someone able to respond is aware and checking; the way in stays open, and the next plausible detection moves the state to Locked down. The GM returns the state to Quiet only when the fiction removes the cause, and records why.
~~~

### A3 Running an operation (Proposed, optional, 2026-12-13)
- Source: commit `7e0d4a4`, file `Rules and Mechanics/Investigation.md` (blob `e95ec2bd97ca2aa57b7b61af046e54ba1dbd1b12`), lines 95-102.
- Replaced in the current text by: `Rules and Mechanics/Investigation.md` lines 248-258 (U11-06 optional abstract operation procedure (D4)).
- SHA-256 of the lines joined by LF: `cf66f57faab0b1a0b7bd0322fefc2cc95e64be5683081e9108ba871f76f4e832`

~~~text
## Running an operation (Proposed, optional, 2026-12-13; playtest required)

1. Agree the goal and what happens if the team withdraws.
2. The players state their plan and preparation.
3. The GM lists a few beats (approach, entry, objective, exit), each resolved by one lead check or one barrier or intrusion task.
4. Preparation that really changes circumstances may lower the R03 difficulty of the affected beat by one step (Proposed 2026-12-13, retained under D-P2-07). It does not stack and never guarantees success.
5. A failure adds a complication and leaves another way forward. Alert states follow the intrusion procedure.
6. Afterwards apply F16A, F23 and F24.
~~~

### Group B: other baseline lines with no verbatim match (wording variants; for the integration thread to judge)

Investigation (blob `e95ec2bd…`): lines 3, 18, 27, 29, 56, 58, 83, 93. SHA-256 of the block below: `54eb499b66784f97d90ede625fc885eb1a35174fd75cf9dcfc76bcd8a6869a0e`.

~~~text
L3: Tabletop investigation, entry and intrusion rules for this vault. Operational examples and technical detail are permanently outside the tabletop scope (author decision, 2026-12-13). The procedures below are complete with existing mechanics; steps marked **Proposed** fill the gap left by untransferred detail and require playtest.
L18: **Research application:** F19D §2 uses R02 extended tasks for sustained research while retaining F15's essential clue access and truth/knowledge distinctions.
L27: Fictional tabletop reference. Companion to F15 (investigation and evidence), R02 (extended tasks), R03 (difficulty) and R04 (circumstance D20). **Status: mixed approval. Stage 1 task scope and retention of existing skills and competencies are owner-approved; detailed security grades, intervals, response values and other granular procedures remain proposed, playtest required.** This is the procedure for getting past locks, alarms, guards and walls in the game. It is an abstraction for storytelling. It describes no real lock, alarm or building system, gives no technical method, and implies nothing about real-world security.
L29: It adds no new die, pool or track. It uses D100 checks, the R03 ladder, R02 extended tasks and the optional R04 circumstance die.
L56: Fictional tabletop reference. Companion to F15A (physical security), F15 (investigation), R02 (extended tasks), R03 (difficulty), R04 (circumstance D20) and the Computing, Electronics and Communications skills. **Status: mixed approval. The Stage 1 three-state alert scope and fictional causality are owner-approved; detailed grade values, intervals, numerical alert effects and other granular procedures remain proposed, playtest required.** This is the procedure for getting into, reading, changing or shutting down a computer system, a radio network or an electronic control in the game. It is a storytelling abstraction. It names no real software, vulnerability or technique, contains no instructions, and implies nothing about real-world computer systems.
L58: It adds no die, pool or track beyond one three-step **alert** marker. Everything else is D100 checks, R02 extended tasks, the R03 ladder and the optional R04 die.
L83: Fictional tabletop reference. Companion to F15A (physical security), F15B (technology intrusion), F15 (investigation), F16A (law), F11A (standard actions) and F12 (chases). **Status: optional working procedure, proposed and playtest required; the referenced Stage 1 security scope and alert-state causality are owner-approved.** It strings the pieces of F15A and F15B into one planned operation: getting a person or a team into a protected place, getting something or someone out, and leaving. It is a storytelling structure for a scene or session. It describes no real operation and gives no technique. It adds no die and no new pool beyond the site's **alert** (F15B) and a short preparation list.
L93: **Stage 1 alert clarification:** apply F15B's owner-approved three-state scope and fictional causality. No duplicate escalation for the same event; no automatic detection in the absence of a plausible cause. No new skill or bonus.
~~~

Social Interaction (blob `70a59536a9674125f84933eed16ea2453e63b95e`):

~~~text
L46: Fictional tabletop reference. Companion to F16 (authority and standing), F18 (obligations and fines), F23 (factions), F15 (evidence) and F11 (clock). **Status: six-step fictional legal procedure and era adaptation owner-approved (Block 4, decision 7); granular numeric subproposals not expressly reviewed remain proposed; playtest required.** F16 covers *authority* (who may do or order what). It has no answer to "what happens when a character breaks a rule or is accused of it". This file gives a generic, fictional procedure. It describes no real law, court or statute and gives no legal guidance.
L48: It adds no die or track. Consequences use F16 standing, F23 clocks and F18 obligations. **Marking.** *(P)* marks a new number or judgment call; section 8 lists them.
~~~

Remaining Investigation lines with no verbatim match are inside Group A (41, 43 to 48, 71, 73, 75, 95, 97 to 102). Social Interaction SHA-256 of lines 46 and 48: `00783eb37c2abec03281275fcea24164cf6aee2fb975d75699a18a9d970f716d`.

Provenance statement for the archive entry: relocate intact under `Archive/Superseded Material/`, citing source commit `7e0d4a4`, the blob ids above, the line numbers, and the replacing current locations (`Investigation.md` lines 179 to 204, 211 to 232, 248 to 258 at `fa08e50`); current replacement locations may shift.

---

## 5. Genuine findings from this evidence pass

1. **No substantive omission** in competencies (550 = 350 + 200; the active ids equal the baseline G/P ids).
2. **Stale prose count:** the active Competencies file describes "550" in six places as if all active (documentary).
3. **FP table header** says "Proposed direction" for owner-approved U01 principles (classification wording; F-1 convention applies).
4. **EQ-029 appears in two tables** (kit-lookup and archetype table); not a duplicate row, but Atlas may expect "0 duplicate ids" and see the repeat.
5. **Dependency-risk lines** named in section 1 (Survival 611 to 614; Economics 349 and 369; Competency Assessment Approval 84) are source-key statements without a universal alternative. Not executed; for Atlas.
6. **Not recoverable:** the owner design transcript is not in the repository (per the Substantive Verification Evidence), so no U01 source parity is claimed; the concordance is documentary only.
