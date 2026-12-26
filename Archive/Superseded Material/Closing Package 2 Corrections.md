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


## Consolidated closure targeted corrections (CF-309)

The previous operative source and derived text below is preserved verbatim; the corrections restore accepted rule scope and clarify existing procedures only. Baselines: `e8c2c79` for the seven aids corrected at `c687cdf`; `c687cdf` for subsequent targeted corrections. PDF originals were kept unchanged at their original Git blobs (worksheet `c6c49edc49c0730676a78f8066afb91503f5d1ad`, disease insert `7dff6acbd547ebb58c7cded9f2afe605c2a42e92`).

### CL-C1 — Game Master/GM Tools and Tables/Toolkit/worksheets/ws-01-encounter-preparation.html, original 19–19

SHA-256 (LF joined, no final newline): `dd3b0289d655f5d11ec77383acfc163062b2794c1f6f96082c7acd5c4179d101`

~~~~~~
<p><span class="box"></span> <b>Manageable:</b> a failure costs time, resources or a light injury; they can recover or leave.<br><span class="box"></span> <b>Serious:</b> a failure could cause serious injury or significant loss.<br><span class="box"></span> <b>Grave:</b> a character could plausibly fall or be permanently lost, or there is no practical way out or no way to treat the fallen.</p>
~~~~~~

### CL-C2 — Game Master/GM Tools and Tables/Toolkit/worksheets/ws-01-encounter-preparation.html, original 24–24

SHA-256 (LF joined, no final newline): `2f5da5d018b44868f23097d4eb78baac37e3b43983c41b32c206e0b33ba53884`

~~~~~~
<table class="write"><tr><td class="tall">Warning: what the players can perceive or reasonably know. Before a Serious or Grave course, tell them what they can see, what failure could cost in plain terms, whether another route, a delay or a withdrawal appears possible, and what they cannot tell. Reveal no GM-only fact to warn.</td></tr>
~~~~~~

### CL-C3 — Game Master/GM Tools and Tables/Toolkit/inserts/opt-28-disease-and-poison.html, original 10–10

SHA-256 (LF joined, no final newline): `6e0003c865e1e9a8256f3d2007e27f39e70c74b13bdaaec12814ea1802016083`

~~~~~~
<p>An entry gives potency (harm profile), route, contagion (the CON difficulty to avoid infection; Routine means no check), incubation, interval and count, effect, treatment and prevention.</p><ol><li>The fiction establishes an exposure; warn the player only if the character could perceive it.</li><li>One D100 <b>CON infection check</b> at the contagion difficulty per established exposure; success avoids infection.</li><li><b>Incubation:</b> infected, unaffected until the first interval.</li><li>Each interval, one D100 <b>CON resistance check</b>: strong or better, no harm and <b>1 recovery progress</b>; standard success, half the D20 harm rounded down and 1 progress; failure, full harm; critical failure, full harm and a declared complication (never an extra interval).</li><li>The illness ends after the last interval unless the entry says otherwise.</li></ol></div><div class="sec flow"><h2>4. Recovery and conditions <span class="t prov">[PROVISIONAL]</span></h2>
~~~~~~

### CL-C4 — Player Resources/Player Reference Material/Rules Reference/B1-Injuries-Recovery-Disease.md, original 108–108

SHA-256 (LF joined, no final newline): `6c002c059874156cbd5feb335295c30c0af7fe2ca4ea77b6c4340b35b36d3e4a`

~~~~~~
- **Partial relief:** any progress below the target halves the effect (−5; the 1 m walking reduction becomes 0 after the first progress). At or above the target the injury resolves. No repeated rolls for the same interval. Aids (cane, lenses, brace) reduce the effect while used but are not progress.
~~~~~~

### CL-C5 — Player Resources/Player Reference Material/Rules Reference/B1-Injuries-Recovery-Disease.md, original 114–114

SHA-256 (LF joined, no final newline): `aaae167519149934ae44554690910102cfc6360e18f4733de208fdf749520892`

~~~~~~
- **Procedure:** (1) The fiction establishes an exposure; tell the player of a chance of exposure only if the character could perceive it. (2) One D100 CON **infection check** at the contagion difficulty per established exposure; success avoids infection. (3) **Incubation:** infected but unaffected until the first interval. (4) At each interval one D100 **CON resistance check**: strong or better, no harm and **1 recovery progress**; standard success, half the D20 harm rounded down and 1 progress; failure, full harm; critical failure, full harm and a declared complication (never an extra interval). (5) The illness ends after the last interval unless the entry says otherwise.
~~~~~~

