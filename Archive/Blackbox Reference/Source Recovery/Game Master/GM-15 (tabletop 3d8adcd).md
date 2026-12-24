# GM-15 — Resolution Desk Reference and Example of Play

**Status: Editorial GM aid; playtest required.** Recovered and expanded from [original GM-15](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Resources/GM-Support/GM-15-RESOLUTION-DESK-REFERENCE-AND-EXAMPLE-OF-PLAY.md). Drawn from current tabletop rules, not a competing rule owner. See [R01–R06 and GM-01](../Rules%20and%20Mechanics/Resolution.md), [Skills](../Rules%20and%20Mechanics/Skills.md), [F11](../Rules%20and%20Mechanics/Time%20and%20Actions.md), [F15](../Rules%20and%20Mechanics/Investigation.md) and GM-02 above. The examples illustrate handling, not new canon, balancing evidence or approval.

## 1. Decide whether and what to roll

| Situation | Procedure |
|---|---|
| Obvious fact, routine feasible act | Describe it; no roll. |
| Impossible, blocked or outside capability | No roll; explain barrier and options the character could know. |
| Uncertain raw ability | Full effective attribute (Base + signed Modifier once), R01. |
| Learned technique matters | Relevant skill and applicable competency, R01–R03. Do not substitute an attribute merely for higher odds. |
| Active opposition | Each side makes applicable check; compare categories, signed margins if necessary. |
| Sustained effort | R02 extended check; declare intervals, progress target, resources and consequences. |
| Independent circumstance | Optional R04 D20 alongside D100, if justified; not a replacement for the ability check. |
| Pure probability outside existing procedures | GM chance D20; no skill, attribute or Luck modifier. |
| Meaningful distinct stress event | WIL check under F14 with declared intensity. |
| Harm or initiative | D20 governed by the specific F11/F12 procedure, not a D100 ability roll. |

## 2. Build the target and adjudicate

Use recorded skill target (attribute base contribution, learned allocation, applicable effective-attribute adjustment) or effective attribute as appropriate. Apply relevant specialization and the highest applicable competency bonus once: levels untrained/I/II/III/IV/V = 0/0/+5/+10/+15/+20. Do not re-add a value already included on the sheet. One inherent difficulty, then distinct situational modifiers and permitted assistance.

| Difficulty | Very easy | Easy | Favorable | Standard | Challenging | Difficult | Severe | Extreme |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Modifier | +30 | +20 | +10 | 0 | −10 | −20 | −30 | −40 |

**Feasibility and penalties:** raw combined injury, stress and condition penalties worse than −40 make the task infeasible. Quick Start, Casual and Standard then cap that combined penalty at −30; Advanced/Simulation do not; Custom follows its chosen modules. Apply difficulty separately; add distinct bonuses, clamp target to 1–99 last. Do not cap all modifiers together.

| D100 (highest category first) | Result | Extended progress |
|---|---|---:|
| 01 | Critical success | 4 |
| ≤ floor(T/5) | Exceptional success | 3 |
| ≤ floor(T/2) | Strong success | 2 |
| ≤ T | Standard success | 1 |
| > T, excluding 100 | Failure | 0 |
| 100 | Critical failure | 0 and declared setback |

Signed margin = target − roll. In opposed checks, compare category first, margin second; exact tie preserves status quo, both fail means neither accomplishes intended action. Relative-only contests may compare failed rolls for placement, not to grant successful action. Combat additionally requires the attacker to succeed and strictly win.

**Examples:** Search 55, hidden nonessential letter, standard difficulty, roll 31 = standard success; obvious accessible evidence needs no roll. A Stealth 45 roll 30 (standard) loses to Search 40 roll 20 (strong), so observer spots hider. Effective STR 65 +3 = 68, challenging −10 → 58; roll 27 = strong (exceptional ≤11, strong ≤29). Skill 55, two materially relevant helpers +5 each, difficulty −20 →45; roll 36 = standard. Helpers share applicable consequences; do not award bonus and roll independently for the same contribution. A target 60 roll 29 (strong, margin 31) beats target 90 roll 50 (standard, margin 40). Targets 60 and 50 rolling 40 and 30 both standard, margins 20: tie, no change. Raw injury −20, stress −10, condition −10 = −40; in Standard cap at −30, skill 65 with difficulty −10 becomes 25, whereas Advanced becomes 15. Raw −60 remains infeasible even with bonuses.

