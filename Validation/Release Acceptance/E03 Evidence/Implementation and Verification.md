# E03 Part 1 Implementation and Verification

**Evidence record | 2026-12-24 | Status: E03 Part 1 is implemented and self-verified. It awaits Atlas's independent verification and the owner's formal acceptance. It is NOT accepted and NOT closed.**

All checks in this record were made by the implementing agent. **None is independent verification, calibration or human playtesting.** Do not read this record as any of those.

## 1. Authority and scope

| Item | Value |
|---|---|
| Owner directive | 2026-12-24 20:48Z: Wave 1 and implementation of E03 Part 1 (E03-M1), the Universal Ability Framework, authorized in `Stormchyld2/Cindrix-ttrpg-foundation`. Recorded as CF-165 |
| Decisions implemented | E03-D01 to E03-D18 (Option A each) with the six binding clarifications, CF-143 to CF-161, as amended by CF-163 and CF-164 |
| Baseline | `main` at `86c9acd` (Wave 0 formally closed, CF-164). No later commit existed when work began |
| Authorized | E03 Part 1 only: the framework, the ability template, the listed cross-references and registers, evidence |
| Not done, by instruction | E03 Part 2 (talents, traits, advantages, disadvantages); E01; any other E package; any ability, catalogue, number, action exception, Stamina amount, sustained-effect capacity or non-harm resistance procedure; printable cards or sheets; software |
| Records | CF-165, CH-0048, DL-0060, CM-0036, CAN-057 |

## 2. What was delivered

