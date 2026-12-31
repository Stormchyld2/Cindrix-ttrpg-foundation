# Core Sheet · Page 1 of 5 · Primary Character Sheet

```
Aid: Core Sheet Page 1 · Primary Character Sheet | Kind: worksheet (printable form)
Audience: Player
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-004 Character Creation (F07.1 7.1.12, F07.7, canonical reconciliation); CAN-003 Attributes (Reading the sheet; reference formulas); CAN-014 Injuries and Recovery (F13); CAN-022 Psychology (F14); CAN-026 Survival (F20, B05); CAN-024 Skills; CAN-027 Time and Actions (initiative); CAN-020 Optional Rules (F28A, Custom only)
Modules required: none (Resolve box is optional and Custom only)
Status classes shown: Approved | Provisional ([PROVISIONAL])
This aid is derived. It is not rules authority. Field sources: see the Field Map.
```

Structure authority: [Character Sheets](../Character%20Sheets.md) (approved five-page structure; author decisions 2026-12-13). The sheet records values; the owning rules calculate them. Write in pencil. **Base** is the permanent score; **Modifier** is only the net authorized temporary change to that attribute (0 if none). Situational check penalties never go in these boxes.

Character name ____________________ Player ____________________ Campaign / profile ____________________ Page ☐1 ☐2 ☐3 ☐4 ☐5 sheet pages in use

## A. Identification