## 3. Failure, retries and sustained work

State meaningful stakes and costs first. Failure can mean time, resource cost, incomplete result, lost opportunity or escalation as established. Do not erase accessible obvious evidence. Retry only when changed circumstances, new information/resources or meaningful additional time with a declared cost justifies it. Optional push is once for a plausible failed noncritical check, with extra risk and cost declared before the new roll; original consequences remain. No push for irreversible instantaneous events, unchanged opposed checks, critical failure, extra combat action or free extended interval.

**Worked retry:** research target 52, 15 minutes per attempt. Roll 71 fails; 15 minutes spent, no corroboration. A new archive index enables a justified second 15-minute attempt. The GM chooses unchanged target 52; roll 24 strong. Total 30 minutes, first failure's time not refunded. Alternatively if using optional push, state the additional risk (e.g., losing remaining archive access on another failure) and cost before the roll; the same time and consequence limits apply.

**Worked extended task:** catalogue reconciliation, substantial target 6 progress, target 60, 30-minute intervals, four intervals available, declare lost progress on critical failure. Rolls 25 (strong +2), 76 (failure +0), 10 (exceptional +3), 41 (standard +1). Progress 2→2→5→6, total two hours. Had the second roll been 100, progress would drop to 1, not incur a second equivalent cost by default. Default progress targets 3 simple, 6 substantial, 10 complex. Stop/resume retains progress unless deterioration is justified. No extra roll for same interval or overflow reward. Project-specific procedures take precedence.

## 4. Independent uncertainty and pressure

| R04 D20 | Category |
|---:|---|
| 1–3 | Major complication |
| 4–7 | Minor complication |
| 8–17 | Neutral |
| 18–20 | Opportunity |

Declare plausible independent categories before D100; they do not reverse the primary result. Example: successful repair with D20 6 uses an additional available spare part (declared minor complication), repair still succeeds. If no independent uncertainty, omit R04.

GM chance is separate: declare an ungoverned event and probability first, one D20, event occurs on roll ≤ target. Each face = 5%; common targets 2/5/10/15/18 = 10/25/50/75/90%. A 35% chance of a clerk still being available needs ≤7; roll 7 means present. No critical effects, character modifiers, spendable Luck or Condition Rating. Whether the clerk cooperates is a separate uncertainty.

F14 pressure: declare low 5, moderate 10 or high 20 intensity, one WIL check. Standard success adds floor(intensity/2), strong or better adds 0, fail adds intensity, critical fail adds intensity+5; clamp stress 0–100. Thresholds relative to resilience P: strained max(1,ceil(P/2)), pressured max(1,P), overwhelmed max(1,min(100,P+25)). Highest band only, −5/−10/−20 on affected tasks. No repeated rolls for unchanged stimulus and no compelled character response.

## 5. Example of play — the warehouse ledger

**Illustrative Core-era scene, 2026; Standard mode and mortality, no optional push or R04.** Mara Osei is an illustrative investigator from the historical example, not a new approved pre-generated character. The following partial at-table values suffice for this example: effective STR 40, CON 45, DEX 55, PER 60, WIL 45; current/max HP 8, resilience 45, stress 0, Initiative 57 (IM 0), Research 52, Search 55, Persuasion 35 and Firearms 37. Values are illustrative recorded targets rather than occupation grants or a certified character build. No unlisted bonus is assumed.

**GM preparation (private):** the warehouse records have been falsified. A discrepancy in the ledger and an independent clerk's account can lead to the same conclusion; corroboration helps verify it. A named caretaker, not a minor NPC, wants to prevent further inquiry, but will yield if injured. Record fictional facts separately from evidence; no predetermined fight.

**Scene A — discover, don't roll for the obvious.**

GM: “The ledger is open on the counter. One page lists a shipment as received twice.”

Mara: “I'll compare it to the archived receipts.”

GM reveals the visible duplicate without a Search check. Research may establish which entry is unsupported. Target 52, standard, one 15-minute interval. Mara rolls 71: failure. The archive is incomplete; the interval is spent, but the original clue remains. At 09:15 (started 09:00), Mara chooses to contact the clerk instead of repeating the same roll. The GM establishes availability from the fiction and declares 10 minutes for reaching and speaking with the clerk. They willingly identify the duplicated shipment; no roll for a willing routine exchange. Record the ledger as observed, clerk's account as testimony, discrepancies as inference pending verification. Clock 09:25.

