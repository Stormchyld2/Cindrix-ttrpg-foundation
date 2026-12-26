# Rules Reference A-03: Attributes

```
Aid: Rules Reference A-03 Attributes | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-003 Attributes (U02; F07.2) — see each entry
Modules required: none (core). Species adjustments: Species and Physiology (see A-07 and the species rule)
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Attributes](../../../Rules%20and%20Mechanics/Attributes.md). Creation procedure: [A-07 Character Creation](A-07-Character-Creation.md). The rule is the authority.

## 1. The seven attributes
**Source:** [CAN-003#u02--full-recovered-owner-approved-design-provisions](../../../Rules%20and%20Mechanics/Attributes.md#u02--full-recovered-owner-approved-design-provisions) (U02-01).
| Attribute | Abbr. | Governs |
|---|---|---|
| Strength | STR | Physical strength and force |
| Constitution | CON | Physical endurance and health |
| Dexterity | DEX | Coordination, agility and precision |
| Intelligence | INT | Reasoning, knowledge and learning |
| Perception | PER | Awareness and sensory interpretation |
| Willpower | WIL | Mental endurance and determination |
| Presence | PRE | Personal influence and social presence |
Luck is **not** an eighth attribute; it is a probability procedure (the GM chance roll, [A-02 §8](A-02-Resolution.md)).

## 2. Base, Modifier and Effective
**Source:** [CAN-003#reading-the-sheet--owner-ruling-2026-12-12](../../../Rules%20and%20Mechanics/Attributes.md#reading-the-sheet--owner-ruling-2026-12-12); [CAN-003#5-attribute-recording](../../../Rules%20and%20Mechanics/Attributes.md#5-attribute-recording). Record two fields per attribute in every campaign profile.
- **Base** is the permanent value, including any legal creation trade and earned advancement. Temporary effects never change Base.
- **Modifier** is the net temporary numerical adjustment explicitly authorized for that attribute. Apply the governing stacking restrictions before totaling; count each effect once; write 0 when none apply. Keep sources and durations with the relevant conditions.
- **Effective Attribute = Base + Modifier**, calculated when needed. No third record or ability-score conversion. Base 65 with +3 is 68; with −3, 62. When an adjustment ends, remove it and refresh dependent values. Never add an adjustment already included in Base.
- Use the **effective** score for raw attribute checks and derived statistics, including carry capacity. Apply a check's difficulty separately, once.
- At a monthly advancement checkpoint compare the D100 with **Base**, without the temporary Modifier. A qualifying success increases Base by 1 up to the natural ceiling of 100. Recalculate the skill base and affected derived values with still-active effects. Keep current pools within changed maxima without refilling them ([A-08 Advancement](A-08-Advancement-and-Training.md)).
- Use **Base** for creation limits and the underlying general skill base (65 gives floor(65/2) = 32). The alternative-attribute rule compares half the effective alternative with half the underlying default, rounding each down. Situational skill penalties, difficulty, assistance, competency bonuses and the initiative modifier stay in their own procedures. Only an explicit rule can change an attribute (a −10 skill penalty leaves Base 65 and Modifier +3 unchanged). Clamp the final D100 target as usual. Recalculating a maximum never refills a pool.
- Worked dependency check: DEX 65 with +3 and PER 52 with 0: Initiative = floor((68 + 52)/2) = 60, so IM is +1. When +3 expires, Initiative returns to 58 and IM to 0. Keep the same encounter die (F11).

## 3. Standard numeric values
**Source:** [CAN-003#1-existing-attribute-mechanics](../../../Rules%20and%20Mechanics/Attributes.md#1-existing-attribute-mechanics); [CAN-003#owner-approved-universal-application--u02-2026-12-20](../../../Rules%20and%20Mechanics/Attributes.md#owner-approved-universal-application--u02-2026-12-20). Foundation defaults; individual games explicitly define any exceptions.
| Mechanic | Value |
|---|---|
| Number of attributes | 7 |
| Initial allocation per attribute | 30 (combined 210) |
| Additional discretionary points | 135 |
| Primary background award | 5 (permanent Base points; protected; applied once) |
| Final starting total | 350 (345 before the single primary award) |
| Standard creation minimum | 15, plus protected primary award where applicable |
| Standard creation maximum | 80 |
| Natural advancement ceiling | 100 |
| Maximum reclamation | 15 per initial attribute |
| Standard array | 65, 60, 55, 50, 45, 40, 30 |
| Random generation | three 2D20 + 30 complementary pairs, plus 45 |
| Base skill calculation | floor(Base ÷ 2) of the governing attribute |
The primary award may come from a game-defined creation pathway rather than an occupation; never duplicate it. Species life stages and physiological exceptions require explicit game profiles. Species attribute changes (sum zero, applied after the primary award and before any age trade), tighter creation limits and the lowered ceiling are in [Species and Physiology](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md) (E01); ceilings above 100 and size scaling belong to creature records (E10).

## 4. Derived statistics
**Source:** [CAN-003#2-derived-statistics](../../../Rules%20and%20Mechanics/Attributes.md#2-derived-statistics); [CAN-003#u02--recovered-detailed-provisions](../../../Rules%20and%20Mechanics/Attributes.md#u02--recovered-detailed-provisions). Use effective attributes. Existing rounding rules stand; the formulas below are the floor forms stated in the rule.
| Statistic | Formula |
|---|---|
| Health | max(1, floor((STR + CON) / 10)) |
| Stamina | floor((CON + WIL) / 2) |
| Resilience | floor((WIL + CON) / 2) |
| Initiative | floor((DEX + PER) / 2) |
| Movement index | floor((STR + DEX + CON) / 3) |
| Recovery index | floor((2 × CON + WIL) / 3) |
| Carry reference | STR × 0.5 kg (equivalently STR × 1.10231 lb, the Game Foundations glossary form used on sheets and in Inventory Rules; not a hard maximum) |
Skill base uses **Base** attribute: floor(Base / 2).

## 5. Generating the seven scores (creation)
**Source:** [CAN-003#f072--attribute-allocation](../../../Rules%20and%20Mechanics/Attributes.md#f072--attribute-allocation) (F07.2); [generate-seven-scores](../../../Rules%20and%20Mechanics/Attributes.md#generate-seven-scores). Establish backgrounds first. Choose **one** method; record the method and the assigned scores. All three give 345 before the primary award. Never combine methods or split values.
| Method | Procedure |
|---|---|
| Point allocation | Start each at 30 (210). Spend 135 points. May reclaim up to 15 per initial score at 1:1, never below 15; spend each reclaimed point elsewhere. Leave room under 80 for the full primary award. |
| Standard Array | Assign 65, 60, 55, 50, 45, 40, 30 to the seven attributes in any order, each entry once. A total of 345 alone does not establish a valid array. |
| Random generation (native creation only) | Roll two D20 and record both dice; add 30 to their sum; subtract that first value from 100 for the paired value; repeat twice with fresh rolls; keep all three pairs and add a seventh value of 45. Assign each entry once, including duplicates. No selective rerolls, redistribution, reclamation or mixing methods. |
Random example: 12 + 16 gives 58 and 42; 7 + 10 gives 47 and 53; 19 + 9 gives 58 and 42; plus 45: 58, 42, 47, 53, 58, 42, 45. Each pair totals 100 so the subtotal is always 345. The first value ranges 32 to 70 and its partner 30 to 68; a pair of 50s is valid. Only point allocation uses discretionary spending and reclamation.

**Apply the primary once.** Add the full primary allocation of five permanent Base points ([Occupational Attribute Development](A-09-Occupations.md)). Secondaries add zero. Never clip or reassign the award. Require **350** and at least **15 plus the award** through **80** for each attribute, both before and after any starting age trade. Injuries grant no points. The natural ceiling after creation remains 100. The array and random assignment are creation records, kept separate from later changes to Base; no career change, retraining or profile transition grants another array.

**Age trade (standard, F07A 2.4).** After allocation and before derived statistics, record the starting age and, if desired, one age trade of up to 5 points: ages 18 to 29 move points from INT/PER/WIL/PRE into STR/CON/DEX; ages 50 and over move them the other way and may take one personal skill to 25; ages 30 to 49 have none. The total stays 350 and every attribute stays between 15 plus its primary award and 80. Rejected: a trade over 5 points, one in the wrong direction for the band, or one that breaks the total or range.

**Validation.** A legal allocation passes; a missing, altered or repeated primary award, a subtotal other than 345, a total other than 350, a violation of the protected minimum, a value below 15 or above 80, or expenditure above the canonical budget fails; a changed prerequisite is flagged. Do not infer a refund schedule or substitute a new generation method.

## 6. Game-specific extensions
**Source:** [CAN-003#4-species-and-supernatural-considerations](../../../Rules%20and%20Mechanics/Attributes.md#4-species-and-supernatural-considerations). Individual games may define species modifiers, exceptional ceilings, size-based carrying adjustments, alternative movement, species aging, and magical, cybernetic or technological adjustments, each through its own owning package; they must define their interaction with these formulas. Temporary transformation effects use the Modifier field only as the owning rule authorizes.
