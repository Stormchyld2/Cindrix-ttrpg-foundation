# Classes and Specializations

**Status of this file.** The E02 milestone E02-M1 (classes, subclasses and specializations) is **implemented and self-verified on 2026-12-24, independently verified by Atlas and formally accepted by the owner on 2026-12-24 (CF-218).** Approval authority: owner decisions E02-M1-D01 to D04 (Option A each) of the [E03 Part 2 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E03-Part-2-Consolidated-Owner-Decision-Package.md), plan Decision 10, and binding clarifications 3 and 4, approved 2026-12-24 23:20Z and recorded as CF-172. Dependencies met: E01-M1 (accepted) and E03-M1 (accepted).

**What this file is.** One optional module that says **how a game defines classes, subclasses and specializations, how a character joins, leaves and combines them, and how they unlock abilities**. It defines **no class, no subclass, no specialization, no ability and no number.** Every class a game uses is written by that game and approved and calibrated there. The only numbers in this file are the existing creation allocations it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a class, an ability, an obligation, an action exception or a number.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core and progression stays skill-based. **Classes stay optional.** There are **no levels, no experience points, no class currency and no second starting package.** Play stays theater of the mind. Bookkeeping stays minimal. Everything works on paper.

---

## 1. Scope and ownership (E02-M1)

This file owns: the three terms (section 3); the **class record** (section 5); how a class shares the creation allocation (section 4); how a class **unlocks** abilities (section 6); **joining, leaving and combining** (section 7); **obligations** (section 8); and the sheet entry (section 11).

It does **not** own: abilities (E03, [Abilities and Talents](Abilities%20and%20Talents.md)); species (E01, [Species and Physiology](Species%20and%20Physiology.md)); magic (E04, [Magic](Magic.md)); occupations ([Occupations](Occupations.md)); the creation budgets ([Character Creation](Character%20Creation.md)); training and advancement ([Advancement and Training](Advancement%20and%20Training.md)); or any catalogue of classes.

## 2. Module status and switching

An **elective module, off by default, available in every preset** (Optional Rules row **E02-CLASS**). A game with no classes has no class fields, no class checks and no extra obligations. Switching the module on never changes a preset's name. **Disabling talents or disadvantages never disables class-granted abilities** ([Abilities and Talents section 21](Abilities%20and%20Talents.md#21-switches-and-independence-e03-m2-d07-binding-clarification-2)).

## 3. Class, subclass and specialization (binding clarification 4)

| Term | Meaning | What it grants |
|---|---|---|
| **Class** | A game-defined structured development pathway: a named bundle of grants, unlock routes and optional obligations. A class describes **how a character develops**; an occupation describes **background or livelihood** (Occupations, U05). They are not synonyms and may coexist | Only what its record explicitly lists |
| **Subclass** | A refinement **inside one class**. It requires membership in its parent class and is written as a record that names the parent | Only what its record explicitly lists, **shared with the parent's allocation share**, never a second share |
| **Specialization** | A **narrowing of focus** inside a class, subclass or existing skill or competency (the existing optional specialization of Character Creation stage 12 and the competency specializations). It adds **no starting package** and no allocation | Only the unlock routes its record lists |

