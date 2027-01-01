# Issue Register Reconciliation: IS-001 to IS-010 and IS-012 to IS-021

**Closing Package 1, directive section 3.3 | Baseline: Cindrix `main` at `dae6ccf` (2026-12-25) | Status: implementation-side desk evidence, read-only. Nothing here is independently verified or closed. Atlas verifies; Jason accepts closure.**

## 1. Method and limits

Every row below was produced from a fresh clone at `dae6ccf` by comparing the finding in the [Issue Register](../../Development/ISSUE-REGISTER.md), the approved resolution recorded in the Decision Register and the decision packages, the implementing commit, and the current text of the authoritative rule. Counts were recomputed from the clone; where this pass found a different number from the register, both are shown. Blob and checksum checks were done with `git hash-object` and SHA-256 over archived text.

Not available here: the Blackbox-Protocol-Tabletop `83ab535` and Blackbox-Protocol `c7802a9` repositories. Statements in the register that an archived file is byte-identical to those commits cannot be reproduced; where the git blob identifier recorded in the register matches the archive copy in this repository, that is the evidence used.

Disposition vocabulary used below: **Submit to Atlas** (substantive evidence complete, no discrepancy found); **Submit to Atlas after correction** (a documentary discrepancy was found that a small correction would remove; the correction needs the implementation thread and, where noted, Jason's decision); **Open: correction needed** (the issue's own acceptance criterion is not met by the current text). No disposition means closed. Jason's directive keeps IS-006 closed (CF-047, commit `fd4eacc`) and keeps IS-011 as Decision E work, which this file does not cover.

## 2. Summary

| Issue | Subject | Register status | Recommended disposition | Discrepancy found |
|---|---|---|---|---|
| IS-001 | Hazard and animal definitions | Remediated, pending verification | Submit to Atlas | None |
| IS-002 | Equipment identifiers and catalogues | Remediated, pending verification | Submit to Atlas | None (one count note) |
| IS-003 | Character worksheet and sheets | Remediated, pending verification | Submit to Atlas, with scope limit | Sheets pre-date E-series; Phase 4 input |
| IS-004 | Source decision records | Remediated, pending verification | Submit to Atlas | Two named evidence gaps stand; 12 identifiers indexed by family row only |
| IS-005 | Broken links | Remediated, pending verification | Submit to Atlas | 0 file links broken; 2 anchors in an evidence file |
| IS-006 | Blackbox content in active rules | **Closed (CF-047)** | **Closure preserved** | None re-opened |
| IS-007 | Superseded wording in active files | Remediated, pending verification | Submit to Atlas | Coverage limit stands; U11 case found (see U-series F-5) |
| IS-008 | Grid, mount and mass-combat conflicts | Remediated, pending verification | Submit to Atlas | None found; one owner confirmation not located |
| IS-009 | Stage 1 alert ruling | Remediated, pending verification | Submit to Atlas | None |
| IS-010 | Ruleset revision date | Remediated, pending verification | Submit to Atlas after correction | **Date is stale again (C-1)** |
| IS-012 | Mounted combat values versus module table | Open | Submit to Atlas after correction | Preset table row (C-2) |
| IS-013 | "Future supplement" sentence | Open | **Open: correction needed** | Sentence still present (C-3) |
| IS-014 | Two stamina rules | Open | **Open: correction needed** | Rule split not stated (C-4) |
| IS-015 | Threat vocabulary | Open | Submit to Atlas | None |
| IS-016 | Morale versus F12C and F23A | Open | Submit to Atlas | Minor sentence (C-5, optional) |
| IS-017 | Minor NPC "human" definition | Open | Submit to Atlas after correction | F12C wording unchanged (C-6) |
| IS-018 | Helper "full NPC" | Open | **Open: correction needed** | Wording unchanged (C-7) |
| IS-019 | Service networks versus F22F | Open | Submit to Atlas | None |
| IS-020 | Proposed actions unused | Open | Submit to Atlas, then dispose under Decision F | None; standing constraint |
| IS-021 | F22C and F22F labels | Remediated in part | Not ready: Decision C package | FEX-37 and FEX-38 remain |

