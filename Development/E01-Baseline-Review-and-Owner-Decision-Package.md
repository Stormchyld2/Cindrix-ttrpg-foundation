# E01 Species, Ancestry and Physiology: Baseline Review and Owner Decision Package

**For:** Jay and Atlas. **Date:** 24 December 2026. **Revision reviewed:** Cindrix `main` at `d14b692c555afafc5afe91c969e1f219d3b47caf`, then rechecked at `0699ddeef711025fa6fab189940f7e8ccf3ed9b4` (one added file, the sheet architecture) and `958de7b` (one added Phase 4 design note, no effect on E01). **Status:** read-only review. No repository file was changed, and nothing here is approved or implemented.

> **Owner approval record (2026-12-24, recorded under CF-117 to CF-135).** The owner approved **Option A for all eighteen decisions, E01-D01 to E01-D18**, on 2026-12-24 at 19:07Z, approving Atlas's recommendations, together with four clarifications (D08, D09, D10, D13), which are marked in place and govern where they differ from the text. The package below is preserved in full: eighteen decisions, thirteen baseline findings (F01 to F13) and fourteen acceptance criteria, with the criteria updated where the clarifications require. **The approval records the decisions only. It does not authorize E01 or E03 implementation.** E01 implementation remains gated by formal owner acceptance of Wave 0 and completion of E03 Part 1 (E03-M1), and no mechanic or number is approved by this record. The original review text, including its "read-only review" status line, is retained as written below. See the [Decision Register](DECISION-REGISTER.md), CF-117 to CF-135. **The owner formally accepted this decision documentation on 2026-12-24 at 19:25Z (CF-141).** Acceptance covers the recording of the decisions and clarifications only. **Implementation (CF-168, 2026-12-24):** E01 was implemented and self-verified in [Species and Physiology](../Rules%20and%20Mechanics/Species%20and%20Physiology.md) after the owner released it on 2026-12-24 at 22:54Z; independent verification and owner acceptance are pending ([evidence](../Validation/Release%20Acceptance/E01%20Evidence/Implementation%20and%20Verification.md)). The statements above that nothing is implemented describe the review as written and are retained unchanged.

## 1. Summary

**E01 is approved as a direction but has no working rule.** Ten completed packages leave a place for species exceptions. No file says how to write a species, how its benefits fit the 350-point attribute total, or what happens when a being does not breathe, sleep or eat.

**Recommended design:** one optional module with one short species profile. The profile states only how a being differs from the existing human reference. Everything it does not mention works exactly as now. A human-only game writes nothing. The Foundation supplies the form and the rules for using it, but no species and no modifier values.

**Recommendation:** approve option A for all eighteen decisions. Six deserve the closest look because they add or extend a working rule:

- **D05 and D06:** attribute changes and limits
- **D09:** what replaces food, sleep, breathing and healing
- **D10:** natural armor and resistance
- **D13:** movement and senses
- **D15:** other species' ages

No finding requires reopening a U-series decision.

| Decision | Question | Recommended (A) |
|---|---|---|
| D01 | What belongs to E01? | Species, inherited variation, physiology, ordinary size, life stages |
| D02 | Is it optional? | Yes. Off by default, available in every preset |
| D03 | Are species, ancestry and culture separate? | Yes. Culture never comes from biology |
| D04 | What does a species profile contain? | Only differences from the reference |
| D05 | How do attribute changes fit the 350 total? | They add up to zero |
| D06 | Can species change attribute limits? | Tighter creation limits, yes. Above 100, not in E01 |
| D07 | Do species give skills or languages? | No |
| D08 | How are innate traits balanced? | By overall review, with no point price |
| D09 | How do different bodies meet basic needs? | By naming a change to an existing rule |
| D10 | How do natural armor and resistance work? | As armor, inside the existing cap of 3 |
| D11 | How do natural attacks and extra limbs work? | As existing attacks, with no extra actions |
| D12 | What does size do? | Nothing automatic. Attributes carry it |
| D13 | How do flight, swimming and special senses work? | As declared modes and named exceptions |
| D14 | How does mixed ancestry work? | One profile per character |
| D15 | How do other lifespans use the starting-age rule? | Each species maps its ages to the existing bands |
| D16 | What about aging in play, and beings that never age? | No new effects. The aging review stays Proposed |
| D17 | How are characters recorded? | One added creation step, with no new sheet page |
| D18 | Where do the rules live? | One new rule file, with links from the others |

## 2. Closure of U01 to U21

**Confirmed: the U-series is complete, 21 of 21 (CF-104).** The kinds of assurance differ, and E01 should not overstate them.

