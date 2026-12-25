# Example of Play

```
Aid: Example of Play | Kind: guide
Audience: Shared (what the players and the GM say and see at the table; no GM-only passage; the GM's private preparation and the opponent's numbers are in the GM notes)
Foundation baseline: Cindrix-ttrpg-foundation, branch claude/project-thread-x9cvol, Closing Package 2 rejection-correction round (CF-305)
Ruleset revision (Character Creation 7.1.16): copy the date stated there | Aid revision: CP2-2 (2026-12-25)
Controlling rules: CAN-023 Resolution (R01 to R03, GM chance roll, R06); CAN-027 Time and Actions (F11 1, 3, 4, 4.1; F11A Help); CAN-005 Combat (F12 Resolution, Harm and protection); CAN-014 Injuries and Recovery (F13 Health and injury, Recovery); CAN-022 Psychology (F14 Pressure and resilience, Bands, Recovery); CAN-094 Universal Progress Tracking (sections 2 to 6); CAN-016 Investigation (case construction)
Modules required: none (core procedures only)
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it (Help, rolled initiative conversion and other items that still need playtest).
This aid is derived. It is not rules authority.
```

**This is a genre-neutral, fictional illustration.** The people, places and events are invented for this example only. They are not canon, not a default setting and not an approved character build. **Every die result is an illustrative roll chosen to show a procedure. It is not a probability or a recommendation.** Every number that a rule produces is shown with its working so you can check it against the rule. The example uses the Standard preset and standard mortality, and adds no mechanic. If anything here differs from a rule, the rule governs.

Nothing here is an instruction for real-world action. The conflict is a fictional tabletop scene.

## The table

**Rin** (a player's character) and **Oskar** (another player's character) are looking into whether a shipment record in a river-town storehouse was falsified. **Garrick** is the storehouse caretaker, played by the GM. The GM keeps the opponent's numbers; the players hear only what the GM announces, as at a real table.

Recorded values, taken from each player's own sheet (the skill values are illustrative recorded targets; how a real sheet reaches them is the job of [Skills](../../Rules%20and%20Mechanics/Skills.md) and [Character Creation](../../Rules%20and%20Mechanics/Character%20Creation.md)):

| | Rin | Oskar |
|---|---|---|
| Attributes (effective; Base plus Modifier, Modifier 0) | STR 45, CON 50, DEX 55, INT 60, PER 55, WIL 50, PRE 35 (Base total 350) | DEX 50, PER 50 (others not needed here) |
| Health (HP) | max 9 = floor((45 + 50) / 10) | not needed |
| Resilience P | 50 = floor((50 + 50) / 2) | not needed |
| Initiative; modifier IM | 55 = floor((55 + 55) / 2); IM 0 | 50 = floor((50 + 50) / 2); IM 0 |
| Skills | Research 55 (competency III, +10); Close Combat 40 (competency II, +5) | Medicine 50 (qualified care provider for this illustration) |
| Current stress | 0 | 0 |
| Armor | none (0) | not needed |

Rin's weapon for this scene is an ordinary hand-held object that the GM and Rin's player have agreed, from the game's equipment entries, belongs to the **Moderate** harm profile. Which equipment entry gives which profile is game content; this example only needs the profile.

