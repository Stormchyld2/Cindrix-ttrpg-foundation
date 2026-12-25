# Rules Reference B1 — Injuries, Recovery, Poison and Disease (F13, F13A, F20A)

```
Aid: Rules Reference B1 — Injuries, Recovery, Poison and Disease | Kind: reference sheet
Audience: Shared (the twelve disease profiles D-01 to D-12, epidemic clock and the GM-03 wrapper are GM-only, covered by RR-B3)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-014 Injuries and Recovery (U09, F13, F13A); CAN-010 Disease (U09 sections 7 and 8, F20A)
Modules required: core (sections 1 to 6); lingering injuries optional module (section 7, OD-31, off in every preset); disease procedure (section 8) used with the disease module
Excluded when module disabled: yes (sections 7 and 8)
Status classes shown: Approved | Provisional (Proposed, Superseded and Unresolved excluded)
This aid is derived. It is not rules authority.
```

Owning files: [Injuries and Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md), [Disease](../../../Rules%20and%20Mechanics/Disease.md). The rules govern. **[PROVISIONAL]** = marked (P), an approved working value, playtest or calibration outstanding (CF-301). Fictional game mechanics, not medical guidance.

## 1. Health, injury and penalties
Source: [Health and injury](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#health-and-injury), CAN-014#health-and-injury; [U09 sections 1 and 2](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#1-universal-health-system).
- **Maximum HP** = max(1, floor((effective STR + effective CON) / 10)) for living characters. Current HP is an integer 0 to maximum. If the maximum changes, current HP is clamped down, never refilled.
- Combat supplies penetrating harm ([B1-Combat](B1-Combat.md) section 3). Severity comes from **penetrating harm before the current-HP clamp** (record both penetrating harm and the actual HP decrement; example: 5 penetrating harm against 2 remaining HP is a severe injury and reduces HP by 2). The GM may escalate for documented fictional circumstances.

| Penetrating harm | Severity | Penalty on directly affected tasks |
|---|---|---|
| 0 | None | None |
| 1 | Minor | None |
| 2–3 | Moderate | −10 |
| 4–6 | Severe | −20 |
| 7+ | Critical | −30 or infeasible |

- Only the **highest** applicable injury penalty applies once to a task; no duplicate effective-attribute impairment. Quick Start, Casual and Standard: injury, stress and condition penalties together are capped at −30, feasibility judged first on the raw sum (see [B1-Combat section 5](B1-Combat.md#5-conditions-f12b-1)); Advanced and Simulation have no cap; Custom follows U21-D07.
- Illness, exposure and fatigue keep distinct causes and records; exposure and deprivation triggers are owned by the survival and environment rules (no arbitrary injury rolls).
- Health scale note [PROVISIONAL]: creation HP runs 3 to 16, 20 at the natural attribute cap; the low end is deliberately vulnerable. Test HP 3, 8, 16, 20 before publication.

## 2. Zero HP and deterioration
Source: [Zero HP and deterioration](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#zero-hp-and-deterioration), CAN-014#zero-hp-and-deterioration.
- Zero HP = **incapacitated, not automatically dead.** The character is **unstable** if the injury is severe or critical or an ongoing life-threatening condition is established; otherwise **stable incapacitated**. A stable character does not deteriorate.
- **Deterioration boxes:** Standard 3 (default), Forgiving 4, Unforgiving 2. Mark one at the end of each **subsequent** unresolved round while unstable; **not** in the initial depletion round. At the limit: death under Standard mortality, or the chosen optional Gentle or No death alternative where enabled by table agreement.
- New actual harm can reopen instability. Keep the boxes until definitive care resolves the episode. No real medical timetable is implied.
- Consciousness is recorded separately ([B1-Combat section 5](B1-Combat.md#5-conditions-f12b-1) for unconscious versus incapacitated).

### Saving a fallen teammate (the one stabilization procedure)
Source: [Saving a fallen teammate](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#saving-a-fallen-teammate-existing-stabilization-rules), CAN-014#saving-a-fallen-teammate-existing-stabilization-rules.
- A teammate with applicable medical training and suitable supplies spends their **main action** on a D100 **Medicine** check. Success stabilizes. Ordinary failure consumes the action and resources without stabilizing. **Critical failure also adds one deterioration box.**
- Each attempt relying on a trauma kit consumes **one** kit, whether it succeeds or fails (author decision A-8, 2026-12-10). A basic first aid kit is limited to its daily-care function and is not a stabilization supply. Which items are the "trauma kit" and "first aid kit" is catalogue content (the owning rule names the reference-configuration entries).
- Another eligible teammate may attempt on a later turn if the patient is alive and circumstances permit. Others can protect the patient, bring supplies or withdraw, but this does not stabilize.
- Stabilization halts deterioration. It does **not** restore HP, consciousness or combat readiness. No rescue roll, bonus, free action or new die.

## 3. Recovery
Source: [Recovery](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#recovery), CAN-014#recovery.
- **Recovery rating R** = floor((2 × effective CON + effective WIL) / 3).
- Per eligible 24 hours of stable rest: **+1 HP if R < 60, +2 HP if R ≥ 60.** One qualified care assessment per 24 hours adds **+1** on a **strong or better** result with adequate resources (standard success and failure add nothing; critical failure is a declared fictional setback, not automatic harm). **Maximum 3 HP per interval**, clamped at maximum HP. **No recovery while unstable or deteriorating.** No duplicate helpers or assessments.
- **Minimum eligible rest** before an injury can be reassessed: minor 1 day, moderate 3, severe 7, critical 14. These are eligible rest days, not guaranteed dates, and not automatic cures.
- **Ending an injury penalty (A-7):** it ends only when **both** current HP is at maximum **and** the minimum eligible rest for that severity has elapsed. Either alone leaves it in place. A critical injury needs 14 eligible days regardless of how fast HP returns. Persistent conditions found unresolved at reassessment keep their own effects.
- Track eligible intervals separately from calendar time; interruptions give no unearned rest.
- Worked case: R = 65, stable, eligible rest: +2 HP after 24 hours; a strong Medicine result with supplies adds +1; total 3 for the day; a second helper cannot add another bonus.
- Different treatments are different outcomes: restoring HP, stabilizing, removing an injury, curing a disease and restoring consciousness are distinct, and a treatment affects only what it explicitly defines (U09 section 5).

## 4. Stamina and fatigue
Source: [Stamina and fatigue](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#stamina-and-fatigue), CAN-014#stamina-and-fatigue.
- **Maximum stamina** = floor((effective CON + effective WIL) / 2).
- Eligible quiet rest restores max(1, floor(Smax / 4)) per hour, up to Smax. Adequate eight-hour sleep restores the remaining stamina **instead of** (never in addition to) the hourly recovery for the same hours.
- **Zero stamina blocks strenuous activity.** No automatic HP loss. (Optional emergency exertion module, off by default: [Personal Life section 5](../../../Rules%20and%20Mechanics/Personal%20Life.md).)
- Stress is a separate pool (psychology rules); no duplicate impairment penalties. A species profile may name another form of eight-hour rest or no sleep requirement: [Species and Physiology section 8](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification).

## 5. Falls and environmental harm
Source: [Falls and environmental harm](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#falls-and-environmental-harm-d20-conversion), CAN-014#falls-and-environmental-harm-d20-conversion.
- Same single D20 conversion as combat (1–5 = 1, 6–10 = 2, 11–15 = 3, 16–20 = 4), plus profile Low +0, Moderate +1, High +2, Extreme +3. **No success-degree bonus.** Protection only if fictionally applicable; ordinary worn combat armor does not mitigate a fall. Classify the injury from the result.

| Vertical drop (metres govern) | Approx. feet | Harm profile | Situational harm |
|---|---|---|---|
| 0 m up to but not including 2 m | 0–6.6 ft | None unless a hazardous landing is established | None |
| 2 m up to but not including 4 m | 6.6–13 ft | Moderate | None |
| 4 m up to but not including 8 m | 13–26 ft | High | None |
| 8 m up to but not including 12 m | 26–39 ft | Extreme | None |
| 12 m up to and including 20 m | 39–66 ft | Extreme | +2 situational harm |
| More than 20 m | Over 66 ft | See below | See below |

Boundaries: exactly 4 m is High; exactly 8 m is Extreme; exactly 12 m and exactly 20 m are Extreme with +2; 20.1 m uses the exceptional-fall ruling.
- An aware character with a feasible means to affect the landing may make one ordinary D100 **Athletics** check: success lowers the profile one band (Extreme to High, High to Moderate, Moderate to Low); failure changes nothing. Soft surfaces or genuine fall protection may mitigate or prevent harm as the fiction establishes; never stack the same mitigation twice.
- **More than 20 m:** settle the fictional circumstances before rolling. With no credible mitigation it is a life-threatening event: zero HP and **unstable** under the deterioration rules, **not automatic death**. With substantial mitigation use the Extreme profile and existing situational adjustments. This is an exceptional ruling, not a general override.

## 6. Poison, toxins and exposure
Source: [Poison, toxins and illness](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#poison-toxins-and-illness-d100-resistance-d20-harm), CAN-014#poison-toxins-and-illness-d100-resistance-d20-harm; [Disease, U09 section 7](../../../Rules%20and%20Mechanics/Disease.md#7-poison-disease-and-exposure).
- Define an exposure by route, onset, potency (Low, Moderate, High, Extreme), duration or number of intervals, and available treatment. Give warning or discovery opportunities when plausible.
- At each consequential interval make **one D100 CON resistance check.** **Strong or better** (including exceptional and critical success): no harm. **Standard success:** half the single D20 environmental harm result, rounded down. **Failure:** full result. **Critical failure:** full result and a serious fictional complication, **not** an extra damage interval. No extra dice or separate resistance ladder.
- D20 base and profile adjustment, **no degree bonus**; armor only if it genuinely protects against the specific exposure. A toxin may instead cause a defined functional condition or a noninjurious stamina effect, not both by default. The GM sets intervals and duration; no automatic daily damage or universal poison counter.
- A qualified **Medicine** check with suitable supplies may stop or reduce further effects when treatment is feasible; success does not restore lost HP. Extreme or life-threatening exposure at zero HP makes the character unstable. Persistent illness uses the ordinary condition, reassessment and recovery framework.

## 7. Lingering injuries (optional, off by default) — Modules required: lingering injuries (OD-31)
Source: [F13A](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#f13a--lingering-injuries-optional-addendum), CAN-014#f13a--lingering-injuries-optional-addendum. Off in every preset unless expressly elected by table agreement at Session Zero (Custom). Owner-approved optional working module (2026-12-18); playtest required; the module is not used unless chosen. Section headings for "When it applies" and "Recovery" are marked (P) in the rule: treat that content as **[PROVISIONAL]**.
- **When it can arise [PROVISIONAL]:** an injury episode ends after (a) critical harm (7+ penetrating harm in one event), (b) zero HP with two or more deterioration boxes before stabilization, or (c) a specific event the GM names beforehand. At the end of the episode (stable and above zero HP, or scene ends) the GM picks a fitting entry or rolls one D20. At most **one** lingering injury per episode.
- **Effect size:** each entry is −10 on directly affected tasks only and is the character's one injury penalty for those tasks (apply the larger; no stacking).

| D20 | Lingering injury | Affected tasks (−10) | Notes |
|---|---|---|---|
| 1–2 | Weakened arm or hand | Heavy lifting, Close Combat with that hand, grip tasks | Side per fiction |
| 3–4 | Damaged leg or foot | Athletics, running, climbing; walking allowance reduced by 1 m (minimum 1) **[PROVISIONAL]** | Splint or support can reduce to −5 during use |
| 5–6 | Torso strain | Endurance and strenuous tasks; stamina recovery per hour reduced by 1 (minimum 1) **[PROVISIONAL]** | |
| 7–8 | Head injury | Concentration (INT checks needing sustained effort) and WIL checks against stress | Physical injury, not mental illness |
| 9–10 | Sight impairment | Sight-based tasks | Corrective equipment can remove the penalty |
| 11–12 | Hearing impairment | Hearing-based tasks | Equipment can reduce it |
| 13–14 | Fine control loss | DEX tasks needing fine control | |
| 15–16 | Chronic pain | Any check after strenuous exertion, until rested an hour | Eases with rest and care |
| 17–18 | Scarring or disfigurement | PRE checks where appearance matters (GM call) | Often a story choice |
| 19–20 | Complication | GM chooses a setback tied to the event (infection scare, dependency, nerve problem) | Resolves as an ordinary condition; neither illness nor dependence starts automatically |

- **Recovery [PROVISIONAL]:** not permanent by default; they clear by reassessment. Target **3 progress** (record target and progress separately). Each **28 days** of eligible rest: one recovery check. With a qualified provider and adequate supplies: one Medicine check at standard difficulty; otherwise the patient makes one CON check at challenging (−10). Strong or better = 2 progress; standard success = 1; failure = 0; critical failure = declared setback (target +1, prior progress kept), never a new injury.
- **Partial relief:** any progress below the target halves the effect (−5; the listed one-unit walking and stamina recovery reductions become 0 after the first progress). At or above the target the injury resolves. No repeated rolls for the same interval. Aids (cane, lenses, brace) reduce the effect while used but are not progress.
- **Agreed lasting effect (Approved):** where player and GM both want it, record a **permanent trait** instead: at most −10 on the named tasks, written on the character record with the player's consent; never automatic, never from a roll, never forces the player's choices.

## 8. Illness: how a case works — Modules required: disease
Source: [F20A 1, 2, 5](../../../Rules%20and%20Mechanics/Disease.md#1-how-an-illness-works), CAN-010#1-how-an-illness-works, #2-effects-p, #5-treatment-details; [U09 section 8](../../../Rules%20and%20Mechanics/Disease.md#8-universal-disease-and-affliction-records). Profile values (the twelve fictional profiles) are GM-only: players learn observable effects and declared case conditions.
- **Entry fields:** potency (Low to Extreme harm profile; never a degree bonus), route, contagion (CON difficulty to avoid infection; Routine = no check), incubation, interval and count, effect, treatment, prevention. A general affliction record also names identifier and name, classification (biological, toxic, supernatural, technological), susceptibility, resistance, symptoms and conditions, recovery and complications. Not every curse is a biological disease.
- **Procedure:** (1) The fiction establishes an exposure; tell the player of a chance of exposure only if the character could perceive it. (2) For a non-Routine exposure, one D100 CON **infection check** at its contagion difficulty; success avoids infection. Routine: no check and no infection. (3) **Incubation:** infected but unaffected until the first interval. (4) At each interval one D100 **CON resistance check**: strong or better, no harm and **1 recovery progress**; standard success, half the D20 harm rounded down and 1 progress; failure, full harm; critical failure, full harm and a declared complication (never an extra interval). (5) The illness ends after the last interval unless the entry says otherwise.
- **Recovery progress** ends the illness early when it equals **half the full interval count rounded up** **[PROVISIONAL]**. Treatment does not change that figure.
- **Rest and conditions [PROVISIONAL]:** +10 on resistance checks with eligible rest and adequate supplies; −10 when exerting, exposed or without water; apply at most one (an adverse condition excludes the benefit).
- **One exposure:** staying in the same conditions is one exposure; a new one needs the conditions to end and arise again. A character already incubating or ill with that illness makes no new infection check. Exposure alone never infects; infection checks decide whether it starts, resistance checks decide harm and recovery.

| Effect type [PROVISIONAL] | What it does |
|---|---|
| Harm | One D20 environmental harm roll per interval at the entry's profile, no degree bonus; armor only if it genuinely protects |
| Unwell | −10 on physical and concentration tasks the illness plausibly affects |
| Ill | −20 on those tasks; no strenuous activity |
| Weakened | Stamina recovery per hour reduced by 1 (minimum 1) |
| Sleepless | May prevent adequate rest (eligibility per recovery rules); eight-hour stamina gain halved, rounded down, when otherwise eligible. Stress recovery follows the psychology rules normally (20 for adequate eight-hour sleep, 5 per eligible quiet hour or 5 for qualifying support under existing limits); no illness-specific stress recovery rate |

An illness penalty counts as the character's one injury penalty for those tasks (highest once, no stacking with injuries). Persistent functional effects apply while the illness is active; a successful resistance check does not suppress them unless the profile says so.
- **Treatment:** one Medicine check per interval of care, standard difficulty unless the entry says otherwise; a critical failure is a setback, not a new illness. Needs the supplies the setting provides; if a profile makes supplies indispensable, no check is feasible without them, otherwise difficulty rises one step. **Default result:** successful treatment removes **one** remaining interval, **once per illness**; where treatment is Routine or needs no check, providing it counts as success. Remaining intervals never go below zero; treatment never undoes resolved intervals, lost HP or progress. Prevention (vaccination, repellents, filters, hygiene) is equipment and routine tasks, reducing contagion difficulty by one or two steps or preventing exposure, as the GM sets.
- **Ending:** the illness ends at the first of: recovery progress at half the full interval count rounded up; no intervals remaining; the entry's own ending. It does not restart without a new exposure. Zero HP and death follow section 2. A severe illness can leave a lingering effect if the table uses section 7.
- **Table safety:** illness, contagion and death are sensitive. Session Zero sets boundaries; any entry can be omitted or abstracted; no illness is imposed on a player character without warning that exposure could occur.

## 9. Optional less-lethal campaigns
Source: [Optional less-lethal table](../../../Rules%20and%20Mechanics/Injuries%20and%20Recovery.md#optional-less-lethal-table-approved-2026-12-01-playtest-required), CAN-014#optional-less-lethal-table-approved-2026-12-01-playtest-required. At Session Zero a table may choose a less-lethal campaign (the Gentle or No death variants, optional, by explicit agreement) and record it with the lethality dial. Favor noninjurious objectives, restraint, surrender and withdrawal; noninjurious effects use stamina, not HP. The lethality dial governs instability settings; the chosen alternative governs the outcome where enabled. Neither intent nor a label makes a harmful act safe. Default harm, recovery and mortality are unchanged. The mortality alternatives and the table agreement procedure are playtest-required.

## 10. Death and restoration
Incapacitation, stabilization and natural recovery are universal. Death is standard mortality. Resurrection, reanimation, cloning, consciousness transfer and construct reconstruction exist only as optional supernatural, technology or construct modules and are **not** available in every game (U09 section 10); their rules are in their modules, not here. Supernatural, technological and nonhuman-physiology healing need approved profiles.

## 11. Not shown (and why)
- **GM-only, covered by RR-B3:** disease profiles D-01 to D-12, the epidemic clock, the GM-03 wrapper tables (same numbers as sections 1 to 3).
- **Illustrative, not entries:** the genre examples table of U09 section 7 (not approved disease entries).
- **Not play rules:** U09 decision lists, calculators, analytical validation notes, judgment-call registers, acceptance notes, illness and exposure record is a GM record form (see GM Tools and Tables).
- No Proposed or Superseded rule is shown.
