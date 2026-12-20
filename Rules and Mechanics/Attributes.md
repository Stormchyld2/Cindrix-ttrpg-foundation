# Attributes

## U02 — Recovered detailed provisions

### Reference formulas and generation

| Statistic | Formula |
|---|---|
| Health | max(1, floor((STR+CON)/10)) |
| Stamina | floor((CON+WIL)/2) |
| Resilience | floor((WIL+CON)/2) |
| Initiative | floor((DEX+PER)/2) |
| Movement | floor((STR+DEX+CON)/3) |
| Recovery | floor((2CON+WIL)/3) |
| Carry | STR × 0.5 kg |

Use effective attributes for derived statistics, Base for learned skill base floor(Base/2). Permanent changes affect Base, temporary changes Modifier, situational penalties separate. Point allocation starts seven scores at 30 (210 total), 135 discretionary plus protected primary award 5 = 350; reclaim up to 15 per initial attribute. Standard array 65/60/55/50/45/40/30 totals345. Random three complementary pairs: roll 2D20+30 and complement to100; seventh45. All methods final350 after one award. Retain creation limits15–80 and protected award rules. Natural advancement ceiling100. Luck D20 chance, not eighth attribute. Human life stages retained as reference; species exceptions require defined profiles.

Recovered from retained approval context; original transcript parity not certified. Existing source and approval classifications retained.


## Owner-approved universal application — U02 (2026-12-20)

Retain STR CON DEX INT PER WIL PRE; Base is permanent, Modifier temporary, Effective their sum. Skill base uses floor(Base/2); direct checks and derived statistics use Effective. Reference creation: 345 before one protected primary creation award of 5, final 350; allocation starts 30 each plus 135, reclaim up to 15 per initial score; array 65/60/55/50/45/40/30; random three complementary pairs (2D20+30 and 100 minus result), plus 45. Creation limits 15 plus protected award to 80; natural advancement ceiling 100. Primary award may come from a game-defined pathway rather than occupation; never duplicate it. Health max(1,floor((STR+CON)/10)); stamina floor((CON+WIL)/2); resilience floor((WIL+CON)/2); initiative floor((DEX+PER)/2); movement floor((STR+DEX+CON)/3); recovery floor((2CON+WIL)/3); carry STR×0.5 kg. Species life stages and physiological exceptions require explicit game profiles. Luck is a chance roll, not an attribute.

This section establishes approved universal application; existing detailed procedures, source records, approval classifications and unresolved findings below are retained. Setting-specific examples are reference configurations, not mandatory universal content. Future module provisions are not executable new mechanics. See [Owner Approval Register](../Development/Phase%201%20Owner%20Approval%20Register.md).


## Reading the sheet — owner ruling, 2026-12-12

In Core, Signal Lost and Dead Zone, record two fields per attribute.

- **Base** is the permanent value, including any legal creation trade and earned advancement. Temporary effects never change Base.
- **Modifier** is the net temporary numerical adjustment explicitly authorized for that attribute. Apply the governing stacking restrictions before totaling it. Count each effect once. Write 0 when none apply. Keep the sources and durations with the relevant conditions.

**Effective Attribute = Base + Modifier.** Calculate it when needed. No third record or ability-score conversion is required; the printed sheet records Base prominently in each attribute box, with a smaller Modifier field in its lower right corner. A Base of 65 with +3 gives 68. With −3 it gives 62. When the adjustment ends, remove it and refresh dependent values. Never add an adjustment already included in Base.

Use the effective score for raw attribute checks and derived statistics, including carry capacity. Apply a check’s difficulty separately and only once. At a monthly advancement checkpoint compare the D100 with Base, without the temporary Modifier. A qualifying success increases Base by 1 up to the existing natural ceiling of 100. Recalculate the skill base and affected derived values with any still-active effects. Keep current pools within changed maxima without refilling them. See [Advancement and Training](Advancement%20and%20Training.md).

Use Base for creation limits and the underlying general skill base (65 gives floor(65/2) = 32). The alternative-attribute rule still compares half the effective alternative with half the underlying default, rounding each down. Situational skill penalties, difficulty, assistance, competency bonuses and the initiative modifier stay in their own procedures. Only an explicit rule can change an attribute. For example, a −10 skill penalty leaves Base 65 and Modifier +3 unchanged. Clamp the final D100 target as usual. Recalculating a maximum never refills a pool.

For a worked dependency check, take DEX 65 with +3 and PER 52 with 0. Initiative is floor((68 + 52)/2) = 60, so IM is +1. When +3 expires, Initiative returns to 58 and IM to 0. Keep the same encounter die (F11).

Allocation authority is preserved below.

Source: [Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md) · blob `468897e7ffd2a70290182a239b0a86c11eff5619`.

## F07.2 — Attribute Allocation

### Generate seven scores

In Core, Signal Lost and Dead Zone, establish backgrounds first. Choose one method for STR, CON, DEX, INT, PER, WIL and PRE. Record the method and the assigned scores. All three give **345 before occupation**.

