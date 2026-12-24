# Wave 3 Consolidated Owner Decision Package: E04-M1, E10-M1 and E16-M1

> **Approval record (CF-172).** Owner approved Option A for all ten decisions of this package (E04-M1-D01 to D04, E10-M1-D01 to D03, E16-M1-D01 to D03) and the nine binding clarifications, 2026-12-24 23:20Z. The package text below is preserved as presented; where a clarification adds to an option, the clarification governs. Implemented under CF-172.

Prepared 2026-12-24 for Jason, to be read with the [E03 Part 2 and E02-M1 package](E03-Part-2-Consolidated-Owner-Decision-Package.md). Read-only: nothing here is approved, no rule text exists, nothing is committed. Baseline: Cindrix main `543a626`. Prepared under AGENTS.md section 11 (CF-166, CF-171): only genuinely unresolved mechanical decisions, no baseline audit, no accepted mechanic reopened.

## 1. How to answer

Option A is the recommendation everywhere. "A for all" approves the package. Decisions are **E04-M1-D01 to D04**, **E10-M1-D01 to D03** and **E16-M1-D01 to D03**, ten in all. Together with the Part 2 package that is twenty-two decisions in one approval cycle.

Every recommendation keeps to what is already approved: no new die, pool, currency or action allowance, no catalogue, and no number unless the option says so and flags it as provisional.

## 2. Eligibility and order (dependency check, not a new audit)

| Package | Needs | Status | In this cycle |
|---|---|---|---|
| E04-M1 magic paradigm record, casting, learning, resistance | E01-M1, E03-M1 | Both accepted | Yes |
| E10-M1 creature and adversary record, quick builds, groups, morale | E01-M1 | Accepted | Yes |
| E16-M1 equipment method, item limits, shields, records | E01-M1 | Accepted | Yes |
| E01-M2, E02-M1 | E01-M1, E03-M1 | Eligible | E01-M2 done inside E01. E02-M1 is in the Part 2 package |
| Wave 4 and later (E04-M2, E05-M1, E06-M1, E07-M1, E08-M1, E09, E10-M2, E14-M1, E17-M1 and later) | A wave 3 milestone each | Not eligible until wave 3 is accepted | **No.** Their decisions (plan Decisions 7, 12 to 18) wait for their own cycle and are not asked here |

**Link to the Part 2 package.** None of the ten decisions below needs a Part 2 answer to be answered. One recommendation depends on a Part 2 recommendation staying as proposed: E04-M1-D01, E04-M1-D04 and E16-M1-D03 assume E03-M2-D05 Option A (no Foundation modifier values; values are supplied in the game profile and owner approved). If you choose D05 Option B, those three are revisited. E04-M1 spell learning also assumes E03-M2-D02 Option A (no talent or spell point budget).

## 3. Applied directly, not asked again

These are already approved and will simply be implemented.

| Applied | Source |
|---|---|
| Magic is optional; a game with no magic has no magical fields, resources or checks. Paradigms are selectable records; the Foundation defines interfaces, not spells, schools or cosmology. Each effect is an E03 ability record. No extra casting roll solely because an effect is magical. No mandatory universal mana system. Learned magic uses existing training and qualification; innate access is not mastery. Several paradigms may coexist with no assumed shared bonuses, pools or free cross-training. Improvisation, if chosen, needs a bounded permission and cost before play | RD-013 |
| Sustained effects state maintenance, capacity and compatibility before availability; there is no universal limit | E03 clarification 2 |
| Operator resources and equipment resources are distinct; shared power recorded once; depleted is not broken | RD-022 |
| Three NPC record tiers; nine descriptive roles as an optional aid; individual, coordinated and collective grouping; event-driven morale with five descriptive responses and no morale statistic; retreat and nonlethal defeat as legitimate outcomes, with uncontested withdrawal needing no roll | RD-004 (owner approved) |
| Armor 0 to 3 and a total protection cap of 3 for harm; resistance and harm protection kept apart | Combat section 5; E01-D10; E03 clarification 4 |
| Existing quick builds, archetypes and F12C group rules stay unchanged | RD-004, GM-05A |
| Creature attributes above 100 and scaling | Not here: plan Decision 7 belongs to E10-M2 (wave 4) |

## 4. E04-M1: Magic paradigm record and casting

### E04-M1-D01. How is a magical cost set?

Stamina spending amounts are an open item Part 1 left for the first module that needs one. Existing Stamina: Smax = floor((CON + WIL) / 2), with a quarter restored per quiet hour.

| Option | Effect |
|---|---|
| **A (recommended).** The Foundation approves **no Stamina or other cost amount**. A paradigm chooses its cost type from the approved list (Stamina, consumed materials under F17, time, charges, obligations, or none) and states its amounts as profile values the owner approves, using no new pool. Examples use "[game value]". | No unapproved number, no calibration debt; every game states its own costs |
| B. Provisional reference scale for Stamina by effect size, flagged for playtest. | A game can run magic out of the box, but it adds numbers to approve and calibrate before any magic design exists |

### E04-M1-D02. How does a target resist a spell that does no harm?

Part 1 section 10.3 makes a non-harm effect that requires resistance unavailable until an adequate procedure is approved.