| Packages | Recorded status | Evidence |
|---|---|---|
| U18, U19, U20, U21 | Owner-approved, implemented, independently checked by Atlas (targeted), formally accepted | Development Register lines 43 to 46; CF-059, CF-067, CF-077, CF-103 |
| U01 to U17 | Owner-approved and written into the rules. Each work row still says "Verification: **not verified**" | Development Register lines 26 to 42 |
| All | Playtesting, calibration and paper-play usability outstanding. v1.0 not certified | Development Register, Milestones; U21 Formal Owner Acceptance, section 3 |

E01 is "Outstanding. Pending in the Roadmap; no implementation" (Development Register line 47). The next-action line (16) lists the E-series as not authorized without you. Your request authorizes this review only.

## 3. The authoritative E01 scope

The only binding definition is its title: "Species, ancestry and physiology" (Roadmap lines 617 to 619). These records shape it:

| Source | What it settles |
|---|---|
| Game Foundations lines 48 and 52 | The Foundation provides the attribute mechanics and species framework. Each game provides its playable species and their modifiers |
| Game Foundations line 201 | "Active skill catalogue, species and character pathways" belong to the game |
| Roadmap line 747 | The template contains no mandatory named species |
| Owner Approval Register line 331 | "New module provisions authorize development, not unreviewed numerical rules" |
| CF-017 (Decision Register line 29) | The Species template is lore only |
| RD-031 section 7 (Approved Research Decisions lines 3190 to 3200) | Keep the starting-age rule. Do not apply human ages to other species without a specific decision |
| Universal Character Sheet Architecture sections 2B, 4 and 7 (added 24 December, commit `0699dde`) | Each module defines its own record fields. Printable templates wait until E01 to E18 have defined theirs |
| RD-005, RD-012, RD-016, RD-019 | Approved design standards for ability records, balance, transformation and access. Implementation is deferred |

**Two gaps in the scope record.** The Roadmap also lists cultures, character size, and aging and succession (lines 127, 139 and 143), but no E-package title names them. RD-016 assigns "physiology, size and resistance interfaces" to FEX-02 to 04 and FEX-17 (line 2700). Your expansion register of 24 December (not yet in the repository) defines them: FEX-02 playable species framework, FEX-03 nonhuman physiology, senses and natural abilities, FEX-04 creature size and extraordinary attribute scaling, FEX-17 extraordinary resistance, immunity and vulnerability. It does not match them to E-packages, so D01 does that for E01.

## 4. Inventory: what exists today

**Approved and working** means a rule you can use now. **Approved hook** means you approved that species may differ, but no procedure exists.

| Subject | What exists | Status | Source |
|---|---|---|---|
| Attributes | Seven attributes, three methods, 345 + 5 = 350, creation limits 15 (plus award) to 80, ceiling 100 | Approved and working | Attributes lines 171, 234, 252 |
| Species modifiers and ceilings | Games "may establish" them | Approved hook (U02-06) | Attributes lines 71 to 85, 134 |
| Life stages | Human bands become a reference; species set their own | Approved hook (U02-07) | Attributes lines 66, 135 |
| Starting age | Four human age bands, trade of up to 5 points, 25-point skill exception | Approved and working, playtest due | Character Creation 2.4, line 711 |
| Aging review | Every ten years from age 50 | **Proposed** | Character Creation 2.3, line 708; Optional Rules line 653 |
| Creation sequence | Species is stage 3 of 18, "Optional approved physiological profile" | Approved hook (U04-06 in the rule file) | Character Creation lines 19, 161, 185 |
| Detailed creation steps | Fourteen stages, with none for species | Approved and working | Character Creation 7.1.2, line 233 |
| Species grants | "Detailed class/species grants pending" | **Absent** | Character Creation lines 202, 209 |
| Health, stamina, recovery | Formulas and rates | Approved and working | Attributes line 171; Injuries and Recovery lines 260, 320 |
| Unusual anatomy, regeneration, repair of constructs | Named as future exceptions | Approved hook (U09-09, U09-19) | Injuries and Recovery lines 49, 145, 146, 174, 240 |
| Food, water and breathing needs | Eight properties a profile may specify. "No species bonuses, immunities or requirements" | Approved hook (U15-19) | Survival lines 228 to 245, 365 to 366 |
| Disease | Records have a "Susceptibility" field | Field works; no species entries | Disease line 41 |
| Walking | Allowance = max(1, floor(M / 5)) metres per round | Approved and working | Time and Actions line 99 |
| Natural flight | Assigned to "Species and physiology" | Approved hook (U07-07) | Time and Actions lines 111, 116, 199 |
| Carrying | STR × 0.5 kg, plus Athletics bonus | Approved and working; species adjustment is a hook (U12-10) | Inventory Rules lines 115, 297 |
| Armor | Rating 0 to 3, total capped at 3, limited to the harm it covers | Approved and working | Combat line 457 |
| Natural armor and attacks | Assigned to "future species and creature modules" | Approved hook (U08-12, U08-18) | Combat lines 154, 159, 243, 249 |
| Harm types and resistance | "Proposed classifications, not approved resistance or damage rules" | **Proposed** list, with no resistance rule | Combat line 172 |
| Sight | Dim light −10, dark −20 | Approved and working | Combat lines 506, 507 |
| Size | Small, medium and large quick builds, "no weapon or extra harm by size alone" | Owner-approved working calibration, for GM creatures only | NPCs lines 391 to 404 |
| Animals | Twelve profiles; a black bear has armor 1 | Provisional | Hazards and Animals line 50 |
| Species mechanical profile | None | **Absent** | Template Inventory line 48; Optional Rules line 670: "No rule exists" |
| Mixed ancestry, special senses, limbs, mixed sizes in play | No provision found | **Absent** | Search of the active rules |

