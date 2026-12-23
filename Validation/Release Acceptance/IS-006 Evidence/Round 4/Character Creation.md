# Character Creation: before-and-after evidence (IS-006, CF-036)

Self-verification by the implementing session. Not independent verification and not human playtesting. Base revision for 'before': Cindrix `90717c0efa1fea640e8b0f03912e2d510fdc0597`. File: `Rules and Mechanics/Character Creation.md`.

## Summary

- Line-level wording changes: 7. Relocated ranges: 0 (0 lines archived intact).
- Exact text reconstruction (undo every recorded change, compare with the base revision): **identical**.
- Mechanical equivalence evidence: Wording-only change from profile names to the campaign's selections in the named configuration domains (creation, training capacity, method factor, availability context, local economic condition); Blackbox values kept as labelled reference values and in the archived bundles. No formula, threshold, value or procedure edited. Numeric-token check: 1074 numeric tokens in the base file; the multiset of every number is NOT identical: removed {}, added {'10': 2, '2': 4, '100': 1, '4': 2}
- Distinction: reconstruction shows the original text is recoverable; it is not proof that the rules execute equivalently.

## Classification of each changed provision

Every change is one of: (a) universal mechanic restated without a source-game name, (b) configurable value now attributed to the campaign profile with the Blackbox reference value kept as a labelled reference, (c) game-specific content archived intact, (d) historical provenance kept. Formulas, thresholds, constraints, exceptions and procedures are unchanged in every entry.

## Relocated ranges

## Wording changes (before and after)

### Base line 202

Before:

~~~~
Reference allocation: background100, personal100; background combined cap30 per skill, personal20 (one skill up to25 for age50+ under F07A §2.4), creation ceiling85. Background splits100,80+20,60+20+20. Competency budgets10/15/20 are configurable, not intrinsically tied to eras. One primary advantage and one primary attribute award; no duplicate full packages. Dossier includes identity, origins, personality, goals, relationships, affiliations, property, treasured possessions, history and reputation; narrative entries do not automatically confer bonuses. Distinguish ownership from custody, loans, shared or institutional assets and restricted access. Validation errors block finalization; warnings require review; informational findings do not block. Record authorized exceptions and rules version; revalidate dependencies after changes, never silently remove selections. Species/class grant interactions require later module design.
~~~~

After:

~~~~
Reference allocation: background100, personal100; background combined cap30 per skill, personal20 (one skill up to25 for age50+ under F07A §2.4), creation ceiling85. Background splits100,80+20,60+20+20. Competency budgets10/15/20 are configurable values of the character-creation domain (Campaign Profiles, independent configuration domains), selected independently of economy, technology and training capacity. One primary advantage and one primary attribute award; no duplicate full packages. Dossier includes identity, origins, personality, goals, relationships, affiliations, property, treasured possessions, history and reputation; narrative entries do not automatically confer bonuses. Distinguish ownership from custody, loans, shared or institutional assets and restricted access. Validation errors block finalization; warnings require review; informational findings do not block. Record authorized exceptions and rules version; revalidate dependencies after changes, never silently remove selections. Species/class grant interactions require later module design.
~~~~

### Base line 582

Before:

~~~~
- General skills: 30 canonical skills; base floor(underlying governing attribute/2). Occupational total 100: Market-profile primary 100 (30/25/20/15/10); disrupted-market-profile primary 80 (25/20/15/10/10) and secondary 20; no-market-profile primary 60 (20/15/10/10/5) and two secondary 20 each. The primary allocation is fixed by the occupation and cannot be redistributed; secondary and personal points are the discretionary choices. Secondary distribution 10/5/5: record each secondary background's actual history and assign its +10, +5 and +5 to three distinct skills relevant to that history. Combined occupational cap 30 per skill; redistribute excess in relevant skills in increments of five. Personal general pool 100, maximum 20 per skill except one skill may receive up to 25 for a character aged 50+ under F07A §2.4; underlying creation cap 85. Reallocate excess, do not convert pools. Custom occupations and unemployed characters use documented campaign-approved background allocation, not an automatic full professional package.
~~~~

After:

~~~~
- General skills: 30 canonical skills; base floor(underlying governing attribute/2). Occupational total 100, split by the **occupational allocation scheme** the campaign selects for the character: a primary share with its five-value distribution and zero or more secondary shares, totaling 100. Blackbox reference schemes (Campaign Profiles, Blackbox Configuration Bundles): primary 100 (30/25/20/15/10); primary 80 (25/20/15/10/10) and secondary 20; primary 60 (20/15/10/10/5) and two secondary 20 each. The primary allocation is fixed by the occupation and cannot be redistributed; secondary and personal points are the discretionary choices. Secondary distribution 10/5/5: record each secondary background's actual history and assign its +10, +5 and +5 to three distinct skills relevant to that history. Combined occupational cap 30 per skill; redistribute excess in relevant skills in increments of five. Personal general pool 100, maximum 20 per skill except one skill may receive up to 25 for a character aged 50+ under F07A §2.4; underlying creation cap 85. Reallocate excess, do not convert pools. Custom occupations and unemployed characters use documented campaign-approved background allocation, not an automatic full professional package.
~~~~

### Base line 584

Before:

