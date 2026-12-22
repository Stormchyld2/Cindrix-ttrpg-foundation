# Template Inventory

Complete inventory of standardized development templates (Foundation Development Roadmap, Phase 4; decision CF-010). It identifies imported templates, newly completed templates, outstanding templates, governing dependencies and approval and verification status.

**The complete standardized template requirement is NOT fulfilled.** Nineteen templates exist (sixteen imported, three newly completed). Of the 24 template types listed in Roadmap Phase 4, 8 are outstanding or only partially covered because they depend on unfinished mechanical packages, and 2 more are independent of mechanics but not yet created (owner direction pending). The Roadmap's Phase 4 requirement stays open.

Approval and verification status: the imported templates were accepted with framework v1.0 as part of the framework's own acceptance (a desk-based acceptance; no game was developed from them). None has been exercised in a Cindrix game, and no independent verification of any template within Cindrix has been performed.

## Existing imported templates (16)

| Template | Covers (Roadmap Phase 4 type or role) | Import status | Governing dependencies | Approval and verification |
|---|---|---|---|---|
| [MECHANICAL-SUBSYSTEM](MECHANICAL-SUBSYSTEM.md) | Mechanical development | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [INDIVIDUAL-RULE](INDIVIDUAL-RULE.md) | Mechanical development | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [CHARACTER-ATTRIBUTE](CHARACTER-ATTRIBUTE.md) | Character attributes | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [SKILL-OR-COMPETENCY](SKILL-OR-COMPETENCY.md) | Skills and competencies | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [CHARACTER-CREATION](CHARACTER-CREATION.md) | Character creation | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [EQUIPMENT-CATEGORY](EQUIPMENT-CATEGORY.md) | Equipment and items; weapons and armor (non-statistical record) | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [SETTING-OR-REGION](SETTING-OR-REGION.md) | Worldbuilding; geography; settlements; locations | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [HISTORICAL-EVENT](HISTORICAL-EVENT.md) | Historical events | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [ORGANIZATION-OR-FACTION](ORGANIZATION-OR-FACTION.md) | Factions; kingdoms and nations (interim) | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [NPC-OR-CREATURE](NPC-OR-CREATURE.md) | Creatures and adversaries; significant characters; NPC statistics (partial) | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [ADVENTURE-OR-SCENARIO](ADVENTURE-OR-SCENARIO.md) | Adventures (not a Roadmap Phase 4 type) | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [AUTHOR-DECISION](AUTHOR-DECISION.md) | Governance record | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [AUDIT-REPORT](AUDIT-REPORT.md) | Governance record | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [PLAYTEST-REPORT](PLAYTEST-REPORT.md) | Governance record | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007; TF-019); not exercised in a Cindrix game |
| [PHASE-CLOSURE-REPORT](PHASE-CLOSURE-REPORT.md) | Governance record | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |
| [PUBLICATION-READINESS-REPORT](PUBLICATION-READINESS-REPORT.md) | Governance record | Imported verbatim (exact blob equal to source; see manifest) | None | Inherited with framework v1.0 (TF-007); not exercised in a Cindrix game |

## Newly completed templates (3)

| Template | Roadmap Phase 4 type | Status | Governing dependencies | Approval and verification |
|---|---|---|---|---|
| [COSMOLOGY-OR-MYTHOLOGY](COSMOLOGY-OR-MYTHOLOGY.md) | Cosmology | Created under CF-010 | None: lore only; mechanical dependencies are references | Scope authorized by CF-010; wording awaits owner review; structurally self-verified only |
| [CULTURE](CULTURE.md) | Cultures | Created under CF-010 | None: lore only; mechanical dependencies are references | Scope authorized by CF-010; wording awaits owner review; structurally self-verified only |
| [RELIGION-OR-DIVINE-TRADITION](RELIGION-OR-DIVINE-TRADITION.md) | Religions | Created under CF-010 | None: lore only; mechanical dependencies are references | Scope authorized by CF-010; wording awaits owner review; structurally self-verified only |

## Roadmap Phase 4 coverage (24 types)

| Roadmap Phase 4 type | Status | Template | Governing dependency (outstanding items wait for it) |
|---|---|---|---|
| Worldbuilding | Covered | SETTING-OR-REGION; Worldbuilding Standards | — |
| Mechanical development | Covered | MECHANICAL-SUBSYSTEM; INDIVIDUAL-RULE | — |
| Species | **Outstanding** (independent of mechanics) | None yet; a lore-only species template is possible | None; creation awaits owner direction (OQ-2) |
| Species mechanical profiles | **Outstanding** (mechanically dependent) | — | E01 Species, ancestry and physiology |
| Cultures | Newly completed | CULTURE | — |
| Classes and subclasses | **Outstanding** (mechanically dependent) | — | E02 Classes, subclasses and specializations |
| Religions | Newly completed | RELIGION-OR-DIVINE-TRADITION | — |
| Skills and competencies | Covered | SKILL-OR-COMPETENCY | — |
| Kingdoms and nations | **Outstanding** (independent of mechanics); ORGANIZATION-OR-FACTION usable meanwhile | ORGANIZATION-OR-FACTION (interim) | None; creation awaits owner direction (OQ-2) |
| Spells and abilities | **Outstanding** (mechanically dependent) | — | E03 to E09 (talents, magic, rituals, supernatural and psychic abilities, summoning, alchemy) |
| Factions | Covered | ORGANIZATION-OR-FACTION | — |
| Weapons and armor | **Partially covered**: non-statistical records only; statistics outstanding | EQUIPMENT-CATEGORY | Equipment mechanics and E16 Equipment creation and balancing; missing catalogues (IS-002) |
| Settlements | Covered (as a region or location record) | SETTING-OR-REGION | — |
| Equipment and items | Covered | EQUIPMENT-CATEGORY | — |
| Historical events | Covered | HISTORICAL-EVENT | — |
| Creatures and adversaries | Covered for lore and a record; **statistics partially outstanding** | NPC-OR-CREATURE | E10 Creature and adversary creation |
| Geography | Covered | SETTING-OR-REGION | — |
| Crafting recipes | **Outstanding** (mechanically dependent) | — | Crafting mechanics (U16, approved) and recipe data; recipes depend on equipment catalogues (IS-002) and E16 |
| Cosmology | Newly completed | COSMOLOGY-OR-MYTHOLOGY | — |
| Environmental hazards | **Outstanding** (mechanically dependent) | — | Hazard definitions missing (IS-001); Survival (U15) |
| Locations | Covered | SETTING-OR-REGION | — |
| Encounters | **Outstanding** (mechanically dependent) | — | E17 Encounter generation and threat assessment |
| Significant characters | Covered | NPC-OR-CREATURE | — |
| NPC statistics | **Partially covered** | NPC-OR-CREATURE | NPC mechanics in Game Master/NPCs.md; verification pending |

Counts: covered 11 (Worldbuilding, Mechanical development, Skills and competencies, Factions, Settlements, Equipment and items, Historical events, Geography, Locations, Significant characters, plus Creatures and adversaries for lore); newly completed 3 (Cultures, Religions, Cosmology); partially covered 2 (Weapons and armor, NPC statistics); outstanding and mechanically dependent 6 (Species mechanical profiles, Classes and subclasses, Spells and abilities, Crafting recipes, Environmental hazards, Encounters); outstanding and independent 2 (Species, Kingdoms and nations).

Templates dependent on unfinished mechanical packages remain outstanding until their governing mechanics are approved; no mechanic is invented to complete a template.
