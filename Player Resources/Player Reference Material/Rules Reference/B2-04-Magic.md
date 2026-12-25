# Magic and Spellcasting — Rules Reference

```
Aid: Magic and Spellcasting reference | Kind: reference sheet
Audience: Shared (no GM-only passage in the owning file)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-060#magic-and-spellcasting (E04-M1-D01 to D04, CF-172, accepted CF-218; E04-M2-D01, CF-196, accepted CF-220; RD-013, RD-014, RD-021, RD-022) — [Magic](../../../Rules%20and%20Mechanics/Magic.md)
Modules required: E04-MAGIC (elective, off by default) and E03-ABIL. Excluded when module disabled: yes
Status classes shown: Approved | Provisional  (Proposed, Superseded and Unresolved material is excluded from active play aids)
This aid is derived. It is not rules authority.
```

The module defines **how** a game defines a paradigm and how a spell is learned, cast, paid for, resisted, sustained and ended. It defines **no paradigm, spell, school, cosmology, skill list, cost amount or number**. Calibration and human playtesting are **outstanding**.

## 1. Switching (CAN-060#2-module-status-and-switching-rd-013-item-1)
Elective, off by default, every preset. A game with no magic has no magical fields, resources, checks or GM obligations. Enabling basic spellcasting does **not** make rituals, enchantment, sustained-effect extras, counteraction methods, summoning or transformation available; each needs its own approved procedure. Disabling talents or disadvantages never disables magic.

## 2. The paradigm record: 18 fields (CAN-060#3-the-paradigm-record-rd-013-items-2-to-5)
A **paradigm** is a game-defined way magic works; the game's profile lists which exist, who may access them and which effects are permitted (learned/formulaic, innate, granted/covenant, ritual, improvisational are examples, not a closed list). Fields: Record ID (F27; none supplied); Name; Fictional permission; Access (via the five gates); Acquisition route (innate access is not mastery; granted access is not competence); Skills and competencies used (existing, or a game-defined skill via the skill procedure; no magic skill list supplied); Prerequisites; Learning and advancement (existing training route); Permitted effect categories; Casting procedure (differences from section 4 only); Cost type; Recovery; Failure consequences (costs in time, trust or resources; never a lost path); Maintenance, capacity and compatibility (required before any sustained spell is available); Resistance defaults (the three statements, by reference); Termination; Sharing; Improvisation (off by default). A paradigm may supply common defaults its spells inherit by reference.

## 3. A spell is an ability record (CAN-060#4-a-spell-is-an-ability-record)
Each spell is an E03 ability record (25 fields), Category *magical* or the game's label; never a second kind of record. See [Abilities and Talents reference](B2-03-Abilities-and-Talents.md).

## 4. Casting: one procedure (CAN-060#5-casting-one-procedure-rd-013-item-7)
1 **Gates** (spell exists, caster eligible, acquired, permitted, effect feasible). 2 **Declare** spell and target at the action cost the record names; no casting action category; no spell gives an extra action or reaction; a defensive spell using a reaction uses the one existing reaction, declared before the roll. 3 **Pay the cost**; a failed cost payment means the spell is not cast. 4 **Resolve** with the one governing resolution procedure the record names: routine resolved directly, impossible fails, otherwise the D100 check for the governing skill or attribute, an opposed check, a resistance check, harm resolution, or an extended-work procedure. No redundant casting check solely because the effect is magical; one activation never resolves the same result by two procedures. 5 **Resistance** if required (section 7). 6 **Apply** through the owning rule; protection counts inside the cap of **3** and only against the harm it protects against. 7 **Record** any sustained effect, cost or condition on the sheet.
Interruption uses Abilities and Talents 8.3; consequences follow the paradigm's failure statement; **a failed casting never closes the story's path**. A long casting (minutes or hours) uses F11 time and existing extended-work rules, not repeated combat rounds.

## 5. Learning (CAN-060#6-learning-magic-rd-013-item-5)
Existing training and qualification architecture: a training project, the competency level or instruction the spell names, existing prerequisites and shared slots and hours (Advancement and Training section 6). **No spell points, spell levels or magical advancement track.** A spell may be unlocked by a stated competency level or stated instruction. Learning credited once. Any exception must be explicitly specified in the record and owner approved.