| Method | Procedure |
|---|---|
| Point allocation | Start each at 30 (210). Spend 135 points. You may reclaim up to 15 per initial score at 1:1, never below 15. Spend each reclaimed point elsewhere. Leave room under 80 for the full primary award. |
| Standard Array | Assign **65, 60, 55, 50, 45, 40, 30** to the seven attributes in any order. Use each entry once. |
| [Random Generation](#random-attribute-generation) | Generate three pairs with 2D20 + 30 and their complements to 100. Add a fixed seventh value of 45. |

Only point allocation uses discretionary spending and reclamation. For the other two methods assign whole entries.

### Standard Array at native creation

After choosing your primary occupation and any permitted secondary backgrounds, assign the seven values in the Standard Array row above. Cross off each value as you use it. Each attribute gets one value. Check the original assignment against the row before applying any additions. A total of 345 alone does not establish a valid array.

Use the array instead of discretionary spending and reclamation. Never combine generation methods or split values. The assignment is a creation record. Keep it separate from later changes to Base. No career change, retraining or era transition grants another array.

### Random Attribute Generation

At native creation only, mark Random Generation as your sole method. After selecting your backgrounds, roll two D20s. Record both dice and add 30 to their sum. Subtract this first value from 100 for the paired value. Repeat twice with fresh rolls. Keep all three pairs and add a seventh value of 45.

| Generation | Dice results | First value | Paired value |
|---|---|---:|---:|
| Pair 1 | 12 + 16 | 58 | 42 |
| Pair 2 | 7 + 10 | 47 | 53 |
| Pair 3 | 19 + 9 | 58 | 42 |
| Seventh value | Fixed | 45 | — |

The example produces **58, 42, 47, 53, 58, 42, 45**. Each pair totals 100, so the subtotal is always 345. The first value ranges from 32 to 70 and its partner from 30 to 68. A pair of 50s is valid.

Assign one entry to each of STR, CON, DEX, INT, PER, WIL and PRE in any order. Use each entry exactly once, including both copies of 58 and both copies of 42 in this example. No selective rerolls, redistribution, reclamation or mixing methods. Record the original assignment separately from the primary award and any subsequent F07A trade.

In the order shown, O-001 adds INT +1, PER +2, WIL +1 and PRE +1 to Base. The total becomes **350**. Secondaries add zero. Apply any permitted starting age trade before calculating derived statistics and skill foundations. Even a 70 with a +3 award and five points received reaches only 78. A 30 donating five still retains 25 plus its protected award.

### Apply the primary once

Add the full [primary allocation](Occupational%20Attribute%20Development.md) of five permanent Base points. Secondaries add zero. Never clip or reassign the award. Require **350** and at least **15 plus the award** through **80** for each attribute, both before and after any starting age trade. Continue with the same derived statistics, skill bases, allocations, competencies and qualifications. No occupation selection minimum applies. Injuries grant no points. The natural ceiling after creation remains 100.

**Point allocation example.** For O-001, reclaim 10 STR and 5 CON. Spend 150 discretionary points (135 + 15) as DEX +20, INT +49, PER +38, WIL +29 and PRE +14. The subtotal is 345. Add INT +1, PER +2, WIL +1 and PRE +1 once. STR 20, CON 25, DEX 50, INT 80, PER 70, WIL 60 and PRE 45 total 350.

**Standard Array check.** The largest possible starting entry is 65 + 3 = 68. Even after receiving five points in a permitted starting age trade it reaches only 73. The smallest entry can donate five and still retain 25 plus its primary award. Check the array before the award and the final limits after the trade. The adjusted Base scores need not match the original array.

**Worked comparison.** Use O-001 in each case. For the array and random example, assign the values above in the order shown to STR, CON, DEX, INT, PER, WIL, PRE. These checks assume no age trade or temporary adjustment. Computing uses INT before skill allocations.

| Method | Final Base scores in order | Health max | Stamina | Resilience | Initiative stat | Movement index | Recovery index | Carry before Athletics | Computing base |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Point example | 20 / 25 / 50 / 80 / 70 / 60 / 45 | 4 | 42 | 42 | 60 | 31 | 36 | 22 lb 0 oz | 40 |
| Standard Array | 65 / 60 / 55 / 51 / 47 / 41 / 31 | 12 | 50 | 50 | 51 | 60 | 53 | 71 lb 10 oz | 25 |
| Random example | 58 / 42 / 47 / 54 / 60 / 43 / 46 | 10 | 42 | 42 | 53 | 49 | 42 | 63 lb 14 oz | 27 |

**Age trade (standard, F07A 2.4).** After allocation and before derived statistics, record the starting age and, if desired, one age trade of up to 5 points: ages 18 to 29 move points from INT/PER/WIL/PRE into STR/CON/DEX; ages 50 and over move them the other way and may take one personal skill to 25; ages 30 to 49 have none. The total stays 350 and every attribute stays between 15 plus its primary award and 80. Validation rejects a trade over 5 points, one in the wrong direction for the band, or one that breaks the total or range.

These generation methods and limits apply in every era. Use the existing era-specific skill and competency budgets. Load the canonical attribute definitions, generation method, starting limits and budget from the applicable ruleset version. Record base values, expenditures and separately authorized adjustments. Reject unknown attributes, invalid values, overspending and unauthorized adjustments. Require any mandatory allocation to be resolved before finalization. An attribute change must revalidate dependent selections and recalculate derived values. Do not infer a refund schedule or substitute a new generation method.

Acceptance: a legal allocation passes; a missing, altered or repeated primary award, a subtotal other than 345, a total other than 350, a violation of the protected minimum, a value below 15 or above 80, or an expenditure above the canonical budget fails; a changed prerequisite is flagged.