**Psychology, Social Interaction, Skills, Competencies and Occupations** contain no species exceptions. RD-031 section 2 adds a limit: "No ancestry-based automatic behavioral or social penalty" (line 3140).

## 5. Findings

**Substantive: these shape the decisions**

| ID | Finding | Decision |
|---|---|---|
| F01 | **Any species change that alters the total currently fails validation.** Attributes line 252 rejects "a total other than 350", while U02-06 allows species modifiers. Nothing says how both can hold | D05 |
| F02 | **Zero-sum changes barely affect Point Allocation.** A player can buy the same final scores without them, because the total and limits are unchanged. They matter for the Standard Array and random methods. Tighter limits are what make a species distinct under every method | D05, D06 |
| F03 | **An attribute ceiling above 100 cannot be reached by training.** Advancement needs a D100 roll strictly above Base, and is capped at 100 | D06 |
| F04 | **A "resistance lowers harm one step" rule would get around the armor cap.** One profile step is worth exactly 1 harm. Armor 3 plus one step would block 4 | D10 |
| F05 | **A being that never sleeps would recover from stress faster.** Eight quiet hours remove 40 stress (5 per hour), but eight hours of sleep remove 20 (Psychology lines 113, 276, 358). A sleepless being would double its recovery | D09 |
| F06 | **The human age bands are still fixed in the rule,** although U02-07 approved making them configurable | D15 |
| F07 | **No creation step, revalidation entry or worksheet line exists for species.** The 18-stage outline has one; the detailed 14 stages and the worksheet do not | D17 |
| F08 | **Walking speed in combat depends on attributes; journey speed does not.** Foot travel starts from 4 km/h for everyone. A fast species would be quick in a fight and ordinary on the road unless its profile says more | D13 |
| F09 | **Several needed words are taken.** "Traits" means personality traits (F07A). "Adaptation" means learning a new era or setting (F10). "Resistance" already names a CON check (F13) | D03 |

**Editorial: corrected only if you approve D18**

| ID | Finding |
|---|---|
| F10 | The approval register numbers the U04 decisions differently from the rule file. Optional species is U04-02 in the register (line 399) and U04-06 in the rules (line 161). Both approve it |
| F11 | Character Creation line 172 calls the 18-stage sequence "not an existing approved rule". Its U04 approval is recorded at line 207 onward and in the register |
| F12 | The Species and Cultures README (line 27) says the Mechanical Index tracks species mechanics as outstanding. The Index has no species entry |
| F13 | The current rules revision date still reads 2026-12-20 (Character Creation line 464), although approved rule changes followed on 24 December |

## 6. The proposed interface

This is a design for review, not rule text.

**One principle: write only differences.** Each line answers one question and points to the rule that already handles it. A line has three possible states:

- **As reference:** leave it out. The current rule applies.
- **Changed:** state the change in one line.
- **Not applicable:** the being has no such need or part.

| Profile line | Rule it connects to |
|---|---|
| Name, ID, game, version, link to the lore record | Species template |
| Attribute changes and creation limits | F07.2 |
| Life stages matched to starting-age bands | F07A 2.4 |
| Body: size word, hands or equivalent, equipment fit, speech | F12, F17, F07B |
| Movement: extra modes and their conditions | F11, F19 |
| Senses: which sight or hearing rules change | F12B |
| Needs: food, water, air, rest, temperature | F20, F13, F14, F19C |
| Health: recovery, care, disease | F13, F20A |
| Protection and natural attacks | F12, F12A |
| Innate traits, each in the RD-005 ability format | The rule each trait uses |
| Limitations, and the balance review | RD-012 |

**At the table,** the player copies only the changed lines into existing spaces.

**Does it fit different games?** These show coverage only. They are not proposed species.

