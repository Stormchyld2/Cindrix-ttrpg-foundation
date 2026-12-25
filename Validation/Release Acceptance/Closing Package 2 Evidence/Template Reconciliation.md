# Closing Package 2: Template Reconciliation

**Self-verification only. Not independent verification and not owner acceptance.** Closing Package 2 (Phase 4), CF-305. Baseline: `claude/project-thread-x9cvol` after Closing Package 1 acceptance (CF-305). This records the reconciliation of the template files on disk against the 24 Roadmap Phase 4 types. No mechanic, value or catalogue entry was created.

## 1. Counts (verified by listing the `Templates/` directory)

| Item | Count |
|---|---:|
| Files in `Templates/` | 60 |
| Template files (excluding README, TEMPLATE-INVENTORY and PHASE-4-PRODUCTION-STANDARD) | 57 |
| Imported (framework v1.0) | 16 |
| Newly completed before Closing Package 2 | 34 |
| New in Closing Package 2 | 7 |
| Existing templates adapted in Closing Package 2 | 1 (NPC-OR-CREATURE: pointer section only) |
| Roadmap Phase 4 types | 24 |
| Types complete (Foundation structure exists) | 24 |
| Types partial or missing | 0 |

The prior baseline was 50 template files and 17 complete, 4 partial, 1 printable adaptation and 2 missing types (Template Inventory, Closing Package 1 section 3.6). "Complete" means the Foundation-owned structure exists and mirrors the accepted rule record; it does not mean verified, exercised in play or populated. Four types (Spells and abilities, Weapons and armor, Crafting recipes, Environmental hazards) are complete **as structure** because their content (individual spells, statistics, recipes, hazards) is supplied by derived games (CF-299).

## 2. The 24 Roadmap Phase 4 types

| # | Type | Status | Template(s) | Disposition |
|---|---|---|---|---|
| 1 | Worldbuilding | Complete | SETTING-OR-REGION | Reused |
| 2 | Mechanical development | Complete | MECHANICAL-SUBSYSTEM; INDIVIDUAL-RULE | Reused |
| 3 | Species | Complete | SPECIES | Reused (lore only) |
| 4 | Species mechanical profiles | Complete | SPECIES-MECHANICAL-PROFILE | New |
| 5 | Cultures | Complete | CULTURE | Reused |
| 6 | Classes and subclasses | Complete | CLASS | Reused |
| 7 | Religions | Complete | RELIGION-OR-DIVINE-TRADITION | Reused |
| 8 | Skills and competencies | Complete | SKILL-OR-COMPETENCY | Reused |
| 9 | Kingdoms and nations | Complete | KINGDOMS-AND-NATIONS | Reused |
| 10 | Spells and abilities | Complete as structure | ABILITY; PARADIGM; ENTITY-CONTRACT; FORM-RECORD; SCENE-CONTRACT; SPELL-AND-ABILITY-CARD | Reused plus new card |
| 11 | Factions | Complete | ORGANIZATION-OR-FACTION; MEMBERSHIP-RECORD | Reused |
| 12 | Weapons and armor | Complete as structure | EQUIPMENT-CATEGORY; ADVANCED-ITEM; EQUIPMENT-STATISTICS-RECORD | Reused plus new |
| 13 | Settlements | Complete | SETTING-OR-REGION | Reused |
| 14 | Equipment and items | Complete | EQUIPMENT-CATEGORY | Reused |
| 15 | Historical events | Complete | HISTORICAL-EVENT | Reused |
| 16 | Creatures and adversaries | Complete | CREATURE-ADVERSARY-RECORD; NPC-OR-CREATURE; COMPANION | New plus adapted |
| 17 | Geography | Complete | SETTING-OR-REGION | Reused |
| 18 | Crafting recipes | Complete as structure | CRAFTING-RECIPE | New |
| 19 | Cosmology | Complete | COSMOLOGY-OR-MYTHOLOGY | Reused |
| 20 | Environmental hazards | Complete as structure | HAZARD-RECORD; ENVIRONMENT-PROFILE | New plus reused |
| 21 | Locations | Complete | SETTING-OR-REGION; LOCATION | Reused |
| 22 | Encounters | Complete | ENCOUNTER | Reused |
| 23 | Significant characters | Complete | NPC-OR-CREATURE; CONNECTION-RECORD | Reused |
| 24 | NPC statistics | Complete | NPC-STATISTICS-RECORD; NPC-OR-CREATURE | New plus adapted |

