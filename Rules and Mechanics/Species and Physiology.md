# Species and Physiology

**Status of this file.** The E01 package (species, ancestry and physiology) is **implemented and self-verified on 2026-12-24, independently verified by Atlas and formally accepted by the owner on 2026-12-24 (CF-170).** Approval authority: owner decisions E01-D01 to E01-D18 (Option A each) with the four binding clarifications on D08, D09, D10 and D13, recorded as CF-117 to CF-135 and accepted as documentation under CF-141; implementation released by the owner on 2026-12-24 22:54Z after the formal acceptance of E03 Part 1 (CF-167). Full decision text: [E01 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E01-Baseline-Review-and-Owner-Decision-Package.md) section 7.

**What this file is.** One optional module that lets a game define **species** (and, optionally, ancestry) in one short, differences-only profile. It defines **how a profile is written, checked and used**. It does not define any species. It contains **no named species, no setting lore, no attribute modifier, no resistance rating, no movement rate and no ability.** Every number in a profile is written by the game that owns the profile and is approved and calibrated there. The one set of numbers in this file, the arithmetic in section 17, is a **check of the existing rules** and is not a species value.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a species, an amount, an ability, an action exception or a number. Where this file and an older passage differ, the approved decision text governs, and the older passage is archived or labelled.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Classes stay optional. Play stays theater of the mind with no required grid. Bookkeeping stays minimal. Everything works on paper. The module adds **no die, pool, level, grid, condition track or software.**

---

## 1. Scope and ownership (E01-D01)

E01 owns: the **species profile**; **inherited variation** (ancestry); **physiology exceptions** to the existing rules; **ordinary size**; **natural movement and senses**; **natural armor, resistance, immunity and vulnerability** as one shared rule; **natural attacks and unusual limbs**; and **life stages** for other lifespans.

E01 does **not** own: **culture** (learned, never biological); anything a player **buys, chooses or trains** (E02 classes, E03 Part 2 talents and traits); **supernatural or technological powers** (E04 to E09, E14, E15); **creature design** and attribute scaling above 100 (E10); or **changing form** (E08, under RD-016).

| Register entry | Name | How E01 relates |
|---|---|---|
| FEX-02 | Generic playable species framework | Owned in full by E01 |
| FEX-03 | Nonhuman physiology, senses and natural abilities | Owned in full by E01 (abilities are written in the E03 format, section 7) |
| FEX-04 | Creature size and extraordinary attribute scaling | **Shared.** E01 owns size (section 11). E10 owns attribute scaling above 100 |
| FEX-17 | Extraordinary resistance, immunity and vulnerability | **Shared.** E01 owns the one resistance rule (section 9). Other packages apply it and never add a second |

A human-only game writes nothing. A game with many peoples writes one profile each. A game with no humans writes the profiles it needs and keeps the human reference only as the set of default numbers every rule already contains.

## 2. Module status and switching (E01-D02)

The module is **elective, off by default, and available in all six presets.** Switching it on never changes a preset's name and never makes a campaign Custom.

