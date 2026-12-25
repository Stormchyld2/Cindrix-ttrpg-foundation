# Closing Package 2 Corrections

Text replaced by the owner's rejection and completion directive of 2026-12-25 13:56Z (findings R-4 and R-6 to R-10 of the Closing Package 2 report). **Superseded text, kept verbatim for provenance; not active.** Each entry gives the file, the reason, the authority, the SHA-256 of the removed text (UTF-8, no trailing newline), the original and the active replacement. Entries marked "insertion" removed nothing: the original shown is the unchanged anchor text and the replacement is the anchor plus the added text. No mechanic, value, formula or procedure changed.

## Entry 1: Rules and Mechanics/Survival.md (Abstract consumption)

- Reason: R-4: wording read as contradicting the current deprivation reference, which itself charges 5 stamina per unmet category per day in the whole-day lookup
- Authority: Owner directive 2026-12-25 13:56Z section 4 (R-4); restated section 7.3 and the Current deprivation reference
- SHA-256 of removed text: `f402ae57f6063301d1160fabca9fc57bc95ae869c17b461075f8c3f4fe253f8a`

Original:

~~~~~~
the former flat five-stamina-per-unmet-category shortcut is superseded.
~~~~~~

Active replacement:

~~~~~~
the earlier provisional shortcut that charged five stamina per unmet category without the counted-day thresholds is superseded. The current whole-day lookup and the fractional counter method keep their own approved stamina charge (5 stamina per unmet category per day in the whole-day lookup; the full or fractional amount in the counter method), applied under the thresholds, recovery limits and no-double-charge rule of the current deprivation reference.
~~~~~~

## Entry 2: Rules and Mechanics/Time and Actions.md (F11A Marking)

- Reason: R-6: reconcile (P) marks with Proposed wording and list Ready and Delay with the other inactive procedures; preserve approved basic actions
- Authority: Decision F (CF-295); CF-301; U21-D10 (CF-097)
- SHA-256 of removed text: `4bf4d914f7ba0298596321a924893a1c045706350eaff6bc24ca5a021fb78d18`

Original:

~~~~~~
**Marking.** *(P)* marks an action that is still Proposed. Section 5 lists them all.
~~~~~~

Active replacement:

~~~~~~
**Marking.** *(P)* marks an action that is still Proposed. On a whole action or procedure in this file, *(P)* means Proposed: inactive, not part of any preset and deferred outside v1.0 (Decision F, CF-295; the (P) glossary ruling CF-301), never Provisional. The Proposed actions are Aim, the dedicated Hide action, Hunker down, and Ready and Delay (F11 4.3); the special surprise procedure (F11 4.2) is also Proposed. Help, basic Take cover, Use item, Operate or interact, and joining and returning to combat are separately approved working procedures (U21-D10, CF-097) and are not Proposed. Section 5 lists them all.
~~~~~~

## Entry 3: Rules and Mechanics/Resolution.md (Before the roll, step 4)

- Reason: R-7: signed margin was named in Shared opposed-check text without its definition; definition recovered from the R06 approved probability table (reproduced exactly), Crafting and NPCs. Insertion; step 4 text unchanged
- Authority: Owner directive 2026-12-25 13:56Z section 4 (R-7); R06 probability table; Crafting section on success margin; NPCs F12C (P clarification)
- SHA-256 of removed text: `c5ce14af35d48e072a8e58c9713b8053fffecdb6927ba29a349678067a5d3b58`

Original:

~~~~~~
4. Roll D100. Natural **01** is critical success; **100** is critical failure. A successful opposed action must strictly win the opposition (category, then signed margin); a tie preserves status quo.

~~~~~~

Active replacement:

~~~~~~
4. Roll D100. Natural **01** is critical success; **100** is critical failure. A successful opposed action must strictly win the opposition (category, then signed margin); a tie preserves status quo.

   **Signed margin (clarification; no mechanical effect).** Within the same category, an opposed side's signed margin is its final target minus its natural D100 roll (T − r); the larger signed margin wins, and equal margins are a tie. A side that fails does not win. This is the definition that reproduces every figure of the opposed-probability table in R06 (checked by complete enumeration of the 10,000 roll pairs for all six rows), and it is the same definition used by Crafting (success margin M = T − r) and the NPC group-conflict text (where it is labeled a provisional clarification). It adds no rule, die or modifier; the ordering of categories, strict-win requirement and tie handling above are unchanged.