| Option | Effect |
|---|---|
| **A (recommended).** One universal reference procedure: the target makes the existing opposed or passive check under Resolution, using the attribute the effect's record names (CON for bodily exposure, WIL for pressure, as already used), with the effect's own check as the opposing result. No new roll, die or number. Added to Part 1 section 10 by approved extension, so every later module can cite it. | Closes the Part 1 gap once; E07 and E09 reuse it |
| B. Each paradigm defines its own procedure. | Flexible, but duplicates procedures and risks inconsistent results across modules |

### E04-M1-D03. Can magic heal injury?

| Option | Effect |
|---|---|
| **A (recommended).** A healing effect restores HP only. An injury remains and recovers under the existing Injuries and Recovery rules. A game that wants a magic treatment of injury writes it as an owner-approved exception in its profile. | Matches the plan's required test; protects the injury and recovery design |
| B. Allow a paradigm to remove or speed injuries by default. | Popular, but overrides the accepted recovery rules |

### E04-M1-D04. Magical skills and a reference paradigm

| Option | Effect |
|---|---|
| **A (recommended).** The Foundation supplies **no magic skill list and no reference paradigm**. A paradigm names the existing skills and competencies it uses, or a game-defined skill written through the existing skill-definition procedure. The file carries non-normative illustrations (no magic, one paradigm, two paradigms sharing and not sharing costs, interrupted casting, cross-training) with "[game value]". | Honors "interfaces, not spells"; nothing to calibrate |
| B. Ship one provisional reference paradigm with skills, costs and learning units. | Faster to play, but adds numbers and setting assumptions |

## 5. E10-M1: Creature and adversary record, quick builds, groups, morale

### E10-M1-D01. Which check decides a morale event?

RD-004 approved event-driven morale using existing D100 and psychological pressure mechanics, but did not name the check.

| Option | Effect |
|---|---|
| **A (recommended).** At a trigger the GM may decide the response narratively when obvious; otherwise one **group-level** D100 check per trigger, using the group's Willpower under the existing pressure procedure, with no morale statistic. The result chooses among the five descriptive responses. Responses cause no penalty on their own; existing conditions do. | Uses the existing check; no new statistic or tracker |
| B. A fixed morale rating on each creature record. | Quick to read, but adds the statistic RD-004 rejected |

### E10-M1-D02. A strong single opponent without extra turns

| Option | Effect |
|---|---|
| **A (recommended).** An elite or leader is built from the existing record: higher attributes within the current limits, an E03 special ability where needed, and bodyguards or followers as a group. It takes **no extra action, no extra reaction and no action exception**. Anything needing attributes above 100 waits for E10-M2. | Respects Time and Actions; no new action rule |
| B. A named "boss action" allowance. | Familiar and dramatic, but is an action exception requiring owner approval and balance work |

### E10-M1-D03. Swarms and collective records

| Option | Effect |
|---|---|
| **A (recommended).** A swarm is a collective record under the existing F12C group rules: one record, resolved as a unit, splitting into smaller groups with injuries carried over and no bonus for size alone. No new swarm damage or area rule. | Reuses F12C; nothing new to calibrate |
| B. A dedicated swarm damage rule. | Better flavor, but adds a mechanic and numbers |

Placement is routine and delegated: the creature record extends Game Master/NPCs.md and adds a creature template.

## 6. E16-M1: Equipment method, item limits, shields, records

### E16-M1-D01. Durability scale

The 1 to 5 durability scale is Proposed only, and must be approved or dropped inside this package.

| Option | Effect |
|---|---|
| **A (recommended).** Drop it. Wear and damage use the existing F21 condition states and repair steps. | No second scale; nothing new to calibrate |
| B. Approve the 1 to 5 scale as an optional detail. | Finer wear, but needs conversion rules and calibration |

### E16-M1-D02. How do shields work?

| Option | Effect |
|---|---|
| **A (recommended).** A shield is an item whose protection is harm protection **inside the cap of 3**; using it as an active defense uses the character's one existing reaction, declared before the roll, so it never adds a reaction or stacks past 3. Shield values come from the game profile within the four existing harm profiles. | Fits Combat section 5 and Time and Actions; no new reaction |
| B. A shield gives a separate defense bonus on top of armor. | Strong shields, but breaks the protection cap and adds a modifier |

### E16-M1-D03. How are item properties valued?

| Option | Effect |
|---|---|
| **A (recommended).** A property is an item-borne E03 ability record. Its value is set by comparing with the nearest F12A entry and must stay inside existing limits (armor 0 to 3, the four harm profiles, no unapproved stacking); anything beyond needs owner approval. The Foundation supplies **no property list or value table**. Workmanship and material give no automatic bonus. Every F12A entry must be reproducible with the method. | A method, not a catalogue; consistent with RD-022 |
| B. Provisional property table with values. | Ready to use, but adds many numbers and a calibration burden |

## 7. If you approve

One cycle follows the accelerated workflow: E03-M2 and E02-M1 (Part 2 package) and E04-M1, E10-M1 and E16-M1 are implemented in dependency order within wave 2 and wave 3, with one consolidated verification for the wave. E04-M1 takes the new Part 1 resistance extension (D02 Option A) as a small approved amendment. No mechanic outside the answered decisions changes. Calibration and playtesting remain outstanding.

**Recommendation: A for all ten decisions.**