### CL-C6 — Player Resources/Player Reference Material/Rules Reference/B1-Property-Facilities.md, original 81–81

SHA-256 (LF joined, no final newline): `5c8acdd1b80817b681c1c4bfc223bc2bff606c7fd30cdd23da70d626fa4e07d6`

~~~~~~
**Operational capacity = min(installed capacity × condition factor × operating-time fraction, staffing-supported capacity, input-supported capacity); 0 if a needed utility is absent.** Condition factor: usable 1, degraded 0.5, unusable/destroyed 0. Operating time: the actual share of the interval open or powered (1 by default). Staffing-supported units = staff present ÷ staff per 10 units × 10, counting only staff holding the competency. Input-supported units come from actual usable stock. A new room, bed or machine adds installed capacity only. **Delivered = min(recorded demand, operational capacity); shortfall = max(0, demand − delivered).** A shortfall does not by itself cause profit, casualties, hostility, political control or population change. Worked: clinic installed 10, staffing 6, input 4 gives 4; degraded with full staff and supplies gives 5; no needed power/water gives 0; a kitchen of 12 food units open half the interval gives 6; a 3-station workshop with two qualified workers gives 2; 20 students demand 4 education units and declared limits 5/3/4 deliver 3 with 1 short.
~~~~~~

### CL-C7 — Player Resources/Player Reference Material/Rules Reference/B1-Agriculture-Husbandry.md, original 87–87

SHA-256 (LF joined, no final newline): `e2db72e2df584b487cae7f0386e8244a179d6eeee25188106a8e38480eec1ca9`

~~~~~~
Universal framework: acquisition and holding rights, housing and land, feed and water, daily care and actual labor, condition and health, breeding, products, trade, losses. Track actual animal or herd identity and count, availability and holding, shelter/land, feed and water stock, caretaker and time, condition, events and actual products or transfers. No automatic products, reproduction, survival or income without an established setting profile and resources. Species-specific biological, mortality, reproduction and production values need separate approval; none are invented. Livestock are a supplement, not the staple. Feed and water are care obligations; daily water per animal is the shared table in [Travel and Environment](B1-Travel-Environment.md). Stored products suffer the 10% carry loss. **Underfeeding:** fed at least three quarters (exactly counts) gives full output; from one half up to three quarters (one half counts) output 75%; below half output 40%, no births that year, mortality doubled. Limitations recorded: hens return far less food energy than they consume (value is protein, variety, trade); each draft animal needs 1 acre of forage beyond the cultivated acres it serves, on fertile non-irrigated land only, and winter needs stored hay.
~~~~~~

### CL-C8 — Player Resources/Player Reference Material/Rules Reference/B1-Agriculture-Husbandry.md, original 100–100

SHA-256 (LF joined, no final newline): `7f43661338865da54bd04ed55bde92b621ca6b063241971dabbe881855498e8f`

~~~~~~
Excluded: livestock biological table (forage acres, care days, water, mortality, weaning, usable rations per animal; Proposed), the food-price comparison table (Proposed), cataloged food ID rows (pointer-only), the reference scenarios and per-case F20D results tables (pointer-only), historical findings RF-70 to RF-94 beyond the rules above, F20D "Dead Zone only" scope statement, Open decisions for the creator. Superseded: annual-only supported-fraction approximation (for timed play), 266 paid-day affordability readings, the 39.9-day quarter. GM-only: none.
~~~~~~

### CL-C9 — Player Resources/Player Guides/Example of Play.md, original 30–30

SHA-256 (LF joined, no final newline): `d78674b485357f2d799fbe44be284e213d820b8e2ab39a325e654702c0b3edd5`

~~~~~~
| Skills | Research 55 (competency III, +10); Close Combat 40 (competency II, +5) | Medicine 50 |
~~~~~~

### CL-C10 — Player Resources/Player Guides/Example of Play.md, original 139–139

SHA-256 (LF joined, no final newline): `14524160cc8d589a19dbfa7942352536617b853ea368b0b93720189a1c0b0af3`

~~~~~~
Later the same afternoon Rin wants to carry the ledger case up a ladder. The GM rules this is a physically demanding task directly affected by her injury and sets it **challenging (−10)**. Rin's Athletics is **45**.
~~~~~~

### CL-C11 — Player Resources/Player Guides/Example of Play.md, original 143–143

SHA-256 (LF joined, no final newline): `6e879dd1cde690c8b319c6d41b9a4c08039b90fd86d580073f8c0f566e00b260`