~~~~~~

## Entry 4: Rules and Mechanics/Combat.md (F12A status)

- Reason: R-8: add the CF-299 classification statement (Blackbox-derived equipment values are configurable inherited reference material). Insertion; existing sentence unchanged
- Authority: Owner directive 2026-12-25 13:56Z (R-8); CF-299; Catalogue Interfaces
- SHA-256 of removed text: `6ff9aa4525c03f49e87b30b26603debf006b919e412cc957b8452d018e2af55a`

Original:

~~~~~~
**(P)** marks an approved judgment call. All numbers require playtest.

~~~~~~

Active replacement:

~~~~~~
**(P)** marks an approved judgment call. All numbers require playtest.

**Classification of the numbers in this pack (CF-299; Catalogue Interfaces).** The per-class harm profiles, range-band modifiers, per-entry firearm statistics (FW-001 to FW-024), ammunition and reload costs and armor ratings and coverage that sit in equipment-linked rows are **inherited game-specific reference values**: configurable by a derived game, retaining their original source classification, and authoritative for no derived game; restoring a row approved none of them as a universal value. The approved universal procedures stay authoritative within their approved scope wherever a row cites them: the D100 attack and defense procedure, the harm-profile procedure (Low, Moderate, High and Extreme add +0, +1, +2 and +3 to the D20 harm), the armor cap of 3, and the condition states. A derived game supplies its own weapon and armor statistics on the [Equipment Statistics Record](../Templates/EQUIPMENT-STATISTICS-RECORD.md).

~~~~~~

## Entry 5: Rules and Mechanics/Character Creation.md (7.1.16 ruleset version)

- Reason: R-9: parenthetical named E01 (2026-12-24, CF-168) as the last mechanical change although approved mechanical changes occurred on 2026-12-25 (last: E18-M2); the date 2026-12-25 is correct and is unchanged. Two passages shown, separated by a line of three dots
- Authority: Owner directive 2026-12-25 13:56Z (R-9); Decision Register CF-268, CF-269, CF-295; commit f909469
- SHA-256 of removed text: `a9a98fd609e33283c855612dc14c9f0c23d2b927c7ffeea64c5c51c673938018`

Original:

~~~~~~
(Date of the last owner-approved mechanical rules change: the E01 species, ancestry and physiology implementation, 2026-12-24 (CF-168). The approved rules changes of 2026-12-24 before it (U18 to U21 and E03 Part 1) had not updated this date, finding F13; the previous recorded date, 2026-12-20,
...
The organizational integration of 2026-12-22 and the remediation edits that restore or reclassify existing text are not mechanical revisions and do not change this date.)
~~~~~~

Active replacement:

~~~~~~
(Date of the last owner-approved mechanical rules change: the E18-M2 campaign arcs and adventure patterns implementation, 2026-12-25 (CF-268, CF-269; accepted CF-295, commit `f909469`); the approved mechanical changes of 2026-12-25 before it (Waves 5 to 10 and the supplementary track) and the E01 species, ancestry and physiology implementation of 2026-12-24 (CF-168) are earlier. The approved rules changes of 2026-12-24 (U18 to U21 and E03 Part 1) had not updated this date, finding F13; an earlier recorded date, 2026-12-20,
...
The organizational integration of 2026-12-22, the remediation edits that restore or reclassify existing text, and the Closing Package 1 and Closing Package 2 classification and wording corrections (CF-304, CF-305) are not mechanical revisions and do not change this date.)
~~~~~~

## Entry 6: Rules and Mechanics/Abilities and Talents.md (R-10 stale Phase 4 deferral)

- Reason: R-10: the deliverable now exists; statement of deferral corrected to point to it
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `d271d9b4d99c9cce11d8971fa2530213e01e7bf3ea0e25d0eee7dbf8cf5fc713`

Original:

~~~~~~
an optional ability card (Phase 4, deferred)
~~~~~~

Active replacement:

~~~~~~
an optional [ability card](../Templates/SPELL-AND-ABILITY-CARD.md) (Phase 4, Closing Package 2)
~~~~~~

## Entry 7: Rules and Mechanics/Abilities and Talents.md (R-10 stale Phase 4 deferral)

- Reason: R-10: the deliverable now exists; statement of deferral corrected to point to it
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `c9d6808df0ca04088d2c96cd6fd6a2e764b6c3198c37291abf71d49c18487b9b`

Original:

~~~~~~
Ability cards are optional Phase 4 material (RD-005) and are not designed here.
~~~~~~

Active replacement:

~~~~~~
Ability cards are optional Phase 4 material (RD-005); the printable [Spell and Ability Card](../Templates/SPELL-AND-ABILITY-CARD.md) template now exists (Closing Package 2) and the printable sheets are in [Character Sheets](../Characters/Character%20Sheets/README.md). This rule designs neither.
~~~~~~

## Entry 8: Rules and Mechanics/Magic.md (R-10 stale Phase 4 deferral)

- Reason: R-10: the deliverable now exists; statement of deferral corrected to point to it
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `7dbca24a11b9a423d2a767a4c18328b14192bd3fd581d75310ba0701153890b7`

Original:

~~~~~~
printable ability cards are Phase 4.
~~~~~~

Active replacement:

~~~~~~
the printable [Spell and Ability Card](../Templates/SPELL-AND-ABILITY-CARD.md) template exists (Phase 4, Closing Package 2).
~~~~~~

## Entry 9: Rules and Mechanics/Species and Physiology.md (R-10 stale Phase 4 deferral)

- Reason: R-10: the deliverable now exists; statement of deferral corrected to point to it
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `97ed39b8b50e64939fb06bd67972441e7fcc232d39efb7ecd3706f56bb3e6a2f`

Original:

~~~~~~
A printable species template waits for Phase 4.
~~~~~~

Active replacement:

~~~~~~
The printable [Species Mechanical Profile](../Templates/SPECIES-MECHANICAL-PROFILE.md) template now exists (Phase 4, Closing Package 2).
~~~~~~

## Entry 10: Rules and Mechanics/Species and Physiology.md (R-10)

- Reason: R-10: deliverable now exists
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `9e91abf10bce01de94d0fbd9e21587e1bb500ccb8ca53ff79b67dcb28d0a89a7`

Original:

~~~~~~
| 4 | **Printable species template and sheet fields** | Phase 4, after E01 to E18 |
~~~~~~

Active replacement:

~~~~~~
| 4 | **Printable species template and sheet fields** | Phase 4 (done in Closing Package 2: [Species Mechanical Profile](../Templates/SPECIES-MECHANICAL-PROFILE.md) and the [species module sheet](../Characters/Character%20Sheets/Module%20Sheet%20-%20Species%20Profile.md); self-verified, not independently verified) |
~~~~~~

## Entry 11: Governance/PUBLICATION-STANDARDS.md (R-10)

- Reason: R-10: toolkit now exists
- Authority: Owner directive 2026-12-25 13:56Z (R-10)
- SHA-256 of removed text: `a5122327411f1df5cc987e2b1fd3825cbd295d264f784f96af31acd9abcede8d`

Original:

~~~~~~
It is deferred to Phase 4 and does not replace the manual.
~~~~~~

Active replacement:

~~~~~~
It is a Phase 4 deliverable (built in Closing Package 2, pending independent verification and owner acceptance; see the [Toolkit](../Game%20Master/GM%20Tools%20and%20Tables/Toolkit/README.md)) and does not replace the manual.
~~~~~~

## Entry 12: Rules and Mechanics/Social Interaction.md (F16A legal clocks)

- Reason: the F16A status line (line 271) records that OD-29 approves the existing sections 1 to 9 severity, legal ladder and clock as working game rules and that prior (P) notes refer to historical proposed status; CF-301: an owner-approved working value is Provisional
- Authority: Authority Reconciliation / Mixed Rows and Conflicts.md section 2; owner directive 2026-12-25 13:56Z section 3 (R-2); Social Interaction F16A status line; U11-15 (Phase 1 Owner Approval Register)
- SHA-256 of removed text: `29e6de5740762042f48f441f272e18d24d7ac5174e5c6a5f2aef5d3ce82d52c1`

Original:

~~~~~~
**Legal clocks (Proposed 2026-12-13, retained and corrected under D-P2-07; playtest required).**
~~~~~~

Active replacement:

~~~~~~
**Legal clocks (Provisional: OD-29, 2026-12-18 approves the existing sections 1 to 9 severity, legal ladder and clock as working game rules; retained and corrected under D-P2-07; U11-15; playtest required).**
~~~~~~

## Entry 13: Rules and Mechanics/Inventory Rules.md (line 349 Quick and Casual wording)