The campaign clock starts at **Day 1, 09:00**. One clock exists for the whole campaign. Real-world time never advances it ([Time and Actions, section 1](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#1-shared-clock)).

## Scene 1: Framing the scene (no roll)

**GM:** "The storehouse ledger is open on the counter. One page lists the same shipment as received twice. A river-side registry is across the lane."

**Rule.** Obvious information the characters can see is simply given; no roll is made to learn it ([R01](../../Rules%20and%20Mechanics/Resolution.md#r01-direct-attribute-checks), [Investigation, case construction](../../Rules%20and%20Mechanics/Investigation.md#case-construction)). The GM also states the stakes before any roll that matters: "Learning which entry is unsupported may take time, and Garrick would rather no one looked."

**Record.** Nothing yet except the clock (09:00).

## Scene 2: One uncertain check, a failure, and a legitimate retry

**Declare (Rin):** "I'll check the registry's public index to see who certified the duplicate entry."

**Rule.** Learned technique matters, so the check uses the skill, not a raw attribute. The GM chooses **one** difficulty for the task, here challenging (−10), and declares the time before the roll: **30 minutes**. Skill plus the **highest** applicable competency bonus once, plus the difficulty, clamped to 1 to 99 ([R01 to R03](../../Rules%20and%20Mechanics/Resolution.md#r03-difficulty-and-modifier-handling); [competency bonus](../../Rules%20and%20Mechanics/Resolution.md#competency-bonus-existing-approved-values)).

**Target.** 55 + 10 − 10 = **55**.

**Dice (illustrative).** D100 = **61**. Above 55, so a **failure** ([outcome bands](../../Rules%20and%20Mechanics/Resolution.md#d100-outcome-bands-r06)).

**Result.** The index is incomplete and Rin does not learn the certifier. The declared 30 minutes are spent: clock **09:30**. A failed action consumes its declared time ([Time and Actions, section 3](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#3-resolution-procedure)). The duplicate entry is still there: no essential clue is lost to a failed roll.

**Can she just roll again?** Not unchanged. A retry needs changed circumstances, new information, new resources or meaningful extra time with a declared cost ([R02](../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks)). Rin chooses a different route instead: she will ask the registry clerk.

**Is the clerk in today?** Nothing the characters did decides this, and no skill applies, so the GM uses a **chance roll** ([GM chance roll](../../Rules%20and%20Mechanics/Resolution.md#gm-chance-roll)): the GM declares the event and its probability before rolling one D20. "A 35% chance" is a D20 target of **7** (each face is 5 percentage points; 35 / 5 = 7). The event occurs on a result at or under the target. D20 = **7** (illustrative): the clerk is in. A natural 1 or 20 would have had no special effect.

**The clerk's willingness.** Whether the clerk cooperates is a separate question. The GM judges that answering a polite question about a public index is routine, so there is **no roll**. The clerk names the certifier. The walk across the lane and the conversation take **10 minutes** (declared): clock **09:40**.

**Retry, now legitimate.** There is new information, so Rin may try the index search again. The clerk's pointer makes the search straightforward, so the GM sets the difficulty to standard (0) and declares **15 minutes**.

**Target.** 55 + 10 + 0 = **65**. **Dice (illustrative):** D100 = **27**. For target 65, strong is at or under floor(65 / 2) = 32 and exceptional at or under floor(65 / 5) = 13, so 27 is a **strong success**: the intent is achieved with a small extra benefit in time, quality, subtlety or information ([reading results](../../Rules%20and%20Mechanics/Resolution.md#table-communication-and-reading-results)). The GM gives the certifier's name and also the date the entry was certified. Clock **09:55**.

**Record.** Clock 09:55; the certifier's name and the date as evidence (what was seen, not yet what it proves).

## Scene 3: Working together on a long task

**Declare (Rin):** "I'll reconstruct from the damaged ledger pages which shipments the certifier signed. Oskar will help."

**Rule.** Sustained work is an **extended task**, tracked on one tracker ([Universal Progress Tracking, section 4](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#4-declared-before-work-begins)). **Before work begins** the GM declares the goal and completion condition, the size, the work interval, the lead competency, the difficulty and any deadline. Here: a **moderate task, size 6**; the work interval is **30 minutes**; difficulty challenging (−10); lead skill Research; no deadline and no danger trigger.

**Cooperation.** One qualified lead does the delicate work and the others help under the ordinary assistance rule: a helper adds **+5** and a helper makes no check of their own ([UPT section 5](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#5-cooperation); [R02](../../Rules%20and%20Mechanics/Resolution.md#r02-assistance-retries-and-extended-checks)). Oskar contributes as a helper this interval and not in parallel.

**Target for every interval.** Research 55 + 10 (competency III, highest only) − 10 (challenging) + 5 (one helper) = **60**.

**Progress.** Failure 0; standard or strong success +1; exceptional or critical success +2 ([UPT section 3](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#3-advancing-progress)). For target 60: strong is at or under 30, exceptional at or under 12.

| Interval | Clock at end | Illustrative D100 | Degree | Progress | Tracker (6 boxes) |
|---|---|---:|---|---:|---|
| 1 | 10:25 | 41 | standard | +1 | 1 / 6 |
| 2 | 10:55 | 78 | failure | 0 | 1 / 6 |
| 3 | 11:25 | 25 | strong | +1 | 2 / 6 |
| 4 | 11:55 | 9 | exceptional | +2 | 4 / 6 |
| 5 | 12:25 | 55 | standard | +1 | 5 / 6 |
| 6 | 12:55 | 28 | strong | +1 | 6 / 6 |

**Result.** The tracker reaches its size at interval 6, so the task is **complete with no further completion check**. A failure (interval 2) lost no progress. Any progress beyond 6 would have been discarded, not carried to another task ([UPT section 6](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#6-interruptions-retention-and-completion)). The tracker is kept once, as 6 / 6 **or** as six boxes, never both, and removed when done.

**Record.** Clock **12:55**. The reconstructed list is evidence. The GM states plainly that the list shows a pattern; it does not by itself prove motive. The case is not closed, and the players choose the next lead. A second, independent route to the same conclusion exists for the players to find, because no essential conclusion hangs on one clue or one roll.

## Scene 4: Pressure

The GM tells the players what their characters can perceive before they commit: "Garrick has seen you with the pages. He is blocking the door and has a heavy tool in his hand. You can leave by the side lane, call for help, talk, or stand your ground." Rin's player chooses to stand her ground. The walk back takes **20 minutes** (declared): clock **13:15**.

**Declare (GM):** this is a distinct, consequential event: serious personal danger. The GM sets the intensity before the roll: **moderate, intensity 10** (low is 5, moderate 10, high 20).

**Rule.** One D100 Willpower check, using the ordinary rules ([F14 Pressure and resilience](../../Rules%20and%20Mechanics/Psychology.md#pressure-and-resilience)). There is no separate pressure die, and an unchanged repeated stimulus would not call for another roll.

**Target.** Rin's WIL **50**, standard difficulty: 50. **Dice (illustrative):** D100 = **63**: a failure. A failure adds the **full intensity** to stress: 0 + 10 = **stress 10**.

**Band.** Resilience P = 50. The strained threshold is max(1, ceil(50 / 2)) = **25**. Stress 10 is below it, so Rin is **composed** and carries no penalty yet. Rin keeps full control of her character's decisions; stress never forces a response.

**Record.** Stress 10 (one record; no duplicate "fear" note).

## Scene 5: One encounter

**Stakes and awareness.** The GM confirms stakes, who is aware, positions in words (engaged range, no map or grid) and that Rin can still withdraw. All three are aware. No one gets a free round or an automatic hit.

**Initiative.** Each participant rolls **one D20** once and adds the initiative modifier IM = floor((Initiative − 50) / 10) ([F11 4.1](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#41-initiative-roll-d20), [PROVISIONAL] conversion, playtest outstanding). Illustrative rolls: Oskar 15 + 0 = **15**; Rin 13 + 0 = **13**; Garrick (the GM announces his result) **11**. The order is Oskar, Rin, Garrick, highest first. Each round is **six seconds**; each participant has one main action, one movement and one reaction per round.

### Round 1

**Oskar (15): Help.** Oskar spends his main action to help Rin ([F11A Help, 3.2](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#32-help-p), [PROVISIONAL]). Rin's next check before Oskar's next turn gets **+5**.

**Rin (13): attack.** Garrick declares his reaction, **evasion**, before dice. Rin's attack target: Close Combat 40 + 5 (competency II) + 5 (Help) = **50**. Illustrative D100 = **19**: strong (at or under floor(50 / 2) = 25; exceptional would need 10 or less). The GM rolls for Garrick and announces: **standard success**. The attacker must succeed and **strictly win**; a strong success beats a standard success on degree alone, so no signed margin is needed. **It is a hit.**

**Harm.** One D20 = **9** (illustrative): base harm 2 (6 to 10 = 2). Add the weapon's Moderate profile +1 and the strong degree +1 = 4, then subtract the target's armor. The GM announces Garrick's armor reduces it by 1: penetrating harm **3** ([F12 Harm and protection](../../Rules%20and%20Mechanics/Combat.md#harm-and-protection)). Three post-protection harm is a **moderate** injury (2 to 3): directly affected tasks take **−10** ([F13 Health and injury](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury)). The GM reduces Garrick's HP by 3.

**Garrick (11): attack.** Garrick attacks Rin. Rin declares her **Close Combat defense** reaction before dice. Rin's defense target: 40 + 5 = **45**. Illustrative D100 = **14**: strong (at or under 22; exceptional at 9 or less). The GM announces Garrick's attack as **standard**. Garrick does not strictly win, so **no hit**. Garrick's moderate injury already counts against his own attack target.

### Round 2

Oskar uses his main action to keep the way out clear (no check; nothing uncertain). **Rin (13)** uses incidental speech to offer Garrick a way to stop and does not attack.

**Garrick (11): attack.** Rin declares **DEX evasion** (target 55). Illustrative D100 = **40**: standard (at or under 55; strong needs 27 or less). The GM announces Garrick's attack as **strong**. A strong success beats a standard success: **Garrick hits.**

**Harm to Rin.** One D20 = **16** (illustrative): base 4 (16 to 20 = 4). Add Moderate +1 and strong +1 = 6; Rin has no armor (0): penetrating harm **6**, a **severe** injury (4 to 6): directly affected tasks take **−20**. Rin's HP: 9 − 6 = **3**.

**Ending the encounter.** The stakes are resolved: the GM, voicing Garrick, lowers the weapon. Surrender is a legitimate ending and takes no roll. Unused actions expire. The clock advances once for the **two completed rounds**: 2 × 6 = **12 seconds**, clock **13:15:12**. No one chooses a death or a hit; no one was reduced to 0 HP.

**Record.** Rin: HP 3 / 9, severe injury, stress 10. Garrick: moderate injury (his HP is the GM's record). Oskar: no change. One encounter record, not three.

## Scene 6: A check while hurt

Later the same afternoon Rin wants to carry the ledger case up a ladder. The GM rules this is a physically demanding task directly affected by her injury and sets it **challenging (−10)**. Rin's Athletics is **45**. The GM declares one minute for the attempt, within the ten minutes the group spends securing the scene; on failure the case stays below and Rin must choose another way to move it.

**Order of operations** ([stacked penalties](../../Rules%20and%20Mechanics/Resolution.md#stacked-penalties-order-and-cap-quick-start-casual-and-standard)). (1) **Feasible?** The raw injury, stress and condition penalties total −20 (severe injury −20, composed stress 0, no condition): not worse than −40, so a roll is allowed. (2) **Cap:** the combined injury, stress and condition penalty is capped at −30 in the Standard preset; −20 is within the cap. (3) The difficulty is applied separately, outside the cap. (4) Add, clamp and roll.

**Target.** 45 − 20 − 10 = **15**. Illustrative D100 = **11**: standard success (strong at or under floor(15 / 2) = 7; exceptional at or under floor(15 / 5) = 3). Rin gets the case up the ladder. She spends the declared minute, already accounted for in the next scene's ten-minute interval; no extra clock advance or automatic injury is added.

## Scene 7: Time passes and recovery

The group spends 10 minutes securing the scene: clock **13:25:12**. Oskar, a qualified provider with adequate supplies for the illustration, tends Rin. The GM then advances the clock **one 24-hour recovery interval**. The GM may skip the narration of the day; mechanical durations are unchanged by how quickly the story moves ([GM authority over time advancement](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#gm-authority-over-time-advancement-owner-approved-2026-12-24)).

**HP.** Stable, eligible rest restores HP according to the recovery index R = floor((2 × CON + WIL) / 3) = floor((100 + 50) / 3) = **50**. Below 60 the rest restores **1 HP** per 24 hours. One qualified care assessment per 24 hours can add 1 HP on a **strong or better** result with adequate resources. Oskar's Medicine target is 50, standard difficulty; illustrative D100 = **20**: strong (at or under 25). That adds **+1**. Total this interval: 1 + 1 = 2 (the maximum is 3). Rin's HP: 3 + 2 = **5** ([F13 Recovery](../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery)).

**When the injury penalty ends.** The −20 ends only when **both** are true: HP is back to maximum **and** the minimum eligible rest for a severe injury (7 days) has passed. If no further care result is strong, Rin gains 1 HP per day and reaches 9 HP on day 5; the penalty still stands until day 7.

**Stress.** Rin's stress is 10. Adequate eight-hour sleep reduces stress by 20 instead of the hourly amount for the same hours, clamped at 0: stress **0** ([F14 Recovery and support](../../Rules%20and%20Mechanics/Psychology.md#recovery-and-support)).

## End of the session: what is written down

At session close the GM writes **one** session record: the actual elapsed date and time, what changed in the world, resources spent, injuries and conditions and eligible recovery, evidence and open projects, and what the players might do next ([GM-18, minimum session record](../../Game%20Master/Campaign%20Management.md#minimum-session-record); see the GM notes). For this example: Day 2, about 13:25; Rin HP 5 / 9 with a severe injury (penalty continues), stress 0; Garrick moderate injury; the reconstructed list as evidence with its limits; the certifier's name; no standing change unless the GM rules one is warranted. No experience is awarded automatically. Dice results were never recorded as evidence.

## What this example is not

It does not set a default tone, setting, weapon, armor or difficulty. The GM's choices (difficulties, durations, intensity, the caretaker's willingness to stop) are scene choices inside existing rules. It uses no Proposed procedure: no aim bonus, no special surprise handling and no Delay or Ready. It has **not been playtested** and no human has used it to learn the rules; that test belongs to a derived game under CF-309. The arithmetic was recomputed step by step by script; see [Example of Play Verification](../../Validation/Release%20Acceptance/Closing%20Package%202%20Evidence/Example%20of%20Play%20Verification.md).