| Game | What it writes |
|---|---|
| Human-only, any era | Nothing. The module stays off |
| Fantasy with several peoples | One profile each: some attribute limits, a sense, a life-stage match |
| Science fiction with synthetic people | A profile where food, air and disease are "not applicable" and care uses repair skills |
| Horror with one inhuman character type | One profile, with its supernatural powers left to E06 to E09 |
| No humans at all | Profiles as needed. The human reference remains only as a set of default numbers |

**Your fixed principles hold.** The design adds no dice, pools, levels, grid or software. D100 and D20 remain the primary dice, skills remain the core, and classes stay optional.

## 7. Owner decisions

For each decision, **A is recommended**. Any new number a game writes needs calibration and playtesting.

### E01-D01. What belongs to E01?

- **A. A bounded scope.** E01 owns the species profile, inherited variation, physiology exceptions, ordinary size, natural movement and senses, natural armor and attacks, and life stages. It does not own culture, talents bought by a player, supernatural powers, creature design or transformation.
- **B. The title only.** Leave size, aging and senses for later packages.
- **C. The wider Roadmap list,** including cultures and languages.

**Why A:** B leaves gaps that ten approved hooks already point to. C mixes biology with culture.
**Consequence:** E01 owns FEX-02 and FEX-03 in full. It shares two. For FEX-04, E01 owns size and E10 owns attribute scaling above 100. For FEX-17, E01 owns the shared rule for resistance, immunity and vulnerability (D10), and the packages that grant them through powers, items or creatures apply that rule.
**Compatibility:** cultures still need a home. RD-031 section 2 covers their scope but no E-package is named.
**Evidence:** Roadmap lines 125 to 143, 617 to 619; Approved Research Decisions line 2700.

### E01-D02. Is the module optional?

- **A. An elective module, off by default, available in all six presets.** Using it does not make a campaign Custom. When off, every character uses the current rules and no species line appears.
- **B. Always on,** with a compulsory "human" entry.
- **C. Custom only.**

**Why A:** it matches CF-084 and keeps human-only games free of paperwork. B adds a record with no effect.
**Consequence:** Optional Rules gains one row in place of E01's share of the "E01-E10" row.
**Evidence:** Optional Rules lines 138, 592, 670; U04-06; RD-018 item 5.

### E01-D03. How are species, ancestry and culture separated?

- **A. Three separate terms.** *Species* is the kind of being, with one profile. *Ancestry* is an optional inherited variation within a species. *Culture* is learned and never follows automatically from either. Use "innate trait" and "environmental tolerance" to avoid the existing meanings of "trait" and "adaptation".
- **B. One combined "origin" package** covering biology and upbringing.
- **C. Let each game define the terms.**

**Why A:** any character can be raised in any culture, and it upholds the ban on ancestry-based social penalties. B ties behavior to birth.
**Consequence:** a game may call its species "peoples", "lineages" or "models". Only the rule terms are fixed.
**Evidence:** finding F09; Approved Research Decisions lines 3134, 3140; Character Creation line 130.

### E01-D04. What does a species profile contain?

- **A. The differences-only profile in section 6.** It serves player characters and fully recorded NPCs alike. Quick-build NPCs note only what matters in the scene. The profile is chosen at creation and changes only through an approved module such as transformation.
- **B. A complete profile** with every line filled in.
- **C. Free text** agreed with the GM.

**Why A:** it is the shortest record that still gives a definite answer. B repeats the core rules for each species. C cannot be checked.
**Compatibility:** the profile points to rules and never restates them. RD-016 governs later changes of form.
**Evidence:** Survival line 366; Character Creation line 185; Approved Research Decisions lines 2689 to 2703.

### E01-D05. How do attribute changes fit the 350 total?

- **A. Changes add up to zero.** A profile may move points between attributes. Apply the change to Base once, after the primary award and before any age trade. The total stays 350 and every final score stays within its limits. If a change would break a limit, the player rearranges the assignment. Nothing is cut off or lost. A profile may also have no change at all.
- **B. Bonuses on top of 350,** with a different total per species.
- **C. No attribute changes.** Species differ only through limits and traits.

**Why A:** it follows the age-trade precedent and keeps the approved validation rule working. B needs a new budget and makes some species simply better. C is the simplest and remains available to any game.
**Consequence:** the Foundation supplies no amounts. Ten points in one attribute move a skill base by 5; ten points of STR or CON move Health by 1. As F02 shows, this mainly affects the Standard Array and random methods.
**Compatibility:** scores of 70 (random) or 65 (array), plus a 3-point award and a 5-point age trade, reach 78 or 73. Large changes will therefore force some rearranging.
**Evidence:** Attributes lines 171, 234, 248, 252; Occupational Attribute Development; Game Foundations line 48.

### E01-D06. Can a species change the attribute limits?

- **A. Tighter creation limits only.** A profile may raise a minimum or lower a maximum inside the current 15-to-80 range, and may lower the ceiling of 100. Ceilings above 100 are not available through E01.
- **B. Allow ceilings above 100 now.**
- **C. No changes to limits.**

