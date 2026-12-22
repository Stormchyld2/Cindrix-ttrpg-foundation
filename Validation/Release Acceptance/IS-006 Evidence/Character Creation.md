# Character Creation: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `4da167b2368d8878032d30d93af79648b3652d19`. File: `Rules and Mechanics/Character Creation.md`.

## Summary

- Line-level wording changes: 25. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Role-name and wording rewrite only: era names, BP/SL/DZ abbreviations and 'origin era' become profile-role names or profile terms, with a mapping note. Creation budgets (10/15/20), occupational allocations, funds ($2,500, $1,500, 100 VU), arithmetic fixtures and transition rules are unchanged. The source game's planning notes (U04 lines) and sheet example header are kept as historical provenance and example. Numeric-token check: 1074 numeric tokens in the base file; the multiset of every number is identical in the rewritten file (so no value, threshold or formula constant changed).
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 389

Before:

~~~~
**Starting funds.** Every character begins with the total accessible funds supplied by the campaign profile, which the player divides between physical cash and bank deposits where the profile has both (F18). The GM may override the amount for the campaign. The source game's reference configuration supplies **$2,500** (Blackbox Protocol), **$1,500** (Signal Lost) and **100 VU** (Dead Zone) (F18, decision D1); occupational kits are not deducted in any profile, and a transitional character receives no new grant (F18).
~~~~

After:

~~~~
**Starting funds.** Every character begins with the total accessible funds supplied by the campaign profile, which the player divides between physical cash and bank deposits where the profile has both (F18). The GM may override the amount for the campaign. The source game's reference configuration supplies **$2,500** (Blackbox Protocol), **$1,500** (disrupted-market profile) and **100 VU** (no-market profile) (F18, decision D1); occupational kits are not deducted in any profile, and a transitional character receives no new grant (F18).
~~~~

### Base line 393

Before:

~~~~
- **Crisis-period profiles (the source game's Signal Lost).** Creation-time financing is **disabled by default**. A configuration entry may enable it, subject to the F18B requirements; it does not guarantee that any lender or credit facility exists in the setting.
~~~~

After:

~~~~
- **Crisis-period profiles (the source game's disrupted-market profile).** Creation-time financing is **disabled by default**. A configuration entry may enable it, subject to the F18B requirements; it does not guarantee that any lender or credit facility exists in the setting.
~~~~

### Base line 396

Before:

~~~~
- **Post-collapse profiles (the source game's Dead Zone).** The profile's starting funds (100 VU in the source game), no financing by default, custody or possession by F22E.
~~~~

After:

~~~~
- **Post-collapse profiles (the source game's no-market profile).** The profile's starting funds (100 VU in the source game), no financing by default, custody or possession by F22E.
~~~~

### Base line 524

Before:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in Blackbox Protocol the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. Signal Lost starting funds are **$1,500** and Dead Zone starting funds are **100 VU** (F18, decision D1); the Dead Zone unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; Signal Lost disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~

After:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in Blackbox Protocol the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. disrupted-market profile starting funds are **$1,500** and no-market profile starting funds are **100 VU** (F18, decision D1); the no-market profile unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; disrupted-market profile disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~

### Base line 582

Before:

~~~~
- Competencies: complexity c=1–7; acquired level L=0–5; occupational level O<=L. Personal cost c×[M(L)-M(O)], M(0)=0, M(L)=2^(L-1) otherwise. Budget BP10/SL15/DZ20; unspent competency points expire. Validate access, sequential and supporting prerequisites (including approved target-specific equivalency) using validated grants and earlier eligible purchases. No global cumulative CDR entry threshold applies (F09, approved 2026-11-26). Personal IV/V require documented history and GM approval. Occupational history grants are not retroactively CDR-gated. No independent legacy specialization track; contextual bonus B(L)=5×max(0,L−1), highest applicable only. CDR=sum(100×c×(2^L−1)) over unique acquired IDs; non-spendable. Slots use current era base 2/3/4 plus highest threshold bonus from CCDD-12; career retraining subset 1/1/2. No CDR conversion to skill points.
~~~~

After:

~~~~
- Competencies: complexity c=1–7; acquired level L=0–5; occupational level O<=L. Personal cost c×[M(L)-M(O)], M(0)=0, M(L)=2^(L-1) otherwise. Budget 10, 15 and 20 in the Blackbox reference profiles; unspent competency points expire. Validate access, sequential and supporting prerequisites (including approved target-specific equivalency) using validated grants and earlier eligible purchases. No global cumulative CDR entry threshold applies (F09, approved 2026-11-26). Personal IV/V require documented history and GM approval. Occupational history grants are not retroactively CDR-gated. No independent legacy specialization track; contextual bonus B(L)=5×max(0,L−1), highest applicable only. CDR=sum(100×c×(2^L−1)) over unique acquired IDs; non-spendable. Slots use current era base 2/3/4 plus highest threshold bonus from CCDD-12; career retraining subset 1/1/2. No CDR conversion to skill points.
~~~~

### Base line 592

Before:

~~~~
2. Create the character **once**, with the origin era's budgets: attributes 350, personal skill points 100, occupational allocation and the personal competency budget (Blackbox Protocol 10, Signal Lost 15, Dead Zone 20). Check grants, prerequisites, CDR and access.
~~~~

After:

~~~~
2. Create the character **once**, with the origin era's budgets: attributes 350, personal skill points 100, occupational allocation and the personal competency budget (Blackbox Protocol 10, disrupted-market profile 15, no-market profile 20). Check grants, prerequisites, CDR and access.
~~~~

### Base line 615

Before:

~~~~
Language capability is a standard character mechanic (author decision 2026-12-13); record it as specified in F07B below. No additional creation budget or automatic literacy. Jason's ruling of 2026-12-01 placed languages, Resolve, the identity prompts and the cash/bank split on the printed character sheet. Its provision for separate Signal Lost and Dead Zone sheets is **superseded** (2026-12-13): one universal five-page sheet serves Core, Signal Lost and Dead Zone.
~~~~

After:

~~~~
Language capability is a standard character mechanic (author decision 2026-12-13); record it as specified in F07B below. No additional creation budget or automatic literacy. Jason's ruling of 2026-12-01 placed languages, Resolve, the identity prompts and the cash/bank split on the printed character sheet. Its provision for separate disrupted-market and no-market profiles sheets is **superseded** (2026-12-13): one universal five-page sheet serves market profile, disrupted-market and no-market profiles.
~~~~

### Base line 650

Before:

~~~~
In Core, Signal Lost and Dead Zone, you may leave **Personality Traits** on page 5 blank or record **two to four** traits. Choose from any category, write your own or mix both. The categories only help you browse. You can revise your traits as your character changes during play.
~~~~

After:

~~~~
In market profile, disrupted-market and no-market profiles, you may leave **Personality Traits** on page 5 blank or record **two to four** traits. Choose from any category, write your own or mix both. The categories only help you browse. You can revise your traits as your character changes during play.
~~~~

### Base line 707

Before:

~~~~
Only in campaigns that cover many in-world years (for example a Core campaign that carries into Signal Lost or Dead Zone, F10 transitions). Once for every **ten full in-world years** that pass, a character aged **50 or older** may **move up to 5 attribute points from STR, CON or DEX to INT, PER, WIL or PRE** (or the reverse, at the player's choice). The player decides; the attribute total of 350 never changes; no attribute drops below 1 or rises above the attribute ceiling. The shift is a record entry with an event ID (F10). This models the experience of aging as a trade, never as loss.
~~~~

After:

~~~~
Only in campaigns that cover many in-world years (for example a market profile campaign that carries into disrupted-market profile or no-market profile, F10 transitions). Once for every **ten full in-world years** that pass, a character aged **50 or older** may **move up to 5 attribute points from STR, CON or DEX to INT, PER, WIL or PRE** (or the reverse, at the player's choice). The player decides; the attribute total of 350 never changes; no attribute drops below 1 or rises above the attribute ceiling. The shift is a record entry with an event ID (F10). This models the experience of aging as a trade, never as loss.
~~~~

### Base line 857

Before:

~~~~
- **No starting cash** comes from the occupation. Every Blackbox Protocol character begins with the flat **$2,500 total** accessible funds (F07.1 7.1.13, F18); Signal Lost starting funds are $1,500 and Dead Zone starting funds are 100 VU (F18, decision D1). Vehicles and buildings are not kit items: they are starting assets acquired under F07.1 7.1.13 (starting funds, F18B financing where executable, or a campaign configuration entry).
~~~~

After:

~~~~
- **No starting cash** comes from the occupation. Every market profile (Blackbox reference) character begins with the flat **$2,500 total** accessible funds (F07.1 7.1.13, F18); disrupted-market profile starting funds are $1,500 and no-market profile starting funds are 100 VU (F18, decision D1). Vehicles and buildings are not kit items: they are starting assets acquired under F07.1 7.1.13 (starting funds, F18B financing where executable, or a campaign configuration entry).
~~~~

### Base line 866

Before:

~~~~
**Setting base (everyone):** Blackbox Protocol: smartphone, flashlight, water bottle. Signal Lost: flashlight, water bottle, hand-crank radio. Dead Zone: water bottle, oil lamp, wool blanket.
~~~~

After:

~~~~
**Setting base (everyone):** Blackbox Protocol: smartphone, flashlight, water bottle. disrupted-market profile: flashlight, water bottle, hand-crank radio. no-market profile: water bottle, oil lamp, wool blanket.
~~~~

### Base line 524

Before:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in Blackbox Protocol the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. disrupted-market profile starting funds are **$1,500** and no-market profile starting funds are **100 VU** (F18, decision D1); the no-market profile unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; disrupted-market profile disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~

After:

~~~~
Load the campaign's authorized starting-resource rules and applicable catalog. **Starting funds:** in Blackbox Protocol the default is **$2,500 total**, split by the player between physical cash and bank deposits (not $2,500 of each); the GM may override the amount. Disrupted-market profile starting funds are **$1,500** and no-market profile starting funds are **100 VU** (F18, decision D1); the no-market profile unspent-VU record is proposed for creator review. Occupational kits are never converted to cash. **Starting assets** (vehicles, property, debts) follow the three routes of F07.1 7.1.13: paid from starting funds, financed under F18B where executable (documented active employment required for established income; disrupted-market profile disabled unless the campaign configuration enables it), or a starting-resource configuration entry; title-owned property needs such an entry and real-property financing is not executable. Record each resource, quantity, ownership or access status, and source of entitlement. Apply canonical cost, availability and capacity restrictions where applicable. Distinguish owned, borrowed, shared and institutionally controlled items. Occupational experience alone does not confer equipment or access. Unavailable resources cannot be counted as possessed. Record any authorized exception explicitly.
~~~~

### Base line 866

Before:

~~~~
**Setting base (everyone):** Blackbox Protocol: smartphone, flashlight, water bottle. disrupted-market profile: flashlight, water bottle, hand-crank radio. no-market profile: water bottle, oil lamp, wool blanket.
~~~~

After:

~~~~
**Setting base (everyone):** Blackbox Protocol: smartphone, flashlight, water bottle. Disrupted-market profile: flashlight, water bottle, hand-crank radio. No-market profile: water bottle, oil lamp, wool blanket.
~~~~

### Base line 296

Before:

~~~~
At native creation in every era choose exactly one [F07.2 method] (Attributes.md). Do not combine methods. Record point allocation and any reclamation, the assigned Standard Array, or the original dice, pairs and assignments for [Random Generation] (Attributes.md#random-attribute-generation). For that method verify each of three first values equals its two dice plus 30 and each partner equals 100 minus the first. Match all six entries and the fixed 45 to the seven attributes, preserving duplicates. No selective rerolls, reclamation or redistribution. For [Standard Array] (Attributes.md#standard-array-at-native-creation), verify one value per attribute and each listed value used exactly once, with no discretionary allocation or reclamation. Check that the seven scores total 345. At 345 add the five permanent Base points from the primary selected in stage 03. Use the [primary chart] (Occupational%20Attribute%20Development.md) once. Secondaries add zero. Keep all reserved points intact. For point allocation, move discretionary points to make room first. The final total is exactly **350** and every attribute is **at least 15 plus its primary award and at most 80**. See [F07.2] (Attributes.md) for worked examples. After allocation the player records the character's starting age and may make the one age trade for that band (F07A 2.4: up to 5 points, total and range unchanged). Recheck the protected limits and total, then calculate derived statistics and underlying skill bases from the resulting scores under the usual rules.
~~~~

After:

~~~~
At native creation in every profile choose exactly one [F07.2 method] (Attributes.md). Do not combine methods. Record point allocation and any reclamation, the assigned Standard Array, or the original dice, pairs and assignments for [Random Generation] (Attributes.md#random-attribute-generation). For that method verify each of three first values equals its two dice plus 30 and each partner equals 100 minus the first. Match all six entries and the fixed 45 to the seven attributes, preserving duplicates. No selective rerolls, reclamation or redistribution. For [Standard Array] (Attributes.md#standard-array-at-native-creation), verify one value per attribute and each listed value used exactly once, with no discretionary allocation or reclamation. Check that the seven scores total 345. At 345 add the five permanent Base points from the primary selected in stage 03. Use the [primary chart] (Occupational%20Attribute%20Development.md) once. Secondaries add zero. Keep all reserved points intact. For point allocation, move discretionary points to make room first. The final total is exactly **350** and every attribute is **at least 15 plus its primary award and at most 80**. See [F07.2] (Attributes.md) for worked examples. After allocation the player records the character's starting age and may make the one age trade for that band (F07A 2.4: up to 5 points, total and range unchanged). Recheck the protected limits and total, then calculate derived statistics and underlying skill bases from the resulting scores under the usual rules.
~~~~

### Base line 582

Before:

~~~~
- General skills: 30 canonical skills; base floor(underlying governing attribute/2). Occupational total 100: BP primary 100 (30/25/20/15/10); SL primary 80 (25/20/15/10/10) and secondary 20; DZ primary 60 (20/15/10/10/5) and two secondary 20 each. The primary allocation is fixed by the occupation and cannot be redistributed; secondary and personal points are the discretionary choices. Secondary distribution 10/5/5: record each secondary background's actual history and assign its +10, +5 and +5 to three distinct skills relevant to that history. Combined occupational cap 30 per skill; redistribute excess in relevant skills in increments of five. Personal general pool 100, maximum 20 per skill except one skill may receive up to 25 for a character aged 50+ under F07A §2.4; underlying creation cap 85. Reallocate excess, do not convert pools. Custom occupations and unemployed characters use documented campaign-approved background allocation, not an automatic full professional package.
~~~~

After:

~~~~
- General skills: 30 canonical skills; base floor(underlying governing attribute/2). Occupational total 100: Market-profile primary 100 (30/25/20/15/10); disrupted-market-profile primary 80 (25/20/15/10/10) and secondary 20; no-market-profile primary 60 (20/15/10/10/5) and two secondary 20 each. The primary allocation is fixed by the occupation and cannot be redistributed; secondary and personal points are the discretionary choices. Secondary distribution 10/5/5: record each secondary background's actual history and assign its +10, +5 and +5 to three distinct skills relevant to that history. Combined occupational cap 30 per skill; redistribute excess in relevant skills in increments of five. Personal general pool 100, maximum 20 per skill except one skill may receive up to 25 for a character aged 50+ under F07A §2.4; underlying creation cap 85. Reallocate excess, do not convert pools. Custom occupations and unemployed characters use documented campaign-approved background allocation, not an automatic full professional package.
~~~~

### Base line 585

Before:

~~~~
- In all eras write the permanent score including advancement as **Base** and only the net authorized temporary attribute adjustment as **Modifier** (0 if none). Respect stacking restrictions. A situational skill penalty stays on the check unless expressly assigned to the attribute. Effective = Base + Modifier, so 65 with +3 gives 68. Validate the 350-point allocation and compute starting skill bases from underlying scores. See [Attributes] (Attributes.md).
~~~~

After:

~~~~
- In all profiles write the permanent score including advancement as **Base** and only the net authorized temporary attribute adjustment as **Modifier** (0 if none). Respect stacking restrictions. A situational skill penalty stays on the check unless expressly assigned to the attribute. Effective = Base + Modifier, so 65 with +3 gives 68. Validate the 350-point allocation and compute starting skill bases from underlying scores. See [Attributes] (Attributes.md).
~~~~

### Base line 587

Before:

~~~~
- Native creation uses origin-era budgets. Transitional characters retain history, attributes, skills, competencies, CDR and actual surviving possessions; never receive a second creation budget. Document chronological training, adaptation and advancement with actual in-world time and evidence. Current era determines active slot capacity. No automatic skill loss or free later-era knowledge.
~~~~

After:

~~~~
- Native creation uses origin-profile budgets. Transitional characters retain history, attributes, skills, competencies, CDR and actual surviving possessions; never receive a second creation budget. Document chronological training, adaptation and advancement with actual in-world time and evidence. Current profile determines active slot capacity. No automatic skill loss or free later-era knowledge.
~~~~

### Base line 593

Before:

~~~~
1. Choose the campaign era, origin era, age, history, transition dates and the in-world time actually lived through.
~~~~

After:

~~~~
1. Choose the campaign profile, origin profile, age, history, transition dates and the in-world time actually lived through.
~~~~

### Base line 594

Before:

~~~~
2. Create the character **once**, with the origin era's budgets: attributes 350, personal skill points 100, occupational allocation and the personal competency budget (Blackbox Protocol 10, disrupted-market profile 15, no-market profile 20). Check grants, prerequisites, CDR and access.
~~~~

After:

~~~~
2. Create the character **once**, with the origin profile's budgets: attributes 350, personal skill points 100, occupational allocation and the personal competency budget (10 market profile, 15 disrupted-market profile, 20 no-market profile in the Blackbox reference configuration). Check grants, prerequisites, CDR and access.
~~~~

### Base line 597

Before:

~~~~
5. Reconcile equipment, relationships and injuries with that history. There is no second creation budget and no free later-era package.
~~~~

After:

~~~~
5. Reconcile equipment, relationships and injuries with that history. There is no second creation budget and no free later-profile package.
~~~~

### Base line 608

Before:

~~~~
B. CCDD-12 illustrative BP personal purchases: complexity1 level II costs2; complexity2 level I costs2; complexity3 level II costs6; total10. CDR contributions300+200+900=1400; BP capacity2 absent other grants. These are arithmetic fixtures; actual purchases require catalogue prerequisites, access and applicable approval; no global cumulative CDR gate. Duplicate justified occupational grants II and IV merge to IV. A complexity3 occupational II to personal III upgrade costs6 and adds1200 CDR, not the full acquisition cost or full CDR again.
~~~~

After:

~~~~
B. CCDD-12 illustrative market-profile personal purchases: complexity1 level II costs2; complexity2 level I costs2; complexity3 level II costs6; total10. CDR contributions300+200+900=1400; market-profile capacity2 absent other grants. These are arithmetic fixtures; actual purchases require catalogue prerequisites, access and applicable approval; no global cumulative CDR gate. Duplicate justified occupational grants II and IV merge to IV. A complexity3 occupational II to personal III upgrade costs6 and adds1200 CDR, not the full acquisition cost or full CDR again.
~~~~

### Base line 610

Before:

~~~~
C. BP-origin character entering DZ retains original BP budget10, earned levels and CDR; no additional DZ20. At CDR25000, extra slots2; capacity changes from BP4 to DZ6, without awarding competencies. At CDR24999 extra slots1. An attempted second creation budget fails.
~~~~

After:

~~~~
C. Market-profile-origin character entering the no-market profile retains the original market-profile budget10, earned levels and CDR; no additional no-market-profile 20. At CDR25000, extra slots2; capacity changes from market-profile 4 to no-market-profile 6, without awarding competencies. At CDR24999 extra slots1. An attempted second creation budget fails.
~~~~

### Base line 626

Before:

~~~~
Canon kept: Blackbox Protocol is human-only, creation uses a fixed total across three methods, advancement is competency-based, and stress is fully recoverable. **Marking.** *(P)* marks a new number or judgment call; section 5 lists them.
~~~~

After:

~~~~
Canon kept in the Blackbox reference configuration (a campaign defines its own species and canon): the source game is human-only, creation uses a fixed total across three methods, advancement is competency-based, and stress is fully recoverable. **Marking.** *(P)* marks a new number or judgment call; section 5 lists them.
~~~~

### Base line 754

Before:

~~~~
A player may retire a character at any point for any reason. Record the character's competencies and holdings; they become an NPC contact at the player's choice, with the same F16 and F23 records as any other NPC. A retired character may return only by agreement and re-enters at their recorded state. Era transitions (F10 section 1.7) are not retirement.
~~~~

After:

~~~~
A player may retire a character at any point for any reason. Record the character's competencies and holdings; they become an NPC contact at the player's choice, with the same F16 and F23 records as any other NPC. A retired character may return only by agreement and re-enters at their recorded state. Profile transitions (F10 section 1.7) are not retirement.
~~~~

### Base line 868

Before:

~~~~
**Setting base (everyone):** Blackbox Protocol: smartphone, flashlight, water bottle. Disrupted-market profile: flashlight, water bottle, hand-crank radio. No-market profile: water bottle, oil lamp, wool blanket.
~~~~

After:

~~~~
**Setting base (everyone):** Market profile (Blackbox reference): smartphone, flashlight, water bottle. Disrupted-market profile: flashlight, water bottle, hand-crank radio. No-market profile: water bottle, oil lamp, wool blanket.
~~~~