- Reason: 'Quick/Casual proposed' is superseded on classification only: section 11 of this file lists Quick Start and Casual among the six inventory configurations and U21 (CF-103) accepted the presets; no procedure changes
- Authority: Authority Reconciliation / Mixed Rows and Conflicts.md section 2; owner directive 2026-12-25 13:56Z section 3 (R-2); CF-103; Inventory Rules section 11; Optional Rules
- SHA-256 of removed text: `9c924ec93d5b504ceb356070fb14dc82e2e00b9881a2322a7ccfda8435dfdbef`

Original:

~~~~~~
Quick/Casual proposed.
~~~~~~

Active replacement:

~~~~~~
Quick Start and Casual are defined by the approved U21 presets (CF-103; Optional Rules) and the section 11 configuration table.
~~~~~~

## Entry 14: Rules and Mechanics/Agriculture.md (F20D status line)

- Reason: U17-16 (accepted package, Agriculture section U17-16) states the cycle keeps 'approved subrules and overall provisional implementation status'; CF-301: an owner-approved working procedure is Provisional, not Proposed. No rule, number or dependency changed
- Authority: Authority Reconciliation / Mixed Rows and Conflicts.md section 2; owner directive 2026-12-25 13:56Z section 3 (R-2); U17-16; CF-301
- SHA-256 of removed text: `9308d3c2c6f5063c34fdc4a320b6046bf0f7299e77e4246f0fcb0afe1d025120`

Original:

~~~~~~
Status: **Proposed (P), not canonical; rules approved by the author (DR-26C, 2026-12-09), verification and open dependencies below.** The eight household-production rules are approved and implemented here as an ordered yearly cycle. The document stays Proposed because the dependencies in section 9 are unresolved and no human playtest has been run.
~~~~~~

Active replacement:

~~~~~~
Status: **Provisional (U17-16: approved subrules with overall provisional implementation status; rules approved by the author, DR-26C, 2026-12-09), not canonical until verification and open dependencies below are settled.** The eight household-production rules are approved and implemented here as an ordered yearly cycle. The document stays Provisional because the dependencies in section 9 are unresolved and no human playtest has been run.
~~~~~~

## Entry 15: Rules and Mechanics/Agriculture.md (F20A section 5a, addition only)

- Reason: the heading '(PROPOSED)' contradicts the F20A status line (conversion method approved 2026-12-08; nine staples and C5 conversions approved 2026-12-10); a status note was added under the heading; the heading text is unchanged so that anchors and links stay valid
- Authority: Authority Reconciliation / Mixed Rows and Conflicts.md section 2; owner directive 2026-12-25 13:56Z section 3 (R-2); F20A status line and section 5c-i
- Text removed: none (addition only)

## Entry 16: Development/CANON-REGISTER.md (CAN-007 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `e88aef7c92b5dae8ae8853cd2ff68d1d07a2e01f7a39fd95b19727f4b8301472`

Original:

~~~~~~
**Mixed; unresolved.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation; the dated author approvals of 2026-12-12 in the file and the Migration Register are applied, Authority Reconciliation/Other Sections.md).**
~~~~~~

## Entry 17: Development/CANON-REGISTER.md (CAN-017 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `e88aef7c92b5dae8ae8853cd2ff68d1d07a2e01f7a39fd95b19727f4b8301472`

Original:

~~~~~~
**Mixed; unresolved.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation; the dated author approvals of 2026-12-12 in the file and the Migration Register are applied, Authority Reconciliation/Other Sections.md).**
~~~~~~

## Entry 18: Development/CANON-REGISTER.md (CAN-030 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry 19: Development/CANON-REGISTER.md (CAN-031 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry 20: Development/CANON-REGISTER.md (CAN-032 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry 21: Development/CANON-REGISTER.md (CAN-033 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry 22: Development/CANON-REGISTER.md (CAN-034 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry 23: Development/CANON-REGISTER.md (CAN-035 classification summary)

- Reason: CF-305 reconciliation gave every Unresolved rule-level row of this file an explicit disposition
- Authority: CF-305; Authority Reconciliation (Closing Package 2 Evidence)
- SHA-256 of removed text: `11b45523d0f4aa65ba08d08d5d242a40283b531c6c2f067746307da72ab08aa0`

Original:

~~~~~~
**Unresolved; mixed.**
~~~~~~

Active replacement:

~~~~~~
**Mixed; classified by section (CF-305 reconciliation: every rule-level row has an explicit disposition; none remains Unresolved).**
~~~~~~

