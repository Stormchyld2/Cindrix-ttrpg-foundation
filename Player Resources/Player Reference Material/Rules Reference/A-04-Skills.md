# Rules Reference A-04: Skills

```
Aid: Rules Reference A-04 Skills | Kind: reference sheet
Audience: Shared
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-024 Skills (U05; F09; F09B) — see each entry
Modules required: none (core). Each game selects its active skills from the library.
Status classes shown: Approved | Provisional
This aid is derived. It is not rules authority.
```

Full rules: [Skills](../../../Rules%20and%20Mechanics/Skills.md). Competencies: [A-05](A-05-Competencies.md). The rule is the authority.

## 1. Framework
**Source:** [CAN-024#framework](../../../Rules%20and%20Mechanics/Skills.md#framework) (F09); [CAN-024#3-universal-skill-mechanics](../../../Rules%20and%20Mechanics/Skills.md#3-universal-skill-mechanics) (U05); [CAN-024#owner-approved-universal-application--u05](../../../Rules%20and%20Mechanics/Skills.md#owner-approved-universal-application--u05).
| Mechanic | Rule |
|---|---|
| Underlying skill base | floor(governing attribute's **Base** ÷ 2). The permanent score includes the primary award's share at native creation, applied before halving (Base 59 + 1 = 60 gives skill base 30). Secondary backgrounds never increase Base. |
| Starting skill ceiling | 85 (creation cap) |
| Advancement ceiling | 99 |
| Temporary attribute Modifier | Does not rewrite learned skill points |
| Alternative governing attribute | GM determines the task-justified attribute before rolling, not the highest rating. Apply floor(effective alternative ÷ 2) − floor(default Base ÷ 2) once. Check penalties stay separate; no sheet change or prerequisite bypass. Owning subsystem rules take precedence. |
| Accessibility | General skills are open to learning: no class or occupation locks. A class or occupation alone does not establish proficiency. Access to specialized applications may require qualifications, instruction, resources or other prerequisites. |
| Resolution | Universal D100 engine ([A-02](A-02-Resolution.md)). |
| Advancement | Existing training and development rules ([A-08](A-08-Advancement-and-Training.md)). |
Thirty shared general skills. Competencies are named, bounded disciplines (levels I to V, complexity 1 to 7); level I gives no task bonus, levels II to V give +5/+10/+15/+20 (highest applicable competency once; never stacked; it never permanently raises the underlying skill). The target clamps to 1 to 99; routine and impossible tasks are resolved without a roll. CDR is a training record, not a task modifier or spendable currency. Classes structure abilities and pathways; they do not lock general skills; a classless character needs no substitute class.

## 2. The general skill library (30)
**Source:** [CAN-024#f09--skills-and-specializations-framework-and-catalogue-arithmetic-audit](../../../Rules%20and%20Mechanics/Skills.md#f09--skills-and-specializations-framework-and-catalogue-arithmetic-audit) (F09B scope table); [CAN-024#catalogue-selection-and-adaptation](../../../Rules%20and%20Mechanics/Skills.md#catalogue-selection-and-adaptation). A game may retain, rename, adapt, exclude or introduce skills (renaming alone changes no mechanics; changed scope or prerequisites must be explicit). Groupings are organizational, not mechanical restrictions. The Foundation imposes no fixed number of active skills.
| Skill (governing attribute) | Scope |
|---|---|
| Athletics (STR) | Climbing, jumping, swimming, lifting, throwing for distance, hauling |
| Endurance (CON) | Sustained effort, enduring discomfort, holding breath, resisting fatigue |
| Close Combat (DEX) | Unarmed and hand-weapon fighting, grappling, close defense |
| Firearms (DEX) | Aiming, firing and clearing firearms |
| Archery (DEX) | Bows, crossbows and thrown projectile weapons |
| Stealth (DEX) | Moving silently, hiding, shadowing, sleight of hand |
| Vehicle Operation (DEX) | Driving, riding or piloting under stress |
| Search (PER) | Looking for hidden things, checking a space, spotting a concealed person or trap |
| Surveillance (PER) | Watching, tailing, recording, noticing patterns over time |
| Forensics (PER) | Examining physical evidence, reconstructing events, handling a scene |
| Research (INT) | Finding and weighing information in records and sources, structured comparison of accounts |
| Streetwise (PER) | Local knowledge, contacts, black markets, reading a neighborhood |
| Electronics (INT) | Circuits, radios, sensors, repair and diagnosis of hardware |
| Mechanics (INT) | Engines, machines, tools, plumbing, mechanical repair and diagnosis |
| Computing (INT) | Software, networks, data, authorized intrusion and recovery |
| Science (INT) | Chemistry, biology, physics, earth science: analysis and application |
| Communications (INT) | Radio, signals, codes, languages in use, message handling |
| Medicine (INT) | Diagnosis, first aid, surgery, care, stabilizing the injured (F13) |
| Crafting (DEX) | Skilled making: metalwork, textile, woodwork, food, art |
| Construction (INT) | Building, shelter, structural repair, planning a build |
| Agriculture (INT) | Crops, soil, harvest, preservation of plants |
| Animal Husbandry (PER) | Care, handling and training of animals, riding and driving (F19A) |
| Survival (CON) | Shelter, fire, water, foraging, weathering exposure |
| Navigation (PER) | Reading maps, terrain, stars, routes, finding the way |
| Scavenging (PER) | Finding usable materials, parts and supplies in ruins or leftovers |
| Resource Management (INT) | Budgets, stock, logistics, administration, planning supplies |
| Persuasion (PRE) | Convincing, negotiating, mediating, giving a talk |
| Intimidation (PRE) | Threatening, bluffing strength, coercing |
| Leadership (WIL) | Directing others, rallying, giving orders under pressure |
| Deception (PRE) | Lying, disguise, misdirection, false identity |
Organizational groupings (not restrictions): physical (Athletics, Endurance); combat (Close Combat, Firearms, Archery); movement (Stealth, Vehicle Operation); investigation (Search, Surveillance, Forensics, Research, Streetwise); technical (Electronics, Mechanics, Computing, Science, Communications); medical (Medicine); production (Crafting, Construction, Agriculture, Animal Husbandry); exploration and survival (Survival, Navigation, Scavenging); administration (Resource Management); social (Persuasion, Intimidation, Leadership, Deception). Examples (illustrative only): Medicine may become Healing; Computing may be excluded from a setting; a magic skill may be added after approval. A skill record holds: stable ID, name, governing attribute, scope, exclusions, applicability, source and status.

**Task alternatives (CF-308):** Close Combat STR for grappling/overpowering, Intimidation STR for physical intimidation, Survival PER for recognizing hazards, Leadership PRE for inspirational leadership, Animal Husbandry INT for technical husbandry, Forensics INT for analytical reconstruction, Stealth WIL for sustained concealment under pressure. These are justified applications, not automatic switches. Leadership 55, WIL Base 60, PRE Base 49 and PRE Modifier +4 gives inspirational Leadership 51 before other modifiers (floor(53/2) − floor(60/2) = −4). See the [full F09 procedure](../../../Rules%20and%20Mechanics/Skills.md#framework).

## 3. Resolve by task, not job title
**Source:** [CAN-024#resolve-by-task-not-job-title](../../../Rules%20and%20Mechanics/Skills.md#resolve-by-task-not-job-title) (delegated working default; no new general skills).
| Task | Lead |
|---|---|
| Reading people | PER for immediate cues; Persuasion to clarify through conversation; Research to compare accounts; Medicine for qualified clinical assessment |
| Spotting deception (opposed) | PER for immediate observation, or the learned skill for a specific investigative method, opposed under R01 to R03 |
| Law and bureaucracy | Research for interpretation and records; Resource Management for administration; Persuasion for negotiation |
| Finance | Resource Management for budgets and accounts; Research for audit evidence |
| Security | Search for inspection; Mechanics or Electronics for authorized technical evaluation; Computing for authorized digital systems |
| Performance | Crafting for artistic technique; Persuasion for audience communication; Athletics for physical execution |
Use one lead skill and the highest applicable competency bonus. Qualifications, access and evidence stay separate. Success at spotting deception reveals inconsistencies or cues, not certainty; no skill or clinical training is a universal lie detector.

## 4. Competency arithmetic reminders (F09)
**Source:** F09 framework in [CAN-024#framework](../../../Rules%20and%20Mechanics/Skills.md#framework). Creation cost of a personal competency: c × [M(L) − M(O)] with M(0) = 0 and M(L) = 2^(L−1); the personal competency budget is set by the campaign profile. CDR total = 100c(2^L − 1); incremental CDR = 100c·2^(L−1). Sequential prerequisites, access, resources, evidence and GM approval apply; there is no global cumulative CDR minimum for any level. Documented historical grants remain subject to evidence. Duplicate grants merge to the maximum. Transitions preserve history and grant no fresh creation budget. Details: [A-05 Competencies](A-05-Competencies.md), [A-08 Advancement](A-08-Advancement-and-Training.md).

## 5. Supporting-prerequisite equivalency (approved 2026-11-26)
**Source:** [CAN-024#approved-supporting-prerequisite-equivalency--2026-11-26](../../../Rules%20and%20Mechanics/Skills.md#approved-supporting-prerequisite-equivalency--2026-11-26). A supporting prerequisite may be met by the recorded required competency level **or** a GM-approved, target-specific equivalency assessment demonstrating the same knowledge and performance. Document: prerequisite ID and required level, target competency ID and level, evidence, assessor, outcome. Professional experience or a higher related competency is evidence to examine, not automatic exemption. Passing satisfies only that prerequisite for that target; no level, task bonus, CDR, credited hours, license or institutional access is granted. A failed assessment requires further demonstrated competence or normal training. The target's sequential level, resources, supervision, hours and final assessment remain mandatory.

## 6. Approved CDR revision (2026-11-26)
**Source:** [CAN-024#approved-cdr-revision--2026-11-26](../../../Rules%20and%20Mechanics/Skills.md#approved-cdr-revision--2026-11-26). There is **no global cumulative CDR minimum** for any competency level. CDR awards, complexity, hours, PCP and CDR-based extra learning slots are unchanged. All target-level prerequisites (or approved scoped equivalency), access, training, supervision, evidence and assessments remain mandatory. Historical audits of CDR eligibility are not current eligibility tests.

## 7. Worked checks
**Source:** [CAN-024#six-worked-checks](../../../Rules%20and%20Mechanics/Skills.md#six-worked-checks). Skill = floor(Base/2) plus the stated additions.
1. **Climb.** Athletics, STR 60, occupational +10: skill 40. Rough wall with handholds is standard, target 40. At target 40 rolls 01 critical, 02 to 08 exceptional, 09 to 20 strong, 21 to 40 standard; a roll of 22 is a standard success.
2. **Stealth under pressure.** DEX 54 gives 27, plus personal 15 = 42. An alert guard is challenging (−10): target 32.
3. **Aided repair.** Mechanics, INT 70 gives 35, plus occupational 20 = 55. Challenging (−10), two helpers +5 each (R02): 55 − 10 + 10 = 55.
4. **Lie under questioning.** Deception, PRE 50 gives 25, plus specialization competency +10 = 35. Challenging (−10): target 25. Opposed by the interrogator's Search (PER 60, base 30, no bonus) under R01 to R03.
5. **No roll.** Navigating a road to a known town in clear weather is routine for a traveler with Navigation at all.
6. **Wrong skill.** Disabling a security panel with a screwdriver is Mechanics or Electronics by the task; bypassing its software is Computing (F15B). Name the skill from the task, not the occupation.

*Not reproduced (not active play material):* the F09B "Example difficulties by skill" table is **Proposed, playtest required** and the decision tables are approval records; see the coverage file.
