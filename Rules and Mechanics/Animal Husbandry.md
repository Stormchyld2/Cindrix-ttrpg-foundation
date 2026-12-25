# Animal Husbandry

**Status of this file.** SUP-5 area 2 (animal husbandry and breeding) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-291, accepted baseline `4357b84`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decision SUP5-D02 (Option A, CF-288) and binding clarification 39 (CF-270).

**What this file is.** An **optional module, off by default**, for **training and breeding animals** as **projects on the animal's existing record**. It extends [Agriculture section 6](Agriculture.md#6-livestock-structure-approved-2026-12-08-biological-figures-proposed) (livestock; the biological figures there stay **Proposed** and are **not changed here**), [Mounts and Companions](Mounts%20and%20Companions.md) (E11-M1) and the animal rules of [Travel and Environment](Travel%20and%20Environment.md). **It supplies no breeding schedule, yield table, duration or number.**

**Fixed principles.** D100 and D20 remain the primary dice; skills remain the core; minimal bookkeeping; paper only; one authoritative record per animal.

## 1. Scope and ownership

This file owns **training and breeding projects** (sections 3 and 4) and **the husbandry record** ([template](../Templates/HUSBANDRY-RECORD.md)). It does not own the livestock figures (Agriculture), companion records (Mounts and Companions), the UPT procedure ([Universal Progress Tracking](Universal%20Progress%20Tracking.md)), crafting, or economics. Where an owner differs, the owner governs.

## 2. Module status and switching

**Elective, off by default** (Optional Rules row **SUP5-HUSBANDRY**). **With it disabled, only the additional supplementary husbandry and breeding procedures of this file are unavailable.** **Agriculture remains available under its existing rules** (livestock follow Agriculture section 6). **E11-M1 mount and companion training remains available wherever that module is enabled** (Mounts and Companions section 6), and **existing UPT training procedures are unchanged.** There is **no breeding project** and no husbandry record. Disabling never removes an animal or a record.

## 3. Training (reuses E11-M1)

1. **Training is a UPT project on the animal's record**, as Mounts and Companions section 6 states: **the trainer's real time and expense**, recorded on the animal. **It never uses the trainer's advancement credit or skill checkpoint.**
2. **A trained behavior is a stated entry of the record**; it gives **no automatic bonus**. A situational modifier is an **owner-approved** profile value.
3. **Training needs** (duration, size, resources) are **game values the owner approves**. The Foundation sets none.
4. **A herd animal that becomes a companion is counted once**: it moves from the livestock record to the companion record (or the husbandry record names the single record that holds it). **It never counts as both**, and the shared command limit (Mounts and Companions) applies only to a companion.

## 4. Breeding (optional, off by default)

1. **Breeding is a UPT project** on the husbandry record, with **duration as a game value** the owner approves.
2. **Clarification 39 (biological time).** **Active work** (the keeper's real time and expense) and **biological elapsed time** (gestation, maturation, recovery) are **distinct**. **A breeding project cannot accelerate gestation, maturation or recovery through progress checks.** Progress checks measure the keeper's work, not the animal's biology; elapsed time passes at the F11 clock rate regardless of how well the project goes.
3. **Offspring, populations and yields are recorded once**, at the owning record: offspring become animal records when born; a population figure is one record; **yields and resources appear once** under the Agriculture or economic rules. Nothing is counted at both the project and the animal.
4. **No universal breeding schedule or yield table exists.** Gestation, maturity, litter size, yield and mortality are **game values the owner approves**; Agriculture's biological figures remain **Proposed** and are not made universal here.
5. **Consequences stay narrative or approved.** A failed project loses the keeper's time and recorded expense; **it does not harm the animal** unless an existing rule (care, disease, underfeeding under Agriculture section 6) says so.
6. **Welfare.** Care obligations (feed, water, shelter) come from the owning rules; neglect follows them. This file adds no new welfare state.

## 5. Records and sheets

The [Husbandry Record template](../Templates/HUSBANDRY-RECORD.md) points to the animal's existing record and holds the training project, the optional breeding project, the biological clock and the single counts of offspring and yields. A game that does not use the module keeps only Agriculture and companion records.

## 6. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **Training a mount.** A stable hand trains a horse over [game value] days as a UPT project on the horse's record; the horse gains a stated behavior (it does not bolt at noise), no bonus; the stable hand's advancement credit is untouched.
2. **A herd goat becomes a companion.** A shepherd's favorite goat is moved to a companion record; the herd count drops by one; it is not counted twice.
3. **A breeding project.** A keeper starts a project to produce a calmer line. Excellent progress checks do not shorten the gestation or maturation clocks; kids are born at the biological pace, each recorded once as a livestock record; yields are recorded once under Agriculture.

## 7. Scenario tests that must remain true

1. Off by default. With it disabled: Agriculture works under its existing rules; E11-M1 mount and companion training works wherever E11-M1 is enabled; existing UPT training procedures are unchanged; only the supplementary husbandry and breeding procedures are unavailable.
2. Training is a UPT project on the animal's record and never uses the trainer's advancement credit.
3. A trained behavior gives no automatic bonus.
4. A herd animal that becomes a companion is counted once.
5. A breeding project cannot accelerate gestation, maturation or recovery; active work and biological time are distinct.
6. Offspring, populations, yields and resources are recorded once.
7. No universal breeding schedule or yield table; no biological figure is changed or made universal.

## 8. Judgment calls and acceptance

| # | Judgment | Where |
|---|---|---|
| J1 | A failed breeding project costs the keeper only, not the animal | Section 4 rule 5 |
| J2 | Biological clocks run at the F11 clock rate | Section 4 rule 2 |

Desk check (not verification or playtest): complete rules, template, examples and tests; off means no burden; one authoritative record; references resolve. **Outstanding:** independent verification, owner acceptance, human playtesting.