## Entry (CP2 completion): Development/DEVELOPMENT-REGISTER.md next authorized action

- Reason: Closing Package 2 rejected and completion round implemented
- Authority: CF-306
- SHA-256 of removed text: `7b1ee7ce5d042a2772f0b2bf80f058a7fd6a1ad36cd3be32c223a55da847fc06`

Original:

~~~~~~
| Next authorized action | **Closing Package 2 (Phase 4) is implemented as self-verification** (report: `Validation/Release Acceptance/Closing Package 2 Evidence/Closing Package 2 Report.md`; CF-305, CH-0086). The next step is **independent verification of Closing Package 2 and the owner's acceptance decision**, together with the carried-forward Closing Package 1 verification obligations. Human playtesting, calibration, physical print and insertion validation and Foundation v1.0 certification are not begun and require separate direction |
~~~~~~

Active replacement:

~~~~~~
| Next authorized action | **Closing Package 2 was rejected by the owner (CF-306) and the completion round is implemented as self-verification** (report: `Validation/Release Acceptance/Closing Package 2 Evidence/Closing Package 2 Completion Report.md`). The next step is **Atlas's independent verification and Jay's explicit acceptance**. No merge to main, no Closing Package 3, human playtesting, calibration, physical print validation or v1.0 certification begins before that. Open owner decisions: sheet working minimum, optional confirmations in the Index Rebuild Record, pregenerated character and scenario direction |
~~~~~~

## Entry W2-1: Rules and Mechanics/Factions and Followers.md

- Reason: O-1: classify the identified baseline provisions as Provisional
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `ee4cfad529688a28a5c8de1c92ea6db6ba46f44be7401ff33c76c12603a64bb0`

Original:

~~~~~~
(CF-057, 2026-12-24); playtest required.

## Faction record
~~~~~~

Active replacement:

~~~~~~
(CF-057, 2026-12-24); playtest required. **Owner confirmation O-1 (2026-12-25, CF-307):** the baseline F23 text not covered by U18-05 to U18-08 or CF-057, namely the base field list of the Faction record and the preset phrases and aid list of Change and continuity, is **Provisional** (an owner-approved working foundation requiring playtest); separately approved rules are unaffected and no number or procedure is added.

## Faction record
~~~~~~

## Entry W2-2: Rules and Mechanics/Character Creation.md

- Reason: O-2/D-3: F07A status wording distinguishes Approved parts from Provisional working procedures
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `5a7063a5539b857cb9fb23522789a7cf1d5f05adf3189d7db6f5b7e78134b101`

Original:

~~~~~~
**Status: Proposed, playtest required, except section 2.4 (starting age bands, approved as standard) and the Gentle and No death variants (approved optional rules), all approved by Jason on 2026-12-01.**
~~~~~~

Active replacement:

~~~~~~
**Status (owner confirmation O-2, 2026-12-25, CF-307; CF-301): Provisional. The working procedures approved by Jason on 2026-12-01 stay Provisional and require playtesting. Approved: section 2.4 (starting age bands, approved as standard), the Gentle and No death variants (approved optional rules), and the section 1 personal identity prompts and trait catalogue (Migration Register author approval; U04-08 dossier). Proposed content not named here is not promoted.**
~~~~~~

## Entry W2-3: Rules and Mechanics/Advancement and Training.md

- Reason: O-2: F10A working procedures confirmed Provisional
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `db8f4cf424488a1e7ad8577e46fa933b1144be7c5b0cd68ad4eec541859a12ee`

Original:

~~~~~~
Status: scope approved by Jason; working procedures proposed for tabletop playtest.
~~~~~~

Active replacement:

~~~~~~
Status: scope Approved (U06-13); working procedures Provisional, playtest required (owner confirmation O-2, 2026-12-25, CF-307; CF-301).
~~~~~~

## Entry W2-4: Rules and Mechanics/Advancement and Training.md

- Reason: D-3: F10B status distinguishes register entries A1, A2, A5 (Approved) from A3, A4 and pace figures (Proposed)
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `eee1c2c9a92c6be2d0b9f468341dbf6b3fdb9fba0dac2308922d16ea783b478d`

Original:

~~~~~~
**Status: Proposed, playtest required; the three rulings of 2026-12-01 in section 7 are approved.**
~~~~~~

Active replacement:

~~~~~~
**Status: Mixed (owner decision D-3, 2026-12-25, CF-307: no blanket approval). Approved 2026-12-01 (section 7 register): A1 (attribute eligibility needs at least 20 active hours of relevant work in the month), A2 (order at a close) and A5 (no bar on nominating the same attribute in consecutive months); material that restates approved F10 is unchanged. Proposed, inactive, playtest required: A3 (a failed attribute check uses the month and cannot reuse its evidence), A4 (ledger entry types and required fields) and the *(P)* pace figures of section 3.**
~~~~~~

## Entry W2-5: Rules and Mechanics/Combat.md

- Reason: D-3: harm-type restrictions preserved and made explicit
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `0d331f02c8767f366aec589b282a9b3ac7c3b3f5e22767f1a527454bb54b10c3`

Original:

~~~~~~
These are proposed classifications, not approved resistance or damage rules.
~~~~~~

Active replacement:

~~~~~~
These are proposed classifications, not approved resistance or damage rules. Owner decision D-3 (2026-12-25, CF-307): the harm-type library receives no blanket approval and stays an inactive Proposed illustration; no resistance, immunity, vulnerability or damage rule is approved.
~~~~~~

## Entry W2-6: Rules and Mechanics/Property and Facilities.md

- Reason: D-1: utility need table classification confirmed
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `6b479bd85609bc95f94186a37162ed5a3124d20528a340e227efa529828dab3d`

Original:

~~~~~~
The table, its values, applicability and mechanical behavior are unchanged.** The framework was approved
~~~~~~

Active replacement:

~~~~~~
The table, its values, applicability and mechanical behavior are unchanged. Owner confirmation D-1 (2026-12-25, CF-307): the function-specific requirements stay Provisional unless a separate explicit approval is cited for them; the Approved universal utility dependency procedures and CF-305 are preserved.** The framework was approved
~~~~~~

## Entry W2-7: Rules and Mechanics/Agriculture.md

- Reason: D-2: DR-26C file-level authority accepted with source-recovery obligation
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `3b9b3ab352c2851f25efab148922043167892bb5611ae4629647432c21fa8725`

Original:

~~~~~~
rules approved by the author, DR-26C, 2026-12-09), not canonical until
~~~~~~

Active replacement:

~~~~~~
rules approved by the author, DR-26C, 2026-12-09; owner decision D-2, 2026-12-25, CF-307: the documented file-level authority for DR-26C is accepted, and the source-recovery obligation for the original DR-26C decision stays open until the Blackbox records are next consulted), not canonical until
~~~~~~

## Entry W2-8: Game Master/Campaign Management.md

- Reason: C-1: mission boards confirmed as approved GM guidance
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `c62bafc2b79ac917c643a04809bea95d7a69caaea735aa97c2911bd841fd6531`

Original:

~~~~~~
Status: universal procedure; the source game's
~~~~~~

Active replacement:

~~~~~~
Status: universal procedure, Approved GM guidance and not a mandatory mechanical subsystem (owner confirmation C-1, 2026-12-25, CF-307); the source game's
~~~~~~

## Entry W2-9: Game Master/Campaign Management.md

- Reason: G-1: historical GM-18 approval recorded with source attribution
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `6ec48fe3fed9ebd95627915fc850688d5b6077b1a1040572672f4236aa05d00f`

Original:

~~~~~~
Status: Owner-approved GM guidance (2026-12-01);
~~~~~~

Active replacement:

~~~~~~
Status: Owner-approved GM guidance (2026-12-01; this is the file's own historical approval statement, and no separate Decision Register record or transcript of that decision has been located; the owner's confirmation of 2026-12-25, CF-307, G-1, is a distinct, later act);
~~~~~~

## Entry W2-10: Game Master/NPCs.md

- Reason: C-3: derived-statistic formulas confirmed as restatements
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `7dea95886bd098ea1c1d24f9525a643a39566dcb733acdc630a9c577874d287a`

Original:

~~~~~~
## Derived stats — when a full NPC record is required
| Stat |
~~~~~~

Active replacement:

~~~~~~
## Derived stats — when a full NPC record is required
**Restatement (owner confirmation C-3, 2026-12-25, CF-307).** These formulas restate the derived statistics owned by [Attributes](../Rules%20and%20Mechanics/Attributes.md) and [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md); those rules remain authoritative and govern if this table ever differs.

| Stat |
~~~~~~

## Entry W2-11: Game Master/NPCs.md

