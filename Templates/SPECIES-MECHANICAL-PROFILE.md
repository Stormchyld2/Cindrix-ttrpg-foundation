# Species Mechanical Profile Template

Controlling standard: [Rules Development Standards](../Governance/RULES-DEVELOPMENT-STANDARDS.md) and [Species and Physiology](../Rules%20and%20Mechanics/Species%20and%20Physiology.md) (E01; `CAN-058`; accepted CF-170) sections 4, 15 and 18. Follow [AGENTS.md](../AGENTS.md) and the [Phase 4 Production Standard](PHASE-4-PRODUCTION-STANDARD.md). Built on the [Individual Rule](INDIVIDUAL-RULE.md) header. Printable adaptation of the blank profile of section 18; it adds **no field, rule, number or species**. The Foundation supplies no species. Every number is written by the game that owns the profile and is approved and calibrated there. Replace prompts with game-specific content. Do not treat a populated template as verified work, and do not treat a populated profile as an approved species: a species is approved only by an owner decision that names it.

```
Aid: Species Mechanical Profile | Kind: template (printable record)
Audience: Shared (the balance-review result is a GM record; keep it on the GM copy)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus Closing Package 2
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-058#4-the-species-profile-e01-d04; CAN-058#15-recording-at-creation-e01-d17; CAN-058#18-blank-profile-copy-only-the-lines-that-change
Modules required: Species and Physiology (E01) — optional module; with the module off no species field is compulsory
Excluded when module disabled: yes
Status classes shown: Approved (structure: E01-D01 to D18, CF-117 to CF-135, accepted CF-170) | Provisional (every game value: calibration and playtesting outstanding)
This aid is derived. It is not rules authority.
```

The header below is development metadata (the Individual Rule header, section 4.3). It is **not** part of the profile.

- Record ID: <!-- Game-assigned, F27 namespaced convention. The Foundation supplies none. -->
- Owner / authority:
- Approval classification: <!-- Approved, Provisional, Proposed or Superseded. A newly written species starts Proposed until an owner decision names it. -->
- Applicable revision:
- Related record references: <!-- The lore record (a SPECIES template, lore only) and each innate ability's E03 record. The profile and the lore record cross-refer and never duplicate each other. -->
- Owner approval reference:

## How to fill this in (section 4.1)

Write **only differences**. Each line has three states:

- **As reference:** leave the line out; the existing rule applies unchanged.
- **Changed:** state the change in one line and the rule it changes.
- **Not applicable:** the being has no such need or part (sections 8 and 9 of the rule).

A profile **never restates a rule** and never copies a formula. It is chosen at creation and changes only through an approved module such as transformation (E08). A quick-build NPC notes only what matters in the scene.

## The profile (the twelve lines of section 4.2; blank profile of section 18)

```
Species profile (E01)                          ID:            Version:
Name:                  Game:              Lore record:
```

### Identity

- **Name, ID, game, version, lore record:** <!-- Lore record: the SPECIES template record. -->
- **Ancestry (optional):** <!-- Off unless the game uses it. Mixed ancestry is optional and off unless elected (section 13): choose one parent species' profile and describe the rest in words, or write a separate mixed profile. Benefits from two profiles are never added together; a character never has two profiles. -->

### Attributes (section 5)

```
Attributes (changes sum to zero):  STR  CON  DEX  INT  PER  WIL  PRE
Creation limits (inside 15 to 80; lowered ceiling if any):
```

| | STR | CON | DEX | INT | PER | WIL | PRE | Sum |
|---|---|---|---|---|---|---|---|---|
| Change (must sum to zero) | | | | | | | | 0 |
| Raised minimum (creation) | | | | | | | | |
| Lowered maximum (creation, not above 80) | | | | | | | | |
| Lowered natural ceiling (not above 100) | | | | | | | | |

<!-- Applied once to Base after the primary award (350), before any age trade. Limits are checked after the species change and again after the age trade. A profile may not raise a creation limit above 80, lower a minimum below 15 plus the award, or raise the advancement ceiling above 100. State what a raised minimum requires if a method cannot meet it: choose another method or another species. -->

### Life stages (section 14)

```
Life stages: adult at ____ ; Youthful ____ ; Baseline ____ ; Experienced ____ ; Elder ____
```