~~~~~~
**Target.** 45 − 20 − 10 = **15**.
~~~~~~

### CL-C12 — Player Resources/Player Guides/Example of Play.md, original 147–147

SHA-256 (LF joined, no final newline): `a548e6c78dac276cb9ce82bd145bb01d9713746c4c750a640232c87b5f661d5a`

~~~~~~
The group spends 10 minutes securing the scene: clock **13:25:12**. Oskar tends Rin. The GM then advances the clock **one 24-hour recovery interval**. The GM may skip the narration of the day; mechanical durations are unchanged by how quickly the story moves ([GM authority over time advancement](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#gm-authority-over-time-advancement-owner-approved-2026-12-24)).
~~~~~~

### CL-C13 — Player Resources/Player Guides/Example of Play.md, original 161–161

SHA-256 (LF joined, no final newline): `827cef4f54f5aa6740983c5729b50e5d613f334c2e65d6003810a9b3e0076bfd`

~~~~~~
It does not set a default tone, setting, weapon, armor or difficulty. The GM's choices (difficulties, durations, intensity, the caretaker's willingness to stop) are scene choices inside existing rules. It uses no Proposed procedure: no aim bonus, no special surprise handling and no Delay or Ready. It has **not been playtested** and no human has used it to learn the rules; that test is outstanding. The arithmetic was recomputed step by step by script; see [Example of Play Verification](../../Validation/Release%20Acceptance/Closing%20Package%202%20Evidence/Example%20of%20Play%20Verification.md).
~~~~~~

### CL-C14 — Game Master/GM Tools and Tables/Example of Play GM Notes.md, original 44–44

SHA-256 (LF joined, no final newline): `93a971e2a738ceb0c00f4787a9ab25fb4e44e85b8b02437fa13fb46e828f7846`

~~~~~~
Before the characters commit to a course that could be Serious or Grave, describe the danger they could perceive and the exits available (Game Master Rules, "Telling the players", GM-02). The example does: Garrick blocks the door with a heavy tool, and the side lane, calling for help, talking and standing ground are all open. Do not reveal what the characters could not perceive, and do not prescribe the player's choice. The pressure event is a distinct consequential event at moderate intensity (10); routine tension or an unchanged repeated stimulus gets no roll.
~~~~~~

### CL-C15 — Game Master/GM Tools and Tables/Example of Play GM Notes.md, original 58–58

SHA-256 (LF joined, no final newline): `19ab8762b6ca77ce70720280cdc862368a56733e773d5c8b6b5aec03f2bd32d2`

~~~~~~
| Care assessment by Oskar with adequate supplies | F13 Recovery |
~~~~~~

### CL-C16 — Game Master/GM Tools and Tables/Example of Play GM Notes.md, original 70–70

SHA-256 (LF joined, no final newline): `e51d8c4acf110f49abf9f1eab47b44429e34f326c4d7b343227661c2b723d0a0`

~~~~~~
| Resources | No consumables recorded; care used Oskar's supplies |
~~~~~~

### CL-C17 — Rules and Mechanics/Optional Rules.md, original 396–396

SHA-256 (LF joined, no final newline): `0c8434c8888c3fa775223f49dcc3e13af217033c9ba91bb21206eacb2ece3f70`

~~~~~~
- F19A sections 1 to 8 are the working rules for animals in play (OD-29): gait ratios, animal stamina, load factors, riding modifiers, feed, water and care. Which animals exist is a campaign configuration; the universal Foundation does not restrict riding animals or other mounts to horses (CF-024; the source game's horses-only restriction is preserved as an archived Blackbox configuration). The existing profiles cover horses as mounts and cattle, dogs and goats/sheep in draft, pack and herd roles; no other mount profile is approved (E11, E12). Mounted combat has not been developed (E12), and the animal travel rules do not supply it.
~~~~~~

### CL-C18 — Player Resources/Player Reference Material/Rules Reference/A-10-Universal-Progress-Tracking.md, original 77–77

SHA-256 (LF joined, no final newline): `7508a95116eecf1a81e4d71ab9a4e73a5acc80b18097a9d2d9ac872685c0b332`

~~~~~~
| Factions and Followers | Faction project clocks already use sizes 4, 6, 8 and 12; one tracker per project; each accomplishment credited once; cap at target and real prerequisites, costs, labor, time and standing tiers unchanged. |
~~~~~~

### CL-C19 — Game Master/NPCs.md, original 286–286

SHA-256 (LF joined, no final newline): `34c97f99d5e2bcb5829c864129f56638b5a5d023ecb3fb6ea2199cd43509033d`

~~~~~~
Fictional tabletop reference. Companion to F12, F12A, F12B and F23. **Status: Optional, owner-approved Block 4 decisions on Minor NPCs and NPC Groups; playtest required.** Stage 1 owner approval retains the existing optional force-clash numerical values without expansion; balance remains subject to playtesting. Mass combat and sieges beyond the force clash are written in [Mass Conflict and Sieges](../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) (E13-M1, module E13-MASS). Historical references to the former terms refer to the same mechanics. F12 deliberately has no numeric multiple-opponent bonus, and this file keeps that. It gives the GM two speed tools for human opposition whose individual records are not needed (**minor NPCs** and **NPC Groups**) and one optional abstraction for larger clashes (**forces**). Combat stays one D100 check, one D20 harm roll and one reaction per round. No new die is added.
~~~~~~

### CL-C20 — Game Master/NPCs.md, original 497–497

SHA-256 (LF joined, no final newline): `7c13db95b13f9ef91149983e2c27ecb624c9f47df4ae16d005a56e1a548e2afe`

~~~~~~
**No morale statistic, no morale tracker, and no mandatory check each round.** Morale is **event-driven.**
~~~~~~

### CL-C21 — Rules and Mechanics/Property and Facilities.md, original 409–409 at `c687cdf`

SHA-256 (LF joined, no final newline): `ee7d31d5a81005bf56d5839798e2f6b3383b6e6ff7e1c49dbe880be79a7a52d3`

~~~~~~
| storage | storage unit = 50 sq ft usable floor, about 250 cubic ft stacked (P) | 62.5 | 0.5 | none | none |
~~~~~~

### CL-C22 — Rules and Mechanics/Property and Facilities.md, original 412–415 at `c687cdf`

SHA-256 (LF joined, no final newline): `a9a28cb493c1ce65a9f91691631c51e05e130c14d74485c60798fa1d952a8e39`

~~~~~~
| power | power unit = 1 kW installed for 8 operating hours (P) | 0 | 2 | electrical competency: G-071 Electrical fundamentals, SL-G-011 in disrupted-market profile temporary installations, DZ-G-047 in the no-market profile (F22D 6.4b, decision D1) | fuel, sun or flow |
| livestock | animal housed (P) | 50 | 0.5 | stock handling | feed and water (F20A) |
| residential | person housed (P) | 200 | 0 | none | none |
| transport | vehicle bay or loading position (P) | 1000 | 2 | driving or handling | fuel or draft feed |
~~~~~~

### CL-C23 — Rules and Mechanics/Property and Facilities.md, original 418–418 at `c687cdf`

SHA-256 (LF joined, no final newline): `accf27df28e8a9ee953ee81ebc43ee9bb92cbd7b4d70939801cd94660f7ad65a`

~~~~~~
Water and power have no floor-area basis: they come from infrastructure (a lined hand-dug well gives 5 water units, a small power installation 3 power units for the 3 kW example of F22D section 6.4, since one power unit is 1 kW installed). Approved units are marked; the others are proposed.
~~~~~~

### CL-C24 — Rules and Mechanics/Property and Facilities.md, original 446–447 at `c687cdf`

SHA-256 (LF joined, no final newline): `cbf249bf401232f2e93941377e8ae504addc82394f3f0fff8c025e8679d08727`

~~~~~~
## 6. Open decisions
Approve or change the floor-area densities, staffing ratios, unit definitions marked proposed (storage, power, livestock housing, residential, transport), the well and power defaults, and the minimum of one unit. Conversion of storage units to F17 stock volume and of livestock housing to F20A animals is by item volume and animal count and is not set here. The 8.4 text is not edited; its units stand.
~~~~~~

### CL-C25 — Player Resources/Player Reference Material/Rules Reference/B1-Property-Facilities.md, original 120–120 at `c687cdf`

SHA-256 (LF joined, no final newline): `d003c74867a44ba43b20be1475f79e0eee119f13f7b689b136d7457f07bdca03`

~~~~~~
**Utility need table (classified by CF-305; every cell restates Approved U17-28 text, see below):** a function needs a utility when the table says so or the facility record declares it.
~~~~~~

### CL-C26 — Player Resources/Player Reference Material/Rules Reference/B1-Property-Facilities.md, original 128–128 at `c687cdf`

SHA-256 (LF joined, no final newline): `4a6f330a538043c477ffdb3a731c0211705c1471426d41d2a888bc681c1ade9c`

~~~~~~
Each cell marked declared is a need only when the facility record states it. Residential has no default need. **Classification of the cells.** The Approved text of U17-28 states that a clinic and a food function require water and sanitation, that power is required when their facility profile declares a dependence, and that other functions declare applicable needs in their record. Every cell of the table restates that text (the "declared" cells are the "other functions declare applicable needs in their record" rule; for residential use Standard requires no routine utility bookkeeping, shortages handled under Survival), so each need shown is stated by Approved U17-28 and no cell has been found that goes beyond it. CF-305 does not enumerate cells and its Provisional class covers any function-specific requirement beyond that text; none was identified in this table. This is the aid author's reading of the source and awaits independent verification and owner confirmation (finding F-B1-05). Sanitation is a declared condition (served / not served); no sanitation function or installed units are required (a latrine pit and shelter, a sanitation system or a profile equivalent serves it); where units are recorded it can be rated like the other services.
~~~~~~

### CL-C27 — Characters/Character Sheets/Field Map.md, original at `2adf392`

SHA-256 (LF joined, no final newline): `73c3febc051ed020277867f41dfe097820361d568938f6ac5cab50414b732e01`

~~~~~~
| Debt and financing: arrears, one installment per cycle | [Economics and Trade § purchase-financing-f18b](../../Rules%20and%20Mechanics/Economics%20and%20Trade.md#purchase-financing-f18b) | CAN-011#purchase-financing-f18b | Approved | Section verified (field list read against sheet) |
~~~~~~


## CF-310 R-14 training-hour correction and CF-311 validation-scope transfer

Original lines replaced by owner-authorized corrections, from the exact branch baseline `b61e09bcca8b871b94bef17d1c107be2ea6f43fc`. Historical approvals and earlier evidence remain intact. For the R-14 numerical change, no other values or rules were authorized. Each entry preserves the entire original line group and SHA-256 over LF-joined UTF-8 text without a final newline.

### CL-C28 — Rules and Mechanics/Advancement and Training.md, original 77–77

SHA-256: `ac7f97662832bebe5d631b549199e11c630d115b0ed562302ee99bf507c3da7f`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1,600 | 2,350 |
~~~~~~

### CL-C29 — Rules and Mechanics/Advancement and Training.md, original 251–251

SHA-256: `fcc44464f8aecfd544529d9df1553b4090b59358e14aa1defb4760328fd677bf`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1600 | 2350 |
~~~~~~

### CL-C30 — Rules and Mechanics/Advancement and Training.md, original 254–254

SHA-256: `e1dcd2e1eba8d6a96b6a64cdbe00baa145048575c74e181c178c6ebe8b63a17b`

~~~~~~
Preserve the C6/C5 inversion for owner review. Skill advancement checks exclude task modifiers; failed checks consume marks; no roll farming. Attribute checks follow skill advancement. Training states planned, locked, ready, active, paused, assessment pending, completed; only active and assessment pending consume concurrent slots. Pausing preserves credit; failed assessment retains hours and requires corrective practice. Context adaptation deficits 0/5/10/15/20/25, largest only; distinct milestone reduces by at least five, normally eight active hours and demonstration or equivalent field evidence. No era stacking. Language modalities are separate projects without automatic CDR, PCP or credit multipliers. F10A everyday life and F10B failed-check evidence reuse and detailed ledger fields remain proposed; credential D3 provisional. Class ability acquisition may require a competency level or separate instruction and assessment; not every ability is a five-level competency. Detailed multiclass balance deferred.
~~~~~~

### CL-C31 — Rules and Mechanics/Advancement and Training.md, original 261–261

SHA-256: `e63b6beb4a21edd07f80b3438c195693399bfe35102b65388c643632627d0afa`

~~~~~~
Skill marks per meaningful scenario or 40 active hours; D100 above underlying, D20 quarter-band +1–4, cap99; failed attempt consumes mark. Attribute monthly checkpoint 30 days and 20 active hours evidence, GM approval, D100 above Base +1 cap100. Preserve competency hours and credit modes 1/1.25/1.5/1.75/2; C6/C5 inversion flagged. CDR concurrent capacity, not XP or currency. No duplicate credit; retain prerequisites, assessment, ledgers, downtime, adaptation and language rules. Classes and supernatural/technology abilities use shared training with explicit unlocks; no mandatory global levels or fresh creation grants.
~~~~~~

### CL-C32 — Rules and Mechanics/Advancement and Training.md, original 562–562

SHA-256: `126413a5c62fa71a32d2baee5865bee0d6c3a119dc6ee75b03186ee850cbeeba`

~~~~~~
**Approved 2026-11-26.** Open learning is an access route, not a separate hours economy or automatic competency grant. The same level-specific hour targets, including compressed complexity 6–7 levels I–IV, apply regardless of occupation, formal school, or independent learning.
~~~~~~

### CL-C33 — Rules and Mechanics/Advancement and Training.md, original 595–595

SHA-256: `959a0504604970a2fe6790b0b30e3025e03c535ff3ab1ab1a03c9b5e8658a3e2`

~~~~~~
Incremental training target at level t (I=1…V=5): U(c,t)=H(c) × 2^(t−1) for complexity 1–5. For complexity 6–7, levels I–IV use H(c) × 2^(t−2), while level V uses H(c) × 16, absent an explicit catalogue override. New H(c): complexity 1=4, 2=8, 3=16, 4=40, 5=80, 6=100, 7=180 hours. Level I–V cumulative: c1=124, c2=248, c3=496, c4=1240, c5=2480, c6=2350, c7=4230 hours. C6 levels I–V: 50/100/200/400/1600 hours. C7 levels I–V: 90/180/360/720/2880 hours. Complexity 7 full I–V requires 264.375 active days at eight actual hours/day and 2× credit (265 if rounded up). At complexity 7, level V alone is 2880 raw hours, or 1440 effective real hours with exceptional 200% credit. At 6–8 qualifying hours per active day this is 240–180 active days, not elapsed calendar days.
~~~~~~

### CL-C34 — Rules and Mechanics/Advancement and Training.md, original 1020–1020

SHA-256: `fcc44464f8aecfd544529d9df1553b4090b59358e14aa1defb4760328fd677bf`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1600 | 2350 |
~~~~~~

### CL-C35 — Rules and Mechanics/Competencies.md, original 86–86

SHA-256: `7fd6d78f15ccd3cdc5962b7d42bbff46df130ef57c5ae0ac5f48dcd9bf90e1de`

~~~~~~
Incremental effective hours by complexity and level are below. Cumulative active days assume eight actual qualifying hours daily at the exceptional 2.00× credit rate, rounded up. They are not calendar days or automatic proficiency. At 1.00×, actual training hours are twice the 2.00× case.
~~~~~~

### CL-C36 — Rules and Mechanics/Competencies.md, original 95–95

SHA-256: `3dd2d4e49b76e1d129e64834285b66ffd310fc9e9b8778d5066b5a841ff33bb6`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1600 | 2350 | 147 |
~~~~~~

### CL-C37 — Rules and Mechanics/Competencies.md, original 648–652

SHA-256: `ea41180a120e1fc1c10a722e2cdeecb3cd61aa17ab64c1114b6e79b086cbb3f6`

~~~~~~
| I | 50 | 4 | 6 | 600 | 600 | +0 |
| II | 100 | 10 | 12 | 1200 | 1800 | +5 |
| III | 200 | 22 | 24 | 2400 | 4200 | +10 |
| IV | 400 | 47 | 48 | 4800 | 9000 | +15 |
| V | 1600 | 147 | 96 | 9600 | 18600 | +20 |
~~~~~~

### CL-C38 — Player Resources/Player Reference Material/Rules Reference/A-05-Competencies.md, original 47–47

SHA-256: `3dd2d4e49b76e1d129e64834285b66ffd310fc9e9b8778d5066b5a841ff33bb6`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1600 | 2350 | 147 |
~~~~~~

### CL-C39 — Player Resources/Player Reference Material/Rules Reference/A-05-Competencies.md, original 51–51

SHA-256: `398aaaccbf42d4d5ddcaa0e95ee9512d8560c53faf602bf7eb03cdb68311d048`

~~~~~~
*Tables reproduced exactly as the rule states them. Note for the verifier: the complexity 6 step-V hours (1600) and totals (2350) are not proportional to complexity 5 (2480 total); the rule is not changed here (finding R-14).*
~~~~~~

### CL-C40 — Player Resources/Player Reference Material/Rules Reference/A-05-Competencies.md, original 111–115

SHA-256: `ea41180a120e1fc1c10a722e2cdeecb3cd61aa17ab64c1114b6e79b086cbb3f6`

~~~~~~
| I | 50 | 4 | 6 | 600 | 600 | +0 |
| II | 100 | 10 | 12 | 1200 | 1800 | +5 |
| III | 200 | 22 | 24 | 2400 | 4200 | +10 |
| IV | 400 | 47 | 48 | 4800 | 9000 | +15 |
| V | 1600 | 147 | 96 | 9600 | 18600 | +20 |
~~~~~~

### CL-C41 — Player Resources/Player Reference Material/Rules Reference/A-08-Advancement-and-Training.md, original 67–67

SHA-256: `d7670667eabfd5555ce8c1cdba03abdb0d3f74af74db1c7b1d01e75946dffeb2`

~~~~~~
**Base hours (U(c,t)):** for complexity 1 to 5, incremental target at level t (I = 1 to V = 5) = H(c) × 2^(t−1); for complexity 6 and 7, levels I to IV use H(c) × 2^(t−2) and level V uses H(c) × 16. H: c1 = 4, c2 = 8, c3 = 16, c4 = 40, c5 = 80, c6 = 100, c7 = 180. The C6/C5 inversion (complexity 6 hours lower than complexity 5 at early levels) is flagged for owner review and preserved as written.
~~~~~~

### CL-C42 — Player Resources/Player Reference Material/Rules Reference/A-08-Advancement-and-Training.md, original 75–75

SHA-256: `fcc44464f8aecfd544529d9df1553b4090b59358e14aa1defb4760328fd677bf`

~~~~~~
| 6 | 50 | 100 | 200 | 400 | 1600 | 2350 |
~~~~~~

### CL-C43 — Rules and Mechanics/Character Creation.md, original 468–468

SHA-256: `00f6dcf9b43de671e82561ff8b14ee81fa1ac87e583a3bb91c87f61b31e8844e`

~~~~~~
**Ruleset version (author decision D-P3-01, 2026-12-14).** The ruleset version is the authoritative rules revision date in YYYY-MM-DD format. **Current rules revision date: 2026-12-25.** (Date of the last owner-approved mechanical rules change: BAL-01 to BAL-08 (CF-308), 2026-12-25, amending three skill defaults and clarifying the existing resolution and competency rules; preceding it, the E18-M2 campaign arcs and adventure patterns implementation, 2026-12-25 (CF-268, CF-269; accepted CF-295, commit `f909469`); the approved mechanical changes of 2026-12-25 before it (Waves 5 to 10 and the supplementary track) and the E01 species, ancestry and physiology implementation of 2026-12-24 (CF-168) are earlier. The approved rules changes of 2026-12-24 (U18 to U21 and E03 Part 1) had not updated this date, finding F13; an earlier recorded date, 2026-12-20, was the U17 construction, agriculture and property implementation, Cindrix commit `7fbe156`; calibration pending F36. The previous entry, 2026-12-18, recorded the OD-30 universal synchronization and was stale after the U01 to U17 approvals of 2026-12-20; corrected under IS-010. The organizational integration of 2026-12-22, the remediation edits that restore or reclassify existing text, and the Closing Package 1 and Closing Package 2 classification and wording corrections (CF-304, CF-305) are not mechanical revisions and do not change this date.) Update this date whenever an approved rules change is made.
~~~~~~

### CL-C44 — AGENTS.md, original 53–53

SHA-256: `ea3434add4dac22e25d4484ce552ed7f7c0a98fcee7f065ca2605bc368c17d11`

~~~~~~
Human playtesting and physical print testing must be distinguished from agent verification. Never claim unperformed tests. Publication requires the approved tabletop validation gate. Foundation v1.0 acceptance excludes human playtesting and setting-specific calibration under the owner's 2026-12-25 decision; these remain derived-game requirements. Credit existing accepted verification and check only genuine outstanding requirements.
~~~~~~

### CL-C45 — AGENTS.md, original 133–133

SHA-256: `5d23132d2356c422d02d4281ff3cfafa3525834c2cec04b1282c7195edbc1e4a`

~~~~~~
- Human playtesting and setting-specific numerical calibration belong to derived-game validation; applicable universal mechanical checks and paper-play usability remain Foundation validation activities.
~~~~~~

### CL-C46 — Governance/AUDIT-AND-VALIDATION-PROTOCOLS.md, original 10–10

SHA-256: `694c6a012b16cd703e5f0ed9a5860d052903554348a3a50d1ec0294a49aecdb6`

~~~~~~
Verification evidence is recorded in Validation/ (Mechanical Verification, Playtesting, Release Acceptance). The existing playtest package is Game Master/Human Playtest.md; retain it for derived-game use. As directed by the owner (CF-309), human playtesting and setting-dependent calibration are not Foundation acceptance gates. No human playtest has been recorded. Applicable universal desk validation and targeted mechanical balance checks still apply.
~~~~~~

### CL-C47 — Governance/TEMPLATE-MAINTENANCE.md, original 16–16

SHA-256: `7e717d73c6d08b54ce3c3d017eb71339312e9fe222a3bf87c175b89f3ce18eef`

~~~~~~
Foundation v1.0 acceptance requires, at minimum: completion of the outstanding mechanical development packages; the Roadmap Phase 5 validation (including cross-system integration verification); applicable mechanical verification and targeted calibration of universal rules, crediting existing accepted evidence; satisfaction of the adapted acceptance checklist, including the requirement that Blackbox-specific setting material does not become active default content in derived games; and the owner's explicit acceptance. Do not certify the Foundation as fully playtested, mechanically balanced or release-ready without satisfying the applicable acceptance requirements. Human playtesting and setting-specific calibration are required in derived-game development, not Foundation acceptance. This owner decision of 2026-12-25 supersedes the previous Foundation human playtesting gate; no unperformed testing is represented as complete. GitHub template status remains disabled until that acceptance.
~~~~~~

### CL-C48 — Governance/PUBLICATION-STANDARDS.md, original 2–2

SHA-256: `6c90b860d495f436f8ee360d2d6ef5fe774f3ed207831a9e3a966c29a23a14b6`

~~~~~~
Publication begins only after approved comprehensive tabletop validation. Freeze the approved baseline; corrections require documented reason, authorization, impact assessment and targeted verification. Reconcile manuscripts, references and character sheets against canon; check audience boundaries, accessibility, layout and rights. Record artwork, licensed material and relevant AI-generated asset provenance. Do not claim physical print or human playtesting without evidence.
~~~~~~

### CL-C49 — Validation/TEMPLATE-ACCEPTANCE-CHECKLIST.md, original 41–41

SHA-256: `6127b87ed3d44e85a78f77536a47d5b49d4904a2d65ca74cdf20b7b6f0c4f044`

~~~~~~
- Universal mechanical desk checks and applicable targeted balance/calibration evidence; setting-dependent economic, construction and other game-specific calibration belong to derived games (CF-309). Physical print/readability and onboarding checks remain separately identified; do not assert they were performed.
~~~~~~

### CL-C50 — Validation/README.md, original 17–17

SHA-256: `21cc7257f53300764b9294a544d5adbe8dc25ac53d01e92db4f1a32531235017`

~~~~~~
Before the Foundation is declared ready for use, the Roadmap requires verification that there are: no active dependencies on Blackbox-specific content; no missing foundational mechanics; no contradictory or duplicated mechanical authorities; no broken internal references; compatibility between mandatory and optional modules; preservation of existing approved decisions; clear separation of approved and proposed mechanics; mechanical desk validation and applicable universal balance checks; and version control and inheritance procedures. Human playtesting and setting-dependent calibration are transferred to derived games (CF-309). Credit existing evidence and consult the current Development Register and Consolidated Closing Checklist for outstanding items. The acceptance requirements are in [Template Maintenance](../Governance/TEMPLATE-MAINTENANCE.md).
~~~~~~

### CL-C51 — Templates/PHASE-4-PRODUCTION-STANDARD.md, original 39–39

SHA-256: `f353ebb74ff9f63423c14bc336221962232ab1eb2ef4e6c0670d1e4e8005f334`

~~~~~~
- Minimum body text: 9 pt for screen inserts and 10 pt for other ordinary sheets (a proposed working minimum, subject to physical validation). **Character sheets: 9 pt is the owner-approved PROVISIONAL working minimum** (owner decision 2026-12-25, CF-307), subject to physical readability and usability testing; the 10 pt figure does not apply to the character sheets. Never shrink below the applicable minimum to fit; split or reduce content instead, and never silently drop an approved field. Explicit units. Descriptive headings. Repeat table headings on continuation pages.
~~~~~~

### CL-C52 — Templates/PHASE-4-PRODUCTION-STANDARD.md, original 44–44

SHA-256: `3f46a37fe567f655ad9316e2243b5adc8804c8ce65f200785c0a4888b5dc49e2`

~~~~~~
- Digital checks (link integrity, reference resolution, value comparison with sources, page-fit render) may be performed and reported. Physical print, insertion, fit, margin, printer compatibility, readability under ordinary lighting, human playtest, user accessibility testing and calibration are **not** performed and must never be claimed.
~~~~~~
