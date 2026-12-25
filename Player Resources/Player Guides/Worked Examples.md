# Worked Examples

```
Aid: Worked Examples | Kind: guide
Audience: Shared (players and GM; no GM-only passage)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Ruleset revision (Character Creation 7.1.16): 2026-12-25 | Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-023 Resolution (R01 to R03, R06, GM-01 source-checked examples, difficulty example); CAN-005 Combat (harm calculator); CAN-094 Universal Progress Tracking (section 10 and Resolution example 4); CAN-014 Injuries and Recovery
Modules required: none (examples 1 to 8 core; example 9 uses the progress tracker, core)
Status classes shown: Approved; [PROVISIONAL] where the owning rule marks it.
This aid is derived. It is not rules authority.
```

Every number below is taken from an example already printed in the controlling rule, or is computed from those numbers by the rule's own formula; where an example adds an illustrative figure it says so. **Nothing here is a new value, and no example is a default.** Each example shows: **declare, rule, dice, result, what gets recorded**. Failure, routine and impossible actions are included because learning only from successes teaches the wrong lesson.

## 1. A routine action (no roll)
**Declare:** "I walk across the room to the door and open it." **Rule:** routine and uncontested actions succeed without a roll ([R01](../../Rules%20and%20Mechanics/Resolution.md#r01-direct-attribute-checks)). **Dice:** none. **Result:** it happens. **Record:** nothing, unless time or resources matter.

## 2. An impossible action (no roll)
**Declare:** "I leap across a gap that no character could possibly cross." **Rule:** impossible actions fail without a roll; spending time alone does not make them possible ([Time and Actions 3](../../Rules%20and%20Mechanics/Time%20and%20Actions.md#3-resolution-procedure)). **Dice:** none. **Result:** the GM explains the barrier; the player may choose another approach. **Record:** nothing.

## 3. A raw-ability check, success
**Declare:** "I lift the fallen beam." **Rule:** raw capacity uses the full effective attribute; a challenging task is −10 (R01, R03). Example source: STR 65 (Base + Modifier already added), challenging −10. **Target:** 65 − 10 = **55**. **Dice:** D100 = **22**. **Result:** strong success (strong is at or under floor(55 / 2) = 27). The beam is lifted with a small extra benefit in time, quality, subtlety or information. **Record:** nothing permanent.

## 4. A skill check that fails (the roll is above the target)
**Declare:** "I try to defeat an extremely hard lock." **Rule:** skill target with one difficulty. Example source: skill 60, severe −30. **Target:** 60 − 30 = **30**. **Dice:** the source example shows a roll of **26**, a standard success (strong would need 15 or less). **A roll of 31 to 99 would be a failure** (the intent is not achieved and the declared consequence applies); **100 is a critical failure** (the consequence plus a complication). **Retry:** not again unchanged; only with changed circumstances or a declared cost (R02). **Record:** the consequence the GM declared.

## 5. Two helpers, a difficult task
**Declare:** "We all work on the stuck hatch." **Rule:** one lead rolls; up to two eligible helpers add +5 each (maximum +10). Example source: skill 55, two helpers +10, difficult −20. **Target:** 55 + 10 − 20 = **45**. **Dice:** one D100 by the lead only. **Result:** read by degree as usual; helpers share the consequences. **Record:** nothing permanent.

## 6. Clamping the target
**Declare:** a very easy task on a very high attribute. Example source: attribute 95, very easy +30. **Target:** 95 + 30 = 125, **clamped to 99**. **Dice:** any D100. **Result:** 99% success; a natural 100 is still a critical failure.

## 7. Penalties from injury, stress and a condition
**Declare:** a hurt, frightened character tries a hard task. The penalty figures are the worked case in Combat F12B 1 (raw injury −20, stress −10, condition −10 = −40, capped to −30); the skill 60, competency III (+10) and challenging (−10) are illustrative additions, computed with the stated rules (Standard preset). **Rule:** feasibility first on the raw penalties (−20 −10 −10 = −40, not worse than −40, so a roll is allowed); then the combined injury, stress and condition penalty is **capped at −30**; difficulty is applied outside the cap. **Target:** 60 + 10 − 30 − 10 = **30**. If the raw penalties had been −60 the task would be **infeasible**, not a capped roll. **Record:** nothing new.

## 8. An opposed attack and the harm it causes
**Declare:** "I attack the guard; the guard defends." **Rule:** the defender declares a reaction (evasion or Close Combat) **before dice**; both roll; the attacker must **succeed and strictly win** (degree first, then signed margin). A tie or both failing means **no hit**. For example, an attacker's standard success against a defender's strong success is **no hit** (the defender's degree is higher); a strong success against a standard success **is a hit**. At the **same degree**, the larger signed margin (target minus natural roll) wins and equal margins tie: attacker target 50 rolling 35 (margin 15) against defender target 40 rolling 30 (margin 10), both standard successes (standard is above floor(T/2) and at or under T), is a hit; if the margins were equal it would be no hit. (Illustrative numbers; the definition is Resolution, Before the roll, step 4.) **Harm** (source: the harm calculator): High profile (+2), D20 = **12** (base 3), strong success (+1), armor 2: 3 + 2 + 1 − 2 = **4 penetrating harm**. **Result:** 4 is **severe** (4 to 6), so directly affected tasks take **−20**. **Record:** penetrating harm 4; HP reduced by 4 but not below 0; the severe injury and its affected tasks; any condition. If HP reaches 0 the character is **incapacitated, not dead**.

## 9. A multi-interval task
**Declare:** "I will rebuild the engine." **Rule:** the GM sets a tracker before work (the example uses a moderate task, size 6). Each interval: failure 0, standard or strong +1, exceptional or critical +2. Example source results: standard, strong, failure, exceptional, standard, strong = +1, +1, 0, +2, +1, +1 = **6** in six intervals. **Result:** the task is complete at 6/6 with **no further completion check**. **Record:** the single tracker (as 6/6 or as six boxes, not both), then remove it.

**A complete connected play sequence** (framing, checks, retry, extended task, pressure, an encounter, injury, recovery and the session record) is in the [Example of Play](Example%20of%20Play.md); these numbered examples are single-procedure fixtures taken from the rules.

Sources: [Resolution, Source-checked worked examples](../../Rules%20and%20Mechanics/Resolution.md#source-checked-worked-examples); [Combat 3](../../Rules%20and%20Mechanics/Combat.md#3-harm-and-protection-calculator); [Resolution, Stacked penalties](../../Rules%20and%20Mechanics/Resolution.md#stacked-penalties-order-and-cap-quick-start-casual-and-standard); [Universal Progress Tracking 3](../../Rules%20and%20Mechanics/Universal%20Progress%20Tracking.md#3-advancing-progress).
