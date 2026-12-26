# Rules Reference Coverage — Part B2

```
Aid: Rules Reference coverage record, part B2 | Kind: coverage record
Audience: Shared (verification evidence; contains no GM-only content)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: Development/CANON-RULE-LEVEL-INDEX.md (rule-level sections, audience and status) and Templates/PHASE-4-PRODUCTION-STANDARD.md
Modules required: not applicable (evidence record)
Status classes shown: Approved | Mixed | Provisional | Unresolved | Proposed | Superseded (as the Index records them)
This record is derived self-verification. It is not independent verification and not owner acceptance.
```

## 1. Scope and method
Part B2 of the Rules Reference covers 23 rule files (species through campaign profiles, plus Optional Rules and the Game-specific mechanical extensions pointer). For each file, every operative section listed in the [Canon Rule-Level Index](../../../Development/CANON-RULE-LEVEL-INDEX.md) is classed **included** (condensed in the named aid), **pointer-only** (named, with a link to the source, content not reproduced) or **excluded** (with reason). Audience comes from the Index: sections it marks GM-only are **excluded and listed as "GM-only, covered by RR-B3"**. The Index itself omits examples, acceptance records, interfaces, exceptions and scenario tests; where an Index row is nevertheless an example, illustration, test or acceptance section it is classed excluded here.

## 2. Coverage by file

| CAN | Source file | Aid | Operative sections | Included | Pointer-only | Excluded |
|---|---|---|---|---|---|---|
| CAN-057 | Abilities and Talents | B2-03 | 49 | 44 | 0 | 5 |
| CAN-058 | Species and Physiology | B2-01 | 42 | 40 | 0 | 2 |
| CAN-059 | Classes and Specializations | B2-02 | 14 | 14 | 0 | 0 |
| CAN-060 | Magic | B2-04 | 18 | 16 | 0 | 2 |
| CAN-064 | Rituals and Enchantment | B2-05 | 17 | 17 | 0 | 0 |
| CAN-065 | Divine and Supernatural Abilities | B2-06 | 8 | 8 | 0 | 0 |
| CAN-066 | Psychic Abilities | B2-07 | 7 | 7 | 0 | 0 |
| CAN-067 | Summoning and Transformation | B2-08 | 16 | 16 | 0 | 0 |
| CAN-068 | Alchemy Curses and Corruption | B2-09 | 9 | 9 | 0 | 0 |
| CAN-087 | Dreams and Altered States | B2-10 | 6 | 5 | 0 | 1 |
| CAN-070 | Technology | B2-11 | 13 | 13 | 0 | 0 |
| CAN-077 | Augmentation | B2-12 | 9 | 9 | 0 | 0 |
| CAN-074 | Mounts and Companions | B2-13 | 7 | 7 | 0 | 0 |
| CAN-086 | Lifepath | B2-14 | 6 | 6 | 0 | 0 |
| CAN-080 | Religion and Belief | B2-15 | 7 | 7 | 0 | 0 |
| CAN-083 | Personal Life | B2-16 | 14 | 13 | 0 | 1 |
| CAN-079 | Institutions and Membership | B2-17 | 13 | 13 | 0 | 0 |
| CAN-081 | Information and World Activity | B2-18 | 17 | 17 | 0 | 0 |
| CAN-082 | Commercial Enterprises | B2-19 | 8 | 8 | 0 | 0 |
| CAN-012 | Factions and Followers | B2-20 | 19 | 10 | 9 | 0 |
| CAN-029 | World Simulation | B2-21 | 17 | 17 | 0 | 0 |
| CAN-097 | Campaign Profiles | B2-22 | 34 | 34 | 0 | 0 |
| CAN-020 | Optional Rules | B2-23 | 72 | 40 | 29 | 3 |
| **Total** | 23 files | | **422** | **370** | **38** | **14** |

Aids B2-00 (module configuration and selection, derived from the Optional Rules module configuration table) and B2-24 (Game-specific mechanical extensions, pointer only; the source folder holds only its README and no operative content) have no Index rows of their own. B2-00 carries 100 module-table rows' worth of data: all 28 B2-scope module rows verbatim and the remainder by ID in B2-23.