**Scene B — meaningful pressure and player choice.**

At the warehouse, the caretaker confronts her and makes a credible threat. GM describes the foreseeable Serious danger and available exit; Mara could leave, seek help, talk or stand her ground. She tries to de-escalate. The caretaker is not willing to listen in these circumstances; the GM rules the proposed persuasion infeasible rather than granting a roll that can never succeed. The threat is a distinct moderate pressure event. WIL 45, roll 52, failure → stress 10. Resilience 45, strained threshold 23; stress 10 remains composed and carries no penalty. Mara chooses to remain. The return and conversation take one established minute; clock 09:26.

**Scene C — one complete encounter round.**

Both are aware at the start, near, no cover or surprise. The named caretaker has effective DEX 40, PER 60, Initiative 50, IM 0, 7 current HP, armor 0. They intend harm; Mara decides to use her fictional High-profile handgun. The GM confirms the stakes and confirms she can instead withdraw. Initiative rolls: Mara 12 +0 =12; caretaker 9 +0 =9. One round, two participant turns, not twelve seconds.

| Turn | Declaration and resolution | Record |
|---|---|---|
| Mara (12) | Main: ordinary attack, near-range modifier 0, target 37. Caretaker declares DEX reaction 40 **before dice**. Mara rolls 18 (strong; ≤18); caretaker rolls 29 (standard). Mara strictly wins. | Mara main used; caretaker reaction used. |
| Harm | D20 14 → base 3, High +2, strong +1, armor 0 = 6 penetrating harm. | Caretaker HP 7→1; severe injury, −20 on affected tasks. Not incapacitated merely by severity. |
| Caretaker (9) | On their turn, yields rather than continue; Mara accepts and ceases hostility. No check for voluntary surrender. | Opposition ends. No forced additional attack; unused allowances expire. |

Standard ammunition: mark one abstract firing-encounter use, not a single load or reload. No surprise applied mid-round, no extra attack from surrender or withdrawal. Advance clock once by six seconds, to 09:26:06. If the caretaker instead reached zero HP, use F13 and GM-02's recovery procedure; do not invent instant recovery. This scene is a fictional tabletop demonstration, not a recommendation for player behavior or real-world action.

**Scene D — return to ordinary time.**

Mara chooses to arrange help for the injured caretaker and secure the ledger. The GM records the unresolved injury, evidence handover if one occurs, current stress 10, spent ammunition, elapsed time and what is actually known. Use separate declared scene intervals for any care or additional investigation. Standing changes only if warranted under F16, not automatically because dice were rolled. The case is still open: the ledger and clerk's account point to a discrepancy, but they do not prove motive. The players choose the next lead.

**End record:** 09:26:06, one full combat round, Mara HP 8/stress 10, caretaker HP 1/severe injury, one abstract ammunition use, observed ledger and clerk testimony, corroboration pending. No additional downtime or healing assumed. Equivalent Signal Lost or Dead Zone scenes use the same resolution, with era-appropriate access and resources.

## 6. Judgment calls and playtest checks

The fictional characters, numerical starting targets, time costs, danger description, NPC objectives and voluntary surrender are illustrative scene choices. No additional reward, penalty, automatic clue, action or mechanic is created. Check low and high clamped targets, category and margin ties, capped/uncapped penalties, helper limits, changed circumstances, optional push, extended setbacks, independent D20 use and the full encounter at the table with a first-time GM. Not yet playtested.

## 7. Copyable check and task records

| Intent / stakes / feasible? | Skill or attribute / base target | Difficulty / distinct modifiers | Final target / roll / degree | Opposition / outcome / cost | Time / evidence ID |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

| Extended goal / prerequisites | Lead / helpers | Interval / deadline | Progress target / setback / resources |
|---|---|---|---|
| | | | |

| Interval / clock | Target / roll / degree | Progress gained/lost | Total / resources / next action |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

These templates can be copied or printed on ordinary paper. Use the same campaign clock/event ledger rather than making each worksheet an independent timeline.

---