## 6. Cost (CAN-060#7-cost-e04-m1-d01-binding-clarification-5)
**The Foundation approves no cost amount**; a paradigm chooses a cost type and states amounts as owner-approved profile values. No mandatory mana pool.

| Cost type | Owner of accounting |
|---|---|
| Stamina | Existing Stamina and recovery (Injuries and Recovery section 6); **no Stamina spending amount is approved**; the paradigm's profile value must be approved |
| Consumed materials/components | F17 inventory, or RDA where stock is uncounted |
| Time | F11 |
| Charges | Recorded once at the supplying asset (RD-022 item 5) |
| Obligations | An existing obligation record; no new tracker |
| None | No cost |
| Another system the owner approves for a specific game | Written and approved in that game's profile |
Not a permanent restriction. Operator resources (personal) and equipment resources (charges, fuel, materials) stay distinct: a successful check does not supply a missing component; an available component does not confer training. Proportionate: no duplicate depletion check for the same consumption.

## 7. Resistance (CAN-060#8-resistance-e04-m1-d02-binding-clarification-6)
Every spell effect needing resistance states in Interactions the **procedure** (opposed, passive on a named R03 difficulty, or none), **governing attribute** and **outcome determination** (Abilities and Talents 10.5); not interchangeable at the GM's discretion; omission makes the spell unavailable. Harm protection stays separate (cap 3). Mental and information effects bring their own limits: no mind control; never makes an essential clue unnecessary; never compels a decision or belief.

## 8. Healing, several paradigms, improvisation, counteraction, skills, balance
- **Healing** (CAN-060#9-healing-limits-e04-m1-d03): restores **HP only**; an **injury remains** and recovers under Injuries and Recovery. A magical treatment of injury is an owner-approved profile exception; none is approved.
- **Several paradigms** (CAN-060#10-several-paradigms-improvisation-and-counteraction): may coexist; the Sharing field states what is shared (skills, training credit, pools, compatibility, access). Never assume duplicate bonuses, interchangeable resources or free cross-training. An innate effect does not automatically confer resistance to its own element.
- **Improvisation**: off by default; if selected, the paradigm states before play a bounded effect permission and a cost procedure; not permission to invent unlimited effects. Improvised and written spells may share one effect contract.
- **Sustained effects, interruption, counteraction, dispelling**: Abilities and Talents 8, 9, 11 as written; a sustained spell is available only where its paradigm states maintenance, capacity and compatibility; no universal limit.
- **Skills** (CAN-060#11-magical-skills-e04-m1-d04): no magic skill list or reference paradigm; skill existence grants no spell.
- **Balance** (CAN-060#12-balance-rd-013-item-12): the twelve-question review per paradigm including noncombat utility, recovery, action economy and opportunity cost; ordinary characters remain meaningful contributors; result is a statement, not a number.
- **Sheet** (CAN-060#13-records-and-sheets): only the selected paradigm, applicable skills, available spell records and actual resources or restrictions. A user of no magic records nothing.

## 9. Supernatural travel (E04-M2, CAN-060#17-supernatural-travel-e04-m2-d01 to #174)
Adds no distance table, range number, charge or action. The travel ability is an E03 record whose **Effect** states: **where the traveller ends** (destination or the rule that picks it); **who and what travels** (passengers and load by name; anyone or anything not named does not travel); **arrival conditions** (exact place, what is left behind, exposure or condition, time cost); **what is not removed**. Limits: (1) no extra action or free movement; (2) **nothing is removed unless the record says so** — time, supplies, hazards and exposure follow Travel and Environment for any part not removed; (3) the destination must be known or reachable by the record's stated rule, otherwise a failed use; (4) failure and interruption use the record's interruption entry and the GM complication rule (a cost in time, trust or resources, never a lost path); a failed use never strands a traveller without a way forward; (5) passengers and load limited by the record; assisted load counted once under Time and Actions; a passenger who acts on their own turn is an individual; a controlled being counts toward the command limit; (6) costs follow section 6, no amount approved; a sustained travel effect states capacity and compatibility; (7) moving an unwilling target is a non-harm effect needing the three resistance statements; harm from a failed or hostile crossing is harm under existing rules, protection inside cap 3. A game with no supernatural travel has no travel field.

**Excluded from this aid:** examples (CAN-060 §14 (no Index row), #173) and scenario tests, open items (administrative).
