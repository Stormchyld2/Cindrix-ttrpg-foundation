# Universal Character Record and Modular Character Sheet Architecture

**Status:** Owner-approved architectural direction, 2026-12-24. Documentation only; no new gameplay mechanics, numerical values, printable layouts, or software implementation are approved by this record.

**Scope:** Universal Cindrix TTRPG Foundation. Applies to classless, class-based, and hybrid derived games. This is a character-record and sheet-construction standard, not a replacement for [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md), a second advancement engine, or a Blackbox character sheet.

## 1. Governing principle

The Foundation defines how character information is identified, recorded, updated, and assembled from activated mechanics. Each derived game selects relevant modules, supplies its game-specific rules and content, and designs its own player-facing sheets. A sheet records and presents mechanical outcomes; the authoritative rules calculate and adjudicate them.

A derived game must not inherit Blackbox-specific occupations, funds, era labels, attributes, equipment, or other setting-dependent assumptions as mandatory fields. The same framework must support a game with no classes, a game with classes and subclasses, and a hybrid game. Species, culture, occupation, level, magic, cybernetics, companions, and other specialized categories are optional unless the derived game's selected rules require them.

## 2. Three distinct responsibilities

### A. Universal character record

The record is the canonical *character-facing information model*, not a fixed printable page. It provides a stable way to identify character identity, the applicable campaign/game profile, activated rule modules, recorded values, references, and changes. Only fields actually required by the selected mechanics and game configuration are compulsory. It must support both initial creation and subsequent play.

Every recorded mechanical field should have a clear label, meaning, owning ruleset, applicable scope, permitted value or notation where defined by that ruleset, and a location for current state. Where applicable, it should distinguish a base value from a derived or temporary value, and permanent changes from temporary conditions. These distinctions do not authorize new statistics or tracking obligations.

### B. Module-owned record requirements

Each optional or core mechanical module owns the definition and resolution of its own values and states, including any required recording fields. Examples of potential modules are species/physiology, classes, talents, skills, magic, divine abilities, psychic abilities, cybernetics, inventory, vehicles, and companions. The universal record links to those requirements; it does not duplicate their calculations or become a second authority.

Each module specification should identify, as applicable:
- Fields that must appear when the module is enabled, and fields that are optional.
- Field definitions, allowed notation, source rule, and state owner.
- Creation-time entries versus entries that change during play.
- Resources, conditions, durations, or progress that must actually be tracked.
- Cross-references to other modules and shared values, without duplicating authoritative fields.
- Player-visible versus GM-only information and any relevant privacy or secrecy boundary.
- A usable paper-recording example and a minimal-field acceptance test.

A module's inclusion does not require a new tracker if an existing Foundation record already holds the state. Routine activity requires no record merely because a module is enabled.

### C. Derived-game sheet presentation

A derived game chooses which sections to display, their order, labels consistent with the rules, visual organization, and any additional setting-specific descriptive fields. It may combine, omit, or move sections so long as every required active mechanical field remains available and unambiguous. A game may use one main sheet plus continuation sheets rather than force all optional subsystems onto a single page.

Printable layouts are presentation artifacts; they are not the authority for rules or character values. Changing page layout must not change mechanics. A sheet may refer to separate equipment, companion, spell, or campaign records when those are the authoritative paper records.

## 3. Modular construction contract

1. **Select configuration.** Identify the derived game and applicable campaign profile, including activated modules and any module prerequisites, using [Campaign Profiles](../Rules%20and%20Mechanics/Campaign%20Profiles.md) and [Optional Rules](../Rules%20and%20Mechanics/Optional%20Rules.md).
2. **Collect required fields.** Gather each activated module's documented recording requirements and any selected game-specific fields. Do not automatically include fields from inactive modules.
3. **Resolve ownership.** Where multiple modules use the same statistic, resource, identity, or state, display or reference the single authoritative record. Avoid conflicting duplicates and parallel tracking.
4. **Organize for play.** Prioritize frequently referenced and frequently updated values; group related information; keep enough writable space for actual tabletop use. Make optional continuation sections available.
5. **Validate coverage.** Confirm all active mandatory fields are present or clearly referenced, all labels are interpretable, and no inactive mechanic is represented as mandatory.
6. **Maintain through play.** Changes follow the owning mechanical procedure. The sheet records the result; it does not independently grant, calculate, or adjudicate benefits.

## 4. Paper-first template library — future implementation

The architecture supports reusable printable section templates, including a compact core record, optional module sections, and continuation pages. Templates should be composable and adaptable to US Letter and A4, portrait and landscape where useful. They should provide writable space, readable labels, and a distinction between required mechanical information and optional narrative detail.

**This approval documents the architecture only.** It does not certify that any template library already exists, approve a particular visual design, require automatic sheet generation, or authorize software. Final printable template design should follow E01–E18 field-definition work to avoid speculative sections and rework. A future software generator, if desired, requires separate authorization and must never be necessary for tabletop play.

## 5. Compatibility and authority

- [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md) governs creation, validation, and character finalization; this document governs how approved outputs are recorded and assembled into sheets.
- [Campaign Profiles](../Rules%20and%20Mechanics/Campaign%20Profiles.md) and [Optional Rules](../Rules%20and%20Mechanics/Optional%20Rules.md) govern configuration and activation; this document introduces no new mandatory profile category.
- E01–E18 and applicable FEX/approved research define future module-specific field requirements as those mechanics are developed. Do not infer that planned mechanics are already implemented.
- Existing Blackbox-derived character sheets and examples remain historical or derived-game references, not the universal master.
- No new attributes, point budgets, resource pools, dice mechanics, formulas, advancement pathways, or numerical thresholds are created here.
- Player and GM visibility rules continue to apply; a player sheet must not disclose GM-only material merely because a module exists.

## 6. Acceptance criteria for later implementation

A future review should demonstrate, on paper:
1. A classless character record without class fields.
2. A class-based character record with appropriate class fields.
3. A hybrid character record without duplicate progression or statistics.
4. A nonmagical configuration with no mandatory magical sections.
5. A supernatural or technological configuration with only its activated module fields.
6. A multi-page/continuation layout that preserves the same authoritative character state.
7. Character advancement and temporary-state updates recorded according to owning rules.
8. No dependency on a computer, application, grid, or automatic calculation engine.
9. No Blackbox-specific default fields imposed on unrelated derived games.

## 7. Implementation boundary and open verification

This is a stable architectural contract for E-series development, not evidence of implementation completeness. A targeted audit must compare existing character-sheet files and character-creation requirements against this standard before authoring new templates. Any genuine conflicting approved mechanic or requirement for a new substantive rule returns to the owner for decision. GM usability, cross-system integration, calibration, and human playtesting remain later validation work.
