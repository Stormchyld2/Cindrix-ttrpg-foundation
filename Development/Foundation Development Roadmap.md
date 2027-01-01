# Foundation Development Roadmap — recovered planning material

**Current package status (2026-12-24):** U01–U19 are owner-approved and documented (U18 under CF-056 and CF-057: [Factions and Followers](../Rules%20and%20Mechanics/Factions%20and%20Followers.md) and the settlement provisions of Construction F22). U16 and U17 were approved after initial U01–U15 source recovery. See [Crafting](../Rules%20and%20Mechanics/Crafting.md), [Construction](../Rules%20and%20Mechanics/Construction.md), [Agriculture](../Rules%20and%20Mechanics/Agriculture.md), [Property and Facilities](../Rules%20and%20Mechanics/Property%20and%20Facilities.md), [Optional Rules](../Rules%20and%20Mechanics/Optional%20Rules.md) and the [Owner Approval Register](Phase%201%20Owner%20Approval%20Register.md). U19 is implemented under CF-061, with its calendar and time supplement under CF-062 to CF-065 ([F11, Universal Calendar Standard](../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19); [World Simulation](../Rules%20and%20Mechanics/World%20Simulation.md)) with targeted corrections (CF-066), independently verified by Atlas (targeted), and formally accepted by the owner and closed (CF-067); human playtesting, calibration and paper-play usability are outstanding ([evidence](../Validation/Release%20Acceptance/U19%20Evidence/Implementation%20and%20Verification.md)). U20 is implemented under CF-068 to CF-076 ([evidence](../Validation/Release%20Acceptance/U20%20Evidence/Implementation%20and%20Verification.md)), independently verified by Atlas (targeted), and formally accepted by the owner and closed (CF-077); human playtesting, calibration and paper-play usability are outstanding. Recovered GM reference material is assigned to E17 and Phase 4, not implemented (CF-078, [record](../Validation/Release%20Acceptance/U20%20Evidence/Atlas%20Verification%20and%20Owner%20Acceptance.md#3-recovered-material-where-each-piece-goes)). U21 is implemented under CF-079 to CF-096, with a [combat timing correction](../Validation/Release%20Acceptance/U21%20Evidence/Combat%20Timing%20Correction.md) under CF-097 to CF-100, and self-verified ([evidence](../Validation/Release%20Acceptance/U21%20Evidence/Implementation%20and%20Verification.md)), and independently verified by Atlas (targeted) and formally accepted by the owner and closed (CF-103) ([record](../Validation/Release%20Acceptance/U21%20Evidence/Formal%20Owner%20Acceptance.md)); human playtesting, calibration and paper-play usability are outstanding. **U-series development packages: 21 of 21 completed (CF-104).** E01–E18 remain outstanding, Phase 4 remains deferred, and Foundation v1.0 is not certified; completing the U-series does not establish publication readiness. **Wave 0 planning documentation (CF-105 to CF-116) is recorded below, self-verified; Wave 1 has not started.** The earlier roadmap snapshot below is historical.

**Update — 2026-12-22 (organizational integration; decisions CF-002 to CF-019 in the [Decision Register](DECISION-REGISTER.md)).** The owner approved the integration of the complete organizational framework of ttrpg-foundations v1.0 into this repository, which is now the single authoritative reusable Cindrix tabletop RPG development template (permanent principle: *Build the foundation once. Build each game upon it.*). The following reconciles this roadmap with that direction; the historical roadmap text below is preserved unchanged, and where it differs this note and the [Development Lifecycle](../Governance/DEVELOPMENT-LIFECYCLE.md) govern:

- **Phase 1 and Phase 2 are unchanged.** U01 to U17 remain owner-approved and documented (verification pending); U18 to U21 and E01 to E18 remain outstanding, none implemented or resumed by the integration. Mechanical remediation (open findings IS-001 to IS-010) is a separately authorized assignment, not begun.
- **Phase 3 (establish the template repository) is fulfilled as to organization.** The Phase 3 layout below ("intended functional structure") is superseded by the permanent architecture in [Repository Standards](../Governance/REPOSITORY-STANDARDS.md), which retains the existing Rules and Mechanics, Characters and Game Master paths. The Phase 3 statement that the template should contain no mandatory fictional history, named species, kingdoms, gods, corporations, equipment catalogues or other setting-specific content remains a requirement; Blackbox-derived content currently in the Foundation does not yet satisfy it (IS-006).
- **Phase 4 (standardized development templates) is in progress, not complete.** Sixteen framework templates were imported and twenty-five were newly completed (41 in all, including the seven supplementary-track record templates, CH-0064); the 24 Phase 4 types and their coverage are listed in the [Template Inventory](../Templates/TEMPLATE-INVENTORY.md).
- **Phase 5 (validation and release) is outstanding.** The criteria below stand and are extended by [Template Maintenance](../Governance/TEMPLATE-MAINTENANCE.md): cross-system integration verification, applicable universal mechanical checks and the owner's explicit acceptance. Human playtesting and setting-specific calibration are transferred to derived games by owner decision of 2026-12-25. Owner acceptance was given 2026-12-25 (CL-10) and the Foundation was promoted to v2.1 on 2026-12-26 (CF-312); template designation approved (CF-313). Organizational integration completion is not Foundation acceptance.
- **Phase 6 (future game-development workflow)** is the derived-game lifecycle in the [Development Lifecycle](../Governance/DEVELOPMENT-LIFECYCLE.md) (eight steps, with overlap permitted) and the derived-game initialization procedure in [Project Initialization](../Governance/PROJECT-INITIALIZATION.md).
- The earlier direction of copying completed Cindrix mechanics into ttrpg-foundations at v1.0 is superseded (CF-002).


Source: Jay-supplied discussion text, 20 December 2026, lines 1–857. This planning record is not an approval of new rules or a completed audit. The later owner-confirmed internal template workflow supersedes the initial idea of a separately published universal game. U01–U15 are approved; U16–U21 and E01–E18 remain pending. The Foundation is standalone in completeness, not a mandatory separate player-facing rulebook.

## Initial breadth and candidate expansion scope

1. Existing mechanical foundations

These systems already have substantial material. Our primary task is to make them genre-independent and verify their completeness, not rebuild them.

System

Current status

Seven attributes and derived statistics

Established

D100 resolution

Established

Skills and competencies

Needs generalization

Training and advancement

Established

Character creation

Needs expansion

Occupations and backgrounds

Needs generalization

Combat and action economy

Needs expansion

Injury, healing and mortality

Established

Psychology, fear and stress

Established

Disease and illness

Established

Social interaction and reputation

Established

Investigation and evidence

Established

Travel and exploration

Needs expansion

Survival and environmental hazards

Established

Crafting and manufacturing

Needs reconciliation

Economics and trade

Needs generalization

Construction and agriculture

Established

Property and settlements

Established

Factions, followers and hirelings

Established

World simulation

Established

Campaign management

Established

NPC and encounter generation

Working rules exist

Optional rules and complexity presets

Established

Established does not mean fully playtested or publication-ready.

2. Character system expansion

The Foundation must accommodate multiple styles of character development.

Species, ancestry and physiology

Cultures and backgrounds

Classes, subclasses and specializations

Classless character development

Occupations and professions

Talents, traits and abilities

Advantages and disadvantages

Character size and physical capabilities

Languages and communication

Character aging and succession

Companions, familiars and mounts

Classes should remain an optional layer over our existing skill-based system.

3. Supernatural and magical systems

This is probably our largest new mechanical development area.

Module

Scope

Magic and spellcasting

Casting, resources, effects, resistance and advancement

Ritual magic

Preparation, participants, components and extended casting

Enchantment

Magical objects, weapons and equipment

Alchemy

Potions, elixirs, reagents and magical substances

Divine powers

Miracles, blessings, sacred abilities and divine influence

Psychic abilities

Mental powers, telepathy and telekinesis

Summoning

Creatures, spirits, entities and control

Transformation

Shapeshifting and altered forms

Curses and corruption

Persistent supernatural consequences

Necromancy

Death-related magic and supernatural reanimation

Supernatural travel

Portals, dimensional travel and magical transportation

Innate powers

Species abilities, mutations and supernatural gifts

These would establish mechanical rules, without defining which gods, spell names or forms of magic exist in a particular setting.

4. Expanded combat systems

Medieval and primitive combat

Modern and futuristic combat

Mounted combat

Aerial combat

Naval combat

Vehicle combat

Siege warfare

Mass combat and armies

Morale, surrender and retreat

Supernatural combat

Large creatures and exceptional size differences

Environmental combat

5. Creatures and adversaries

We already have generic NPC and creature quick-build procedures, but they need expanding into a comprehensive system.

Universal creature stat block

Creature creation and balancing

Natural weapons and armor

Resistances, immunities and vulnerabilities

Special abilities

Creature intelligence and behavior

Swarms and groups

Elite enemies and bosses

Encounter difficulty and threat assessment

Animal training and domestication

Individual games would provide their own bestiaries using these rules.

6. Technology and equipment

Technology levels

Universal equipment creation standards

Weapon and armor classification

Materials and durability

Equipment modification

Magical equipment

Cybernetics and augmentation

Advanced technology

Vehicles and transportation

Resource and energy systems

7. Game Master toolkit

A complete standalone system also needs everything a GM requires to run a game.

Adventure and campaign creation

Encounter generation

Dungeon and expedition design

Traps, puzzles and hazards

Treasure and reward generation

Random event tables

NPC and faction generation

Settlement and world generation

Downtime activities

Campaign progression

Optional horror and corruption systems

Session Zero

Homebrew creation and balancing

Printable character sheets and GM worksheets

Worked gameplay examples

8. Final organization and validation

Once everything is developed:

Preserve all original migrated material and its approval status.

Establish genre-independent mechanical authorities.

Separate mandatory core rules from optional modules.

Resolve outstanding proposals and contradictions.

Perform a substantive completeness audit.

Validate cross-module compatibility.

Conduct applicable mechanical verification; human playtesting belongs to derived games.

Produce a standalone System Reference Document.

Freeze Cindrix TTRPG Foundation v1.0.

Enable it as a GitHub template.

## Owner-confirmed workflow and universalization scope

lets universalize those blackbox specific mechanics first, then we can work our way down the list. the foundation should be just that a foundation that all games use in the cindrix games line, then we build genre specific rules on top and its own worldbuilding. This is more of a shortcut to the boring foundational mechanics work

Exactly, Jay. The purpose is to avoid spending months reinventing the same mechanics every time we develop a new game.

Build the engine once. Build the games on top of it.

The three mechanical layers

Layer

Purpose

Universal core

Attributes, dice, resolution, skills, training, time, actions and other shared mechanics.

Optional universal modules

Magic, psychology, crafting, survival, mass combat, economics and other selectable systems.

Individual game rules

Setting-specific classes, species, equipment, spells, occupations, creatures and worldbuilding.

For example, Avendria and Blackbox should use the same underlying crafting procedure. One character might forge a sword while another repairs an engine. The mechanics remain consistent; the recipes, materials and competencies differ.

Universalization work packages

I recommend proceeding in this order:

Game foundations and design principles

Attributes and derived statistics

Resolution, dice and difficulty

Character creation

Skills, competencies and occupations

Advancement and training

Time, actions and combat

Injuries, disease and psychology

Exploration, investigation and social interaction

Inventory, economics and trade

Crafting, construction and agriculture

Settlements, factions and world simulation

Game Master systems

Optional rules and configuration

We'll finish universalizing these existing systems before developing new ones.

Package 1 — Game foundations

I've reviewed the existing Game Foundations.md. It still defines the system as a modern investigation and survival RPG and includes Blackbox's historical eras, collapse scenarios and publication plans.

Here is what I propose changing:

Existing Blackbox principle

Universal Foundation equivalent

Modern investigation and survival RPG

Genre-independent tabletop RPG

Three predefined eras

Settings and eras defined by individual games

Classless occupations

Skill-based foundation supporting optional classes and occupations

Grounded realism

Configurable realism, from grounded to heroic fantasy

Blackbox-specific complexity presets

Configurable game and campaign presets

Blackbox campaign history

Independent setting and campaign canon

Zero Day instructional adventure

Game-specific introductory adventure

Blackbox publication structure

Independent publication structure for each game

The following remain unchanged:

Paper tabletop independence.

Seven core attributes.

D100 primary resolution.

Skill-based character development.

Training-based advancement.

Modular complexity.

Player agency.

Persistent world consequences.

Backward compatibility.

Owner-controlled mechanical approval.

We will also preserve the original source material, approved numerical values and decision history. No mechanical deletion or silent redesign.

so i am thinking this would be my workflow. Duplicate the template repo for the base foundation mechanics, then worldbuild on top of that to include history, species, classes or classless whichever, etc and then from that derive the final rules and mechanics needed for that particular ttrpg

That's exactly how I would structure it, Jay. It makes the Cindrix Foundation an internal game-development system rather than another game we have to publish.

Cindrix TTRPG Foundation

Approved universal mechanics and development standards

Create new game repository from template

Establish game identity and worldbuilding

History, geography, cultures, species, religions, factions and technology

Adapt mechanics to the world

Select applicable modules, develop character options and establish game-specific rules

Validate, balance and playtest

Independent tabletop RPG

Rulebooks, character sheets, adventures and supplements

The important principles

Each game inherits a known, approved version of the Foundation.

Each game selects only the mechanical modules relevant to its setting.

Unused modules remain inactive rather than becoming unnecessary player-facing rules.

Game-specific mechanics are developed within that game's repository.

Improvements with universal applications can be proposed for incorporation into the Foundation.

Updating the Foundation never automatically changes an existing game's approved rules.

Every resulting game is independently playable without requiring another rulebook.

This also reinforces what we're doing with Avendria: the worldbuilding should inform the game-specific mechanics, rather than the mechanics restricting the worldbuilding.

## Six-phase development plan (planning only)

Based on your intended workflow, I would narrow the scope of the Cindrix TTRPG Foundation. We are building a reusable game-development template, not a universal game that we intend to publish independently. That distinction eliminates a considerable amount of unnecessary work.

Phase 1 — Universalize the existing mechanics

Our first priority is converting the material inherited from Blackbox into genuinely setting-independent mechanics.

Package

Systems

U01

Game identity and design principles

U02

Attributes and derived statistics

U03

Dice, resolution and difficulty

U04

Character creation

U05

Skills, competencies and occupations

U06

Advancement and training

U07

Time and action economy

U08

Combat and defense

U09

Injury, recovery and disease

U10

Psychology, stress and fear

U11

Investigation and social interaction

U12

Inventory and equipment

U13

Economics and trade

U14

Travel and exploration

U15

Survival and environmental hazards

U16

Crafting and manufacturing

U17

Construction, agriculture and property

U18

Settlements, factions and followers

U19

World simulation

U20

GM rules and campaign management

U21

Optional rules and complexity presets

For each package, we preserve the existing mechanical substance, remove Blackbox dependencies from the active universal rules, and retain the original material in the historical archive.

We are converting, not rebuilding.

Phase 2 — Complete the missing universal mechanics

Once the existing mechanics are universalized, we develop the additional systems necessary to support a broad range of genres.

Package

Systems to develop or expand

E01

Species, ancestry and physiology

E02

Classes, subclasses and specializations

E03

Talents, traits, advantages and disadvantages

E04

Magic and spellcasting

E05

Rituals and enchantment

E06

Divine and supernatural abilities

E07

Psychic abilities

E08

Summoning and transformation

E09

Alchemy, curses and corruption

E10

Creature and adversary creation

E11

Mounts, familiars and companions

E12

Mounted, aerial, naval and vehicle combat

E13

Mass combat and siege warfare

E14

Technology levels and advanced technology

E15

Cybernetics and augmentation

E16

Equipment creation and balancing

E17

Encounter generation and threat assessment

E18

Adventure, dungeon and campaign design

These are generic mechanical systems, not setting content.

For instance, the Foundation establishes how a spell is learned, cast, resisted and resolved. Avendria establishes what spells exist, where magic comes from and who can wield it.

Phase 3 — Establish the template repository

I recommend retaining the organizational work we've already completed rather than unnecessarily restructuring everything. The following represents the intended functional structure, subject to reconciliation with the existing repository.

Cindrix TTRPG Foundation

Core Mechanics

Mandatory shared game engine

Character Development

Creation, skills, advancement and optional archetypes

Mechanical Modules

Magic, survival, technology, crafting and other systems

Game Master

Adjudication, encounters and campaign tools

Worldbuilding

Empty organizational structure and development templates

History and Chronology

Empty historical development templates

Game-Specific Mechanics

Reserved for individual game development

Adventures

Adventure development templates

Publications

Rulebook and manuscript structures

Resources

Character sheets, worksheets and reference templates

Development

Roadmaps, decisions, governance and validation

Archive

Historical sources and superseded material

The template should contain no mandatory fictional history, named species, kingdoms, gods, corporations, equipment catalogues or other setting-specific content.

Phase 4 — Create standardized development templates

This is another opportunity to save considerable time on future games.

We should establish reusable templates for:

Worldbuilding

Mechanical development

Species

Species mechanical profiles

Cultures

Classes and subclasses

Religions

Skills and competencies

Kingdoms and nations

Spells and abilities

Factions

Weapons and armor

Settlements

Equipment and items

Historical events

Creatures and adversaries

Geography

Crafting recipes

Cosmology

Environmental hazards

Locations

Encounters

Significant characters

NPC statistics

Each template establishes what information needs to be developed without dictating the creative content.

Phase 5 — Validation and release

Before declaring the Foundation ready for use, we need to verify:

No active dependencies on Blackbox-specific content.

No missing foundational mechanics.

No contradictory or duplicated mechanical authorities.

No broken internal references.

Compatibility between mandatory and optional modules.

Preservation of existing approved decisions.

Clear separation of approved and proposed mechanics.

Mechanical validation, crediting accepted evidence; human playtesting in derived games.

Version control and inheritance procedures.

Then we establish Cindrix TTRPG Foundation v1.0 as the approved GitHub template.

Phase 6 — Your future game-development workflow

1

Create repository from Cindrix Foundation template

2

Define game identity and design principles

3

Develop cosmology, geography and history

4

Develop species, cultures, religions and civilizations

5

Develop character classes or classless options

6

Select applicable foundational modules

7

Develop game-specific rules and mechanical content

8

Perform completeness and compatibility audits

9

Playtest and refine

10

Produce and publish the tabletop RPG

The source's earlier progress snapshots are historical and do not constitute current completion claims. See [Phase 1 Source Recovery](Phase%201%20Source%20Recovery.md).

## Supersession record — 2026-12-22

Preserved for provenance. The statements of this roadmap superseded by the owner's decisions of 2026-12-22 are: (1) the Phase 3 "intended functional structure" (superseded by CF-003); (2) the sequence in which the template repository is established after Phase 2 (the organizational framework was integrated before further mechanical development, CF-002); (3) the Phase 6 ten-step workflow (restated as the eight-step derived-game lifecycle, CF-007); and (4) any reading that Foundation acceptance needs no human playtesting (CF-013 formerly required it; superseded by the owner on 2026-12-25). No Phase 1 or Phase 2 package was removed or reordered.

## Owner-approved expansion supplement — 2026-12-24

**FEX-41 — Religion, Belief Systems and Religious Institutions** — Deferred mechanical development, approved scope. Dedicated modular ruleset covering belief and affiliation, religious institutions, religious practices and obligations, optional divine relationships and supernatural access, and religious consequences. Three independently configurable layers: belief/practice, institutions, and optional supernatural/divine systems. Integrate with E06 and existing social, faction, calendar, skill, resource and extraordinary ability procedures; no compulsory faith attribute or morality meter. Full governing requirements, scope, integration and acceptance criteria are recorded in [RD-030](../Research/External%20References/Cindrix%20Foundation%20-%20Approved%20Research%20Decisions.md#rd-030--fex-41--religion-belief-systems-and-religious-institutions). This supplements rather than replaces E06 or the existing religion worldbuilding template. No mechanical implementation or phase advancement authorized by this scope decision.


**RD-031 — Comprehensive modular Foundation expansion (twenty additional subject areas)** — Owner-approved scope and detailed design direction; deferred mechanical development. Retain all twenty: law, justice and governance; culture, customs and social status; family, kinship and inheritance; organizations, guilds and membership; education and academic institutions; diplomacy and political relations; character aging and life stages; information and communication networks; reputation, fame and notoriety; recreation and competition; disasters and population displacement; research, discovery and innovation; alchemy and substance preparation; death and supernatural existence; dreams and altered consciousness; animal husbandry and domestication; siege warfare; commercial enterprises; infrastructure and utilities; political and economic sanctions. Comprehensive reusable capability with selective activation, not compulsory complexity: reuse existing authoritative mechanics, supply genre-specific configuration and extend only actual gaps. Detailed scope, resolution and state ownership, prerequisites, dependency links, examples, tests and implementation boundaries for each are in [RD-031](../Research/External%20References/Cindrix%20Foundation%20-%20Approved%20Research%20Decisions.md#rd-031--comprehensive-modular-foundation-expansion-twenty-additional-subject-areas). Integrate with the existing E01–E18 roadmap and comparative research dependencies without inventing additional FEX identifiers or changing the phase sequence. No authoritative rule edits, numeric calibration, implementation or phase advancement are made by this scope supplement.

## Phase 2 Wave 0 planning reconciliation — 2026-12-24

Recorded under the owner's Phase 2 Wave 0 documentation assignment (CF-105 to CF-116, CH-0042). **Documentation only: no mechanic or number is approved, no E package is implemented, no U package is reopened, and Foundation v1.0 is not claimed.**

- Planning Decisions 1 to 5 are recorded with alternatives, consequences and approval history (CF-105 to CF-109).
- The complete original register FEX-01 to FEX-41 and the twenty RD-031 areas are preserved in [Expansion Register](../Research/External%20References/Cindrix%20Foundation%20-%20Expansion%20Register%20FEX-01%20to%20FEX-41.md) (CF-110).
- FEX-32, FEX-33 and FEX-34 are placed in the supplementary track, optional, with existing restrictions retained (CF-111).
- E12 has three internal parts (mounted and vehicle combat; environment profiles; large vessels and spacecraft) and E14 has expanded scope (CF-112).
- Implementation dependencies are corrected through internal milestones, with no new numbered package: E01 innate abilities follow the E03 ability framework; E12 part c follows E14 technology provisions; E16 part 1 precedes enchantment and part 2 follows it (CF-113).
- The RD-031 coverage summary is reconciled with the twenty entries (CF-114).
- **Supplementary track status (2026-12-25, CH-0064):** SUP-1 ([Institutions and Membership](../Rules%20and%20Mechanics/Institutions%20and%20Membership.md), [Religion and Belief](../Rules%20and%20Mechanics/Religion%20and%20Belief.md)), SUP-2a ([Information and World Activity](../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md)), SUP-3 ([Commercial Enterprises](../Rules%20and%20Mechanics/Commercial%20Enterprises.md)) and SUP-4a ([Personal Life](../Rules%20and%20Mechanics/Personal%20Life.md), including emergency exertion, CF-289) are implemented and self-verified; independent verification and acceptance outstanding. SUP-2b, SUP-4b and SUP-5 are not started (gated). Seven supplementary templates exist; the Phase 4 type count (24) is unchanged.
- The supplementary track is required Foundation v1.0 development scope; Phase 4 deferrals are unchanged; FEX-35 to FEX-40 remain separate closing work (CF-115).
- Full plan: [E01-E18 Development Plan and Readiness Assessment](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E01-E18%20Development%20Plan%20and%20Readiness%20Assessment.md) (CF-116). Evidence: [Wave 0 coverage verification](../Validation/Release%20Acceptance/E-Series%20Wave%200%20Evidence/Coverage%20Verification.md).
- The RD-001 and RD-002 numbering discrepancy is recorded as IS-011; no identifier was assigned.
- **Wave 1 has not started.** It waits for independent Atlas verification and owner acceptance of Wave 0.

### Wave 0 final remediation and E01 decisions — 2026-12-24 (19:07Z directive)

- E01-D01 to E01-D18 are approved, Option A each, with four owner clarifications: innate abilities follow the E03 shared ability framework (D08); needs are normal, modified or nonapplicable, with game-defined alternatives (D09); one resistance procedure inside the cap of 3, with exceptional immunity only through specifically approved modules or profiles (D10); existing movement allowances are defaults with approved per-mode exceptions (D13). Recorded as CF-117 to CF-135 ([E01 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E01-Baseline-Review-and-Owner-Decision-Package.md)).
- IS-011 is classified nonblocking, with RD-001 and RD-002 left unresolved (CF-136). IS-021 was reviewed against source evidence and three classification labels were reconciled with originals archived (CF-137).
- **E01 implementation is not authorized.** It remains gated by formal owner acceptance of Wave 0 and completion of E03 Part 1 (E03-M1). The Wave 0 dependency sequence is unchanged. Wave 1 has not started.

### Final Wave 0 owner rulings — 2026-12-24 (19:25Z)

- DR-05 and DR-10 are reaffirmed strictly within their original approval boundaries (CF-138). IS-011 stays nonblocking (CF-139). FEX-37 and FEX-38 stay scheduled closing work (CF-140).
- The E01 decision documentation (all eighteen decisions, four clarifications) is formally accepted (CF-141). E01 and E03 are not implemented.
- Wave 0 closure is authorized only after Atlas's independent verification (CF-142). **That verification has not been supplied, so Wave 0 is open.** Wave 1 has not started.

### E03 Part 1 decisions — 2026-12-24 (19:40Z directive)

- E03-D01 to E03-D18 are approved, Option A each, with six binding clarifications: one governing resolution procedure per activation (D05); no universal sustained-effect limit, with capacity established before availability (D09); stacking requirements and no new universal modifier cap (D10); resistance checks distinguished from harm protection (D11); module continuity without continuing benefits (D16); the complete fifteen-topic compatibility check before new rules are written (D18). Recorded as CF-143 to CF-161 ([E03 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-1-Baseline-Review-and-Owner-Decision-Package.md)).
- Outstanding downstream requirements: Stamina expenditure, sustained-effect capacity, non-harm resistance procedures, stacking definitions, the E01 link and action exceptions.
- **E03 Part 1, Part 2 and E01 are not implemented, the core compatibility check has not been performed, and Wave 0 stays open pending Atlas's independent verification.** Wave 1 has not started.

### Documentation reconciliation after Atlas's review — 2026-12-24 (19:52Z directive)

- E01 implementation follows E03 Part 1 acceptance: E01-M1 now needs E03-M1 and moves to wave 2, and E01-M1's scope includes D17 and D18. The critical path is ten waves. The E03 section 12 exclusions are reconciled with the complete fifteen-topic check, E03 verification covers AC01 through AC31, and the FEX-17 acceptance wording is reconciled with E01-D10 and E03-D11 (CF-163). Superseded wording is preserved. No mechanic or number changed, Wave 1 has not started and Wave 0 stays open.

### Wave 0 closed — 2026-12-24 (20:46Z)

Atlas's final targeted independent verification at `9b44fa2` is recorded (31 E milestones, ten waves, no cycle, four corrections pass), and the owner formally closed Wave 0 under CF-142 (CF-164). Wave 1 begins with E03-M1 alone, and E01-M1 follows E03 Part 1 acceptance. **Wave 1 has not started. E03 and E01 are not implemented and each needs a separate owner authorization.** No mechanic or number is approved and no Foundation v1.0 claim is made.

### E03 Part 1 implemented — 2026-12-24 (20:48Z directive)

The owner authorized Wave 1 and E03 Part 1 (E03-M1) implementation (CF-165). The fifteen-topic core compatibility check was performed first and found no genuine conflict with an accepted rule. The universal ability framework is written in `Rules and Mechanics/Abilities and Talents.md` (Part 1) with `Templates/ABILITY.md`, as the elective module E03-ABIL (off by default). It defines no ability, number, die, pool, cooldown or action allowance. **E03 Part 1 is implemented and self-verified, awaiting Atlas's independent verification and the owner's formal acceptance. It is not accepted.** E03 Part 2, E01 and every other E package are not started; E01 follows E03 Part 1 acceptance (CF-163). Evidence: [E03 Evidence](../Validation/Release%20Acceptance/E03%20Evidence/Implementation%20and%20Verification.md).

### E03 Part 1 accepted — 2026-12-24 (22:54Z)

The owner formally accepted E03 Part 1 (E03-M1, universal ability framework) at commit `70a7391` after Atlas's successful independent verification (CF-167). Wave 1 is complete. E01 (wave 2) is released as the next single assignment under the Accelerated Development Directive (AGENTS.md section 11). E03 Part 2 is not started.

### E01 implemented — 2026-12-24 (22:54Z release)

The owner released E01 after formally accepting E03 Part 1 (CF-167). All eighteen decisions and four binding clarifications are written in `Rules and Mechanics/Species and Physiology.md` (elective module E01-SPEC, off by default, all six presets), integrated into the affected rule files, the creation worksheet and the Mechanical Index, with the editorial findings F11 to F13 corrected and replaced passages archived first (CF-168). Targeted compatibility checks found no genuine conflict. **Self-verified only: Atlas's independent verification, the owner's formal acceptance, calibration and human playtesting are outstanding.** E03 Part 2 and all other E packages are not started. See the [evidence record](../Validation/Release%20Acceptance/E01%20Evidence/Implementation%20and%20Verification.md).

### E01 accepted — 2026-12-24 (23:10Z)

The owner formally accepted E01 (Species, Ancestry and Physiology), including both internal milestones, at commit `5d0b182` after Atlas's successful independent verification (CF-170). Wave 2 for E01 is complete. The owner directs E03 Part 2 next, starting with one consolidated decision package; it is a separate assignment and is not started by this entry. Calibration, human playtesting and paper-play usability remain outstanding.

### Waves 2 and 3 implemented — 2026-12-24 (23:20Z authorization)

The owner approved Option A for all 22 consolidated decisions with nine binding clarifications and authorized E03-M2, E02-M1, E04-M1, E10-M1 and E16-M1 (CF-172 to CF-194). All five were implemented in dependency order and self-verified. They await Atlas's consolidated independent verification and the owner's acceptance. On acceptance, every authorized Wave 4 package whose dependencies are satisfied is released; no separate Wave 3 closure audit is required.

### Waves 2 and 3 corrected; Wave 4 approved — 2026-12-24 (23:39Z)

Atlas's review at `81b9e7e` passed the Wave 2 and 3 architecture subject to three targeted corrections, now applied (CF-195). The owner approved Option A for all 22 Wave 4 decisions with binding clarifications 10 to 15 (CF-196 to CF-217). Wave 4 implementation starts, in dependency order, only after Atlas verifies the corrections and the owner formally accepts the prerequisite milestones.

### Waves 2 and 3 accepted; Wave 4 released — 2026-12-24 (23:45Z)

Atlas independently verified the three corrections at `c246b0e`. The owner formally accepted E03-M2, E02-M1, E04-M1, E10-M1 and E16-M1 (CF-218) and released all ten Wave 4 milestones for continuous implementation in dependency order. Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.

### Wave 4 implemented — 2026-12-24

All ten Wave 4 milestones (E04-M2, E05-M1, E06-M1, E07-M1, E08-M1, E09-M1, E09-M2, E10-M2, E14-M1 and E17-M1) were implemented under CF-195 to CF-217 and self-verified (CH-0058, DL-0070, CM-0046). They await Atlas's independent verification and the owner's formal acceptance. Calibration, human playtesting and paper-play usability remain outstanding. Nothing for Wave 5 has been developed.

### Wave 4 accepted; Wave 5 approved and implemented — 2026-12-25

Atlas verified the three Wave 4 corrections at `72f1857` and the owner formally accepted all ten Wave 4 milestones (CF-220). The owner approved Option A for all 22 Wave 5 decisions with binding clarifications 16 to 22 and released the seven Wave 5 milestones (CF-221 to CF-243). They were implemented and self-verified the same day (CH-0061, DL-0073, CM-0049) and await Atlas's independent verification and the owner's formal acceptance. Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding. Nothing for Wave 6 has been developed.

### Wave 6 approved; implementation gated — 2026-12-25 (00:22Z)

The owner approved Option A for all 11 Wave 6 decisions with binding clarifications 23 to 28 (CF-244 to CF-255) and resolved Development Plan Decision 15 (the F19A mounted combat values become working starting values on E12-Ma acceptance). E12-Ma and E16-M2 are not started: they proceed once E11-M1, E12-Mb and E05-M2 are independently verified and formally accepted. Wave 7 preparation continues in the read-only preparation thread.

### Waves 7 to 10 and supplementary track approved — 2026-12-25 (00:27Z)

The owner approved Option A for all 13 decisions of Waves 7 to 10 with binding clarifications 29 to 33 (CF-256 to CF-269; Development Plan Decision 16 resolves through E13-M1) and for 18 of 19 supplementary decisions with binding clarifications 34 to 39 (CF-270 to CF-288). SUP4a-D02, emergency exertion (RD-008), was outstanding and is **resolved by the owner's approval of RD-008-D01 Option A with binding clarification 40 (CF-289, 2026-12-25 00:31Z)**. SUP-1, SUP-2a, SUP-3 and SUP-4a are released and implemented and self-verified (CH-0064); SUP-2b, SUP-4b, SUP-5, Wave 6 and Waves 7 to 10 stay gated on their prerequisites. Wave 5 independent verification and acceptance remain outstanding.

### Wave 5 and SUP-1 to SUP-4a accepted; Wave 6, SUP-4b and SUP-5 released — 2026-12-25 (01:25Z)

After Atlas's independent verification at `e0c5ca6` the owner formally accepted all seven Wave 5 milestones (E05-M2, E08-M2, E11-M1, E12-Mb, E14-M2, E15-M1, E18-M1) and SUP-1, SUP-2a, SUP-3 and SUP-4a (CF-290). Wave 6 (E12-Ma, E16-M2), SUP-4b and SUP-5 are released. SUP-2b waits for E16-M2 acceptance; Waves 7 to 10 keep their dependency sequence. Human playtesting, calibration, paper-play usability and release acceptance remain outstanding.

### Wave 6, SUP-4b and SUP-5 implemented — 2026-12-25

Wave 6 (E12-Ma, E16-M2), SUP-4b and SUP-5 were implemented and self-verified (CH-0069). **Independent verification and owner acceptance are outstanding. Nothing is accepted.** SUP-2b waits for E16-M2 acceptance; Waves 7 to 10 stay dependency-gated. Evidence: [Wave 6, SUP-4b and SUP-5 Evidence](../Validation/Release%20Acceptance/Wave%206%20and%20SUP%20Evidence/Implementation%20and%20Verification.md).

### E12-Ma, E16-M2, SUP-4b and SUP-5 accepted; Wave 7 and SUP-2b released — 2026-12-25 (01:54Z)

After Atlas's independent verification and closure of W6-V01, W6-V02, SUP5-V01 and SUP5-V02 the owner formally accepted E12-Ma, E16-M2, SUP-4b and SUP-5 at `4357b84` (CF-291). Decision 15 is in effect. Wave 7 (E12-Mc) and SUP-2b are released. Waves 8 to 10 stay dependency-gated. Calibration, playtesting, paper-play usability and release acceptance are outstanding.

### E12-Mc implemented — 2026-12-25

E12-Mc (large vessels and spacecraft) was implemented and self-verified (CH-0072). **Independent verification and owner acceptance are outstanding; nothing is accepted.** E13-M1 starts when E12-Mc is accepted. SUP-2b is implemented in a separate thread.

### SUP-2b implemented — 2026-12-25

SUP-2b (advanced infrastructure, utilities, communications and research; SUP2b-D01, CF-282, with binding clarifications 36 and 37) was implemented and self-verified (CH-0073) as Part 2 of [Information and World Activity](../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md), with the new RESEARCH-RECORD template and Optional Rules row SUP2B-TECH. **Independent verification and owner acceptance are outstanding; nothing is accepted.** Waves 8 to 10 are not started.

### E12-Mc accepted; Wave 8 released — 2026-12-25 (02:00Z)

After Atlas's independent verification the owner formally accepted E12-Mc at `2b464e4` (CF-292, judgments J1 to J3). Wave 8 (E13-M1, mass combat and siege warfare) is released. E17-M2 follows E13-M1 acceptance. Calibration, playtesting and release acceptance are outstanding.

### E13-M1 implemented — 2026-12-25

E13-M1 (mass combat and siege warfare) was implemented and self-verified (CH-0075). **Independent verification and owner acceptance are outstanding; nothing is accepted.** E17-M2 starts when E13-M1 is accepted. Evidence: [Wave 8 Evidence](../Validation/Release%20Acceptance/Wave%208%20Evidence/Implementation%20and%20Verification.md).

### E13-M1 and SUP-2b accepted; supplementary track complete; Wave 9 released — 2026-12-25 (02:17Z)

After Atlas's independent verification the owner formally accepted E13-M1 and SUP-2b at `cda09f0` (CF-293). The supplementary expansion track (SUP-1 to SUP-5) is fully accepted. Wave 9 (E17-M2, the consolidated threat assessment) is released; Wave 10 (E18-M2) stays gated on E17-M2 acceptance. Calibration, playtesting and release acceptance are outstanding.

### E17-M2 implemented — 2026-12-25

E17-M2 (final threat check) was implemented and self-verified (CH-0077). **Independent verification and owner acceptance are outstanding; nothing is accepted.** E18-M2 (Wave 10) starts when E17-M2 is accepted. Evidence: [Wave 9 Evidence](../Validation/Release%20Acceptance/Wave%209%20Evidence/Implementation%20and%20Verification.md).

### E17-M2 accepted; Wave 10 released — 2026-12-25 (02:57Z)

After Atlas's independent verification the owner formally accepted E17-M2 at `0c101af` (CF-294, judgments J1 to J3). Wave 10 (E18-M2, campaign and adventure arcs) is released. After it: the final integration pass and the closing work (FEX-35 to FEX-40) remain.

### E18-M2 implemented — 2026-12-25

E18-M2 (campaign arcs and adventure patterns) was implemented and self-verified (CH-0079). **Independent verification and owner acceptance are outstanding; nothing is accepted.** This completes the implementation of every approved E-series milestone and supplementary package; the final integration pass and the closing work (FEX-35 to FEX-40) remain. Evidence: [Wave 10 Evidence](../Validation/Release%20Acceptance/Wave%2010%20Evidence/Implementation%20and%20Verification.md).

### E18-M2 accepted; planned expansion complete; mechanical scope freeze — 2026-12-25 (03:05Z)

After Atlas's independent verification the owner formally accepted E18-M2 at `dae6ccf` (CF-295, judgments J1 to J4). **All 31 primary mechanical expansion milestones and the entire supplementary expansion track are implemented, independently verified and owner-accepted. This is completion of the planned mechanical expansion, not Foundation v1.0 certification.** A mechanical scope freeze is in effect. The closing work is four packages: (1) final integration (authorized and in progress), (2) Phase 4 tabletop materials (conditionally authorized after Package 1 acceptance), (3) human playtesting and calibration (preparation authorized), (4) Foundation v1.0 release (gated on owner certification). Calibration, human playtesting, paper-play usability and release acceptance are outstanding.

### Targeted balance corrections (CF-308) — 2026-12-25

The owner authorized BAL-01 to BAL-08 before final mechanical freeze consideration. Implemented on the existing Closing Package 2 branch, not main: three default skill attributes, related dependencies and task-alternative and competency clarifications. The approved wider architecture and other values remain; no further expansion or phase advancement authorized. See the [Decision Register](DECISION-REGISTER.md) and [Closing Package 2 Targeted Completion Report](../Validation/Release%20Acceptance/Closing%20Package%202%20Evidence/Closing%20Package%202%20Targeted%20Completion%20Report.md). Independent verification, owner acceptance, human testing and calibration remain outstanding.


## Current closing directive — 2026-12-25
The owner authorizes CL-01–10 in the [Consolidated Closing Checklist](Consolidated%20Closing%20Checklist.md). This supersedes the separate Package 3 human playtesting phase and earlier Foundation human testing gates. Credit accepted verification, complete genuine outstanding checks, then proceed to closure and release subject to substantive evidence. Historical status entries above remain historical, not current requirements.


### Consolidated closure scope — CF-310 and CF-311 (2026-12-25)

Owner approved R-14's targeted correction of Complexity 6 effective training hours (85/170/340/680/1600, 2875 total, 180 rounded active days at 2× and eight qualifying hours/day). The existing human playtesting and setting-dependent calibration transfer under CF-309 is extended to physical print/readability and human onboarding tests under CF-311. Those are derived-game validation requirements, not Foundation gates; the 9 pt provisional minimum remains and applicable digital paper-play, field coverage, minimum-size and layout checks remain. No human test is certified. Independent verification and the owner's acceptance remain necessary; proceed directly from consolidated closure to applicable final release steps without re-auditing accepted scope.


## Release status — Foundation v2.1 (2026-12-26)

The owner formally accepted Foundation v1.0 in its entirety and Chaos-Inspired World Dynamics v1.1 in its entirety, and directed promotion of the complete Foundation to **v2.1** (CF-312). Phase 5 (validation and release) is complete within the approved scope and Phase 6 (derived-game workflow) is open for derived games. The Phase 5 "Freeze" and "Enable it as a GitHub template" steps above are fulfilled by the v1.0 freeze (`8128d22`), the v2.1 release and the owner-approved template designation (CF-313); see the [Consolidated Closing Checklist (v2.1 section)](Consolidated%20Closing%20Checklist.md#foundation-v21-release-promotion--2026-12-26). The historical roadmap text above is preserved and its earlier status notes are superseded by this section. Foundation development is formally closed; future development is driven by genuine requirements identified while creating derived games. Human playtesting, setting-specific calibration, physical print/readability and human onboarding remain derived-game activities (CF-309, CF-311) and are not claimed as performed.
