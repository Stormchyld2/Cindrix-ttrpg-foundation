# Combat

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

## U08 — Full recovered owner-approved design provisions

**Source:** Jay-supplied discussion text, 20 December 2026, lines 4160–4622; explicit owner approval at line 4658. This is the detailed approved package content, not an abbreviated approval-register entry. Original proposal wording, examples, and status qualifications are retained; proposal wording in a package approved as a whole does not promote individually provisional mechanics, illustrative examples, or future module requirements to executable rules. Existing calibrated procedures and later owner rulings remain authoritative for their scope.

**Binding owner amendment (source lines 8353–8368):** Theater of the Mind is mandatory across the Foundation. No hex grids or square grids, grid-based combat or movement, or required miniatures, tokens or battle maps. Resolve positioning, movement and environmental relationships narratively using existing mechanical measurements. Geographic maps and location illustrations are informational, not tactical gameplay surfaces.

The Foundation should provide a complete combat engine that supports medieval fantasy, modern warfare, historical settings and science fiction without requiring a separate combat system for each game.

The underlying resolution mechanics remain universal. Weapons, armor, creatures, spells and specialized combat abilities become modular content.

### 1. Universal combat resolution

Retain the existing D100 opposed combat system.

| Step | Procedure | Action |
| --- | --- | --- |
| 1 | Declare action | Establish intent, target and feasibility. |
| 2 | Calculate attack target | Skill, competency and applicable modifiers. |
| 3 | Declare defense | Eligible defender commits their reaction. |
| 4 | Resolve D100 checks | Compare success degrees and signed margins. |
| 5 | Determine harm | Successful harmful attacks use the D20 harm system. |
| 6 | Apply consequences | Protection, injury, conditions and resource changes. |

The attacker must succeed and strictly defeat the defender's result when opposed. A tie or mutual failure produces no hit.

This same procedure can resolve sword attacks, unarmed combat, ranged attacks, offensive spells and other applicable abilities.

### 2. Universal harm system

Retain the existing D20 harm conversion.

| D20 result | Base harm |
| --- | --- |
| 1–5 | 1 |
| 6–10 | 2 |
| 11–15 | 3 |
| 16–20 | 4 |

Retain the four harm profiles.

Base harm profiles

Standard success against an unarmored target

| Profile | Standard-success unarmored harm |
| --- | --- |
| Low | 1–4 HP |
| Moderate | 2–5 HP |
| High | 3–6 HP |
| Extreme | 4–7 HP |

1

2

3

4

5

6

7

Success degrees contribute additional harm.

| Success degree | Additional harm |
| --- | --- |
| Standard | +0 |
| Strong | +1 |
| Exceptional | +2 |
| Critical | +3 |

This eliminates the need for separate damage dice for every weapon or spell.

### 3. Harm and protection calculator

Universal combat harm calculator

Harm profile

Low

Moderate

High

Extreme

Attack success degree

1

D20 harm roll

12

Applicable armor rating

2

0123

Gross harm

6

Penetrating harm

4 HP

3 base + 2 profile + 1 success − 2 protection

Penetrating harm before the current-HP clamp. Applicable protection can reduce harm to zero.

### 4. Universal weapon framework

Weapons should use standardized mechanical records rather than being hardcoded into the combat engine.

| Record field | Purpose |
| --- | --- |
| Identifier | Unique catalogue reference |
| Weapon name | Setting-specific identity |
| Weapon category | Functional classification |
| Governing skill | Attack resolution |
| Applicable competencies | Specialized proficiency |
| Harm profile | Low through Extreme |
| Harm type | Applicable protection |
| Range | Feasible engagement distance |
| Action requirements | Use and preparation costs |
| Resource consumption | Ammunition, charges or other resources |
| Properties | Special mechanical characteristics |
| Prerequisites | Explicit usage requirements |

The Foundation can maintain reusable weapon libraries covering different technological periods and genres.

For example, Avendria would select medieval weapons and develop magical equipment, while Blackbox would use its existing equipment catalogue.

### 5. Universal defense and armor

Retain the existing defensive reaction and armor framework.

