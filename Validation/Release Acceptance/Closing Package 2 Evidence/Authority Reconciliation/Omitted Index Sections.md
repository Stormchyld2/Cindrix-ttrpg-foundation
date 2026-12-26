# Omitted Rule-Index Sections: Dispositions

**Self-verification only.** Closing Package 2 rejection-correction round (CF-305; directive section 3 and finding R-11). Method and evidence for the rule sections that have no row in the [Canon Rule-Level Index](../../../../Development/CANON-RULE-LEVEL-INDEX.md). Nothing here changes a rule file or the index; the lead applies the rows below when the index is rebuilt. Machine-readable list: [omitted-sections.csv](omitted-sections.csv).

## 1. Method
- Every heading of level 1 to 3 in the 65 index files (outside fenced code) was converted to an anchor with the index's own rule (lower case, punctuation removed, spaces to hyphens, `-1`, `-2` for repeats) and compared with the anchors the index holds for that file. A heading with no matching anchor is omitted.
- Result: **207 headings have no index row**. They fall into four groups:

| Group | Meaning | Count | Disposition |
|---|---|---:|---|
| E1 | Non-normative example, worked example, reference scenario or illustration | 75 | Not indexed by the index's own method (examples are excluded). No row needed. Not authority. |
| E2 | Acceptance record, judgment-call register or open-items list | 80 | Not indexed by method (acceptance records are excluded). Historical or record sections; no mechanic. No row needed. |
| O1 | Operative section omitted (records and sheets, status, reference formulas) | 32 | **Add an index row** (section 3). |
| O2 | Interface, exception or purpose section with operative boundary text | 20 | **Add an index row** (section 3). The index method excludes "interfaces" and "exceptions", but these sections carry boundary or exception text that aids cite, so each gets a row. |

- The Closing Package 2 B2 coverage file reports 36 *citations* of sections with no index row (CAN-057 §16, CAN-059 §11 to §14, CAN-060 §13 and §14, CAN-064 §8 and §19, and others). Those are places in the aids that cite sections; they include example and scenario sections (E1, which stay unindexed) and "Records and sheets" and interface sections (O1, O2, which get rows). The complete comparison above supersedes that count.
- Audience: every O1 and O2 section lies in a Rules and Mechanics file and carries no GM ONLY marker (checked: markers found in section text are listed in the csv; none is `GM ONLY`). Audience is therefore **Shared**, except the one Game Master row noted.
- Status rule applied: the section takes the status of its file's controlling package key (A1/A2/A3 in the file's index header) unless the section's own text carries a classification marker; a marker overrides. No approval is inferred beyond the package that approves the file; where a package was approved "as a whole", individually Provisional or Proposed provisions keep their own classification (Phase 1 Owner Approval Register, U06 text: proposal wording in a package approved as a whole does not promote individually provisional mechanics).

## 2. Counts
207 omitted headings; 155 excluded by method; 52 to add. Of the 52 to add: Approved 49, Provisional 2, Mixed 1, Proposed 0, Unresolved 0.

## 3. Rows to add to the index (O1 and O2)
Qualified reference is the file's CAN number plus the anchor; the basis column follows the index codes (K package authority; E explicit statement). Line numbers are for the current files.

