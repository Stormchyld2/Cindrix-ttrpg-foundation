# Magic and Spellcasting

**Status of this file.** The E04 milestone E04-M1 (magic paradigm record, casting, learning and resistance) was implemented 2026-12-24, independently verified by Atlas (corrections at `c246b0e`) and **formally accepted by the owner (CF-218)**. The milestone E04-M2 (supernatural travel, sections 17 to 19) is **implemented on 2026-12-24 under CF-196 (E04-M2-D01), independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-220).** Approval authority: owner decisions E04-M1-D01 to D04 (Option A each) of the [Wave 3 package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/E04-E10-E16-Wave-3-Consolidated-Owner-Decision-Package.md), binding clarifications 5 and 6, and the approved research decisions RD-013 (configurable magic paradigms), RD-014 (counteracting), RD-021 (maintenance) and RD-022 (operator and equipment resources), approved 2026-12-24 23:20Z and recorded as CF-172. Dependencies met: E01-M1 and E03-M1 (both accepted).

**What this file is.** One optional module that says **how a game defines a magical paradigm, how a spell is learned, cast, paid for, resisted, sustained and ended**. It defines **no paradigm, no spell, no school, no cosmology, no skill list, no cost amount and no number.** The Foundation defines interfaces; each game says which paradigms and spells exist. The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding** and mandatory before final mechanical acceptance. Nothing here approves a spell, a cost, a resource system, an action exception or a number.

**Fixed principles.** D100 and D20 remain the primary dice. Skills remain the core. Play stays theater of the mind with no required grid. Bookkeeping stays minimal and a game with no magic has **none**. Everything works on paper. The module adds **no die, pool, level, grid, track, action category or software.**

---

## 1. Scope and ownership (E04-M1)

E04-M1 owns: the **paradigm record**; **casting** as a use of the E03 sequence; **learning** of magic through the existing training rules; the **choice of cost** (not its amounts); **resistance** by reference to the shared procedure; **healing** limits; the treatment of **several paradigms**; and **improvisation**.

It does **not** own: the ability record and its sequence ([Abilities and Talents](Abilities%20and%20Talents.md)); rituals, enchantment, supernatural travel, divine and psychic abilities, summoning, alchemy, curses (later E packages); any spell list or catalogue; or the creation or advancement budgets.

## 2. Module status and switching (RD-013 item 1)