## 3. All template files on disk

| # | Template | Origin | Roadmap type or role | Disposition | Source rules |
|---|---|---|---|---|---|
| 1 | [ABILITY](../../../Templates/ABILITY.md) | Newly completed earlier | Spells and abilities | Complete (reused); printable card added as SPELL-AND-ABILITY-CARD | Abilities and Talents |
| 2 | [ADVANCED-ITEM](../../../Templates/ADVANCED-ITEM.md) | Newly completed earlier | Equipment and items; Weapons and armor (designed items) | Complete (reused) | Equipment Design part 2 |
| 3 | [ADVENTURE-OR-SCENARIO](../../../Templates/ADVENTURE-OR-SCENARIO.md) | Imported | None (adventures; not a Phase 4 type) | Reused unchanged | Campaign Management |
| 4 | [ARC-RECORD](../../../Templates/ARC-RECORD.md) | Newly completed earlier | Supplementary (not a Phase 4 type) | Complete (reused) | Campaign Management E18-M2 |
| 5 | [AUDIT-REPORT](../../../Templates/AUDIT-REPORT.md) | Imported | None (governance record) | Reused unchanged | Audit and Validation Protocols |
| 6 | [AUGMENTATION](../../../Templates/AUGMENTATION.md) | Newly completed earlier | Equipment and items | Complete (reused) | Augmentation |
| 7 | [AUTHOR-DECISION](../../../Templates/AUTHOR-DECISION.md) | Imported | None (governance record) | Reused unchanged | Decision Management |
| 8 | [BATTLE-RECORD](../../../Templates/BATTLE-RECORD.md) | Newly completed earlier | Supplementary | Complete (reused) | Mass Conflict and Sieges |
| 9 | [CAMPAIGN-CALENDAR-CONFIGURATION](../../../Templates/CAMPAIGN-CALENDAR-CONFIGURATION.md) | Newly completed earlier | None (not a listed Phase 4 type) | Complete (reused) | Time and Actions; World Simulation |
| 10 | [CHANNEL-RECORD](../../../Templates/CHANNEL-RECORD.md) | Newly completed earlier | Information and communication (supplementary) | Complete (reused) | Information and World Activity |
| 11 | [CHARACTER-ATTRIBUTE](../../../Templates/CHARACTER-ATTRIBUTE.md) | Imported | Character attributes (not a Roadmap Phase 4 type) | Reused unchanged | Attributes |
| 12 | [CHARACTER-CREATION](../../../Templates/CHARACTER-CREATION.md) | Imported | Character creation (not a Roadmap Phase 4 type) | Reused unchanged | Character Creation |
| 13 | [CLASS](../../../Templates/CLASS.md) | Newly completed earlier | Classes and subclasses | Complete (reused) | Classes and Specializations |
| 14 | [COMPANION](../../../Templates/COMPANION.md) | Newly completed earlier | Creatures and adversaries (mount, familiar, companion record) | Complete (reused) | Mounts and Companions |
| 15 | [CONNECTION-RECORD](../../../Templates/CONNECTION-RECORD.md) | Newly completed earlier | Significant characters (connection; supplementary) | Complete (reused) | Institutions and Membership |
| 16 | [CONTEST-RECORD](../../../Templates/CONTEST-RECORD.md) | Newly completed earlier | Recreation and competition (supplementary) | Complete (reused) | Personal Life |
| 17 | [COSMOLOGY-OR-MYTHOLOGY](../../../Templates/COSMOLOGY-OR-MYTHOLOGY.md) | Newly completed earlier | Cosmology | Complete (reused) | Worldbuilding Standards |
| 18 | [CRAFTING-RECIPE](../../../Templates/CRAFTING-RECIPE.md) | New CP2 | Crafting recipes | NEW (Closing Package 2); structural only | Crafting 5; Catalogue Interfaces 4 |
| 19 | [CREATURE-ADVERSARY-RECORD](../../../Templates/CREATURE-ADVERSARY-RECORD.md) | New CP2 | Creatures and adversaries | NEW (Closing Package 2); mirrors E10.2 to E10.15 | NPCs E10-M1, E10-M2, GM-05A; Species and Physiology |
| 20 | [CULTURE](../../../Templates/CULTURE.md) | Newly completed earlier | Cultures | Complete (reused) | Worldbuilding Standards |
| 21 | [DEVICE](../../../Templates/DEVICE.md) | Newly completed earlier | Equipment and items | Complete (reused) | Technology |
| 22 | [DISPUTE-RECORD](../../../Templates/DISPUTE-RECORD.md) | Newly completed earlier | Legal and jurisdiction (supplementary; not a Phase 4 type) | Complete (reused) | Institutions and Membership |
| 23 | [ENCOUNTER](../../../Templates/ENCOUNTER.md) | Newly completed earlier | Encounters | Complete (reused) | Game Master Rules E17 |
| 24 | [ENTERPRISE-RECORD](../../../Templates/ENTERPRISE-RECORD.md) | Newly completed earlier | Commercial enterprises (supplementary) | Complete (reused) | Commercial Enterprises |
| 25 | [ENTITY-CONTRACT](../../../Templates/ENTITY-CONTRACT.md) | Newly completed earlier | Spells and abilities | Complete (reused) | Summoning and Transformation |
| 26 | [ENVIRONMENT-PROFILE](../../../Templates/ENVIRONMENT-PROFILE.md) | Newly completed earlier | Environmental hazards (profile) | Complete (reused); hazard record added as HAZARD-RECORD | Environment Profiles |
| 27 | [EQUIPMENT-CATEGORY](../../../Templates/EQUIPMENT-CATEGORY.md) | Imported | Equipment and items; Weapons and armor (non-statistical) | Reused (E16-M1 statements added earlier); statistics now in EQUIPMENT-STATISTICS-RECORD | Inventory Rules; Equipment Design |
| 28 | [EQUIPMENT-STATISTICS-RECORD](../../../Templates/EQUIPMENT-STATISTICS-RECORD.md) | New CP2 | Weapons and armor (statistics) | NEW (Closing Package 2); structural only | Inventory Rules 3; Combat 4, 5, F12A; Catalogue Interfaces 3 (CF-299); Equipment Design |
| 29 | [FORCE-RECORD](../../../Templates/FORCE-RECORD.md) | Newly completed earlier | Supplementary | Complete (reused) | Mass Conflict and Sieges |
| 30 | [FORM-RECORD](../../../Templates/FORM-RECORD.md) | Newly completed earlier | Spells and abilities | Complete (reused) | Summoning and Transformation part 2 |
| 31 | [HAZARD-RECORD](../../../Templates/HAZARD-RECORD.md) | New CP2 | Environmental hazards | NEW (Closing Package 2); no hazard defined | Survival 5 and 6; Travel and Environment F19C; Environment Profiles 5; Hazards and Animals |
| 32 | [HISTORICAL-EVENT](../../../Templates/HISTORICAL-EVENT.md) | Imported | Historical events | Reused (U19 prompt added earlier) | World Simulation |
| 33 | [HUSBANDRY-RECORD](../../../Templates/HUSBANDRY-RECORD.md) | Newly completed earlier | Supplementary | Complete (reused) | Animal Husbandry |
| 34 | [INDIVIDUAL-RULE](../../../Templates/INDIVIDUAL-RULE.md) | Imported | Mechanical development | Reused unchanged | Governance: Rules Development Standards |
| 35 | [KINGDOMS-AND-NATIONS](../../../Templates/KINGDOMS-AND-NATIONS.md) | Newly completed earlier | Kingdoms and nations | Complete (reused) | Worldbuilding Standards |
| 36 | [LIFEPATH-TABLE](../../../Templates/LIFEPATH-TABLE.md) | Newly completed earlier | Supplementary | Complete (reused) | Lifepath |
| 37 | [LOCATION](../../../Templates/LOCATION.md) | Newly completed earlier | Locations | Complete (reused) | Campaign Management E18-M1 |
| 38 | [MECHANICAL-SUBSYSTEM](../../../Templates/MECHANICAL-SUBSYSTEM.md) | Imported | Mechanical development | Reused unchanged | Governance: Rules Development Standards |
| 39 | [MEMBERSHIP-RECORD](../../../Templates/MEMBERSHIP-RECORD.md) | Newly completed earlier | Factions (membership; supplementary) | Complete (reused) | Institutions and Membership |
| 40 | [NETWORK-RECORD](../../../Templates/NETWORK-RECORD.md) | Newly completed earlier | Infrastructure and utilities (supplementary) | Complete (reused) | Information and World Activity |
| 41 | [NPC-OR-CREATURE](../../../Templates/NPC-OR-CREATURE.md) | Imported | Significant characters; Creatures and adversaries (narrative); NPC statistics (narrative) | Adapted in Closing Package 2: pointer section added to the statistics records; earlier sections unchanged | NPCs E10 |
| 42 | [NPC-STATISTICS-RECORD](../../../Templates/NPC-STATISTICS-RECORD.md) | New CP2 | NPC statistics | NEW (Closing Package 2); adapts the printable NPC card | NPCs GM-05, E10.1, F12C 1 and 2 |
| 43 | [ORGANIZATION-OR-FACTION](../../../Templates/ORGANIZATION-OR-FACTION.md) | Imported | Factions | Reused (U18 prompts added earlier) | Factions and Followers |
| 44 | [PARADIGM](../../../Templates/PARADIGM.md) | Newly completed earlier | Spells and abilities | Complete (reused) | Magic |
| 45 | [PHASE-CLOSURE-REPORT](../../../Templates/PHASE-CLOSURE-REPORT.md) | Imported | None (governance record) | Reused unchanged | Development Lifecycle |
| 46 | [PLAYTEST-REPORT](../../../Templates/PLAYTEST-REPORT.md) | Imported | None (governance record) | Reused unchanged | Human Playtest |
| 47 | [PUBLICATION-READINESS-REPORT](../../../Templates/PUBLICATION-READINESS-REPORT.md) | Imported | None (governance record) | Reused (GM Manual check added earlier) | Publication Standards |
| 48 | [RELIGION-OR-DIVINE-TRADITION](../../../Templates/RELIGION-OR-DIVINE-TRADITION.md) | Newly completed earlier | Religions | Complete (reused) | Religion and Belief |
| 49 | [RESEARCH-RECORD](../../../Templates/RESEARCH-RECORD.md) | Newly completed earlier | Supplementary | Complete (reused) | Information and World Activity part 2 |
| 50 | [SCENE-CONTRACT](../../../Templates/SCENE-CONTRACT.md) | Newly completed earlier | Spells and abilities | Complete (reused) | Technology part 2 |
| 51 | [SETTING-OR-REGION](../../../Templates/SETTING-OR-REGION.md) | Imported | Worldbuilding; Geography; Settlements; Locations | Reused (U18/U19 prompts added earlier) | Worldbuilding Standards; Property and Facilities; World Simulation |
| 52 | [SKILL-OR-COMPETENCY](../../../Templates/SKILL-OR-COMPETENCY.md) | Imported | Skills and competencies | Reused unchanged | Skills; Competencies |
| 53 | [SPECIES](../../../Templates/SPECIES.md) | Newly completed earlier | Species | Complete (reused); lore only | Species and Physiology (lore boundary) |
| 54 | [SPECIES-MECHANICAL-PROFILE](../../../Templates/SPECIES-MECHANICAL-PROFILE.md) | New CP2 | Species mechanical profiles | NEW (Closing Package 2) | Species and Physiology sections 4, 15, 18 |
| 55 | [SPELL-AND-ABILITY-CARD](../../../Templates/SPELL-AND-ABILITY-CARD.md) | New CP2 | Spells and abilities (printable card) | NEW (Closing Package 2); structural only | Abilities and Talents 4.4 and 14; Magic 13; Rituals 8, 19; Psychic 7; Divine 8 |
| 56 | [VEHICLE-RECORD](../../../Templates/VEHICLE-RECORD.md) | Newly completed earlier | Supplementary | Complete (reused) | Mounted and Vehicle Combat |
| 57 | [VESSEL-SECTION](../../../Templates/VESSEL-SECTION.md) | Newly completed earlier | Supplementary | Complete (reused) | Large Vessels and Spacecraft |