**Why A:** limits distinguish species under all three methods. B cannot work through training (F03) and would affect the 1-to-99 target rule.
**Consequence:** one raised minimum of up to 50 can always be met with random generation, because each pair contains a score of at least 50. A higher one may not be. The profile must say what happens then: choose another method or another species.
**Compatibility:** U02-06 still allows exceptional ceilings. FEX-04 lists extraordinary attribute scaling as required work, so this decision assigns it to E10, with E15 applying the result. It does not withdraw it.
**Evidence:** finding F03; Attributes line 185; Advancement and Training line 276; Resolution line 153.

### E01-D07. Do species give skills, competencies or languages?

- **A. No.** Skills come from the existing 100 + 100 points and competencies from their own budget. A species may make something physically possible, such as flight, without granting training in it.
- **B. Allow grants taken out of the existing budgets.**
- **C. Allow free extra grants.**

**Why A:** it prevents double grants and leaves learned abilities to background and culture. B is workable but adds a second allocation to track. C breaks the creation budgets.
**Consequence:** a missing ability, such as having no speech, is a body line in the profile, not a language penalty.
**Evidence:** Character Creation lines 202, 209; U04-13 in the rule file; Approved Research Decisions lines 2773, 2784.

### E01-D08. How are innate traits defined and balanced?

- **A. Written in the approved ability format and reviewed as a whole package.** Compare the profile with the reference using RD-012's questions: usefulness, limits, risks and counterplay, including passive benefits and noncombat value. The game's owner approves it. Traits have no point price.
- **B. A point-buy cost** for each trait.
- **C. A shared list of traits** that players pick from.

**Why A:** you already approved contextual balance (RD-012, option B). B needs a price list nobody has calibrated. C is E03's job.
**Boundary:** a trait every member has at creation belongs to E01. Anything a player buys, chooses or trains belongs to E03. A supernatural or psychic trait is only named here, and its rules come from E04 to E09.
**Evidence:** Approved Research Decisions lines 1363, 2486 to 2573, 2567.

**Owner clarification (approved 2026-12-24 19:07Z; governs this decision).** All innate abilities must conform to the E03 shared ability framework. E01 establishes which abilities a species possesses. E03 establishes how those abilities are mechanically expressed. There is no separate species ability subsystem.

### E01-D09. How do different bodies meet basic needs?

- **A. Name a change to an existing rule.** A need may be changed or not applicable, as set out below. Thresholds, rates and formulas stay the same.
- **B. Separate survival and health rules** for living, synthetic and undead beings.
- **C. Leave it to the GM.**

| Need | What a profile may do under A | Result |
|---|---|---|
| Food and water | State a different daily amount or substance, or "not applicable" | The shortage rules run on the declared amount. With no need, no shortage is counted |
| Breathing | Name what it can breathe, or "not applicable" | Suffocation and drowning exposures do not arise where it can breathe |
| Sleep | Name another form of eight-hour rest | It counts exactly as sleep: stamina restored, 20 stress removed. This closes F05 |
| Temperature | Name the conditions it tolerates | No exposure check for those conditions |
| Disease and poison | Name what can affect it | Uses the existing susceptibility field |
| Healing | Name what rest and care mean, and which existing skill gives care | The recovery rates stay the same. A synthetic being could use a repair skill |

**Why A:** it uses the eight properties you approved in U15 and adds no second health system. B duplicates approved rules. C gives different answers at each table.
**Consequence:** "not applicable" is a real advantage and must be weighed under D08. Faster healing and shorter rest need calibrated numbers, so the Foundation supplies none.
**Evidence:** Survival lines 228 to 245, 313, 660; Injuries and Recovery lines 145 to 174, 310, 320; Psychology line 276.

**Owner clarification (approved 2026-12-24 19:07Z; governs this decision).** Distinguish normal, modified and nonapplicable physiological needs. Game-defined alternatives such as maintenance, recharging or inactivity are permitted where appropriate. No biological requirements are imposed on nonbiological beings. Unintended recovery advantages are prevented, as in the sleep row above.

### E01-D10. How do natural armor, resistance and vulnerability work?

- **A. Use the armor rule.** Natural protection is a rating from 0 to 3 for named kinds of harm. It adds to worn armor under the same cap of 3. "Resistant to fire" therefore means natural armor that covers fire. A vulnerability raises the harm profile one step for a named kind, up to Extreme. Immunity is allowed only where an exposure cannot affect the being, as in D09.
- **B. Resistance lowers the harm profile one step,** separately from armor.
- **C. No protection until E10.**