**Elective, off by default, available in every preset** (Optional Rules row **E04-MAGIC**). A game with no magical module has **no magical character fields, no resources, no checks and no additional GM obligations.** Enabling basic spellcasting **does not make rituals, enchantment, sustained-effect extras, counteraction methods, summoning or transformation available**: each needs its own approved procedure (RD-013 item 9). Disabling talents or disadvantages never disables magic ([Abilities and Talents section 21](Abilities%20and%20Talents.md#21-switches-and-independence-e03-m2-d07-binding-clarification-2)).

## 3. The paradigm record (RD-013 items 2 to 5)

A **paradigm** is a game-defined way magic works. A game's profile lists which paradigms exist, who may access them and which effects are permitted. Illustrative kinds (learned or formulaic, innate, granted or covenant-based, ritual, improvisational) are **examples, not a closed list or mandatory classes**; a game may combine them or define another.

**One short record per paradigm. It adds no field to any ability record.**

| # | Field | Content |
|---:|---|---|
| 1 | Record ID | Stable identifier (F27). The Foundation supplies none |
| 2 | Name | |
| 3 | Fictional permission | What in the fiction allows the magic and what it cannot do |
| 4 | Access | Who may use it and through which of the five access gates ([Abilities and Talents section 12](Abilities%20and%20Talents.md#12-access-acquisition-and-prerequisites-e03-d13-rd-018-rd-019)) |
| 5 | Acquisition route | Grant, training, innate or other, each by an existing rule. Innate access is **not** mastery; granted access is **not** competence |
| 6 | Skills and competencies used | Existing skills and competencies, or a game-defined skill written through the existing skill procedure (section 11). **No magic skill list is supplied** |
| 7 | Prerequisites | |
| 8 | Learning and advancement | The existing training route (section 6) |
| 9 | Permitted effect categories | The kinds of effect it may produce (harm, protection, healing, information and so on) |
| 10 | Casting procedure | Defaults by reference to section 5; only differences are written |
| 11 | Cost type | Section 7 |
| 12 | Recovery | How a cost is restored, by an existing rule or a stated one |
| 13 | Failure consequences | Costs in time, trust or resources; never a lost path (existing F15 principle) |
| 14 | Maintenance, capacity and compatibility | Required before any sustained spell is available (Abilities and Talents section 8.4) |
| 15 | Resistance defaults | The three statements of [section 10.5](Abilities%20and%20Talents.md#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6), by reference |
| 16 | Termination | |
| 17 | Sharing | Which skills, training credit, costs and access it shares with other paradigms (section 9) |
| 18 | Improvisation | Allowed or not (section 10); off by default |

A paradigm may supply **common defaults** that its spells inherit **by reference**, so the defaults are not duplicated in every spell record.

## 4. A spell is an ability record

Each spell, power or effect is an **E03 ability record** of 25 fields ([Abilities and Talents section 4](Abilities%20and%20Talents.md#4-the-ability-record-e03-d04-rd-005)), with Category **magical** or the game's own label. Action timing, target, range, area, duration, outcome, interactions and dependencies are written there. **A spell is never written as a second kind of record.** The table reference is the E03 table reference.

## 5. Casting: one procedure (RD-013 item 7)

Casting is the E03 sequence ([Abilities and Talents section 5](Abilities%20and%20Talents.md#5-using-an-ability-one-sequence-e03-d05)) and **one governing resolution procedure per activation**:

1. **Gates.** The five gates are met (the spell exists, the caster is eligible, has acquired it, may activate it, and the effect is feasible: awareness, an available action, resources, target, range, environment).
2. **Declare** the spell and target, at the action cost the record names. **No casting action category is created and no spell gives an extra action or reaction** (Time and Actions; Abilities and Talents section 6). A defensive spell that uses a reaction uses **the one existing reaction** and is declared before the roll.
3. **Pay the cost** the record names (section 7). A failed cost payment means the spell is not cast.
4. **Resolve with the one governing resolution procedure of the activation** (Abilities and Talents section 5). A routine task is resolved directly; an impossible one fails; otherwise the activation uses **the single procedure the record names**, as its owning rule defines it: the existing D100 check for the governing skill or attribute, an **opposed check**, a **resistance check** (step 5), **harm resolution** under the existing harm rules, or an **extended-work procedure** where the work is extended. All of these are preserved unchanged. **No redundant casting check** is added solely because an effect is magical, and one activation never resolves the same result by two procedures.
5. **Resistance**, if the effect requires it, by the procedure the record states (section 8).
6. **Apply the effect** through the rule that owns it (harm, conditions, protection, information). Protection counts **inside the cap of 3** and only against the harm it protects against.
7. **Record** any sustained effect, cost or condition on the sheet (section 14).

**Interruption and failure.** Interrupting casting uses the existing interruption rules of Abilities and Talents section 8.3. Consequences follow the paradigm's failure statement; **a failed casting never closes the story's path.** A long casting (minutes or hours) uses F11 time and the existing extended-work rules, not repeated combat rounds.

## 6. Learning magic (RD-013 item 5)

Learned magic uses the **existing training and qualification architecture**: a training project, the competency level or instruction the spell names, the existing prerequisites and shared slots and hours ([Advancement and Training](Advancement%20and%20Training.md) section 6). **There are no spell points, no spell levels and no separate magical advancement track.** Not every spell is a competency: a spell may be unlocked by a stated competency level or stated instruction. Learning is credited **once**. Any exception to learning or acquisition must be **explicitly specified** in the record and owner approved.

## 7. Cost (E04-M1-D01, binding clarification 5)

**The Foundation approves no cost amount.** A paradigm chooses a **cost type** and states its amounts as **profile values the owner approves**. **No mandatory universal mana pool is introduced.**

| Cost type | Owner of the accounting |
|---|---|
| Stamina | Existing Stamina and its existing recovery ([Injuries and Recovery section 6](Injuries%20and%20Recovery.md)). **No Stamina spending amount is approved**; a paradigm using Stamina states its amounts as an approved profile value |
| Consumed materials or components | F17 inventory, or RDA where stock is uncounted |
| Time | F11 |
| Charges | Charges recorded at the supplying asset once (RD-022 item 5) |
| Obligations | An existing obligation record; no new tracker |
| None | No cost |
| **Another system the owner approves for a specific game** | Written and approved in that game's profile |

**The list is not a permanent restriction.** A game may establish a different magical resource system, **explicitly approved by the owner**, and this file does not forbid it. No such system is approved by this file. Operator resources (personal) and equipment resources (charges, fuel, materials) stay distinct (RD-022): a successful check does not supply a missing component, and an available component does not confer training. A resource arrangement must be **proportionate** to play: no duplicate depletion check for the same consumption.

## 8. Resistance (E04-M1-D02, binding clarification 6)

Every spell effect that requires resistance states, in **Interactions**, the **procedure** (opposed, passive on a named Resolution R03 difficulty, or none), the **governing attribute** and the **outcome determination**, exactly as [Abilities and Talents section 10.5](Abilities%20and%20Talents.md#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6) fixes. **They are not interchangeable at the GM's discretion.** A spell that requires resistance and does not state them is unavailable. Harm protection stays separate and is capped at 3. **Mental and information effects bring their own limits:** "no mind control" stays ([Social Interaction](Social%20Interaction.md)) and an information effect never makes an essential clue unnecessary to find by another route and never compels a player's decision or belief.

## 9. Healing limits (E04-M1-D03)

A healing effect **restores HP only.** **An injury remains** and recovers under [Injuries and Recovery](Injuries%20and%20Recovery.md). A game that wants a magical treatment of injury writes it as an **owner-approved exception in its profile**; none is approved here.

## 10. Several paradigms, improvisation and counteraction

**Several paradigms** may coexist. The paradigm record's **Sharing** field states whether they share skills, training credit, resource pools, effect compatibility or access restrictions. **Never assume** duplicate bonuses, interchangeable resources or free cross-training. An innate effect does not automatically confer resistance to its own element.

**Improvisation is off by default.** If a game selects it, the paradigm states, **before play**, a **bounded effect permission** and a **cost procedure**. It is not permission to invent unlimited effects during resolution. Improvised and written spells may share one effect contract.

**Sustained effects, interruption, counteraction and dispelling** use Abilities and Talents sections 8, 9 and 11 as written. A sustained spell is available only where its paradigm states maintenance, capacity and compatibility (section 3, field 14). **No universal limit** is imposed.

## 11. Magical skills (E04-M1-D04)

**No magic skill list and no reference paradigm is supplied.** A paradigm names the existing skills and competencies it uses, or a game-defined skill written through the existing skill-definition procedure ([Skills](Skills.md)). A skill's mere existence grants no spell; access and learning still pass the gates.

## 12. Balance (RD-013 item 12)

Each paradigm is balanced with the twelve-question review ([Abilities and Talents section 13](Abilities%20and%20Talents.md#13-balance-review-e03-d14-rd-012)), including noncombat utility, recovery, action economy and opportunity cost. **The ordinary character remains a meaningful contributor.** The review result is a statement, never a number.

## 13. Records and sheets

Only the selected paradigm, the applicable skills, the available spell records and the **actual** resources or restrictions appear on a sheet. Common rules live in this file. A user of no magic records nothing. The [Paradigm template](../Templates/PARADIGM.md) carries the record; the printable [Spell and Ability Card](../Templates/SPELL-AND-ABILITY-CARD.md) template exists (Phase 4, Closing Package 2).

## 14. Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **No magic.** The game has no paradigm; no magical field, resource or check exists.
2. **One learned paradigm.** Cost type: consumed materials. A spell is learned by a training project at a stated competency level. Casting: the one governing procedure the record names (here a D100 check); materials spent when cast.
3. **Two paradigms, shared and separate.** A learned and a granted ward use the same reaction and duration; they have different acquisition and costs; they do not share a resource unless their Sharing fields say so.
4. **Interrupted casting.** The caster takes harm before the effect resolves; the interruption rule applies, the cost follows the paradigm's statement, and no other spell is lost.
5. **Healing.** A healing effect restores HP; the character's injury remains.
6. **Non-harm effect.** A spell dulling one target's senses is opposed: the source's check against the target's CON; it applies on a strictly higher source result.

## 15. Scenario tests that must remain true

1. A no-magic game has no magical fields.
2. A spell is one ability record.
3. Casting never adds an action or reaction, and never adds a casting check solely for being magical; each activation has one governing resolution procedure.
4. Protection from a spell stays inside the cap of 3.
5. A non-harm effect needing resistance and lacking the three statements is unavailable.
6. A healing effect leaves the injury.
7. Two paradigms share nothing not stated.
8. Learning is credited once; no spell points exist.
9. A game-approved resource system is allowed; none is mandatory.

## 16. Open items

| # | Item | Owner |
|---|---|---|
| 1 | Every paradigm, spell, cost amount, skill, resource system and exception is written by a game and approved there | Games; owner |
| 2 | Supernatural travel (FEX-14): done, sections 17 to 19 (E04-M2) | Done |
| 3 | Rituals, enchantment, divine and psychic abilities, summoning, curses | E05 to E09 |
| 4 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |

---

## 17. Supernatural travel (E04-M2-D01)

**Authority.** Owner decision E04-M2-D01 (Option A), CF-196, within the Wave 4 approval CF-195, released 2026-12-24 (CF-218). It adds **no distance table, no range number, no charge and no new action.** Dependency met: E04-M1 (accepted).

**What this covers.** An ability by which a character, a creature or a group is **moved between places by something other than ordinary movement**: a portal, a teleport, magical flight, a crossing between realms or any other supernatural transit. Travel and Environment lists "Magical transportation" and "Dimensional travel" as transportation modules and requires that **new transportation methods have their own approved profiles** ([Travel and Environment section 5](Travel%20and%20Environment.md)). **The ability record of this section is that profile.** Existing transportation profiles are unchanged.

### 17.1 The record: a travel outcome stated in Effect

The travel ability is an **E03 ability record** ([Abilities and Talents](Abilities%20and%20Talents.md)). Its **Effect** field states the **travel outcome**:

| The Effect states | Content |
|---|---|
| **Where the traveller ends** | The destination or the rule that picks it (a known place, a marked place, a linked place, a named plane) |
| **Who and what travels** | The traveller and, by name, **passengers and load** (carried objects, followers, a mount). Anyone or anything not named does not travel |
| **Arrival conditions** | The state the traveller arrives in: where exactly, what has been left behind, what exposure or condition the arrival involves, and what the arrival costs in time (if any) |
| **What is not removed** | Any part of the journey the ability does not remove |

The record also states, in the existing fields, its **Action cost**, **Resource cost** (section 7), **Range** and **Target** where they apply, its **Interruption** entry (Abilities and Talents section 8.3) and its **resistance statements** when an unwilling target is moved (section 8).

### 17.2 Limits

1. **No extra action and no free movement.** Using the ability takes the action its record names. It gives no additional movement, no extra reaction and no bypass of any rule the record does not name.
2. **Nothing is removed unless the record says so.** **Time, supplies, hazards and exposure follow [Travel and Environment](Travel%20and%20Environment.md) for any part of the journey the record does not remove.** An ability that removes the distance but not the arrival does not remove the arrival's hazards.
3. **A destination must be known or reachable by the record's stated rule.** An ability may not choose a destination its record does not allow, and an unknown or unreachable place is a failed use under the record's failure statement.
4. **Failure and interruption** use the record's **interruption entry** and the **GM complication rule** (a cost in time, trust or resources, never a lost path, section 5). A failed use never strands a traveller without a way forward.
5. **Passengers and load are limited by the record.** Assisted load is counted **once** under [Time and Actions](Time%20and%20Actions.md); a passenger who acts on their own turn is an individual, and a controlled being counts toward the command limit (Summoning and Transformation).
6. **Resources and cost.** Stamina, materials, charges or other costs follow section 7; no amount is approved here. A travel effect that needs a sustained maintenance states its capacity and compatibility before it is available (Abilities and Talents section 8.4).
7. **Protection and resistance.** Moving an unwilling target is a non-harm effect: it states the **procedure, governing attribute and outcome determination** of the shared resistance procedure ([Abilities and Talents section 10.5](Abilities%20and%20Talents.md#105-the-shared-resistance-procedure-approved-extension-cf-172-binding-clarification-6)), not interchangeable at the GM's discretion. Harm caused by a failed or hostile crossing is harm under the existing harm rules, and protection stays inside the cap of 3.

### 17.3 Examples (non-normative; they approve nothing)

*[game value] marks something a game would supply.*

1. **A short blink.** Effect: the caster ends at a place they can see; no passengers; no arrival condition. Action cost: [game value] action. The journey it replaces is a few steps; nothing else is removed.
2. **A gate to a known place.** Effect: named travellers and their carried load end at a marked place. The overland journey is removed; **supplies and hazards at the far end are not**. The arrival follows Travel and Environment.
3. **A crossing between realms.** Effect: travellers arrive in a named realm at a stated threshold; exposure on arrival is stated in the record. **No distance exists to calculate;** the record's rule picks the destination.
4. **Interrupted use.** The caster is harmed before the effect resolves; the interruption entry applies and nobody has moved.

### 17.4 Scenario tests that must remain true

1. The travel ability gives **no extra action and no free movement**.
2. Anything the record does not remove is **not** removed: supplies, hazards and exposure follow Travel and Environment.
3. A passenger or load not named does **not** travel; assisted load is counted once.
4. A failed or interrupted use never strands the traveller without a way forward.
5. No distance table, range number or charge appears in this file.
6. A game with no supernatural travel has **no travel field** and no extra obligation.

## 18. Interfaces of E04-M2

| Rule | Interface |
|---|---|
| [Travel and Environment](Travel%20and%20Environment.md) | Journey, time, supplies, hazards; the travel record is the approved profile its section 5 requires |
| [Time and Actions](Time%20and%20Actions.md) | Action cost; assisted load counted once; no extra action |
| [Abilities and Talents](Abilities%20and%20Talents.md) | The ability record; interruption (8.3); capacity (8.4); resistance (10.5) |
| [Summoning and Transformation](Summoning%20and%20Transformation.md) | A controlled being that travels counts toward the command limit |

## 19. Open items of E04-M2

| # | Item | Owner |
|---|---|---|
| 1 | Every portal, destination, passenger limit and arrival condition is written by a game and approved there | Games; owner |
| 2 | Calibration and playtesting | Closing calibration and playtest work (FEX-40) |