Every status in column three is the register's current status. All of IS-012 to IS-020 still read "Open" because no package updated the register after its resolving milestone was accepted. That, not a defect in the rules, is the main thing this reconciliation changes.

## 3. IS-001 to IS-010: substantive evidence

### IS-001 Hazard and animal definitions
- **Original finding.** About 62 citations of H-01 to H-22 and animals AN-04, AN-06, AN-11, AN-12 had no definitions; three files linked to a nonexistent Hazards and Animals file.
- **Approved resolution.** Recover the records unaltered from the authorized source and keep them as a configurable reference (CF-024, CF-029).
- **Implementing commit and location.** `aa480f5` (remediation batch 1; recovery), `59c18c0` (disposition). Active: [Hazards and Animals](../../Game%20Master/Hazards%20and%20Animals.md). Unaltered copy: `Archive/Blackbox Reference/Source Recovery/Worldbuilding/Hazards and Animals.md`.
- **Current evidence.** The archive copy's git blob identifier is `540fc759d3aaf56c6e819c1a85fd0f8384ec76a7`, **identical** to the identifier recorded in the register. All 22 H identifiers and all 12 AN identifiers cited anywhere in the active tree have a definition row in the active file (22 of 22, 12 of 12; the register counted 8 cited AN). Zero broken links to the file.
- **Remaining discrepancy.** None.
- **Disposition.** Submit to Atlas. Not independently verified.

### IS-002 Equipment identifiers and inventory catalogues
- **Original finding.** Eleven cited identifiers undefined (EQ-032, 034, 049, 097 to 102, 104, 118); three inventory catalogues absent.
- **Approved resolution.** Restore the eleven rows verbatim; recover the three catalogues into the archive as game-specific reference; approve no price, weight or value.
- **Implementing commit and location.** `aa480f5`. Active rows in [Inventory Rules](../../Rules%20and%20Mechanics/Inventory%20Rules.md); record [Equipment Identifier Resolution](../../Development/EQUIPMENT-IDENTIFIER-RESOLUTION.md); catalogues in `Archive/Blackbox Reference/Source Recovery/Inventory/` (Core, Signal Lost, Dead Zone).
- **Current evidence.** The 11 identifiers each have a row (all 11 present). **139 of 139** distinct identifiers cited by the Rules and Mechanics, Game Master, Characters and Templates files have a row. The three catalogue files exist at the archive path and the active links to them resolve. A wider count of EQ mentions over the whole tree (146) includes seven identifiers that appear only in development registers and archived source (EQ-028, 031, 103, 105, 106, 107, 136); Equipment Identifier Resolution lists them as "not restored (not cited by active files)". Directive Decision D (FEX-39) will re-verify catalogue counts; this row does not.
- **Remaining discrepancy.** None.
- **Disposition.** Submit to Atlas.

### IS-003 Character worksheet and sheets
- **Original finding.** Character Creation Worksheet and Character Sheets did not exist.
- **Approved resolution.** Recover the originals; create genre-neutral Foundation versions from approved mechanics.
- **Implementing commit and location.** `aa480f5`. Active: [Character Creation Worksheet](../../Characters/Character%20Creation%20Worksheet.md) and [Character Sheets](../../Characters/Character%20Sheets.md). Originals: `Archive/Blackbox Reference/Source Recovery/Characters/`.
- **Current evidence.** Archive blobs `a7cd62aadc4c9daf76c8e7e34c613250fa8dbf5c` (worksheet) and `3a799728aaa12e5c78cafc3d2041d2fd29c40443` (sheets) **match** the identifiers recorded in the register. The constants named by the register are present in the rules and in the neutral versions: Standard Array 65/60/55/50/45/40/30 (rules 4 hits, worksheet 1, sheets 1), 345 and 350 totals, floor 15, ceiling 80, starting ceiling 85 (worksheet 1; the sheets do not mention the starting ceiling).
- **Remaining discrepancy.** The acceptance criterion says the documents "reproduce the approved mechanics". They reproduce the U-series constants. They pre-date E01 to E18, and [Universal Character Sheet Architecture](../../Characters/Universal%20Character%20Sheet%20Architecture.md) defers printable templates to after the expansion. So a character sheet covering species, abilities, resources and other E-series records does not yet exist. That is Phase 4 scope (directive Decision B), not an IS-003 defect.
- **Disposition.** Submit to Atlas, scoped to the U01 to U17 mechanics, with the E-series sheet need recorded as Phase 4.