**Why A:** the armor rule already limits protection by kind of harm, so resistance needs no new mechanic. B lets protection reach 4 with armor 3 (F04), and does nothing against Low harm if Low is the minimum.
**Consequence:** vulnerability is the one new use of a rule. One step equals 1 harm. Vehicle collisions already use one-step changes.
**Compatibility:** harm-type names are still Proposed. A profile names the harm in plain words, as armor entries do now. Shields, barriers and any wider harm-type list remain for E04, E14 and E16, under the same cap unless you decide otherwise. FEX-17 covers extraordinary resistance too, so supernatural, technological and creature sources use this same rule and no second one. Falls stay excluded, as for worn armor.
**Evidence:** Combat lines 154 to 174, 268, 457, 600 to 611; U08-06, U08-08, U08-18.

**Owner clarification (approved 2026-12-24 19:07Z; governs this decision).** The existing protection cap of 3 and a single authoritative resistance procedure are retained. Exceptional immunity is permitted through specifically approved modules or profiles where justified, in addition to the exposure case named above. Unrestricted stacking, additional numerical values and duplicate resistance systems are not authorized.

### E01-D11. How do natural attacks and unusual limbs work?

- **A. Use the existing attack rules.** A natural attack uses Close Combat and an existing harm profile. The default is Low, as for unarmed. A profile may state Moderate; anything higher needs a specific balance review. The profile also says whether the being has hands or an equivalent. Extra limbs never give extra actions.
- **B. A separate natural-weapon table** with its own values.
- **C. Description only.** All natural attacks count as unarmed.

**Why A:** it matches the quick-build creatures and protects the action limit in U07-16. B duplicates the weapon classes.
**Consequence:** a being without hands cannot use hand-held gear unless adapted, or keep a hold without an equivalent grip.
**Evidence:** Combat lines 243, 268, 368, 620; NPCs line 404; Time and Actions line 208.

### E01-D12. What does size do?

- **A. Size is a descriptive word with no automatic modifier.** Health, carrying and movement already follow attributes. A profile may add a carrying adjustment only if STR does not already account for it. Size also decides whether equipment and spaces fit.
- **B. A size table** with bonuses to Health, attack, defense and carrying.
- **C. Ignore size.**

**Why A:** it extends the approved "no weapon or extra harm by size alone" wording and avoids counting size twice.
**Durability:** Health is (STR + CON) ÷ 10. The approved small, medium and large builds give 5, 10 and 14. Creation limits allow 16, and scores of 100 allow 20. E01 leaves that formula alone. Beings that need more belong to E10, which must decide whether creature attributes may exceed 100.
**Compatibility:** combat between greatly different sizes belongs to E10 and E12. No grid or measured reach is introduced.
**Evidence:** NPCs lines 391 to 404; Inventory Rules line 115; Attributes line 171; Roadmap lines 139, 229.

### E01-D13. How do natural movement and special senses work?

- **A. Declared modes and named exceptions.** *Movement:* a natural mode such as flight or swimming uses the ordinary walking allowance unless the profile states another. The profile gives its conditions, such as space, load or free limbs. It adds no action. *Senses:* a profile names the condition it changes. It may ignore dim light, or treat dark as dim, or ignore both. A lost sense uses the existing blinded or deafened effects.
- **B. New speed and vision tables.**
- **C. Description only,** with the GM deciding each time.

**Why A:** it reuses the current allowance and the −10 and −20 sight penalties. B adds uncalibrated numbers.
**Consequence:** flight changes how scenes work even at walking speed, so D08's review must consider it. Someone who loses flight falls under the existing rule.
**Compatibility:** aerial combat belongs to E12. Journeys use foot travel unless the profile states a calibrated rate (F08).
**Evidence:** Time and Actions lines 99, 111, 116; Combat lines 506 to 509; Travel and Environment lines 169, 502; Approved Research Decisions line 2691.

**Owner clarification (approved 2026-12-24 19:07Z; governs this decision).** Existing movement allowances serve as defaults. Species profiles may establish approved exceptions for different movement modes. Walking, swimming and flying are not assumed to have identical movement rates. No separate movement engine is introduced, and no new numerical value is authorized by this decision. This replaces the wording "uses the ordinary walking allowance unless the profile states another".

### E01-D14. How does mixed ancestry work?

- **A. One profile per character.** The player chooses one parent species' profile and describes the rest. A game may instead write a separate mixed profile, reviewed like any other. Benefits from two profiles are never added together. The option is off unless the game elects it.
- **B. Mix and match:** the player takes some lines from each parent.
- **C. No mixed ancestry** in the Foundation.

**Why A:** it needs no new mechanic and prevents picking the best of both. B needs trait prices and compatibility rules.
**Consequence:** the same method covers hybrids, engineered beings and crossed lineages in any genre. The Foundation never says which species can mix.
**Evidence:** no current provision; Character Creation line 202 (no duplicate full packages).

