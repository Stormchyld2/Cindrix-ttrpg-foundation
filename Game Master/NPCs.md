# NPC archetypes — 12 archetypes at three tiers, 36 baseline profiles

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](../Rules%20and%20Mechanics/Game%20Foundations.md#block-3-glossary-supplement-p).

Status: **Approved by Jason 2026-11-25 (format and content direction); OD-31 approves the 36 existing numeric profiles as GM working defaults. Calibration remains provisional pending F36; no human playtesting has taken place.** Owning book: GM Handbook (adversaries and NPCs), reused by Zero Day, Signal Lost and Dead Zone. Generated from the formulas below; if the formulas change, regenerate.

## How NPC profiles work
NPCs use the same rules as player characters: seven attributes, the Section 3.4 derived statistics, general skills, and Chapter 2 resolution. There is no separate NPC advancement or combat system. NPCs fight, take harm and recover with Section 4 as written.

- **Attributes** total 350 like a player character and do not change by tier.
- **Derived statistics** use the Section 3.4 formulas: Health = max(1, floor((STR+CON)/10)); Stamina = floor((CON+WIL)/2); Resilience = floor((WIL+CON)/2); Initiative = floor((DEX+PER)/2); Movement index = floor((STR+DEX+CON)/3) with walking distance max(1, floor(M/5)) m per round; Carry = STR × 0.5 kg; Recovery = floor((2×CON+WIL)/3).
- **Skills.** Each archetype has five general skills. Tier sets the **lead skill's final target**: Novice 30, Competent 50, Expert 70. The four supporting skills sit 15 below the lead (minimum 15). Targets are shown as final effective targets (half the governing attribute’s Base rounded down, plus bonuses, including any competency modifier) for table speed. A GM who wants a full build can rebuild them with the normal procedure; the totals are guidance, not a rule that overrides creation.
- **Tiers** describe training and experience, not toughness: Novice (new or casual), Competent (established), Expert (recognized specialist). Higher tiers are not harder to hurt.
- **Harm and armor.** Harm uses Section 4.2 profiles. Armor is only what the gear supplies (0–3). Weapon harm depends on the kit the GM gives, per the equipment rules.
- **Disposition** is a starting default (nonhostile, variable or hostile). Any NPC can be befriended, bribed, scared or turned, using the social rules. Nothing here forces hostility.
- **Profile adaptation.** Archetypes appear in every campaign profile with different roles and gear. A native NPC of the profile has no deficit. An NPC trained in an earlier profile and placed in a later one uses the existing deficit table (Section 5.3): where the campaign records a contextual deficit for an archetype, it is the later-profile points subtracted from that skill for unfamiliar applications. The source game's per-archetype adaptation entries and deficit values (its SL and DZ values) are archived in the [Blackbox reference configuration](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md). Only the largest relevant penalty applies to one check.
- **Record ID** NPC-nn-N, -C or -E (Novice, Competent, Expert).

## NPC-01 Civilian
**Attributes** STR 45, CON 50, DEX 50, INT 50, PER 50, WIL 55, PRE 50 (total 350). **Derived:** Health 9, Stamina 52, Resilience 52, Initiative 50, Movement index 48 (walk 9 m/round), Carry 49 lb 9 oz, Recovery 51.  
**Disposition:** Nonhostile. **Role:** Ordinary resident: neighbour, shopkeeper, bystander, witness. Wants safety and normal life.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Persuasion (lead) | 30 | 50 | 70 |
| Search | 15 | 35 | 55 |
| Streetwise | 15 | 35 | 55 |
| Resource Management | 15 | 35 | 55 |
| Vehicle Operation | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-02 Emergency volunteer
**Attributes** STR 50, CON 55, DEX 50, INT 45, PER 50, WIL 55, PRE 45 (total 350). **Derived:** Health 10, Stamina 55, Resilience 55, Initiative 50, Movement index 51 (walk 10 m/round), Carry 55 lb 1 oz, Recovery 55.  
**Disposition:** Nonhostile ally. **Role:** Community responder or warden. Wants people kept safe.  
**Harm and armor:** Armor 0–1 (protective clothing); unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Communications (lead) | 30 | 50 | 70 |
| Endurance | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Resource Management | 15 | 35 | 55 |
| Athletics | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-03 Security guard
**Attributes** STR 55, CON 55, DEX 50, INT 40, PER 55, WIL 50, PRE 45 (total 350). **Derived:** Health 11, Stamina 52, Resilience 52, Initiative 52, Movement index 53 (walk 10 m/round), Carry 60 lb 10 oz, Recovery 53.  
**Disposition:** Variable. **Role:** Hired site guard. Wants to keep the job and avoid trouble; follows the employer.  
**Harm and armor:** Armor 0–1; light or moderate harm if armed (Moderate profile or High profile per kit).

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Search (lead) | 30 | 50 | 70 |
| Surveillance | 15 | 35 | 55 |
| Close Combat | 15 | 35 | 55 |
| Persuasion | 15 | 35 | 55 |
| Communications | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-04 Law enforcement officer
**Attributes** STR 50, CON 50, DEX 50, INT 45, PER 55, WIL 50, PRE 50 (total 350). **Derived:** Health 10, Stamina 50, Resilience 50, Initiative 52, Movement index 50 (walk 10 m/round), Carry 55 lb 1 oz, Recovery 50.  
**Disposition:** Variable. **Role:** Public officer with limited local authority. Wants order and procedure; authority depends on whether institutions still function.  
**Harm and armor:** Armor 1; harm by kit (Moderate–High profile).

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Search (lead) | 30 | 50 | 70 |
| Persuasion | 15 | 35 | 55 |
| Surveillance | 15 | 35 | 55 |
| Vehicle Operation | 15 | 35 | 55 |
| Firearms | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-05 Technician
**Attributes** STR 40, CON 45, DEX 55, INT 65, PER 55, WIL 45, PRE 45 (total 350). **Derived:** Health 8, Stamina 45, Resilience 45, Initiative 55, Movement index 46 (walk 9 m/round), Carry 44 lb 1 oz, Recovery 45.  
**Disposition:** Nonhostile expert. **Role:** Radio, network or systems technician. Wants the system working; may blow the whistle on faults.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Electronics (lead) | 30 | 50 | 70 |
| Computing | 15 | 35 | 55 |
| Communications | 15 | 35 | 55 |
| Mechanics | 15 | 35 | 55 |
| Research | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-06 Tradesperson
**Attributes** STR 55, CON 55, DEX 60, INT 50, PER 45, WIL 45, PRE 40 (total 350). **Derived:** Health 11, Stamina 50, Resilience 50, Initiative 52, Movement index 56 (walk 11 m/round), Carry 60 lb 10 oz, Recovery 51.  
**Disposition:** Nonhostile ally. **Role:** Mechanic, welder, electrician or builder. Wants fair work and materials.  
**Harm and armor:** Armor 0; improvised tool harm Moderate profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Mechanics (lead) | 30 | 50 | 70 |
| Construction | 15 | 35 | 55 |
| Crafting | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Resource Management | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-07 Medic
**Attributes** STR 40, CON 50, DEX 50, INT 65, PER 55, WIL 55, PRE 35 (total 350). **Derived:** Health 9, Stamina 52, Resilience 52, Initiative 52, Movement index 46 (walk 9 m/round), Carry 44 lb 1 oz, Recovery 51.  
**Disposition:** Nonhostile ally. **Role:** Clinician or paramedic. Wants patients safe; needs supplies.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Medicine (lead) | 30 | 50 | 70 |
| Science | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Persuasion | 15 | 35 | 55 |
| Endurance | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-08 Community leader
**Attributes** STR 40, CON 50, DEX 40, INT 50, PER 50, WIL 60, PRE 60 (total 350). **Derived:** Health 9, Stamina 55, Resilience 55, Initiative 45, Movement index 43 (walk 8 m/round), Carry 44 lb 1 oz, Recovery 53.  
**Disposition:** Variable. **Role:** Official, manager or elder. Wants a stable community; bargains hard.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Leadership (lead) | 30 | 50 | 70 |
| Persuasion | 15 | 35 | 55 |
| Resource Management | 15 | 35 | 55 |
| Research | 15 | 35 | 55 |
| Streetwise | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-09 Informant or fixer
**Attributes** STR 40, CON 45, DEX 50, INT 50, PER 60, WIL 45, PRE 60 (total 350). **Derived:** Health 8, Stamina 45, Resilience 45, Initiative 55, Movement index 45 (walk 9 m/round), Carry 44 lb 1 oz, Recovery 45.  
**Disposition:** Variable. **Role:** Broker of information, favors and goods. Wants advantage and protection.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Streetwise (lead) | 30 | 50 | 70 |
| Deception | 15 | 35 | 55 |
| Persuasion | 15 | 35 | 55 |
| Stealth | 15 | 35 | 55 |
| Surveillance | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-10 Scavenger
**Attributes** STR 55, CON 55, DEX 55, INT 40, PER 60, WIL 50, PRE 35 (total 350). **Derived:** Health 11, Stamina 52, Resilience 52, Initiative 57, Movement index 55 (walk 11 m/round), Carry 60 lb 10 oz, Recovery 53.  
**Disposition:** Variable. **Role:** Salvager or explorer. Wants useful goods; wary of strangers.  
**Harm and armor:** Armor 0–1; improvised weapon Moderate profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Scavenging (lead) | 30 | 50 | 70 |
| Survival | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Navigation | 15 | 35 | 55 |
| Stealth | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-11 Raider
**Attributes** STR 60, CON 55, DEX 55, INT 35, PER 50, WIL 50, PRE 45 (total 350). **Derived:** Health 11, Stamina 52, Resilience 52, Initiative 52, Movement index 56 (walk 11 m/round), Carry 66 lb 2 oz, Recovery 53.  
**Disposition:** Hostile or variable. **Role:** Armed opportunist. Wants goods and leverage; can be bought off, bluffed or avoided.  
**Harm and armor:** Armor 1; harm by kit (Moderate–High profile).

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Intimidation (lead) | 30 | 50 | 70 |
| Survival | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Close Combat | 15 | 35 | 55 |
| Stealth | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*

## NPC-12 Researcher
**Attributes** STR 35, CON 40, DEX 45, INT 70, PER 55, WIL 55, PRE 50 (total 350). **Derived:** Health 7, Stamina 47, Resilience 47, Initiative 50, Movement index 40 (walk 8 m/round), Carry 38 lb 9 oz, Recovery 45.  
**Disposition:** Nonhostile expert. **Role:** Academic or analyst. Wants evidence and data; reluctant in danger.  
**Harm and armor:** Armor 0; unarmed Low profile.

| Skill | Novice | Competent | Expert |
|---|---:|---:|---:|
| Research (lead) | 30 | 50 | 70 |
| Science | 15 | 35 | 55 |
| Computing | 15 | 35 | 55 |
| Search | 15 | 35 | 55 |
| Persuasion | 15 | 35 | 55 |

*Profile adaptation entry of this archetype relocated intact to the [Blackbox reference configuration: NPC setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md) (CF-043). A campaign records its own profile roles, gear and any contextual deficits for this archetype in this format.*


---

# GM-05 — NPC Quick-Build and Archetype Reference
**Status:** Working GM aid; archetype numeric balance remains untested by independent human play.

## Fast NPC preparation — use existing archetypes
1. Pick a **role, motive, disposition and desired outcome**; hostility is not mandatory.
2. Select the matching archetype from the **12 existing NPC families** in NPC archetypes.
3. Select **Novice / Competent / Expert** skill tier; use the actual archetype's listed attributes, derived values and skill targets.
4. Give only fictionally available equipment, harm profile and armor. Record a nonviolent resolution or withdrawal option.
5. If an NPC trained in a prior profile uses unfamiliar methods of a later profile (reference configuration: BP-trained NPC, SL/DZ methods), apply the **archetype's recorded contextual deficit** (none where the campaign records none), never a blanket penalty to native NPCs of the later profile.

## Existing tier reference (not a new NPC level system)
| Tier | Lead skill final target | Four supporting skill targets |
|---|---:|---:|
| Novice | 30 | 15 |
| Competent | 50 | 35 |
| Expert | 70 | 55 |

All archetype attributes total **350**; tier changes skill effectiveness, **not toughness**. Use the existing full archetype records when derived stats or skill names matter.

## Archetype index
| ID | Archetype | Typical lead skill | Usual initial disposition |
|---|---|---|---|
| NPC-01 | Civilian | Persuasion | Nonhostile |
| NPC-02 | Emergency volunteer | Communications | Nonhostile ally |
| NPC-03 | Security guard | Search | Variable |
| NPC-04 | Law enforcement officer | Search | Variable |
| NPC-05 | Technician | Electronics | Nonhostile expert |
| NPC-06 | Tradesperson | Mechanics | Nonhostile ally |
| NPC-07 | Medic | Medicine | Nonhostile ally |
| NPC-08 | Community leader | Leadership | Variable |
| NPC-09 | Informant or fixer | Streetwise | Variable |
| NPC-10 | Scavenger | Scavenging | Variable |
| NPC-11 | Raider | Intimidation | Hostile or variable |
| NPC-12 | Researcher | Research | Nonhostile expert |

## Derived stats — when a full NPC record is required
**Restatement (owner confirmation C-3, 2026-12-25, CF-307).** These formulas restate the derived statistics owned by [Attributes](../Rules%20and%20Mechanics/Attributes.md) and [Character Creation](../Rules%20and%20Mechanics/Character%20Creation.md); those rules remain authoritative and govern if this table ever differs.

| Stat | Formula |
|---|---|
| Health | max(1, floor((STR+CON)/10)) |
| Stamina | floor((CON+WIL)/2) |
| Resilience | floor((WIL+CON)/2) |
| Initiative | floor((DEX+PER)/2) |
| Movement index | floor((STR+DEX+CON)/3) |
| Walk per 6-second movement interval | max(1, floor(movement index/5)) metres if mobile |
| Base reference carry | STR × 1.10231 lb, rounded down to the ounce; apply F17A Athletics adjustment for total capacity |
| Recovery index | floor((2×CON+WIL)/3) |

## Ready example — NPC-03 security guard
Use the **existing** NPC-03 record: STR55 CON55 DEX50 INT40 PER55 WIL50 PRE45; Health11, Stamina52, Resilience52, Initiative52, Movement index53 (walk10m/round), base carry60 lb 10 oz (before F17A Athletics adjustment), Recovery53. **Competent** lead Search50; Surveillance, Close Combat, Persuasion and Communications each35. Variable disposition; wants to keep employment and avoid trouble. Armor0–1 only when supplied by actual kit. May negotiate or withdraw. These are existing archetype values, **not** a newly generated opponent.

## Printable NPC card
**Retained for traceability (owner confirmation C-4, 2026-12-25, CF-307).** The production template is the [NPC Statistics Record](../Templates/NPC-STATISTICS-RECORD.md); this card is the historical GM aid and is superseded for production use by that template. It is preserved unchanged.

| Field | Entry |
|---|---|
| Name / ID / archetype / tier | __________________________ |
| Profile / role / location | __________________________ |
| Motive / boundary / leverage | __________________________ |
| Disposition / likely reaction | __________________________ |
| Lead and support skill targets | __________________________ |
| HP / Stamina / Resilience / Initiative | __________________________ |
| Equipment / armor / harm profile | __________________________ |
| Awareness / range / condition | __________________________ |
| Negotiation, exit or surrender option | __________________________ |
| Consequence / follow-up | __________________________ |

**GM boundary:** No challenge rating, encounter-level math that changes resolution, automatic aggression or separate NPC progression. OD-30 GM-02A supplies the optional danger-preparation benchmark; GM-05A supplies generic builds. Use F11–F14 for actions, harm, conditions and stress. Existing archetypes are a prep aid, not a restriction on character concepts.

**Off-screen activity (U19-10).** An NPC with a live goal that could matter to the party may act between scenes with their own time, means and skills. Follow [People acting on their own](../Rules%20and%20Mechanics/World%20Simulation.md#people-acting-on-their-own-u19-10); no separate turn, score or progression is used.



---

# Restricted GM reference — Combat

Source: [Combat.md](../Rules%20and%20Mechanics/Combat.md) (source lines 227–317 at the import baseline). OD-31: this GM-only F12C section is the controlling procedure; the former player file retains a navigation pointer.

**GM ONLY — BEGIN**

# F12C — Minor NPCs, NPC Groups and Group Conflict

Fictional tabletop reference. Companion to F12, F12A, F12B and F23. **Status: Optional, owner-approved Block 4 decisions on Minor NPCs and NPC Groups; playtest required.** Stage 1 owner approval retains the existing optional force-clash numerical values without expansion; balance remains subject to playtesting. Mass combat and sieges beyond the force clash are written in [Mass Conflict and Sieges](../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) (E13-M1, module E13-MASS). Historical references to the former terms refer to the same mechanics. F12 deliberately has no numeric multiple-opponent bonus, and this file keeps that. It gives the GM two speed tools for opposition eligible under F12C and E10.4 whose individual records are not needed (**minor NPCs** and **NPC Groups**) and one optional abstraction for larger clashes (**forces**). Combat stays one D100 check, one D20 harm roll and one reaction per round. No new die is added.

**Marking.** *(P)* marks a new number or judgment call; section 6 lists them.

## 1. Minor NPCs *(P)*

A **minor NPC** is a character-built NPC (a person in the game's own terms, built from the NPC archetype tiers rather than a creature record) that the GM designates, whose role in the current encounter warrants simplified resolution: an unnamed guard, a hired opponent or a frightened person caught up in the conflict. A minor NPC is built like any NPC (Novice tier, [NPC archetypes](../Game%20Master/NPCs.md#gm-05--npc-quick-build-and-archetype-reference)). Only two things differ:

- **One-hit rule.** The first time a minor NPC takes harm after armor (1 or more), it is **out of the fight**. It is not necessarily dead: it falls, flees, surrenders, or is incapacitated. Roll no HP. The GM decides which, from the fiction and the harm profile.
- **No heroics.** Simplified resolution concerns the immediate encounter, not the person's motives or agency: if half or more of their group are down, remaining minor NPCs may flee or surrender (GM's call, not a roll).

Named NPCs, rivals and anyone the story cares about are never minor NPCs. The GM may switch a Minor NPC to a full NPC record whenever their role warrants it.


The minor NPC simplification is available in every preset at GM discretion; group and force procedures remain optional. Mass combat and siege warfare are the optional extension of the force clash in [Mass Conflict and Sieges](../Rules%20and%20Mechanics/Mass%20Conflict%20and%20Sieges.md) (E13-M1); no other mass combat system exists.

---


## F12C — Optional group procedures

## 2. NPC Groups *(P)*

A **NPC Group** is a group of identical minor NPCs the GM runs as one participant (F11 already lets the GM roll once for a group, with one initiative slot). A NPC Group is **2 to 8 minor NPCs**.

**NPC Group attack.** Each round the NPC Group makes **one D100 check per distinct target**. The target's single reaction applies to that check as usual (F12: one reaction per round). The result sets how many minor NPCs land a hit:

| Result of the NPC Group's check | Minor NPCs who hit |
|---|---:|
| Failure, or the target wins | 0 |
| Standard success (attacker strictly wins) | 1 |
| Strong success | 2 |
| Exceptional success | 3 |
| Critical success | 4 |

The number of hits is capped by the number of minor NPCs who can reach the target (positions around the target; the GM sets this, **4** by default for an open space) and by the NPC Group's current size. **Each hit rolls its own D20 harm** with the minor NPCs' weapon profile, armor and degree (the NPC Group's category sets the degree bonus for the first hit only; later hits use standard degree +0). Armor applies once per hit as usual.

**Multiple targets.** Apply reach and current group-size limits separately to each distinct target. A group member who is eligible against multiple targets may contribute to each applicable target resolution under the group abstraction. Group membership alone does not grant an assistance bonus.

**Example.** Two identical minor NPCs can both reach each of two targets. The group makes one check per target. If both checks win with strong success, each target takes two hits, four in all. Only the first hit against each target gets the degree bonus. Neither member grants +5 for belonging to the group.

**Why this is not a bonus.** The NPC Group does not get a numeric bonus to hit. It gets *more chances to land harm when it wins*, in proportion to its size, and a defender's single reaction still opposes it. A single defender facing four minor NPCs faces the same attack check as one minor NPC but a larger expected harm result.

**NPC Group attrition.** When the NPC Group takes harm, each hit that gets through removes **one minor NPC** (one-hit rule). Area effects (F12B section 2) remove any minor NPC inside the area on a hit. Suppress (F12) pins an NPC Group like any group.

**Mixed groups.** A mixed group may be divided into NPC Groups by relevant equipment or capabilities. A named NPC leader acts separately.

## 3. Defending against an NPC Group
**Classification (owner decision C-5, 2026-12-25, CF-307).** Compared clause by clause with the F12C group procedure, F12 and the Block 4 decisions ([C-5 NPC Group Defense Comparison](../Validation/Release%20Acceptance/Closing%20Package%202%20Evidence/C-5%20NPC%20Group%20Defense%20Comparison.md)); the passage creates no defense mechanic and is Approved procedure applying the Provisional working numbers of F12C.


A target facing an NPC Group has the usual options: evade, use cover, retreat, parley, or use the environment. Numbers matter: a lone character in the open facing six minor NPCs is in real danger and the GM should signal it clearly before it escalates (a warning of intent, a visible group). Surrender and withdrawal are legitimate (F12). A group of minor NPCs will often break before the characters do.

## 4. Group conflict at scale: forces *(optional)* *(P)*

For events larger than a scene (a settlement defense, a convoy ambush, a standoff between two groups), the GM may run the clash with **forces** instead of individuals. This is not a mass-combat game; it is a way to resolve what happens when many people on each side are fighting while the player characters do something that matters.

**Force rating** (a whole number 1 to 5):

| Rating | Rough size (people) | Example |
|---:|---|---|
| 1 | 4 to 8 | A patrol, a work crew |
| 2 | 9 to 20 | A guard post, a raiding party |
| 3 | 21 to 50 | A small militia, a convoy escort |
| 4 | 51 to 120 | A town's defense |
| 5 | 121 or more | A large faction's field force |

**A clash round** (about a minute to a quarter hour, as the fiction sets):

1. **Each side's leader makes one opposed D100 check** using **Leadership** (or Resource Management for a logistics-driven clash). Apply distinct R03 modifiers:
   - **Rating difference:** +10 per step for the larger force, up to **±30**.
   - **Ground:** cover, high ground or a prepared position ±10 or ±20.
   - **Supply and morale:** well supplied or fresh +10; short or exhausted −10.
   - **Surprise:** the surprising side +10 for the first round only.
   - Player-character actions in the scene (see 3 below) can add up to **+10** in total.
2. **Compare** with the normal opposed procedure (category then margin, ties no change). The winner inflicts losses. Where the table says "margin", it means the winner's margin over the loser's: each side's signed margin is its final target minus its natural D100 roll (M = T − r, owner-confirmed 2026-12-25, CF-307; see [Resolution](../Rules%20and%20Mechanics/Resolution.md)), and the winner's margin over the loser's is the difference of the two. A winner whose category is Failure inflicts no loss:

| Winner's category | Loser's force |
|---|---|
| Standard | −1 rating *(minimum 0)* only if the margin is 20 or more; otherwise position shifts |
| Strong | −1 rating |
| Exceptional | −1 rating and the loser must withdraw or surrender |
| Critical | −2 ratings |

3. **Player characters** are not abstracted. Between clash rounds the GM runs their scenes at personal scale (F12) or as an F15A-style task. A success in one of those scenes gives the leader up to **+10** on the next clash check; a failure can give up to **−10**. Characters in the thick of it take harm from the scene's hazards, not from the force clash.
4. **Rating 0** means the force is routed or destroyed. It can regroup after a recovery period (F24).

Force clashes are a story tool for the GM to decide *who wins and what it costs* when the answer should depend partly on what the characters did. They never replace the characters' own scenes.

A force is assessed for threat **descriptively** with the six prompts of [Game Master Rules E17.1 and E17.9](Game%20Master%20Rules.md#e179-the-final-threat-check-e17-m2-d01-e17-m2-d02-binding-clarification-32); it stays outside the GM-02A budget and its rating is never read as a threat rating.

## 5. Quick reference

| Situation | Tool |
|---|---|
| A few character-built (person) opponents using simplified records | Minor NPCs: first harm takes them out |
| A crowd of up to 8 the same | NPC Group: one check per target; strong or better can hit twice or more |
| A settlement or convoy clash | Forces: leader's opposed check, ratings fall |
| A named opponent | Full NPC; no one-hit rule |

## 6. Judgment-call register

1. One-hit rule for minor NPCs (any harm after armor takes the minor NPC out).
2. NPC Group size 2 to 8; one check per target; hits by category 1, 2, 3, 4; default positions 4.
3. Degree bonus applied to the first hit only.
4. Force ratings 1 to 5 with size bands.
5. Clash round: opposed Leadership or Resource Management; ±30 cap from rating difference; ground ±10 or ±20; supply ±10; surprise +10; character actions ±10 total.
6. Losses by category (standard needs margin 20 or more to cost a rating).

Items 4–6 are retained as approved for provisional tabletop use during publication readiness; approval does not constitute balance validation. No numerical changes were made.

**GM ONLY — END**

---

## GM-05A — Generic actor and creature quick builds (OD-30)

**Owner-approved working calibration; F36 required.** Use for new generic NPCs and fictional creatures only. Existing 36 named archetype defaults are owner-approved provisional working defaults and numerically unchanged; no new creature progression or setting canon. Record seven attributes in order STR CON DEX INT PER WIL PRE, all 15–80. A human generalist uses the 350-point baseline; a creature's totals are not a character-creation budget. A template is a fictional profile, not a real animal statistic.

| Template | STR | CON | DEX | INT | PER | WIL | PRE | Lead target | Support target |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| General adult NPC | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 35 |
| Small elusive creature | 20 | 30 | 70 | 25 | 65 | 40 | 25 | 50 | 35 |
| Medium active creature | 50 | 50 | 60 | 25 | 60 | 50 | 25 | 55 | 40 |
| Large powerful creature | 75 | 70 | 35 | 25 | 50 | 50 | 30 | 60 | 45 |

Choose one lead and up to four support skills by plausible capabilities (e.g. Close Combat, Athletics, Search, Stealth, Survival). The displayed targets are complete baseline skill targets, not bonuses; no stacking with preset competency values. To create a full record, separate Base-derived skill and learned allocation, select eligible competency and apply the normal target formula; never add the quick-build target again. Use normal attributes for raw checks, ordinary governing attribute for an applicable skill, and existing modifiers/clamp. For skills outside the chosen lead/support set, use the ordinary half-governing-Base skill foundation (floor), plus only actual learned bonuses and eligible competency if recorded; no automatic skill allocation. A capability remains impossible if anatomy, knowledge, access or context prevents it. Non-sapient creatures need not possess human competencies, language, equipment or social authority.

Derive HP, stamina, resilience, initiative, movement and recovery by F06/common rules. Examples (HP/stamina/resilience/initiative/movement index/walk metres per round/recovery): adult 10/50/50/50/50/10/50; small 5/35/35/67/40/8/33; medium 10/50/50/60/53/10/50; large 14/60/60/42/60/12/63. Assign no automatic armor. Existing appropriate harm profile is selected from F12 by fictional capability (default Low for small, Moderate for medium or large natural attacks; no weapon or extra harm by size alone). Use existing cover, harm, armor and condition rules, and recorded gear. Larger or supernatural creatures outside these bounds require setting-specific approval, not extrapolation. No automatic hostility or special action count. Record motive, habitat/context, awareness, feasible movement, current HP/stamina, action capability, attack/defense targets, retreat threshold as narrative, and interaction possibilities; check GM-02A before play. Animal travel uses F19A approved animal records, not these encounter templates.

**Worked check:** medium creature with Close Combat target 55, one viable attack, counts 2 budget weight; ordinary D100, damage under F12, no separate creature die.

Source: [Blackbox tabletop OD-30](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/46ddcc41ba676cdf3f78d9ea7015c11f6630ed33), owner-authorized universal synchronization, 2026-12-18; F36 pending.


---

# E10-M1 — Creature and adversary record, groups and morale

**Status.** E10-M1 was implemented 2026-12-24, independently verified by Atlas (corrections at `c246b0e`) and **formally accepted by the owner (CF-218)**. E10-M2 (special abilities and scaling above 100, sections E10.10 to E10.15) was implemented on 2026-12-24 under CF-211 and CF-212, independently verified by Atlas and **formally accepted by the owner on 2026-12-25 (CF-220).** Authority: owner decisions E10-M1-D01 to D03 (Option A each) of the [Wave 3 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E04-E10-E16-Wave-3-Consolidated-Owner-Decision-Package.md), binding clarifications 7 and 8, and the approved research decision RD-004 (topics 43 to 47), approved 2026-12-24 23:20Z and recorded as CF-172. It extends GM-05, GM-05A and F12C above: **it replaces none of them and changes no number in them.** Dependency met: E01-M1 (accepted). Scaling of attributes above 100 belongs to E10-M2 and is **not** developed here. Calibration and playtesting are outstanding.

**Principles.** One resolution engine. **Documentation tier never determines combat strength.** No new die, pool, level, statistic, tracker, action category or action exception. Players see only observable facts.

## E10.1 Record tiers (RD-004, topic 43)

| Tier | Existing basis | Bookkeeping |
|---|---|---|
| **Minor** | The minor NPC of F12C section 1 (one-hit rule) | Name or description, immediate purpose, relevant capabilities, any necessary condition. No full sheet |
| **Supporting** | An existing archetype and tier record (GM-05) or a GM-05A quick build | Identity, motives, relevant attributes, skills, equipment, applicable derived statistics, relationships, persistent conditions |
| **Major** | A full character record where its mechanical involvement justifies it | Full record, resources, relationships, persistent state |

Records are **expandable during play**: a minor NPC who becomes important is developed into a supporting or major record **without discarding established characteristics, relationships, injuries or outcomes.** Not every NPC needs seven fully allocated attributes or an occupation; record only what is relevant. An ancient predator may have a compact record and an ordinary merchant a detailed one.

## E10.2 The creature record

A creature is built with the **existing quick builds** (GM-05A: General adult, Small elusive, Medium active and Large powerful templates, and the animal records AN-01 to AN-12) within **current limits**, and its **species, size and physiology are the E01 profile** ([Species and Physiology](../Rules%20and%20Mechanics/Species%20and%20Physiology.md)) where a game defines one. The record states, only where relevant:

| Item | Content |
|---|---|
| Concept and role | What it is; one of the nine descriptive roles of section E10.3 if used |
| Tier | Section E10.1 |
| Attributes and derived statistics | By the existing formulas (Health, Stamina, Resilience, Initiative, Movement, Recovery) |
| Natural attacks | Under the E01 natural-attack rule: an attack, **never an extra action** |
| Protection | Natural protection under the one E01 rule, **inside the cap of 3** |
| Special abilities | **E03 ability records**, not profile lines |
| Behavior and motives | What it wants; how it responds to danger |
| Morale notes | Section E10.5, only where it differs from the default |
| Withdrawal and defeat | Section E10.6 |

**Constructs and other non-living creatures** use the same record with an E01 physiology profile; no separate rule exists. **Creature catalogues belong to games**; none is supplied.

**A strong single opponent (E10-M1-D02).** An elite or leader is built from the same record: higher attributes **within the current limits**, an E03 special ability where it needs one, and bodyguards or followers as a group. It takes **no extra action, no extra reaction and no action exception**; anything requiring attributes above 100 follows E10.10 (creature records only; E10-M2).

**Which Stamina formula applies (IS-014; no value changes).** A creature **record built under this section** takes Stamina from the quick-build formula, floor((CON+WIL)/2). The **travel stamina of a ridden or carrying animal** is the F19A section 2 rule, floor(CON/2), and applies to travel and to the animal's own care ([Mounts and Companions](../Rules%20and%20Mechanics/Mounts%20and%20Companions.md)); the two are never both applied to the same quantity, and the F19A horse results are unchanged.

## E10.3 Roles (optional aid; RD-004, topic 44)

Nine descriptive roles help the GM decide behavior: **Assault, Defender, Skirmisher, Ranged, Controller, Support, Commander, Infiltrator and Specialist.** A role describes **behavior and function, not statistics**, confers **no bonus** and is optional. A creature may change role during an encounter.

## E10.4 Groups (E10-M1-D03, RD-004 topic 45, binding clarification 8)

Grouping is **optional**. Three approaches exist, and a record states which it is:

| Approach | What it is | Record |
|---|---|---|
| **Individual** | Creatures acting independently | Individual records |
| **Coordinated group** | **Independent creatures** working toward a common objective who **keep their own identities, injuries and capabilities** | A shared group record plus individual exceptions |
| **Collective entity** | **Interchangeable** minor creatures operating as **one functional unit** (a swarm, a flock, a crowd of identical minor NPCs) | **One** collective record |

**A collective entity is resolved under the existing F12C group rules** (section 2 above): one check per distinct target, hits by degree, one-hit attrition, area effects, suppression. A collective record covers a group of the size F12C already allows; a larger mass is **several collective records**, or a force under F12C section 4. **No new swarm damage rule, no new size and no bonus for size alone** exist. A coordinated group gets **no group bonus** either; existing assistance and group-conflict rules apply.

**Splitting and combining (binding clarification 8).** Groups may divide and recombine, and an individual may be extracted. Whatever happens:

- **Injuries, losses and remaining capabilities carry over exactly.** A creature or collective that took harm keeps it. Members already removed stay removed.
- **No Health is restored** by splitting, combining, extracting or re-forming.
- **No action is multiplied.** Each resulting part acts with the creatures it actually has; splitting a collective never gives the sum more actions than its members had, and a coordinated group still has one action and one reaction per creature (Time and Actions).
- A record that splits into parts keeps the parent's identifiers for traceability; a part that merges back brings its current state with it.

**Actions when a group splits, combines or loses a member (current round).** The two kinds of group have different allowances and the difference is kept:

| | Collective entity | Coordinated group of independent creatures |
|---|---|---|
| Allowance | **One collective allowance for the whole record**: what the F12C group record already has (one initiative slot; one check per distinct target; the target's single reaction against each check). It is **not** the sum of its members | **Each creature keeps its own** one action, movement and reaction under Time and Actions |
| If it splits during the round | The parts **share what remains unspent** of the collective's allowance for that round; none receives a fresh allowance. From the next round each resulting record acts on its own slot with its own allowance | Nothing changes: a creature that has acted this round has acted, and one that has not still may |
| If it combines during the round | The combined record has only the **remaining** allowance of its parts; none is gained | Nothing changes for any creature's action or reaction |
| If a member is extracted | The member **acts individually from the next round**; this round it has no action of its own beyond what the collective's remaining allowance already covered, and the collective's allowance is neither increased nor refreshed | The creature simply stops being counted in the group; its own allowance for this round is unchanged |

F12C and Time and Actions are unchanged: splitting, combining or extracting members **never multiplies the collective's available actions during the current round**, never grants a reaction, and never gives a second turn.

## E10.5 Morale (E10-M1-D01, RD-004 topic 46, binding clarification 7)

**No morale statistic, no morale tracker, and no mandatory check each round.** Morale is **event-driven.** F23A's follower standing remains its existing relationship measure; this procedure does not add a standing or morale score. F12C's specific no-roll decision for simplified minor groups at half down remains a GM decision; do not duplicate that resolution with a check for the same event. In other circumstances use E10.5 when its conditions apply.

**Triggers.** Significant casualties; loss of leadership (a commander killed, incapacitated or captured); overwhelming opposition; resource exhaustion; failure of the objective; isolation; psychological pressure; changing circumstances. Where the response is **obvious from the fiction, the GM decides it narratively** and no roll is made.

**Whose Willpower governs.**

| Who is resolving | The check uses |
|---|---|
| A **collective entity** | The **collective record's WIL** (its members are interchangeable) |
| A **coordinated group** | The **lead member's WIL**: the commander if present; otherwise the member the GM named as the group's lead when the group's record was made. If the lead is lost, the next named member leads, and leadership loss is itself a trigger |
| A **named, major or otherwise individually tracked creature** | **Its own WIL**, independently of any group |
| A creature the GM keeps individual inside a group | Its own WIL where appropriate; the rest of the group follows the lead's result |

**The check.** One **D100** check per trigger, for the group or the individual, using the existing **psychological pressure procedure** ([Resolution R05](../Rules%20and%20Mechanics/Resolution.md), [Psychology](../Rules%20and%20Mechanics/Psychology.md)) with the difficulty the GM sets on the **Resolution R03 ladder** from the severity of the trigger. **Group-level checks are the default; individuals may resolve independently where appropriate.**

**How existing outcomes map to the five responses.** The five responses are descriptive only and apply no penalty by themselves (existing conditions do).

| Result of the check | Response |
|---|---|
| Critical success, exceptional success | **Resolute**: continues pursuing the objective |
| Strong success, standard success | **Hesitant**: becomes cautious, seeks cover or reassesses |
| Failure | **Disengaging**: attempts an organized withdrawal or defensive repositioning |
| Critical failure | **Breaking**: abandons the objective and prioritizes survival; **Yielding** instead (surrenders, negotiates or ceases hostile action) where no escape is reasonably possible |

A game may state **creature-specific behavioral exceptions** in the record (a construct that never flees, a creature that fights to the end). Such an exception is a **statement of behavior**, not a numeric value or action exception.

## E10.6 Withdrawal, retreat and nonlethal defeat (RD-004, topic 47)

Retreat and nonlethal defeat are **legitimate outcomes.** Death is **one** possible outcome, resolved only under the existing injury and mortality rules, never a default. Recognised outcomes: objective achieved, withdrawal, forced retreat, surrender, incapacitation, capture, dispersal of a collective, and death.

| Circumstance | Resolution |
|---|---|
| **Unopposed withdrawal** | No roll when departure is reasonably possible |
| **Contested withdrawal** | The existing movement, engagement and opposed resolution rules |
| **Extended pursuit** | The existing pursuit procedures or [Universal Progress Tracking](../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md) |

Escape is **never guaranteed**. A group split by withdrawal keeps its injuries (section E10.4).

## E10.7 Examples (non-normative; they approve nothing)

1. **Swarm.** One collective record resolved under F12C; reduced by one-hit attrition; if it splits into two collectives, each keeps its remaining members and neither regains any.
2. **Leader with followers.** A commander (supporting tier) with a coordinated group. The commander falls; leadership loss triggers one group morale check on the next named lead's WIL; a standard success gives Hesitant.
3. **Construct.** Same record with an E01 physiology profile; its record states it never yields.
4. **Very large creature.** Within current limits only; above 100 follows E10.10 (creature records only; E10-M2).

## E10.8 Scenario tests that must remain true

Existing quick builds are unchanged. A tiny creature, a swarm, a construct and a leader with followers can each be written. A group that splits keeps injuries, gains no Health, and gains no action in the current round (collective allowance and coordinated allowances kept apart). A leader gets no extra turn. No morale statistic exists. Players are shown observable facts only. The durability guidance of E17 is not applied here.

## E10.9 Open items

| # | Item | Owner |
|---|---|---|
| 1 | Creature catalogues, special abilities and any exception | Games; owner |
| 2 | Attributes above 100, scaling and the size multiplier question (plan Decision 7): done, E10-M2 sections E10.10 to E10.15 | Done |
| 3 | Threat assessment vocabulary and encounter generation | E17-M1 |
| 4 | Calibration and playtesting of the morale mapping | Closing calibration and playtest work (FEX-40) |

---

# E10-M2 — Creature special abilities and attributes above 100

**Authority.** Owner decisions E10-M2-D01 and D02 (Option A each, CF-211 and CF-212) and binding clarification 12, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218); plan Decision 7 and FEX-04. Dependencies met: E03-M1 and E10-M1 (accepted). It adds **no die, formula, fifth harm profile, size bonus, size multiplier, creature ceiling number, action category or action exception**; every number is inside an existing formula.

## E10.10 Attributes above 100 are for creature records only (E10-M2-D01)

A **creature record** may state an attribute **above 100**. **Player-character limits stay exactly as approved** (creation and advancement ceilings are unchanged; no ceiling above 100 is available to a character, [Species and Physiology](../Rules%20and%20Mechanics/Species%20and%20Physiology.md)). **No creature ceiling number is approved**, and **no second formula exists**: the existing formulas apply unchanged to a creature, including Health = max(1, floor((STR + CON) / 10)) and every other derived-statistic formula of the NPC derived-stats table (GM-05).

## E10.11 Four different things (binding clarification 12)

A creature record keeps these apart, because a very large number behaves differently in each:

| Thing | Meaning | Rule |
|---|---|---|
| **Raw attribute** | The **Base** of an attribute as the record states it (it may exceed 100 in a creature record) | Permanent; set by the record ([Attributes](../Rules%20and%20Mechanics/Attributes.md)) |
| **Attribute modifier** | The temporary **Modifier** (net adjustment from conditions and effects, stacking restrictions first) | Added to Base to give the **Effective** attribute; counts each effect once; **no new cap on the modifier** |
| **Derived statistic** | A statistic computed from **Effective** attributes by the existing formulas (Health, Stamina, Resilience, Initiative, Movement index, carry, Recovery) | Computed by the existing formula; **no universal cap** |
| **Final D100 resolution target** | The number a D100 check rolls under, built from the Effective attribute or the skill base (floor(Base / 2)) plus the applicable competency and distinct modifiers | **Clamped to 1 through 99 under Resolution**: a target never exceeds 99 whatever the raw attribute. The existing outcome bands, natural 01 and 100 and the opposed-check order (degree, then margin) are unchanged |

So a creature with a raw STR of 140 has a derived Health from its formula and a physical-check target of 99 at most; its raw value matters for formulas and for being plausibly stronger than a 100-STR opponent, **not** for pushing a D100 check past the ceiling.

**Contextual review (no universal creature ceiling).** For each creature record with a raw attribute above 100, the designer or GM **reviews the exceptional derived statistics in context** (does this Health, movement or carry make the creature behave as intended in the scenes it will meet, with the protection cap and the harm profiles unchanged) and records the result as a **statement, never a number**. No universal creature ceiling is introduced; a derived value that proves unmanageable is changed by changing the record, not by a new rule.

## E10.12 Special abilities and extreme harm (E10-M2-D02)

1. **Creature special abilities are E03 ability records** ([Abilities and Talents](../Rules%20and%20Mechanics/Abilities%20and%20Talents.md)), **balance-reviewed** under section 13 of that file. They are not profile lines (a feature written as an ability record is not also a profile line).
2. **Natural attacks use the four existing harm profiles** (Low, Moderate, High, Extreme). **No fifth harm profile and no size bonus** exist.
3. **Harm beyond Extreme, or an action exception, needs an owner-approved exception in the profile.** None is approved here.
4. **An elite takes no extra action or reaction** (E10-M1-D02). A creature's several attacks are the existing natural attacks, each an attack and never an extra action.
5. **Protection stays inside the cap of 3**; a creature's natural protection is the one rule of E01 ([Species and Physiology section 9](../Rules%20and%20Mechanics/Species%20and%20Physiology.md#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification)); resistance checks and harm protection stay kept apart.
6. **Size** is the ordinary E01 size; it grants no multiplier and no bonus of its own.

## E10.13 Examples (non-normative; they approve nothing)

1. **A giant.** STR 140, CON 120 in its record. Health by the existing formula; a lifting check has a target of 99 at most; its blows use the Extreme harm profile; no fifth profile and no size bonus. The designer notes in a statement that its Health suits the scenes it meets.
2. **A creature with a special ability.** An E03 record with a stated duration, maintenance, resistance statements; reviewed under the twelve questions.
3. **A request for harm beyond Extreme.** Refused unless the profile carries an owner-approved exception.

## E10.14 Scenario tests that must remain true

1. Player-character limits are unchanged and no formula changed.
2. A final D100 target never exceeds 99, whatever the raw attribute.
3. Raw attribute, modifier, derived statistic and final target are kept apart.
4. No creature ceiling number and no size multiplier exist.
5. Natural attacks use the four harm profiles; no fifth profile.
6. A leader gets no extra action; special abilities are E03 records.

## E10.15 Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every creature, attribute above 100 and special ability is written by a game and approved there | Games; owner |
| 2 | A numerical creature ceiling is not approved | Owner |
| 3 | Calibration and playtesting of exceptional derived values | Closing calibration and playtest work (FEX-40) |