- **Off:** every character uses the current rules. No species line, field, record or reference is imposed on any player. No existing creation example changes.
- **On:** a character may have one species profile (section 4). Quick Start, Casual and Standard carry only the changed lines. Advanced and Simulation carry the same lines in more detail. Outcomes, eligibility and rewards do not change with detail ([F11 section 7](Time%20and%20Actions.md#7-modes)).
- The module is listed in the [module configuration table](Optional%20Rules.md#module-configuration-table) as **E01-SPEC**. The row implies no species exists.
- Elective means the **game** decides. A game may allow one species, several, or leave the choice to each campaign.

## 3. Three terms, kept apart (E01-D03)

| Term | Meaning | Never means |
|---|---|---|
| **Species** | The kind of being. Has exactly one profile | A culture or a nationality |
| **Ancestry** | An optional inherited variation inside a species, written as a small set of changed lines on top of the species profile | A second species, or social standing |
| **Culture** | What a person learned and grew up with. Described in [Culture records](../Worldbuilding/Species%20and%20Cultures/README.md) and never mechanical here | Anything that follows automatically from species or ancestry |

**No ancestry-based automatic behavioral or social penalty exists** (RD-031 section 2). Any character may be raised in any culture. A profile never states a social modifier, a loyalty, a temperament penalty or a skill restriction because of birth.

**Words kept apart (finding F09).** *Trait* keeps its F07A meaning (personality, no modifiers). *Adaptation* keeps its F10 meaning (learning a new profile or setting). *Resistance* keeps its CON exposure-check meaning (F13). This file therefore says **innate ability** for what the owner approved as an "innate trait" (the profile line is headed **Innate abilities**), and **environmental tolerance** for what is sometimes called adaptation to a habitat. A game may call its species "peoples", "lineages", "models" or anything else. Only the rule terms are fixed.

## 4. The species profile (E01-D04)

### 4.1 One principle: write only differences

A profile answers one question per line and points to the rule that already answers it. A line has three states:

- **As reference.** Leave the line out. The existing rule applies unchanged.
- **Changed.** State the change in one line. State the rule it changes.
- **Not applicable.** The being has no such need or part (sections 8 and 9).

A profile **never restates a rule.** It does not copy formulas. A profile is chosen **at creation** and **changes only through an approved module** such as transformation (E08). It serves player characters and fully recorded NPCs alike. A quick-build NPC ([NPCs, GM-05A](../Game%20Master/NPCs.md)) notes only what matters in the scene.

### 4.2 The lines

| Line | What it states | Rule it connects to | Section |
|---|---|---|---|
| Identity | Name, ID, game, version, link to the lore record ([Species template](../Templates/SPECIES.md)) | Individual Rule header | 4.3 |
| Attributes | Attribute changes (sum zero) and creation limits | [Attributes](Attributes.md); F07.2 | 5 |
| Life stages | Which ages match which starting-age band; when a member is an adult | [F07A 2.4](Character%20Creation.md) | 14 |
| Body | Size word; hands or equivalent; equipment fit; speech | [NPCs GM-05A](../Game%20Master/NPCs.md); [Inventory Rules](Inventory%20Rules.md); F07B | 10, 11 |
| Movement | Extra modes and their conditions; approved exceptions per mode | [Time and Actions](Time%20and%20Actions.md) | 12 |
| Senses | Which sight or hearing rules change | [Combat, conditions](Combat.md) | 12 |
| Needs | Food, water, air, rest, temperature, habitat: normal, modified or not applicable | [Survival](Survival.md); [Injuries and Recovery](Injuries%20and%20Recovery.md); [Psychology](Psychology.md) | 8 |
| Health | What recovery and care mean; disease and poison susceptibility | [Injuries and Recovery](Injuries%20and%20Recovery.md); [Disease](Disease.md) | 8 |
| Protection | Natural armor, vulnerability, immunity | [Combat section 5](Combat.md) | 9 |
| Natural attacks | Natural attack and its harm profile | [Combat](Combat.md) | 10 |
| Innate abilities | Which abilities every member has, each an E03 record | [Abilities and Talents](Abilities%20and%20Talents.md) | 7 |
| Limitations and balance | Drawbacks; the whole-package review result | RD-012; [Abilities and Talents section 13](Abilities%20and%20Talents.md#13-balance-review-e03-d14-rd-012) | 7 |

### 4.3 Identity and records

The profile is an **Individual Rule** record under the [Individual Rule template](../Templates/INDIVIDUAL-RULE.md): ID, owner, approval classification, version and the owner approval reference. A game assigns the ID by the F27 namespaced convention. The Foundation supplies none. The lore record (a [Species template](../Templates/SPECIES.md), CF-017) stays **lore only**: it carries description, history and appearance, and no number. The mechanical profile and the lore record cross-refer and never duplicate each other.

## 5. Attributes (E01-D05, E01-D06)

### 5.1 Changes sum to zero

A profile may **move points between attributes.** The changes **add up to zero**, so the creation total stays **350**. A profile may also have no change at all. The Foundation supplies no amount.

**When it is applied.** Once, to Base, in this order:

1. Generate and assign the seven scores by one of the three approved methods (345).
2. Add the primary creation award (350).
3. **Apply the species attribute change** (still 350).
4. Apply any permitted **age trade** (still 350).
5. Calculate derived statistics, skill bases and the rest.

**Limits are checked after step 3 and again after step 4.** Every final score must stay inside the creation limits (15 plus any protected award, to 80) **and** inside the profile's own creation limits (section 5.2). If a change would break a limit, **the player rearranges the assignment** (step 1) and applies the change again. **Nothing is cut off, trimmed, clipped or lost**, and no attribute is silently changed. Validation **rejects** a species change that does not sum to zero, one that breaks a limit, and one applied twice.

**What it does.** Ten points in one attribute move the skill base by 5 (skill base is half the attribute, rounded down). Ten points of STR or CON move Health by 1. Derived statistics follow the effective attributes by their existing formulas. The change is permanent Base, not a Modifier.

**Method note (finding F02).** Zero-sum changes barely affect **Point Allocation**: a player can buy the same final scores either way, because the total and the limits are unchanged. They matter for the **Standard Array** and **random** methods, whose scores are fixed in shape. Tighter limits (5.2) are what make a species distinct under every method. A game that wants no attribute change leaves the line out and still distinguishes species through limits and innate abilities.

**Not allowed.** Bonuses on top of 350; a different total for a species; a change after creation other than through an approved module; a change that gives a species a plain advantage with no cost (the whole-package review, section 7.3, applies).

### 5.2 Tighter limits only

A profile may:

- **raise a minimum** or **lower a maximum** inside the existing creation range of 15 (plus any protected award) to 80; and
- **lower the natural advancement ceiling of 100** for an attribute (for example to 90).

A profile may **not** raise a creation limit above 80, lower a minimum below 15 plus the award, or raise the ceiling above 100 (finding F03: training cannot reach above 100, because an advancement roll must be strictly above Base and Base is capped at 100). **Ceilings above 100 are not available through E01.** U02-06 still allows exceptional ceilings. **FEX-04 assigns extraordinary attribute scaling to E10**, with E15 applying the result. This file neither withdraws nor implements it. The check target limit of 1 to 99 is unchanged.

**Meeting a raised minimum.** The profile states what happens when a method cannot meet it: **choose another method or another species.** Facts to write against (existing rules, not new ones): under the random method each of the three complementary pairs sums to 100, so each pair contains a score of at least 50, and **three scores of at least 50 are always available** (one per pair). A raised minimum of up to 50 on one attribute can therefore always be met. A higher one, or several, may not be, and the profile must say so. The Standard Array and Point Allocation meet any minimum their entries and budget allow.

## 6. No skills, competencies or languages (E01-D07)

A species **grants no skills, competencies, languages, qualifications or class access.** Skills come from the existing 100 plus 100 points. Competencies come from their own budget. Languages and qualifications come from the creation stage that owns them. A species may make something **physically possible**, such as flight or night vision, **without granting training in it.** A missing capability, such as having no speech, is a **Body line** in the profile, not a language penalty and not a skill restriction. Class eligibility stays with E02.

Validation rejects a species grant of any skill, competency or language, and never stacks one with a background grant (U04-13).

## 7. Innate abilities (E01-D08; owner clarification)

### 7.1 One framework

**All innate abilities conform to the E03 shared ability framework** ([Abilities and Talents, Part 1](Abilities%20and%20Talents.md)). **E01 establishes which abilities a species possesses. E03 establishes how those abilities are mechanically expressed.** There is **no separate species ability subsystem.**

An innate ability is an **ability record** in the 25-field format of E03 section 4, with these entries: Category **Species** (a label, E03 section 3); Acquisition **granted at creation by the species profile**; Prerequisites **none beyond the species**. Activation, Action cost, Resource cost, Resolution, Effect, Duration, Maintenance, Termination, Recovery, Restrictions, Interactions and Dependencies follow E03 sections 5 to 12 without exception. The E03 rules for the action economy (no action exception without individual owner approval), costs, sustained-effect capacity, stacking, resistance, counteraction and access apply as written. The [Ability template](../Templates/ABILITY.md) is the form.

### 7.2 Profile line or ability record: state it once

| If the body feature | Write it as |
|---|---|
| Is a structural fact that the existing rules already express (an extra movement mode, a sense that ignores dim light, natural armor, a natural attack, a need that is not applicable) | A **profile line** (sections 8 to 12). It is not also an ability record |
| Is something the being **does** that no existing rule expresses, or that needs a trigger, cost, duration or resistance | An **ability record** under E03 |
| Is supernatural, psychic or technological | A record **named** here; its rules come from E04 to E09, E14 and E15. E01 defines no power |

A feature is **never written twice** (no duplicate record for a profile line, and no profile line for a record). **Regeneration**, extra healing and shortened rest need calibrated numbers the Foundation does not have: they are ability records, each needing the E03 individual balance review and owner approval, and the Foundation supplies none.

### 7.3 Balance: the whole package, with no point price

Innate abilities have **no point price.** The game's owner approves the **whole profile** by reviewing it against the human reference with RD-012's questions: **usefulness, limits, risks and counterplay**, including **passive** benefits and **noncombat** value. A "not applicable" need, a movement mode, a sense, a protection rating and an ability all count in the same review. Record the result in the profile (Limitations and balance line) and in the owner approval reference. Calibration and playtesting remain outstanding.

**Boundary.** A trait every member has **at creation** belongs to E01. Anything a player **buys, chooses or trains** belongs to E03 Part 2 and E02.

## 8. Physiological needs (E01-D09; owner clarification)

### 8.1 Three classes for every need

For each need a profile states one class. **Normal** is the default and is not written. **Modified** and **Not applicable** are written.

| Class | Meaning | What the profile states |
|---|---|---|
| **Normal** | The existing rule applies to this being as it does to the human reference | Nothing (leave the line out) |
| **Modified** | The being has the need, met in a different way or amount | The substance, amount or alternative, in the terms of the existing rule |
| **Not applicable** | The being has no such need, so the existing shortage, exposure or rest rule does not arise for it | The word "not applicable", with the one rule it removes |

**Game-defined alternatives are permitted** where appropriate: for a living being a different food, water or air; for a constructed or artificial being **maintenance, recharging, fuel or inactivity** in place of food, water, air or sleep. **No biological requirement is imposed on a nonbiological being.** A game defines its own alternative in the terms of the existing rule it replaces and **adds no second health or survival system.**

### 8.2 The needs, and what each class does

Thresholds, rates and formulas **stay the same.** A profile changes the **declared amount or substance**, never a formula.

| Need | Existing rule | Modified | Not applicable |
|---|---|---|---|
| Food and water | [Survival, food, water and supply](Survival.md): one food ration and one water ration per person-day; days of supply by aggregate daily demand | State a different daily amount or substance (or an alternative such as fuel or recharging). The shortage rules run on the **declared amount** | No shortage is counted for that need |
| Breathing | [Survival](Survival.md); suffocation and drowning exposures | Name what the being can breathe | Suffocation and drowning exposures do not arise where the being can breathe or needs no air. A hazard that harms in another way (heat, a toxin) is unaffected |
| Rest | [Injuries and Recovery, stamina](Injuries%20and%20Recovery.md#stamina-and-fatigue); [Psychology](Psychology.md): eligible quiet hour, adequate eight-hour sleep | Name another form of eight-hour rest (inactivity, a maintenance cycle, a recharge). That period uses **the existing adequate-sleep amounts** and never also the hourly amounts for the same hours (section 8.3). Quiet hours stay available | The being has no sleep requirement. Eligible quiet hours at the existing hourly amounts remain available (section 8.3) |
| Temperature | [Travel and Environment](Travel%20and%20Environment.md); [Survival](Survival.md) | Name the conditions the being tolerates | No exposure check for those conditions |
| Habitat | [Survival](Survival.md) | Name the compatible environments | The being is compatible everywhere the rules otherwise allow |
| Disease and poison | [Disease](Disease.md) catalogue field **Susceptibility** | Name what can and cannot affect the being, using the Susceptibility field | The being cannot be affected by the named exposure (an immunity, which section 9.4 governs) |
| Healing and care | [Injuries and Recovery, recovery](Injuries%20and%20Recovery.md#recovery) | Name what rest and care mean for the being and which **existing skill** gives care (a synthetic being may use a repair skill) | n/a. Care always means something. State it |
| Supernatural sustenance | [Survival](Survival.md) | An explicit requirement the owning module defines | n/a |

### 8.3 No unintended recovery advantage (finding F05; IJ-01 as clarified by the owner)

**The existing discrepancy, stated once.** Under the existing rules the same eight eligible hours recover differently depending on which procedure applies: **eight eligible quiet hours remove 40 stress** (5 per hour, [Psychology](Psychology.md)), while **adequate eight-hour sleep removes 20 stress** *instead of* the hourly amounts for those same hours, and restores remaining stamina instead of the hourly stamina amount ([Injuries and Recovery](Injuries%20and%20Recovery.md#stamina-and-fatigue)). This file **does not change either amount, does not make one procedure replace the other and does not resolve the difference by adding or removing recovery.** The difference is an existing property of the human rules and belongs to the calibration of F14 (open item 3). What this section fixes is that **a species never gets both for the same hours.**

**An equivalent eight-hour recovery period uses the adequate-sleep amounts.** A being whose profile names another form of eight-hour rest (a maintenance cycle, a recharge, inactivity; section 8.1) resolves **that period** with the **existing adequate-sleep amounts**: remaining stamina restored and 20 stress removed, under the same eligibility as sleep. It **does not accumulate the hourly amounts for that same period.** No biological sleep requirement is imposed on a nonbiological being: the period is a game-defined alternative, and a profile may declare rest not applicable.

**Ordinary quiet-hour recovery remains available.** Any being, including one with no sleep requirement and one with an equivalent period, can use **eligible quiet hours at the existing hourly amounts** under the existing eligibility (safe, no ongoing acute threat), exactly as a human who stays awake does. Each hour is resolved by **one** procedure only: the period amounts or the hourly amounts, never both for the same hours. A being with rest not applicable and no named period recovers by quiet hours only.

**Approved abilities are not prohibited.** Regeneration, shortened rest and accelerated recovery remain possible **only as expressly owner-approved ability records under E03** (section 7). The Foundation supplies none and no number for them. The prohibition here concerns **unintended physiological recovery advantages that a profile line would otherwise create by omission**, not approved abilities. No new number, track, pool or record is introduced.

**The test, applied to every profile.** For the same eight hours under the same conditions, the stamina and stress a being recovers equal what **one existing procedure** gives the human reference (the sleep amounts or the hourly amounts), and the interval is never resolved twice. Faster healing, a shorter period or any change to a recovery amount is an ability under section 7 and needs its own approval.

**Worked comparison (arithmetic of existing amounts only; the starting values are arbitrary).** One safe, eligible eight-hour interval. Starting stress 60. Stamina maximum 50 (hourly amount max(1, floor(50 / 4)) = 12), starting stamina 10.

| Case | Procedure used for the eight hours | Stress after | Stamina after |
|---|---|---|---|
| A. Human sleeps | Adequate sleep: 20 stress, remaining stamina | 40 | 50 |
| B. Human stays awake in eight quiet hours | Hourly: 8 × 5 = 40 stress; stamina hourly, capped | 20 | 50 |
| C. A being with an equivalent recovery period (recharge) uses it | The same sleep amounts as A | 40 | 50 |
| D. A being with rest not applicable, no period, takes eight quiet hours | The same hourly amounts as B | 20 | 50 |
| E. **Rejected:** the period amounts and the hourly amounts for the same hours | 20 + 40 = 60 stress removed | would be 0 | 50 |

C equals A and D equals B, so no case exceeds what the human reference gets from one existing procedure. Case E is the duplicate award this section forbids. Whether a human should prefer B to A is an existing calibration question, not changed here.

**"Not applicable" is a real advantage** and is weighed under section 7.3.

## 9. Natural armor, resistance, immunity and vulnerability (E01-D10; owner clarification)

**One rule. One authoritative resistance procedure.** The protection cap of **3** is retained.

### 9.1 Natural protection is armor

Natural protection is a **rating from 0 to 3 for a named kind of harm.** It counts **inside the cap of 3 together with every other protection** (worn armor, magical barriers, technological shields, an ability's protection), applies **once per hit**, and counts **only against the kind of harm it names** ([Combat section 5](Combat.md) and the armor rule). "Resistant to fire" therefore means natural armor that covers fire. **Total protection never exceeds 3 from any mix** (finding F04: a separate "one step lower" resistance would let armor 3 block 4, so it is not used).

A profile names the harm **in plain words**, as armor entries do now. The Combat section 6 harm-type names are still **Proposed** and are not approved here. Natural protection does not reduce falls or collisions unless the profile says so, as for worn armor.

### 9.2 Vulnerability

A **vulnerability** raises the **harm profile one step** for a named kind of harm, up to **Extreme** (Low, Moderate, High, Extreme add +0, +1, +2, +3). One step equals what the existing profile steps equal; collisions already use one-step changes. The step is applied once and is never combined with another vulnerability to the same harm.

### 9.3 Resistance checks are separate

A resistance **check** (CON for exposure; WIL for pressure; an opposed or passive step under Resolution) decides **whether an effect affects the target**. The cap of 3 applies **only to harm protection** and is **not** applied to resistance checks ([Abilities and Talents section 10.1](Abilities%20and%20Talents.md)). This file adds **no resistance procedure.** A being never receives a second protection or resistance system.

### 9.4 Immunity

**Immunity** is allowed in two cases only:

1. **The exposure cannot affect the being.** For example a being that does not breathe is not harmed by a lack of air (section 8.2).
2. **Exceptional immunity** is permitted **through a specifically approved module or profile where justified**, with the owner's approval recorded in that profile or module. It names the exact harm or exposure it covers.

**Not authorized:** unrestricted stacking, additional numerical values, or a duplicate resistance system. Immunity never grants immunity to a different kind of harm, and does not cure an existing injury or disease (RD-016 item 8).

### 9.5 Sources and boundaries

FEX-17 covers extraordinary resistance too, so **supernatural, technological and creature sources use this same rule.** Shields, barriers and any wider harm-type list remain with **E04, E14 and E16**, under the same cap unless the owner decides otherwise. Quick-build creatures keep "no automatic armor" ([NPCs GM-05A](../Game%20Master/NPCs.md)).

## 10. Natural attacks and unusual limbs (E01-D11)

- A **natural attack** uses **Close Combat** and an **existing harm profile.** The default is **Low**, as for unarmed attacks. A profile may state **Moderate.** Anything higher needs a specific **balance review** and owner approval.
- A natural attack is **an attack, not an extra action**: it uses the action it replaces. **Extra limbs, extra attacks, movement modes and innate abilities never give an extra action** ([Time and Actions](Time%20and%20Actions.md), U07-16; E03 section 6).
- The profile states whether the being has **hands or an equivalent grip.** A being without one cannot use hand-held gear **unless adapted**, and cannot keep a hold ([Combat, grappling](Combat.md)) without an equivalent grip.
- A natural attack never reduces the harm of the armor rule and never duplicates a weapon class. Armor still counts only against the kind of harm it protects against.

## 11. Size (E01-D12)

**Size is a descriptive word with no automatic modifier.** The profile uses a word such as small, medium or large, or the game's own. Health, carrying and movement **already follow attributes**, so size adds nothing to them, which avoids counting it twice. A profile may add a **carrying adjustment** ([Inventory Rules, carrying capacity](Inventory%20Rules.md)) **only if STR does not already account for it.** The approved quick-build wording stands: **no weapon or extra harm by size alone** ([NPCs GM-05A](../Game%20Master/NPCs.md)).

Size **does decide whether equipment, vehicles and spaces fit** (the profile's equipment-fit entry). The existing item rules ([Inventory Rules](Inventory%20Rules.md)) apply with the fit stated, with no automatic resizing or free replacement.

**Durability.** Health is max(1, floor((STR + CON) / 10)). The approved small, medium and large quick builds give **5, 10 and 14.** Creation limits allow a Health of 16 and scores of 100 allow 20. **E01 leaves that formula alone.** A being that needs more belongs to **E10**, which must decide whether creature attributes may exceed 100. Combat between greatly different sizes belongs to E10 and E12. **No grid or measured reach is introduced.**

## 12. Natural movement and special senses (E01-D13; owner clarification)

### 12.1 Movement

**Existing movement allowances serve as defaults.** The existing walking calculation stays: M = floor((STR + DEX + CON) / 3) and walking allowance = max(1, floor(M / 5)) metres per round ([Time and Actions](Time%20and%20Actions.md)).

A profile may declare a natural **movement mode** (flight, swimming, climbing, burrowing or another named mode) and **may establish an approved exception for each mode.** **Walking, swimming and flying are not assumed to have identical movement rates.** Each mode is declared separately with: its **conditions** (space, load, free limbs, medium); its **allowance**, either "as the existing calculation" or the **approved exception**, which is a number only if the game's owner has approved it for that profile; and what happens when the condition fails. **No separate movement engine is introduced.** A mode adds **no action.** Someone who loses a mode (a flier who cannot fly) falls under the existing rule for that situation. Aerial combat belongs to E12. Flying mounts belong to E11.

**Journeys.** Foot travel uses the existing journey speeds ([Travel and Environment](Travel%20and%20Environment.md)) for everyone. A fast species is quick in a fight and ordinary on the road unless its profile **states a calibrated journey rate** (finding F08). **This file supplies none.**

Flight and similar modes change how scenes work even at a walking allowance, so the whole-package review (section 7.3) considers them.

### 12.2 Senses

A profile **names the condition it changes.** It may ignore dim light, treat dark as dim, or ignore both ([Combat, conditions](Combat.md): dim light −10, dark −20 on sight tasks). A sense that works in another way (by sound, heat or contact) names the tasks it supports. A **lost sense** uses the existing **blinded** and **deafened** conditions. A profile adds **no new sense table and no new modifier**: it points to an existing condition or lists the exception for the owner to approve.

## 13. Mixed ancestry (E01-D14)

**Mixed ancestry is optional and off unless the game elects it.** When elected: the player chooses **one parent species' profile** and describes the rest in words. **A game may instead write a separate mixed profile**, reviewed like any other under section 7.3. **Benefits from two profiles are never added together**, and a character never has two profiles. Nothing in the module requires mixed ancestry, and a game with no mixed ancestry says so by omission.

## 14. Life stages and age (E01-D15, E01-D16)

### 14.1 Mapping other lifespans (D15)

Human starting ages stay the **reference** ([Character Creation, F07A 2.4](Character%20Creation.md)):

| Starting-age band | Age trade (up to 5 points) | Experience tweak |
|---|---|---|
| Youthful | Move up to 5 points from INT/PER/WIL/PRE into STR/CON/DEX | None |
| Baseline | None | None |
| Experienced | Move up to 5 points from STR/CON/DEX into INT/PER/WIL/PRE | One personal-pool skill may take up to 25 points |
| Elder | As Experienced | As Experienced |

Each profile **matches its own ages to the four bands**: it states the age (in the game's own units) at which a member is an **adult**, and the age range for each band. **The trade, the 25-point skill exception and the 350 total stay as approved.** A species may use **fewer than four bands.** A species with **no match uses the middle (Baseline) band, which has no trade.** Player characters remain **adults of their species.** A 200-year-old in a long-lived species may be Youthful. Human ages are **not scaled** by a lifespan multiplier. Life-stage traits (a bonus or penalty for a stage) are **not included**; a game that wants them writes them as innate abilities under section 7.

The profile's creation limits and the age trade are both checked (section 5.1).

### 14.2 Aging during play, and beings that never age (D16)

**No new effect.** The ten-year **aging review** (F07A 2.3) stays **Proposed** and unused; this file does not approve, adapt or extend it. A being that **does not age** uses the Baseline band and **never needs a review.** Unusual or magical aging belongs to the package that causes it (E08, E09, E14, E15). A long lifespan gives **no extra skill, competency or money at creation.** The aging review is decided separately under RD-031 section 7.

## 15. Recording at creation (E01-D17)

### 15.1 One added step

When the module is on, **choose the species after the concept and before the culture and background** (stage 3 of the 18-stage outline, "Species"). The detailed fourteen-stage procedure (F07.1) gains **no new stage number**: the species choice is a **dependency of stage 04** (attributes), and the species attribute change is applied inside it in the order of section 5.1. **Changing species rechecks everything that depends on it** (attributes, limits, derived statistics, age band, needs, protection, abilities, equipment fit, validation), by the existing dependency-aware revision rule ([Character Creation, 7.1.15](Character%20Creation.md)).

### 15.2 Fields the module owns

Per the [Universal Character Sheet Architecture](../Characters/Universal%20Character%20Sheet%20Architecture.md) section 2B. **Only fields the profile actually changes are written.** With the module off, **no species field is compulsory.**

| Field | Required? | Set at | Changes in play? | Visible to |
|---|---|---|---|---|
| Species (name and profile ID) | Required when the module is on | Creation | Only through an approved module (transformation) | Player and GM |
| Ancestry | Optional | Creation | No | Player and GM |
| Attribute change applied (list) | Required if the profile has one | Creation | No (recorded once as part of Base) | Player and GM |
| Profile creation limits | Required if the profile has them | Creation | No | Player and GM |
| Life-stage band and starting age | Required when the module is on | Creation | No | Player and GM |
| Changed lines: body, movement, senses, needs, protection, natural attacks | Only lines that differ from the reference | Creation | Only through an approved module | Player and GM |
| Innate abilities | Per E03 (records, or table references) | Creation | Per each record | Player; a record's GM-only elements stay GM-only |
| Balance review reference | GM or game record | Creation | No | GM |

**Routine activity requires no record** merely because the module is on. **Existing records hold the state** (Health, stamina, stress, condition): the module adds no tracker. The sheet **records the result; it never calculates or grants.** The five-page sheet gets **no new page**: changed lines go in the existing spaces and notes. The [Character Creation Worksheet](../Characters/Character%20Creation%20Worksheet.md) carries **one optional species block** (section 2A). The printable [Species Mechanical Profile](../Templates/SPECIES-MECHANICAL-PROFILE.md) template now exists (Phase 4, Closing Package 2).

**Minimal-field test.** A character record is complete when each changed line states the rule it changes and nothing else.

## 16. Dependencies and boundaries

| Package | What E01 provides | What E01 must not do |
|---|---|---|
| E02 Classes | The rule that species give no skills or class access | Set class eligibility |
| E03 Talents, traits | The line between innate and chosen abilities | Create a trait list, prices or drawbacks for points |
| E04 to E07 Magic, divine, psychic | A place to name a supernatural ability | Define powers, costs or resources |
| E08 Transformation | A profile that a form can temporarily replace | Define changing form (RD-016 governs) |
| E09 Alchemy, curses | Susceptibility entries | Define curses, corruption or magical aging |
| E10 Creatures | The shared body, protection and attack lines | Build creatures, swarms or attributes above 100 |
| E11, E12 Mounts, special combat | Movement modes and size words | Define mount profiles, aerial or mounted combat |
| E14, E15 Technology, augmentation | A reference body to modify | Define implants or upgrades |
| E16 Equipment | An equipment-fit line | Price or balance adapted gear |
| E17 Encounters | Nothing beyond the profile | Rate threats |

E13 and E18 have no direct dependency. **Not authorized or implemented here:** any named species, setting lore, numeric modifier, resistance rating, movement rate, sense table, regeneration or healing rate, ceiling above 100, aging review, Phase 4 template, or any other E package.

---

## 17. Checks of the existing rules (arithmetic only; not species values)

**The change used below (+5 STR, −5 PRE) is an arbitrary figure that demonstrates the order of steps. It is not a proposed species and approves no amount.**

| Step | STR | CON | DEX | INT | PER | WIL | PRE | Total | Health | Stamina | Movement index | Walking allowance (m) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Standard Array example after the award ([Attributes](Attributes.md)) | 65 | 60 | 55 | 51 | 47 | 41 | 31 | 350 | 12 | 50 | 60 | 12 |
| After the species change (STR +5, PRE −5) | 70 | 60 | 55 | 51 | 47 | 41 | 26 | 350 | 13 | 50 | 61 | 12 |
| After a Youthful age trade of 5 (PER → STR) | 75 | 60 | 55 | 51 | 42 | 41 | 26 | 350 | 13 | 50 | 63 | 12 |

Every score is inside 15 to 80 after each step. **Point example with the same change:** 20 / 25 / 50 / 80 / 70 / 60 / 45 becomes 25 / 25 / 50 / 80 / 70 / 60 / 40 after STR +5 and PRE −5, then 25 / 25 / 55 / 80 / 65 / 60 / 40 after a Youthful trade of 5 from PER into DEX (total 350 each time, every score inside 15 to 80). **Random method** (58 / 42 / 47 / 54 / 60 / 43 / 46, total 350): applying CON +5, INT −5 gives 58 / 47 / 47 / 49 / 60 / 43 / 46, total 350, Health 10, Stamina 45. **Point example** (20 / 25 / 50 / 80 / 70 / 60 / 45): a profile that lowers the maximum of INT to 70 **rejects** this assignment (INT 80); the player rearranges the allocation and applies the change again, and nothing is trimmed. **Raised minimum.** In the random method each pair sums to 100, so the higher score of each pair is at least 50 (checked over all 39 possible first scores, 32 to 70, the smallest higher score is 50), and three scores of at least 50 are guaranteed.

## 18. Blank profile (copy only the lines that change)

```
Species profile (E01)                          ID:            Version:
Name:                  Game:              Lore record:
Attributes (changes sum to zero):  STR  CON  DEX  INT  PER  WIL  PRE
Creation limits (inside 15 to 80; lowered ceiling if any):
Life stages: adult at ____ ; Youthful ____ ; Baseline ____ ; Experienced ____ ; Elder ____
Body: size word ___ ; hands or equivalent ___ ; equipment fit ___ ; speech ___
Movement: mode ___ (conditions ___ ; allowance: existing / approved exception ___ )
Senses: condition changed ___
Needs: food ___ water ___ air ___ rest ___ temperature ___ habitat ___ (Normal / Modified / Not applicable)
Health: recovery and care ___ ; susceptibility ___
Protection: natural armor ___ (named harm, 0 to 3, inside the cap of 3) ; vulnerability ___ ; immunity ___ (approved reference)
Natural attack: ___ (Close Combat; Low or Moderate)
Innate abilities: ___ (E03 record IDs)
Limitations and balance review: ___ ; owner approval reference: ___
```

## 19. Three illustrations (non-normative; no values approved)

These show how lines are filled and **are not species, are not approved, and contain no number beyond those the existing rules already contain.** A game writes its own.

**A. A living being with unusual senses.** Attributes: none. Creation limits: DEX minimum raised, INT maximum lowered (the game states the figures). Needs: normal. Senses: dark counts as dim (an existing condition changed by name). Body: medium; hands. Life stages: adult at the game's age, bands matched to the human reference. Innate abilities: none. *Shows:* a profile that changes only limits and one sense, and leaves everything else "as reference".

**B. A synthetic being.** Attributes: none. Needs: food and water **modified** to "recharging" in the existing ration terms (a declared daily amount); breathing **not applicable**; rest **modified** (an eight-hour maintenance cycle that counts exactly as sleep); disease **not applicable** under a stated susceptibility; care uses the Repair skill. Protection: natural armor rating 1 against impact (an existing rating from 0 to 3, like the quick-build bear). Innate abilities: none. Life stages: no match, so Baseline. *Shows:* three "not applicable" and "modified" needs, the no-advantage test, and a rating inside the cap.

**C. A being with an unusual movement mode.** Attributes: none. Movement: a declared mode, flight, with its conditions (open space, free limbs) and **an approved exception** for its allowance (the game states the figure), swimming and walking as the existing calculation. Natural attack: Close Combat, Low. Body: small; equipment fit stated. Innate abilities: none (flight is a movement line, not a record). *Shows:* a per-mode rate that is not assumed equal to walking, and no extra action.

## 20. Scenario tests (sentences that must remain true)

1. With the module off, every existing creation example gives the same result and no record gains a field.
2. A species change that does not sum to zero is rejected. A change that breaks a limit sends the player back to rearrange. Nothing is trimmed.
3. Total protection from any mix of natural and worn armor never exceeds 3.
4. A vulnerability to fire raises a fire harm profile one step, up to Extreme, once.
5. Extra limbs, movement modes and innate abilities give no extra action.
6. An equivalent eight-hour recovery period uses the adequate-sleep amounts and never also the hourly amounts for the same hours. Eligible quiet hours stay available. A being recovers no more than one existing procedure gives the human reference for the same hours (section 8.3, cases A to E).
7. A being that needs no air is not harmed by a lack of air and is still harmed by heat.
8. A species grants no skill, competency or language.
9. A mixed character has one profile.
10. A species with no band match uses Baseline. The aging review is unchanged.
11. No profile line gives a social or behavioral penalty from birth.
12. An innate ability is an E03 record. A feature written as a profile line is not also a record.
13. With the module on and the profile blank, a character is the human reference.

## Open items inherited by downstream packages

| # | Requirement | Owner of the work |
|---|---|---|
| 1 | **Attribute scaling above 100** and creature durability beyond Health 20 | E10 (FEX-04) |
| 2 | **Harm-type names** remain Proposed; barriers, shields and any wider list | E04, E14, E16 |
| 3 | **Calibration and playtesting** of all profile values, the no-advantage test (IJ-01), the existing relationship between eight quiet hours (40 stress) and adequate sleep (20 stress) under F14, and the zero-sum change in practice | Closing calibration and playtest work (FEX-40) |
| 4 | **Printable species template and sheet fields** | Phase 4 (done in Closing Package 2: [Species Mechanical Profile](../Templates/SPECIES-MECHANICAL-PROFILE.md) and the [species module sheet](../Characters/Character%20Sheets/Module%20Sheet%20-%20Species%20Profile.md); self-verified, not independently verified) |
| 5 | **Aging review** (F07A 2.3) | Separate decision under RD-031 section 7 |
| 6 | **Culture records** have no E package | RD-031 area 2 (supplementary track) |