### E01-D15. How do other lifespans use the starting-age rule?

- **A. Each species matches its own ages to the four existing bands.** The trade, the 25-point skill exception and the 350 total stay as approved. The human ages remain the reference. A profile must say when a member is an adult. A species with no match uses the middle band, which has no trade.
- **B. Scale human ages** by a lifespan multiplier.
- **C. Keep human ages for everyone.**

**Why A:** it completes U02-07 without changing your approved rule. A 200-year-old in a long-lived species may be a young adult. B gives odd results for beings that mature quickly and then live long.
**Consequence:** a species may use fewer than four bands. Player characters remain adults of their species.
**Compatibility:** life-stage traits are not included. A game that wants them writes separate traits under D08.
**Evidence:** Character Creation lines 693, 711 to 729; Attributes lines 135, 248; Approved Research Decisions line 3196.

### E01-D16. What about aging during play, and beings that never age?

- **A. No new effect.** The ten-year aging review stays Proposed and unused. A being that does not age uses the middle band and never needs a review. Unusual or magical aging belongs to the package that causes it.
- **B. Approve the aging review now** and adapt it for each species.
- **C. Add lifespan and old-age rules.**

**Why A:** nothing in E01 depends on the review, and few campaigns last long enough to need it. It can be decided separately under RD-031 section 7.
**Consequence:** a long lifespan gives no extra skill, competency or money at creation.
**Evidence:** Character Creation line 708; Optional Rules lines 224, 653; Approved Research Decisions lines 3190 to 3200.

### E01-D17. How is species recorded at creation?

- **A. One added step and a few lines.** When the module is on, choose the species after the concept and before the background. Apply its attribute change after the primary award. Changing species rechecks everything that depends on it. The worksheet gets one optional block. The five-page sheet gets no new page; changed lines go in existing spaces. The new rule file lists the module's record fields as the sheet architecture requires: which are required or optional, which are set at creation or change in play, and which only the GM sees.
- **B. Rewrite character creation** around the 18-stage outline.
- **C. A separate species sheet.**

**Why A:** it matches the approved outline, the "add no pages" ruling and the new sheet architecture, which leaves field definitions to each module and defers printable templates. B reopens finished work for no mechanical gain.
**Evidence:** Character Creation lines 185, 233, 425; Character Sheets line 11; Character Creation Worksheet sections 1, 2 and 7; Universal Character Sheet Architecture sections 2B, 3 and 4.

### E01-D18. Where do the rules live, and should small errors be fixed?

- **A. One new file, `Rules and Mechanics/Species and Physiology.md`,** holding the rules, a blank profile and neutral examples. Other rule files link to it. Findings F10 to F12 are corrected in the same change, and the rules revision date (F13) is updated. A separate printable template waits for Phase 4.
- **B. Spread the rules** across the existing files.
- **C. Extend the lore template** with mechanics.

**Why A:** it gives the subject one authority. B hides the rules in about ten files. C breaks CF-017.
**Compatibility:** the new file sits in an existing folder, so the directory structure does not change. Original wording is archived before any edit.
**Evidence:** AGENTS.md sections 1 and 2; Repository Standards, Subject ownership; CF-010, CF-017; Template Inventory line 48.

## 8. Dependencies on other packages

E01 can be written without any other E-package. It must leave these subjects alone:

| Package | What E01 provides | What E01 must not do |
|---|---|---|
| E02 Classes | The rule that species give no skills or class access | Set class eligibility |
| E03 Talents, traits | The line between innate and chosen traits | Create a trait list, prices or drawbacks for points |
| E04 to E07 Magic, divine, psychic | A place to name a supernatural trait | Define powers, costs or resources |
| E08 Transformation | A profile that a form can temporarily replace | Define changing form (RD-016 governs) |
| E09 Alchemy, curses | Susceptibility entries | Define curses, corruption or magical aging |
| E10 Creatures | The shared body, protection and attack lines | Build creatures, swarms or attributes above 100 |
| E11, E12 Mounts, special combat | Movement modes and size words | Define mount profiles, aerial or mounted combat |
| E14, E15 Technology, augmentation | A reference body to modify | Define implants or upgrades |
| E16 Equipment | An equipment-fit line | Price or balance adapted gear |
| E17 Encounters | Nothing beyond the profile | Rate threats |

**E10, E08 and E15 depend most on E01.** Doing E01 first lets them share one set of body lines. E13 and E18 have no direct dependency.

**Dependency update (owner clarification to D08, 2026-12-24).** The statement above that E01 "can be written without any other E-package" is superseded for innate abilities. E01 is developed as two internal milestones with no new package identifier: **E01-M1** (the species profile core: D01 to D07, D09 to D18 without innate abilities) can be written without any other E package; **E01-M2** (innate abilities, D08) must be written in the E03 ability format and follows E03-M1. E01 implementation is gated by formal owner acceptance of Wave 0 and completion of E03 Part 1 (E03-M1).

