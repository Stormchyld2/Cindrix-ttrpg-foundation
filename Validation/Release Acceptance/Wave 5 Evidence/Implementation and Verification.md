# Wave 5 Implementation and Verification (E05-M2 to E18-M1)

This is an implementation and self-verification record for the seven Wave 5 milestones. **It is not independent verification and not acceptance.** Atlas's independent verification and the owner's formal acceptance are outstanding. Calibration, human playtesting, paper-play usability and final release acceptance are outstanding for every milestone. Nothing for Wave 6 was developed.

## 1. Authority

Owner message 2026-12-25 00:12Z (CF-220, CF-221): Wave 4 accepted; Option A for all 22 Wave 5 decisions with binding clarifications 16 to 22; "Immediately implement all seven Wave 5 milestones in dependency order." Baseline: `72f1857`. Decisions CF-222 to CF-243 (package: [Wave 5 Consolidated Owner Decision Package](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/fd8cd9e03aa3b44dbf8cf020bae993791631c2ba/Development/Wave-5-Consolidated-Owner-Decision-Package.md)). No new owner decision was needed or recorded; no numerical value, resource pool, advancement currency or action exception was introduced.

## 2. What was implemented

| Milestone | Decisions | Where | Module / record |
|---|---|---|---|
| E05-M2 enchantment | D01 to D03 (CF-222 to CF-224), clarification 16 | [Rituals and Enchantment, Part 2](../../../Rules%20and%20Mechanics/Rituals%20and%20Enchantment.md#part-2-enchantment-e05-m2) (sections 12 to 22) | E05-RITUAL; MI-042; CAN-072 |
| E08-M2 methods and forms | D01 to D03 (CF-225 to CF-227), clarification 17 | [Summoning and Transformation, Part 2](../../../Rules%20and%20Mechanics/Summoning%20and%20Transformation.md#part-2-methods-and-forms-e08-m2) (sections 12 to 21); template FORM-RECORD | E08-ENTITY; MI-045; CAN-073 |
| E11-M1 mounts, familiars, companions | D01 to D03 (CF-228 to CF-230), clarification 18 | [Mounts and Companions](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md); template COMPANION | E11-MOUNT; MI-050; CAN-074 |
| E12-Mb environment profiles | D01 to D03 (CF-231 to CF-233), clarification 19 | [Environment Profiles](../../../Rules%20and%20Mechanics/Environment%20Profiles.md); template ENVIRONMENT-PROFILE | E12-ENV; MI-051; CAN-075 |
| E14-M2 robots and AI, scenes, fields, device checks | D01 to D04 (CF-234 to CF-237), clarification 20 | [Technology, Part 2](../../../Rules%20and%20Mechanics/Technology.md#part-2-robots-and-ai-virtual-scenes-protective-fields-and-device-assisted-checks-e14-m2) (sections 10 to 19); template SCENE-CONTRACT | E14-TECH; MI-048; CAN-076 |
| E15-M1 augmentation | D01 to D03 (CF-238 to CF-240), clarification 21 | [Cybernetics and Augmentation](../../../Rules%20and%20Mechanics/Augmentation.md); template AUGMENTATION | E15-AUG; MI-052; CAN-077 |
| E18-M1 adventure and location design | D01 to D03 (CF-241 to CF-243), clarification 22 | [Campaign Management, E18-M1](../../../Game%20Master/Campaign%20Management.md#e18-m1--adventure-and-location-design-first-version); template LOCATION | E18-LOC; MI-053; CAN-078 |

Integration: four new Optional Rules module rows (E12-ENV, E15-AUG, E18-LOC, and E11-MOUNT replacing the undeveloped placeholder) and three extended rows (E05-RITUAL, E08-ENTITY, E14-TECH); MI-050 to MI-053 in both Mechanical Index tables; Template Inventory 28 to 34 templates; additive pointers in Inventory Rules section 10 (answered only on acceptance), Travel and Environment (F19A, F19C) and the READMEs; records CF-220 to CF-243, CH-0060, CH-0061, DL-0072, DL-0073, CM-0048, CM-0049, CAN-072 to CAN-078; Development Register and Roadmap. Replaced passages are archived verbatim with SHA-256 in [E04 to E18 Wave 5 Corrections](../../../Archive/Superseded%20Material/E04-E18%20Wave%205%20Corrections.md) (provenance `72f1857`).

## 3. Required integrations

- **E05-M2 with E09-M2.** Enchantment section 18: a cursed item is an E03 ability record with the item as source; any lasting burden on a character is the affliction record of Alchemy, Curses and Corruption section 8, with removal conditions; destroying or transferring the enchantment is not removal of a curse already laid unless the record says so; no forced player choices; one cause charged once.
- **E08-M2 with E07-M1.** Summoning and Transformation section 14: binding, controlling or transforming a player character uses the psychic consent safeguards (player agreement, review date, no forced play, never deciding actions or beliefs, lasting burdens as affliction records); section 13.3 forbids binding a player character without the Psychology consent route.
- Shared command limit applied to mounts (E11), robots and AIs (E14-M2) and methods (E08-M2); identity after copying (E08-M1-D02) applied to AI copies (E14-M2) and mind transfer (E15-M1); resource continuity (no duplication, no replenishment on transfer, entry, exit, installation or removal) applied in every Part; the one reaction and cap of 3 applied to fields (E14-M2) and augmentation (E15-M1); one governing resolution procedure per activation applied to stored abilities and device use.

## 4. Not developed (kept out on purpose)

E12-Ma (mounted, aerial, naval and vehicle combat, falling), E12-Mc, E16-M2, E13-M1, E17-M2 and E18-M2. Each file lists the relevant one as an open item. No Wave 6 content exists.

## 5. Judgments for Atlas

1. **Identifiers.** New module ids E12-ENV, E15-AUG and E18-LOC; E11-MOUNT kept as the id of the previously undeveloped row; MI-050 to MI-053; CAN-072 to CAN-078; no new CF number beyond the recorded approval.
2. **File shape.** E05-M2, E08-M2 and E14-M2 are added as Part 2 of the existing Wave 4 files rather than new files, so the status paragraph of each file now covers both parts. E11-M1, E12-Mb and E15-M1 are new files; E18-M1 is a new section in Campaign Management after F26 and GM-18.
3. **Enchantment host-damage statement.** Clarification 16 is implemented as a mandatory statement of what happens when the host becomes Degraded, becomes Unusable or is destroyed, with silence making the record incomplete and unavailable (the same pattern as class grants and removal conditions).
4. **Autonomy test (E14-M2).** Clarification 20's distinction is implemented as "does it decide for itself what to do from motives the GM runs, or is it directed as a being"; automation alone stays an item record.
5. **Prevention of exposure versus harm protection (E12-Mb, E14-M2).** Clarification 19 is applied so that isolation, sealed barriers and breathing support are not counted against the cap of 3, and a field that does both states each effect and counts only the harm protection. This is a distinct statement in two files, kept consistent.
6. **Form limits (E08-M2).** A form may not push a player character past the player-character limit; a form that borrows a creature record's values is capped for a player character unless the profile writes an approved exception.
7. **Worked example in three genres (E18-M1).** One location is written in fantasy, modern and science fiction as procedure demonstrations only; none is canon or an approved location.
8. **Six new templates**, each carrying only fields the approved rules name.

## 6. Self-verification (implementation, not independent)

See section 7 for the commit. Scripted checks (Wave 5 script) cover: file and section presence; module rows (12 cells, Off); MI rows in both tables; template counts and links; CF-220 to CF-243 and all 22 decision ids cited; clarifications 16 to 22; key rules per milestone; the E09-M2 and E07-M1 integrations; numeral review of the new text (only existing numbers cited); archive originals verbatim in `72f1857` with matching SHA-256; accepted rule files unchanged apart from additive pointers and status wording; registers; no Wave 6 files. The Wave 4 script continues to pass on the same tree except the status-wording assertions that Wave 4 acceptance changed. Relative-link check: zero broken links.

## 7. Read-back

Content commit `7ff7c6a23a3c7f5717081aaf9e682282c1bc5e8b` on main (pushed). Fresh clone of main at that revision: Wave 5 script 188 of 188 pass; relative-link check zero broken. The Wave 2 and 3 and Wave 4 scripts still pass except assertions that state the earlier waves' pre-acceptance or pre-Wave 5 condition (template count, Wave 5 not started, status wording, section-number numerals), which the Wave 5 script supersedes. This read-back is self-verification, not independent verification.

## Owner acceptance (CF-290, 2026-12-25 01:25Z)

After Atlas's independent substantive and targeted integration verification (all eleven targeted findings of the two remediation cycles verified as resolved), the owner formally accepted Wave 5 (all seven milestones) at baseline `e0c5ca6`. The sections above remain **implementation-agent self-verification**; Atlas's independent verification and the owner's acceptance are separate events recorded here and in the registers. **Human playtesting, calibration, paper-play usability and final publication or release acceptance are not complete.**