| Qualified reference | File and line | Section | Audience | Status | Basis | Authority | Note |
|---|---|---|---|---|---|---|---|
| CAN-057#22-records-and-sheets-part-2 | Abilities and Talents.md:574 | 22. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-001#reference | Advancement and Training.md:579 | Reference | Shared | Approved | K | A1 | pointer to formula and tables; states historical figures do not establish acceptance |
| CAN-002#status-of-values | Agriculture.md:506 | Status of values | Shared | Provisional | E | A1 | states that values flagged for review remain provisional playtest values (D10) |
| CAN-068#5-records-and-sheets-part-1 | Alchemy Curses and Corruption.md:47 | 5. Records and sheets (Part 1) | Shared | Approved | K | A1 |  |
| CAN-068#7-what-this-part-covers | Alchemy Curses and Corruption.md:65 | 7. What this part covers | Shared | Approved | K | A1 |  |
| CAN-068#10-interfaces | Alchemy Curses and Corruption.md:105 | 10. Interfaces | Shared | Approved | K | A1 |  |
| CAN-068#11-records-and-sheets-part-2 | Alchemy Curses and Corruption.md:115 | 11. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-088#5-records-and-sheets | Animal Husbandry.md:33 | 5. Records and sheets | Shared | Approved | K | A1 | file is Mixed KM; this section carries no Proposed, Provisional or Superseded marker |
| CAN-003#reference-formulas-and-generation | Attributes.md:154 | Reference formulas and generation | Shared | Approved | K | A1 |  |
| CAN-077#7-records-and-sheets | Augmentation.md:75 | 7. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-097#purpose | Campaign Profiles.md:3 | Purpose | Shared | Approved | K | A1 |  |
| CAN-097#status-of-the-conversion-updated-2026-12-23-cf-044 | Campaign Profiles.md:163 | Status of the conversion (updated 2026-12-23, CF-044) | Shared | Approved | K | A1 | provenance and status record of CF-044; no mechanic |
| CAN-098#purpose | Catalogue Interfaces.md:3 | Purpose | Shared | Approved | K | A1 |  |
| CAN-059#11-records-and-sheets | Classes and Specializations.md:108 | 11. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-008#reference-details | Construction.md:678 | Reference Details | Shared | Mixed | K | A1 | inherited Blackbox reference configuration data (CF-031, CF-299 part 2); availability basis applied as Proposed; ASSUMPTION masses keep source classification; not a universal default |
| CAN-065#8-records-and-sheets | Divine and Supernatural Abilities.md:66 | 8. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-087#5-records-and-sheets | Dreams and Altered States.md:35 | 5. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-075#8-records-and-sheets | Environment Profiles.md:83 | 8. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-062#10-records-and-sheets | Equipment Design.md:89 | 10. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-062#20-records-and-sheets-part-2 | Equipment Design.md:173 | 20. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-062#23-interfaces-part-2 | Equipment Design.md:200 | 23. Interfaces (Part 2) | Shared | Approved | K | A1 |  |
| CAN-081#8-exceptions | Information and World Activity.md:133 | 8. Exceptions | Shared | Approved | K | A1 |  |
| CAN-081#18-records-and-sheets-part-2 | Information and World Activity.md:273 | 18. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-081#21-interfaces-part-2 | Information and World Activity.md:308 | 21. Interfaces (Part 2) | Shared | Approved | K | A1 |  |
| CAN-079#6-status-custom-and-identity-sup1-d03 | Institutions and Membership.md:101 | 6. Status, custom and identity (SUP1-D03) | Shared | Approved | K | A1 |  |
| CAN-079#11-exceptions | Institutions and Membership.md:209 | 11. Exceptions | Shared | Approved | K | A1 |  |
| CAN-089#7-records-and-sheets | Large Vessels and Spacecraft.md:76 | 7. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-089#10-interfaces | Large Vessels and Spacecraft.md:107 | 10. Interfaces | Shared | Approved | K | A1 |  |
| CAN-089#11-exceptions | Large Vessels and Spacecraft.md:121 | 11. Exceptions | Shared | Approved | K | A1 |  |
| CAN-086#6-interfaces-and-exceptions | Lifepath.md:58 | 6. Interfaces and exceptions | Shared | Approved | K | A1 |  |
| CAN-060#13-records-and-sheets | Magic.md:114 | 13. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-060#18-interfaces-of-e04-m2 | Magic.md:199 | 18. Interfaces of E04-M2 | Shared | Approved | K | A1 |  |
| CAN-091#8-records-and-sheets | Mass Conflict and Sieges.md:76 | 8. Records and sheets | Shared | Approved | K | A1 | file is Mixed KM; this section carries no Proposed, Provisional or Superseded marker |
| CAN-091#11-interfaces | Mass Conflict and Sieges.md:109 | 11. Interfaces | Shared | Approved | K | A1 | file is Mixed KM; this section carries no Proposed, Provisional or Superseded marker |
| CAN-091#12-exceptions | Mass Conflict and Sieges.md:121 | 12. Exceptions | Shared | Approved | K | A1 | file is Mixed KM; this section carries no Proposed, Provisional or Superseded marker |
| CAN-084#13-interfaces | Mounted and Vehicle Combat.md:123 | 13. Interfaces | Shared | Approved | K | A1 |  |
| CAN-084#14-exceptions | Mounted and Vehicle Combat.md:139 | 14. Exceptions | Shared | Approved | K | A1 |  |
| CAN-074#7-records-and-sheets | Mounts and Companions.md:85 | 7. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-019#exceptions | Occupations.md:122 | Exceptions | Shared | Approved | K | A1 |  |
| CAN-021#1-what-this-covers-and-what-it-keeps | Property and Facilities.md:543 | 1. What this covers and what it keeps | Shared | Provisional | E | A1 | inside F22G; CF-297 classifies F22G reference procedures Provisional |
| CAN-066#7-records-and-sheets | Psychic Abilities.md:61 | 7. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-080#6-interfaces-and-exceptions | Religion and Belief.md:75 | 6. Interfaces and exceptions | Shared | Approved | K | A1 |  |
| CAN-095#purpose | Resource Depletion and Availability.md:9 | Purpose | Shared | Approved | K | A1 |  |
| CAN-064#8-records-and-sheets | Rituals and Enchantment.md:74 | 8. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-064#19-records-and-sheets-part-2 | Rituals and Enchantment.md:179 | 19. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-067#8-records-and-sheets | Summoning and Transformation.md:102 | 8. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-067#18-records-and-sheets-part-2 | Summoning and Transformation.md:208 | 18. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-070#6-records-and-sheets | Technology.md:66 | 6. Records and sheets | Shared | Approved | K | A1 |  |
| CAN-070#15-records-and-sheets-part-2 | Technology.md:180 | 15. Records and sheets (Part 2) | Shared | Approved | K | A1 |  |
| CAN-070#18-interfaces | Technology.md:209 | 18. Interfaces | Shared | Approved | K | A1 |  |
| CAN-094#1-purpose-and-applicability | Universal Progress Tracking.md:8 | 1. Purpose and applicability | Shared | Approved | K | A1 |  |
| CAN-030#purpose | Campaign Management.md:476 | Purpose | GM | Approved | K | - | GM file; Purpose of the GM collapse-causes section; hand to GM-file reconciliation |

## 4. Notes for the lead
- The seven "Records and sheets" pairs and the Part 2 interface sections are the operative recording requirements that the Character Materials and Rules Reference aids cite; adding rows removes the "CAN-nnn section N (no index row)" citations.
- Two rows are not Approved: Agriculture "Status of values" (Provisional, D10) and Property and Facilities "1. What this covers and what it keeps" in F22G (Provisional, CF-297). Construction "Reference Details" is Mixed: it is inherited Blackbox reference-configuration data (CF-031, CF-299 part 2); its availability basis is "applied as Proposed" and several masses are marked ASSUMPTION, so it is not a universal default and must not appear on universal aids as a rule.
- Duplicate headings (for example "Acceptance", "Purpose") take the `-1`, `-2` suffix by order of appearance; rebuild from the file, do not hand-type anchors.
- The index's note column carries stale source line numbers in files edited after the index was built (Combat.md and Economics and Trade.md are offset by 2; Optional Rules.md by 1 near line 356). See Mixed Rows and Conflicts section 1. The rebuild should regenerate line numbers.