## 4. Changes made in this work package (files owned by this stream)

New: SPECIES-MECHANICAL-PROFILE, EQUIPMENT-STATISTICS-RECORD, CRAFTING-RECIPE, HAZARD-RECORD, NPC-STATISTICS-RECORD, CREATURE-ADVERSARY-RECORD, SPELL-AND-ABILITY-CARD. Changed: NPC-OR-CREATURE (one appended pointer section; nothing removed; the original is preserved in `Archive/Template History`), TEMPLATE-INVENTORY (counts, 7 rows, 7 type rows, dated history of the prior counts) and README (list: the seven new templates plus nine earlier templates the README list had omitted). Each new template carries the Phase 4 header block, qualified references, status labels and checks.

## 5. Digital checks performed

- File count: `ls Templates` listing compared with the inventory table rows by script: 57 template rows, 57 files, no extra and no missing.
- Link integrity: every relative link in all 60 files of `Templates/` resolves to an existing file and, where a heading fragment is given, to an existing heading. 0 problems.
- Qualified references: every `CAN-nnn#anchor` in the 7 new templates, NPC-OR-CREATURE, the inventory and the README exists as a row in the Canon Rule-Level Index. 0 problems.
- Field completeness against sources, read manually: species profile lines (12 lines of section 4.2 and the blank profile of section 18); hazard record (13 fields of Survival section 6); recipe record (17 fields of Crafting section 5); weapon record (12 fields of Combat section 4); equipment record (20 fields of Inventory Rules section 3); shield statements (5 of Equipment Design section 5); ability table reference (section 4.4) and the creature record items of E10.2.
- No numeric value, species, spell, recipe, hazard definition, creature or catalogue entry appears in any new template; the only numbers are structural (the cap of 3, 0 to 3, 15 to 80, 100, 99, 2 to 8) and are quoted from the cited rule.