- Reason: C-4: NPC Statistics Record confirmed as production replacement
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `3571d028fa59984e5888ae48e9158d9684527bcaca60082dc968f2ca33276580`

Original:

~~~~~~
## Printable NPC card

~~~~~~

Active replacement:

~~~~~~
## Printable NPC card
**Retained for traceability (owner confirmation C-4, 2026-12-25, CF-307).** The production template is the [NPC Statistics Record](../Templates/NPC-STATISTICS-RECORD.md); this card is the historical GM aid and is superseded for production use by that template. It is preserved unchanged.


~~~~~~

## Entry W2-12: Game Master/NPCs.md

- Reason: C-5: classification recorded after comparison
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `4d057883398aa160cbb64ecfb645adf9eaa89f54e4e7e54fda705fb0eb882269`

Original:

~~~~~~
## 3. Defending against an NPC Group

~~~~~~

Active replacement:

~~~~~~
## 3. Defending against an NPC Group
**Classification (owner decision C-5, 2026-12-25, CF-307).** Compared clause by clause with the F12C group procedure, F12 and the Block 4 decisions ([C-5 NPC Group Defense Comparison](../Validation/Release%20Acceptance/Closing%20Package%202%20Evidence/C-5%20NPC%20Group%20Defense%20Comparison.md)); the passage creates no defense mechanic and is Approved procedure applying the Provisional working numbers of F12C.


~~~~~~

## Entry W2-13: Game Master/NPCs.md

- Reason: Signed margin: provisional label removed; definition owner-confirmed
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `a2efdfa994fd62e41638aad43ada1c26bf4ab11e47e8e09174bc259b1adb7381`

Original:

~~~~~~
*(P clarification)* Where the table says "margin", it means the winner's margin over the loser's (each side's target minus its roll, then the difference).
~~~~~~

Active replacement:

~~~~~~
Where the table says "margin", it means the winner's margin over the loser's: each side's signed margin is its final target minus its natural D100 roll (M = T − r, owner-confirmed 2026-12-25, CF-307; see [Resolution](../Rules%20and%20Mechanics/Resolution.md)), and the winner's margin over the loser's is the difference of the two.
~~~~~~

## Entry W2-14: Rules and Mechanics/Resolution.md

- Reason: Signed margin: owner confirmation replaces the no-effect clarification wording
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `594e3211b54ce4f3ced70f9f615bdbd7cfaaf66c8f8faa5a2fb2f6987468a17c`

Original:

~~~~~~
   **Signed margin (clarification; no mechanical effect).** Within the same category, an opposed side's signed margin is its final target minus its natural D100 roll (T − r); the larger signed margin wins, and equal margins are a tie. A side that fails does not win. This is the definition that reproduces every figure of the opposed-probability table in R06 (checked by complete enumeration of the 10,000 roll pairs for all six rows), and it is the same definition used by Crafting (success margin M = T − r) and the NPC group-conflict text (where it is labeled a provisional clarification). It adds no rule, die or modifier; the ordering of categories, strict-win requirement and tie handling above are unchanged.
~~~~~~

Active replacement:

~~~~~~
   **Signed margin (owner-confirmed 2026-12-25).** Within the same outcome category, an opposed side's signed margin is M = T − r: its final target T minus its natural D100 roll r. Compare outcome degree first, then signed margin; the larger signed margin wins and equal margins are a tie. The strict-win requirement, the tie procedure and the failure handling are unchanged: a side that fails does not win. This is the existing definition, confirmed by the owner (final owner decisions 2026-12-25, CF-307); it reproduces every figure of the opposed-probability table in R06 (checked by complete enumeration of the 10,000 roll pairs for all six rows) and is the definition used by Crafting (success margin M = T − r) and the NPC group-conflict text. It changes no outcome category, target calculation, opposed-check behavior or probability table.
~~~~~~

## Entry W2-15: Rules and Mechanics/Crafting.md

- Reason: Signed margin: consistency pointer
- Authority: Owner final decisions 2026-12-25 19:51Z (CF-307)
- SHA-256 of removed text: `35969df6fc31fd2993812bbf1aff512a978480b6d9e715583aa6fcd31e106759`

Original:

~~~~~~
**Success margin:** `M = T − r`.
~~~~~~

Active replacement:

~~~~~~
**Success margin:** `M = T − r` (the signed-margin definition of [Resolution](Resolution.md), owner-confirmed 2026-12-25, CF-307).
~~~~~~