| File | Change |
|---|---|
| [Core Compatibility Check](Core%20Compatibility%20Check.md) | New. Fifteen topics evaluated in full before any rule text; committed alone and first. **Result: no genuine conflict.** |
| [Abilities and Talents](../../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) | New. Part 1 (sections 1 to 16): the framework. Part 2 marked not developed. Open items. Acceptance reference |
| [Ability template](../../../Templates/ABILITY.md) | New. Individual Rule header plus the 25 fields and the Interactions checklist |
| [Optional Rules](../../../Rules%20and%20Mechanics/Optional%20Rules.md#module-configuration-table) | Row E03-ABIL added (Elective, Off, all six presets); row E01-E10 retained for the rest and its two cells corrected |
| [Mechanical Index](../../../Development/MECHANICAL-INDEX.md) | MI-010 corrected to point at MI-036; MI-036 added to both tables |
| [Template Inventory](../../../Templates/TEMPLATE-INVENTORY.md) | Ability template added; Spells and abilities now partially covered; counts reconciled (23 templates, 7 newly completed; 3 partial and 5 outstanding of 24) |
| [Character Creation](../../../Rules%20and%20Mechanics/Character%20Creation.md), [Combat](../../../Rules%20and%20Mechanics/Combat.md) | Pointers only (stage 13 row; two future-module sentences). No rule changed |
| [Integration Guide](../../../Development/Foundation%20Integration%20Guide.md), READMEs | Pointers and list entries |
| [Archive entry](../../../Archive/Superseded%20Material/E03%20Part%201%20Cross-Reference%20Corrections.md) | Ten replaced lines archived verbatim with SHA-256, before replacement text was recorded as active |
| Registers, Roadmap, Plan, E03 package | Records added in the registers commit (section 10) |

**Unchanged by design:** F11 (Time and Actions), Resolution, F13 (Injuries and Recovery), F14 (Psychology) and Attributes have no diff against `86c9acd`. The module continuity rule in Optional Rules is cited, not changed.

## 3. Decisions to implementation

| Decision | Where implemented |
|---|---|
| D01 Scope; no ability, catalogue or number | Rule header and section 1; template header |
| D02 Elective module, off by default | Rule section 2; Optional Rules row E03-ABIL |
| D03 What an ability is; record threshold; labels kept apart | Rule section 3 |
| D04 The 25 fields unchanged; required content inside fields | Rule section 4.1, 4.2; template |
| D05 One sequence; five activation labels; two universal limits | Rule sections 4.3, 5 |
| D06 Existing action budget; exceptions named, none approved | Rule section 6 |
| D07 Cost owners from existing resources; no pool; no Stamina amount | Rule section 7 |
| D08 Lifecycle in existing units | Rule section 8.1 to 8.3 |
| D09 No universal sustained-effect limit | Rule section 8.4 |
| D10 Stacking: eight questions, no blanket rule | Rule section 9 |
| D11 Resistance procedure named; protection and the cap of 3 | Rule section 10 |
| D12 Counteraction | Rule section 11 |
| D13 Five access gates over existing acquisition | Rule section 12 |
| D14 Balance checklist | Rule section 13 |
| D15 Minimal character and GM entries | Rule section 14 |
| D16 Profile validation; presets; module continuity | Rule section 15 |
| D17 One rule file, one template, qualified citations, stale pointers corrected | Files above; archive entry |
| D18 Fifteen-topic check first | Core Compatibility Check, committed before the rule |

## 4. The six binding clarifications

| Clarification | Applied in |
|---|---|
| 1. One governing resolution procedure per activation; no "one roll at most" | Rule section 5 (the superseded wording appears nowhere in the rule) |
| 2. No universal sustained-effect limit; capacity before availability; silence is never unlimited | Rule section 8.4; template field 18 |
| 3. Stacking: existing restrictions first; each ability defines its own; silence grants none; collective review; clamp is not evidence; no new modifier cap | Rule section 9.2; template |
| 4. Resistance checks distinct from harm protection; cap of 3 applies to harm only; owner-approved procedure for non-harm gaps; approved extensions | Rule section 10 |
| 5. Disabling keeps state without benefits; re-enabling restores nothing | Rule section 15; module row |
| 6. Complete fifteen-topic check before any rule | Core Compatibility Check; git order |

## 5. Acceptance criteria AC01 to AC31 (desk verification)

Each result is the implementing agent's desk verification by a scripted text check and a reading. "Pass" means the required content is present in the stated place and nothing contradicts it. It does not mean the criterion has been playtested.

| # | Criterion (abridged) | Result | Where |
|---|---|---|---|
| AC01 | 25 fields unchanged; inapplicable fields can be marked | Pass | Rule 4.1; template; 25 numbered fields in order, none added |
| AC02 | Five types are labels that combine and add no action, die or resource | Pass | Rule 4.3 |
| AC03 | Development record and table reference carry the same content | Pass | Rule 4.4; complete 25-field illustrative record and matching table reference at 16.1A (correction 1) |
| AC04 | Module off: no ability field, roll, resource track or reference | Pass | Rule 2; Optional Rules E03-ABIL "When off" |
| AC05 | Nonmagical talents-only game plays with the module on | Pass | Rule 16.1 D; 16.4 |
| AC06 | Uncertain use: one governing procedure; routine and impossible need no roll (clarified reading) | Pass | Rule 5 |
| AC07 | Reactive ability uses the one reaction; cannot be used when spent | Pass | Rule 6 |
| AC08 | Triggered effects give no action; no reaction chains; timing stated | Pass | Rule 6 |
| AC09 | Exception names rule overridden, scope, trigger, duration, restrictions, approval; none approved | Pass | Rule 6 |
| AC10 | Cost names owner, boundary, tracking; charged once; no pool | Pass | Rule 7 |
| AC11 | Sustaining record states capacity or compatibility (strengthened by clarification 2) | Pass | Rule 8.4 |
| AC12 | Duration in existing units; start and expiry only when needed | Pass | Rule 8.1 |
| AC13 | Suspended effect keeps original expiry | Pass | Rule 8.3 |
| AC14 | Eight interaction questions answered or marked inapplicable | Pass | Rule 9.1; template checklist |
| AC15 | No blanket stacking rule; existing limits cited | Pass | Rule 9.1, 9.2 |
| AC16 | Each ability names its resistance procedure | Pass | Rule 10.2; template |
| AC17 | Protection counts inside the cap of 3; immunity only under E01-D10 | Pass | Rule 10.4 |
| AC18 | Counteraction: compatibility, methods, stages, outcome; no double-count; no unlimited retry | Pass | Rule 11 |
| AC19 | Five distinct gates; continuing requirement does not erase learning | Pass | Rule 12.1, 12.3 |
| AC20 | Credited once; no ledger, budget or currency | Pass | Rule 12.2 |
| AC21 | Twelve questions are a checklist; combinations and passive abilities reviewed | Pass | Rule 13 |
| AC22 | Minimal record entry; no new sheet page | Pass | Rule 14 |
| AC23 | Missing dependency refused; excluded ability not acquirable | Pass | Rule 15 |
| AC24 | No essential clue removed; no compelled decision or belief | Pass | Rule 5 |
| AC25 | No ability, catalogue or new numerical value | Pass | See section 7, numeric review |
| AC26 | No bare research-topic R-number | Pass | Scripted scan of the rule and template |
| AC27 | One governing procedure; no redundant activation check | Pass | Rule 5 |
| AC28 | No universal sustained-effect limit; capacity before availability; no maintenance engine | Pass | Rule 8.4 |
| AC29 | Stacking defined per ability; silence grants none; collective review; clamp not evidence; no cap | Pass | Rule 9.2 |
| AC30 | Resistance distinct from protection; cap only on harm; approved-procedure path | Pass | Rule 10.1, 10.3 |
| AC31 | Continuity without benefits; no restoration on re-enable; fifteen-topic check complete and first | Pass | Rule 15; Core Compatibility Check; git history (section 6) |

## 6. Order of work, as git shows it

The compatibility check was committed alone (`39db8ec`), before any commit containing the rule, the template or any cross-reference. The remaining commits are listed in section 9.

## 7. Self-verification checks

A scripted check ran against the working tree (64 checks) and again against a fresh clone of `main` after the final commit (section 9). Categories: AC01 to AC31 text presence and structure; the 25 fields numbered one to 25 in the rule and the template; eight interaction questions in the rule and the template; twelve balance dimensions; archive integrity (ten entries; SHA-256 of each original recomputed and matched; each replacement text present in its active file); relative links and anchors in every new and changed file; no diff to F11, Resolution, F13, F14 or Attributes.

**Numeric review (AC25).** Every numeric token in the rule was listed and reviewed. All are labels (Part 1, Part 2, Phase 4, clarification numbers, item numbers, field and section numbers) or numbers that already exist in the rules cited: the cap of 3 and the rating range 0 to 3, the clamp 1 to 99, assistance +10, the −30 cap, and the counts 25 (fields), 12 (dimensions) and 13 (restrictions). No new game value was introduced.

**Link and anchor check.** All relative links resolve. Verbatim blocks in the archive entry are fenced and are not links.

## 8. Judgments to review (reported, not resolved)

These are choices made inside the approved design. None changes an approved rule or number. Atlas or the owner may overrule any of them.

| # | Judgment | Basis |
|---|---|---|
| J1 | The module identifier **E03-ABIL** and the index identifier **MI-036** are new labels, as the module table and index need one each | E03-D02, D17 |
| J2 | The rule requires each record to state which **penalty channel** (condition, or temporary attribute Modifier) an imposed penalty uses. It is stated inside the Effect field | Compatibility check observation O1; clarification 3 (collective assessment) |
| J3 | A record that sustains an effect with no capacity statement, and a non-harm effect with no approved resistance procedure, are written as **not available for play** | Clarifications 2 and 4 ("before becoming available"; "before introducing that effect") |
| J4 | Template Inventory counts were reconciled: 23 templates (7 newly completed); the Roadmap type "Spells and abilities" is now partially covered, so 3 partial and 5 outstanding | Required by adding the template |
| J5 | Ability IDs follow the F27 stable-namespaced-identifier convention; the Foundation supplies none | RD-005 field 1; F27 |
| J6 | The Dazed condition blocks a reactive ability (Dazed: "no reaction"). Mentioned as an example, no rule changed | Compatibility check observation O2 |
| J7 | The E01 link in section 10.4 is a sequencing note: the E01 rule file does not exist, so E01-D10 is cited by decision | BF06; package section 15 item 7 |

## 9. Not verified, and what remains

- **Independent verification by Atlas and formal owner acceptance: outstanding.**
- **Calibration and human playtesting: not performed.** Mandatory before final mechanical acceptance (FEX-40).
- **Paper-play usability** of the ability record and the Interactions checklist (the template flags that Interactions may prove overloaded): not tested.
- Open items inherited by downstream packages (Stamina amounts, sustained-effect capacity, non-harm resistance procedures, stacking definitions, the E01 link, action exceptions) are recorded in the rule and in package section 15. None is resolved.
- E01 follows Part 1's acceptance (CF-163). Nothing of E01, E03 Part 2 or any other E package was started.

## 10. Commits and read-back

| Commit | What it holds |
|---|---|
| `39db8ec` | Fifteen-topic core compatibility check, committed alone and first (20:55Z) |
| `50a144a` | The rule, the template, cross-reference corrections, archive entry, this report (20:57Z) |
| `199a4ba` | Registers (CF-165, CH-0048, DL-0060, CM-0036, CAN-057), Development Register, Roadmap, Plan, E03 package implementation record (20:58Z) |
| The commit that adds this section | Read-back record only |

All were pushed to `main` (`86c9acd..199a4ba` before this section), as the owner directed.

**Fresh-clone read-back.** A new clone of `Stormchyld2/Cindrix-ttrpg-foundation` `main` at `199a4ba705e76d438d978eeeb53d316a4f542114` was made and checked, separately from the working tree:

- The scripted check ran again: **64 of 64 pass** (AC01 to AC31 content checks, 25 fields, eight questions, twelve dimensions, links and anchors, no diff to F11, Resolution, F13, F14 or Attributes).
- All ten archive entries were compared with `86c9acd`: each original is a verbatim line of that revision and its SHA-256 matches the recorded value (10 of 10).
- CF-165, CH-0048, DL-0060, CM-0036 and CAN-057 are each present once in their register.
- The three commits appear in the order above, so the compatibility check precedes every commit that holds rule text.
- Against `86c9acd`, 24 files differ (3 new rule, template and evidence files plus the archive entry, and edits to indexes, registers and pointers). The five owning rule files named above have no diff.

This is the implementing agent's read-back. It is not independent verification.

## 11. Final corrections and accelerated directive (CF-166, owner directive 2026-12-24 22:49Z)

Atlas independently verified E03 Part 1 at `33cbbb5` (framework, six clarifications, 25 fields, five classifications, check sequencing, ten archived originals and hashes: pass) and accepted J1 to J7 subject to four corrections. Disposition:

| # | Correction | Disposition | Where |
|---|---|---|---|
| 1 | AC03: one complete non-normative record with all 25 fields and its table reference | Done. The existing interposing guard (example A) is written out with all 25 fields, inapplicable fields marked, and a matching table reference. No new ability, rule or number | Rule 16.1A |
| 2 | J2: penalty channels | Done. The channel follows the existing owning rules; a condition cannot be relabelled as an attribute Modifier to evade the cap; Resolution R03 modifiers and the preset cap configurations and feasibility rules are preserved. Rule 4.2 Effect row and template field 15 aligned | Rule 9.4, 4.2; template |
| 3 | J3: availability and resistance | Done. Only a non-harm effect that requires resistance and has no adequate approved procedure is unavailable; harmless, cooperative and existing-procedure effects are valid; the sustained-ability capacity and compatibility requirement is retained unchanged. Scenario table, open item 3, module row and template aligned | Rule 10.3, 16.4, open items; Optional Rules row E03-ABIL; template |
| 4 | Source preservation: Mechanical Index baseline paragraph | Done. Archived verbatim with SHA-256 as entry 11 (the archive now holds eleven entries); archive README count updated | Archive entry 11 |

**Compatibility check note.** Observation O1 in the Core Compatibility Check is preserved as written. It is read with correction 2: the finding that the cap and a temporary Modifier are different channels stands, and no condition may be moved between them by renaming.

**Accelerated directive.** The full directive (objective, fourteen operating requirements, reporting requirements, completion standard, five-step workflow, binding clarifications and operating principle) is recorded in [AGENTS.md section 11](../../../AGENTS.md), in the existing file, with one cross-reference added to section 5 reporting. The approval is recorded in CF-166 and the Development Register; no new document was created.

**Reconciliation against the Phase 2 plan.** No genuine conflict. Points checked: separate package authorization (Plan section 9) is preserved by directive requirement 12, and the owner's express restrictions on E01 and E03 Part 2 are such restrictions; consolidation of compatible packages (requirement 13) is subject to the approved dependency sequence, under which E01 still follows E03 Part 1 acceptance (CF-163); targeted checks (requirement 9) match Planning Decision 5; the single decision package per scope (requirement 4) matches the existing package practice.

**Verification.** Scripted checks rerun with new checks for corrections 1 to 4 and AGENTS.md section 11; fresh-clone read-back recorded below. Self-verification only.

### Commits and read-back (CF-166)

Commit `43deade5b41722fe7d6051bbc1e8ff225fb77496` (corrections, AGENTS.md section 11, registers CF-166, CH-0049, DL-0061, CM-0037), pushed to `main` (`33cbbb5..43deade`). The commit that adds this paragraph records the read-back only.

**Fresh-clone read-back at `43deade`:** the scripted check passes **71 of 71** (the earlier 64 plus checks for corrections 1 to 4 and for AGENTS.md section 11: 14 requirements, 5 workflow steps, operating principle, CF-166 in both registers); all **11** archive originals are verbatim lines of `86c9acd` with matching SHA-256; Time and Actions, Resolution, F13, F14, Attributes and Combat have no diff against `33cbbb5`. Self-verification only, not independent verification.

## 12. Acceptance (CF-167)

Atlas independently verified E03 Part 1 (pass; four corrections applied under CF-166). The owner formally accepted E03 Part 1 at commit `70a7391` on 2026-12-24 (22:54Z). No rule text changed after acceptance; this entry and the registers (CF-167, CH-0050, DL-0062, CM-0038) are the only changes.
