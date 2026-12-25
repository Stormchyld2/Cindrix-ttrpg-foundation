# Disease

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](Game%20Foundations.md#block-3-glossary-supplement-p).

## U09 — Full recovered owner-approved design provisions

**Source:** Jay-supplied discussion text, 20 December 2026, lines 4954–5074; explicit owner approval at line 5262. This is the detailed approved package content, not an abbreviated approval-register entry. Original proposal wording, examples, and status qualifications are retained; proposal wording in a package approved as a whole does not promote individually provisional mechanics, illustrative examples, or future module requirements to executable rules. Existing calibrated procedures and later owner rulings remain authoritative for their scope.

**Related owning provisions:** [Injuries and Recovery](Injuries%20and%20Recovery.md). The whole package is distributed across these files; consult the linked sections rather than creating another mechanical authority.

### 7. Poison, disease and exposure

Retain the existing D100 Constitution resistance system and D20 environmental harm engine.

| Resistance outcome | Effect |
| --- | --- |
| Critical, exceptional or strong success | No harm |
| Standard success | Half harm, rounded down |
| Failure | Full harm |
| Critical failure | Full harm and possible complication |

The Foundation retains the twelve existing fictional disease profiles as reusable content.

Individual games can introduce additional disease, poison and affliction records.

| Blackbox Protocol | Avendria's Legacy | Science fiction |
| --- | --- | --- |
| Contaminated water illness | Marsh fever | Alien pathogen |
| Toxic exposure | Alchemical poison | Chemical contamination |
| Wound infection | Battlefield infection | Biological infection |
| Environmental illness | Supernatural blight | Radiation sickness |

These are illustrative concepts rather than approved disease entries.

### 8. Universal disease and affliction records

Every applicable disease or affliction should have a standardized record.

| Field | Purpose |
| --- | --- |
| Identifier and name | Catalogue reference |
| Classification | Biological, toxic, supernatural or technological |
| Susceptibility | Affected species or entities (a species profile names what can and cannot affect it: [Species and Physiology section 8](Species%20and%20Physiology.md#8-physiological-needs-e01-d09-owner-clarification)) |
| Exposure route | How the affliction is acquired |
| Resistance | Governing attribute and difficulty |
| Incubation | Delay before effects begin |
| Potency | Applicable harm profile |
| Intervals | Frequency and duration of effects |
| Symptoms and conditions | Mechanical and narrative effects |
| Treatment | Available interventions |
| Prevention | Applicable protection |
| Recovery | Conditions for resolution |
| Complications | Explicit additional consequences |

Retain the existing distinction between exposure, infection, resistance, treatment and recovery.

Supernatural afflictions may use this framework where appropriate, but not every curse or magical condition should be treated as a biological disease.

### Related authority and source qualifications

See [Injuries and Recovery](Injuries%20and%20Recovery.md) for U09-01–19, health, mortality and treatment outcomes. Individual profiles and epidemic content remain [GM-only](../Game%20Master/Disease%20Profiles.md).


> **Earlier repository material retained:** The following previously committed recovery summaries and original migrated rules are preserved without deletion. The detailed recovered provisions above supply the approved universalization scope. Existing approved detailed mechanics, later owner rulings and status qualifications continue to govern; where wording conflicts, retain both sources and refer to the [recovery reconciliation notes](../Development/Phase%201%20Source%20Recovery.md) rather than inventing a resolution.


## U09 — Rebuilt universal procedures

### Affliction integration
Retain all twelve GM-only fictional profiles and OD31 provisional defaults. Disease stages exposure, infection, incubation, resistance, treatment, recovery; no repeat infection during same exposure/illness. Recovery target half full interval count rounded up, successful check earns1; +10 rest/supplies or −10 adverse, no stacking. Treatment default removes one remaining interval once per illness, profile overrides. Epidemic procedure optional GM-only. Standard affliction profile ID, susceptibility, exposure trigger, interval, resistance, incubation, consequences, treatment, recovery, immunity or recurrence rules, escalation and status. Poison, technological and supernatural afflictions use approved profiles only. Existing profile-by-profile verification remains outstanding.

Reconstructed from retained owner decisions and existing source rules; original transcript parity not certified. Existing source and approval classifications retained.


## Owner-approved universal application — U09

Preserve twelve fictional disease profiles, GM-only classification, provisional defaults and playtest requirements. Separate exposure, infection, incubation, resistance, treatment and recovery; preserve intervals, profile overrides, no repeated infection while ill from same exposure. Affliction records specify susceptibility, trigger, interval, resistance, consequences, treatment, recovery and status. Poison, supernatural and technological afflictions require explicit calibration.

Existing detailed procedures and source statuses below remain authoritative; setting-specific content is reference configuration. New modules require explicit calibration. [Approval register](../Development/Phase%201%20Owner%20Approval%20Register.md).


Original approval and playtest statuses retained. All numerical values are fictional tabletop references. Approved later rulings govern earlier working defaults. Historical analysis and unresolved findings are not new rules.

Source: [Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md) · blob `71b28ab65e88374c81bc7a7bdc3b0e0d2bf732df`.

# F20A — Disease Catalogue

Fictional game mechanics, not clinical descriptions and not medical advice. Companion to F13 (poison, toxins and illness), F20 (survival and resources), F25 and [Hazards and Animals](../Game%20Master/Hazards%20and%20Animals.md) (H-07, H-20, H-21, AN-11). **Status: retention of the twelve fictional disease profiles owner-approved (Block 4, decision 13); OD-31 approves the generic case procedure and the twelve fictional GM profile parameters as provisional working defaults; F36 playtest required. Normal F14 stress recovery whenever rest qualifies is separately approved.** Hazard H-21 says disease exposure is a condition per scenario, not a die. This file supplies the scenarios: twelve generic fictional illnesses written as game classes with a route, a potency, an incubation, a length and a treatment. Names are generic descriptions, not real diseases, and no entry implies real-world prevalence, symptoms, treatment or prevention.

It uses only the F13 exposure and resistance procedure (one D100 CON check per interval, D20 environmental harm with no degree bonus), the F13 injury-penalty sizes and the F20 supply lots. It adds no die, track or pool.

**Marking.** *(P)* marks the original provisional numbers or judgment calls; section 7 records their provenance. OD-31 supersedes their pending approval status, not their playtest requirement.

## 1. How an illness works

An illness entry gives these fields:

| Field | Meaning |
|---|---|
| **Potency** | The D20 harm profile: Low, Moderate, High or Extreme (F12, F13). Illness harm never has a degree bonus. |
| **Route** | How exposure happens (water, food, air, wound, bite, contact). The GM decides whether an exposure occurred; no per-day roll. |
| **Contagion** | The CON check difficulty to avoid infection after exposure (R03). Routine means no check. |
| **Incubation** | Time between infection and the first interval. |
| **Interval and count** | How often a resistance check is made and how many intervals the illness runs. |
| **Effect** | Harm, stamina loss or a functional penalty (see 2). |
| **Treatment** | A Medicine check with supplies that reduces or stops the illness. |
| **Prevention** | What avoids exposure or infection. |

**Procedure.**
1. **Exposure.** The scenario establishes that exposure happened. The GM tells the player there was a chance of exposure only when the character could perceive one.
2. **Infection check.** One D100 CON check at the contagion difficulty. Success avoids infection. Failure infects.
3. **Incubation.** The character is infected but unaffected until the first interval. The GM may give hints during incubation.
4. **Intervals.** At each interval, one D100 **CON resistance check** (F13): strong or better, no harm and **1 recovery progress**; standard success, half the D20 harm rounded down and 1 recovery progress; failure, full harm; critical failure, full harm and a declared complication (never an extra interval). Recovery progress ends the illness early when it equals **half the interval count rounded up** *(P)*.
5. **End.** After the last interval the illness ends, unless the entry says otherwise.

**Interruptions and rest.** Rest, fluids and shelter matter: the character gets **+10** on resistance checks if they have eligible rest and adequate supplies (F13, F20), and **−10** if they are exerting themselves, exposed or without water *(P)*. Apply at most one of these modifiers: an adverse condition excludes the benefit. Persistent functional effects apply while the illness is active; a successful resistance check does not suppress them unless the profile says so.

## 2. Effects *(P)*

| Effect type | What it does | Size |
|---|---|---|
| **Harm** | One D20 environmental harm roll per interval at the entry's profile, no degree bonus; armor only if it genuinely protects (it usually does not) | F13 |
| **Unwell** | −10 on physical and concentration tasks the illness plausibly affects | Moderate injury penalty size |
| **Ill** | −20 on those tasks; the character cannot do strenuous activity | Severe injury penalty size |
| **Weakened** | Stamina recovery per hour is reduced by 1 (minimum 1) | |
| **Sleepless** | Illness may prevent adequate rest; determine eligibility under the existing recovery rules. Eight-hour stamina recovery gain is halved, rounded down, when otherwise eligible (approved working value, OD-31). Whenever rest qualifies, stress recovery follows F14 normally: 20 for adequate eight-hour sleep, 5 per eligible quiet hour or 5 for qualifying support under existing limits. No illness-specific stress recovery rate. Psychological ruling approved by Jason. | F13/F14 |

An illness penalty counts as the character's **one** injury penalty for those tasks (F13: apply the highest once, no stacking with injuries).

## 3. The catalogue

GM-only fictional profiles D-01–D-12 and profile-specific exceptions: [Disease Profiles](../Game%20Master/Disease%20Profiles.md). Players receive the observable effects and relevant declared case conditions, not the catalogue.

## 4. Epidemic clock (settlement scale)

Optional GM-only settlement procedure; requires explicit agreement and is off by default. See [Disease Profiles](../Game%20Master/Disease%20Profiles.md#4-epidemic-clock-settlement-scale-p).

## 5. Treatment details

- **Medicine check.** One check per interval of care (F13), standard difficulty unless the entry says otherwise. A critical failure is a declared setback, not a new illness.
- **Supplies.** Treatment needs the supplies the setting provides (F17, F20). If a profile makes supplies indispensable, no treatment check is feasible without them; otherwise the difficulty rises one step (R03). Rest remains subject to ordinary eligibility.
- **Prevention.** Vaccination, repellents, filters and hygiene are equipment and routine tasks (F17, F20, F22). The GM treats them as reductions of contagion difficulty by one or two steps, or as making exposure not happen.
- **Recovery after.** Once an illness ends the character recovers per F13 (rest and care) and F14 (stress). A severe illness can leave a lingering effect (F13A) if the table uses that file.

**Exposure, infection and repeated checks (author decisions D-P2-04 to D-P2-06, 2026-12-13; playtest required).**
- **Exposure** is established by the fiction and never infects by itself. Where a contagion entry calls for a check, roll **one** CON infection check for each established exposure. Where the fictional profile specifies Routine, there is no check and no infection.
- **One exposure.** Staying in the same conditions is one exposure. A new one needs the conditions to end and arise again. A character already incubating or ill with that illness makes no new infection check for it.
- **Infection checks** decide whether the illness starts. **Resistance checks** at each interval decide harm and recovery progress. Neither replaces the other.

**Treatment and ending (same decisions).**
- **Default.** Where an entry states no result, successful treatment removes **one** remaining interval, **once per illness**. Where the entry's treatment is Routine or needs no check, providing it counts as success.
- Remaining intervals never fall below zero. Treatment never undoes resolved intervals, lost HP or recovery progress, and has no effect after the illness ends.
- **Specific GM profile exceptions govern the default.** The GM records the applicable case end condition before checks. **The illness ends** at the first of: recovery progress reaching half the entry's full interval count, rounded up (treatment does not change this figure); no intervals remaining; or an entry's own ending. It does not restart without a new exposure. Zero HP and death follow F13.

## 6. Table safety

Illness, contagion and death are sensitive subjects. Session Zero ([worksheet](Game%20Foundations.md#f0202-canon-principles-and-session-zero)) sets the table's boundaries. Any entry can be omitted or abstracted. D-05 and D-09 are the most serious and are included only for tables that want them. No scene needs to describe suffering, and no illness is imposed on a player character without a warning that exposure could occur.

## 7. Judgment-call register

1. All twelve entries: potency, route, contagion, incubation, intervals and counts.
2. Recovery progress ends an illness early at half the interval count rounded up.
3. +10 to resistance with eligible rest and supplies; −10 when exerting or without water.
4. The five effect types and their sizes, reusing F13 injury penalties.
5. Epidemic clocks: 6 segments each, one per mechanical week ([F11](Time%20and%20Actions.md#universal-calendar-standard-u19)).
6. D-05 and D-09 are optional by table agreement.

## 8. Acceptance

Not playtested; F36 must test whether illness adds decisions about care and supplies or only attrition.