| Defense | Mechanical treatment |
| --- | --- |
| Evasion | DEX-based opposed check |
| Close combat defense | Applicable Close Combat check |
| Armor | Applicable harm reduction |
| Cover | Existing situational modifiers |
| Shield defense | Equipment-specific: [Equipment Design section 5](Equipment%20Design.md#5-shields-e16-m1-d02-binding-clarification-9) (E16-M1); active use consumes the one existing reaction; protection stays inside the cap of 3 |
| Magical barriers | Magic module: [Magic](Magic.md) (E04-M1); protection stays inside the cap of 3 |
| Natural armor | Future species and creature modules |
| Energy shields | Future technology module |

The existing armor rating remains 0–3, with applicable stacked armor capped at 3.

However, future modules must explicitly define how additional protection interacts with this cap. We should not automatically allow magical barriers, natural armor and technological shields to stack without limits. *(Pointer: [Abilities and Talents, section 10](Abilities%20and%20Talents.md) states how an ability's protection counts inside the cap. No protection rule is changed.) *(Natural armor, resistance, immunity and vulnerability are defined once in [Species and Physiology section 9](Species%20and%20Physiology.md#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification): a rating of 0 to 3 for a named kind of harm inside this cap of 3, vulnerability raising the harm profile one step, and immunity only where the exposure cannot affect the being or through a specifically approved module or profile. Natural attacks and limbs: section 10 of that file. Combat is not otherwise changed.)**

### 6. Harm types

I recommend introducing an expandable harm-type library.

| Classification | Illustrative harm types |
| --- | --- |
| Physical | Impact, cutting, piercing, projectile |
| Environmental | Heat, cold, electrical, chemical |
| Supernatural | Arcane, divine, necrotic, psychic |
| Technological | Directed energy, radiation, exotic energy |

These are proposed classifications, not approved resistance or damage rules. Owner decision D-3 (2026-12-25, CF-307): the harm-type library receives no blanket approval and stays an inactive Proposed illustration; no resistance, immunity, vulnerability or damage rule is approved.

Each game would select the harm types it requires. The applicable armor, resistance, immunity or vulnerability rules would determine how those effects interact with a target.

### 7. Combat conditions

Retain the existing condition framework and its stacking and feasibility rules.

| Existing conditions | Potential future additions |
| --- | --- |
| Prone | Petrified |
| Dim light | Frozen |
| Dark | Cursed |
| Blinded | Silenced |
| Deafened | Charmed |
| Dazed | Possessed |
| Burning | Paralyzed |
| Held and Restrained | Electrified |
| Suppressed | Banished |
| Exhausted | Entangled |
| Helpless | Frightened |
| Unconscious | Transformed |

Future conditions must have explicitly defined causes, effects, durations, removal requirements and stacking behavior. *(Pointer: [Abilities and Talents, sections 5 and 9](Abilities%20and%20Talents.md) carries this requirement to ability-imposed conditions. No condition rule is changed.)*

We should avoid duplicating existing conditions merely because a different setting introduces a new cause.

### 8. Area effects

Retain the existing universal area-effect procedure and its three abstract reach classifications. The extracted graphic is absent; the existing combat rules retain Contained, Wide and Massive.

Abstract reach bands, not fixed physical distances.

The same area-effect engine could support magical fire, divine protection, poisonous clouds, environmental hazards and technological effects.

Individual effects establish their harm profile, reach, applicable resistance and additional conditions.

### 9. Expanded combat modules

The existing combat engine should support the following specialized modules without duplicating its fundamental mechanics.

| Module | Intended coverage |
| --- | --- |
| Melee combat | Weapons, unarmed combat, grappling |
| Ranged combat | Bows, firearms and other ranged weapons |
| Magical combat | Spells, magical attacks and defenses |
| Psychic combat | Mental attacks and resistance |
| Creature combat | Natural attacks and unusual physiology |
| Mounted combat | Riders, mounts and associated actions |
| Vehicle combat | Ground, naval, aerial and spacecraft encounters |
| Mass combat | Armies, formations and siege warfare: [Mass Conflict and Sieges](Mass%20Conflict%20and%20Sieges.md) (E13-M1, the F12C force clash extended) |
| Companion combat | Familiars, summoned entities and followers |
| Nonlethal conflict | Restraint, surrender and incapacitation |

Existing mechanics will be retained. Missing specialized mechanics will be developed during Phase 2.

### 10. Decisions requiring approval

| ID | Proposed decision |
| --- | --- |
| U08-01 | Retain the universal D100 combat resolution system. |
| U08-02 | Retain opposed attack and defense checks. |
| U08-03 | Retain the single D20 harm conversion. |
| U08-04 | Retain the four harm profiles. |
| U08-05 | Retain success-degree harm bonuses. |
| U08-06 | Retain existing armor ratings and stacking limits. |
| U08-07 | Establish standardized weapon and protection records. |
| U08-08 | Establish expandable harm-type classifications. |
| U08-09 | Retain and expand the condition library. |
| U08-10 | Retain the universal area-effect framework. |
| U08-11 | Retain existing grappling, restraint and chase mechanics. |
| U08-12 | Support natural attacks and species-specific protection. |
| U08-13 | Support magical and supernatural combat. |
| U08-14 | Support advanced technological combat. |
| U08-15 | Support mounted, vehicle and mass combat modules. |
| U08-16 | Preserve nonlethal conflict and nonviolent encounter outcomes. |
| U08-17 | Preserve existing combat records, equipment values and approval statuses. |
| U08-18 | Require explicit balancing of new combat capabilities and exceptions. |

My recommendation is to approve all eighteen decisions.

Source reviewed: Combat.md.

The existing combat engine is suitable as our starting foundation, but its numerical balance has not been established for supernatural creatures, powerful magic or large-scale warfare. Those extensions will require separate design and playtesting. The existing GM-only group conflict procedures are referenced in the source but have not been independently reviewed in this package.

### Related authority and source qualifications

The source's area-effect diagram is not recoverable as a graphic from the supplied text. Existing approved F12A/B reach labels and rules are preserved below.


> **Earlier repository material retained:** The following previously committed recovery summaries and original migrated rules are preserved without deletion. The detailed recovered provisions above supply the approved universalization scope. Existing approved detailed mechanics, later owner rulings and status qualifications continue to govern; where wording conflicts, retain both sources and refer to the [recovery reconciliation notes](../Development/Phase%201%20Source%20Recovery.md) rather than inventing a resolution.


## U08 — Rebuilt universal procedures

### Combat integration
Retain existing F12A/B calibrated profiles and playtest requirements. D100 attack and eligible defense reaction declared before roll; attack succeeds only when successful and strictly wins opposed comparison. D20 base harm quarter bands 1–4, profile Low/Moderate/High/Extreme +0/1/2/3, success standard/strong/exceptional/critical +0/1/2/3. Applicable armor stacked cap3, subtract once, no minimum harm. Range engaged/near/far/out of reach; cover −10/−20. Area effects Contained/Wide/Massive, one harm roll, reaction evasion strong+ none, standard half, failure full, critical failure complication; distance reduces profile and armor once. Conditions retain prone, dim/dark, blinded/deafened, dazed, burning, held/restrained, suppressed, exhausted, helpless and unconscious. F12B raw penalty sum below −40 infeasible before cap; Quick Start/Casual/Standard combined injury/stress/condition cap−30, difficulty separate; Advanced/Simulation uncapped; Custom uses the −30 cap unless the campaign records no cap (U21-D07). Preserve existing grappling, restraint, chase, suppression and nonlethal procedures. F12C GM-only group conflict remains source-controlled. Equipment profile ID/name/category/skill/competency/harm profile/type/range/actions/resource/properties/prerequisites. Species attacks and protection, shields, magic, technology, mounted/vehicle/mass combat require explicit eligibility, balance and stacking; no new numerical values. Theater of the Mind only.

Reconstructed from retained owner decisions and existing source rules; original transcript parity not certified. Existing source and approval classifications retained.


## Owner-approved universal application — U08

Theater of the Mind only; narrative range and distance, no tactical grid. D100 opposed attack/defense, eligible reaction declared before roll, attacker succeeds and strictly wins. D20 harm quarter bands1–4, profiles Low/Moderate/High/Extreme +0/1/2/3, degree +0/1/2/3, armor stacked cap3 once, no minimum harm. Preserve conditions, area effects, grappling, restraint, chase, nonlethal and penalty order. Equipment profiles specify skill, competency, harm, range, action, resources, requirements. Natural, magical, technological, mounted, vehicle and mass combat require approved profiles and stacking.

Existing detailed procedures and source statuses below remain authoritative; setting-specific content is reference configuration. New modules require explicit calibration. [Approval register](../Development/Phase%201%20Owner%20Approval%20Register.md).


Tabletop combat rules for this vault. Operational examples and real-world weapon detail are permanently outside the tabletop scope (author decision, 2026-12-13). The approved abstract F12A and F12B values, including the fictional firearm entries, are recorded here; any remaining stand-in is clearly marked **Proposed**.

Source: [Rules/Combat-and-Health/F12-Combat.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F12-Combat.md) · blob `d083350a4e316d9e64b6fbeda8d585f18229e8a1`.

# F12 — Combat

Fictional tabletop conflict reference. This file is the tabletop authority, with [Resolution](Resolution.md) (R01–R06), F06 and F11 (historical source: DESIGN-NOTES Section 4.1–4.2, not compared line by line; equipment tables are deliberately excluded). No real-world weapon performance or tactical instruction. No new numeric rules except the F11 section 4 additions: rolled initiative approved 2026-12-01 (conversion values require playtest); joining combat is an approved working procedure, while the special surprise procedure and delay/ready remain Proposed (U21-D10).

## Encounter procedure
Establish fictional stakes, participants, awareness, positions, feasible actions and consequences. Use F11 six-second rounds, the F11 4.1 initiative roll (D20 + Initiative modifier), one main, movement and reaction; main may convert to movement. No banked actions. There is no extra surprise round and no automatic hit; a character cannot react to an attack they have not noticed, and otherwise keeps a normal turn (the special surprise procedure in F11 4.2 is Proposed and not used). End when stakes resolve, disengagement occurs or meaningful opposition ends. Player agency remains; surrender and negotiation are legitimate outcomes.

## Resolution
One D100 using existing relevant skill, contextual attribute adjustment, highest applicable competency bonus, difficulty and distinct modifiers. Routine/impossible determined before rolling; possible uncertain target clamp1–99. Natural01 critical success, 100 critical failure. Exceptional <=floor(T/5), strong <=floor(T/2), standard <=T, otherwise failure. Aware eligible defender may declare reaction before dice: DEX evasion or applicable Close Combat defense. Compare category then signed margin; attacker must succeed and strictly win, tie or both fail no hit. No reaction available means ordinary check. No extra attacks from retreat or numeric multiple-opponent bonus. Abstract engaged/near/far/out-of-reach bands; equipment defines feasibility; complete obstruction prevents direct attack. Partial/substantial cover -10/-20 only when not already included in difficulty. No double-counted cover, armor or impairment.

## Harm and protection
On a successful harmful action, roll **one D20** for base harm: 1–5 = 1, 6–10 = 2, 11–15 = 3, 16–20 = 4. Add harm-profile adjustment **Low +0 / Moderate +1 / High +2 / Extreme +3** and degree bonus **standard +0 / strong +1 / exceptional +2 / critical +3**; subtract applicable armor **0–3 once**. **Stacked armor (approved by Jason 2026-11-30, playtest required):** a character wearing several armor pieces adds their armor ratings, capped at **3** total, and subtracts that single total once per hit; pieces count only where each genuinely protects against the harm type. Penetrating harm before the current-HP clamp = max(0, base harm + profile adjustment + degree bonus − armor), where armor is the capped stacked total. No D4/D6/D8/D10 dice, no minimum penetrating damage, extra harm die or armor roll. Environmental harm uses the same D20 conversion and profile adjustment without a degree bonus unless specified. F13 owns HP clamp, injury classification and care. Feasible genuinely noninjurious effects use stamina rather than HP; declaration alone cannot make harmful acts harmless. Zero stamina blocks strenuous activity, no automatic HP conversion. Advanced fictional functional objective may use existing -20 modifier and temporary condition instead of additional harm; no anatomical tables. Simulation tracks equipment state only on explicit wear events. F17 owns equipment assignments.

## Companion numbers and conditions (approved 2026-11-30; playtest required)
Weapon, range, ammunition and armor values are in **F12A**, later in this file. Conditions, area effects and vehicle combat are in **F12B**, later in this file.

## Modes and records
Standard abstract positions and most consequential condition; Advanced distance and conditions; Simulation equipment and resource records, same checks. Encounter sheet: participant ID, initiative, awareness, position, action usage, declared intent, target, modifiers, roll/category, opposition, abstract harm, protection, pool change, condition reference, elapsed time. GM adjudicates incompatible simultaneous actions. No automatic morale roll; F14/F16 govern pressure and social consequences.

## Combat quick reference

A one-page summary of existing rules. It adds nothing; the linked rule governs.

| Step | What to do | Rule |
|---|---|---|
| 1. Set the scene | Stakes, participants, awareness, positions (engaged, near, far, out of reach), consequences | Encounter procedure, above |
| 2. Initiative | Each participant rolls one D20 and adds IM = floor((Initiative − 50) / 10), once per encounter | [Time and Actions 4.1](Time%20and%20Actions.md#41-initiative-roll-d20) |
| 3. Awareness | Settle who has noticed whom; if in doubt, opposed Stealth vs Search. No one can react to an attack they have not noticed. No free round, no lost turn | [4.2](Time%20and%20Actions.md#42-surprise-round) |
| 4. On your turn | One main action, one movement allowance, one reaction per six-second round; main may become a second movement | [Standard actions](Time%20and%20Actions.md#f11a--standard-actions) |
| 5. Attack | D100 against skill plus competency, difficulty and distinct modifiers; partial cover −10, substantial −20 | Resolution, above |
| 6. Defend | An aware defender with a reaction declares DEX evasion or Close Combat before dice; the attacker must succeed and strictly win | Resolution, above |
| 7. Harm | One D20: 1–5 = 1, 6–10 = 2, 11–15 = 3, 16–20 = 4; add Low 0, Moderate +1, High +2, Extreme +3; add strong +1, exceptional +2, critical +3; subtract armor (0–3, once) | Harm and protection, above |
| 8. Injury | 0 none; 1 minor; 2–3 moderate (−10); 4–6 severe (−20); 7 or more critical (−30 or infeasible) | [Health and injury](Injuries%20and%20Recovery.md#health-and-injury) |
| 9. Zero HP | Incapacitated. If unstable, mark one deterioration box at the end of each later unstable round (three by default) | [Zero HP](Injuries%20and%20Recovery.md#zero-hp-and-deterioration) |
| 10. Stabilize | Main action, Medicine check with supplies; a trauma kit is used up either way | [Saving a fallen teammate](Injuries%20and%20Recovery.md#saving-a-fallen-teammate-existing-stabilization-rules) |
| 11. End | Stakes resolved, disengagement, surrender or no meaningful opposition. Advance the clock once | Encounter procedure; [Time and Actions 4](Time%20and%20Actions.md#4-encounter-action-economy) |

## Analytical balance
Exact independent D100 pairs, attacker wins strictly with successful category:
| Attack target | Defense target | Hit probability % |
|---:|---:|---:|
| 30 | 30 | 25.35 |
| 30 | 50 | 20.79 |
| 30 | 70 | 16.69 |
| 50 | 30 | 44.06 |
| 50 | 50 | 37.25 |
| 50 | 70 | 29.08 |
| 70 | 30 | 62.16 |
| 70 | 50 | 55.62 |
| 70 | 70 | 45.15 |

D20 standard-success harm reference (unarmored):
| Profile | D20 base | Adjustment | Mean loss | Range |
|---|---|---:|---:|---|
| Low | 1–4 | +0 | 2.5 | 1–4 |
| Moderate | 1–4 | +1 | 3.5 | 2–5 |
| High | 1–4 | +2 | 4.5 | 3–6 |
| Extreme | 1–4 | +3 | 5.5 | 4–7 |

The four **unarmored means** match the former abstract damage dice; the outcome distribution and armor-adjusted means do not necessarily match. Prior D4/D6/D8/D10 balance fixtures are superseded and require recalculation. This is a mathematical design conversion, **not** completed encounter or human playtesting.

The D20 conversion has now been exhaustively enumerated for HP 3/8/16/20, all four success-degree bonuses, four harm profiles, and armor ratings 0–3 (5,120 outcome/HP combinations). The separate three-attack opposed-check analysis remains a conditional mathematical model, not human tabletop playtesting. No equipment recalibration is implied; F36 still requires live tests of encounter pacing, defensive agency, low-HP vulnerability and nonviolent outcomes. F13 handles injury and mortality, F17 equipment, F14 pressure.


Encounters not covered here use the ordinary Resolution and Time and Actions procedures.

---

Source: [Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md) · blob `6d7e30a9d9f874e7fdfd95070e071d073c689b75`.

# F12A — Weapons, Ranges and Armor (combat numbers pack)

Fictional tabletop reference. Companion to F12 (combat procedure and harm formula) and F17 (equipment records). **Status: Approved by Jason 2026-11-30 (all judgment calls, as drafted); numbers still need playtesting.** Every number here sits on the existing scales: D100 attack checks, the R03 modifier ladder (±10 steps), the D20 harm conversion with Low/Moderate/High/Extreme profiles (+0/+1/+2/+3), degree bonuses and armor 0–3 with the approved stacking cap of 3 (playtest required). Nothing here adds a die, a roll or a pool. Profiles and modifiers are game abstractions, not real-world weapon performance.

**Authority.** F12 owns the harm formula and range-band procedure. This file owns the *numbers* that equipment entries point to: harm profile per weapon class, the range-band modifier table, per-entry firearm statistics for FW-001 to FW-024, ammunition and reload costs, and armor ratings and coverage. The catalogue rows (EQ-xxx, FW-xxx) keep price, mass and availability and point here for combat numbers.

**Marking.** *Canon* means it restates an approved rule (historical §§4.1, 4.2, 7.1, and the catalogue's generic EQ-098 to EQ-104 entries). *(P)* marks a judgment call that is not restated canon; Jason approved every (P) as drafted on 2026-11-30 (Section 9). The marker stays so playtests know which values were design choices.

Approved values recovered 2026-12-13 from [F12A](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md) under an author-authorized read. **(P)** marks an approved judgment call. All numbers require playtest.

**Classification of the numbers in this pack (CF-299; Catalogue Interfaces).** The per-class harm profiles, range-band modifiers, per-entry firearm statistics (FW-001 to FW-024), ammunition and reload costs and armor ratings and coverage that sit in equipment-linked rows are **inherited game-specific reference values**: configurable by a derived game, retaining their original source classification, and authoritative for no derived game; restoring a row approved none of them as a universal value. The approved universal procedures stay authoritative within their approved scope wherever a row cites them: the D100 attack and defense procedure, the harm-profile procedure (Low, Moderate, High and Extreme add +0, +1, +2 and +3 to the D20 harm), the armor cap of 3, and the condition states. A derived game supplies its own weapon and armor statistics on the [Equipment Statistics Record](../Templates/EQUIPMENT-STATISTICS-RECORD.md).

### Harm profile by class

| Class | Profile |
|---|---|
| Unarmed | Low |
| Improvised object | Low; Moderate if solid, heavy and hard (P) |
| Light hand weapon | Moderate |
| Heavy hand weapon | High |
| Chainsaw used as a weapon (EQ-042) | High, two hands, −10; needs fuel and a start action (P) |
| Thrown object | Low; Moderate for a knife or hatchet (P) |
| Bow or crossbow | High |
| Handgun | High |
| SMG, PDW, light rifle | High (P) |
| Rifle, heavy rifle, shotgun, muzzleloader, support | Extreme |

Named entries: improvised EQ-098 and EQ-029 as above; baton or club EQ-099 Moderate; knife, hatchet, hammer, crowbar and utility knife (EQ-029, 031, 034, 050, KN series) Moderate; felling axe EQ-032 High, two hands; machete, heavy hand weapon and brush blade (EQ-049, EQ-100, KN-016) High, EQ-100 two hands; bow EQ-101 and crossbow EQ-102 High, two hands. Hand weapons are one-handed unless stated and grant no reach, parry or disarm rules. No named model adds harm.

### Range-band modifiers

A distinct modifier to the attack target. Out of reach is infeasible for every weapon. Do not add it on top of difficulty already chosen for the same circumstance.

| Class | Engaged | Near | Far |
|---|---:|---:|---:|
| Unarmed and hand weapons | +0 | infeasible | infeasible |
| Thrown | infeasible | −10 | infeasible |
| Bow | −20 | +0 | −20 |
| Crossbow | −10 | +0 | −20 |
| Handgun, SMG | +0 | +0 | −20 |
| PDW | +0 | +0 | −10 |
| Rifle | −10 | +0 | +0 |
| Light rifle, muzzleloader | −10 | +0 | −10 |
| Shotgun | +0 | +0 | −30 |
| Heavy rifle, support | −20 | +0 | +0 |

Handguns are one-handed; other ranged weapons need two hands. There is no hit-location or aimed-shot table. A **Heavy** weapon takes its extra modifier unless braced; bracing costs the movement allowance and lasts until the user moves.

### Firearm entries

| ID | Name | Class | Profile | Loads | Feed | Tags |
|---|---|---|---|---:|---|---|
| FW-001 | Alder V9 | Handgun | High | 17 | Magazine | Press |
| FW-002 | Alder C9 | Handgun | High | 12 | Magazine | Press |
| FW-003 | Hartwell M38 | Handgun | High | 6 | Cylinder | — |
| FW-004 | Hartwell M357 | Handgun | High | 6 | Cylinder | — |
| FW-005 | Vesper H45 | Handgun | High | 8 | Magazine | Press |
| FW-006 | Rook AR-15 | Rifle | Extreme | 20 | Magazine | Press, Suppress |
| FW-007 | Rook Patrol | Rifle | Extreme | 30 | Magazine | Press, Suppress |
| FW-008 | Northfield P308 | Rifle | Extreme | 10 | Magazine | Press, Suppress |
| FW-009 | Northfield Trail | Rifle | Extreme | 5 | Internal | — |
| FW-010 | Hartwell Timber | Rifle | Extreme | 6 | Tubular | — |
| FW-011 | Alder Field .22 | Light rifle | High | 10 | Magazine | — |
| FW-012 | Vesper DMR | Rifle | Extreme | 10 | Magazine | Press, Suppress |
| FW-013 | Marshland Twelve | Shotgun | Extreme | 5 | Tubular | — |
| FW-014 | Marshland Sixteen | Shotgun | Extreme | 2 | Break-action | — |
| FW-015 | Marshland Twenty | Shotgun | Extreme | 4 | Tubular | Press |
| FW-016 | Rook Breacher | Shotgun | Extreme | 6 | Tubular | — |
| FW-017 | Vesper K9 | SMG | High | 20 | Magazine | Press, Suppress |
| FW-018 | Vesper S9 | SMG | High | 30 | Magazine | Press, Suppress |
| FW-019 | Alder PDW | PDW | High | 20 | Magazine | Press, Suppress |
| FW-020 | Northfield Summit | Heavy rifle | Extreme | 5 | Magazine | Heavy −10 |
| FW-021 | Hartwell Wayfarer | Light rifle | High | 1 | Single | — |
| FW-022 | Hartwell Ember | Muzzleloader | Extreme | 1 | Single charge | — |
| FW-023 | Rook SAW | Support | Extreme | 100 | Belt box | Press, Suppress, Heavy −20 |
| FW-024 | Rook GPMG | Support | Extreme | 100 | Belt box | Press, Suppress, Heavy −20 |

### Ammunition and reload

**Standard:** one abstract ammunition use per firing encounter; no reload bookkeeping. **Advanced and Simulation:** track loads.

| Action | Loads spent |
|---|---:|
| Ordinary attack | 1 |
| Press (tagged weapons; the F12 +10 option; spent even on a miss) | 3 |
| Suppress (tagged weapons) | 6 |
| Bow or crossbow attack | 1 projectile |

| Feed | Reload cost |
|---|---|
| Magazine, ready in reach | Movement allowance |
| Magazine, loading loose | Main action |
| Cylinder | Main action; movement allowance with a matching reload accessory |
| Tubular or internal | Main action, up to capacity |
| Break-action or single | Movement allowance |
| Belt box | Main action |
| Single charge | Two main actions |
| Crossbow | Main action |

A weapon that cannot spend the loads an action needs cannot take that action, and a reload never exceeds capacity or the loads held. A relevant critical failure may jam or empty the weapon, costing a main action to clear; it is not automatic breakage. A Suppress from a support weapon may cover up to the near band; other weapons cover one engaged band or a doorway, corridor or window.

**Suppress** (F12, approved rule recovered 2026-12-13 from [F12](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F12-Combat.md)). Instead of dealing immediate harm, make one Firearms D100 check at ordinary difficulty to establish temporary covering pressure over a feasible area until the shooter's next turn. On success, exposed characters in the area take **−10 to attacks** while the pressure lasts; cover and fictional positioning matter. It takes the place of the attack. It causes no automatic harm, free attack, loss of reaction or separate stress roll. **Load cost:** the F12A value of 6 controls. F12's earlier provision that the fixed six-load draft is not adopted is superseded on the load cost only (owner determination 2026-12-13; [Migration Register](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/83ab535bed0596561356a465d32ea745d43029d5/Archive/Migration%20History/Migration%20Register.md)). The automatic free attack remains not adopted.

### Armor

Rating 0–3, applied once per hit and only to harm types the piece protects against. Worn pieces add, capped at 3; two pieces on the head count only the higher (P). Armor does not reduce fall or collision harm unless an entry says so.

| Armor | ID | Rating | Covers |
|---|---|---:|---|
| Heavy work clothing | EQ-090 | 1 | Abrasion, minor impact, cut and pierce from light blades only |
| Hard hat | EQ-092 | 1 | Impact from falling and thrown debris |
| Protective vest | EQ-095 | 2 | Projectile, cut and pierce |
| Rigid helmet | EQ-096 | 1 | Impact, projectile (P) |
| Chemical protective suit | EQ-097 | 1 | Chemical and toxic; fire only if the entry says so (P) |
| Respirator | EQ-094 | 0 | Airborne toxins only, under the F13 exposure rule |

---

Source: [Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md) · blob `b53012a98ff445c5f74c07fd59cbfed689baa605`.

# F12B — Conditions, Area Effects and Vehicle Combat

Fictional tabletop reference. Companion to F12, F12A, F13 and F14. **Status: Approved by Jason 2026-11-30 (all judgment calls, as drafted); numbers still need playtesting.** Uses only D100 checks, the R03 ladder, the single D20 harm roll and the existing F12/F13 outcome ladders. No new dice, pools or tracks except the vehicle **Hull** pool in Section 4. Explosive and incendiary entries are abstract game classes: they carry no composition, construction or deployment detail and imply no real-world performance.

**Marking.** *(P)* marks a judgment call; Jason approved every (P) as drafted on 2026-11-30 (Section 5). The marker stays so playtests know which values were design choices.

Conditions, area effects and vehicle combat follow later in this file under F12B.

---

Source: [Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md) · blob `2801843d6f90430959f391f5f7266c59be762c06`.

# F12C — Minor NPCs, NPC Groups and Group Conflict

Optional GM-only simplification and larger-clash procedures are maintained in [NPCs](../Game%20Master/NPCs.md#f12c--minor-npcs-npc-groups-and-group-conflict). Ordinary F12 applies to player characters. No additional player-facing action or modifier is created.




---

## F12B — Conditions, area effects and vehicle records

**Approved 2026-11-30. Playtesting required.** Covers conditions, area effects and vehicle combat. The (P) markers identify approved judgment calls. The penalty order below carries the later author decision.

### 1. Conditions

A condition is a short-lived state with a fixed effect, a cause and an end. Conditions apply as ordinary situational modifiers: distinct conditions stack on the D100 target as R03 modifiers, the same condition never stacks with itself, and a target already below 1 is clamped to 1 only after all modifiers are summed. Injury penalties (F13) and stress bands (F14) remain separate and are not duplicated here. If summed penalties are below −40 the GM should rule the task infeasible.

**Penalty cap and evaluation order (author decision 2026-12-10; Quick Start, Casual and Standard presets).** Advanced and Simulation keep the existing cumulative penalties with no −30 cap (the −40 infeasibility rule above still applies); **Custom uses the −30 cap below unless the campaign records "no penalty cap" in its configuration record (U21-D07).** Those are the only two treatments; no other cap value may be set. In Quick Start, Casual and Standard, resolve in this order: (1) **Feasibility first.** Judge the situation on the *raw, uncapped* penalties; if the raw sum is below −40 (or the fiction makes the task impossible) the task is infeasible and no roll is made. The cap below never converts an infeasible situation into a roll. (2) **Cap.** Add the injury penalty (highest once), stress band penalty (highest once) and condition penalties; their combined modifier cannot be worse than **−30**. (3) **Difficulty.** Apply the R03 task difficulty separately, not counted toward the −30. (4) Add bonuses, clamp the target to 1–99 and roll. Worked case: raw injury −30, stress −20, condition −10 is −60, so the task is infeasible; raw injury −20, stress −10, condition −10 is −40 (not below −40), capped to −30, then difficulty applies.

| Condition | Effect | Ends |
|---|---|---|
| **Prone** | The prone character takes −10 on Close Combat attacks and DEX evasion. Attackers at engaged get +10 against them. Ranged attacks from far or beyond take −10 against a prone target (low profile). Cover rules apply normally. | Standing costs the movement allowance. Dropping prone is incidental and free. |
| **Dim light** | −10 on tasks that rely on sight. | When lighting improves. |
| **Dark** | −20 on tasks that rely on sight. | Light source, dawn, power restored. Matches hazard H-22. |
| **Blinded** | Sight-based tasks infeasible. Attacks need a known position by sound or contact and take −30; ranged attacks beyond near are infeasible. | Source sets duration; flash effects last until the end of the character's second turn after exposure. |
| **Deafened** | Hearing-dependent tasks infeasible; −10 to PER checks that rely on sound; cannot receive spoken orders unless seen. | Source sets duration. |
| **Dazed** | −10 to all checks and no reaction until the end of the character's next turn. | End of next turn. |
| **Burning** | At the start of each of the burning character's turns: one D20 environmental harm roll, Moderate profile, no degree bonus; armor counts only if it protects against fire and heat. | A main action to put it out: routine with water, sand or a smothering cloth in reach; otherwise one standard D100 Athletics check. Leaving the fire source alone does not end it. |
| **Held and Restrained** | As F12 grappling. | As F12. |
| **Suppressed** | −10 to attacks while pressure lasts. | As F12 (shooter's next turn). |
| **Exhausted** | Zero stamina blocks strenuous activity. | As F13. |
| **Helpless** | Cannot act or react; attacks against a helpless character at engaged range are **routine** (no attack roll), resolve as a standard success (degree bonus +0) and then roll harm normally. | Condition that caused helplessness ends. |
| **Unconscious** | Helpless, unaware, cannot perceive events. See below. | See below. |

**Unconscious and incapacitated (owner-approved 2026-12-15; playtest not yet verified).** F13 says to record consciousness separately; this is how:

- A character reduced to zero HP is **unconscious if unstable** (severe or critical injury, or an established life-threatening condition) and **conscious but incapacitated if stable**. Incapacitated characters cannot take ordinary actions but can speak a few words and perceive their surroundings.
- A character knocked out by a non-injury cause (gas, sedative, strangulation, a concussive effect the source declares) is unconscious for the duration the source sets.
- An unconscious character regains consciousness when stabilized and at least one hour has passed, or when HP is restored above zero, whichever comes first, and remains incapacitated at zero HP until recovery restores HP.
- An adjacent character can use a main action to wake a character put to sleep or stunned by a non-injury cause; this is routine unless a drug or poison is involved, in which case the exposure rules (F13) apply. Waking an unstable unconscious character needs stabilization first.
- Nonlethal intent still follows F12: noninjurious effects spend stamina, not HP, and "knocked out" by declaration alone is not a harm substitute.

### 2. Area effects (one rule)

An area effect is any source that harms or affects everyone in a region: an explosive, a fire burst, a flare, a gas release, a collapsing structure. Use this one procedure.

**Record.** Each effect has a *Profile* (Low to Extreme, or none for non-harm effects), a *Reach* (**Contained** = the origin's engaged band; **Wide** = engaged and near; **Massive** = engaged, near and far) and any *Rider* (a condition or fire).

**Procedure.**
1. Place the origin in a band. For a thrown or launched device, the placer makes one Athletics or Firearms check at the ordinary difficulty: on success it lands where intended; on failure the GM shifts the origin one band; on critical failure the GM chooses a worse spot, possibly the placer's own band. Timed effects trigger at the start of the placer's next turn; instant effects trigger when placed. Anyone may spend movement before a timed trigger.
2. Roll **one D20 once** for the whole effect: base harm 1–4, plus the Profile adjustment. This is the **effect total**.
3. Every character, NPC or object in Reach checks **one D100 evasion** (DEX, as a reaction; the usual one reaction per round). The difficulty is the GM's R03 choice, standard by default. Partial cover is +10 and substantial cover is +20 on this check (cover helps here instead of penalizing an attacker). Complete obstruction means the target is unaffected by the direct effect.
4. Outcome (the same ladder as F13 exposure): **strong or better**, no harm; **standard success**, half the effect total, rounded down; **failure**, the full effect total; **critical failure**, the full effect total and the GM may add a condition from Section 1 (no extra harm).
5. Distance: targets in the origin's band take the Profile as given. Each band farther lowers the Profile one step (Low steps to none). Apply this before halving.
6. Subtract armor once, only if it protects against the harm type (explosive and fire effects: Impact or Fire and heat as the entry says). No degree bonus on area effects.
7. Riders: a fire rider sets failing targets **Burning**; a flash rider and smoke rider resolve as in the table.

| Effect class | Profile | Reach | Rider |
|---|---|---|---|
| Flash and noise device | none | Wide | Strong+: unaffected. Standard: Dazed. Failure: Dazed, Blinded and Deafened. |
| Smoke or obscurant | none | Wide | Area becomes Dark for ten rounds; ordinary sight rules apply. |
| Fragmentation device | High | Wide | None. |
| Incendiary or fuel burst | High | Contained | Failure: Burning; the area becomes a fire hazard until it burns out. |
| Demolition charge | Extreme | Wide | Against vehicles and structures the effect total is doubled before armor. (P) |
| Hazard explosion (fuel fire, H-11) | High to Extreme by scale | GM sets | As the hazard entry. |
| Gas or toxin release | Per exposure | GM sets | Use the F13 exposure rule instead for intervals. |

Witnessing a large effect is a distinct pressure event for F14; the GM declares moderate (10) or high (20) intensity. This pack adds no stress rule of its own.

**Balance reference (approved source analysis; exact enumeration, not playtest).** Expected HP loss per exposed target at the origin (penetrating harm before any current-HP clamp; display rounded to two decimals, exact halves upward under CF-045):

| Evasion target | Low | Moderate | High | Extreme |
|---|---:|---:|---:|---:|
| 30, unarmored | 1.90 | 2.68 | 3.45 | 4.23 |
| 50, unarmored | 1.50 | 2.13 | 2.75 | 3.38 |
| 70, unarmored | 1.10 | 1.58 | 2.05 | 2.53 |
| 50, armor 2 | 0.38 | 0.75 | 1.31 | 1.88 |

An area effect is intentionally stronger than one attack against one defender (about 1.4 times a same-profile single attack at target 50), because everyone in Reach is exposed and it is rarely repeated.

### 3. Weapon-linked conditions

Called shots do not exist. The functional objective option (F12, −20) remains; Advanced and Simulation offer it and the table chooses whether to use it: shooting out a tire or an engine, binding hands, or blinding a lamp gives a temporary functional condition instead of extra harm. Vehicle-specific objectives are in Section 4.

### 4. Vehicle combat

Vehicles reuse the chase subsystem (F12), the collision hazard H-12 and the ordinary action economy. Vehicle Operation is the skill for driving; passengers use their own skills. Animals and riders use the animal's Health ([Hazards and Animals](../Game%20Master/Hazards%20and%20Animals.md)) and the same rules where applicable.

Cargo and passenger capacity is in the [vehicle cargo table](Travel%20and%20Environment.md#vehicle-cargo-capacity).

**Vehicle record.** A vehicle has a **Hull** pool (integer, like HP), a **Hull armor** 0–3 (against Projectile and Impact only), a **speed class** (Slow = Low, Urban = Moderate, Road = High, Highway = Extreme, used for collision harm), and whether it is **enclosed** or **open**.

| Vehicle | Catalogue | Hull | Hull armor | Top speed class | Cover |
|---|---|---:|---:|---|---|
| Bicycle | EQ-108 | 2 | 0 | Slow | Open |
| Electric bicycle | EQ-109 | 3 | 0 | Slow | Open |
| Motorcycle | EQ-110 | 6 | 0 | Road | Open |
| All-terrain vehicle | EQ-115 | 8 | 0 | Urban | Open |
| Passenger car | EQ-111 | 12 | 1 | Highway | Enclosed |
| Pickup truck | EQ-112 | 14 | 2 | Highway | Enclosed |
| Cargo van | EQ-113 | 14 | 2 | Road | Enclosed |
| Farm tractor | EQ-114 | 16 | 2 | Slow | Open |
| Rowboat or canoe | EQ-116 | 4 | 0 | Slow | Open |

All values are approved judgment calls (P), on the same 2–20 range as character HP.

**Driving.** Holding a course on a clear road is routine and uses the movement allowance. Maneuvering in a consequential situation (pursuit, evasion, ramming) uses the driver's main action. In a chase, the opposed check is the one F12 already defines. A vehicle two or more speed classes faster than the other keeps or breaks contact without rolling (routine); the slower vehicle cannot close at all.

**Which speed class applies?** For the two-class contact test, compare the vehicles' listed top speed classes when both can use those classes in the current scene. If terrain, route conditions, or another established limitation prevents this, the GM declares the feasible classes before resolving contact. For collisions, use the vehicle's current speed class under F12B. Journey rates do not determine combat classes. The damaged state below applies its driving penalty without automatically lowering the class.

**Example.** On an unrestricted route, a Highway passenger car (EQ-111) can break contact with an Urban all-terrain vehicle (EQ-115) without rolling. On a constrained route where the GM declares both vehicles limited to Urban, neither has the two-class advantage. Resolve a consequential contest under [Chases](#chases-existing-subsystem-d100).

**Hull states.** At half Hull or less the vehicle is **damaged**: −10 to Vehicle Operation. At zero Hull it is **disabled**: on the ground it coasts to a stop within the round and the chase ends; expanded air/water classes use the fictional interruption rule in [F19E](Travel%20and%20Environment.md#f19e--expanded-vehicle-classes-and-journeys-od-30). Repair uses F21 and Mechanics. Wrecked (not repairable by ordinary means) is a GM judgment for demolition and fire. Hull recovers only through repair.

**Shooting from a vehicle.** A passenger attacks with their weapon at −20 from a moving vehicle (−10 if the vehicle is Slow, no penalty if stationary). The driver cannot make a ranged attack from a moving vehicle with a two-handed weapon; a one-handed weapon takes the same penalty and costs the driver's main action. (P)

**Attacking a vehicle.** The vehicle is a large object: attack difficulty is favorable (+10) at near and standard at far. **At engaged range (Proposed 2026-12-13, playtest required):** use the near value, +10. A moving vehicle's driver may use the reaction on Vehicle Operation as the defense check. On a hit, roll harm normally; subtract Hull armor if the damage is Projectile or Impact; the result reduces Hull. Occupants are *not* harmed by an attack on the vehicle itself; an attack aimed at occupants takes the cover rule: partial cover (−10) for enclosed vehicles, none for open. A functional-objective attack (−20) can disable wheels, an engine or steering instead of dealing Hull harm. (P)

**Ramming and collisions.** At engaged range a driver may use a main action to ram or sideswipe: opposed Vehicle Operation against the defender's reaction. The attacker wins on the ordinary rule. Collisions and crashes (losing control after a critical failure, a ram, hitting an obstacle) resolve with the F12 environmental harm procedure:

1. **Profile by speed class:** Slow Low, Urban Moderate, Road High, Highway Extreme (H-12). A sideswipe or same-direction ram uses one class lower (minimum Low); a head-on or fixed-obstacle collision uses the current class.
2. Roll **one D20** for the whole collision. Each vehicle takes the profile result against its Hull, minus Hull armor. If one vehicle's Hull exceeds the other's by 6 or more, the smaller vehicle takes +1 profile step (maximum Extreme) and the larger takes −1 (minimum Low). (P)
3. **Occupants** take the same result: enclosed vehicle, one profile step lower (minimum Low); open vehicle, the full result. Worn armor does not mitigate a collision (F13 falls rule). No evasion check, no degree bonus.
4. Fuel fire after a severe collision is the GM's call under hazard H-11 and then uses Section 2.

Vehicle damage never double-counts: harm to Hull and harm to occupants are separate events from one roll.

Area effects and these vehicle procedures were recovered 2026-12-13 from [F12B](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md); approved 2026-11-30, playtest required.


---

## Grappling and restraint (streamlined)

At engaged range, a character may use their **main action** to grab an opponent instead of inflicting harm. Resolve a Close Combat D100 check against the defender's eligible declared reaction (Close Combat or DEX evasion), using the ordinary opposed-check rules. If the defender cannot react, use the ordinary Close Combat check. An attacker who succeeds and strictly wins establishes a **hold**; otherwise no hold is established. Contextual attribute adjustments and assistance use the existing resolution rules, not special grapple bonuses.

A **held** character cannot move away from the holder, but may still act and defend when fictionally feasible. The holder must keep contact and has a hand or equivalent occupied; either participant becoming unable to maintain the hold ends it. A holder can release the hold at any time. Do not add an automatic penalty to all of the held character's checks or a new condition track.

To **escape**, the held character spends a main action on Close Combat or an applicable Athletics check opposed by the holder's Close Combat. Use normal success-category and margin comparison; ties leave the hold in place. A holder may spend a later main action attempting to **restrain** the target, resolved as another ordinary opposed Close Combat check. On a win, the target is restrained: they cannot move freely or take actions requiring free limbs, but can attempt escape using the same opposed procedure when feasible. No automatic −20 escape penalty or blanket loss of reactions; the GM determines what actions remain physically feasible.

Applying rope or other restraints to a cooperative or incapacitated target is routine when circumstances permit. Escaping a secured physical restraint uses the existing skill and extended-task rules when uncertain; the GM sets difficulty and time from the fictional situation, without a grapple-specific progress pool. Striking a held character uses normal attack, defense, and D20 harm rules; a hold does not automatically cause damage. No new dice, free attacks, or mandatory repeated maintenance rolls.

## Chases (existing subsystem, D100)

Use engaged, near, far and out-of-reach bands. Set the initial band from the fiction. In each consequential chase round, quarry and pursuer each make **one D100 opposed check**: Athletics on foot, Vehicle Operation in vehicles, or the appropriate riding skill for mounts. Compare using the normal opposed-check procedure. Quarry wins: move one band farther apart; pursuer wins: move one band closer; tie or both fail: no change. At out of reach, the quarry escapes for now. At engaged, the pursuer can attempt a grab or attack on a subsequent turn under the usual action economy.

**Vehicle pursuit timing.** For a contested pursuit, each driver commits their main action to pursuit or evasion on their own turn. Resolve the opposed pursuit check once, when the second driver commits, using the conditions and modifiers in effect at that moment. Resolve intervening passenger actions and other legal events normally. If the pursuit ends before the second commitment, do not roll. This includes a vehicle becoming disabled or a driver abandoning the pursuit. A spent main action is never refunded. This contest costs each driver one main action and grants no extra action, movement allowance or reaction. Use the contact rule in F12B for automatic outcomes.

Apply ordinary terrain, assistance, movement and feasibility rules. An overwhelmingly faster participant may make pursuit routine or impossible without rolling. If the quarry breaks line of sight at far, they may attempt an ordinary opposed Stealth versus Search or applicable perception check to escape. Do not add a chase-specific speed bonus, stamina cost per round, obstacle die or progress track. Longer pursuit uses the existing time, fatigue and travel rules. A chase causes **no automatic damage**; collisions or falls, if they occur, use the D20 environmental harm procedure.
