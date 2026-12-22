# Profile Rows - Game Foundations

Part of the Blackbox reference configuration (owner decision CF-031 and CF-027, resolving the catalogue and era-profile parts of IS-006). Original records relocated intact from the active rules: **era-labelled profile rows**. They have no active authority and no active rule requires them to operate; a campaign supplies its own rows (see [Campaign Profiles](../../../../Rules%20and%20Mechanics/Campaign%20Profiles.md) and [Catalogue Interfaces](../../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). To apply the Blackbox configuration, restore each run below at its stub in the stated file.

Provenance: verbatim from Cindrix revision `bd10d7ae22653adc5fb5ac37e9913ff171ebb837` (the revision immediately before this relocation; the text already carries the CF-032 unit notation VU for BVU); the records' own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded.

---

## Run 1: Rules and Mechanics/Game Foundations.md, lines 483 to 483 (1 lines)

- SHA-256 of the original text (lines joined by LF): `71d40032d1a8cc9b91d82080a86e3e0e2c44b1ff08672cb18f9ed7c223d32e85`
- Table header in the original (kept in the active file):

~~~~~~
| Term | Definition | Source |
|---|---|---|
| Adaptation milestone | A GM-approved demonstration of improved performance in an unfamiliar application of a skill; each removes 5 deficit points. | 5.1 |
| Alternative attribute | A justified different governing attribute for one task; adjustment floor(alt/2) − floor(default/2). | 3.1, R03 |
| Armor rating | 0–3 protection against the harm types it covers; several worn pieces add together, capped at 3 (approved; playtest required). | 4.2 |
| Assistance | Up to two helpers each +5 (total +10). | R02 |
| Attribute | One of STR, CON, DEX, INT, PER, WIL, PRE; creation Base total 350 (345 by [one of three methods](Attributes.md) + five primary), each 15 + award through 80. | 1.1 |
| Occupational attribute points | Full [primary O-ID row](Occupational%20Attribute%20Development.md) at native creation only. Secondary contribution zero. | F07/F08 |
| Base | Permanent attribute including primary points and earned advancement. | F07 |
| Modifier (attribute) | Net authorized temporary adjustment after stacking limits. Situational check penalties stay separate unless explicitly authorized. | F07 |
| Effective attribute | Base + Modifier, calculated for direct checks and attribute inputs to derived statistics below. | F07, R01 |
~~~~~~

Original text (verbatim):

~~~~~~
| Blackbox Protocol era | The contemporary era (default year 2026). | 9.1 |
~~~~~~

---

## Run 2: Rules and Mechanics/Game Foundations.md, lines 517 to 517 (1 lines)

- SHA-256 of the original text (lines joined by LF): `f793b6341a9da480b6ab3a1e041093920949d5cced2f59c43a42baa3bc3c24ff`
- Table header in the original (kept in the active file):

~~~~~~
| Term | Definition | Source |
|---|---|---|
| Adaptation milestone | A GM-approved demonstration of improved performance in an unfamiliar application of a skill; each removes 5 deficit points. | 5.1 |
| Alternative attribute | A justified different governing attribute for one task; adjustment floor(alt/2) − floor(default/2). | 3.1, R03 |
| Armor rating | 0–3 protection against the harm types it covers; several worn pieces add together, capped at 3 (approved; playtest required). | 4.2 |
| Assistance | Up to two helpers each +5 (total +10). | R02 |
| Attribute | One of STR, CON, DEX, INT, PER, WIL, PRE; creation Base total 350 (345 by [one of three methods](Attributes.md) + five primary), each 15 + award through 80. | 1.1 |
| Occupational attribute points | Full [primary O-ID row](Occupational%20Attribute%20Development.md) at native creation only. Secondary contribution zero. | F07/F08 |
| Base | Permanent attribute including primary points and earned advancement. | F07 |
| Modifier (attribute) | Net authorized temporary adjustment after stacking limits. Situational check penalties stay separate unless explicitly authorized. | F07 |
| Effective attribute | Base + Modifier, calculated for direct checks and attribute inputs to derived statistics below. | F07, R01 |
| Blackbox Protocol era | The contemporary era (default year 2026). | 9.1 |
| Carry reference | STR × 1.10231 lb (original definition STR × 0.5 kg); not a hard maximum. | 3.4 |
| CCDD | Career and Competency Development system. | CCDD-01 |
| CDR | Accumulated non-spendable development rating awarded on approved competency completion; determines additional concurrent learning slots, never individual competency eligibility. | CCDD-12 |
| Chance roll | GM sets probability for an otherwise ungoverned circumstance independent of ability. Unmodified D20 ≤ target means the event occurs. | [Resolution](Resolution.md#gm-chance-roll) |
| Circumstance die | Optional D20 for an independent uncertainty. | R04 |
| Competency | A learnable named capability with levels I–V. | CCDD-02 |
| Critical failure / success | Natural 100 / natural 01. | R01–R06 |
| Deficit | Contextual penalty (0–25) for unfamiliar application after an era change. | 5.1–5.3 |
| Deprived / Severely deprived | Conditions from the shortage counter. | 7.3 |
| Difficulty ladder | +30 to −40 modifiers, the only difficulty scale. | R03 |
| Effective target | Final D100 target, clamped 1–99. | R01 |
| Era | Blackbox Protocol era, Signal Lost or Dead Zone. | F02.01 |
| Extended task | Progress-based task with target 3, 6 or 10. | R02 |
| Faction | An organization with goals, resources and territory, recorded per F23. | F23 |
| Faction standing | Integer −10 to +10 for one faction toward one named audience; bands Hostile −10 to −6, Wary −5 to −2, Neutral −1 to +1, Receptive +2 to +5, Supportive +6 to +10; moves ±1/±2/±3 on evidenced events. | F16, F23, 8.4 |
| Governing attribute | The attribute whose half sets a skill's base. | 3.1 |
| GM | The player who adjudicates the world. | F03 |
| Health (HP) | floor((STR+CON)/10), min 1; 0 means incapacitated. | 3.4, 4.3 |
| Harm die | D20 base harm 1–4 plus Low/Moderate/High/Extreme profile +0/+1/+2/+3. | 4.2 |
| Indicator | One of twelve 0–6 world-state ratings. | F02.07, 8.1 |
| Initiative | floor((DEX+PER)/2) stat. Encounter initiative score = D20 + IM, IM=floor((Initiative−50)/10). | 3.4, 4.1A |
| Surprise (round 1) | Surprised participants lose main action, movement and reaction in round 1 only. | 4.1A |
| Injury severity | Minor 1, moderate 2–3, severe 4–6, critical 7+ post-protection loss. | 4.3 |
| Language modality | Expressive, receptive, reading, writing, each 0–5 (standard mechanic). | F07B |
| Means | Optional 0–6 simplified wealth rating. | 7.2 |
| Movement index | floor((STR+DEX+CON)/3). | 3.4 |
| Native / transitional character | Created in an era vs. moved between eras. | F02.02, 5.4 |
| Pressure event | A distinct fictional stress event, intensity low 5, moderate 10, high 20. | 4.4 |
| Push | Once-per-failed-check reroll with declared extra risk. | R02 |
| Recovery index | floor((2×CON+WIL)/3). | 3.4 |
| Resilience | floor((WIL+CON)/2), a pressure reference. | 3.4 |
| Round | Six seconds. | 4.1 |
| Shortage counter | Per-category count of unmet daily needs. | 7.3 |
~~~~~~

Original text (verbatim):

~~~~~~
| Signal Lost | Crisis and infrastructure deterioration era. | F02.01 |
~~~~~~

---

## Run 3: Rules and Mechanics/Game Foundations.md, lines 521 to 521 (1 lines)

- SHA-256 of the original text (lines joined by LF): `382ab97bf125b0df124c6c3e8c1099f70adf5516f283e4aeadb1e626c4f36943`
- Table header in the original (kept in the active file):

~~~~~~
| Term | Definition | Source |
|---|---|---|
| Adaptation milestone | A GM-approved demonstration of improved performance in an unfamiliar application of a skill; each removes 5 deficit points. | 5.1 |
| Alternative attribute | A justified different governing attribute for one task; adjustment floor(alt/2) − floor(default/2). | 3.1, R03 |
| Armor rating | 0–3 protection against the harm types it covers; several worn pieces add together, capped at 3 (approved; playtest required). | 4.2 |
| Assistance | Up to two helpers each +5 (total +10). | R02 |
| Attribute | One of STR, CON, DEX, INT, PER, WIL, PRE; creation Base total 350 (345 by [one of three methods](Attributes.md) + five primary), each 15 + award through 80. | 1.1 |
| Occupational attribute points | Full [primary O-ID row](Occupational%20Attribute%20Development.md) at native creation only. Secondary contribution zero. | F07/F08 |
| Base | Permanent attribute including primary points and earned advancement. | F07 |
| Modifier (attribute) | Net authorized temporary adjustment after stacking limits. Situational check penalties stay separate unless explicitly authorized. | F07 |
| Effective attribute | Base + Modifier, calculated for direct checks and attribute inputs to derived statistics below. | F07, R01 |
| Blackbox Protocol era | The contemporary era (default year 2026). | 9.1 |
| Carry reference | STR × 1.10231 lb (original definition STR × 0.5 kg); not a hard maximum. | 3.4 |
| CCDD | Career and Competency Development system. | CCDD-01 |
| CDR | Accumulated non-spendable development rating awarded on approved competency completion; determines additional concurrent learning slots, never individual competency eligibility. | CCDD-12 |
| Chance roll | GM sets probability for an otherwise ungoverned circumstance independent of ability. Unmodified D20 ≤ target means the event occurs. | [Resolution](Resolution.md#gm-chance-roll) |
| Circumstance die | Optional D20 for an independent uncertainty. | R04 |
| Competency | A learnable named capability with levels I–V. | CCDD-02 |
| Critical failure / success | Natural 100 / natural 01. | R01–R06 |
| Deficit | Contextual penalty (0–25) for unfamiliar application after an era change. | 5.1–5.3 |
| Deprived / Severely deprived | Conditions from the shortage counter. | 7.3 |
| Difficulty ladder | +30 to −40 modifiers, the only difficulty scale. | R03 |
| Effective target | Final D100 target, clamped 1–99. | R01 |
| Era | Blackbox Protocol era, Signal Lost or Dead Zone. | F02.01 |
| Extended task | Progress-based task with target 3, 6 or 10. | R02 |
| Faction | An organization with goals, resources and territory, recorded per F23. | F23 |
| Faction standing | Integer −10 to +10 for one faction toward one named audience; bands Hostile −10 to −6, Wary −5 to −2, Neutral −1 to +1, Receptive +2 to +5, Supportive +6 to +10; moves ±1/±2/±3 on evidenced events. | F16, F23, 8.4 |
| Governing attribute | The attribute whose half sets a skill's base. | 3.1 |
| GM | The player who adjudicates the world. | F03 |
| Health (HP) | floor((STR+CON)/10), min 1; 0 means incapacitated. | 3.4, 4.3 |
| Harm die | D20 base harm 1–4 plus Low/Moderate/High/Extreme profile +0/+1/+2/+3. | 4.2 |
| Indicator | One of twelve 0–6 world-state ratings. | F02.07, 8.1 |
| Initiative | floor((DEX+PER)/2) stat. Encounter initiative score = D20 + IM, IM=floor((Initiative−50)/10). | 3.4, 4.1A |
| Surprise (round 1) | Surprised participants lose main action, movement and reaction in round 1 only. | 4.1A |
| Injury severity | Minor 1, moderate 2–3, severe 4–6, critical 7+ post-protection loss. | 4.3 |
| Language modality | Expressive, receptive, reading, writing, each 0–5 (standard mechanic). | F07B |
| Means | Optional 0–6 simplified wealth rating. | 7.2 |
| Movement index | floor((STR+DEX+CON)/3). | 3.4 |
| Native / transitional character | Created in an era vs. moved between eras. | F02.02, 5.4 |
| Pressure event | A distinct fictional stress event, intensity low 5, moderate 10, high 20. | 4.4 |
| Push | Once-per-failed-check reroll with declared extra risk. | R02 |
| Recovery index | floor((2×CON+WIL)/3). | 3.4 |
| Resilience | floor((WIL+CON)/2), a pressure reference. | 3.4 |
| Round | Six seconds. | 4.1 |
| Shortage counter | Per-category count of unmet daily needs. | 7.3 |
| Signal Lost | Crisis and infrastructure deterioration era. | F02.01 |
| Skill | One of 30 general skills; base = floor(governing attribute’s Base/2). | 1.3 |
| Stamina | floor((CON+WIL)/2), spendable physical reserve. | 3.4 |
| Stress | 0–100 pressure record, separate from HP and stamina. | 4.4 |
~~~~~~

Original text (verbatim):

~~~~~~
| Dead Zone | Sustained collapse and reconstruction era. | F02.01 |
~~~~~~