**Dependency amendment (CF-163, owner directive 2026-12-24 19:52Z).** The two-milestone statement above is amended to the approved requirement that E01 implementation follows E03 Part 1 acceptance. **E01-M1** now needs E03-M1 as well as Wave 0 acceptance; the earlier statement that E01-M1 "can be written without any other E package" is superseded and kept above for traceability. **E01-M1 scope** is D01 to D07 and D09 to D18, which includes **D17** (species recorded at creation, record fields) and **D18** (the new rules file `Species and Physiology.md`, the F10 to F13 corrections and the revision date). **E01-M2** is D08 (innate abilities in the E03 ability format) and also needs E03-M1. No mechanic is implemented by this amendment.

## 9. Proposed acceptance criteria

1. With the module off, every existing creation example gives the same result, and no record gains a compulsory field.
2. Every profile line names an existing rule, or is listed as a new rule you approved. **[Updated by owner clarification: every innate trait is written in the E03 ability format, and a profile line never creates a separate species ability subsystem (D08)]**
3. The Foundation contains no named playable species, setting lore or uncalibrated value.
4. All three attribute methods end at 350 and inside the limits with a sample change and age trade. A breach is rejected, never trimmed.
5. Total protection never exceeds 3 from any mix of natural and worn armor. **[Updated by owner clarification: a single authoritative resistance procedure; exceptional immunity only through a specifically approved module or profile; no unrestricted stacking, additional numerical values or duplicate resistance system (D10)]**
6. Extra limbs, movement modes and traits give no extra action. **[Updated by owner clarification: this includes different movement modes; walking, swimming and flying are not assumed to share a rate, an approved profile exception is stated per mode, and no separate movement engine exists (D13)]**
7. "Not applicable" food, air and sleep each work in a full worked example, without faster stress recovery. **[Updated by owner clarification: each need is classed normal, modified or nonapplicable; game-defined alternatives such as maintenance, recharging or inactivity work in a worked example; no biological requirement is imposed on a nonbiological being (D09)]**
8. Mixed ancestry never combines two profiles.
9. The four approved age bands and the Proposed aging review are unchanged.
10. No rule gives a social or behavioral penalty because of ancestry.
11. Three neutral sample profiles can be completed with paper, a pencil, D100 and D20: one living, one synthetic and one with unusual movement. They are marked as illustrations.
12. Every changed passage is archived first, all links work, and the registers match.
13. The module's record fields meet section 2B of the sheet architecture, including a paper example and a minimal-field test. With the module off, no species field is compulsory.
14. Self-verification, Atlas's review, playtesting and your acceptance are recorded separately.

## 10. Bounded implementation plan

**Not started. It needs your explicit approval.**

| Step | Work | Files |
|---|---|---|
| 1 | Record your decisions. Archive the exact passages to be changed | Decision and Owner Approval Registers, Archive |
| 2 | Write the new rule file with a blank profile and three neutral samples | Species and Physiology |
| 3 | Add links and the few operative lines each approved decision needs | Attributes, Character Creation, Time and Actions, Combat, Injuries and Recovery, Survival, Inventory Rules, Travel and Environment, Disease, Psychology |
| 4 | Add the module row, worksheet block, glossary terms and index entry | Optional Rules, Character Creation Worksheet, Game Foundations, Mechanical Index |
| 5 | Correct F10 to F13 | The files named in section 5 |
| 6 | Run the acceptance checks and record them as self-verification | Validation evidence |
| 7 | Update the registers, commit, read back, and stop for Atlas and you | Development registers |

**Outside the plan:** other E-packages, Phase 4 templates, named species, numerical calibration, the aging review, and v1.0 certification.

## 11. What was and was not checked

I read the governing records, the roadmap, the registers and the species-related passages of the rules, and searched all active files for species, ancestry, physiology, size, senses, movement and life-stage terms. I did not reread every line of the larger rule files. The sheet architecture arrived on `main` after the main review. I read it in full and updated section 3, D17 and the acceptance criteria. Its approval is stated in the file itself, but that commit did not add an entry to the decision or approval registers. The arithmetic in F02 to F05, D05, D06 and D12 comes from the current formulas. The design has not been playtested or independently verified.

## 12. How to answer

"**Approve A for all**" is enough, or list exceptions, such as "A for all except D10 = B". One point needs your own words: does your approval include implementation, or the decisions only?

**Answer recorded 2026-12-24 19:07Z:** Option A for all eighteen decisions, with the four clarifications above. The approval is for the decisions only; implementation is not authorized and is gated as stated in the record at the top of this file.
