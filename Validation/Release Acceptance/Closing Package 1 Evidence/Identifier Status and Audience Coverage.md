# Rule Identifier, Status and Audience Coverage (Closing Package 1, section 3.4)

> **Superseded in part by CF-304 (2026-12-25).** This is the record of the earlier stage and is kept as written. The F22F classification, the rule-level classification counts and the rule identifiers it describes were corrected by the [Final Targeted Corrections Report](Closing%20Package%201%20Final%20Targeted%20Corrections%20Report.md).

**Self-verification only; not independent verification and not owner acceptance.** This file introduces **no identifier, no label vocabulary, no register and no rule text.** It measures how far the *existing* metadata already supports the Development Plan section 10 milestone 1 requirement that "each rule has a stable identifier, an approval status label and an audience tag (Player, GM or Shared)" and records the gaps for the later Rules Reference and GM Toolkit (Phase 4). Baseline: `main` after the Closing Package 1 changes of this session.

## 1. Where each element already lives (one authoritative owner each)

| Element | Authoritative existing location | Form |
|---|---|---|
| Stable rule identifier | Section headings and decision tags inside the owning rule file: Foundation rule numbers (F01 to F28 and sub-letters), GM rules (GM-nn), owner decisions (OD-nn, U-package decisions such as U17-31, E-series decisions such as E12-Ma-D04), and decision records CF-nnn in the Decision Register | Existing; unchanged |
| Subject-level identifier | Mechanical Index MI-nnn (two tables) and Canon Register CAN-nnn (one owner row per subject), module id in the Optional Rules module table | Existing; unchanged |
| Approval status label | Canon Register "Approval classification" (Approved, Proposed, Provisional, Superseded; mixed files classified at section level where established, otherwise *unresolved*); Optional Rules module table "Approval" column; section banners in each rule file | Existing; unchanged |
| Audience | Canon Register "Applicability / audience" column; AGENTS.md section 3 paired GM-only markers at passage level; Game Master files are GM-facing by location | Existing; free text, not yet the three tags |

## 2. Coverage measured (65 rule files: 58 in Rules and Mechanics, 7 in Game Master, excluding READMEs)

- **Canon Register owner row:** 65 of 65 files. Six files (Universal Progress Tracking, Resource Depletion and Availability, Resource Availability Reference Tables, Campaign Profiles, Catalogue Interfaces, Hazards and Animals) had a Mechanical Index row but **no Canon Register row**; rows **CAN-094 to CAN-099** were added under the register's own columns, each with classification left *unresolved at section level* and no new approval assigned.
- **Mechanical Index row:** 65 of 65 files. One file (Pressure Examples) was not named in any MI row; it is now named in the Rule reference of MI-020 (Psychology), the subsystem it serves.
- **Optional-module row (where the file owns an optional module):** 46 files own or are named by a module row. The 19 without one are conditional-core or core rules, which by the module table's own definition are not elected.
- **Module table approval column:** 74 module rows were counted with 12 cells each: 56 begin Approved (approved decisions or owner-approved procedures), 12 are Proposed, the rest are structure-approved, placeholders or retained detail. No row is unlabelled.
- **Section-heading identifiers:** the per-file counts below show headings that carry an identifier of the families above. Files without such headings (older U-package files) are identified at rule level by their F-number in the body and by their CAN and MI rows.

## 3. Rule-level coverage added by the final remediation (CF-302)

