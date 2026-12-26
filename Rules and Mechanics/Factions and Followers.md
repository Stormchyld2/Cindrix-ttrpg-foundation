# Factions and Followers

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

Source approval and playtest status retained. Hidden campaign records remain GM-controlled; no actual confidential setting dossiers included.

Source: [Rules/World-Systems/F23-Factions-and-Organizations.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F23-Factions-and-Organizations.md) · blob `19a35f0a61727c46dbb1bafd6bad66faef5e7440`.

# F23 Factions and Organizations

This file is the tabletop authority for this subject (historical source: DESIGN-NOTES F23, not compared line by line); delegated working foundation, not final publication. Existing shared mechanics remain authoritative. The provisions marked U18-05 to U18-08 are owner-approved (CF-056, 2026-12-24), and so is [Succession, splits, mergers and dissolution](#succession-splits-mergers-and-dissolution) (CF-057, 2026-12-24); playtest required. **Owner confirmation O-1 (2026-12-25, CF-307):** the baseline F23 text not covered by U18-05 to U18-08 or CF-057, namely the base field list of the Faction record and the preset phrases and aid list of Change and continuity, is **Provisional** (an owner-approved working foundation requiring playtest); separately approved rules are unaffected and no number or procedure is added.

## Faction record
Stable ID, purpose, leadership, membership, assets, territory, influence, relationships, objectives, projects, known/hidden information and history. F16 owns individual reputation/authority; F17 assets; F22 facilities; F24 event queue. No single global score: faction strength is read from ledgers, and attitude is recorded as **standing** toward a named audience (below).
## Standing
Each faction records an integer standing of **−10 to +10** toward each relevant audience (the party, a character, a settlement or another faction), starting at 0. **Standing is directional:** an entry is one party's attitude (the holder) toward another (the audience). How the audience regards the faction is a separate entry, held by the audience. Bands, movement (±1 minor, ±2 significant, ±3 major on an evidenced event) and scoping follow F16 Standing, which owns the scale. F23 adds:
- **Faction-to-faction standing (U18-06).** A faction records its standing toward another faction on this same scale and by these same event rules. There is no second relationship scale. Each faction keeps its own entry, so the two entries need not match. One event moves each entry it affects once, by what it meant to the side that holds the entry. A change to one entry never changes the other by itself; the other moves only if the event also gave that side a reason of its own. The entry is GM-only unless observable. Record only the relationships the campaign actually uses.
- **Helpers with two loyalties (U18-06).** A helper may hold separate standings toward a character and toward a faction, each with its own scope. Neither number is worked out from the other. One event may move both, once each. When the loyalties conflict, the GM judges what the helper does from both standings, the helper's goals and any agreement in force. There is no loyalty roll or formula.
- **Standing is a relationship, not power (U18-05).** The number says how one side regards the other. It does not say how strong, rich or influential a faction is; see [Territory and influence](#territory-and-influence-u18-05).
- **Link to clocks.** A completed clock that visibly helps or harms a party is an evidenced event for **that party's standing toward the faction that ran the project**, at the tier the clock used (4 minor, 6 significant, 8 and 12 major). The faction's own standing toward that party does not move merely because its project succeeded. Standing never advances or completes a clock and never replaces its prerequisites.
- **Bands are cues.** Hostile does not compel violence; a service deficit never turns into automatic hostility; no mandatory hostile faction.
- **Records.** Faction record gains a standing list: holder, audience, standing, scope, source, date, event ID, public or GM-only. List how others regard the faction here too, where it matters and the holder keeps no record of its own (a settlement, for example). Hidden standing stays GM-only until observable effects are disclosed.
## Independent actions
GM selects plausible objective, verifies resources/access, declares action, time, cost and uncertainty, schedules through F24, resolves existing checks where meaningful, applies consequences once. Optional progress clock: positive integer target steps set before project, advance as stated in [Faction projects](#faction-projects-u18-07), cap at target; completion requires actual prerequisites, not clock alone. No universal faction turn duration; the campaign or GM chooses the review interval to suit the campaign's requirements and in-game elapsed time, and a major event may also prompt a review (U18-04). Concurrent factions share world clock, not player action budgets. Hidden intent remains GM-only; observable effects may be disclosed.

**Related procedures (U19).** An individual NPC who is not acting for a faction uses the same steps with their own means ([People acting on their own](World%20Simulation.md#people-acting-on-their-own-u19-10)). Actions that come due together or compete follow [World Simulation](World%20Simulation.md#events-that-fall-together-or-compete-u19-04).

> **Universal tracker sizes (CF-051).** These project targets (4, 6, 8, 12) are the same standard sizes as [Universal Progress Tracking](Universal%20Progress%20Tracking.md). A faction project uses one tracker, and its clock and its Universal Progress Tracking tracker are the same thing, not two systems. Its standing consequences are unchanged. [Faction projects](#faction-projects-u18-07) states how it advances.

**Project reference (the restated §8.4 rule, F16 and Optional Rules).** The named targets are 4 steps for a minor project, 6 significant, 8 major and 12 regional. A regional project uses the major standing tier. For another positive target, such as five, the step count alone supplies no standing tier. Use F16 judgment on the evidenced benefit or harm to each audience. Record the event once on the shared F24 timeline. Do not count a check, project completion and an era change as separate awards for the same effect. Retain the existing record through a transition.

## Territory and influence (U18-05)

**Territory** is a list of the named places, facilities and access the faction actually holds. For each entry write what is held, on what basis (ownership, custody, lease, grant, occupation or agreement; F22E) and who disputes it. A claim the faction cannot exercise is written as a claim, not as territory. When the faction loses the place or the access, strike the entry. There is no control score, and no map, grid or hex procedure.

**Influence** is not a number. Read it for one matter in one place from four existing records:

| Record | Ask | Owner |
|---|---|---|
| **Assets** | What money, stock, facilities, people and labor can it commit here? | F17, F18, F22 |
| **Access** | Which places, people, routes and information can it actually reach? | Territory list, F16 |
| **Authority** | Whose decisions can it make or stop, under what scope, validity and restrictions? | F16 |
| **Relationships** | How do the people concerned regard it, and what is owed either way? | Standing, F16; obligations, F18 |

1. State what the faction wants, where, and from whom.
2. Decide which of the four that goal needs, and check only those records. One does not stand in for another: money is not authority, authority is not stock, and goodwill is neither.
3. If the faction has what the goal needs and nothing meaningful is in doubt, it succeeds in the actual time and at the actual cost. If something required is missing, the goal is out of reach until the faction obtains it, which may become its next objective. If the result is truly uncertain, use the ordinary check or a [faction project](#faction-projects-u18-07).

**Example.** The Bridge Wardens are hated in Lowmarket (Lowmarket regards them at −7), but they hold the only bridge and a valid charter to close it. On who crosses the river their influence is decisive. The Lantern Circle is loved there (+8) but holds no stores and no office. It can fill a hall with volunteers; it cannot order the granary opened. Neither faction has a rating.

## Faction projects (U18-07)

A project's optional tracker advances by evidenced milestones, by [Universal Progress Tracking](Universal%20Progress%20Tracking.md), or by both. Keep **one tracker per project**. This section covers faction projects only; legal clocks (F16A) and outbreak clocks ([Disease](Disease.md)) keep their own rules.

**Before work**, state the goal and completion conditions, the target, the prerequisites, the costs, the labor committed and the work interval. Name the lead if checks will be made, and the declared threat if a danger tracker is used.

| What happened | Progress |
|---|---|
| An evidenced project milestone, provided the same accomplishment has not already received progress through another procedure | 1 step |
| A work interval with an uncertain result: the lead makes one D100 check | failure 0, ordinary success +1, exceptional success +2 |
| A work interval of assured routine work: qualified, supplied, nothing meaningful in doubt | +1, no roll |

- **Credit each accomplishment once.** Work credited by a check or a routine interval is not credited again as a milestone, and a milestone already marked is not credited again by a later check. If an interval's own work achieves a milestone, record the interval's result only. Milestone steps are for accomplishments no interval has credited, such as a charter granted by the council or a shipment an ally delivers. Beside each mark, write a word or two on what earned it.
- **The real requirements stay.** An interval counts only if its time passed, its costs were paid, its labor was actually committed and its prerequisites held. Exceptional success never shortens required hours or replaces a cost.
- **Do not track the same work twice.** Where labor hours, stages or training hours already measure the work (F21, F22D, F10), that record is the progress. Finishing it may count as one milestone of a larger faction project, once.
- **Opposition.** A rival's interference is that rival's own action or project on the F24 timeline. If it is instead a steadily growing threat to this project, use a declared danger tracker. Do not use both for the same interference. Progress is lost only where the interference actually undoes work.
- **Off-screen work.** Roll only where the result is uncertain and matters; otherwise the GM decides. A review is not progress. At a review, resolve the work intervals that actually passed.
- **Completion.** The project completes when the target is reached **and** every prerequisite holds. A full tracker with a missing prerequisite waits. No further check is made, and spare progress is lost. Apply the standing consequences of the project once, at the tier above. Standing never advances a project.

**Example.** The Ferry Guild wants to reopen the river crossing (target 6, one-week intervals). It needs the council's charter, two boats and a paid crew of four. Week 1: the lead's check is an ordinary success, +1 (1/6). Week 2: exceptional, +2 (3/6). That week's work also finished the landing stage, but the check already credited it, so there is no milestone step. Between intervals the council grants the charter, which no interval had credited: 1 step (4/6). Week 3: a failure, 0 (4/6); the wages are still spent. Week 4: routine hauling, +1 (5/6). Week 5: ordinary, +1 (6/6). The second boat has not arrived, so the crossing stays shut until it does. Then the project completes, and Lowmarket, which it helped, records the change: Lowmarket's standing toward the Guild moves once, by +2 for a significant project. The Guild's standing toward Lowmarket is a separate entry and stays where it was, because finishing the project gave the Guild no new reason to think differently of Lowmarket.

## Change and continuity
Cooperation, disputes, succession, split, merger, dissolution and rebuilding record provenance and complete each asset transfer in one step; no duplicated membership/stock. Membership may overlap when fiction permits, but labor hours cannot. Standard goals/attitudes; Advanced projects/resources/clocks; Simulation internal divisions and regional competition. Example two communities negotiate shared service capacity without compulsory conflict. Faction sheet, relationship map and event tracker.

## Factions and other rules

A four-step progress clock is only an example; declare the target for each project. F16 governs personal reputation and authority, F17 physical assets and transfers, F22 facilities, F24 scheduled world events, F11 time and F18 trade. F23 tracks faction objectives, relationships and their sources; it does not duplicate stock, give a global influence score (standing is always per audience) or turn a service shortfall into automatic hostility. Hidden objectives stay GM-only until their effects can be observed.

## Succession, splits, mergers and dissolution

**Status: Owner-approved (CF-057, 2026-12-24): the procedure retained under D-P2-07, with the owner's continuity clarification; playtest required.** Use it only when such a change matters in play. It is record keeping under F16, F17, F18, F22E and F24. It adds no roll, no number and no separate insolvency or inheritance rules.

**Splits, mergers and disputed assets.** List the assets, obligations and projects before the change. Give each to exactly one successor, or mark it disputed. In a merger the single successor receives everything except items already disputed with an outside party. Nobody may use a disputed asset, a disputed project does not advance and a disputed obligation stays owed, until the GM names the authority that decides it and records the result. Standing changes only through its own recorded F16 events. Record the event once.

**In every case:**

1. **List first.** Write down what the faction owns, what it only holds for others, what it owes, what it is owed and its unfinished projects. If money, stock or a debt is to be divided, list the parts separately; they must add up to the original.
2. **Ownership and custody are different.** Only what the faction owns can change owner. Borrowed, leased or entrusted things still belong to their owner; custody passes only as the owner's terms allow, and otherwise they go back.
3. **Obligations survive.** Whoever takes one on, by agreement or by a competent authority's decision, owes exactly what was owed. The other party's claim is unchanged.
4. **Projects keep their record:** progress, target, prerequisites, costs and what earned each step. One party continues the same tracker. Trackers are never added together.
5. **History stays.** Close a faction's record; do not erase it. A faction that keeps its identity keeps its standing entries. A new faction starts its own under F16; old numbers are not copied, added or averaged.
6. **Secrets stay secret.** GM-only assets, debts, claims and objectives remain GM-only until something observable reveals them. A successor learns only what someone actually passes on.
7. **Record once.** One event on the F24 timeline, and one line for each item: from, to, basis (ownership, agreement or authority), date and visibility. A later ruling is its own event and moves only the item it decides.

**Succession of leaders.** The faction is still the same party, so nothing it owns or owes changes hands. The former leader's own property and debts were never the faction's. Authority passes only within its F16 scope and validity. While the leadership is vacant or contested, decisions that need the office wait; obligations still fall due.

**Splits.** If the original faction continues, it counts as one of the successors.

**Dissolution.** If there are successors, use the procedure above. **If there is no successor,** settle each item by the first of these that applies:

1. **Ownership.** It belongs to someone else: it goes back to them on the agreed terms.
2. **Agreement.** A valid charter, contract or other agreement says who receives it or takes it on.
3. **Authority.** Someone with actual jurisdiction over the matter decides (F16). For property, follow [F22E](Property%20and%20Facilities.md#f22e--minimal-ownership-and-claim-procedure) and [U17-22](Property%20and%20Facilities.md#u17-22--abandonment-and-disputed-ownership), including where no authority exists.
4. **None of these yet.** Mark it disputed, even if nobody has claimed it. It stays disputed until one of the first three settles it.

- **Assets.** Someone may keep a disputed asset safe, but nobody may use it. Taking it anyway is an event with its own consequences and does not settle the claim. What others owe the faction is one of its assets.
- **Debts and other obligations.** Dissolution cancels none of them. Each stays open on the closed record until it is fulfilled, released by the party it is owed to, or settled by agreement or authority. The faction's assets pay a debt only as an agreement or authority directs, and each payment is made once. Members do not owe the faction's debts personally unless they agreed to or a competent authority decides so.
- **Unfinished projects.** Work stops and the progress is kept. Another party may take a project over by agreement or authority if it has the access, means and prerequisites. Otherwise it stays unfinished, with no completion and no completion standing change. Unused materials are assets; spent costs stay spent.
- **People** are not assets. Their contracts are obligations, and their own standing entries remain theirs.
- **Territory.** Strike an entry when nobody holds it for the faction any longer.

A faction that is rebuilt later recovers only what is actually returned to it.

**Example.** The Copper Lane Society dissolves with no successor. It owns 90 coins and a handcart, has a borrowed printing press, owes a paper merchant 60 coins, and has a night school project at 3 of 4. Its charter says to pay debts from its money and give the rest to the hospice. The press goes back to its owner. The merchant is paid 60 and the hospice receives 30, which accounts for all 90. The charter does not mention the handcart, and two former members claim it. The ward council has jurisdiction but has not ruled, so the cart is disputed and stays locked in a shed. The hospice agrees to take over the night school and has the rooms for it, so the project continues at 3 of 4 with the same prerequisites. The Society's secret promise to shelter a fugitive is still open too, but only on the GM's record.

## Continuity after succession, splits and mergers

Keep the faction's identity, one owner for each asset, its event history, GM-only boundaries and each worker's time. Membership may overlap where the fiction supports it; removing a member is not mandatory. Leadership after a merger is established in the fiction and by the GM, not inherited silently. F24 schedules and resolves independent faction actions on the shared world clock; queuing an event does not reveal a GM-only objective.

---

Source: [Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md) · blob `003dcc29f172a74e84b2467554e01a27770fb675`.

# F23A — Followers, Allies and Hirelings

Fictional tabletop reference. Companion to F23 (factions), F16 (standing and obligations), F18 (economics), F11 (action economy) and the NPC archetypes ([NPC archetypes](../Game%20Master/NPCs.md#gm-05--npc-quick-build-and-archetype-reference)). **Status: Owner-approved working procedure (OD-29, 2026-12-18; confirmed by the owner as U18-01, 2026-12-24, CF-056), playtest required.** §§1–8 are ratified as written subject to the clarifications below. Every number here (command limit, price ratios, hazard surcharge, provisions, starting standings and thresholds) is an **approved working default that still requires playtesting and calibration**; the earlier (P) markers have been removed. Use F23A when helpers are part of play. Its approval does not switch on this or any other optional module in a campaign that does not use it. This does not approve NPC archetype numerical defaults, full faction simulations or other Proposed rules. It covers the non-player characters who work with a party: who they are, what they do in a scene, what they cost, and how their loyalty is recorded. It adds no new die or track; loyalty is F16 standing.

*(E08-M1, 2026-12-24: where the optional [Summoning and Transformation](Summoning%20and%20Transformation.md) module is used, its shared command limit counts any entity under effective player tactical control together with followers; the F23A limit below is unchanged.)*

**Current clarifications (OD-29).** The following govern §§1–8: use effective PRE for the command limit, counted per character at the current encounter boundary; direction does not take another NPC's independent turn or compel an action. A helper may refuse infeasible or outside-scope requests; no stacking or sharing of command limits to direct the same helper simultaneously. Use actual agreed job duration and comparable recorded earnings for equivalent work in the same timeframe; multiply by tier, then hazard ×1.5 once when applicable. If neither the hirer nor an established comparable/reference wage supports a figure, the parties must agree and record a quote before work, or no hire occurs; do not fabricate a universal conversion. Record payment, provision allocation and custody once, with terms, dates and termination; no debt or stock duplication. Provisions are fictional game units charged only once when due. Initial standing is for a new applicable relationship only, never a reset of existing standing. The +4 threshold permits an independently willing follower's commitment, not automatic recruitment. At −6 or lower the helper seeks to leave at the next feasible opportunity; no teleportation, mind control, or automatic hostility. Use established full NPC records or GM-approved builds under common rules; provisional archetype numbers retain their status. All numerical working defaults require F36.

Source: [owner-approved tabletop OD-29](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/2098e1e8971a0068089db2eefc2a8a04bd32610d), adopted in Cindrix Foundations by owner direction 2026-12-18; playtest required.

## 1. Four kinds of helper

| Kind | Who | What binds them | Who runs them |
|---|---|---|---|
| **Contact** | Someone who answers a call or shares information | Goodwill and standing | GM, off-screen |
| **Ally** | An independent person with their own goals who works alongside the party for a time | Shared goal; F16 standing | GM |
| **Hireling** | Someone paid for a defined job | A contract: scope, pay, duration (F18 obligation) | GM, directed by the hirer within scope |
| **Follower** | A long-term companion, apprentice or retainer who has tied their path to a character | Loyalty; F16 standing | GM, with the player's direction in scenes |

A helper is an NPC at the record tier the GM chooses ([NPCs E10.1](../Game%20Master/NPCs.md#e101-record-tiers-rd-004-topic-43)); where a full record is kept it has seven attributes, the usual derived statistics, general skills and the same rules for harm, recovery and stress. There is no separate NPC advancement system ([NPCs](../Game%20Master/NPCs.md)). Use the three archetype tiers (Novice, Competent, Expert) to set their skills.

## 2. In a scene

- **Initiative and actions.** A helper takes its own turn in the order, with its own main action, movement and reaction (F11). A helper is never a free extra action for the player.
- **Direction.** The player may give a helper an instruction as incidental speech (a sentence). The helper carries it out as they see fit; the GM decides how a stressed or frightened helper behaves, and the helper's player-facing answer is the GM's.
- **Command limit.** A character can actively direct **max(1, floor(PRE / 25))** helpers at a time in an encounter (PRE 50 gives 2). Others act on their own as the GM runs them. Employing people does not use this limit (section 2a).
- **Assistance.** A helper who helps with a check uses F11A Help and counts toward the R02 cap (+5 each, +10 total).
- **Harm.** Helpers take harm and are stabilized as any NPC (F13). Their loss, if close to a character, is a distinct pressure event (F14A), usually moderate.

## 2a. Helpers and work crews (U18-08)

A **helper** is an individual played in scenes. A **work crew** is people hired or assigned to do a job, counted by their labor.

| | Helper | Work crew |
|---|---|---|
| Record | An NPC with standing toward the character | Workers, qualified lead, labor-hours and agreed pay, on the project or facility record |
| Rules | F23A | F21, F22D, [Agriculture](Agriculture.md), F22 staffing, or [Universal Progress Tracking](Universal%20Progress%20Tracking.md) |
| Command limit | Counts while a character is actively directing them in an encounter | Does not count |

- **Employment uses no command capacity**, however many people are employed.
- **A crew member who joins a scene is an individual in it.** They follow section 2: their own turn, normal harm, and the command limit if a character actively directs them.
- **One hour, one contribution.** Time in a scene or on another job is not credited to the project. In one work interval a person is the lead, an R02 helper or a parallel worker, never two of these. A helper who joins the crew contributes labor like anyone else and is not available elsewhere for that time.
- **Project limits still apply:** competency, supervision, crew maximum, workspace, tools and parallel capacity. A large crew gives no bonus to a check beyond the two eligible R02 helpers.
- **One hire, one payment.** Do not pay the same time as both a helper's fee and a crew wage.

This adds no group unit and no mass-combat rule.

**Example.** Mara (PRE 50, command limit 2) employs eight builders and travels with two guards. In an ambush at the site she directs both guards; the eight builders use none of her limit. One builder, Tolly, picks up a hammer and fights. He takes his own turn and the GM runs him, because Mara is already directing two. The hour Tolly spends in the fight is not credited to the building; the hours the other seven keep working are.

## 3. Cost

F18A now supplies approved monthly income and lifestyle guidance, not a universal daily wage table. Costs are therefore stated as **ratios to what the hirer's own character would earn for the same time**, so they follow whatever calibration is adopted.

| Helper tier | Price for the job, relative to the hirer's own daily earning for equivalent work | Typical use |
|---|---|---|
| Novice | **0.5×** | Labor, lookouts, drivers |
| Competent | **1×** | Technicians, guides, guards |
| Expert | **2×** | Specialists, advisers, couriers with trusted routes |

Add **Hazard**: dangerous work (an armed guard, a ride through bad territory) costs **+50%**. Pay may be cash, goods, supply lots, labor or any other consideration that the campaign's economy supports, recorded once as an F18 obligation and valued at the quotes agreed under [Economics and Trade](Economics%20and%20Trade.md). Hirelings also need **provisions** (one food and one water ration unit per day, F20), which the hirer supplies.

**No earning to compare (approved working procedure, U18-01; playtest required).** If the hirer has no recorded earning for equivalent work, use the daily wage of a comparable worker in that place (a recorded wage for that position first; otherwise the daily wage for the competency level that the campaign's profile supplies, in the profile's own currency or value unit, from the wage slot described in [Property and Facilities](Property%20and%20Facilities.md#3-wages-used) and [Campaign Profiles](Campaign%20Profiles.md#pt-14)). Where neither a recorded wage nor a profile-supplied wage exists, the parties agree and record a quote before work, or no hire occurs, as the OD-29 clarification above already provides.

A helper is **never** purchased outright. People are not property, and a follower's cost is the care and risk the character takes on, not a price.

## 4. Loyalty is standing

A helper's attitude toward a character is an F16 **standing** (−10 to +10) with a stated scope. It starts at **+1** for a hireling on a fair contract, at **+3** for an ally who shares the goal, at **+4** for a new follower, and at **0** for a contact. Standing changes only by evidenced events: ±1 minor, ±2 significant, ±3 major, exactly as F16 says. There is no morale roll (F12) and no automatic check.

| Standing | What the helper will do |
|---|---|
| +6 to +10 | Takes real risk or spends their own resources for the character |
| +2 to +5 | Does the job and covers ordinary risk |
| −1 to +1 | Does only the stated job |
| −5 to −2 | Refuses risky tasks, withholds effort, may quit at a natural break |
| −10 to −6 | Leaves, informs on or acts against the character if the fiction offers a way |

These are cues for the GM, not scripts; the helper still has their own goals and judgment. Loyalty to a faction is a separate entry ([Standing](#standing), U18-06).

**What moves standing.** Keeping promises, paying on time, sharing danger fairly and treating the helper with respect raise it. Breaking a contract, leaving them to danger, using them for something outside the agreement and abandoning them lower it. A helper who is badly used leaves; one who is well treated may bring the character trouble out of loyalty.

## 5. Acquiring and losing helpers

- **Hiring.** The GM sets availability from the setting and the market (F18, F22, F24). The hire is an F18 obligation: parties, scope, pay, duration, termination terms.
- **Persuading an ally.** F16 social checks and the ally's own goals. An ally is not owed.
- **Followers.** A follower arrives through play, not a purchase. They commit when a character has earned **+4 standing** with someone who wants a longer path: an apprentice, a rescued survivor, a mentee.
- **Leaving.** A helper leaves at the end of a contract, at a natural break, or when standing reaches −6. They are not removed arbitrarily by the GM and their departure should be foreshadowed.
- **Death.** A helper's death follows F13. A character may mourn or avenge; no rule demands either.

## 6. Quick reference

| Question | Answer |
|---|---|
| How many can I direct in a fight? | max(1, floor(PRE / 25)) |
| Do helpers get free actions? | No; they act on their own turns |
| Does my work crew use up that limit? | No. Only individuals you actively direct in the scene count (section 2a) |
| What do they cost? | 0.5×, 1× or 2× your daily earning for the job; +50% if dangerous |
| How do I know they will stay? | Their F16 standing; −6 or lower and they leave |
| Do they level up? | They use the normal NPC rules; no separate advancement |

## 7. Judgment-call register

1. Four helper kinds and their binding (contact, ally, hireling, follower).
2. Command limit max(1, floor(PRE / 25)).
3. Cost ratios 0.5×, 1×, 2× with +50% for hazard, using comparable daily earnings; F18A now supplies monthly context without a universal daily conversion.
4. Starting standing: hireling +1, ally +3, follower +4, contact 0.
5. Standing bands applied to helper behavior (the helper behavior table).
6. Followers commit at +4 standing; leave at −6.
7. People are never bought outright.

## 8. Acceptance

Not playtested; F36 must test whether helpers crowd the table or make parties safer than the design intends.

**Publication reference:** GM Handbook Block 4 includes a worked helper example; ratios, limits and standing thresholds unchanged (approved working defaults, U18-01).