**None of the three automatically grants another starting package, duplicate benefits or a separate advancement currency.** A benefit already granted by another source is granted once ([Abilities and Talents section 12.4](Abilities%20and%20Talents.md#124-duplicate-acquisition)).

## 4. Pathways and the 100-point background allocation (E02-M1-D01, binding clarification 3)

The existing creation allocation is unchanged: **100 background points** for skills, split as **100**, **80 + 20** or **60 + 20 + 20** across a primary, secondary and additional secondary background, with the existing combined maximum per skill and the existing starting skill ceiling ([Character Creation](Character%20Creation.md)).

**A class is a background.** A class takes **the primary or a secondary share** of that same allocation. An occupation takes the other share. **The combined allocation remains the same hundred points.** The Foundation adds **no class allowance** and no second budget.

All four configurations are supported and **neither class nor occupation is universally compulsory**:

| Configuration | How the allocation is used |
|---|---|
| **Class only** | The class takes the primary share (or the whole allocation); no occupation share is taken |
| **Occupation only** | An occupation takes the primary share (or the whole); no class |
| **Classless** | No class record is used; abilities come from other sources under Part 1 |
| **Hybrid** | A class takes one share and an occupation another, under the existing 80 + 20 or 60 + 20 + 20 splits. Two occupations and a class use the three-share split |

A class-based and an occupation-based character start with the **same** allocation. A game states which configurations it allows in its profile. Skill-based advancement is unchanged in all four.

## 5. The class record (E02-M1)

One short record per class, subclass or specialization. **It adds no field to any existing record.** Fields:

| # | Field | Content |
|---:|---|---|
| 1 | Record ID | Stable identifier, F27 convention. The Foundation supplies none |
| 2 | Name | |
| 3 | Kind | Class, subclass or specialization |
| 4 | Parent | The class or subclass it refines (none for a class) |
| 5 | Concept | One or two sentences. Narrative only |
| 6 | Allocation share | Which share of the 100 points it takes (primary or a named secondary), or none for a specialization |
| 7 | Skill and competency grants | The skills and competencies the share is spent on, using the existing creation procedure and validation. **No automatic competency acquisition through a label** |
| 8 | Ability grants and unlock routes | For each ability record the class may grant: its identifier, the existing training route and competency prerequisite that unlocks it (section 6), and whether it is **learned** or **membership-dependent** (section 7.3). **Required: a grant with no classification is incomplete and unavailable** |
| 9 | Prerequisites | Existing prerequisites for entry (skills, competencies, qualification, species where a game says so) |
| 10 | Obligations | Optional; section 8. "None" is allowed |
| 11 | Interactions | Occupation coexistence, other classes, species, restrictions |
| 12 | Approval status | Standing of the record in the game |

Every ability named in field 8 is an **ability record under E03 Part 1** and is written there, not here. **No level table, no progression table and no ability points** exist.

## 6. How a class unlocks abilities (E02-M1-D02)

A class lists the ability records it may grant. Each is unlocked by the **existing training route and competency prerequisite** that the ability record names (Advancement and Training section 6), and passes the **five access gates** ([Abilities and Talents section 12.1](Abilities%20and%20Talents.md#121-five-distinct-gates)): the ability exists in the game's profile; the character is eligible; the character has acquired it; the character is permitted to activate it; and the intended effect is feasible. **Class membership satisfies at most the eligibility gate.** It never satisfies the others, and it creates no currency, no class-only advancement and no automatic advancement. **Not every ability is a five-level competency.** An ability may be unlocked by reaching a stated competency level, completing stated instruction or meeting another stated requirement.

## 7. Joining, leaving and combining (E02-M1-D03)

### 7.1 Joining

At creation a class is chosen as a background (section 4). **Entering a class during play creates no new creation points and no second starting package.** The character qualifies by the record's prerequisites and then acquires grants only through the training and unlock routes of section 6. Previously earned skills and competencies **remain intact** (Advancement and Training section 8). A change of class **does not grant another complete starting package.**

### 7.2 Combining classes

Two classes held together **share the one 100-point allocation**: each takes a share under section 4, and no extra points arise. A subclass shares its parent's share. A benefit granted by both sources is granted **once**. A game that allows more than one class states so in its profile.

### 7.3 Leaving

**Leaving a class keeps all learned skills and competencies.** Each ability grant in field 8 is one of two kinds, and the record states which:

| Kind | After leaving or losing membership |
|---|---|
| **Learned** | The character **keeps it.** It was acquired through training and does not depend on continuing membership |
| **Membership-dependent** | It depends on **continuing membership, affiliation or obligation.** That dependence is a **continuing activation requirement** ([Abilities and Talents section 12.3](Abilities%20and%20Talents.md#123-continuing-requirements-and-temporary-inability)): use is **suspended** while the requirement is unmet. It is **not erased and not refunded**, and use resumes if the requirement is restored. Resources and duration are not reset |

**Every class-granted ability must be classified explicitly.** A grant in field 8 that does not state whether it is learned or membership-dependent is **incomplete and unavailable for play until it is classified.** **Learned status is never assumed from silence.** Nothing is deleted or refunded in either case.

## 8. Obligations (E02-M1-D03)

A class **may** define an obligation (for example a duty, vow, code or affiliation requirement). It is **optional and a game's own content**. Where a game defines one, the record states: what the obligation is; who judges whether it is met; what **unmet** means; and what it suspends. **An unmet obligation may suspend membership-dependent class abilities while unmet.** It **never removes learned skills or competencies, never refunds anything and never changes the allocation.** It adds no number and no tracker beyond a note on the sheet. The Foundation supplies no obligation and no penalty value.

## 9. Subclasses and specializations in play

A subclass or specialization is entered by its record's prerequisites, uses the parent's share, and unlocks through section 6. A specialization that narrows an existing competency specialization uses that competency rule and adds nothing. Naming a subclass on a sheet never duplicates the parent's grants.

## 10. Starting experience (E02-M1-D04, RD-010)

**Standard creation only is supplied.** The module offers a **profile slot** for additional starting-experience configurations. **No configuration other than Standard has any number** in the Foundation: another configuration's budgets are proposed by the game (or a later package) and approved with balance verification **before use**. Descriptive labels such as Novice or Experienced carry **no mechanics**, grant no competency and give no second creation budget to an existing character. Pregenerated characters use the same validation.

## 11. Records and sheets

A character's sheet shows, only where the module is used: the class (and subclass or specialization) by name; the ability records it has granted, each with the kind of section 7.3; and any obligation note. A classless character shows none of this. The [Class template](../Templates/CLASS.md) carries the record. The table reference of an ability is the E03 table reference.

## 12. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **Martial class.** Takes the primary share (80); an occupation takes the secondary share (20). Grants two ability records learned by training; no obligations.
2. **Ability-using class.** Takes the primary share. One granted ability is **membership-dependent** on an affiliation; after the character leaves the affiliation the ability is suspended, and restored if the affiliation is regained. The learned abilities stay.
3. **Classless character.** No class share is taken; occupation takes the whole 100. Abilities arrive through other sources.
4. **Hybrid.** Class (60), occupation (20), second occupation (20). The combined allocation is unchanged.
5. **Entry during play.** A character with an occupation joins a class in play: no new creation points, no starting package, and training unlocks the grants step by step.

## 13. Scenario tests that must remain true

1. One martial, one ability-using and one classless character begin on **equal budgets**.
2. A class plus an occupation produce **no double grant**.
3. Entry during play grants **no new creation points**.
4. **A lost class obligation keeps learned skills** and suspends only membership-dependent abilities.
5. A subclass does not duplicate its parent's grants.
6. Disabling talents or disadvantages leaves class-granted abilities valid.
7. A game with no classes has no class fields.
8. A class-granted ability with no learned or membership-dependent classification is unavailable until classified; silence never makes it learned.

## 14. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Classes, subclasses, specializations, obligations and any non-Standard starting-experience configuration are written by games and approved there | Games; owner |
| 2 | Caster examples for classes are tested in the integration pass once E04, E06 and E07 exist | Integration pass |
| 3 | Calibration and playtesting of class balance | Closing calibration and playtest work (FEX-40) |
