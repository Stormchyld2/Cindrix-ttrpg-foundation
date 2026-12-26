---
name: Rules Reference Coverage A
description: Coverage, exclusions, findings and verification record for Rules Reference A-01 to A-14
---
# Rules Reference Coverage A (Closing Package 2 evidence)

```
Aid: Rules Reference Coverage A | Kind: coverage record | Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Scope: Rules Reference A-01 to A-14 in Player Resources/Player Reference Material/Rules Reference/
Status: implementation self-verification by the authoring agent. It is not independent verification (AGENTS.md section 7), and no physical-print or human playtest validation is claimed.
This record is derived. It is not rules authority.
```

Source of section list: Development/CANON-RULE-LEVEL-INDEX.md, every row for the 16 in-scope files. Dispositions: **Included** (rule content condensed into the named aid; every numeric value in the section was found in that aid), **Included (partial values)** (included, but listed values were not matched; each such row names the unmatched values), **Condensed** (prose section with under 50% word overlap, so condensed or pointer-level; not verified line by line), **Pointer-only** (not reproduced, reason given), **Excluded** (Proposed, Unresolved, GM-only, or a Proposed mechanic inside a Mixed section).

## 1. Aid files (14)
| Aid | Subject | Source file |
|---|---|---|
| A-01 | Foundations, authority, Session Zero | Game Foundations |
| A-02 | Resolution | Resolution |
| A-03 | Attributes | Attributes |
| A-04 | Skills | Skills |
| A-05 | Competencies and training tables | Competencies (and Competency Assessment Approval: excluded) |
| A-06 | Time and Actions (incl. Universal Calendar Standard) | Time and Actions |
| A-07 | Character Creation | Character Creation |
| A-08 | Advancement and Training | Advancement and Training |
| A-09 | Occupations (structure only) and Occupational Attribute Development (excluded) | Occupations; Occupational Attribute Development |
| A-10 | Universal Progress Tracking | Universal Progress Tracking |
| A-11 | Inventory Rules | Inventory Rules |
| A-12 | Social Interaction | Social Interaction |
| A-13 | Investigation | Investigation |
| A-14 | Psychology | Psychology |

## 2. Coverage numbers
Index rows in scope: **577** across 16 files.

| Source file | Aid | Rows | Included | Included (partial values) | Condensed | Pointer-only | Excluded |
|---|---|---:|---:|---:|---:|---:|---:|
| Advancement and Training | A-08 | 74 | 45 | 2 | 1 | 26 | 0 |
| Attributes | A-03 | 17 | 7 | 4 | 1 | 5 | 0 |
| Character Creation | A-07 | 77 | 43 | 15 | 1 | 18 | 0 |
| Competencies | A-05 | 27 | 17 | 3 | 0 | 7 | 0 |
| Competency Assessment Approval | A-05 (none) | 7 | 0 | 0 | 0 | 0 | 7 |
| Game Foundations | A-01 | 57 | 16 | 1 | 4 | 34 | 2 |
| Inventory Rules | A-11 | 81 | 19 | 9 | 2 | 46 | 5 |
| Investigation | A-13 | 29 | 15 | 7 | 2 | 4 | 1 |
| Occupational Attribute Development | A-09 (none) | 5 | 0 | 0 | 0 | 0 | 5 |
| Occupations | A-09 | 26 | 4 | 5 | 1 | 16 | 0 |
| Psychology | A-14 | 33 | 21 | 3 | 2 | 6 | 1 |
| Resolution | A-02 | 36 | 28 | 2 | 0 | 5 | 1 |
| Skills | A-04 | 18 | 10 | 3 | 0 | 5 | 0 |
| Social Interaction | A-12 | 37 | 26 | 2 | 3 | 5 | 1 |
| Time and Actions | A-06 | 42 | 22 | 9 | 2 | 5 | 4 |
| Universal Progress Tracking | A-10 | 11 | 9 | 1 | 1 | 0 | 0 |
| **Total** | | **577** | **282** | **66** | **20** | **182** | **27** |

Excluded by reason: Unresolved status (Rule-Level Index); see Findings: 12; Proposed status (Rule-Level Index): 6; Proposed mechanic within a Mixed section (marked provisions); not reproduced: 5; GM-only, covered by RR-B3: 4.

## 3. Verification pass (number comparison)
Performed 2026-12-25 with throwaway scripts kept outside the repository (Python, `-I` isolated mode). Numbers were extracted after removing identifiers (CAN-nnn, F17A, R03, dates) and link targets; comparison ignores sign and normalizes decimals.
- **Forward (source to aid):** 214 included or condensed sections contain numeric values; 1809 values in total; **1672 found in the topic's aid file(s)**; 137 not matched. Unmatched values are listed per row in section 5. Matching is by value presence in the topic's aid, not by position, so a value could match a different occurrence. Each unmatched value was reviewed: the groups are (a) values in catalogue, kit, no-market profile or Blackbox reference rows that are deliberately pointer-only; (b) worked fixtures and calculator illustrations; (c) section cross-reference tokens such as 3.2 or 4.4; (d) glued tokens in the source (for example `max30`). Missing derived values found during the pass were added (R06 opposed-contest table to A-02; attribute pace table and complexity 7 day counts to A-08; eight quiet hours = 40 to A-14).
- **Reverse (aid to source):** every number in A-01 to A-14 was compared with the Rules and Mechanics files that aid cites. Numbers checked per aid: A-01 28, A-02 76, A-03 43, A-04 33, A-05 106, A-06 38, A-07 70, A-08 85, A-09 10, A-10 12, A-11 48, A-12 12, A-13 13, A-14 24 (total 598). Not matched: 6 tokens (A-04 "100" from 100c in the CDR formula; A-08 "81" from an example written `roll81`; A-09 "30" from `max30`; A-11 "0.75" written `.75` in the source; A-14 "01" and "3.05" written `natural01` and `increments3.05`). All 6 trace to source text with different spacing. **0 numbers without a source.**
- **Links:** 274 relative links in A-01 to A-14 (file and `#anchor`); anchors resolved with GitHub heading slugs against the target file. **0 broken.**
- **Not done:** no line-by-line prose comparison for Condensed rows; no independent verifier pass; no print or human test.

## 4. GM-only passages (not reproduced)
GM-only, covered by RR-B3:

- Investigation: GM-06 — Investigation and Evidence GM Tables (CAN-016#gm-06--investigation-and-evidence-gm-tables)
- Psychology: GM-04 — Psychology: Stress, Resilience and Major Events (CAN-022#gm-04--psychology-stress-resilience-and-major-events)
- Resolution: GM-01 — Difficulty and Checks Quick Reference (CAN-023#gm-01--difficulty-and-checks-quick-reference)
- Social Interaction: GM-07 — Social Interaction and Reputation GM Tables (CAN-025#gm-07--social-interaction-and-reputation-gm-tables)

Note: four GM-audience headings (GM-01, GM-04, GM-06, GM-07) contain subsections the Rule-Level Index classes as Shared. Their content duplicates the owning F-sections and was reproduced from those; the printable GM forms, clue routing table, evidence card, NPC social card and fast GM record are not reproduced here. Rows carry a note.

## 5. Findings
Facts only; no solutions are chosen here.
1. **F07A authority.** F07A's header says Proposed, playtest required, except §2.4 age bands, Gentle and No-death variants, and OD-32 successor and retirement; the Rule-Level Index classes §1 prompts Approved (K). Only index-and-header-agreeing items are in A-07.
2. **CAN-017 Occupational Attribute Development.** All 5 index rows are Unresolved although the file states Approved 2026-12-12 and Attributes and Character Creation (Approved) rely on it. Not reproduced; A-09 carries an `[UNRESOLVED: see Findings]` marker. The per-occupation award rows are in the archive.
3. **CAN-007 Competency Assessment Approval.** All 7 rows are Unresolved and excluded, but Advancement and Competencies point to it for the R-01.1 to R-01.3 rubric (operative reference to unresolved material).
4. **C6/C5 training-hour inversion.** The source flags it for owner review; A-05 and A-08 reproduce the table as written with the flag.
5. **F10A and F10B.** The F10A header says working procedures are proposed for tabletop playtest while the index classes the sections Approved; F10B ledger entry types A3 and A4 are Proposed while §5 is indexed Approved. A-08 gives the procedures as [PROVISIONAL] and lists ledger entry types as field list only.
6. **Blackbox reference values inside Character Creation.** The canonical reconciliation embeds BP/SL/DZ budgets and a $2,500 funds value. A-07 labels them reference-only, not universal defaults. Starting inventory packages and kits are pointer-only.
7. **F16A legal clocks.** The F16A header says OD-29 approves the severity ladder and clocks; the clock paragraph is labelled Proposed 2026-12-13 (D-P2-07) and §§3 and 4 are indexed Mixed. A-12 reproduces the 4/6/8 sizes (also stated in U11) and does not reproduce the clock-advance procedure.
8. **Investigation target figures.** The U11 rebuilt summary states security targets 3/6/6/10 for grades 1 to 4; F15A states the specialized targets are 2, 3, 3 and 5 ("half the grade's former figure rounded up"). A-13 uses F15A (2/3/3/5) and the tracker sizes 4/6/8/12.
9. **Inventory Rules F17B to F17D.** F17B and F17C headers are Proposed while their child rows are indexed Approved (K). Not reproduced (no-market profile candidates, activation, representative dates). Section 10 (magical and specialized equipment) is Proposed extension and excluded. F17A "carried item with no listed mass" is Proposed and excluded. The U12 detail text says "Quick/Casual proposed" while §11 lists all six configurations; A-11 shows the §11 table.
10. **Time and Actions.** Aim, Hide, Hunker down, special surprise round, Delay and Ready are Proposed marked provisions inside sections the index classes Mixed or Approved; excluded from A-06.
11. **Skills.** F09B "Example difficulties by skill" is Proposed (playtest required) and excluded; decision tables and class illustrations are not reproduced.
12. **Resolution.** U03 decision tables (indexed Mixed, proposal wording) and the Game Foundations §6 mission statement and the "Proposed rule references 2026-12-07" are excluded as Proposed.
13. **GM headings with Shared subsections.** See section 4 note. The classification boundary for GM-01 (Resolution), GM-04 (Psychology), GM-06 (Investigation) and GM-07 (Social Interaction) should be confirmed by RR-B3 so a rule is not published in two audiences by mistake.
14. **Method limits.** Condensed rows (20) and prose-only Included rows rest on a word-overlap check, not a line-by-line read. Pointer-only classification of Game Foundations historical, glossary and rules-index sections follows the aid scope (rules, not provenance); Game Foundations Part 1 glossary is condensed to selected terms in A-01.

## 6. Section dispositions
Columns: anchor reference, section, index status, audience, disposition, aid or reason, notes.

### Advancement and Training (A-08)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-001#advancement-and-training | Advancement and Training | Approved | Shared | Included | A-08 (prose; 66% of significant words present) |  |
| CAN-001#u06--full-recovered-owner-approved-design-provisions | U06 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-001#1-general-skill-advancement | 1. General skill advancement | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#2-attribute-advancement | 2. Attribute advancement | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#3-competency-advancement | 3. Competency advancement | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#4-training-methods | 4. Training methods | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#5-universal-training-calculator | 5. Universal training calculator | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#6-class-abilities-and-supernatural-development | 6. Class abilities and supernatural development | Approved | Shared | Condensed | A-08 (prose; only 39% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-001#7-cdr-and-learning-capacity | 7. CDR and learning capacity | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#8-career-and-class-evolution | 8. Career and class evolution | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#9-adaptation-and-downtime | 9. Adaptation and downtime | Mixed | Shared | Included | A-08 (prose; 75% of significant words present) |  |
| CAN-001#10-decisions-requiring-approval | 10. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-001#u06--recovered-detailed-provisions | U06 — Recovered detailed provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-001#training-reference-defaults | Training reference defaults | Mixed | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#owner-approved-universal-application--u06 | Owner-approved universal application — U06 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-001#f10--advancement-and-career-evolution | F10 — Advancement and Career Evolution | Approved | Shared | Included | A-08 (prose; 72% of significant words present) |  |
| CAN-001#1-general-skill-advancement-1 | 1. General skill advancement | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#2-attributes | 2. Attributes | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#3-competency-advancement-1 | 3. Competency advancement | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#4-adaptation | 4. Adaptation | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#character-development-plan-at-transitions | Character Development Plan at transitions | Mixed | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#5-shared-development-ledger | 5. Shared development ledger | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#6-career-evolution | 6. Career evolution | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#8-analytical-balance | 8. Analytical balance | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#9-related-rules | 9. Related rules | Approved | Shared | Included | A-08 (prose; 65% of significant words present) |  |
| CAN-001#10-validation-addendum | 10. Validation addendum | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#approved-supporting-prerequisite-equivalency--2026-11-26 | Approved supporting-prerequisite equivalency — 2026-11-26 | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#approved-cdr-revision--2026-11-26 | Approved CDR revision — 2026-11-26 | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#post-play-corrections-p | Post-play corrections (P) | Mixed | Shared | Included (partial values) | A-08 (cited) | Values not matched in A-08: 3.2, 3.4 |
| CAN-001#f10a--everyday-life-and-personal-development | F10A — Everyday life and personal development | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#1-structured-downtime-block-51 | 1. Structured downtime (Block 5.1) | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#2-personal-and-group-objectives-block-52 | 2. Personal and group objectives (Block 5.2) | Approved | Shared | Included | A-08 (prose; 59% of significant words present) |  |
| CAN-001#3-character-connections-block-53 | 3. Character connections (Block 5.3) | Approved | Shared | Included | A-08 (prose; 66% of significant words present) |  |
| CAN-001#4-professional-credentials-block-54 | 4. Professional credentials (Block 5.4) | Approved | Shared | Included | A-08 (prose; 69% of significant words present) |  |
| CAN-001#credential-procedure-author-decision-d3-2026-12-13-provisional-playtest-required | Credential procedure (author decision D3, 2026-12-13; provisional, playtest required) | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#5-personal-obligations-and-events-block-55 | 5. Personal obligations and events (Block 5.5) | Approved | Shared | Included | A-08 (prose; 64% of significant words present) |  |
| CAN-001#6-record-and-playtest | 6. Record and playtest | Approved | Shared | Included (partial values) | A-08 | Values not matched in A-08: 5.6 |
| CAN-001#7-optional-guidance-development-directions-and-shared-stories | 7. Optional guidance: development directions and shared stories | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#f10b--advancement-checkpoints-skill-checkpoint-rolls-and-attribute-advancement | F10B — Advancement Checkpoints (skill checkpoint rolls and attribute advancement) | Mixed | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#1-three-checkpoints | 1. Three checkpoints | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#2-skill-checkpoint-roll-restated-from-f10 | 2. Skill checkpoint roll (restated from F10) | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#3-attribute-advancement | 3. Attribute advancement | Mixed | Shared | Included | A-08 (cited) |  |
| CAN-001#4-order-at-a-close-approved-2026-12-01 | 4. Order at a close *(approved 2026-12-01)* | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#5-records-for-the-shared-development-ledger | 5. Records for the shared development ledger | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#open-learning-and-competency-advancement--approved-reconciliation | Open learning and competency advancement — approved reconciliation | Approved | Shared | Included | A-08 (cited) |  |
| CAN-001#qualifying-modes | Qualifying modes | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#downtime-and-field-ledger | Downtime and field ledger | Approved | Shared | Included | A-08 (prose; 76% of significant words present) |  |
| CAN-001#advancement | Advancement | Approved | Shared | Included | A-08 (prose; 87% of significant words present) |  |
| CAN-001#integration-status | Integration status | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#approved-training-progression-revision--2026-11-26 | Approved training progression revision — 2026-11-26 | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#base-hours | Base hours | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#learning-credit-modes | Learning-credit modes | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#time-ledger-and-blended-downtime | Time ledger and blended downtime | Approved | Shared | Included | A-08 (prose; 95% of significant words present) |  |
| CAN-001#certification-and-safeguards | Certification and safeguards | Approved | Shared | Included | A-08 (prose; 89% of significant words present) |  |
| CAN-001#open-learning-parity | Open-learning parity | Approved | Shared | Included | A-08 (all numeric values present) |  |
| CAN-001#occupational-training-examples-and-resource-requirements | Occupational training examples and resource requirements | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#competency-reference | Competency reference | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#practice-by-occupation | Practice by occupation | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#manual-learning-and-transition-charts | Manual learning and transition charts | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-01-catalogue-coverage-blackbox-reference-profiles | MC-01 Catalogue coverage (Blackbox reference profiles) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-02-progression-and-proficiency-core | MC-02 Progression and proficiency (Core) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-03-training-hours-by-complexity-core | MC-03 Training hours by complexity (Core) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-04-complexity-4-worked-example-core | MC-04 Complexity 4 worked example (Core) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-05-learning-capacity-by-configuration-blackbox-reference-bundles | MC-05 Learning capacity by configuration (Blackbox reference bundles) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-06-learning-queue-and-eligibility-flow-coregm-handbook | MC-06 Learning queue and eligibility flow (Core/GM Handbook) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-07-leadership-transition-example-transition-handbook | MC-07 Leadership transition example (Transition Handbook) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-08--source-table-6-cdr-and-capacity | MC-08 — Source table 6: CDR and capacity | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-08--source-table-7-cdr-and-capacity | MC-08 — Source table 7: CDR and capacity | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-08--source-table-8-eligibility-and-prerequisite-efficiency | MC-08 — Source table 8: Eligibility and prerequisite efficiency | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-11-universal-competency-modifier-core | MC-11 Universal competency modifier (Core) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#b1--training-days-calculator-undiscounted-complexity-4 | B.1 — Training days calculator (undiscounted complexity 4) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#mc-08--cross-era-manuscript-reference | MC-08 — Cross-era manuscript reference | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#source-table-1-transitional-skill-deficit-system--delegated-extension-to-17 | Source table 1: Transitional Skill Deficit System — delegated extension to 1.7 | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-001#source-table-2-occupational-career-examples--manuscript-reference | Source table 2: Occupational career examples — manuscript reference | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |

### Attributes (A-03)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-003#attributes | Attributes | Approved | Shared | Included | A-03 (heading or short text; no numeric values) |  |
| CAN-003#u02--full-recovered-owner-approved-design-provisions | U02 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-003#1-existing-attribute-mechanics | 1. Existing attribute mechanics | Approved | Shared | Included | A-03 (cited) |  |
| CAN-003#2-derived-statistics | 2. Derived statistics | Approved | Shared | Included | A-03 (cited) |  |
| CAN-003#3-universalization-changes | 3. Universalization changes | Mixed | Shared | Condensed | A-03 (prose; only 44% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-003#4-species-and-supernatural-considerations | 4. Species and supernatural considerations | Approved | Shared | Included (partial values) | A-03 (cited) | Values not matched in A-03: 11, 14 |
| CAN-003#5-attribute-recording | 5. Attribute recording | Approved | Shared | Included | A-03 (cited) |  |
| CAN-003#6-decisions-requiring-approval | 6. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-003#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-003#u02--recovered-detailed-provisions | U02 — Recovered detailed provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-003#owner-approved-universal-application--u02-2026-12-20 | Owner-approved universal application — U02 (2026-12-20) | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-003#reading-the-sheet--owner-ruling-2026-12-12 | Reading the sheet — owner ruling, 2026-12-12 | Approved | Shared | Included (partial values) | A-03 (cited) | Values not matched in A-03: 468897 |
| CAN-003#f072--attribute-allocation | F07.2 — Attribute Allocation | Approved | Shared | Included | A-03 (cited) |  |
| CAN-003#generate-seven-scores | Generate seven scores | Approved | Shared | Included | A-03 (all numeric values present) |  |
| CAN-003#standard-array-at-native-creation | Standard Array at native creation | Approved | Shared | Included | A-03 (all numeric values present) |  |
| CAN-003#random-attribute-generation | Random Attribute Generation | Approved | Shared | Included (partial values) | A-03 | Values not matched in A-03: 78 |
| CAN-003#apply-the-primary-once | Apply the primary once | Approved | Shared | Included (partial values) | A-03 | Values not matched in A-03: 14, 150, 20, 22, 27, 31, 36, 38, 41, 43, 46, 51, 54, 63 … |

### Character Creation (A-07)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-004#character-creation | Character Creation | Approved | Shared | Included | A-07 (prose; 54% of significant words present) |  |
| CAN-004#u04--full-recovered-owner-approved-design-provisions | U04 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-004#1-universal-character-creation-sequence | 1. Universal character creation sequence | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 16, 17 |
| CAN-004#2-character-development-pathways | 2. Character development pathways | Approved | Shared | Included | A-07 (prose; 59% of significant words present) |  |
| CAN-004#3-existing-creation-budgets | 3. Existing creation budgets | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#4-character-identity | 4. Character identity | Approved | Shared | Included | A-07 (prose; 62% of significant words present) |  |
| CAN-004#5-starting-resources | 5. Starting resources | Approved | Shared | Included | A-07 (prose; 71% of significant words present) |  |
| CAN-004#6-character-validation | 6. Character validation | Approved | Shared | Included | A-07 (prose; 83% of significant words present) |  |
| CAN-004#7-decisions-requiring-approval | 7. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-004#u04--rebuilt-universal-procedures | U04 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-004#universal-creation-workflow | Universal creation workflow | Approved | Shared | Included (partial values) | A-07 (cited) | Values not matched in A-07: 16, 17, 2060 |
| CAN-004#owner-approved-universal-application--u04 | Owner-approved universal application — U04 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-004#f07--character-creation | F07 — Character Creation | Approved | Shared | Included | A-07 (heading or short text; no numeric values) |  |
| CAN-004#f071--character-creation-sequence | F07.1 — Character Creation Sequence | Approved | Shared | Condensed | A-07 (prose; only 38% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-004#711-purpose | 7.1.1 Purpose | Approved | Shared | Included | A-07 (prose; 79% of significant words present) |  |
| CAN-004#712-character-creation-stages | 7.1.2 Character Creation Stages | Approved | Shared | Included (partial values) | A-07 (cited) | Values not matched in A-07: 7.1.17 |
| CAN-004#713-campaign-configuration | 7.1.3 Campaign Configuration | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#714-character-concept | 7.1.4 Character Concept | Approved | Shared | Included | A-07 (prose; 86% of significant words present) |  |
| CAN-004#715-attribute-allocation | 7.1.5 Attribute Allocation | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 45 |
| CAN-004#716-occupational-selection | 7.1.6 Occupational Selection | Approved | Shared | Included | A-07 (prose; 95% of significant words present) |  |
| CAN-004#717-occupational-grant-application | 7.1.7 Occupational Grant Application | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#718-personal-skill-allocation | 7.1.8 Personal Skill Allocation | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#719-competency-development | 7.1.9 Competency Development | Approved | Shared | Included | A-07 (prose; 84% of significant words present) |  |
| CAN-004#7110-specialization-selection | 7.1.10 Specialization Selection | Approved | Shared | Included | A-07 (prose; 71% of significant words present) |  |
| CAN-004#7111-personal-history-and-occupational-advantages | 7.1.11 Personal History and Occupational Advantages | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 2.5 |
| CAN-004#7112-derived-statistics | 7.1.12 Derived Statistics | Approved | Shared | Included | A-07 (prose; 71% of significant words present) |  |
| CAN-004#7113-starting-resources | 7.1.13 Starting Resources | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 1500, 2500 |
| CAN-004#7114-character-validation | 7.1.14 Character Validation | Approved | Shared | Included | A-07 (cited) |  |
| CAN-004#7115-dependency-management | 7.1.15 Dependency Management | Approved | Shared | Included | A-07 (prose; 87% of significant words present) |  |
| CAN-004#7116-character-finalization | 7.1.16 Character Finalization | Approved | Shared | Included | A-07 (cited) |  |
| CAN-004#7117-acceptance-criteria | 7.1.17 Acceptance Criteria | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 468897 |
| CAN-004#f07--character-creation-remaining-requirements | F07 — Character Creation: Remaining Requirements | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#f072--attribute-allocation | F07.2 — Attribute Allocation | Approved | Shared | Included | A-07 (heading or short text; no numeric values) |  |
| CAN-004#f073--occupation-selection | F07.3 — Occupation Selection | Approved | Shared | Included | A-07 (prose; 82% of significant words present) |  |
| CAN-004#f074--skill-allocation | F07.4 — Skill Allocation | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#f075--competency-selection | F07.5 — Competency Selection | Approved | Shared | Included | A-07 (prose; 80% of significant words present) |  |
| CAN-004#f076--specializations | F07.6 — Specializations | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#f077--derived-statistics | F07.7 — Derived Statistics | Approved | Shared | Included | A-07 (prose; 55% of significant words present) |  |
| CAN-004#f078--starting-resources | F07.8 — Starting Resources | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 1500, 2500 |
| CAN-004#f079--character-background | F07.9 — Character Background | Approved | Shared | Included | A-07 (prose; 85% of significant words present) |  |
| CAN-004#f0710--character-validation | F07.10 — Character Validation | Approved | Shared | Included | A-07 (cited) |  |
| CAN-004#f0711--worked-examples | F07.11 — Worked Examples | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#f0712--documentation-and-testing | F07.12 — Documentation and Testing | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#canonical-reconciliation--controlling-rules-references | Canonical reconciliation — controlling rules references | Approved | Shared | Included (partial values) | A-07 (cited) | Values not matched in A-07: 19, 22, 4.1, 68 |
| CAN-004#numerical-verification-fixtures | Numerical verification fixtures | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#validation-disposition | Validation disposition | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#language-capability | Language capability | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#f07a--personal-identity-age-and-succession | F07A — Personal Identity, Age and Succession | Mixed | Shared | Included | A-07 (cited) |  |
| CAN-004#1-personal-identity-prompts-optional | 1. Personal identity prompts (optional) | Approved | Shared | Included | A-07 (prose; 61% of significant words present) |  |
| CAN-004#personal-dossier | Personal dossier | Approved | Shared | Included | A-07 (prose; 58% of significant words present) |  |
| CAN-004#2-age | 2. Age | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#21-age-is-history-apart-from-the-24-trade-p | 2.1 Age is history, apart from the 2.4 trade *(P)* | Mixed | Shared | Included (partial values) | A-07 | Values not matched in A-07: 24, 35, 62 |
| CAN-004#22-guidance-for-describing-age | 2.2 Guidance for describing age | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 45 |
| CAN-004#23-optional-long-campaign-aging-review-p | 2.3 Optional: long-campaign aging review *(P)* | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#24-starting-age-bands-standard-approved-by-jason-2026-12-01 | 2.4 Starting age bands (standard, approved by Jason 2026-12-01) | Mixed | Shared | Included (partial values) | A-07 | Values not matched in A-07: 52 |
| CAN-004#3-death-retirement-and-the-successor | 3. Death, retirement and the successor | Mixed | Shared | Included (partial values) | A-07 | Values not matched in A-07: 3.2, 3.4 |
| CAN-004#31-defaults | 3.1 Defaults | Approved | Shared | Included | A-07 (prose; 77% of significant words present) |  |
| CAN-004#32-making-the-successor-od-32-approved-working-procedure-f36-required | 3.2 Making the successor (OD-32 approved working procedure; F36 required) | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#33-retirement-od-32-approved | 3.3 Retirement (OD-32 approved) | Approved | Shared | Included (partial values) | A-07 | Values not matched in A-07: 1.7 |
| CAN-004#34-scheduling-od-32-approved | 3.4 Scheduling (OD-32 approved) | Approved | Shared | Included | A-07 (prose; 59% of significant words present) |  |
| CAN-004#4-quick-reference | 4. Quick reference | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#f07b--languages | F07B — Languages | Mixed | Shared | Included (partial values) | A-07 (cited) | Values not matched in A-07: 3.3, 5.7 |
| CAN-004#record-what-you-can-communicate | Record what you can communicate | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#use-a-language | Use a language | Approved | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#learn-a-language | Learn a language | Mixed | Shared | Included | A-07 (all numeric values present) |  |
| CAN-004#assess-a-language-milestone | Assess a language milestone | Mixed | Shared | Included | A-07 (prose; 80% of significant words present) |  |
| CAN-004#translation-interpretation-and-sign-language | Translation, interpretation and sign language | Approved | Shared | Included | A-07 (prose; 94% of significant words present) |  |
| CAN-004#character-sheet-record | Character sheet record | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#starting-inventory-packages | Starting inventory packages | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#six-pregen-specific-corrections-2026-11-25 | Six pregen-specific corrections (2026-11-25) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#rules-this-implements-historical-source-design-notes-26-unchanged | Rules this implements (historical source: DESIGN-NOTES 2.6, unchanged) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#package-structure | Package structure | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#per-occupation-kits-352 | Per-occupation kits (352) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#detailed-starting-package-records | Detailed starting package records | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#ordinary-personal-kits-after-separating-shared-access | Ordinary personal kits after separating shared access | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#extras-and-reference-totals | Extras and reference totals | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-004#access-candidates-and-occupation-guidance | Access candidates and occupation guidance | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |

### Competencies (A-05)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-006#competencies | Competencies | Approved | Shared | Included | A-05 (heading or short text; no numeric values) |  |
| CAN-006#u05--full-recovered-owner-approved-design-provisions | U05 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-006#4-competency-framework | 4. Competency framework | Approved | Shared | Included | A-05 (cited) |  |
| CAN-006#5-universal-competency-library | 5. Universal competency library | Approved | Shared | Included (partial values) | A-05 | Values not matched in A-05: 550 |
| CAN-006#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-006#u05--rebuilt-universal-provisions | U05 — Rebuilt universal provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-006#competency-catalogue-and-class-interface | Competency catalogue and class interface | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-006#owner-approved-universal-application--u05 | Owner-approved universal application — U05 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-006#blackbox-protocol--skill-notes | Blackbox Protocol — Skill Notes | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-006#approved-training-progression-and-active-days-2026-11-26 | Approved training progression and active days (2026-11-26) | Approved | Shared | Included | A-05 (cited) |  |
| CAN-006#universal-competency-modifier-ccdd-20 | Universal competency modifier (CCDD-20) | Approved | Shared | Included | A-05 (cited) |  |
| CAN-006#record-conventions | Record conventions | Approved | Shared | Included | A-05 (cited) |  |
| CAN-006#professional-language-competencies | Professional language competencies | Approved | Shared | Included (partial values) | A-05 (cited) | Values not matched in A-05: 3.3 |
| CAN-006#minimum-language-ratings | Minimum language ratings | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#recorded-levels-without-language-ratings | Recorded levels without language ratings | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#g-099-professional-applications | G-099 professional applications | Mixed | Shared | Included | A-05 (cited) |  |
| CAN-006#g-100-supporting-record | G-100 supporting record | Mixed | Shared | Included | A-05 (cited) |  |
| CAN-006#profile-neutral-professional-qualification-routes-ccdd-22 | Profile-neutral professional qualification routes (CCDD-22) | Approved | Shared | Included | A-05 (cited) |  |
| CAN-006#competency-roster | Competency roster | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-006#approved-training-progression-and-active-days-2026-11-26-1 | Approved training progression and active days (2026-11-26) | Approved | Shared | Included (partial values) | A-05 | Values not matched in A-05: 350 |
| CAN-006#complexity-1 | Complexity 1 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-2 | Complexity 2 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-3 | Complexity 3 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-4 | Complexity 4 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-5 | Complexity 5 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-6 | Complexity 6 | Approved | Shared | Included | A-05 (all numeric values present) |  |
| CAN-006#complexity-7 | Complexity 7 | Approved | Shared | Included | A-05 (all numeric values present) |  |

### Competency Assessment Approval (A-05 (none))
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-007#r-011--common-competency-assessment-rubric | R-01.1 — Common Competency Assessment Rubric | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#r-012--advancement-workflow | R-01.2 — Advancement workflow | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#r-013--assessment-ledger | R-01.3 — Assessment ledger | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#paper-lookup-for-r-0113 | Paper lookup for R-01.1–3 | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#individual-assessment-records | Individual assessment records | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#evidence-families | Evidence families | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-007#competency-records | Competency records | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |

### Game Foundations (A-01)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-013#game-foundations | Game Foundations | Approved | Shared | Condensed | A-01 (prose; only 48% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-013#u01--full-recovered-owner-approved-design-provisions | U01 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-013#1-foundational-design-principles | 1. Foundational design principles | Approved | Shared | Included | A-01 (all numeric values present) |  |
| CAN-013#2-foundation-boundaries | 2. Foundation boundaries | Approved | Shared | Included | A-01 (prose; 56% of significant words present) |  |
| CAN-013#3-treatment-of-existing-blackbox-material | 3. Treatment of existing Blackbox material | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#4-mechanical-inheritance | 4. Mechanical inheritance | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#5-universalization-acceptance-requirements | 5. Universalization acceptance requirements | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#6-proposed-foundation-mission-statement | 6. Proposed Foundation mission statement | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-013#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-013#confirmed-workflow-and-source-limitations | Confirmed workflow and source limitations | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#u01--rebuilt-universal-provisions | U01 — Rebuilt universal provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-013#foundation-identity-and-boundaries | Foundation identity and boundaries | Approved | Shared | Included | A-01 (cited) |  |
| CAN-013#binding-owner-documentation-and-approval-governance--2026-12-20 | Binding owner documentation and approval governance — 2026-12-20 | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#owner-approved-universal-application--u01 | Owner-approved universal application — U01 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-013#f01--game-identity-and-design-philosophy | F01 — Game identity and design philosophy | Approved | Shared | Included | A-01 (cited) |  |
| CAN-013#f0101--c-modern-investigation-and-survival-rpg-approved | F01.01 — C: Modern investigation and survival RPG (Approved) | Approved | Shared | Included | A-01 (prose; 58% of significant words present) |  |
| CAN-013#f0102--d-adaptive-modular-realism-approved | F01.02 — D: Adaptive modular realism (Approved) | Approved | Shared | Included | A-01 (prose; 64% of significant words present) |  |
| CAN-013#f0103--d-independent-tabletop-approved | F01.03 — D: Independent tabletop (Approved) | Approved | Shared | Included | A-01 (prose; 64% of significant words present) |  |
| CAN-013#f0104--c-occupation-foundation-with-unrestricted-evolution-approved | F01.04 — C: Occupation foundation with unrestricted evolution (Approved) | Approved | Shared | Included | A-01 (prose; 52% of significant words present) |  |
| CAN-013#f0105--c-modular-genre-integration-approved | F01.05 — C: Modular genre integration (Approved) | Approved | Shared | Condensed | A-01 (prose; only 41% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-013#f0106--d-unified-modular-mechanics-approved | F01.06 — D: Unified modular mechanics (Approved) | Approved | Shared | Included | A-01 (prose; 70% of significant words present) |  |
| CAN-013#f0107--d-narrative-and-simulation-integration-approved | F01.07 — D: Narrative and simulation integration (Approved) | Approved | Shared | Included | A-01 (prose; 69% of significant words present) |  |
| CAN-013#f0108--d-progressive-accessibility-approved | F01.08 — D: Progressive accessibility (Approved) | Approved | Shared | Included | A-01 (all numeric values present) |  |
| CAN-013#f0109--d-official-foundation-with-native-homebrew-approved | F01.09 — D: Official foundation with native homebrew (Approved) | Approved | Shared | Condensed | A-01 (prose; only 46% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-013#f0110--d-living-game-with-stable-foundation-approved | F01.10 — D: Living game with stable foundation (Approved) | Approved | Shared | Condensed | A-01 (prose; only 41% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-013#approved-development-guardrails | Approved development guardrails | Approved | Shared | Included | A-01 (prose; 54% of significant words present) |  |
| CAN-013#current-rules-reconciliation--2026-11-27 | Current rules reconciliation — 2026-11-27 | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f02--setting-structure-and-timeline-continuity | F02 — Setting structure and timeline continuity | Approved | Shared | Included | A-01 (all numeric values present) |  |
| CAN-013#preliminary-cross-cutting-decisions | Preliminary cross-cutting decisions | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f0202--official-world-history-and-canon | F02.02 — Official world history and canon | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f0203--geographic-scope | F02.03 — Geographic scope | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f0204--collapse-causes-and-initiating-events | F02.04 — Collapse causes and initiating events | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f0205--setting-transition-requirements | F02.05 — Setting transition requirements | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f020610 | F02.06–10 | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#current-decisions-and-superseded-pending-notes--2026-11-27 | Current decisions and superseded pending notes — 2026-11-27 | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#campaign-overlay-concordance--2026-12-03 | Campaign overlay concordance — 2026-12-03 | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#f0202-canon-principles-and-session-zero | F02.02 canon principles and Session Zero | Approved | Shared | Included | A-01 (heading or short text; no numeric values) |  |
| CAN-013#part-1--the-fifteen-canon-principles-approved-2026-11-25 | Part 1 — The fifteen canon principles (approved 2026-11-25) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#part-2--session-zero-approved-2026-11-25 | Part 2 — Session Zero (approved 2026-11-25) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#worksheet-topics | Worksheet topics | Approved | Shared | Included | A-01 (all numeric values present) |  |
| CAN-013#output | Output | Approved | Shared | Included (partial values) | A-01 | Values not matched in A-01: 2.6 |
| CAN-013#gamemaster-and-player-authority | Gamemaster and Player Authority | Approved | Shared | Included | A-01 (cited) |  |
| CAN-013#foundation-summary | Foundation Summary | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#consolidated-foundation-authorization--2026-11-24 | Consolidated foundation authorization — 2026-11-24 | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#foundation-review | Foundation review | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#reconciled-current-state-summary--2026-11-27 | Reconciled current-state summary — 2026-11-27 | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#glossary-and-rules-index-historical-source-design-notes-93-and-94 | Glossary and rules index (historical source: DESIGN-NOTES 9.3 and 9.4) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#part-1--glossary | Part 1 — Glossary | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#part-2--rules-index-and-owning-book | Part 2 — Rules index and owning book | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#historical-section-numbers | Historical section numbers | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#where-each-rule-code-lives | Where each rule code lives | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#2026-11-26-rule-update | 2026-11-26 rule update | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#block-3-glossary-supplement-p | Block 3 glossary supplement (P) | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#block-3-ownership-expansion-p | Block 3 ownership expansion (P) | Mixed | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#handbook-rule-references-2026-12-03 | Handbook rule references (2026-12-03) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-013#proposed-rule-references-2026-12-07-none-approved-unless-stated | Proposed rule references (2026-12-07; none approved unless stated) | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-013#repository-architecture-note--nonmechanical-documentation-amendment-2026-12-22 | Repository architecture note — nonmechanical documentation amendment (2026-12-22) | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |

### Inventory Rules (A-11)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-015#inventory-rules | Inventory Rules | Approved | Shared | Condensed | A-11 (prose; only 43% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-015#u12--full-recovered-owner-approved-design-provisions | U12 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#1-universal-inventory-structure | 1. Universal inventory structure | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#2-universal-equipment-categories | 2. Universal equipment categories | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#3-standardized-equipment-records | 3. Standardized equipment records | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#4-universal-carrying-capacity | 4. Universal carrying capacity | Approved | Shared | Included (partial values) | A-11 (cited) | Values not matched in A-11: 99 |
| CAN-015#5-encumbrance | 5. Encumbrance | Approved | Shared | Included (partial values) | A-11 (cited) | Values not matched in A-11: 66.0 |
| CAN-015#6-equipment-condition-and-maintenance | 6. Equipment condition and maintenance | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#7-equipment-quality | 7. Equipment quality | Mixed | Shared | Included | A-11 (cited) |  |
| CAN-015#8-equipment-availability | 8. Equipment availability | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#9-historical-and-technological-applicability | 9. Historical and technological applicability | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#10-magical-and-specialized-equipment | 10. Magical and specialized equipment | Mixed | Shared | Excluded | Proposed mechanic within a Mixed section (marked provisions); not reproduced |  |
| CAN-015#11-inventory-complexity-configurations | 11. Inventory complexity configurations | Mixed | Shared | Included | A-11 (cited) |  |
| CAN-015#12-decisions-requiring-approval | 12. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#source-conflict--workmanship-source-lines-67416764-and-92779406 | Source conflict — workmanship (source lines 6741–6764 and 9277–9406) | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#u12--recovered-detailed-provisions | U12 — Recovered detailed provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#encumbrance-and-stock-detail | Encumbrance and stock detail | Approved | Shared | Included (partial values) | A-11 (cited) | Values not matched in A-11: 173 |
| CAN-015#owner-approved-universal-application--u12 | Owner-approved universal application — U12 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-015#f17-equipment-and-inventory | F17 Equipment and Inventory | Approved | Shared | Condensed | A-11 (prose; only 35% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-015#item-and-stock-model | Item and stock model | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#capability-and-load | Capability and load | Approved | Shared | Included (partial values) | A-11 | Values not matched in A-11: 2.2046226218, 7.1 |
| CAN-015#modes-and-records | Modes and records | Approved | Shared | Included | A-11 (prose; 82% of significant words present) |  |
| CAN-015#approved-calibration-2026-11-25 | Approved calibration (2026-11-25) | Approved | Shared | Included (partial values) | A-11 | Values not matched in A-11: 7.1 |
| CAN-015#combat-statistics-approved-2026-11-30-playtest-required | Combat statistics (approved 2026-11-30, playtest required) | Approved | Shared | Included | A-11 (all numeric values present) |  |
| CAN-015#campaign-inventory-and-supply--tabletop-scope | Campaign inventory and supply — tabletop scope | Approved | Shared | Included | A-11 (prose; 69% of significant words present) |  |
| CAN-015#block-4-what-to-track-on-paper-author-direction-2026-12-09 | Block 4: what to track on paper (author direction 2026-12-09) | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#f17a-carry-capacity-weight-classes-and-encumbrance | F17A: Carry capacity, weight classes and encumbrance | Mixed | Shared | Included | A-11 (prose; 72% of significant words present) |  |
| CAN-015#1-what-already-exists-kept | 1. What already exists (kept) | Approved | Shared | Included | A-11 (cited) |  |
| CAN-015#2-encumbrance-bands-p | 2. Encumbrance bands (P) | Mixed | Shared | Included | A-11 (cited) |  |
| CAN-015#3-weight-class-p-replaced-by-a-derived-field | 3. Weight class (P): replaced by a derived field | Mixed | Shared | Included (partial values) | A-11 | Values not matched in A-11: 101, 61 |
| CAN-015#4-training-to-carry-more-athletics-capacity-bonus-p | 4. Training to carry more: Athletics capacity bonus (P) | Mixed | Shared | Included (partial values) | A-11 (cited) | Values not matched in A-11: 99 |
| CAN-015#6-sheet-fields-all-fill-in | 6. Sheet fields (all fill in) | Approved | Shared | Included | A-11 (all numeric values present) |  |
| CAN-015#7-rulings-2026-12-01 | 7. Rulings (2026-12-01) | Approved | Shared | Included (partial values) | A-11 (cited) | Values not matched in A-11: 120, 159, 330, 44.5, 78, 8.9 |
| CAN-015#f17b-no-market-profile-campaign-date-applicability | F17B no-market profile campaign-date applicability | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-015#1-what-is-filtered-and-by-what | 1. What is filtered, and by what | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#2-owned-equipment-and-profile-transitions | 2. Owned equipment and profile transitions | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#3-representative-dates | 3. Representative dates | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#4-archetypes-whose-no-market-profile-eligibility-is-unresolved | 4. Archetypes whose no-market profile eligibility is unresolved | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#f17c--no-market-profile-local-candidates-assessment-and-activation-proposed | F17C — no-market profile local candidates: assessment and activation (PROPOSED) | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-015#1-a-distinct-class-no-r11-defaults | 1. A distinct class, no R11 defaults | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#2-item-classification | 2. Item classification | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#3-the-assessment-seven-factors | 3. The assessment (seven factors) | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#4-activation-states | 4. Activation states | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#5-the-gms-authority | 5. The GM's authority | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#7-open-decisions | 7. Open decisions | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#8-decision-of-2026-12-09-dr-18 | 8. Decision of 2026-12-09 (DR-18) | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#f17d-availability-codes-and-profile-access | F17D Availability codes and profile access | Mixed | Shared | Included | A-11 (prose; 59% of significant words present) |  |
| CAN-015#availability-codes | Availability codes | Mixed | Shared | Included | A-11 (cited) |  |
| CAN-015#restricted-equipment-access-across-campaign-profiles--marketplace-rules-2026-11-25 | Restricted-equipment access across campaign profiles — marketplace rules (2026-11-25) | Approved | Shared | Included (partial values) | A-11 | Values not matched in A-11: 2026 |
| CAN-015#no-market-profile-water-vessels | No-market profile water vessels | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#vessels | Vessels | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#proposed-local-candidates-by-settlement-and-year | Proposed local candidates by settlement and year | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-015#candidate-classes | Candidate Classes | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#resource-basis | Resource Basis | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#states-by-settlement-item-pairs | States By Settlement Item Pairs | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#items | Items | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#proposed-r9-vehicle-assignments | Proposed R9 vehicle assignments | Proposed | Shared | Excluded | Proposed status (Rule-Level Index) |  |
| CAN-015#counts | Counts | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#records | Records | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#looking-up-a-kit-when-the-supporting-eq-table-has-no-row | Looking up a kit when the supporting EQ table has no row | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#eq-146--distinct-kit-versions | EQ-146 — distinct kit versions | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#dr-17--approved-bundle-provisional-values-as-marked | DR-17 — Approved bundle, provisional values as marked | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#earlier-proposal--veterinary-and-animal-handling-kit | Earlier proposal — Veterinary and animal-handling kit | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#equipment-archetype-reference--partial | Equipment archetype reference — partial | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#estimation-policy-approved-2026-11-25 | Estimation policy (approved 2026-11-25) | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#communications | Communications | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#power | Power | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#lighting | Lighting | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#tools | Tools | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#medical | Medical | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#survival-and-shelter | Survival and shelter | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#protection | Protection | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#vehicles-and-transport | Vehicles and transport | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#agriculture-and-livestock | Agriculture and livestock | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#digital-and-investigation | Digital and investigation | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#trade-goods | Trade goods | Mixed | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#equipment-compendium--reference-boundaries | Equipment Compendium — reference boundaries | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#market-profile-equipment-manual--playtest-draft-2026-11-25 | Market profile equipment manual — playtest draft, 2026-11-25 | Approved | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#restored-archetype-rows-identifier-resolution-is-002 | Restored archetype rows (identifier resolution, IS-002) | Mixed | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |
| CAN-015#kit-items-without-a-catalogue-row | Kit items without a catalogue row | Mixed | Shared | Pointer-only | Campaign or Blackbox reference catalogue/profile record (CF-031); supplied by the campaign catalogue, not a Foundation rule |  |

### Investigation (A-13)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-016#investigation | Investigation | Approved | Shared | Condensed | A-13 (prose; only 31% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-016#u11--full-recovered-owner-approved-design-provisions | U11 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-016#1-universal-investigation-framework | 1. Universal investigation framework | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#2-investigation-across-genres | 2. Investigation across genres | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#3-security-and-barriers | 3. Security and barriers | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#4-alert-and-detection | 4. Alert and detection | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-016#u11--rebuilt-universal-procedures | U11 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-016#evidence-and-access-procedure | Evidence and access procedure | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#owner-approved-universal-application--u11 | Owner-approved universal application — U11 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-016#f15-investigation-and-evidence | F15 Investigation and Evidence | Approved | Shared | Condensed | A-13 (prose; only 40% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-016#case-construction | Case construction | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#evidence-and-puzzles | Evidence and puzzles | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#procedure-and-modes | Procedure and modes | Approved | Shared | Included (partial values) | A-13 | Values not matched in A-13: 55 |
| CAN-016#f15a--physical-security-and-entry | F15A — Physical Security and Entry | Mixed | Shared | Included (partial values) | A-13 | Values not matched in A-13: 27, 29 |
| CAN-016#1-principles | 1. Principles | Approved | Shared | Included | A-13 (prose; 68% of significant words present) |  |
| CAN-016#resolving-a-barrier-approved-playtest-required | Resolving a barrier (approved; playtest required) | Approved | Shared | Included (partial values) | A-13 (cited) | Values not matched in A-13: 020050, 20050 |
| CAN-016#f15b--technology-intrusion | F15B — Technology Intrusion | Mixed | Shared | Included (partial values) | A-13 | Values not matched in A-13: 29 |
| CAN-016#1-principles-1 | 1. Principles | Approved | Shared | Included | A-13 (prose; 67% of significant words present) |  |
| CAN-016#alert-and-system-resolution-approved-playtest-required | Alert and system resolution (approved; playtest required) | Approved | Shared | Included (partial values) | A-13 (cited) | Values not matched in A-13: 9 |
| CAN-016#f15c--infiltration-and-heist-subsystem | F15C — Infiltration and Heist Subsystem | Approved | Shared | Included (partial values) | A-13 | Values not matched in A-13: 29 |
| CAN-016#1-principles-2 | 1. Principles | Approved | Shared | Included | A-13 (prose; 56% of significant words present) |  |
| CAN-016#stage-1-owner-ruling--alert-scope | Stage 1 owner ruling — alert scope | Approved | Shared | Included (partial values) | A-13 (cited) | Values not matched in A-13: 68, 69, 7, 83 |
| CAN-016#running-an-operation-approved-optional-playtest-required | Running an operation (approved optional; playtest required) | Approved | Shared | Included | A-13 (cited) |  |
| CAN-016#gm-06--investigation-and-evidence-gm-tables | GM-06 — Investigation and Evidence GM Tables | Approved | GM | Excluded | GM-only, covered by RR-B3 |  |
| CAN-016#run-an-investigation | Run an investigation | Approved | Shared | Included | A-13 (prose; 76% of significant words present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-016#clue-routing-table | Clue routing table | Approved | Shared | Included | A-13 (prose; 94% of significant words present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-016#evidence-card | Evidence card | Approved | Shared | Included | A-13 (prose; 77% of significant words present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-016#f15d--questioning-disguise-and-fictional-false-records-od-30 | F15D — Questioning, disguise and fictional false records (OD-30) | Approved | Shared | Included | A-13 (cited) |  |

### Occupational Attribute Development (A-09 (none))
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-017#occupational-attribute-development | Occupational Attribute Development | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-017#choose-one-row | Choose one row | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-017#fill-in-the-sheet | Fill in the sheet | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-017#after-finalization | After finalization | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |
| CAN-017#primary-allocations-by-o-id | Primary allocations by O-ID | Unresolved | Shared | Excluded | Unresolved status (Rule-Level Index); see Findings |  |

### Occupations (A-09)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-019#occupations | Occupations | Approved | Shared | Included | A-09 (heading or short text; no numeric values) |  |
| CAN-019#u05--full-recovered-owner-approved-design-provisions | U05 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-019#6-occupational-framework | 6. Occupational framework | Approved | Shared | Included (partial values) | A-09 (cited) | Values not matched in A-09: 17, 19, 21, 23, 27, 28, 35, 62 |
| CAN-019#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-019#u05--rebuilt-universal-provisions | U05 — Rebuilt universal provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-019#occupation-and-class-coexistence | Occupation and class coexistence | Approved | Shared | Included | A-09 (cited) |  |
| CAN-019#owner-approved-universal-application--u05 | Owner-approved universal application — U05 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-019#primary-attribute-allocation | Primary attribute allocation | Mixed | Shared | Included (partial values) | A-09 | Values not matched in A-09: 807037 |
| CAN-019#f08--occupational-framework-and-structural-audit | F08 — Occupational framework and structural audit | Approved | Shared | Condensed | A-09 (prose; only 46% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-019#framework | Framework | Approved | Shared | Included (partial values) | A-09 (cited) | Values not matched in A-09: 19, 22, 6.5 |
| CAN-019#family-index | Family index | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#executed-structural-audit | Executed structural audit | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#occupational-packages-and-career-tracks--working-data | Occupational packages and career tracks — working data | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#reverse-career-index | Reverse career index | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#prerequisite-closure-amendment | Prerequisite closure amendment | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#occupation-differentiation-and-credential-review-2026-11-26 | Occupation differentiation and credential review (2026-11-26) | Approved | Shared | Included | A-09 (cited) |  |
| CAN-019#career-and-occupation-cross-reference | Career and occupation cross-reference | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#specialization-references | Specialization references | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#occupational-variations-and-qualifications | Occupational variations and qualifications | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#alternative-skills | Alternative skills | Approved | Shared | Included (partial values) | A-09 (cited) | Values not matched in A-09: 2.3 |
| CAN-019#specialization-applications | Specialization applications | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#qualification-checks | Qualification checks | Approved | Shared | Included | A-09 (cited) |  |
| CAN-019#advantage-checks | Advantage checks | Approved | Shared | Included (partial values) | A-09 (cited) | Values not matched in A-09: 19, 22 |
| CAN-019#occupation-details | Occupation details | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#occupational-adaptation-examples | Occupational adaptation examples | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |
| CAN-019#o-001--private-investigator | O-001 · Private Investigator | Approved | Shared | Pointer-only | Reference, catalogue, derived-analysis, example or historical record; operative values are stated in the owning procedure sections |  |

### Psychology (A-14)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-022#psychology | Psychology | Approved | Shared | Included | A-14 (heading or short text; no numeric values) |  |
| CAN-022#u10--full-recovered-owner-approved-design-provisions | U10 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-022#1-universal-psychological-system | 1. Universal psychological system | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#2-psychological-resilience | 2. Psychological resilience | Approved | Shared | Included (partial values) | A-14 | Values not matched in A-14: 35, 55, 60 |
| CAN-022#3-pressure-and-fear-resolution | 3. Pressure and fear resolution | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#4-universal-stress-bands | 4. Universal stress bands | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#5-stress-recovery | 5. Stress recovery | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#6-genre-specific-psychological-pressures | 6. Genre-specific psychological pressures | Approved | Shared | Condensed | A-14 (prose; only 16% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-022#7-supernatural-fear-corruption-and-madness | 7. Supernatural fear, corruption and madness | Approved | Shared | Condensed | A-14 (prose; only 49% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-022#8-persistent-psychological-conditions | 8. Persistent psychological conditions | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#9-dependence-and-recovery | 9. Dependence and recovery | Approved | Shared | Included | A-14 (all numeric values present) |  |
| CAN-022#10-optional-psychological-complexity | 10. Optional psychological complexity | Approved | Shared | Included | A-14 (prose; 67% of significant words present) |  |
| CAN-022#11-decisions-requiring-approval | 11. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-022#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-022#u10--rebuilt-universal-procedures | U10 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-022#persistent-pressure-and-optional-dependence | Persistent pressure and optional dependence | Approved | Shared | Included | A-14 (all numeric values present) |  |
| CAN-022#owner-approved-universal-application--u10 | Owner-approved universal application — U10 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-022#f14--psychological-mechanics | F14 — Psychological Mechanics | Approved | Shared | Included (partial values) | A-14 | Values not matched in A-14: 4.4 |
| CAN-022#pressure-and-resilience | Pressure and resilience | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#bands-and-functional-effects | Bands and functional effects | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#recovery-and-support | Recovery and support | Approved | Shared | Included (partial values) | A-14 (cited) | Values not matched in A-14: 8.3 |
| CAN-022#persistent-conditions-and-safety | Persistent conditions and safety | Approved | Shared | Included | A-14 (cited) |  |
| CAN-022#modes-and-records | Modes and records | Approved | Shared | Included | A-14 (prose; 74% of significant words present) |  |
| CAN-022#analytical-balance | Analytical balance | Approved | Shared | Included | A-14 (all numeric values present) |  |
| CAN-022#f14a--fear-and-pressure-examples | F14A — Fear and Pressure Examples | Approved | Shared | Included | A-14 (prose; 70% of significant words present) |  |
| CAN-022#gm-04--psychology-stress-resilience-and-major-events | GM-04 — Psychology: Stress, Resilience and Major Events | Approved | GM | Excluded | GM-only, covered by RR-B3 |  |
| CAN-022#1-set-up-once-per-character | 1. Set up once per character | Approved | Shared | Included | A-14 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-022#2-meaningful-pressure-event-one-wil-check | 2. Meaningful pressure event: one WIL check | Approved | Shared | Included | A-14 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-022#3-apply-the-current-band | 3. Apply the current band | Approved | Shared | Included | A-14 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-022#4-major-psychological-event-optional-lasting-consequence | 4. Major psychological event: optional lasting consequence | Approved | Shared | Included | A-14 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-022#5-recovery-table | 5. Recovery table | Approved | Shared | Included | A-14 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-022#6-fast-gm-record | 6. Fast GM record | Approved | Shared | Pointer-only | GM record form (printable by RR-B3 if needed) |  |
| CAN-022#f14b--fictional-dependence-and-recovery-od-30 | F14B — Fictional dependence and recovery (OD-30) | Approved | Shared | Included | A-14 (cited) |  |

### Resolution (A-02)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-023#resolution | Resolution | Approved | Shared | Included | A-02 (heading or short text; no numeric values) |  |
| CAN-023#u03--full-recovered-owner-approved-design-provisions | U03 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-023#1-universal-dice-system | 1. Universal dice system | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#2-degrees-of-success | 2. Degrees of success | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#foundation-wide-rounding-convention-cf-045 | Foundation-wide rounding convention (CF-045) | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#3-universal-difficulty-ladder | 3. Universal difficulty ladder | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#4-supporting-resolution-mechanics | 4. Supporting resolution mechanics | Approved | Shared | Included | A-02 (all numeric values present) |  |
| CAN-023#5-extended-task-resolution | 5. Extended task resolution | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#6-universalization-decisions | 6. Universalization decisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-023#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-023#u03--rebuilt-universal-procedures | U03 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-023#resolution-procedure | Resolution procedure | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#owner-approved-universal-application--u03 | Owner-approved universal application — U03 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-023#r01r06-core-resolution-rules-rule-owner | R01–R06 Core resolution rules (rule owner) | Approved | Shared | Included (partial values) | A-02 | Values not matched in A-02: 2.1, 2.6 |
| CAN-023#core-resolution-specification--audit-items-2126 | Core resolution specification — audit items 2.1–2.6 | Approved | Shared | Included | A-02 (prose; 82% of significant words present) |  |
| CAN-023#r01-direct-attribute-checks | R01 Direct attribute checks | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#r02-assistance-retries-and-extended-checks | R02 Assistance, retries and extended checks | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#r03-difficulty-and-modifier-handling | R03 Difficulty and modifier handling | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#r04-circumstance-d20 | R04 Circumstance D20 | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#gm-chance-roll | GM chance roll | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#r05-psychological-pressure | R05 Psychological pressure | Approved | Shared | Included | A-02 (prose; 63% of significant words present) |  |
| CAN-023#r06-probability-reference | R06 Probability reference | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#n-011--condition-rating-retirement-approved-2026-12-06 | N-011 — Condition Rating retirement (approved 2026-12-06) | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#gm-01--difficulty-and-checks-quick-reference | GM-01 — Difficulty and Checks Quick Reference | Approved | GM | Excluded | GM-only, covered by RR-B3 |  |
| CAN-023#before-the-roll | Before the roll | Approved | Shared | Included | A-02 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#table-communication-and-reading-results | Table communication and reading results | Approved | Shared | Included | A-02 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#difficulty-ladder-r03 | Difficulty ladder (R03) | Approved | Shared | Included | A-02 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#stacked-penalties-order-and-cap-quick-start-casual-and-standard | Stacked penalties: order and cap (Quick Start, Casual and Standard) | Approved | Shared | Included | A-02 (cited) |  |
| CAN-023#competency-bonus-existing-approved-values | Competency bonus (existing approved values) | Approved | Shared | Included | A-02 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#d100-outcome-bands-r06 | D100 outcome bands (R06) | Approved | Shared | Included | A-02 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#assistance-and-retry-r02 | Assistance and retry (R02) | Approved | Shared | Included | A-02 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#extended-tasks-consolidated | Extended tasks (consolidated) | Mixed | Shared | Included | A-02 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#optional-independent-circumstance-d20-r04 | Optional independent circumstance D20 (R04) | Approved | Shared | Included | A-02 (cited) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#source-checked-worked-examples | Source-checked worked examples | Approved | Shared | Included | A-02 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-023#required-dice | Required dice | Mixed | Shared | Included (partial values) | A-02 (cited) | Values not matched in A-02: 7.2 |
| CAN-023#r01--sensory-access-and-obscured-information-od-32 | R01 — Sensory access and obscured information (OD-32) | Approved | Shared | Included | A-02 (cited) |  |

### Skills (A-04)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-024#skills | Skills | Approved | Shared | Included | A-04 (heading or short text; no numeric values) |  |
| CAN-024#u05--full-recovered-owner-approved-design-provisions | U05 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-024#1-existing-mechanical-inventory | 1. Existing mechanical inventory | Approved | Shared | Included (partial values) | A-04 | Values not matched in A-04: 14, 195, 352, 355, 550 |
| CAN-024#2-general-skill-library | 2. General skill library | Approved | Shared | Included | A-04 (prose; 70% of significant words present) |  |
| CAN-024#3-universal-skill-mechanics | 3. Universal skill mechanics | Approved | Shared | Included | A-04 (cited) |  |
| CAN-024#7-standardized-content-templates | 7. Standardized content templates | Approved | Shared | Included | A-04 (prose; 56% of significant words present) |  |
| CAN-024#8-decisions-requiring-approval | 8. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-024#class-based-and-classless-integration--approved-clarification | Class-based and classless integration — approved clarification | Mixed | Shared | Included | A-04 (all numeric values present) |  |
| CAN-024#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-024#u05--rebuilt-universal-provisions | U05 — Rebuilt universal provisions | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-024#catalogue-selection-and-adaptation | Catalogue selection and adaptation | Approved | Shared | Included | A-04 (cited) |  |
| CAN-024#owner-approved-universal-application--u05 | Owner-approved universal application — U05 | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-024#f09--skills-and-specializations-framework-and-catalogue-arithmetic-audit | F09 — Skills and specializations: framework and catalogue arithmetic audit | Mixed | Shared | Included | A-04 (cited) |  |
| CAN-024#framework | Framework | Approved | Shared | Included (partial values) | A-04 (cited) | Values not matched in A-04: 98045 |
| CAN-024#six-worked-checks | Six worked checks | Approved | Shared | Included | A-04 (cited) |  |
| CAN-024#resolve-by-task-not-job-title | Resolve by task, not job title | Approved | Shared | Included (partial values) | A-04 (cited) | Values not matched in A-04: 3.2 |
| CAN-024#approved-supporting-prerequisite-equivalency--2026-11-26 | Approved supporting-prerequisite equivalency — 2026-11-26 | Approved | Shared | Included | A-04 (cited) |  |
| CAN-024#approved-cdr-revision--2026-11-26 | Approved CDR revision — 2026-11-26 | Approved | Shared | Included | A-04 (cited) |  |

### Social Interaction (A-12)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-025#social-interaction | Social Interaction | Approved | Shared | Condensed | A-12 (prose; only 45% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-025#u11--full-recovered-owner-approved-design-provisions | U11 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-025#5-universal-social-interaction | 5. Universal social interaction | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#6-relationships-reputation-and-standing | 6. Relationships, reputation and standing | Approved | Shared | Included (partial values) | A-12 (cited) | Values not matched in A-12: 100 |
| CAN-025#7-authority-rank-and-social-status | 7. Authority, rank and social status | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#8-universal-law-and-justice | 8. Universal law and justice | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#9-notoriety-and-wanted-status | 9. Notoriety and wanted status | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#10-negotiation-corruption-and-deception | 10. Negotiation, corruption and deception | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#11-magical-and-supernatural-social-abilities | 11. Magical and supernatural social abilities | Approved | Shared | Condensed | A-12 (prose; only 40% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-025#12-decisions-requiring-approval | 12. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-025#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-025#u11--rebuilt-universal-procedures | U11 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-025#standing-authority-and-legal-consequences | Standing, authority and legal consequences | Approved | Shared | Included | A-12 (all numeric values present) |  |
| CAN-025#owner-approved-universal-application--u11 | Owner-approved universal application — U11 | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-025#f16-social-interaction-and-reputation | F16 Social Interaction and Reputation | Approved | Shared | Included | A-12 (prose; 50% of significant words present) |  |
| CAN-025#social-resolution | Social resolution | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#state-and-authority | State and authority | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#standing-numeric | Standing (numeric) | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#modes-and-records | Modes and records | Approved | Shared | Included | A-12 (all numeric values present) |  |
| CAN-025#optional-rank-assignment-reference-approved-2026-11-30 | Optional rank assignment reference (approved 2026-11-30) | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#f16a--law-and-legal-consequences | F16A — Law and Legal Consequences | Mixed | Shared | Included (partial values) | A-12 | Values not matched in A-12: 9 |
| CAN-025#1-principles | 1. Principles | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#2-three-questions | 2. Three questions | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#3-severity-p | 3. Severity *(P)* | Mixed | Shared | Included | A-12 (cited) |  |
| CAN-025#4-the-ladder-p | 4. The ladder *(P)* | Mixed | Shared | Included | A-12 (cited) |  |
| CAN-025#5-defense-and-resolution | 5. Defense and resolution | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#6-profile-and-setting | 6. Profile and setting | Approved | Shared | Condensed | A-12 (prose; only 25% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-025#7-table-safety | 7. Table safety | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#gm-07--social-interaction-and-reputation-gm-tables | GM-07 — Social Interaction and Reputation GM Tables | Approved | GM | Excluded | GM-only, covered by RR-B3 |  |
| CAN-025#adjudicate-social-scenes | Adjudicate social scenes | Approved | Shared | Included | A-12 (prose; 69% of significant words present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-025#npc-attitude-and-faction-standing-10-to-10 | NPC attitude and faction standing (−10 to +10) | Approved | Shared | Included | A-12 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-025#keep-these-distinct | Keep these distinct | Approved | Shared | Included | A-12 (prose; 65% of significant words present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-025#npc-social-card | NPC social card | Approved | Shared | Included | A-12 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-025#legal-consequences-f16a--procedure-granular-fictional-values-and-owning-clarifications-owner-approved-od-29-playtest-required | Legal consequences (F16A — procedure, granular fictional values and owning clarifications | Approved | Shared | Included | A-12 (all numeric values present) | Sits under a GM-audience heading; index class Shared; reproduced only from the matching F-section text; GM record forms not reproduced. |
| CAN-025#f16b--offers-corruption-and-scoped-notoriety-od-30 | F16B — Offers, corruption and scoped notoriety (OD-30) | Approved | Shared | Included | A-12 (prose; 73% of significant words present) |  |
| CAN-025#material-offers-and-corruption | Material offers and corruption | Approved | Shared | Included | A-12 (cited) |  |
| CAN-025#notoriety--wanted-status | Notoriety / wanted status | Approved | Shared | Included | A-12 (cited) |  |

### Time and Actions (A-06)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-027#time-and-actions | Time and Actions | Approved | Shared | Condensed | A-06 (prose; only 48% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-027#u07--full-recovered-owner-approved-design-provisions | U07 — Full recovered owner-approved design provisions | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-027#1-universal-campaign-clock | 1. Universal campaign clock | Approved | Shared | Included | A-06 (prose; 85% of significant words present) |  |
| CAN-027#2-universal-action-economy | 2. Universal action economy | Approved | Shared | Included | A-06 (all numeric values present) |  |
| CAN-027#3-initiative | 3. Initiative | Approved | Shared | Included | A-06 (all numeric values present) |  |
| CAN-027#4-universal-movement | 4. Universal movement | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#5-standard-action-library | 5. Standard action library | Mixed | Shared | Included | A-06 (cited) |  |
| CAN-027#6-application-to-avendrias-legacy | 6. Application to Avendria's Legacy | Approved | Shared | Condensed | A-06 (prose; only 49% word overlap; condensed or pointer — not verified line by line) |  |
| CAN-027#7-concurrent-activities-and-downtime | 7. Concurrent activities and downtime | Approved | Shared | Included | A-06 (prose; 70% of significant words present) |  |
| CAN-027#8-complexity-configurations | 8. Complexity configurations | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#9-decisions-requiring-approval | 9. Decisions requiring approval | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-027#related-authority-and-source-qualifications | Related authority and source qualifications | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-027#u07--rebuilt-universal-procedures | U07 — Rebuilt universal procedures | Approved | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-027#universal-time-and-action-procedure | Universal time and action procedure | Mixed | Shared | Included (partial values) | A-06 (cited) | Values not matched in A-06: 4.4 |
| CAN-027#owner-approved-universal-application--u07 | Owner-approved universal application — U07 | Mixed | Shared | Pointer-only | Approval, provenance or recovery record; operative content is in the sections that state it |  |
| CAN-027#f11--time-and-action-economy | F11 — Time and Action Economy | Mixed | Shared | Included (partial values) | A-06 | Values not matched in A-06: 4.2, 4.3, 4.4 |
| CAN-027#1-shared-clock | 1. Shared clock | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#universal-calendar-standard-u19 | Universal Calendar Standard (U19) | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#gm-authority-over-time-advancement-owner-approved-2026-12-24 | GM authority over time advancement (owner-approved 2026-12-24) | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#2-scales-and-transitions | 2. Scales and transitions | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#3-resolution-procedure | 3. Resolution procedure | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#4-encounter-action-economy | 4. Encounter action economy | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#41-initiative-roll-d20 | 4.1 Initiative roll (D20) | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#42-surprise-round | 4.2 Surprise round | Mixed | Shared | Excluded | Proposed mechanic within a Mixed section (marked provisions); not reproduced |  |
| CAN-027#43-delay-and-ready | 4.3 Delay and ready | Mixed | Shared | Excluded | Proposed mechanic within a Mixed section (marked provisions); not reproduced |  |
| CAN-027#44-joining-and-leaving-mid-encounter | 4.4 Joining and leaving mid-encounter | Mixed | Shared | Included (partial values) | A-06 (cited) | Values not matched in A-06: 4.1, 4.2 |
| CAN-027#5-concurrent-activity-and-interruptions | 5. Concurrent activity and interruptions | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#6-downtime-and-training | 6. Downtime and training | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#7-modes | 7. Modes | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#8-printable-records | 8. Printable records | Mixed | Shared | Included | A-06 (prose; 85% of significant words present) |  |
| CAN-027#f11a--standard-actions | F11A — Standard Actions | Mixed | Shared | Included | A-06 (all numeric values present) |  |
| CAN-027#1-the-budget-existing-rule-f11-section-4 | 1. The budget (existing rule, F11 section 4) | Approved | Shared | Included | A-06 (cited) |  |
| CAN-027#2-the-list | 2. The list | Mixed | Shared | Included (partial values) | A-06 (cited) | Values not matched in A-06: 3.1, 3.2, 3.3, 3.4, 3.5, 4.3 |
| CAN-027#3-new-standard-actions | 3. New standard actions | Approved | Shared | Included (partial values) | A-06 | Values not matched in A-06: 31 |
| CAN-027#31-aim | 3.1 Aim | Mixed | Shared | Excluded | Proposed mechanic within a Mixed section (marked provisions); not reproduced |  |
| CAN-027#32-help | 3.2 Help | Approved | Shared | Included (partial values) | A-06 | Values not matched in A-06: 33 |
| CAN-027#33-hide | 3.3 Hide | Mixed | Shared | Excluded | Proposed mechanic within a Mixed section (marked provisions); not reproduced |  |
| CAN-027#34-take-cover | 3.4 Take cover | Mixed | Shared | Included (partial values) | A-06 | Values not matched in A-06: 35 |
| CAN-027#35-use-item | 3.5 Use item | Approved | Shared | Included (partial values) | A-06 | Values not matched in A-06: 36 |
| CAN-027#36-operate-or-interact | 3.6 Operate or interact | Approved | Shared | Included | A-06 (prose; 90% of significant words present) |  |
| CAN-027#4-quick-reference | 4. Quick reference | Mixed | Shared | Included | A-06 (all numeric values present) |  |
| CAN-027#f11a--assisted-movement-and-transporting-an-incapacitated-companion-od-32 | F11A — Assisted movement and transporting an incapacitated companion (OD-32) | Approved | Shared | Included (partial values) | A-06 (cited) | Values not matched in A-06: 100 |

### Universal Progress Tracking (A-10)
| Reference | Section | Status | Audience | Disposition | Aid or reason | Notes |
|---|---|---|---|---|---|---|
| CAN-094#universal-progress-tracking | Universal Progress Tracking | Approved | Shared | Included (partial values) | A-10 (cited) | Values not matched in A-10: 018, 03, 15, 18, 21, 33 |
| CAN-094#2-tracker-sizes-and-records | 2. Tracker sizes and records | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#3-advancing-progress | 3. Advancing progress | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#4-declared-before-work-begins | 4. Declared before work begins | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#5-cooperation | 5. Cooperation | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#6-interruptions-retention-and-completion | 6. Interruptions, retention and completion | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#7-independent-danger-tracking | 7. Independent danger tracking | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#8-minimal-bookkeeping | 8. Minimal bookkeeping | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#9-integration-with-existing-subsystems | 9. Integration with existing subsystems | Approved | Shared | Included | A-10 (cited) |  |
| CAN-094#consolidation-of-r02-cf-052 | Consolidation of R02 (CF-052) | Mixed | Shared | Included | A-10 (cited) |  |
| CAN-094#verification-reference | Verification reference | Approved | Shared | Condensed | A-10 (prose; only 30% word overlap; condensed or pointer — not verified line by line) |  |

## Round 2 context-level verification (Closing Package 2 rejection correction, 2026-12-25)

This section supersedes the earlier word-overlap and value-presence method for the files named. Method: each claim was compared with the controlling source paragraph in context (mode, scope, exceptions, outcome and status), not by finding the same number elsewhere. Table rows were compared cell by cell by script (`/tmp` scripts, not retained in the repository); rows whose wording differed were read by hand. Status was re-derived from the rebuilt Rule-Level Index (status column 6; no row is now Unresolved). Digital comparison only; no playtest.

| File | Checked in context | Errors or stale text found and fixed | Not verified or open |
|---|---|---|---|
| A-01 Foundations | GM and player authority, Session Zero table, 15 principles, glossary, F01 items | None | None |
| A-02 Resolution | Dice, degree bands (critical 01, exceptional lowest 20% of target, strong lowest 50%), R06 tables, difficulty ladder, competency bonus, R02 cap, R04, chance roll, OD-32, rounding | (1) Signed margin (R-7) was undefined: added "each side's final target minus its natural D100 roll, larger wins, equal is a tie, a failing side cannot win" with a worked same-degree example. (2) Critical-failure extended-task text omitted that progress is lost only where causally justified (R02, CF-052): added | None |
| A-03 Attributes | All values, formulas, generation methods, age trade | Carry reference gave only kg: now STR × 0.5 kg (equivalently STR × 1.10231 lb), not a hard maximum | None |
| A-04 Skills | 30-row skill table cell by cell, resolve-by-task table, worked checks | None | None |
| A-05 Competencies | Complexity 1 to 7 tables identical to source (script), routes A to D, language minimums, G-099 and G-100 | Old section 7 stated the Competency Assessment Approval rules were Unresolved: replaced by the Approved rubric, 7-step workflow and ledger (R-01.1 to R-01.3, Approved 2026-12-12); new section 8 lists the Proposed individual assessment records as inactive | **Finding R-14:** in the source complexity tables, complexity 6 hours and step-V totals (2350 and 1600) are not proportional to complexity 5 (2480). Reproduced as written, flagged for owner |
| A-06 Time and Actions | One clock, GM authority, initiative table and IM, ties, round budget, joining and leaving, F11A list (every row, cost and check), sections 3.2 to 3.6 wording, quick reference, judgment register, OD-32 assisted movement (including the 60/60 capacity worked example) | The R-6 wording was already applied (Aim, dedicated Hide, Hunker down, Ready, Delay and the special surprise procedure Proposed, inactive and not reproduced; Help, basic Take cover, Use item, Operate or interact and joining shown [PROVISIONAL] working procedures) | Sections 10 and 11 (concurrency, downtime, configuration table) compared at paragraph level only |
| A-07 Character Creation | 14 stages and section numbers, budgets (350, 100, 100), caps (30 and 20 per skill, 25 at age 50 or over, ceiling 85), reference allocation schemes (labelled Blackbox reference only), PS-045 to PS-048, age trade table, F07B rating ceilings and hours | None. Rows flagged by the script differed only by formatting or condensation. | Numerical language-learning hours (20/60/120/240/480) compared with the source line, not re-derived |
| A-08 Advancement and Training | Training multipliers 1.00, 1.25, 1.50, 1.75, 2.00; 20-hour attribute evidence; D100 strictly above value; D20 bands 1 to 5, 6 to 10, 11 to 15, 16 to 20; CDR slot table 0 to 400,000 (labelled profile-supplied) | None | None |
| A-09 Occupations | Qualification and advantage generics, differentiation and credential review | Section 5 carried an [UNRESOLVED: see Findings] marker because Occupational Attribute Development was Unresolved: rewritten from the Approved rule (five points once, at most three to any attribute, secondaries zero, 345 + 5 = 350, bounds, custom-primary reference O-ID); per-occupation rows stay relocated reference data (IS-006) | None |
| A-10 Universal Progress Tracking | Sizes 4, 6, 8, 12; outcome progress 0, +1, +2; integration table rows against the source | None | Script flagged 12 integration-table prose rows as not matching cell for cell; spot-checked (Crafting, Advancement, Investigation rows match source lines 98 to 99 and Investigation line 83), not each re-read |
| A-11 Inventory Rules | F17A bands, travel factors, mass bookkeeping scope | Water mass of 2.1 lb per quart was stated without scope: now says it applies in Advanced and Simulation (Standard counts items, not pounds), per Inventory Rules lines 349 and 473 | None |
| A-12 Social Interaction | Standing scale, ladder, severity table, clock sizes 4/6/8 | The legal clock-advance procedure was described as Proposed and omitted: the index now classifies it Provisional (OD-29), so it is included and labelled [PROVISIONAL] | None |
| A-13 Investigation | Grade table 0 to 4 (difficulty, progress, intervals), system-task targets, defender targets | R-3: both figure sets were already correct but unscoped. Added "Progress sizes" line (4, 6, 8, 12 are standard tracker sizes, CF-052) and marked 2/3/3/5 and the defender targets 3 and 6 as specialized, unchanged, not standard tracker sizes | None |
| A-14 Psychology | Pressure table (5/10/20; 0, floor(I/2), I, I+5) and the balance reference (expected 3.05, 6.3, 12.55 at target 50, recomputed: (2×25+5×49+10)/100 = 3.05) | None | Disuse and recovery tables read, not re-derived |

Claims not verifiable from the repository: none beyond the table. Genuine findings carried forward to the owner package: R-14 (A-05), none other.


**R-14 disposition (CF-310, 2026-12-25).** Owner approved and implementation synchronized C6 85/170/340/680/1600 effective hours, total 2875, cumulative active days 6/16/38/80/180 at 2× and eight qualifying hours/day. Existing Level V, PCP/CDR, other complexities and rules preserved. Earlier inversion descriptions in this evidence are historical; independent verification of the correction remains separate.