The first version of this file stopped at file level and recorded that audience was only a derivation. The owner's final directive (2.7 and 2.8) required rule-level coverage, so the [Canon Rule-Level Index](../../../Development/CANON-RULE-LEVEL-INDEX.md) was generated from the repository: **1,933 operative sections in the 65 files**, each with a rule identifier (established identifier where the heading carries one, otherwise `CAN-nnn#anchor`), an explicit audience tag with its basis (290 GM, 1,638 Shared, 5 Shared with GM-only passages marked at passage level; no section is asserted Player-only because no rule file marks one so), and a status label stated only where the section's own title or status line states it (48 Approved, 6 Provisional, 19 Proposed, 1 Superseded; 1,859 Unresolved at section level, which the owning CAN row's mixed or unresolved classification continues to describe). Identifiers are unique within each file. **Limits:** the section list is by heading, not by individual sentence; ordinary explanatory prose and example, acceptance, interface and exception sections carry no identifier; section-level approval is never inferred, so most sections remain Unresolved until the owner rulings and later classification work settle them. Directory location supports, but is not the only basis of, the audience tag.

Remaining gaps: section-level approval classification of the 1,859 Unresolved sections (a classification task that Canon Management forbids inferring), and any Player-only designation, which a Rules Reference design would add in Phase 4.

## 4. Per-file coverage (generated from the repository)

Audience column is the derivation of gap 1. "Heads with id" is headings carrying an identifier / total headings.

| File | Canon | Mechanical Index | Module row | Heads with id | GM-only markers | Audience (derived) |
|---|---|---|---|---|---|---|
| Rules and Mechanics/Abilities and Talents.md | CAN-057 | MI-036 | E03-ABIL | 18/54 | 1 | Shared |
| Rules and Mechanics/Advancement and Training.md | CAN-001 | MI-003 | F10-DISUSE, F10B-EVID | 4/78 | 0 | Shared |
| Rules and Mechanics/Agriculture.md | CAN-002 | MI-017 | F20A-BIO | 12/54 | 0 | Shared |
| Rules and Mechanics/Alchemy Curses and Corruption.md | CAN-068 | MI-046, MI-047 | E09-ALCHEMY, E09-CURSE | 5/17 | 0 | Shared |
| Rules and Mechanics/Animal Husbandry.md | CAN-088 | MI-063 | SUP5-HUSBANDRY | 1/9 | 0 | Shared |
| Rules and Mechanics/Attributes.md | CAN-003 | MI-001 | — | 1/18 | 0 | Shared |
| Rules and Mechanics/Augmentation.md | CAN-077 | MI-052 | E15-AUG | 4/13 | 0 | Shared |
| Rules and Mechanics/Campaign Profiles.md | CAN-097 | MI-029 | — | 4/36 | 0 | Shared |
| Rules and Mechanics/Catalogue Interfaces.md | CAN-098 | MI-030 | — | 1/13 | 0 | Shared |
| Rules and Mechanics/Character Creation.md | CAN-004 | MI-001 | F07A-SUCC, F07A-MORT, F07A-AGE | 19/86 | 0 | Shared |
| Rules and Mechanics/Classes and Specializations.md | CAN-059 | MI-038 | E02-CLASS | 7/18 | 0 | Shared |
| Rules and Mechanics/Combat.md | CAN-005, CAN-084 | MI-012, MI-033, MI-059 | F12-OBJ, F12A-LOAD, E12-COMBAT | 5/39 | 3 | Shared |
| Rules and Mechanics/Commercial Enterprises.md | CAN-082 | MI-057 | SUP3-ENTERPRISE | 3/11 | 0 | Shared |
| Rules and Mechanics/Competencies.md | CAN-006 | MI-014 | — | 0/28 | 0 | Shared |
| Rules and Mechanics/Competency Assessment Approval.md | CAN-007 | MI-014 | — | 0/7 | 0 | Shared |
| Rules and Mechanics/Construction.md | CAN-008 | MI-016 | — | 15/62 | 0 | Shared |
| Rules and Mechanics/Crafting.md | CAN-009 | MI-015 | F21-VALUE, F21-RECIPE | 1/204 | 0 | Shared |
| Rules and Mechanics/Disease.md | CAN-010 | MI-009, MI-021 | F20A-ILL | 1/17 | 6 | Shared |
| Rules and Mechanics/Divine and Supernatural Abilities.md | CAN-065 | MI-043 | E06-DIVINE | 4/12 | 0 | Shared |
| Rules and Mechanics/Dreams and Altered States.md | CAN-087 | MI-062 | SUP5-DREAM | 0/9 | 0 | Shared |
| Rules and Mechanics/Economics and Trade.md | CAN-011 | MI-007 | F18C-STATE, F18-MEANS, F18C-LIMIT | 9/109 | 3 | Shared |
| Rules and Mechanics/Environment Profiles.md | CAN-075 | MI-051 | E12-ENV | 0/12 | 0 | Shared |
| Rules and Mechanics/Equipment Design.md | CAN-062, CAN-085 | MI-041, MI-060 | E16-EQUIP | 10/27 | 0 | Shared |
| Rules and Mechanics/Factions and Followers.md | CAN-012 | MI-023 | F23-CLOCK | 5/21 | 9 | Shared |
| Rules and Mechanics/Game Foundations.md | CAN-013 | MI-028 | — | 18/57 | 2 | Shared |
| Rules and Mechanics/Information and World Activity.md | CAN-081, CAN-090 | MI-056, MI-065 | SUP2A-WORLD, SUP2B-TECH | 11/26 | 2 | Shared |
| Rules and Mechanics/Injuries and Recovery.md | CAN-014 | MI-009 | — | 4/41 | 3 | Shared |
| Rules and Mechanics/Institutions and Membership.md | CAN-079 | MI-054 | SUP1-INST | 7/17 | 0 | Shared |
| Rules and Mechanics/Inventory Rules.md | CAN-015 | MI-006 | — | 5/97 | 1 | Shared |
| Rules and Mechanics/Investigation.md | CAN-016 | MI-005, MI-022 | — | 6/29 | 4 | Shared |
| Rules and Mechanics/Large Vessels and Spacecraft.md | CAN-089 | MI-064 | E12-VESSEL | 0/14 | 0 | Shared |
| Rules and Mechanics/Lifepath.md | CAN-086 | MI-061 | SUP4B-LIFEPATH | 0/11 | 0 | Shared |
| Rules and Mechanics/Magic.md | CAN-060, CAN-063 | MI-039 | E04-MAGIC | 13/24 | 0 | Shared |
| Rules and Mechanics/Mass Conflict and Sieges.md | CAN-091 | MI-066 | E13-MASS | 5/15 | 0 | Shared |
| Rules and Mechanics/Mounted and Vehicle Combat.md | CAN-084 | MI-059 | E12-COMBAT | 1/17 | 0 | Shared |
| Rules and Mechanics/Mounts and Companions.md | CAN-074 | MI-050 | E11-MOUNT | 3/11 | 0 | Shared |
| Rules and Mechanics/Occupational Attribute Development.md | CAN-017 | MI-003 | — | 0/5 | 0 | Shared |
| Rules and Mechanics/Occupations.md | CAN-019 | MI-001, MI-031 | — | 1/27 | 0 | Shared |
| Rules and Mechanics/Optional Rules.md | CAN-020 | MI-025 | — | 23/77 | 4 | Shared |
| Rules and Mechanics/Personal Life.md | CAN-083 | MI-058 | SUP4A-RECREATION, SUP4A-RESERVE, SUP4A-EXERTION | 4/16 | 0 | Shared |
| Rules and Mechanics/Property and Facilities.md | CAN-021 | MI-018 | F22A-DEM, F22A-OPS | 19/84 | 0 | Shared |
| Rules and Mechanics/Psychic Abilities.md | CAN-066 | MI-044 | E07-PSYCHIC | 3/11 | 0 | Shared |
| Rules and Mechanics/Psychology.md | CAN-022 | MI-020 | F14-PERS | 4/34 | 2 | Shared |
| Rules and Mechanics/Religion and Belief.md | CAN-080 | MI-055 | SUP1-RELIG | 2/11 | 0 | Shared |
| Rules and Mechanics/Resolution.md | CAN-023 | MI-002 | R02-PUSH | 3/36 | 0 | Shared |
| Rules and Mechanics/Resource Availability Reference Tables.md | CAN-096 | MI-035 | — | 0/9 | 0 | Shared |
| Rules and Mechanics/Resource Depletion and Availability.md | CAN-095 | MI-026 | RDA-DEP, RDA-AVA | 0/21 | 0 | Shared |
| Rules and Mechanics/Rituals and Enchantment.md | CAN-064, CAN-072 | MI-042 | E05-RITUAL | 10/25 | 1 | Shared |
| Rules and Mechanics/Skills.md | CAN-024 | MI-014 | — | 1/19 | 0 | Shared |
| Rules and Mechanics/Social Interaction.md | CAN-025 | MI-004 | F16-MOD | 5/39 | 1 | Shared |
| Rules and Mechanics/Species and Physiology.md | CAN-058 | MI-037 | E01-SPEC | 1/44 | 2 | Shared |
| Rules and Mechanics/Summoning and Transformation.md | CAN-067, CAN-073 | MI-045 | E08-ENTITY | 11/24 | 0 | Shared |
| Rules and Mechanics/Survival.md | CAN-026 | MI-008, MI-019 | F20-FRAC | 6/72 | 0 | Shared |
| Rules and Mechanics/Technology.md | CAN-070, CAN-076 | MI-048 | E14-TECH | 9/22 | 0 | Shared |
| Rules and Mechanics/Time and Actions.md | CAN-027 | MI-002 | F11-JOIN, F11A-BASIC, F11A-CARRY, F11-SURP, F11-DELAY, F11A-AIM, F11A-HIDE, F11A-HUNK | 4/45 | 0 | Shared |
| Rules and Mechanics/Travel and Environment.md | CAN-028 | MI-005, MI-008 | F19D-MAP | 12/77 | 0 | Shared |
| Rules and Mechanics/Universal Progress Tracking.md | CAN-094 | MI-027 | — | 1/13 | 0 | Shared |
| Rules and Mechanics/World Simulation.md | CAN-029 | MI-024 | F24-IND, F24-TRANS | 12/18 | 1 | Shared |
| Game Master/Campaign Management.md | CAN-030, CAN-078, CAN-093 | MI-013, MI-034, MI-053, MI-068 | GM18-RANK, F26-COLL, E18-LOC | 18/93 | 7 | GM |
| Game Master/Disease Profiles.md | CAN-031 | MI-021 | F20A-EPI | 2/5 | 0 | GM |
| Game Master/Game Master Rules.md | CAN-032, CAN-071, CAN-092 | MI-013, MI-049, MI-067 | GM-AIDS, E17-THREAT | 29/101 | 10 | GM |
| Game Master/Hazards and Animals.md | CAN-099 | MI-032 | — | 0/4 | 0 | GM |
| Game Master/Human Playtest.md | CAN-033 | MI-013 | — | 1/24 | 1 | GM |
| Game Master/NPCs.md | CAN-034, CAN-061, CAN-069 | MI-013, MI-033, MI-040 | F12C-MIN, F12C-CLASH, GM-AIDS, E10-CREA | 13/48 | 1 | GM |
| Game Master/Pressure Examples.md | CAN-035 | — | — | 1/12 | 1 | GM |