~~~~
- Competencies: complexity c=1–7; acquired level L=0–5; occupational level O<=L. Personal cost c×[M(L)-M(O)], M(0)=0, M(L)=2^(L-1) otherwise. Budget 10, 15 and 20 in the Blackbox reference profiles; unspent competency points expire. Validate access, sequential and supporting prerequisites (including approved target-specific equivalency) using validated grants and earlier eligible purchases. No global cumulative CDR entry threshold applies (F09, approved 2026-11-26). Personal IV/V require documented history and GM approval. Occupational history grants are not retroactively CDR-gated. No independent legacy specialization track; contextual bonus B(L)=5×max(0,L−1), highest applicable only. CDR=sum(100×c×(2^L−1)) over unique acquired IDs; non-spendable. Slots use current era base 2/3/4 plus highest threshold bonus from CCDD-12; career retraining subset 1/1/2. No CDR conversion to skill points.
~~~~

After:

~~~~
- Competencies: complexity c=1–7; acquired level L=0–5; occupational level O<=L. Personal cost c×[M(L)-M(O)], M(0)=0, M(L)=2^(L-1) otherwise. Budget: the personal competency budget of the character-creation domain (10, 15 and 20 in the Blackbox reference bundles); unspent competency points expire. Validate access, sequential and supporting prerequisites (including approved target-specific equivalency) using validated grants and earlier eligible purchases. No global cumulative CDR entry threshold applies (F09, approved 2026-11-26). Personal IV/V require documented history and GM approval. Occupational history grants are not retroactively CDR-gated. No independent legacy specialization track; contextual bonus B(L)=5×max(0,L−1), highest applicable only. CDR=sum(100×c×(2^L−1)) over unique acquired IDs; non-spendable. Slots use the training-capacity base the campaign selects (2, 3 and 4 in the Blackbox reference bundles) plus highest threshold bonus from CCDD-12; career retraining subset 1/1/2. No CDR conversion to skill points.
~~~~

### Base line 587

Before:

~~~~
- Native creation uses origin-profile budgets. Transitional characters retain history, attributes, skills, competencies, CDR and actual surviving possessions; never receive a second creation budget. Document chronological training, adaptation and advancement with actual in-world time and evidence. Current profile determines active slot capacity. No automatic skill loss or free later-era knowledge.
~~~~

After:

~~~~
- Native creation uses the creation configuration (allocation scheme and budgets) the campaign assigns to the character; the Blackbox reference bundles assign it by origin profile. Transitional characters retain history, attributes, skills, competencies, CDR and actual surviving possessions; never receive a second creation budget. Document chronological training, adaptation and advancement with actual in-world time and evidence. The current training-capacity selection determines active slot capacity. No automatic skill loss or free later-era knowledge.
~~~~

### Base line 594

Before:

~~~~
2. Create the character **once**, with the origin profile's budgets: attributes 350, personal skill points 100, occupational allocation and the personal competency budget (10 market profile, 15 disrupted-market profile, 20 no-market profile in the Blackbox reference configuration). Check grants, prerequisites, CDR and access.
~~~~

After:

~~~~
2. Create the character **once**, with the creation configuration assigned to the character (in the Blackbox reference bundles, the origin profile's): attributes 350, personal skill points 100, occupational allocation and the personal competency budget (10, 15 or 20 in the Blackbox reference bundles). Check grants, prerequisites, CDR and access.
~~~~

### Base line 608

Before:

~~~~
B. CCDD-12 illustrative market-profile personal purchases: complexity1 level II costs2; complexity2 level I costs2; complexity3 level II costs6; total10. CDR contributions300+200+900=1400; market-profile capacity2 absent other grants. These are arithmetic fixtures; actual purchases require catalogue prerequisites, access and applicable approval; no global cumulative CDR gate. Duplicate justified occupational grants II and IV merge to IV. A complexity3 occupational II to personal III upgrade costs6 and adds1200 CDR, not the full acquisition cost or full CDR again.
~~~~

After:

~~~~
B. CCDD-12 illustrative personal purchases (budget-10 configuration): complexity1 level II costs2; complexity2 level I costs2; complexity3 level II costs6; total10. CDR contributions300+200+900=1400; capacity2 (base 2) absent other grants. These are arithmetic fixtures; actual purchases require catalogue prerequisites, access and applicable approval; no global cumulative CDR gate. Duplicate justified occupational grants II and IV merge to IV. A complexity3 occupational II to personal III upgrade costs6 and adds1200 CDR, not the full acquisition cost or full CDR again.
~~~~

### Base line 610

Before:

~~~~
C. Market-profile-origin character entering the no-market profile retains the original market-profile budget10, earned levels and CDR; no additional no-market-profile 20. At CDR25000, extra slots2; capacity changes from market-profile 4 to no-market-profile 6, without awarding competencies. At CDR24999 extra slots1. An attempted second creation budget fails.
~~~~

After:

~~~~
C. A character created under the budget-10 configuration (Blackbox reference: Core origin) whose campaign later selects the base-4 training capacity (Blackbox reference: Dead Zone) retains the original budget10, earned levels and CDR; no additional 20. At CDR25000, extra slots2; capacity changes from 4 (base 2 plus 2) to 6 (base 4 plus 2), without awarding competencies. At CDR24999 extra slots1. An attempted second creation budget fails.
~~~~