| Field | Entry | Source rule |
|---|---|---|
| Character name | | [Character Creation 7.1.16](../../Rules%20and%20Mechanics/Character%20Creation.md#7116-character-finalization) |
| Player | | same |
| Campaign and profile; origin profile if different | | [7.1.3](../../Rules%20and%20Mechanics/Character%20Creation.md#713-campaign-configuration) |
| Primary occupation and O-ID (custom primary: GM reference ID) | | [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md) |
| Career ID, if the game uses one | | [Occupations](../../Rules%20and%20Mechanics/Occupations.md) |
| Starting age ____ Current age ____ | | [F07A 2](../../Rules%20and%20Mechanics/Character%20Creation.md#2-age) |
| Species / ancestry (only if the species module is on) | see Module Sheet: Species Profile | [Species and Physiology 15.2](../../Rules%20and%20Mechanics/Species%20and%20Physiology.md) |

## B. Attributes (permanent Base; temporary Modifier)

Effective = Base + Modifier, calculated when needed (e.g. 65 and +3 gives 68). Permanent advancement changes Base; temporary effects change Modifier. When a Modifier ends, remove it and refresh every derived value below. Source: [Attributes, Reading the sheet](../../Rules%20and%20Mechanics/Attributes.md#reading-the-sheet--owner-ruling-2026-12-12).

| Attribute | **Base** (permanent, includes earned advancement) | Modifier (signed; 0 if none) | Source and expiry of the Modifier (also under Conditions) | Skill base ½ Base, rounded down |
|---|---|---|---|---|
| STR Strength | | | | |
| CON Constitution | | | | |
| DEX Dexterity | | | | |
| INT Intelligence | | | | |
| PER Perception | | | | |
| WIL Willpower | | | | |
| PRE Presence | | | | |

Natural ceiling 100 after creation. Creation limit 15 plus the primary award through 80; total at creation 350. The generation method, ledger and age trade are recorded on the [Character Creation Worksheet](../Character%20Creation%20Worksheet.md) section 2, not here.

## C. Derived statistics (calculated from **effective** attributes; never assigned by hand)

Recalculate whenever an attribute Base or Modifier changes. A change to a maximum clamps the current value down and never refills a pool. Source: [Character Creation canonical reconciliation](../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references), [Attributes](../../Rules%20and%20Mechanics/Attributes.md#reference-formulas-and-generation), [F07.7](../../Rules%20and%20Mechanics/Character%20Creation.md#f077--derived-statistics).

| Derived value | Formula printed on the sheet | Working (write the inputs) | Result | Current / used |
|---|---|---|---|---|
| Health maximum (HP) | max(1, floor((STR + CON) ÷ 10)) | | | See D (HP now) |
| Stamina maximum | floor((CON + WIL) ÷ 2) | | | See D (Stamina now) |
| Resilience (P) | floor((WIL + CON) ÷ 2); distinct from stamina; not spendable | | | — |
| Initiative | floor((DEX + PER) ÷ 2) | | | — |
| Initiative modifier IM | floor((Initiative − 50) ÷ 10) | | | Encounter die (see F) |
| Movement index | floor((STR + DEX + CON) ÷ 3) | | | — |
| Recovery index | floor((2 × CON + WIL) ÷ 3) | | | — |
| Base carrying reference | STR × 1.10231 lb, rounded down to the ounce (= STR × 0.5 kg); page 3 holds capacity and load | | ___ lb ___ oz | — |

## D. Health, stamina, stress and conditions

Keep maximum HP, maximum Stamina, Resilience P and IM in C only; this section references those derived fields. Record initiative die and resulting encounter score, not a copied IM.

**Health (HP).** Whole number 0 to maximum.  HP ☐ boxes or number: ______ (current; maximum in C)

**Zero HP and deterioration** ([Injuries and Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#zero-hp-and-deterioration)). Mark one box at the end of each *subsequent* round while unstable (not the round HP reaches zero). Three boxes by default; four under Forgiving, two under Unforgiving: cross out the boxes the campaign does not use. Boxes: ☐ ☐ ☐ ☐   Campaign limit ____   ☐ Stable (incapacitated)  ☐ Unstable   Consciousness: ☐ Conscious ☐ Unconscious (recorded separately)

**Stamina.** Current ______ (maximum in C). Zero stamina blocks strenuous actions; it causes no automatic HP loss.

**Stress** ([Psychology](../../Rules%20and%20Mechanics/Psychology.md#pressure-and-resilience)). Whole number 0 to 100, starting 0 unless agreed history. Thresholds are calculated once from Resilience P and recalculated only if P changes:

| Strained begins | Pressured begins | Overwhelmed begins |
|---|---|---|
| max(1, ceil(P ÷ 2)) = ____ | max(1, P) = ____ | max(1, min(100, P + 25)) = ____ |

Stress now ______ / 100   Band now: ☐ Composed (0) ☐ Strained (−5) ☐ Pressured (−10) ☐ Overwhelmed (−20). Use the highest applicable band only. The band penalty applies only to tasks the pressure materially affects.

**Combined penalty cap.** In Quick Start, Casual and Standard presets, injury, stress-band and condition penalties are cumulative up to a combined −30. Advanced and Simulation have no cap; Custom follows its record ([F12B Penalty cap](../../Rules%20and%20Mechanics/Combat.md#1-conditions)). Cap in this campaign: ☐ −30 ☐ none.

**Injuries and Conditions** (one line per injury or condition; copy the injury ID to any supplementary line; see the [Supplementary Condition Records](Supplementary%20Condition%20Records.md)).

| ID | Source event | Penetrating harm / HP lost | Severity (none, minor, moderate −10, severe −20, critical −30 or infeasible) | Affected tasks | Stability | Minimum eligible rest (minor 1, moderate 3, severe 7, critical 14 days) | Ends when |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

An injury penalty ends only when current HP is at maximum **and** the minimum eligible rest has elapsed. These are provisional pacing values; recovery is not an automatic cure ([F13 Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery)) [PROVISIONAL].

| Condition (name) | Effect (copy from the rule) | Source and start | Ends / expiry |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

Illness: one row above for the active effect, plus the one-line [illness and exposure record](Supplementary%20Condition%20Records.md) in the supplementary pack. Note there whether the once-per-illness treatment reduction is used.

**Deprivation counters** ([Survival](../../Rules%20and%20Mechanics/Survival.md#current-deprivation-reference-2026-11-30-balance-revision); method per campaign preset; thresholds and effects stay in Survival; playtest required **[PROVISIONAL]**). Active method: ☐ whole-day (Quick Start, Casual, Standard) ☐ fractional (Advanced, Simulation). Food shortage ____  Water shortage ____  Fully supplied streak ____  Unrecovered shortage stamina ____  (daily intake detail on the supplementary Survival record).

## E. Skills (30 canonical skills)

Underlying skill = floor(Base of the governing attribute ÷ 2) + occupational points + personal points + advancement. Creation cap 85; advancement cap 99. Occupational points total 100 across primary and secondary shares (30 per skill combined); personal pool 100 (20 per skill; one skill to 25 at age 50 or over). Competency bonus is on page 2. Record the current default governing attribute (CF-308); a task-specific alternative under F09 changes the check only, not the recorded attribute or underlying skill. Source: [Skills](../../Rules%20and%20Mechanics/Skills.md#framework), [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md#canonical-reconciliation--controlling-rules-references), [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md#1-general-skill-advancement).

Advancement marks: one mark per skill per meaningful scenario or per 40 qualifying active hours; draw one ☐ per earned mark, fill it when the check is made (a failed check still uses the mark). Unfinished practice hours carry forward: write them in the Hours column.

| Skill | Governs (default) | Base from attribute | Occ. | Pers. | Adv. | **Underlying** | Marks ☐☐☐☐ | Hours carried |
|---|---|---|---|---|---|---|---|---|
| Athletics | STR | | | | | | ☐☐☐☐ | |
| Endurance | CON | | | | | | ☐☐☐☐ | |
| Close Combat | DEX | | | | | | ☐☐☐☐ | |
| Firearms | DEX | | | | | | ☐☐☐☐ | |
| Archery | DEX | | | | | | ☐☐☐☐ | |
| Stealth | DEX | | | | | | ☐☐☐☐ | |
| Vehicle Operation | DEX | | | | | | ☐☐☐☐ | |
| Search | PER | | | | | | ☐☐☐☐ | |
| Surveillance | PER | | | | | | ☐☐☐☐ | |
| Forensics | PER | | | | | | ☐☐☐☐ | |
| Research | INT | | | | | | ☐☐☐☐ | |
| Streetwise | PER | | | | | | ☐☐☐☐ | |
| Electronics | INT | | | | | | ☐☐☐☐ | |
| Mechanics | INT | | | | | | ☐☐☐☐ | |
| Computing | INT | | | | | | ☐☐☐☐ | |
| Science | INT | | | | | | ☐☐☐☐ | |
| Communications | INT | | | | | | ☐☐☐☐ | |
| Medicine | INT | | | | | | ☐☐☐☐ | |
| Crafting | DEX | | | | | | ☐☐☐☐ | |
| Construction | INT | | | | | | ☐☐☐☐ | |
| Agriculture | INT | | | | | | ☐☐☐☐ | |
| Animal Husbandry | PER | | | | | | ☐☐☐☐ | |
| Survival | CON | | | | | | ☐☐☐☐ | |
| Navigation | PER | | | | | | ☐☐☐☐ | |
| Scavenging | PER | | | | | | ☐☐☐☐ | |
| Resource Management | INT | | | | | | ☐☐☐☐ | |
| Persuasion | PRE | | | | | | ☐☐☐☐ | |
| Intimidation | PRE | | | | | | ☐☐☐☐ | |
| Leadership | WIL | | | | | | ☐☐☐☐ | |
| Deception | PRE | | | | | | ☐☐☐☐ | |

A game selects the applicable skills from the library and may add its own ([Skills](../../Rules%20and%20Mechanics/Skills.md#2-general-skill-library)); use the blank rows below for those. Strike out any skill the game does not use.

| Game-added skill | Governs | Base from attribute | Occ. | Pers. | Adv. | **Underlying** | Marks | Hours |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | ☐☐☐☐ | |
| | | | | | | | ☐☐☐☐ | |

## F. Initiative and the action round

Use Initiative and IM already recorded in C; do not copy them here. In an encounter each participant rolls one D20 and adds IM, once per encounter ([Time and Actions 4.1](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#41-initiative-roll-d20)). Keep the original die when an adjustment changes the order.

Encounter die ____ + IM (from C) = turn order value ____. Per six-second round: one main action, one movement allowance, one reaction.

## G. Resolve box (optional; Custom only; off by default) [PROVISIONAL]

Use only when the campaign record elects it ([F28A](../../Rules%20and%20Mechanics/Optional%20Rules.md#f28a--hero-resource-decision-and-the-optional-resolve-module)). Resolve is a whole number 0 to 3; it is not an attribute, a derived statistic or a stress track. Pool values are provisional pending playtest. Resolve now: ☐ ☐ ☐ (mark the number held). Variant in use: ☐ individual ☐ Team Resolve (never both).

## H. Other frequently referenced statistics

| Field | Entry | Source |
|---|---|---|
| Current stress band note, standing conditions | | [Psychology](../../Rules%20and%20Mechanics/Psychology.md) |
| Carry load class (from page 3, Advanced and Simulation only) | | [F17A](../../Rules%20and%20Mechanics/Inventory%20Rules.md#f17a-carry-capacity-weight-classes-and-encumbrance) |
| Luck | No field. Luck is a D20 chance procedure, not an eighth attribute or recorded value | [Attributes](../../Rules%20and%20Mechanics/Attributes.md) |

*Page 1 of 5 · CP2-1 · this sheet records; the rules calculate.*