**Not performed:** independent verification; population of any template with game content; exercise in paper play; human playtest; print layout, physical print and printer checks.

## 6. Findings (exact issues; no solution invented)

| # | Finding | Evidence | Effect |
|---|---|---|---|
| T-1 | GM-05 NPC archetypes and tiers, the printable NPC card, the derived-stats table, GM-05A quick builds and F12C minor NPC and NPC Group sections are classified **Unresolved** (status basis N, no authority mapped) in the Canon Rule-Level Index, although the text states owner approval (OD-30, OD-31, Block 4 decisions) and marks F12C numbers (P) | Rule-Level Index rows CAN-034#gm-05--npc-quick-build-and-archetype-reference, #printable-npc-card, #derived-stats--when-a-full-npc-record-is-required, #gm-05a--generic-actor-and-creature-quick-builds-od-30, #f12c--minor-npcs-npc-groups-and-group-conflict | The two NPC templates label these parts [UNRESOLVED: see Findings]; they are not represented as certified. The E10-M1 and E10-M2 sections they also use are Approved. An owner or Atlas classification would settle it |
| T-2 | Combat section 6 (harm types) states its classification list is proposed, not approved resistance or damage rules | Combat section 6 text | EQUIPMENT-STATISTICS-RECORD does not treat the list as closed or active; a game names its own harm types |
| T-3 | Rule files still describe three of these templates as deferred: Abilities and Talents 4.4 ("optional ability card (Phase 4, deferred)"), Magic section 13 ("printable ability cards are Phase 4") and Species and Physiology 15.2 ("A printable species template waits for Phase 4") | Those lines | Wording is now stale. Not edited here (outside this stream's ownership; moving rule wording is for the lead or the owner). No mechanic is affected |
| T-4 | The Templates README had omitted nine earlier templates (ADVANCED-ITEM, ARC-RECORD, BATTLE-RECORD, FORCE-RECORD, HUSBANDRY-RECORD, LIFEPATH-TABLE, RESEARCH-RECORD, VEHICLE-RECORD, VESSEL-SECTION) | README before this change | Corrected by adding them to the README list; documentation only |
| T-5 | The catalogue Hazards and Animals sits wholly inside GM ONLY markers while the Survival hazard record structure is Shared | The two files | HAZARD-RECORD is labeled GM for populated copies; only observable signs are player-facing. No conflict in mechanics |


## Post-reconciliation update: T-1 resolved by CF-305 index rebuild

Finding T-1 (GM-05, GM-05A, F12C classified Unresolved) is resolved at the index level: GM-05 Mixed, F12C Mixed (numbers Provisional), GM-05A Approved optional GM aid (OD-30), per Mixed Rows and Conflicts.md and GM Reference Files.md. `NPC-STATISTICS-RECORD.md` and `CREATURE-ADVERSARY-RECORD.md` no longer carry [UNRESOLVED] markers and now show the reconciled classes. Owner confirmation C-3 (GM-05A quick-build derived examples recomputed correctly in this round) remains recorded as an owner-visible item; no template invents any value.