### IS-004 Source decision records
- **Original finding.** About 126 decision identifiers cited, few recorded; Migration Register and F28 Reconciliation Record missing.
- **Approved resolution.** Recover cited records or record an evidence gap per identifier; fabricate nothing (CF-028).
- **Implementing commit and location.** `aa480f5`, `07d10bf` (DR-26B and DR-26C examined). [Source Decision Index](../../Development/SOURCE-DECISION-INDEX.md); records preserved under `Archive/Blackbox Reference/Decision Records/` and `Source Recovery/`.
- **Current evidence.** The active rules, Game Master and Characters files now cite **127** distinct OD, RF, DR and D-P identifiers (the register's 116 pre-dates later citations). 115 appear by identifier in the index. The other 12 (D-P2-03, 04, 06 to 11; D-P3-02, 03; D-P4-02, 03) are covered at **family granularity**: the index has one row each for D-P2, D-P3 and D-P4 pointing to the source table, and each of the 12 identifiers is present in that source record (all 12 confirmed in the archived Phase 2 Execution Record and Migration Register).
- **Remaining discrepancy.** DR-26B and DR-26C remain recorded evidence gaps (no separate decision record; examined under CF-028). That is the register's own recorded disposition. The 12 family-row identifiers are traceable but not individually listed.
- **Disposition.** Submit to Atlas; the owner may accept the two named gaps as documented evidence gaps. Optional editorial improvement: list the 12 identifiers individually in the index.

### IS-005 Broken internal links
- **Original finding.** 23 broken links to 9 targets in 10 files.
- **Approved resolution.** Create or repair targets; no broken file links in the active tree.
- **Implementing commit and location.** `aa480f5`, `59c18c0`; later relocations kept the property.
- **Current evidence.** Recomputed over every `.md` file outside `Archive/`: **4,285** relative links (the register's count was 2,285 at an earlier date); **0** point to a missing file. 14 anchor links did not resolve by heading text; 12 resolve to explicit `<a id>` anchors (`b05-reverse`, `minimum-session-record`, `gm-03-recovery`). Two remain unresolved after that, both inside `Validation/Release Acceptance/IS-006 Evidence/Property and Facilities.md` (a self-link to a heading that evidence copy does not contain).
- **Remaining discrepancy.** The two anchors in the IS-006 evidence file (not in any rule). The register already says anchors were not checked.
- **Disposition.** Submit to Atlas. The two anchors are nonblocking.

### IS-006 Blackbox-specific content in active rules: closure preserved
Closed on the owner's instruction (CF-047, commit `fd4eacc`, 2026-12-23) after Atlas's targeted verification of `ebabb3a`. Nothing here reopens it. The relocation checksums used by IS-007 and the counts below were re-run and agree with the register; this pass did not re-audit IS-006. Cosmetic note only: the IS-006 row's older history still contains "The CF-011 criterion is not claimed met. Self-verified only" immediately before the closure clause. The closure clause is last and governs. Tidying the sentence order is optional.

### IS-007 Superseded wording in active files
- **Original finding.** About 40 superseded passages in 16 files.
- **Approved resolution.** Relocate intact to `Archive/Superseded Material` with provenance (CF-026).
- **Implementing commit and location.** `6b6c1e7`. [Blackbox Superseded Passages](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Superseded%20Material/Blackbox%20Superseded%20Passages.md).
- **Current evidence.** All **13 of 13** entries were re-hashed: the SHA-256 recorded for each entry equals the SHA-256 of the verbatim text block that follows it. Each entry gives its file, line, controlling decision and replacement.
- **Remaining discrepancy.** The register already limits the finding to "the identified passages". This pass found one further case that is outside that set: the Proposed U11 barrier, intrusion and operation procedures were replaced by approved text without a copy in `Archive/Superseded Material/` (recoverable from `7e0d4a4` only; U-series evidence F-5). It does not make IS-007 unmet; it is the register's stated coverage limit.
- **Disposition.** Submit to Atlas; archive the U11 passages as a targeted follow-up.

### IS-008 Mount, grid and mass-combat conflicts with Theater of the Mind
- **Original finding.** Horses-only mounts, grid references and mass combat conflicted with the no-grid rule.
- **Approved resolution.** Remove the horses-only restriction from universal text (CF-024, CF-025); relabel F19D as Regional Map Exploration (Proposed); E11 to E13 own mounts and mass combat.
- **Implementing commit and location.** `6b6c1e7`. Original restriction: `Archive/Blackbox Reference/Configuration/Mount Restriction.md`. E11, E12, E13 are implemented and accepted ([Mounts and Companions](../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md), [Mounted and Vehicle Combat](../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md), [Mass Conflict and Sieges](../../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md)), each stating that it adds no grid, map or token.
- **Current evidence.** A search of Rules and Mechanics and Game Master for hex, square grid, battle map and miniature found only prohibitions or notation-only statements; no mandatory grid use. The horses-only sentence is absent from the universal rules and present in the archive.
- **Remaining discrepancy.** The register says "no grid-dependent mechanic is present" and that a grid or hex as map notation was "flagged for owner confirmation". No owner confirmation of that sentence was located in the files read.
- **Disposition.** Submit to Atlas; ask Jason to confirm the map-notation sentence if Atlas treats it as required.

### IS-009 Stage 1 alert ruling
- **Original finding.** The ruling was shortened relative to its original.
- **Approved resolution.** Restore the complete ruling with provenance.
- **Implementing commit and location.** `aa480f5`. [Investigation](../../Rules%20and%20Mechanics/Investigation.md), section "Stage 1 owner ruling: alert scope".
- **Current evidence.** Baseline lines 68 and 69 of Investigation at `7e0d4a4` are present verbatim in the current file (checked by exact string match). The shortened text remains labelled a summary.
- **Remaining discrepancy.** None. (Byte identity to `83ab535` cannot be reproduced here.)
- **Disposition.** Submit to Atlas.

### IS-010 Ruleset revision date
- **Original finding.** Character Creation 7.1.16 read 2026-12-18 although approved rules changed on 2026-12-20.
- **Approved resolution.** Date equals the last owner-approved mechanical rules change (D-P3-01; IS-010).
- **Implementing commit and location.** `aa480f5`. [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md), "Ruleset version" paragraph (line 466).
- **Current evidence.** The paragraph reads "Current rules revision date: 2026-12-24 ... the E01 species, ancestry and physiology implementation (CF-168)". The date rule has been applied correctly through E01 and updated three times since the original fix.
- **Remaining discrepancy.** **The date is stale.** Accepted mechanical rules changes were implemented on 2026-12-25 after E01 and E10: E12-Ma (`a715bdc`), E12-Mc (`003182d`), E13-M1 (`99335e9`), E17-M2 (`dd1b1c4`) and E18-M2 (`f909469`, 2026-12-25 03:00Z), among others, and the Wave 4 to 6 files carry 2026-12-24 and 2026-12-25 changes. Under the rule the date should be the date of the last owner-approved mechanical change, 2026-12-25. This is the same defect IS-010 originally recorded.
- **Disposition.** Submit to Atlas after correction C-1: set the date to 2026-12-25 and name E18-M2 (CF-268, CF-269) as the last change. Restoring compliance with an approved rule is permitted work under the closing directive. If Closing Package 1 itself changes rules, the date moves again; set it last.

## 4. IS-012 to IS-021: reconciliation

All ten rows below were registered from section 3 of the [E01 to E18 Development Plan](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E01-E18%20Development%20Plan%20and%20Readiness%20Assessment.md) on 2026-12-24 (CF-116, Wave 0). None carries any resolution note in the register, and no evidence file mentions IS-012 to IS-020 by identifier. The "approved resolution" is therefore the package decision the plan names, together with the owner acceptance recorded for it.

### IS-012 Mounted combat values versus module table
- **Original finding.** Travel and Environment F19A section 4 holds approved mounted combat values (−10 to attack at a gallop, +10 to hit a mount), while the module table said mounted combat has no approved procedure.
- **Approved resolution.** E12 decides (plan Decision 15): E12-Ma-D01 to D07, Option A each (CF-245 to CF-251), binding clarifications 23 to 27 (CF-244).
- **Implementing commit and location.** `a715bdc` (Wave 6), corrected `2778784`, accepted `5d7d1ff` (CF-291, baseline `4357b84`). [Mounted and Vehicle Combat](../../Rules%20and%20Mechanics/Mounted%20and%20Vehicle%20Combat.md) lines 38 to 41 restate the F19A values with the same wording and state they are working starting values subject to playtesting. [Optional Rules](../../Rules%20and%20Mechanics/Optional%20Rules.md) module row E12-COMBAT (line 681) lists the module as Elective.
- **Current evidence.** The conflict named in the finding is gone: the module is listed and the F19A values are restated unchanged.
- **Remaining discrepancy.** Optional Rules line 371, the preset coverage table, still reads "Mounted combat; mount profiles beyond F19A: Not used" in all six presets. This is consistent only if "Not used" means "not a preset default". A reader could take it to contradict the Elective module row (C-2).
- **Disposition.** Submit to Atlas after correction C-2 (one clarifying phrase, no number).

### IS-013 "Reserved for the future supplement"
- **Original finding.** F12C says large-scale play is "reserved for the future supplement after the initial twelve planned books".
- **Approved resolution.** E13 replaces that sentence (plan Decision 16; E13-M1-D01).
- **Implementing commit and location.** `99335e9`, accepted `7eacb10` (CF-293). [Mass Conflict and Sieges](../../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) section 3 item 2 records replacement of the sentence "No mass combat system is authorized" and says the F12C text is unchanged.
- **Current evidence.** The sentence "No mass combat system is authorized" is gone from NPCs.
- **Remaining discrepancy.** **The sentence named in the finding is still in the active file.** [NPCs](../../Game%20Master/NPCs.md) line 280 (the F12C status paragraph) still reads "Detailed strategic and mass-play systems are reserved for the future supplement after the initial twelve planned books." The finding's own acceptance criterion ("the sentence matches the approved E13 scope") is not met. This is a source-game publishing statement that now contradicts an implemented Foundation module.
- **Disposition. Open: correction needed (C-3).** Replace the sentence with a pointer to Mass Conflict and Sieges (E13-M1), archive the original with provenance, and leave every rating, size band and modifier untouched. This restores compliance with the approved Decision 16.

### IS-014 Two stamina rules for animals
- **Original finding.** floor(CON / 2) applies to travel animals; floor((CON + WIL) / 2) applies to quick-build creatures; both can apply to one animal.
- **Approved resolution.** E10 states which applies to which record, E11 follows it; horse results must not change (plan point 3).
- **Implementing commit and location.** E10-M1 `b6f3cc7` (accepted CF-218); E11-M1 `7ff7c6a`, accepted `960aa0d` (CF-290).
- **Current evidence.** [Travel and Environment](../../Rules%20and%20Mechanics/Travel%20and%20Environment.md) lines 397 and 456 give animal stamina = floor(CON / 2) (horse CON 60 gives 30). [NPCs](../../Game%20Master/NPCs.md) section E10.2 says only "by the existing formulas (Health, Stamina, ...)"; line 239 gives floor((CON+WIL)/2). [Mounts and Companions](../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md) line 29 says "the animal's stamina (F19A section 2)".
- **Remaining discrepancy.** **No sentence states which rule applies to which record type.** The acceptance criterion ("one stated rule per record type, with no change to existing results") is not met by the text. Horse values are unchanged, so no number is at risk.
- **Disposition. Open: correction needed (C-4).** One sentence in NPCs E10.2 and one in Mounts and Companions: records for travel animals (F19A) use floor(CON / 2); GM-05A quick-build creatures use floor((CON + WIL) / 2); a record states which. If Jason does not treat this as compliance restoration under the plan, present it as one owner decision.

### IS-015 Threat vocabulary
- **Original finding.** GM-02 used Manageable, Serious, Grave; RD-004 approves Minimal, Manageable, Significant, Severe, Overwhelming.
- **Approved resolution.** E17 reconciles (plan Decision 17; E17-M1, CF-215): one set of five words, GM-02A arithmetic unchanged.
- **Implementing commit and location.** `4746e2e` (Wave 4), accepted with Wave 4 (recorded `7ff7c6a`). [Game Master Rules](../../Game%20Master/Game%20Master%20Rules.md) line 407 and line 961: Manageable stays Manageable, Serious is read as Significant, Grave as Severe, Minimal and Overwhelming by judgment; E17-M2 (`dd1b1c4`, accepted `a7cad3d`, CF-294) is the final threat check.
- **Current evidence.** The mapping is stated in two places and GM-02A's numbers are unchanged (worked example at line 917 still gives B = 4 as Serious, now readable as Significant).
- **Remaining discrepancy.** None against the criterion. Old words persist in GM-02 text by design, with the mapping note.
- **Disposition.** Submit to Atlas.

### IS-016 Morale versus F12C and F23A
- **Original finding.** F12C says a group's flight is the GM's call, not a roll, and F23A has no morale roll; RD-004 approves event-driven D100 morale checks.
- **Approved resolution.** E10 makes the check optional and used only when the answer is uncertain; F23A helpers keep standing as their only measure (E10-M1-D01, binding clarification 7).
- **Implementing commit and location.** `b6f3cc7`, accepted CF-218. [NPCs](../../Game%20Master/NPCs.md) E10.5: "No morale statistic, no morale tracker, and no mandatory check each round"; where the response is obvious the GM decides narratively with no roll; the check uses the existing D100 pressure procedure and R03 ladder. F12C text is unchanged and now agrees.
- **Current evidence.** The optional check and the existing rules do not conflict: F12C's GM's-call statement matches E10.5's narrative branch. Factions and Followers (helper standing, line 189) is unchanged.
- **Remaining discrepancy.** E10.5 does not state in words that F23A helpers keep standing as their only measure. The effect holds because E10.5 adds no statistic, but the sentence the resolution describes is absent.
- **Disposition.** Submit to Atlas. Optional C-5: one sentence in E10.5.

### IS-017 Minor NPCs and groups defined as human
- **Original finding.** Minor NPCs, and so NPC Groups, are defined as human; RD-004 expects swarms and undead groups.
- **Approved resolution.** E10 widens eligibility and keeps the numbers.
- **Implementing commit and location.** `b6f3cc7`. [NPCs](../../Game%20Master/NPCs.md) E10.4 defines a **collective entity** (swarm, flock, crowd of interchangeable minor creatures) resolved under the existing F12C group rules, with no new number; E10.2 says constructs and other non-living creatures use the same record.
- **Current evidence.** Eligibility for swarms and non-human collectives is stated and no number changed.
- **Remaining discrepancy.** NPCs line 286 (F12C section 1) still says "an NPC the GM designates as a human NPC", and E10.1 points to it as the Minor tier basis. The two statements are not reconciled in words.
- **Disposition.** Submit to Atlas after correction C-6: change "a human NPC" to "an NPC" in line 286, or add "or a creature covered by E10.4" there. This is a wording change only; Jason should confirm that it does not alter the one-hit rule's reach.

### IS-018 Helpers as "a full NPC"
- **Original finding.** F23A calls every helper "a full NPC" with seven attributes; RD-004 allows shorter records and animal records list four attributes.
- **Approved resolution.** E10 and E11 accept a short record when the missing values never matter.
- **Implementing commit and location.** E10-M1 `b6f3cc7`; E11-M1 `7ff7c6a`. [NPCs](../../Game%20Master/NPCs.md) E10.1: "Not every NPC needs seven fully allocated attributes or an occupation; record only what is relevant", with records expandable during play.
- **Current evidence.** The compact-record principle is approved and stated for NPCs and creatures.
- **Remaining discrepancy.** [Factions and Followers](../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) line 141 still reads "A helper is always a full NPC: seven attributes, the usual derived statistics, general skills ...". It contradicts E10.1 for helpers. The acceptance criterion ("follower records match the creature record tiers") is not met in words.
- **Disposition. Open: correction needed (C-7).** Replace "always a full NPC" with a reference to the E10.1 record tiers, keeping the derived-statistic and no-separate-advancement rules.

### IS-019 Service networks versus the closed F22F utility list
- **Original finding.** F22F's utility list is closed at water, sanitation and power; RD-031 area 19 requires energy, communications, waste and transport services.
- **Approved resolution.** SUP-2a adds services as named infrastructure and leaves F22F's three-utility rule intact (SUP2a-D01 to D04, CF-278 to CF-281).
- **Implementing commit and location.** `d858979`, corrected `58c1b11`, accepted `960aa0d` (CF-290, baseline `e0c5ca6`); extended by SUP-2b `7fc8dba`, accepted `7eacb10` (CF-293). [Information and World Activity](../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md): networks include power, water, sanitation, communications, roads, ports and conduits; each element's service state uses the existing F22F three states (judgment J2).
- **Current evidence.** [Property and Facilities](../../Rules%20and%20Mechanics/Property%20and%20Facilities.md) line 92 keeps "the inherited F22F closed utility list is water, sanitation and power" unchanged and records communications as equipment; the new file layers named networks on top.
- **Remaining discrepancy.** None against the criterion.
- **Disposition.** Submit to Atlas.

### IS-020 Proposed actions unused
- **Original finding.** Delay, Ready, Aim, the dedicated Hide action and the special surprise procedure are Proposed and unused.
- **Approved resolution.** No E package may depend on them; anything needing them asks the owner first (plan point 9; Abilities and Talents line 174).
- **Implementing commit and location.** Constraint recorded in [Abilities and Talents](../../Rules%20and%20Mechanics/Abilities%20and%20Talents.md) line 174 (`50a144a`, extended later); statuses in [Time and Actions](../../Rules%20and%20Mechanics/Time%20and%20Actions.md) lines 132 to 140, 214 and section 4.3.
- **Current evidence.** A search of the 17 E-series module files, plus NPCs, found none that uses Delay, Ready, Aim, a dedicated Hide action or the special surprise procedure as an action (the other word hits are unrelated meanings of "delay", such as message delay and incubation delay). Time and Actions still labels them Proposed.
- **Remaining discrepancy.** None. The items stay Proposed.
- **Disposition.** Submit to Atlas. Under directive Decision F the items are retained separately and deferred outside v1.0 unless a missing foundational capability is shown, so closure can record that disposition.

### IS-021 F22C and F22F labels
- **Original finding.** Conflicting Proposed and Approved labels for F22C and F22F across Property and Facilities and Game Foundations (FEX-37, FEX-38).
- **Approved resolution.** Labels reconciled where owner approval evidence exists (CF-137); DR-05 and DR-10 reaffirmed within original boundaries (CF-138, CF-140); FEX-37 and FEX-38 retained as closing work.
- **Implementing commit and location.** `e2b23ac`; originals archived in `Archive/Superseded Material/Wave 0 F22C and F22F Label Reconciliation.md`; evidence [IS-021 Source Review](E-Series%20Wave%200%20Evidence/IS-021%20Source%20Review.md) (path in the repository: `Validation/Release Acceptance/E-Series Wave 0 Evidence/`).
- **Current evidence.** Game Foundations lines 770 and 773 now read: F22C "Backlog model approved (DR-05, 2026-12-08); household maintenance (section 5) Proposed; 50% completion threshold Provisional"; F22F "Proposed (framework approved, DR-10, 2026-12-09; all values Proposed)". Property and Facilities headings agree (F22F heading "PROPOSED"; F22C heading carries no conflicting label).
- **Remaining discrepancy.** FEX-37 (owner review of the Proposed parts of optional property maintenance) and the wider FEX-38 reconciliation remain open by design.
- **Disposition.** Not ready for closure. Handled by the Decision C consolidated package; do not close here.

## 5. Corrections arising (for the implementation thread)

Each correction restores compliance with an existing approved decision or removes a documentary contradiction. None changes a mechanic, value or exception. Jason's confirmation is noted where wording might alter reach.

| ID | Where | Change | Resolves |
|---|---|---|---|
| C-1 | Character Creation line 466 | Set the revision date to the date of the last accepted mechanical change (2026-12-25; E18-M2); set it last in the closing work | IS-010 |
| C-2 | Optional Rules line 371 | "Not used" → "Not a preset default; elective module E12-COMBAT" | IS-012 |
| C-3 | NPCs line 280 | Replace the "future supplement after the initial twelve planned books" sentence with a pointer to Mass Conflict and Sieges; archive the original | IS-013 |
| C-4 | NPCs E10.2; Mounts and Companions | State which stamina formula applies to which record type; horse results unchanged | IS-014 |
| C-5 | NPCs E10.5 (optional) | State that F23A helpers keep standing as their only measure | IS-016 |
| C-6 | NPCs line 286 | Remove "human" or add "or a creature covered by E10.4"; Jason to confirm reach | IS-017 |
| C-7 | Factions and Followers line 141 | Replace "always a full NPC" with a reference to E10.1 record tiers | IS-018 |
| C-8 | Issue Register | Update the IS-012 to IS-020 statuses and Disposition column after Atlas reviews this file; keep IS-006 Closed; leave IS-011 and IS-021 as they are | all |

C-1 to C-7 total seven wording or date changes across six files. The U-series evidence file adds documentary items F-1 to F-3 and F-5 (concordance and archive additions). No Proposed mechanic is promoted and no value changes.

## 6. Counts

- IS-001 to IS-005 and IS-007 to IS-010: nine issues with substantive evidence prepared; eight with no discrepancy against their own criteria (IS-010 has one stale date).
- IS-006: closure preserved.
- IS-012 to IS-021: ten rows reconciled. Three are open for a correction needed under the issue's own acceptance criterion (IS-013, IS-014, IS-018). Two are ready for Atlas after one small correction (IS-012, IS-017). Four are ready for Atlas as they stand (IS-015, IS-016, IS-019, IS-020; IS-016 has an optional sentence). IS-021 waits for the Decision C package.
- IS-010 also needs correction C-1 (stale date) before it goes to Atlas.
- No issue is marked independently verified or closed by this file.