## 3. Findings (exact issues only; status after the CP2 rejection-correction round in section 6)
1. **Factions and Followers: nine F23 sections Unresolved in the Index while the file and Optional Rules state approval.** Index rows CAN-012#factions-and-followers, #f23-factions-and-organizations, #faction-record, #standing, #independent-actions, #territory-and-influence-u18-05, #faction-projects-u18-07, #change-and-continuity and #factions-and-other-rules are Unresolved (basis N). The file's own text states U18-05 to U18-08 owner-approved (CF-056, 2026-12-24); the Optional Rules module row F23-CLOCK is "Approved (U18-07)" and the F28.7 matrix treats U18-05 as approved. B2-20 Part A is therefore **pointer-only** and labelled [UNRESOLVED: see Findings]. The conflict needs an owner or Index ruling; this aid does not resolve it.
2. **Sections cited in the source and used by the aids that have no Index row.** The Index omits interfaces, examples, scenario tests, acceptance, and also several "records and sheets" sections. The aids cite these as `CAN-nnn §N (no Index row)` in 36 places: CAN-057 §16; CAN-059 §11, §12, §13, §14; CAN-060 §13, §14; CAN-064 §8, §19; CAN-065 §8, §9; CAN-066 §7, §8; CAN-067 §8, §18; CAN-068 §5, §6, §7, §10, §11; CAN-070 §6, §7, §15; CAN-074 §7, §8; CAN-077 §7, §8; CAN-079 §6; CAN-080 §6, §7; CAN-081 §18; CAN-082 §7; CAN-086 §6, §7; CAN-087 §5, §6. Whether the "records and sheets" and "interfaces" sections are operative (and so should have rows) is an Index question.
3. **Mixed flags with no marker at the listed line (candidate false positives, 8).** The Index note lists a source line that contains none of (P), Proposed, Provisional, Superseded or a working-default statement: CAN-058#83 (line 182), CAN-058#19 (364), CAN-064#13 (123), CAN-083#57 (135), CAN-081#11-scope-and-ownership-part-2 (165), CAN-020#invariants-dependencies-and-records (356), CAN-020#invariants-and-approved-calibration (441), CAN-020#f27-and-f28--homebrew-dependencies-at-the-table (905). The likely trigger is the words "unapproved", "not approved" or "approved". The aids treat these sections as Approved and mark only provisions that carry a marker in the source. No source text changed.
4. **Superseded passage.** CAN-020#u17-33--superseded-f286-wording-relocated-historical-not-operative is Superseded; excluded (B2-23). The operative U17-33 corrections are pointer-only.
5. **Species and Physiology section 17** (CAN-058#17) is an arithmetic check of existing rules with worked numbers; excluded as non-normative; its numbers are not carried into B2-01.
6. **F23A command-limit and pay wording sits in an Approved-with-working-defaults file.** The Index lists F23A as Mixed with marked provisions at lines 126 and 130; the source states every F23A number is an approved working default requiring playtest. B2-20 labels the command limit, ratios, hazard, starting standings and +4/−6 thresholds [PROVISIONAL].
7. **GM-only passages.** Index rows with audience other than Shared in scope: CAN-020#rules-every-anomaly-follows (Shared*, GM-only lines 80–105) and CAN-020#template-f25-dossier-existing-rules-only (GM). Excluded: **GM-only, covered by RR-B3**. Hidden faction objectives, faction-to-faction standing entries, hidden standing, secret assets and GM-only world-list lines are referred to as rules only and listed as **GM-only, covered by RR-B3** where they occur (B2-20, B2-21).
No other discrepancy between the source and the aids was found by the checks below.

## 4. Checks run
| Check | Result |
|---|---|
| Header block (Aid, Kind, Audience, Foundation baseline, Aid revision, Controlling rules, Modules required / Excluded when module disabled, Status classes, "It is not rules authority") | present in all 25 B2 aids (B2-00 to B2-24); 25 of 25 |
| "Modules required" line | 25 of 25 |
| Relative links resolved by a throwaway script kept outside the repository (file existence and heading or anchor targets, GitHub slugs) | 130 links, 0 broken |
| Qualified references `CAN-nnn#anchor` checked against the Index | all references now resolve to an Index row or are written as `CAN-nnn §N (no Index row)` (36, finding 2); 0 unresolved anchors |
| Number-by-number pass, aid to source: every numeric token in each aid (outside header block, links and reference ids) searched in its owning source file | 1,347 tokens checked, 1,345 found in the source; the 2 not found are identifiers, not values (`00` in "B2-00", `097` in "CAN-097"). 0 unmatched values |
| Number-by-number pass, source to aid: numeric tokens in normative source sections (examples, scenarios, acceptance, judgment, interfaces and the source note excluded) searched in the aid | remaining unmatched tokens reviewed: section numbers (for example 4.1, 12.3), decision and change identifiers (CF-nnn, E03-D01, RD-nnn, binding clarification numbers), dates and the Species section 17 checks, the worked examples that are excluded (for example Copper Lane Society 90/60/30), and one pointer-only block; no unmatched outcome-altering rule value was found in the files reviewed |
| Module-table values in B2-00 | generated verbatim from the 100 rows (12 columns, 0 malformed rows); links rewritten to relative form and re-checked |
| Provisional and Proposed labelling | marked provisions carry **[PROVISIONAL]** (F23A numbers, F24 indicator words 0–6, F28A and F28B values); Proposed module rows are listed only as unavailable; Unresolved F23 sections labelled [UNRESOLVED: see Findings] |
| Excluded when module disabled | stated in each aid's "Modules required" line; selection logic in B2-00 |
| Git state | no git command that changes state was run; no existing file modified |

## 5. Section-by-section disposition

Columns: qualified reference | section | Index status | disposition | aid / note. Dispositions of *included* rows with no note are condensed in the aid named in Section 2 for that file.


### CAN-057 Abilities and Talents (B2-03)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-057#abilities-and-talents | Abilities and Talents | Approved | included | B2-03 |
| CAN-057#part-1-universal-ability-framework-e03-m1 | Part 1. Universal Ability Framework (E03-M1) | Approved | included | B2-03 |
| CAN-057#1-what-part-1-owns-and-what-it-does-not-e03-d01 | 1. What Part 1 owns, and what it does not (E03-D01) | Approved | included | B2-03 |
| CAN-057#2-module-status-and-switching-e03-d02 | 2. Module status and switching (E03-D02) | Approved | included | B2-03 |
| CAN-057#3-what-an-ability-is-and-when-a-record-is-required-e03-d03 | 3. What an ability is, and when a record is required (E03-D03) | Approved | included | B2-03 |
| CAN-057#4-the-ability-record-e03-d04-rd-005 | 4. The ability record (E03-D04, RD-005) | Approved | included | B2-03 |
| CAN-057#41-the-twenty-five-fields | 4.1 The twenty-five fields | Approved | included | B2-03 |
| CAN-057#42-required-content-inside-existing-fields | 4.2 Required content inside existing fields | Approved | included | B2-03 |
| CAN-057#43-the-five-activation-classifications | 4.3 The five activation classifications | Approved | included | B2-03 |
| CAN-057#44-development-record-and-table-reference | 4.4 Development record and table reference | Approved | included | B2-03 |
| CAN-057#5-using-an-ability-one-sequence-e03-d05 | 5. Using an ability: one sequence (E03-D05) | Approved | included | B2-03 |
| CAN-057#6-action-economy-and-action-exceptions-e03-d06-rd-011 | 6. Action economy and action exceptions (E03-D06, RD-011) | Mixed | included | B2-03 |
| CAN-057#7-costs-and-resource-consumption-e03-d07-rd-012-rd-013-rd-022 | 7. Costs and resource consumption (E03-D07, RD-012, RD-013, RD-022) | Approved | included | B2-03 |
| CAN-057#8-duration-sustained-effects-maintenance-and-interruption-e03-d08-e03-d09-rd-021 | 8. Duration, sustained effects, maintenance and interruption (E03-D08, E03-D09, RD-021) | Approved | included | B2-03 |
| CAN-057#81-the-lifecycle | 8.1 The lifecycle | Approved | included | B2-03 |
| CAN-057#82-maintenance | 8.2 Maintenance | Approved | included | B2-03 |
| CAN-057#83-interruption-suspension-termination | 8.3 Interruption, suspension, termination | Approved | included | B2-03 |
| CAN-057#84-capacity-of-sustained-effects-clarification-2 | 8.4 Capacity of sustained effects (clarification 2) | Approved | included | B2-03 |
| CAN-057#9-stacking-and-overlap-e03-d10-rd-005 | 9. Stacking and overlap (E03-D10, RD-005) | Approved | included | B2-03 |
| CAN-057#91-the-eight-interaction-questions | 9.1 The eight interaction questions | Approved | included | B2-03 |
| CAN-057#92-existing-limits-come-first-clarification-3 | 9.2 Existing limits come first (clarification 3) | Approved | included | B2-03 |
| CAN-057#93-new-conditions | 9.3 New conditions | Approved | included | B2-03 |
| CAN-057#94-penalty-channels-corrected-by-the-owners-final-correction-2 | 9.4 Penalty channels (corrected by the owner's final correction 2) | Approved | included | B2-03 |
| CAN-057#10-resistance-immunity-vulnerability-and-protection-e03-d11-rd-014-e01-d10 | 10. Resistance, immunity, vulnerability and protection (E03-D11, RD-014, E01-D10) | Approved | included | B2-03 |
| CAN-057#101-two-different-things | 10.1 Two different things | Approved | included | B2-03 |
| CAN-057#102-the-record-names-an-existing-resistance-procedure | 10.2 The record names an existing resistance procedure | Approved | included | B2-03 |
| CAN-057#103-when-no-adequate-approved-procedure-exists-corrected-by-the-owners-final-correction-3 | 10.3 When no adequate approved procedure exists (corrected by the owner's final correction | Approved | included | B2-03 |
| CAN-057#104-protection-immunity-and-vulnerability-e01-d10 | 10.4 Protection, immunity and vulnerability (E01-D10) | Approved | included | B2-03 |
| CAN-057#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6 | 10.5 The shared resistance procedure (approved extension, CF-172; binding clarification 6) | Approved | included | B2-03 |
| CAN-057#11-counteracting-suppression-and-dispelling-e03-d12-rd-014 | 11. Counteracting, suppression and dispelling (E03-D12, RD-014) | Mixed | included | B2-03 |
| CAN-057#12-access-acquisition-and-prerequisites-e03-d13-rd-018-rd-019 | 12. Access, acquisition and prerequisites (E03-D13, RD-018, RD-019) | Approved | included | B2-03 |
| CAN-057#121-five-distinct-gates | 12.1 Five distinct gates | Approved | included | B2-03 |
| CAN-057#122-acquisition-uses-the-existing-rules | 12.2 Acquisition uses the existing rules | Approved | included | B2-03 |
| CAN-057#123-continuing-requirements-and-temporary-inability | 12.3 Continuing requirements and temporary inability | Approved | included | B2-03 |
| CAN-057#124-duplicate-acquisition | 12.4 Duplicate acquisition | Mixed | included | B2-03 |
| CAN-057#13-balance-review-e03-d14-rd-012 | 13. Balance review (E03-D14, RD-012) | Approved | included | B2-03 |
| CAN-057#14-records-on-character-sheets-and-for-the-gm-e03-d15 | 14. Records on character sheets and for the GM (E03-D15) | Approved | included | B2-03 |
| CAN-057#15-profiles-presets-and-module-changes-e03-d16-rd-018 | 15. Profiles, presets and module changes (E03-D16, RD-018) | Approved | included | B2-03 |
| CAN-057#161-four-compact-records-across-genres | 16.1 Four compact records across genres | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-057#161a-complete-illustrative-record-and-its-table-reference-non-normative-owner-correction-1 | 16.1A Complete illustrative record and its table reference (non-normative; owner correctio | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-057#162-two-further-examples | 16.2 Two further examples | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-057#163-fit-tests-for-other-domains-sentences-that-must-remain-true | 16.3 Fit tests for other domains (sentences that must remain true) | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-057#164-scenario-tests | 16.4 Scenario tests | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-057#part-2-talents-traits-advantages-and-disadvantages-e03-m2 | Part 2. Talents, traits, advantages and disadvantages (E03-M2) | Approved | included | B2-03 |
| CAN-057#17-the-four-words-e03-m2-d01 | 17. The four words (E03-M2-D01) | Approved | included | B2-03 |
| CAN-057#18-talents-e03-m2-d02-d05 | 18. Talents (E03-M2-D02, D05) | Approved | included | B2-03 |
| CAN-057#19-disadvantages-e03-m2-d03-d04-d08 | 19. Disadvantages (E03-M2-D03, D04, D08) | Approved | included | B2-03 |
| CAN-057#20-changing-replacing-and-losing-e03-m2-d06 | 20. Changing, replacing and losing (E03-M2-D06) | Approved | included | B2-03 |
| CAN-057#21-switches-and-independence-e03-m2-d07-binding-clarification-2 | 21. Switches and independence (E03-M2-D07, binding clarification 2) | Approved | included | B2-03 |

### CAN-058 Species and Physiology (B2-01)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-058#species-and-physiology | Species and Physiology | Approved | included | B2-01 |
| CAN-058#1-scope-and-ownership-e01-d01 | 1. Scope and ownership (E01-D01) | Approved | included | B2-01 |
| CAN-058#2-module-status-and-switching-e01-d02 | 2. Module status and switching (E01-D02) | Approved | included | B2-01 |
| CAN-058#3-three-terms-kept-apart-e01-d03 | 3. Three terms, kept apart (E01-D03) | Approved | included | B2-01 |
| CAN-058#4-the-species-profile-e01-d04 | 4. The species profile (E01-D04) | Approved | included | B2-01 |
| CAN-058#41-one-principle-write-only-differences | 4.1 One principle: write only differences | Approved | included | B2-01 |
| CAN-058#42-the-lines | 4.2 The lines | Approved | included | B2-01 |
| CAN-058#43-identity-and-records | 4.3 Identity and records | Approved | included | B2-01 |
| CAN-058#5-attributes-e01-d05-e01-d06 | 5. Attributes (E01-D05, E01-D06) | Approved | included | B2-01 |
| CAN-058#51-changes-sum-to-zero | 5.1 Changes sum to zero | Approved | included | B2-01 |
| CAN-058#52-tighter-limits-only | 5.2 Tighter limits only | Approved | included | B2-01 |
| CAN-058#6-no-skills-competencies-or-languages-e01-d07 | 6. No skills, competencies or languages (E01-D07) | Approved | included | B2-01 |
| CAN-058#7-innate-abilities-e01-d08-owner-clarification | 7. Innate abilities (E01-D08; owner clarification) | Approved | included | B2-01 |
| CAN-058#71-one-framework | 7.1 One framework | Approved | included | B2-01 |
| CAN-058#72-profile-line-or-ability-record-state-it-once | 7.2 Profile line or ability record: state it once | Approved | included | B2-01 |
| CAN-058#73-balance-the-whole-package-with-no-point-price | 7.3 Balance: the whole package, with no point price | Approved | included | B2-01 |
| CAN-058#8-physiological-needs-e01-d09-owner-clarification | 8. Physiological needs (E01-D09; owner clarification) | Approved | included | B2-01 |
| CAN-058#81-three-classes-for-every-need | 8.1 Three classes for every need | Approved | included | B2-01 |
| CAN-058#82-the-needs-and-what-each-class-does | 8.2 The needs, and what each class does | Approved | included | B2-01 |
| CAN-058#83-no-unintended-recovery-advantage-finding-f05-ij-01-as-clarified-by-the-owner | 8.3 No unintended recovery advantage (finding F05; IJ-01 as clarified by the owner) | Approved | included | B2-01 |
| CAN-058#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification | 9. Natural armor, resistance, immunity and vulnerability (E01-D10; owner clarification) | Approved | included | B2-01 |
| CAN-058#91-natural-protection-is-armor | 9.1 Natural protection is armor | Mixed | included | B2-01 |
| CAN-058#92-vulnerability | 9.2 Vulnerability | Approved | included | B2-01 |
| CAN-058#93-resistance-checks-are-separate | 9.3 Resistance checks are separate | Approved | included | B2-01 |
| CAN-058#94-immunity | 9.4 Immunity | Approved | included | B2-01 |
| CAN-058#95-sources-and-boundaries | 9.5 Sources and boundaries | Approved | included | B2-01 |
| CAN-058#10-natural-attacks-and-unusual-limbs-e01-d11 | 10. Natural attacks and unusual limbs (E01-D11) | Approved | included | B2-01 |
| CAN-058#11-size-e01-d12 | 11. Size (E01-D12) | Approved | included | B2-01 |
| CAN-058#12-natural-movement-and-special-senses-e01-d13-owner-clarification | 12. Natural movement and special senses (E01-D13; owner clarification) | Approved | included | B2-01 |
| CAN-058#121-movement | 12.1 Movement | Approved | included | B2-01 |
| CAN-058#122-senses | 12.2 Senses | Approved | included | B2-01 |
| CAN-058#13-mixed-ancestry-e01-d14 | 13. Mixed ancestry (E01-D14) | Mixed | included | B2-01 |
| CAN-058#14-life-stages-and-age-e01-d15-e01-d16 | 14. Life stages and age (E01-D15, E01-D16) | Approved | included | B2-01 |
| CAN-058#141-mapping-other-lifespans-d15 | 14.1 Mapping other lifespans (D15) | Approved | included | B2-01 |
| CAN-058#142-aging-during-play-and-beings-that-never-age-d16 | 14.2 Aging during play, and beings that never age (D16) | Mixed | included | B2-01 |
| CAN-058#15-recording-at-creation-e01-d17 | 15. Recording at creation (E01-D17) | Approved | included | B2-01 |
| CAN-058#151-one-added-step | 15.1 One added step | Approved | included | B2-01 |
| CAN-058#152-fields-the-module-owns | 15.2 Fields the module owns | Approved | included | B2-01 |
| CAN-058#16-dependencies-and-boundaries | 16. Dependencies and boundaries | Approved | included | B2-01 |
| CAN-058#17-checks-of-the-existing-rules-arithmetic-only-not-species-values | 17. Checks of the existing rules (arithmetic only; not species values) | Approved | excluded | Arithmetic checks of existing rules (not species values); restate no rule |
| CAN-058#18-blank-profile-copy-only-the-lines-that-change | 18. Blank profile (copy only the lines that change) | Approved | included | B2-01 |
| CAN-058#19-three-illustrations-non-normative-no-values-approved | 19. Three illustrations (non-normative; no values approved) | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |

### CAN-059 Classes and Specializations (B2-02)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-059#classes-and-specializations | Classes and Specializations | Approved | included | B2-02 |
| CAN-059#1-scope-and-ownership-e02-m1 | 1. Scope and ownership (E02-M1) | Approved | included | B2-02 |
| CAN-059#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-02 |
| CAN-059#3-class-subclass-and-specialization-binding-clarification-4 | 3. Class, subclass and specialization (binding clarification 4) | Approved | included | B2-02 |
| CAN-059#4-pathways-and-the-100-point-background-allocation-e02-m1-d01-binding-clarification-3 | 4. Pathways and the 100-point background allocation (E02-M1-D01, binding clarification 3) | Approved | included | B2-02 |
| CAN-059#5-the-class-record-e02-m1 | 5. The class record (E02-M1) | Approved | included | B2-02 |
| CAN-059#6-how-a-class-unlocks-abilities-e02-m1-d02 | 6. How a class unlocks abilities (E02-M1-D02) | Approved | included | B2-02 |
| CAN-059#7-joining-leaving-and-combining-e02-m1-d03 | 7. Joining, leaving and combining (E02-M1-D03) | Approved | included | B2-02 |
| CAN-059#71-joining | 7.1 Joining | Approved | included | B2-02 |
| CAN-059#72-combining-classes | 7.2 Combining classes | Approved | included | B2-02 |
| CAN-059#73-leaving | 7.3 Leaving | Approved | included | B2-02 |
| CAN-059#8-obligations-e02-m1-d03 | 8. Obligations (E02-M1-D03) | Approved | included | B2-02 |
| CAN-059#9-subclasses-and-specializations-in-play | 9. Subclasses and specializations in play | Approved | included | B2-02 |
| CAN-059#10-starting-experience-e02-m1-d04-rd-010 | 10. Starting experience (E02-M1-D04, RD-010) | Approved | included | B2-02 |

### CAN-060 Magic (B2-04)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-060#magic-and-spellcasting | Magic and Spellcasting | Approved | included | B2-04 |
| CAN-060#1-scope-and-ownership-e04-m1 | 1. Scope and ownership (E04-M1) | Approved | included | B2-04 |
| CAN-060#2-module-status-and-switching-rd-013-item-1 | 2. Module status and switching (RD-013 item 1) | Approved | included | B2-04 |
| CAN-060#3-the-paradigm-record-rd-013-items-2-to-5 | 3. The paradigm record (RD-013 items 2 to 5) | Approved | included | B2-04 |
| CAN-060#4-a-spell-is-an-ability-record | 4. A spell is an ability record | Approved | included | B2-04 |
| CAN-060#5-casting-one-procedure-rd-013-item-7 | 5. Casting: one procedure (RD-013 item 7) | Approved | included | B2-04 |
| CAN-060#6-learning-magic-rd-013-item-5 | 6. Learning magic (RD-013 item 5) | Approved | included | B2-04 |
| CAN-060#7-cost-e04-m1-d01-binding-clarification-5 | 7. Cost (E04-M1-D01, binding clarification 5) | Approved | included | B2-04 |
| CAN-060#8-resistance-e04-m1-d02-binding-clarification-6 | 8. Resistance (E04-M1-D02, binding clarification 6) | Approved | included | B2-04 |
| CAN-060#9-healing-limits-e04-m1-d03 | 9. Healing limits (E04-M1-D03) | Approved | included | B2-04 |
| CAN-060#10-several-paradigms-improvisation-and-counteraction | 10. Several paradigms, improvisation and counteraction | Approved | included | B2-04 |
| CAN-060#11-magical-skills-e04-m1-d04 | 11. Magical skills (E04-M1-D04) | Approved | included | B2-04 |
| CAN-060#12-balance-rd-013-item-12 | 12. Balance (RD-013 item 12) | Approved | included | B2-04 |
| CAN-060#17-supernatural-travel-e04-m2-d01 | 17. Supernatural travel (E04-M2-D01) | Approved | included | B2-04 |
| CAN-060#171-the-record-a-travel-outcome-stated-in-effect | 17.1 The record: a travel outcome stated in Effect | Approved | included | B2-04 |
| CAN-060#172-limits | 17.2 Limits | Approved | included | B2-04 |
| CAN-060#173-examples-non-normative-they-approve-nothing | 17.3 Examples (non-normative; they approve nothing) | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-060#174-scenario-tests-that-must-remain-true | 17.4 Scenario tests that must remain true | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |

### CAN-064 Rituals and Enchantment (B2-05)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-064#rituals-and-enchantment | Rituals and Enchantment | Approved | included | B2-05 |
| CAN-064#part-1-rituals-e05-m1 | Part 1. Rituals (E05-M1) | Approved | included | B2-05 |
| CAN-064#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-05 |
| CAN-064#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-05 |
| CAN-064#3-a-ritual-is-an-ability-record-plus-one-upt-project-e05-m1-d01 | 3. A ritual is an ability record plus one UPT project (E05-M1-D01) | Approved | included | B2-05 |
| CAN-064#4-running-the-project | 4. Running the project | Approved | included | B2-05 |
| CAN-064#5-interruption-lost-lead-replacement-and-completion | 5. Interruption, lost lead, replacement and completion | Approved | included | B2-05 |
| CAN-064#6-resources | 6. Resources | Approved | included | B2-05 |
| CAN-064#7-a-ritual-stays-inside-its-paradigm-e05-m1-d02 | 7. A ritual stays inside its paradigm (E05-M1-D02) | Approved | included | B2-05 |
| CAN-064#part-2-enchantment-e05-m2 | Part 2. Enchantment (E05-M2) | Approved | included | B2-05 |
| CAN-064#12-scope-and-ownership | 12. Scope and ownership | Approved | included | B2-05 |
| CAN-064#13-the-enchantment-record-e05-m2-d01 | 13. The enchantment record (E05-M2-D01) | Approved | included | B2-05 |
| CAN-064#14-charges-recharge-and-stored-abilities-e05-m2-d02 | 14. Charges, recharge and stored abilities (E05-M2-D02) | Approved | included | B2-05 |
| CAN-064#15-host-damage-and-enchantment-damage-e05-m2-d03-binding-clarification-16 | 15. Host damage and enchantment damage (E05-M2-D03, binding clarification 16) | Approved | included | B2-05 |
| CAN-064#16-breaking-removing-and-transferring-e05-m2-d03 | 16. Breaking, removing and transferring (E05-M2-D03) | Approved | included | B2-05 |
| CAN-064#17-identifying-an-enchantment-e05-m2-d03 | 17. Identifying an enchantment (E05-M2-D03) | Approved | included | B2-05 |
| CAN-064#18-cursed-and-harmful-enchantments-integration-with-e09-m2 | 18. Cursed and harmful enchantments (integration with E09-M2) | Approved | included | B2-05 |

### CAN-065 Divine and Supernatural Abilities (B2-06)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-065#divine-and-supernatural-abilities | Divine and Supernatural Abilities | Approved | included | B2-06 |
| CAN-065#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-06 |
| CAN-065#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-06 |
| CAN-065#3-no-favor-or-devotion-points-e06-m1-d01 | 3. No favor or devotion points (E06-M1-D01) | Approved | included | B2-06 |
| CAN-065#4-the-granted-power-e06-m1-d02 | 4. The granted power (E06-M1-D02) | Approved | included | B2-06 |
| CAN-065#5-divine-intervention-e06-m1-d02 | 5. Divine intervention (E06-M1-D02) | Approved | included | B2-06 |
| CAN-065#6-source-labels-and-counteracting-e06-m1-d03 | 6. Source labels and counteracting (E06-M1-D03) | Approved | included | B2-06 |
| CAN-065#7-supernatural-abilities-that-are-neither-magic-nor-divine | 7. Supernatural abilities that are neither magic nor divine | Approved | included | B2-06 |

### CAN-066 Psychic Abilities (B2-07)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-066#psychic-abilities | Psychic Abilities | Approved | included | B2-07 |
| CAN-066#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-07 |
| CAN-066#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-07 |
| CAN-066#3-contact-range-and-consent-e07-m1-d01 | 3. Contact, range and consent (E07-M1-D01) | Approved | included | B2-07 |
| CAN-066#4-what-a-psychic-effect-may-do-to-a-player-character-e07-m1-d02 | 4. What a psychic effect may do to a player character (E07-M1-D02) | Approved | included | B2-07 |
| CAN-066#5-lasting-psychic-effects-e07-m1-d03 | 5. Lasting psychic effects (E07-M1-D03) | Approved | included | B2-07 |
| CAN-066#6-sources-counteraction-and-limits | 6. Sources, counteraction and limits | Approved | included | B2-07 |

### CAN-067 Summoning and Transformation (B2-08)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-067#summoning-and-transformation | Summoning and Transformation | Approved | included | B2-08 |
| CAN-067#part-1-the-shared-control-rule-and-entity-contract-e08-m1 | Part 1. The shared control rule and entity contract (E08-M1) | Approved | included | B2-08 |
| CAN-067#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-08 |
| CAN-067#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-08 |
| CAN-067#3-the-shared-command-limit-e08-m1-d01-binding-clarification-11 | 3. The shared command limit (E08-M1-D01, binding clarification 11) | Approved | included | B2-08 |
| CAN-067#4-the-entity-contract-rd-015 | 4. The entity contract (RD-015) | Approved | included | B2-08 |
| CAN-067#5-termination-e08-m1-d03-binding-clarification-10 | 5. Termination (E08-M1-D03, binding clarification 10) | Approved | included | B2-08 |
| CAN-067#6-identity-restored-copied-or-transferred-e08-m1-d02 | 6. Identity: restored, copied or transferred (E08-M1-D02) | Approved | included | B2-08 |
| CAN-067#7-transformation-rd-016 | 7. Transformation (RD-016) | Approved | included | B2-08 |
| CAN-067#part-2-methods-and-forms-e08-m2 | Part 2. Methods and forms (E08-M2) | Approved | included | B2-08 |
| CAN-067#12-scope-and-ownership | 12. Scope and ownership | Approved | included | B2-08 |
| CAN-067#13-methods-e08-m2-d01 | 13. Methods (E08-M2-D01) | Approved | included | B2-08 |
| CAN-067#14-the-psychic-consent-safeguards-integration-with-e07-m1 | 14. The psychic consent safeguards (integration with E07-M1) | Approved | included | B2-08 |
| CAN-067#15-the-form-record-e08-m2-d02-binding-clarification-17 | 15. The form record (E08-M2-D02, binding clarification 17) | Approved | included | B2-08 |
| CAN-067#16-health-and-stamina-when-a-form-changes-the-maximum-e08-m2-d03 | 16. Health and Stamina when a form changes the maximum (E08-M2-D03) | Approved | included | B2-08 |
| CAN-067#17-restoring-the-original-form-binding-clarification-17 | 17. Restoring the original form (binding clarification 17) | Approved | included | B2-08 |

### CAN-068 Alchemy Curses and Corruption (B2-09)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-068#alchemy-curses-and-corruption | Alchemy, Curses and Corruption | Approved | included | B2-09 |
| CAN-068#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-09 |
| CAN-068#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-09 |
| CAN-068#part-1-alchemy-e09-m1 | Part 1. Alchemy (E09-M1) | Approved | included | B2-09 |
| CAN-068#3-the-substance-record-e09-m1-d01 | 3. The substance record (E09-M1-D01) | Approved | included | B2-09 |
| CAN-068#4-using-and-consuming-a-substance | 4. Using and consuming a substance | Approved | included | B2-09 |
| CAN-068#part-2-curses-and-corruption-e09-m2 | Part 2. Curses and corruption (E09-M2) | Approved | included | B2-09 |
| CAN-068#8-the-curse-record-e09-m2-d01 | 8. The curse record (E09-M2-D01) | Approved | included | B2-09 |
| CAN-068#9-corruption-e09-m2-d02 | 9. Corruption (E09-M2-D02) | Approved | included | B2-09 |

### CAN-087 Dreams and Altered States (B2-10)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-087#dreams-and-altered-states | Dreams and Altered States | Approved | included | B2-10 |
| CAN-087#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-10 |
| CAN-087#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-10 |
| CAN-087#3-when-a-scene-contract-is-needed | 3. When a scene contract is needed | Approved | included | B2-10 |
| CAN-087#4-using-the-contract | 4. Using the contract | Approved | included | B2-10 |
| CAN-087#8-judgment-calls-and-acceptance | 8. Judgment calls and acceptance | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |

### CAN-070 Technology (B2-11)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-070#technology | Technology | Approved | included | B2-11 |
| CAN-070#part-1-technology-levels-devices-and-power-e14-m1 | Part 1. Technology levels, devices and power (E14-M1) | Approved | included | B2-11 |
| CAN-070#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-11 |
| CAN-070#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-11 |
| CAN-070#3-what-a-technology-level-is-e14-m1-d01 | 3. What a technology level is (E14-M1-D01) | Approved | included | B2-11 |
| CAN-070#4-the-device-record-e14-m1-d02 | 4. The device record (E14-M1-D02) | Approved | included | B2-11 |
| CAN-070#5-the-power-source-record-e14-m1-d02-binding-clarification-13 | 5. The power source record (E14-M1-D02, binding clarification 13) | Approved | included | B2-11 |
| CAN-070#part-2-robots-and-ai-virtual-scenes-protective-fields-and-device-assisted-checks-e14-m2 | Part 2. Robots and AI, virtual scenes, protective fields and device-assisted checks (E14-M | Approved | included | B2-11 |
| CAN-070#10-scope-and-ownership | 10. Scope and ownership | Approved | included | B2-11 |
| CAN-070#11-robots-and-ai-e14-m2-d01-binding-clarification-20 | 11. Robots and AI (E14-M2-D01, binding clarification 20) | Approved | included | B2-11 |
| CAN-070#12-virtual-scenes-e14-m2-d02-binding-clarification-20 | 12. Virtual scenes (E14-M2-D02, binding clarification 20) | Approved | included | B2-11 |
| CAN-070#13-protective-fields-e14-m2-d03 | 13. Protective fields (E14-M2-D03) | Approved | included | B2-11 |
| CAN-070#14-device-assisted-checks-e14-m2-d04 | 14. Device-assisted checks (E14-M2-D04) | Approved | included | B2-11 |

### CAN-077 Augmentation (B2-12)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-077#cybernetics-and-augmentation | Cybernetics and Augmentation | Approved | included | B2-12 |
| CAN-077#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-12 |
| CAN-077#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-12 |
| CAN-077#3-the-augmentation-record-e15-m1-d02 | 3. The augmentation record (E15-M1-D02) | Approved | included | B2-12 |
| CAN-077#31-four-kinds-of-function-binding-clarification-21 | 3.1 Four kinds of function (binding clarification 21) | Approved | included | B2-12 |
| CAN-077#32-what-the-record-states | 3.2 What the record states | Approved | included | B2-12 |
| CAN-077#4-installation-e15-m1-d01 | 4. Installation (E15-M1-D01) | Approved | included | B2-12 |
| CAN-077#5-natural-versus-augmented-removal-and-replacement-e15-m1-d02-binding-clarification-21 | 5. Natural versus augmented, removal and replacement (E15-M1-D02, binding clarification 21 | Approved | included | B2-12 |
| CAN-077#6-power-upkeep-and-failure-e15-m1-d03 | 6. Power, upkeep and failure (E15-M1-D03) | Approved | included | B2-12 |

### CAN-074 Mounts and Companions (B2-13)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-074#mounts-and-companions | Mounts and Companions | Approved | included | B2-13 |
| CAN-074#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-13 |
| CAN-074#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-13 |
| CAN-074#3-mounts-e11-m1-d01 | 3. Mounts (E11-M1-D01) | Approved | included | B2-13 |
| CAN-074#4-familiars-and-the-link-e11-m1-d02-binding-clarification-18 | 4. Familiars and the link (E11-M1-D02, binding clarification 18) | Approved | included | B2-13 |
| CAN-074#5-companions-changing-over-time-e11-m1-d03-binding-clarification-18 | 5. Companions: changing over time (E11-M1-D03, binding clarification 18) | Approved | included | B2-13 |
| CAN-074#6-training-a-mount | 6. Training a mount | Approved | included | B2-13 |

### CAN-086 Lifepath (B2-14)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-086#lifepath | Lifepath | Approved | included | B2-14 |
| CAN-086#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-14 |
| CAN-086#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-14 |
| CAN-086#3-what-a-lifepath-outcome-is | 3. What a lifepath outcome is | Approved | included | B2-14 |
| CAN-086#4-the-procedure-optional | 4. The procedure (optional) | Approved | included | B2-14 |
| CAN-086#5-what-a-game-supplies | 5. What a game supplies | Approved | included | B2-14 |

### CAN-080 Religion and Belief (B2-15)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-080#religion-and-belief | Religion and Belief | Approved | included | B2-15 |
| CAN-080#1-scope-and-switching | 1. Scope and switching | Approved | included | B2-15 |
| CAN-080#1a-independence-from-institutions-and-membership-sup1-inst | 1A. Independence from Institutions and Membership (SUP1-INST) | Approved | included | B2-15 |
| CAN-080#2-principles | 2. Principles | Approved | included | B2-15 |
| CAN-080#3-layer-1-belief-doctrine-affiliation-and-religious-knowledge | 3. Layer 1: belief, doctrine, affiliation and religious knowledge | Approved | included | B2-15 |
| CAN-080#4-layer-2-institutions-and-hierarchy | 4. Layer 2: institutions and hierarchy | Approved | included | B2-15 |
| CAN-080#5-oaths-and-vows-as-obligations | 5. Oaths and vows as obligations | Approved | included | B2-15 |

### CAN-083 Personal Life (B2-16)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-083#personal-life-recreation-reserve-characters-and-emergency-exertion | Personal Life: Recreation, Reserve Characters and Emergency Exertion | Approved | included | B2-16 |
| CAN-083#1-ownership | 1. Ownership | Approved | included | B2-16 |
| CAN-083#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-16 |
| CAN-083#3-recreation-and-competition-sup4a-d01 | 3. Recreation and competition (SUP4a-D01) | Approved | included | B2-16 |
| CAN-083#4-active-and-reserve-characters-sup4a-d03 | 4. Active and reserve characters (SUP4a-D03) | Approved | included | B2-16 |
| CAN-083#5-emergency-exertion-rd-008-d01-option-a-permission-to-continue | 5. Emergency exertion (RD-008-D01, Option A: Permission to Continue) | Approved | included | B2-16 |
| CAN-083#51-what-it-is | 5.1 What it is | Approved | included | B2-16 |
| CAN-083#52-procedure | 5.2 Procedure | Approved | included | B2-16 |
| CAN-083#53-consequences-use-existing-mechanics-only | 5.3 Consequences use existing mechanics only | Approved | included | B2-16 |
| CAN-083#54-repeated-attempts | 5.4 Repeated attempts | Approved | included | B2-16 |
| CAN-083#55-interaction-with-existing-rules | 5.5 Interaction with existing rules | Approved | included | B2-16 |
| CAN-083#56-worked-example-the-exhausted-character-the-injured-companion-and-the-burning-building | 5.6 Worked example: the exhausted character, the injured companion and the burning buildin | Approved | excluded | Example, illustration, test or acceptance section (non-normative; approves nothing) |
| CAN-083#57-preserved-approved-restrictions-and-traceability | 5.7 Preserved approved restrictions and traceability | Approved | included | B2-16 |
| CAN-083#58-exceptions | 5.8 Exceptions | Approved | included | B2-16 |

### CAN-079 Institutions and Membership (B2-17)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-079#institutions-and-membership | Institutions and Membership | Approved | included | B2-17 |
| CAN-079#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-17 |
| CAN-079#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-17 |
| CAN-079#3-the-membership-record-sup1-d01 | 3. The membership record (SUP1-D01) | Approved | included | B2-17 |
| CAN-079#4-offices-and-succession | 4. Offices and succession | Approved | included | B2-17 |
| CAN-079#5-the-dispute-record-sup1-d02 | 5. The dispute record (SUP1-D02) | Approved | included | B2-17 |
| CAN-079#7-family-guardianship-and-inheritance-sup1-d04 | 7. Family, guardianship and inheritance (SUP1-D04) | Approved | included | B2-17 |
| CAN-079#8-education-treaties-and-sanctions-sup1-d05 | 8. Education, treaties and sanctions (SUP1-D05) | Approved | included | B2-17 |
| CAN-079#81-education-record | 8.1 Education record | Approved | included | B2-17 |
| CAN-079#82-treaty-record | 8.2 Treaty record | Approved | included | B2-17 |
| CAN-079#83-sanction-record | 8.3 Sanction record | Approved | included | B2-17 |
| CAN-079#9-the-connection-record-sup1-d06 | 9. The connection record (SUP1-D06) | Approved | included | B2-17 |
| CAN-079#10-interaction-with-other-rules | 10. Interaction with other rules | Approved | included | B2-17 |

### CAN-081 Information and World Activity (B2-18)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-081#information-and-world-activity | Information and World Activity | Approved | included | B2-18 |
| CAN-081#part-1-channels-disasters-networks-and-research-sup-2a | Part 1. Channels, disasters, networks and research (SUP-2a) | Approved | included | B2-18 |
| CAN-081#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-18 |
| CAN-081#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-18 |
| CAN-081#3-the-channel-record-sup2a-d01 | 3. The channel record (SUP2a-D01) | Approved | included | B2-18 |
| CAN-081#4-the-disaster-chain-sup2a-d02 | 4. The disaster chain (SUP2a-D02) | Approved | included | B2-18 |
| CAN-081#5-the-network-record-sup2a-d03 | 5. The network record (SUP2a-D03) | Approved | included | B2-18 |
| CAN-081#6-research-and-innovation-sup2a-d04 | 6. Research and innovation (SUP2a-D04) | Approved | included | B2-18 |
| CAN-081#7-interaction-with-other-rules | 7. Interaction with other rules | Approved | included | B2-18 |
| CAN-081#part-2-advanced-infrastructure-utilities-communications-and-research-sup-2b | Part 2. Advanced infrastructure, utilities, communications and research (SUP-2b) | Approved | included | B2-18 |
| CAN-081#11-scope-and-ownership-part-2 | 11. Scope and ownership (Part 2) | Approved | included | B2-18 |
| CAN-081#12-fixed-principles-part-2 | 12. Fixed principles (Part 2) | Approved | included | B2-18 |
| CAN-081#13-the-technology-label-sup2b-d01 | 13. The technology label (SUP2b-D01) | Approved | included | B2-18 |
| CAN-081#14-communications-technology-sup2b-d01-clarification-36 | 14. Communications technology (SUP2b-D01, clarification 36) | Approved | included | B2-18 |
| CAN-081#15-advanced-networks-and-utilities-sup2b-d01-clarification-36 | 15. Advanced networks and utilities (SUP2b-D01, clarification 36) | Approved | included | B2-18 |
| CAN-081#16-prototypes-and-accepted-advanced-items-sup2b-d01-clarification-37 | 16. Prototypes and accepted advanced items (SUP2b-D01, clarification 37) | Approved | included | B2-18 |
| CAN-081#17-enterprise-and-ledger-references-clarification-36 | 17. Enterprise and ledger references (clarification 36) | Approved | included | B2-18 |

### CAN-082 Commercial Enterprises (B2-19)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-082#commercial-enterprises | Commercial Enterprises | Approved | included | B2-19 |
| CAN-082#1-scope-and-ownership | 1. Scope and ownership | Approved | included | B2-19 |
| CAN-082#2-module-status-and-switching | 2. Module status and switching | Approved | included | B2-19 |
| CAN-082#2a-independence-from-institutions-and-membership-sup1-inst | 2A. Independence from Institutions and Membership (SUP1-INST) | Approved | included | B2-19 |
| CAN-082#3-the-enterprise-record-sup3-d01 | 3. The enterprise record (SUP3-D01) | Approved | included | B2-19 |
| CAN-082#4-running-one-interval | 4. Running one interval | Approved | included | B2-19 |
| CAN-082#5-special-cases | 5. Special cases | Approved | included | B2-19 |
| CAN-082#6-prohibitions | 6. Prohibitions | Approved | included | B2-19 |

### CAN-012 Factions and Followers (B2-20)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-012#factions-and-followers | Factions and Followers | Mixed | included (container | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A; children below) |
| CAN-012#f23-factions-and-organizations | F23 Factions and Organizations | Mixed | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#faction-record | Faction record | Mixed | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A; baseline field list stated without status claim (O-1) |
| CAN-012#standing | Standing | Approved | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#independent-actions | Independent actions | Approved | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#territory-and-influence-u18-05 | Territory and influence (U18-05) | Approved | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#faction-projects-u18-07 | Faction projects (U18-07) | Approved | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#change-and-continuity | Change and continuity | Mixed | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A; baseline preset phrases stated without status claim (O-1) |
| CAN-012#factions-and-other-rules | Factions and other rules | Approved | included | Reconciled in the Index (CF-305 record); condensed in B2-20 Part A |
| CAN-012#succession-splits-mergers-and-dissolution | Succession, splits, mergers and dissolution | Approved | included | B2-20 |
| CAN-012#continuity-after-succession-splits-and-mergers | Continuity after succession, splits and mergers | Approved | included | B2-20 |
| CAN-012#f23a--followers-allies-and-hirelings | F23A — Followers, Allies and Hirelings | Mixed | included | B2-20 |
| CAN-012#1-four-kinds-of-helper | 1. Four kinds of helper | Approved | included | B2-20 |
| CAN-012#2-in-a-scene | 2. In a scene | Approved | included | B2-20 |
| CAN-012#2a-helpers-and-work-crews-u18-08 | 2a. Helpers and work crews (U18-08) | Approved | included | B2-20 |
| CAN-012#3-cost | 3. Cost | Approved | included | B2-20 |
| CAN-012#4-loyalty-is-standing | 4. Loyalty is standing | Approved | included | B2-20 |
| CAN-012#5-acquiring-and-losing-helpers | 5. Acquiring and losing helpers | Approved | included | B2-20 |
| CAN-012#6-quick-reference | 6. Quick reference | Approved | included | B2-20 |

### CAN-029 World Simulation (B2-21)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-029#world-simulation | World Simulation | Approved | included | B2-21 |
| CAN-029#f24-persistent-world-simulation | F24 Persistent World Simulation | Mixed | included | B2-21 |
| CAN-029#authoritative-state | Authoritative state | Approved | included | B2-21 |
| CAN-029#the-world-list-u19-02 | The world list (U19-02) | Approved | included | B2-21 |
| CAN-029#when-events-come-due-and-their-states-u19-03 | When events come due, and their states (U19-03) | Approved | included | B2-21 |
| CAN-029#update-cycle | Update cycle | Approved | included | B2-21 |
| CAN-029#limits | Limits | Mixed | included | B2-21 |
| CAN-029#events-that-fall-together-or-compete-u19-04 | Events that fall together or compete (U19-04) | Approved | included | B2-21 |
| CAN-029#long-travel-downtime-and-absence-u19-05 | Long travel, downtime and absence (U19-05) | Approved | included | B2-21 |
| CAN-029#lasting-conditions-u19-06 | Lasting conditions (U19-06) | Approved | included | B2-21 |
| CAN-029#people-acting-on-their-own-u19-10 | People acting on their own (U19-10) | Approved | included | B2-21 |
| CAN-029#who-learns-and-when-u19-11 | Who learns, and when (U19-11) | Approved | included | B2-21 |
| CAN-029#one-clock-many-calendars-u19-12 | One clock, many calendars (U19-12) | Approved | included | B2-21 |
| CAN-029#detail-by-preset | Detail by preset | Approved | included | B2-21 |
| CAN-029#optional-regional-indicators-u19-07 | Optional regional indicators (U19-07) | Mixed | included | B2-21 |
| CAN-029#optional-campaign-transitions-u19-08 | Optional campaign transitions (U19-08) | Approved | included | B2-21 |
| CAN-029#prompts-for-ideas-u19-09 | Prompts for ideas (U19-09) | Approved | included | B2-21 |

### CAN-097 Campaign Profiles (B2-22)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-097#campaign-profiles | Campaign Profiles | Approved | included | B2-22 |
| CAN-097#rules-for-using-profiles | Rules for using profiles | Approved | included | B2-22 |
| CAN-097#independent-configuration-domains-cf-044 | Independent configuration domains (CF-044) | Approved | included | B2-22 |
| CAN-097#currency-and-economic-configuration-cf-032 | Currency and economic configuration (CF-032) | Approved | included | B2-22 |
| CAN-097#optional-profile-transitions-cf-032 | Optional profile transitions (CF-032) | Approved | included | B2-22 |
| CAN-097#profile-slot-tables | Profile-slot tables | Approved | included | B2-22 |
| CAN-097#pt-01 | PT-01 | Approved | included | B2-22 |
| CAN-097#pt-02 | PT-02 | Approved | included | B2-22 |
| CAN-097#pt-03 | PT-03 | Approved | included | B2-22 |
| CAN-097#pt-04 | PT-04 | Approved | included | B2-22 |
| CAN-097#pt-05 | PT-05 | Approved | included | B2-22 |
| CAN-097#pt-06 | PT-06 | Approved | included | B2-22 |
| CAN-097#pt-07 | PT-07 | Approved | included | B2-22 |
| CAN-097#pt-08 | PT-08 | Approved | included | B2-22 |
| CAN-097#pt-09 | PT-09 | Approved | included | B2-22 |
| CAN-097#pt-10 | PT-10 | Approved | included | B2-22 |
| CAN-097#pt-11 | PT-11 | Approved | included | B2-22 |
| CAN-097#pt-12 | PT-12 | Approved | included | B2-22 |
| CAN-097#pt-13 | PT-13 | Approved | included | B2-22 |
| CAN-097#pt-14 | PT-14 | Approved | included | B2-22 |
| CAN-097#pt-15 | PT-15 | Approved | included | B2-22 |
| CAN-097#pt-16 | PT-16 | Approved | included | B2-22 |
| CAN-097#pt-17 | PT-17 | Approved | included | B2-22 |
| CAN-097#pt-18 | PT-18 | Approved | included | B2-22 |
| CAN-097#pt-19 | PT-19 | Approved | included | B2-22 |
| CAN-097#pt-20 | PT-20 | Approved | included | B2-22 |
| CAN-097#pt-21 | PT-21 | Approved | included | B2-22 |
| CAN-097#pt-22 | PT-22 | Approved | included | B2-22 |
| CAN-097#pt-23 | PT-23 | Approved | included | B2-22 |
| CAN-097#pt-24 | PT-24 | Approved | included | B2-22 |
| CAN-097#pt-25 | PT-25 | Approved | included | B2-22 |
| CAN-097#pt-26 | PT-26 | Approved | included | B2-22 |
| CAN-097#pt-27 | PT-27 | Approved | included | B2-22 |
| CAN-097#price-configuration | Price configuration | Approved | included | B2-22 |

### CAN-020 Optional Rules (B2-23)

| Qualified reference | Section | Status | Disposition | Reason / aid |
|---|---|---|---|---|
| CAN-020#optional-rules | Optional Rules | Approved | included | B2-23 |
| CAN-020#u17--construction-agriculture-property-and-facilities-configuration | U17 — Construction, agriculture, property and facilities configuration | Mixed | pointer-only | Construction, agriculture, property and crafting configuration; owned by those files (outside RR-B2) — B2-23 Part L |
| CAN-020#u17-31--complexity-levels | U17-31 — Complexity levels | Mixed | pointer-only | Construction, agriculture, property and crafting configuration; owned by those files (outside RR-B2) — B2-23 Part L |
| CAN-020#u17-32--cross-system-integration | U17-32 — Cross-system integration | Approved | pointer-only | Construction, agriculture, property and crafting configuration; owned by those files (outside RR-B2) — B2-23 Part L |
| CAN-020#u17-33--documentation-corrections | U17-33 — Documentation corrections | Mixed | pointer-only | Construction, agriculture, property and crafting configuration; owned by those files (outside RR-B2) — B2-23 Part L |
| CAN-020#u16--owner-approved-crafting-configuration-reference | U16 — Owner-approved crafting configuration reference | Approved | pointer-only | Construction, agriculture, property and crafting configuration; owned by those files (outside RR-B2) — B2-23 Part L |
| CAN-020#f25-anomalies-and-optional-horror | F25 Anomalies and Optional Horror | Approved | included | F25 summary — B2-23 Part L |
| CAN-020#optional-module | Optional module | Approved | pointer-only | F25 principles summarised; dossier detail not reproduced — B2-23 Part L |
| CAN-020#dossier-and-resolution | Dossier and resolution | Approved | pointer-only | F25 principles summarised; dossier detail not reproduced — B2-23 Part L |
| CAN-020#modes-and-example | Modes and example | Approved | pointer-only | F25 principles summarised; dossier detail not reproduced — B2-23 Part L |
| CAN-020#anomalies-and-other-rules | Anomalies and other rules | Approved | pointer-only | F25 principles summarised; dossier detail not reproduced — B2-23 Part L |
| CAN-020#rules-every-anomaly-follows | Rules every anomaly follows | Approved | excluded | GM-only, covered by RR-B3 — RR-B3 |
| CAN-020#template-f25-dossier-existing-rules-only | Template (F25 dossier, existing rules only) | Approved | excluded | GM-only, covered by RR-B3 — RR-B3 |
| CAN-020#f27-homebrew-and-extensibility | F27 Homebrew and Extensibility | Approved | pointer-only | Homebrew package rules summarised only for layer precedence and Custom effect — B2-23 Parts G, L |
| CAN-020#layer-resolution | Layer resolution | Approved | pointer-only | Homebrew package rules summarised only for layer precedence and Custom effect — B2-23 Parts G, L |
| CAN-020#homebrew-record-and-approval | Homebrew record and approval | Approved | pointer-only | Homebrew package rules summarised only for layer precedence and Custom effect — B2-23 Parts G, L |
| CAN-020#creator-workflow | Creator workflow | Approved | pointer-only | Homebrew package rules summarised only for layer precedence and Custom effect — B2-23 Parts G, L |
| CAN-020#f28-complexity-and-optional-rules | F28 Complexity and Optional Rules | Mixed | included | B2-23 |
| CAN-020#presets | Presets | Approved | included | B2-23 |
| CAN-020#what-makes-a-campaign-custom | What makes a campaign Custom | Mixed | included | B2-23 |
| CAN-020#approved-rule-differences-between-presets | Approved rule differences between presets | Approved | included | B2-23 |
| CAN-020#where-a-campaign-writes-its-choices | Where a campaign writes its choices | Approved | included | B2-23 |
| CAN-020#configuration-matrix | Configuration matrix | Approved | included | B2-23 |
| CAN-020#changes | Changes | Approved | included | B2-23 |
| CAN-020#changing-complexity-settings | Changing complexity settings | Approved | included | B2-23 |
| CAN-020#quick-start-publishing-interpretation-2026-12-06-no-mechanical-changes | Quick-Start publishing interpretation (2026-12-06; no mechanical changes) | Approved | included | B2-23 |
| CAN-020#reading-the-preset-matrices | Reading the preset matrices | Approved | included | B2-23 |
| CAN-020#unassigned-options | Unassigned options | Approved | included | B2-23 |
| CAN-020#f281--character-systems-reconciliation-2026-12-06 | F28.1 — Character systems reconciliation (2026-12-06) | Mixed | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f282--resolution-time-combat-health-and-pressure-configuration | F28.2 — Resolution, time, combat, health and pressure configuration | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-and-dependencies | Invariants and dependencies | Mixed | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f283--investigation-security-social-interaction-and-law-2026-12-06 | F28.3 — Investigation, security, social interaction and law (2026-12-06) | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-records-and-dependencies | Invariants, records and dependencies | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f284--equipment-inventory-and-economic-systems-2026-12-06 | F28.4 — Equipment, inventory and economic systems (2026-12-06) | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-dependencies-and-records | Invariants, dependencies and records | Mixed | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f285--travel-survival-and-environmental-systems-2026-12-06 | F28.5 — Travel, survival and environmental systems (2026-12-06) | Mixed | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-dependencies-and-records-1 | Invariants, dependencies and records | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f286--crafting-manufacturing-construction-and-property-2026-12-06 | F28.6 — Crafting, manufacturing, construction and property (2026-12-06) | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-and-approved-calibration | Invariants and approved calibration | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#u17-33--superseded-f286-wording-relocated-historical-not-operative | U17-33 — Superseded F28.6 wording (relocated; historical, not operative) | Superseded | excluded | Superseded: non-operative historical text |
| CAN-020#f287--factions-organizations-and-persistent-world-systems-2026-12-06 | F28.7 — Factions, organizations and persistent world systems (2026-12-06) | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-and-approval-boundaries | Invariants and approval boundaries | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f288--anomalies-campaign-design-and-extensibility-2026-12-06 | F28.8 — Anomalies, campaign design and extensibility (2026-12-06) | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#invariants-and-approval-boundaries-1 | Invariants and approval boundaries | Approved | pointer-only | Detailed six-column family matrix; the family belongs to another aid; summarised via master matrix and invariants — B2-23 Part G |
| CAN-020#f289--consolidated-six-preset-master-matrix-and-closure-rules-2026-12-06 | F28.9 — Consolidated six-preset master matrix and closure rules (2026-12-06) | Approved | included | B2-23 |
| CAN-020#master-matrix-index | Master matrix index | Approved | included | B2-23 |
| CAN-020#preset-semantics | Preset semantics | Mixed | included | B2-23 |
| CAN-020#independent-selections-and-non-preset-controls | Independent selections and non-preset controls | Approved | included | B2-23 |
| CAN-020#universal-invariants-across-all-six-presets | Universal invariants across all six presets | Approved | included | B2-23 |
| CAN-020#dependency-and-incompatibility-closure-requirements | Dependency and incompatibility closure requirements | Approved | included | B2-23 |
| CAN-020#module-configuration-table | Module configuration table | Mixed | included | Module configuration table (B2-scope rows in full, others compact) — B2-00; B2-23 Part H |
| CAN-020#f28a--hero-resource-decision-and-the-optional-resolve-module | F28A — Hero Resource Decision and the Optional Resolve Module | Mixed | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#1-the-question | 1. The question | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#2-what-the-game-already-has | 2. What the game already has | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#3-options | 3. Options | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#4-decision-approved-by-jason-2026-11-30 | 4. Decision (approved by Jason, 2026-11-30) | Mixed | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#5-the-resolve-module-optional-approved-working-values-playtest-required | 5. The Resolve module (optional; approved working values, playtest required) | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#51-the-pool | 5.1 The pool | Mixed | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#52-spends | 5.2 Spends | Mixed | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#53-what-edge-is-worth | 5.3 What Edge is worth | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#54-shared-party-resource-variant-p | 5.4 Shared party resource variant *(P)* | Mixed | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#55-what-it-is-not | 5.5 What it is not | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#56-completion-rules-2026-12-07-od-31-approved-optional-working-rules | 5.6 Completion rules (2026-12-07; OD-31 approved optional working rules) | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#7-consistency-with-canon | 7. Consistency with canon | Approved | included | F28A Resolve (Custom only) — B2-23 Part I |
| CAN-020#f28b--tone-and-lethality-dials | F28B — Tone and Lethality Dials | Mixed | included | F28B dials — B2-23 Part J |
| CAN-020#1-the-three-dials | 1. The three dials | Approved | included | F28B dials — B2-23 Part J |
| CAN-020#2-tone-dial | 2. Tone dial | Approved | included | F28B dials — B2-23 Part J |
| CAN-020#3-lethality-dial | 3. Lethality dial | Mixed | included | F28B dials — B2-23 Part J |
| CAN-020#5-campaign-agreement-line | 5. Campaign agreement line | Approved | included | F28B dials — B2-23 Part J |
| CAN-020#f27-and-f28--homebrew-dependencies-at-the-table | F27 and F28 — Homebrew dependencies at the table | Approved | pointer-only | Homebrew package rules summarised only for layer precedence and Custom effect — B2-23 Parts G, L |
| CAN-020#od-30-package-2-preset-integration | OD-30 Package 2 preset integration | Mixed | included | Integration notes — B2-23 Part K |
| CAN-020#od-31-package-3-configuration-2026-12-18 | OD-31 Package 3 configuration (2026-12-18) | Mixed | included | Integration notes — B2-23 Part K |

## 6. Rejection-correction round (CF-305): in-context verification and corrections

Jason rejected Closing Package 2; finding a number somewhere in a source file was held not to be numerical verification. This section records what was checked in context, what was found, and what could not be verified. Self-verification by the author; not independent verification.

**Changes made to the B2 aids**
| Change | Where | Evidence |
|---|---|---|
| Factions and Followers Part A (9 F23 sections formerly Unresolved and pointer-only) converted to a full condensed reference (A1 faction record, A2 standing, A3 independent actions, A4 territory and influence, A5 faction projects, A6 change and continuity, A7 factions and other rules); status from the rebuilt Index (Standing, Independent actions, Territory, Projects, Other rules Approved; Faction record and Change and continuity Mixed, with the baseline text stated without a status claim pending owner confirmation O-1); `[UNRESOLVED]` marker removed; Part C wording completed ("people are not property") | B2-20 | Source read in full ([Factions and Followers](../../../Rules%20and%20Mechanics/Factions%20and%20Followers.md) lines 1 to 238) against Parts A, B and C; Authority Reconciliation/Other Sections.md |
| 7 status cells in the section 5 tables refreshed from the rebuilt Index; 9 Factions and Followers rows re-dispositioned from pointer-only to included | this file | script comparing every table row with the Index |
| 21 of the 36 "(no Index row)" citations replaced by real qualified references (the Index rebuild added the operative omitted sections: records and sheets, interfaces, status-custom-identity and similar); the 15 that remain are examples, scenario tests, open items and acceptance sections, which the Index method deliberately does not index | B2-02 to B2-19 | script mapping each section number to its Index anchor; remaining list checked |
| CAN-057#22 (records and sheets, Part 2) added to B2-03 (it was the one B2-scope operative omitted section not yet carried) | B2-03 | omitted-sections.csv cross-check: the 32 operative omitted sections were checked: those in B2 scope (CAN-057#22 and CAN-097#status-of-the-conversion, which B2-22 section H already covered without the anchor) are now carried with their qualified references; the others belong to Rules Reference parts A and B1 |
| Two labels that read "[PROVISIONAL / not active: ... Proposed]" corrected to "[NOT ACTIVE, Proposed: ...]" (Proposed material is not Provisional; Production Standard section 3) | B2-01 (natural protection harm-type names), B2-03 (item-borne equipment extensions) | source lines Species and Physiology 208 and Abilities and Talents 343 |
| Findings 1 and 3 above are resolved by the Index rebuild (Factions and Followers reclassified; the 8 Mixed rows with no marker corrected to Approved, one Mixed kept with its line number corrected); finding 2 is resolved for operative sections, remaining citations are non-operative sections | this file | Authority Reconciliation/Index Rebuild Record.md |

**Checks performed in this round (counts are lines or cells, not individual claims)**
| Check | Result |
|---|---|
| Aid line with numbers vs the **cited section's own text** (each line's CAN references resolved through the Register to the file and the Index anchor to the section text; every numeric token required to occur in that section) | 267 lines checked (after the corrections of this round); 57 flagged. All 57 reviewed: every flagged token is a section or step number in a heading or list enumerator (for example "4." and "§13") or a line citation; 0 value errors. B2-20 after the rewrite: 29 lines, 0 flagged |
| Aid line with numbers vs a ±2-line window of the source files it links (all linked files) | 39 lines flagged of 412 lines with numbers; reviewed as above; two further spot reads of complete paragraphs against source text (B2-03 stacking; B2-08 shared command limit, form record and Health and Stamina change) matched the source clause by clause, including exceptions |
| Table cells containing digits vs cited source text (normalized) | 207 cells; 43 not verbatim. All 43 are aid-written location labels (for example "Inventory Rules equipment table (original line 1208)") or paraphrases whose rule content was then read in the source: B2-02 hybrid splits (80 + 20, 60 + 20 + 20: matches Classes and Specializations lines 35 and 46), B2-04 Stamina cost (matches Magic line 80), B2-23 load row (matches Optional Rules line 161). 0 errors |
| B2-00 module table vs Optional Rules module configuration table, cell by cell for the 27 B2-scope module rows | 138 cells compared; the 27 differences are the aid's own link-label cells; every rule-bearing cell matches |
| Header status label vs rebuilt Index status for every heading carrying a CAN reference | 1 apparent mismatch (B2-23 "#presets" Approved, label "Mixed" belongs to the adjoining `#preset-semantics`, which is Mixed): correct |
| Mixed Index rows cited by the B2 aids (9) vs the marked source line | each marked provision is either labelled in the aid (F24 indicator words [PROVISIONAL]; Proposed aging review, harm-type names, Ready/Delay/Aim and item extensions excluded or labelled not active) or the row has no active mechanic: 0 unlabelled |
| Links and anchors in B2 files; CAN references vs Index | 159 links, 0 broken; every cited `CAN-nnn#anchor` exists in the rebuilt Index |

**Not verifiable or not done:** a claim-by-claim reading of all 25 aids against all source text was not performed. The in-context checks above are a mix of full automated checks (every cited line and cell) and full-paragraph reads of selected high-consequence passages (B2-03 stacking, B2-08 command limit and form rules, B2-07 psychic effects, B2-17 selected records, B2-19 interval order, B2-20 all parts, B2-23 F25 and load rows). The automated numeric tests cannot detect an omitted qualification or a wrong condition that keeps the same numbers; those need independent reading. No rule file and no Index row was edited by this fork.

**Rule-text observations for the owner or verifier (no aid change possible):**
1. The Index rebuild lists OD-30 and OD-31 as authority although neither has a Decision Register entry (Index Rebuild Record); B2-23 section K cites them as Mixed integration notes only.
2. Factions and Followers: owner confirmation O-1 (baseline field list and preset phrases) is still open; B2-20 states that text without a status claim.
