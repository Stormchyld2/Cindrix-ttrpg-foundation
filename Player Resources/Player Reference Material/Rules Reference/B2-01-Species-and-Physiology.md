# Species and Physiology — Rules Reference

```
Aid: Species and Physiology reference | Kind: reference sheet
Audience: Shared (no GM-only passage in the owning file)
Foundation baseline: Cindrix-ttrpg-foundation main at Closing Package 1 acceptance (CF-305) plus this package
Aid revision: CP2-1 (2026-12-25)
Controlling rules: CAN-058#species-and-physiology (E01-D01 to D18, CF-117 to CF-135, accepted CF-170) — [Species and Physiology](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md)
Modules required: E01-SPEC (elective, off by default). Excluded when module disabled: yes
Status classes shown: Approved | Provisional  (Proposed, Superseded and Unresolved material is excluded from active play aids)
This aid is derived. It is not rules authority.
```

**Calibration and human playtesting are outstanding** for this module. The module defines how a species profile is written and used; it defines **no species, no attribute change, no resistance rating, no movement rate and no ability**. Every number in a profile is written and approved by the game that owns the profile.

## 1. When it applies
Elective, off by default, available in all six presets, never makes a campaign Custom (CAN-058#2-module-status-and-switching-e01-d02). Off: every character uses the current rules and no species field is imposed. On: a character has at most one species profile (plus optional ancestry). Quick Start, Casual and Standard carry only the changed lines; Advanced and Simulation carry the same lines in more detail; outcomes do not change with detail.

Terms (CAN-058#3-three-terms-kept-apart-e01-d03): **Species** = kind of being, one profile. **Ancestry** = optional inherited variation inside a species, a few changed lines. **Culture** = learned, never mechanical here. No ancestry-based automatic behavioral or social penalty exists; any character may be raised in any culture. Say **innate ability** (not "trait") and **environmental tolerance** (not "adaptation") to avoid clashing with F07A, F10 and F13 terms.

## 2. Writing a profile: differences only (CAN-058#4-the-species-profile-e01-d04)
Each line is **as reference** (omit), **changed** (one line plus the rule it changes) or **not applicable**. A profile never restates a rule or copies a formula. It is chosen at creation and changes only through an approved module (such as transformation, E08). Lines: Identity; Attributes; Life stages; Body; Movement; Senses; Needs; Health; Protection; Natural attacks; Innate abilities; Limitations and balance. The profile is an Individual Rule record; its lore record (Species template) carries no number.

## 3. Attributes (CAN-058#5-attributes-e01-d05-e01-d06)
- **Changes sum to zero**; creation total stays **350**. Applied once, to Base, in this order: (1) generate and assign the seven scores by an approved method (345); (2) add the primary creation award (350); (3) **apply the species attribute change**; (4) apply any permitted age trade; (5) calculate derived statistics, skill bases, etc.
- Limits are checked after step 3 and again after step 4: every final score inside **15 (plus any protected award) to 80** and inside the profile's own limits. If a limit would break, **the player rearranges the assignment and applies the change again. Nothing is trimmed or clipped.** Rejected: a change that does not sum to zero, one that breaks a limit, one applied twice.
- Ten points of an attribute move the skill base by 5; ten points of STR or CON move Health by 1. The change is permanent Base, not a Modifier.
- **Tighter limits only**: a profile may raise a minimum, lower a maximum inside 15–80, or lower the advancement ceiling of 100. It may **not** raise a creation limit above 80, lower a minimum below 15 plus the award, or raise the ceiling above 100. Ceilings above 100 are not available through E01 (attribute scaling above 100 belongs to E10). Check target limit of 1 to 99 is unchanged.
- Meeting a raised minimum: the profile states what happens if a method cannot meet it (choose another method or species). Under the random method each of the three complementary pairs sums to 100, so three scores of at least 50 are always available; a raised minimum of up to 50 on one attribute can always be met.

## 4. No skills, competencies or languages (CAN-058#6-no-skills-competencies-or-languages-e01-d07)
A species grants no skills, competencies, languages, qualifications or class access. It may make something physically possible (flight, night vision) without granting training. A missing capability (no speech) is a Body line, not a language penalty. A species grant never stacks with a background grant (U04-13).

## 5. Innate abilities (CAN-058#7-innate-abilities-e01-d08-owner-clarification)
- Every innate ability is an E03 ability record (25-field format): Category **Species**; Acquisition granted at creation by the species profile; Prerequisites none beyond the species. E03 rules for action economy (no action exception without individual owner approval), costs, stacking, resistance and counteraction apply as written. See [Abilities and Talents reference](B2-03-Abilities-and-Talents.md).
- **Profile line or record, once**: a structural fact the existing rules already express (extra movement mode, sense, natural armor, natural attack, need not applicable) is a profile line; something the being *does* that no rule expresses, or that needs trigger, cost, duration or resistance, is an ability record; supernatural, psychic or technological features are records named here with their rules in E04–E09, E14, E15. Never written twice. Regeneration, extra healing and shortened rest are ability records needing individual balance review and owner approval; the Foundation supplies none.
- **Balance**: no point price. The game's owner approves the whole profile against the human reference on usefulness, limits, risks and counterplay (RD-012), counting passive and noncombat value. Record the result in the Limitations and balance line.

## 6. Physiological needs (CAN-058#8-physiological-needs-e01-d09-owner-clarification)
Each need is **Normal** (not written), **Modified** (substance, amount or alternative stated in the terms of the existing rule) or **Not applicable** (the word, with the one rule it removes). Game-defined alternatives are allowed (fuel, recharging, maintenance, inactivity for a constructed being); no biological requirement is imposed on a nonbiological being; no second health or survival system is added. Thresholds, rates and formulas stay the same; only the declared amount or substance changes.

| Need | Modified | Not applicable |
|---|---|---|
| Food and water (one food ration and one water ration per person-day; Survival) | Different daily amount or substance; shortage rules run on the declared amount | No shortage counted |
| Breathing | Name what the being can breathe | Suffocation and drowning exposures do not arise; other hazards unaffected |
| Rest | Another form of eight-hour rest uses the existing adequate-sleep amounts, never also the hourly amounts for the same hours; quiet hours stay available | No sleep requirement; eligible quiet hours at hourly amounts remain available |
| Temperature | Name tolerated conditions | No exposure check for them |
| Habitat | Name compatible environments | Compatible everywhere the rules allow |
| Disease and poison | Use the Disease catalogue field Susceptibility | Immunity (section 8) |
| Healing and care | State what rest and care mean and which existing skill gives care | n/a — always state it |
| Supernatural sustenance | Explicit requirement the owning module defines | n/a |

### Recovery without double counting (CAN-058#83-no-unintended-recovery-advantage-finding-f05-ij-01-as-clarified-by-the-owner) [PROVISIONAL marked provisions: the existing human difference between hourly and sleep amounts belongs to F14 calibration, open item 3]
Existing amounts: eight eligible quiet hours remove **40 stress** (5 per hour); adequate eight-hour sleep removes **20 stress** and restores remaining stamina *instead of* the hourly amounts for those hours. This module changes neither. **A species never gets both for the same hours.** An equivalent eight-hour period (recharge, maintenance, inactivity) uses the adequate-sleep amounts and does not also accumulate hourly amounts. Any being may use eligible quiet hours at hourly amounts (safe, no ongoing acute threat). Each hour is resolved by **one** procedure. Faster healing or shorter periods are ability records under E03. Test: for the same eight hours, recovery equals what one existing procedure gives the human reference.

## 7. Natural armor, resistance, immunity, vulnerability (CAN-058#9-natural-armor-resistance-immunity-and-vulnerability-e01-d10-owner-clarification)
- **Natural protection is armor**: rating **0 to 3** for a named kind of harm; counts inside the **cap of 3** with all other protection (worn, magical, technological, ability); applies once per hit; counts only against the harm it names. Total protection never exceeds 3 from any mix. Name the harm **in plain words**. [PROVISIONAL / not active: the Combat section 6 harm-type names are still Proposed (CAN-058#91-natural-protection-is-armor, Mixed); use plain words, not those names.] It does not reduce falls or collisions unless the profile says so.
- **Vulnerability**: raises the harm profile one step for a named kind of harm, up to **Extreme** (Low, Moderate, High, Extreme add +0, +1, +2, +3); applied once, never combined with another vulnerability to the same harm (CAN-058#92-vulnerability).
- **Resistance checks are separate**: a resistance check decides whether an effect affects the target; the cap of 3 applies only to harm protection (CAN-058#93-resistance-checks-are-separate). No second resistance procedure is added.
- **Immunity** (CAN-058#94-immunity): only (1) where the exposure cannot affect the being, or (2) exceptional immunity through a specifically approved module or profile, owner approval recorded, naming the exact harm. Not authorized: unrestricted stacking, extra numerical values, a duplicate resistance system. Immunity never covers a different harm and does not cure an existing injury or disease.
- Supernatural, technological and creature sources use this same rule (CAN-058#95-sources-and-boundaries).

## 8. Natural attacks, size, movement, senses
- **Natural attack** (CAN-058#10-natural-attacks-and-unusual-limbs-e01-d11): uses **Close Combat** and an existing harm profile; default **Low**; a profile may state **Moderate**; higher needs balance review and owner approval. It is an attack, not an extra action. Extra limbs, extra attacks, movement modes and innate abilities never give an extra action (Time and Actions U07-16; E03 section 6). The profile states whether the being has hands or an equivalent grip; without one it cannot use hand-held gear unless adapted and cannot keep a hold.
- **Size** (CAN-058#11-size-e01-d12): a descriptive word with no automatic modifier. A carrying adjustment only if STR does not already account for it. No weapon or extra harm by size alone. Size decides whether equipment, vehicles and spaces fit; no automatic resizing. Health = max(1, floor((STR + CON) / 10)); approved small, medium and large quick builds give 5, 10 and 14; E01 leaves the formula alone (greater needs belong to E10). No grid or measured reach.
- **Movement** (CAN-058#121-movement): walking M = floor((STR + DEX + CON) / 3); walking allowance = max(1, floor(M / 5)) metres per round. A profile may declare a natural mode (flight, swimming, climbing, burrowing, other) with its conditions, its allowance ("as the existing calculation" or an owner-approved exception number) and what happens when the condition fails. Modes are not assumed to have identical rates. No separate movement engine.
- **Senses** (CAN-058#122-senses): name the condition changed (ignore dim light, treat dark as dim, ignore both); dim light −10, dark −20 on sight tasks. Other senses name the tasks supported. A lost sense uses the existing blinded and deafened conditions. No new sense table or modifier.

## 9. Mixed ancestry, life stages, recording
- **Mixed ancestry** (CAN-058#13-mixed-ancestry-e01-d14, Mixed): optional, off unless elected. The player chooses one parent species' profile and describes the rest in words, or the game writes a separate mixed profile reviewed under the balance rule. Benefits are never added together; never two profiles.
- **Life stages** (CAN-058#141-mapping-other-lifespans-d15): human starting-age bands are the reference. Youthful: move up to 5 points from INT/PER/WIL/PRE into STR/CON/DEX. Baseline: no trade. Experienced and Elder: move up to 5 points from STR/CON/DEX into INT/PER/WIL/PRE and one personal-pool skill may take up to 25 points. The profile states the adult age and each band's age range in its own units; may use fewer than four bands; no match uses Baseline. Player characters are adults. The 350 total stays. Life-stage traits are not included (write them as innate abilities if wanted).
- **Aging** (CAN-058#142-aging-during-play-and-beings-that-never-age-d16, Mixed): the ten-year aging review is Proposed and unused (not active; not shown here). A being that does not age uses Baseline and never needs a review. A long lifespan gives no extra skill, competency or money.
- **Recording** (CAN-058#15-recording-at-creation-e01-d17): choose species after the concept and before culture and background; the species change is applied inside stage 04 (attributes) in the order above. Changing species rechecks everything that depends on it (Character Creation 7.1.15). Fields: Species (name and profile ID, required when on), Ancestry (optional), attribute change applied, profile creation limits, life-stage band and starting age, changed lines (only those that differ), innate abilities (E03 records), balance review reference (GM or game record; GM-only). The sheet records the result; it never calculates or grants. No new tracker, no new sheet page; the Character Creation Worksheet carries one optional species block.

## 10. Not provided by this module (CAN-058#16-dependencies-and-boundaries)
Any named species, setting lore, numeric modifier, resistance rating, movement rate, sense table, regeneration or healing rate, ceiling above 100, aging review, or class eligibility. Culture, chosen talents, powers, creatures (E10), transformation (E08), implants (E14/E15) and pricing (E16) belong to their own rules.

## 11. Arithmetic check of existing rules (CAN-058#17-checks-of-the-existing-rules-arithmetic-only-not-species-values)
The following is an arithmetic demonstration of order of steps, **not a species value**. Standard Array 65/60/55/51/47/41/31 (350; Health 12, Stamina 50, movement index 60, walking allowance 12 m) with an arbitrary STR +5/PRE −5 becomes 70/60/55/51/47/41/26 (Health 13, movement index 61, allowance 12) and after a Youthful trade of 5 PER→STR 75/60/55/51/42/41/26 (Health 13, index 63, allowance 12).

## 12. Blank profile
The owning blank profile is [Species and Physiology section 18](../../../Rules%20and%20Mechanics/Species%20and%20Physiology.md#18-blank-profile-copy-only-the-lines-that-change) (CAN-058#18-blank-profile-copy-only-the-lines-that-change); a printable template is a separate Phase 4 deliverable.

**Excluded from this aid:** CAN-058#19-three-illustrations-non-normative-no-values-approved three illustrations (non-normative, approve nothing); CAN-058#17-checks-of-the-existing-rules-arithmetic-only-not-species-values (arithmetic checks of existing rules with worked numbers; "not species values"; they restate no rule).