- **Adult at (game's own age units):**
- **Youthful / Baseline / Experienced / Elder age ranges:** <!-- A species may use fewer than four bands. No match uses the middle (Baseline) band, which has no trade. The trade (up to 5 points), the 25-point skill exception and the 350 total stay as approved. Player characters are adults of their species. -->
- **Aging during play / never ages (section 14.2):**

### Body (sections 10 and 11)

```
Body: size word ___ ; hands or equivalent ___ ; equipment fit ___ ; speech ___
```

- **Size word:** <!-- A descriptive word with no automatic modifier (small, medium, large or the game's own). -->
- **Hands or equivalent / unusual limbs:**
- **Equipment fit:** <!-- Size decides whether equipment, vehicles and spaces fit; no automatic resizing or free replacement (Inventory Rules). -->
- **Speech:**
- **Carrying adjustment (only if STR does not already account for it):**

### Movement (section 12.1)

```
Movement: mode ___ (conditions ___ ; allowance: existing / approved exception ___ )
```

| Mode (flight, swimming, climbing, burrowing or other) | Conditions (space, load, free limbs, medium) | Allowance: "as the existing calculation" or the owner-approved exception | Owner approval reference |
|---|---|---|---|
| | | | |

<!-- Each mode is declared separately; walking, swimming and flying are not assumed identical. Journeys use the existing journey speeds unless the profile states a calibrated journey rate (this file supplies none). -->

### Senses (section 12.2)

```
Senses: condition changed ___
```

- **Condition changed (name the existing condition) or lost sense (blinded / deafened):** <!-- No new sense table and no new modifier. Name the tasks a sense supports. -->

### Needs (section 8)

```
Needs: food ___ water ___ air ___ rest ___ temperature ___ habitat ___ (Normal / Modified / Not applicable)
```

| Need | Class (Normal is not written; write Modified or Not applicable) | If Modified: substance, amount or alternative, in the terms of the existing rule | If Not applicable: the one rule it removes |
|---|---|---|---|
| Food and water | | | |
| Breathing | | | |
| Rest | | | |
| Temperature | | | |
| Habitat | | | |
| Supernatural sustenance | | | |

<!-- A nonbiological being has no biological requirement imposed. Thresholds, rates and formulas stay the same; a profile changes the declared amount or substance, never a formula. An alternate eight-hour rest uses the existing adequate-sleep amounts and never also the hourly amounts for the same hours (section 8.3). -->

### Health (section 8)

```
Health: recovery and care ___ ; susceptibility ___
```

- **Recovery and care (what rest and care mean; which existing skill gives care):**
- **Susceptibility (the Disease catalogue field Susceptibility; an immunity is governed by section 9.4):**

### Protection (section 9)

```
Protection: natural armor ___ (named harm, 0 to 3, inside the cap of 3) ; vulnerability ___ ; immunity ___ (approved reference)
```

- **Natural armor (named kind of harm, 0 to 3):** <!-- Inside the total protection cap of 3 with all sources. Natural armor is armor; resistance checks stay separate (section 9.3). -->
- **Vulnerability:** <!-- Raises the harm profile one step (section 9.2). -->
- **Immunity (approved reference):** <!-- Only where the exposure cannot affect the being, or through a specifically approved module or profile (section 9.4). -->

### Natural attacks (section 10)

```
Natural attack: ___ (Close Combat; Low or Moderate)
```

- **Natural attack and harm profile:** <!-- An attack, never an extra action. Use the four existing harm profiles. -->

### Innate abilities (section 7)

```
Innate abilities: ___ (E03 record IDs)
```

- **E03 ability record IDs held by every member:** <!-- Each ability is an Ability record. State a feature once: as a profile line or as an ability record, not both (section 7.2). -->

### Limitations and balance (section 7.3)

```
Limitations and balance review: ___ ; owner approval reference: ___
```

- **Drawbacks:**
- **Whole-package balance review result (RD-012; a statement, never a number):**
- **Owner approval reference:**

## Recording at creation (section 15; the profile only changes the fields it changes)

| Character-record field | Required? | Source in this profile |
|---|---|---|
| Species (name and profile ID) | Required when the module is on | Identity |
| Ancestry | Optional | Identity |
| Attribute change applied | Required if the profile has one | Attributes |
| Profile creation limits | Required if the profile has them | Attributes |
| Life-stage band and starting age | Required when the module is on | Life stages |
| Changed lines (body, movement, senses, needs, protection, natural attacks) | Only lines that differ | Body to Natural attacks |
| Innate abilities | Per E03 | Innate abilities |
| Balance review reference | GM or game record | Limitations and balance |

Changing species rechecks everything that depends on it by the existing dependency-aware revision rule ([Character Creation, 7.1.15](../Rules%20and%20Mechanics/Character%20Creation.md)). The character sheet records the result; it never calculates or grants. Existing records hold the state (Health, stamina, stress, condition); this profile adds no tracker.

## Checks

- [ ] Attribute changes sum to zero; every limit is inside 15 (plus any protected award) to 80 and the ceiling is not above 100.
- [ ] No line restates a rule or copies a formula; each changed line names the rule it changes.
- [ ] Protection (natural armor, with every other source) stays inside the cap of 3; no fifth harm profile.
- [ ] Natural attacks are attacks, never extra actions; innate abilities are E03 records, each stated once.
- [ ] No game value is entered without an owner approval reference. Calibration and human playtesting remain outstanding (section 1).
- [ ] The lore record holds no number and the profile holds no lore.
