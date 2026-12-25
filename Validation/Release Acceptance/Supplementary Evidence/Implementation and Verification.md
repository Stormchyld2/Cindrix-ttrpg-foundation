# Supplementary Track SUP-1, SUP-2a, SUP-3 and SUP-4a: Implementation and Self-Verification

Prepared 2026-12-25. **Self-verification only. This is not independent verification, human playtesting, calibration or owner acceptance. Nothing here is accepted.** Authority: CF-270 to CF-285 and CF-289 (owner messages 2026-12-25 00:27Z and 00:31Z). Registers: CH-0064, DL-0076, CM-0052.

## 1. What was implemented

| Group | Owning files | Decisions | Module rows |
|---|---|---|---|
| SUP-1 | [Institutions and Membership](../../../Rules%20and%20Mechanics/Institutions%20and%20Membership.md) (membership record first, then offices, disputes, status and identity, family and inheritance, education, treaties, sanctions, connections); [Religion and Belief](../../../Rules%20and%20Mechanics/Religion%20and%20Belief.md) (layers 1 and 2) | SUP1-D01 to D07, clarifications 34, 35 | SUP1-INST, SUP1-RELIG |
| SUP-2a | [Information and World Activity](../../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md) | SUP2a-D01 to D04, clarifications 36, 37 | SUP2A-WORLD |
| SUP-3 | [Commercial Enterprises](../../../Rules%20and%20Mechanics/Commercial%20Enterprises.md) | SUP3-D01, clarification 36 | SUP3-ENTERPRISE |
| SUP-4a | [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) (recreation and competition, reserve characters, emergency exertion) | SUP4a-D01, D03, RD-008-D01 Option A with clarification 40, clarification 38 | SUP4A-RECREATION, SUP4A-RESERVE, SUP4A-EXERTION |

Also: seven templates (MEMBERSHIP-RECORD, DISPUTE-RECORD, CONNECTION-RECORD, CHANNEL-RECORD, NETWORK-RECORD, ENTERPRISE-RECORD, CONTEST-RECORD; 41 templates in all), MI-054 to MI-058, CAN-079 to CAN-083, CF-289 (RD-008 decision, clarification 40, recovery findings, rejected alternatives), a pointer in Abilities and Talents and in Injuries and Recovery, the E11-COMPANION to E11-MOUNT correction, archive file [Supplementary Track SUP-1 to SUP-4a Corrections](../../../Archive/Superseded%20Material/Supplementary%20Track%20SUP-1%20to%20SUP-4a%20Corrections.md) (7 entries, SHA-256).

**Not implemented (gated):** SUP-2b, SUP-4b, SUP-5, Wave 6, Waves 7 to 10.

## 2. E11-COMPANION versus E11-MOUNT

The authoritative module id in the Optional Rules table is **E11-MOUNT**. The only wrong reference was one sentence in Mounts and Companions section 2 (E11-COMPANION); it was corrected (commit `16b7e77`) and the original archived. No other active file uses E11-COMPANION.

## 3. RD-031 areas covered and acceptance conditions (desk check)

| Area or item | Where | Notes |
|---|---|---|
| 1 Law and justice | Institutions section 5 | Dispute record; F16A stages and clocks reused; no new threshold |
| 2 Culture and custom | Institutions section 6 | Descriptive records; culture never derived from species |
| 3 Family, guardianship, inheritance | Institutions section 7 | Heir is not successor character |
| 4 Organizations, membership | Institutions sections 3 and 4 | Membership record first; offices |
| 5 Education | Institutions section 8.1 | Credit counted once with F10 |
| 6 Diplomacy and treaties | Institutions section 8.2 | |
| 9 Reputation and identity | Institutions section 6 | F16B owns recognition; alias record added |
| 20 Sanctions | Institutions section 8.3 | Enforcement distinct from claim |
| FEX-34, RD-023 connections | Institutions section 9 | |
| FEX-41 layers 1 and 2 | Religion and Belief | Layer 3 stays E06-M1 |
| 8 Information networks | Information section 3 | Technology parts: SUP-2b (gated) |
| 11 Disasters | Information section 4 | |
| 12 Research | Information section 6 | Technology and equipment parts: SUP-2b (gated) |
| 19 Infrastructure | Information section 5 | Technology and equipment parts: SUP-2b (gated) |
| 18 Enterprises | Commercial Enterprises | |
| 10 Recreation | Personal Life section 3 | |
| FEX-33 reserve characters | Personal Life section 4 | |
| RD-008 emergency exertion | Personal Life section 5 | |

The seven conditions are each addressed in the closing acceptance section of every file: (a) complete route when selected (fields, procedure, exceptions, worked examples, templates); (b) disabled means no burden (each file section 2, module rows state the fallback); (c) one profile and several, with nonmagical, fantasy and technological contrasts in the worked examples; (d) one authoritative state per fact (pointers, once-only statements); (e) references resolve (section 5 below); (f) desk checks recorded here apart from independent verification and playtesting; (g) printable text records, no software, no grid.

## 4. Emergency exertion requirements (owner list of eight)

1 and 2: CF-289 records decision, clarification 40, recovery findings; SUP4a-D02 resolved in Development Register, Roadmap, package banner. 3: Personal Life section 5 with module row SUP4A-EXERTION. 4: section 2 and the Injuries and Recovery pointer preserve the ordinary restriction when off. 5: worked example in section 5.6 (burning building). 6: section 5.4 (stays at zero; fresh necessity each time; replenishes nothing). 7: section 5.5 (costs, resolution, modifiers, incapacitation, feasibility, continuity unchanged). 8: original RD-008 left unchanged in the research file; alternatives preserved in CF-289 and section 5.7. No number, pool, tracker or exception introduced.

## 5. Scripted checks (agent desk checks, not verification)

`verify_sup.py`: 194 checks passed, 0 failed at the content commit (file content, banners, required rules, ten restrictions, module rows with 12 cells, MI, CAN, CF-289 content, record ids, template counts, gated items absent, archive SHA-256, original RD-008 preserved). Numeral scan reviewed by hand: remaining numerals are cited existing rules, section numbers, UPT sizes 4, 6, 8 and 12, and illustrative example values stated as GM game values. Link check over the new and edited files: 0 broken. **Pre-existing link defects found, not introduced here and left untouched:** Wave 5, 6 and 7 to 10 decision packages link to nonexistent `../Wave-N/` paths, and Optional Rules has one anchor `#invariants-and-approval-boundaries-1`; offered for Atlas to rule on.

## 6. Judgments flagged for Atlas

J1. Religion is a separate file with its own row (SUP1-D07 asked for its own module row).
J2. Seven module rows (one per switchable module); the SUP-4a modules are three independent rows.
J3. Only seven templates were made; status, family, treaty, sanction, education, religious, disaster-chain, research and reserve records are field tables inside the rule files rather than templates.
J4. Area 9 needed no new procedure because F16B already owns recognition; only the alias record was added.
J5. Worked examples use illustrative values (a few days, forty households); they are stated as game values the GM sets.
J6. Example uses an "Athletics" check; "strenuous" is left to existing rules and to the GM's statement before the player commits.
J7. Emergency exertion text follows the owner's wording; consequences are stated in words from existing rules only.
J8. Templates inventory counts changed (41; 25 newly completed). Roadmap coverage table not edited.

## 7. Outstanding

Independent verification (Atlas), owner acceptance, calibration, human playtesting (specifically repeated emergency use, proportional consequences, player consent and potential exploitation). SUP-4b begins after SUP-4a is verified and accepted. SUP-2b waits for SUP-2a and E16-M2 acceptance; SUP-5 for SUP-1 and Wave 5 acceptance.

## 8. Fresh-clone read-back

Content commit `d8589796f225f4d4fa273e2cb01db80c01413a77` pushed to main. A fresh clone of `Stormchyld2/Cindrix-ttrpg-foundation` had HEAD equal to that commit; `verify_sup.py` passed 194 of 194 and the link check over the new and edited files reported 0 broken links. This is self-verification by the implementing agent, not independent verification.

## 9. Targeted remediation of Atlas's findings (owner message 2026-12-25 00:40Z; CH-0065, DL-0077, CM-0053)

Atlas confirmed main at `081e832`, the E11-MOUNT correction and RD-008 (approved effect, restrictions and clarification 40 unchanged), and accepted judgments J1 to J7. Corrections applied (no mechanic, number or approval changed; originals archived in [Supplementary and Wave 5 Remediation Corrections](../../../Archive/Superseded%20Material/Supplementary%20and%20Wave%205%20Remediation%20Corrections.md)):

| Finding | Correction and location |
|---|---|
| SUP-V01 reserve character time | [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) section 4 rule 4 and rule 6 and the worked example: separate characters may act simultaneously in the same interval where the campaign permits; duplicate-time prohibition applies to the same character or resource only; no automatic advancement, income, resources or training; one record per character and one world clock preserved |
| SUP-V02 module independence | [Religion and Belief](../../../Rules%20and%20Mechanics/Religion%20and%20Belief.md) new section 1A and sections 4, 7 and 8; [Commercial Enterprises](../../../Rules%20and%20Mechanics/Commercial%20Enterprises.md) new section 2A and sections 1, 3, 5 and 7; [Institutions and Membership](../../../Rules%20and%20Mechanics/Institutions%20and%20Membership.md) sections 2 and 3 (and a wrong section pointer, 5 to 4, to Religion); ENTERPRISE-RECORD template; module rows SUP1-RELIG and SUP3-ENTERPRISE; MI-055. Fallbacks use F23, F16A, F22E, F10 and plain description; no extra record required, no other elective module activated |
| Broken links | The Wave 5, 6 and 7 to 10 decision packages pointed at nonexistent `../Wave-N/` directories; the intended destinations are the sibling files in `Development/` (verified to exist). Optional Rules row F26-COLL pointed at the unrelated anchor `#invariants-and-approval-boundaries-1`; the intended destination is [Campaign Management, Collapse Scenario Overlay Framework](../../../Game%20Master/Campaign%20Management.md#collapse-scenario-overlay-framework), the only section on collapse overlays (verified) |
| J8 roadmap reconciliation | Roadmap Phase 4 status line (41 templates) and a supplementary-track status line; Template Inventory rows for Religions, Factions and Significant characters and a supplementary-templates paragraph (24-type counts unchanged) |

Checks: `verify_fix.py` 59 of 59 and `verify_sup.py` 194 of 194 passed; link check over the corrected and related files, 0 broken. Independent verification and playtesting remain outstanding; Wave 5 and supplementary acceptance unchanged.

Read-back: content commit `5f25b3f88355d59386f9e5baa26bd15219e7e0e8`; a fresh clone matched it and passed `verify_fix.py` 59 of 59 and `verify_sup.py` 194 of 194 (self-verification). One unrelated pre-existing anchor defect was noticed and left untouched: Game Master/Game Master Rules.md links to `Injuries and Recovery.md#recovery-1`.

## 10. Independent verification of the targeted findings (owner directive 2026-12-25 00:48Z; CH-0066, DL-0078, CM-0054)

Atlas independently confirmed, at `f25dedd`, and the owner closed as verified and resolved: the E11-MOUNT identifier; SUP-V01 (reserve character time); SUP-V02 for Religion and Belief; SUP-V02 for Commercial Enterprises; the institutional module integration; and the substantive RD-008 emergency exertion implementation. **This closes those specific findings only. It is not formal acceptance of Wave 5 or of SUP-1, SUP-2a, SUP-3 or SUP-4a.** Atlas's independent verification of those milestones, of the corrected link destinations and of the roadmap and template inventory reconciliation is outstanding, and the sections above remain implementation-agent self-verification.

Documentation correction in the same commit: Game Master Rules (GM-03 parts line) linked to `Injuries and Recovery.md#recovery-1`, a duplicate-heading anchor. The intended destination is the GM-03 Recovery table (`## Recovery` under "GM-03 — Injury, Dying and Recovery Reference"). An explicit anchor `gm-03-recovery` was added before that heading and the link now targets it; the original line is archived. No mechanical content changed.

## 11. Consolidated corrections W5-V01 to W5-V03, SUP-V03 and SUP-V04 (owner directive 2026-12-25 01:11Z; CH-0067, DL-0079, CM-0055)

Baseline `7c56941`. **Implementation-agent self-verification only; not Atlas's independent verification; nothing is accepted.** No new mechanic, number, module or scope. Superseded passages: [Wave 5 and Supplementary Consolidated Corrections](../../../Archive/Superseded%20Material/Wave%205%20and%20Supplementary%20Consolidated%20Corrections.md) (10 entries, SHA-256).

| Finding | Correction | Location |
|---|---|---|
| W5-V01 | A device never waives an established prerequisite; ordinary untrained operation is allowed only where no prerequisite is established; untrained operation is not a skilled or restricted task; a genuine exception needs explicit owner approval; no new value, check, action or modifier | [Technology](../../../Rules%20and%20Mechanics/Technology.md) section 14 and scenario test 7 (section 17), example 9; [DEVICE](../../../Templates/DEVICE.md) new Operator prerequisite field |
| W5-V02 | E18.5 to E18.4 in the Rewards field and procedure step 6; no section renumbered; LOCATION template had no such reference | [Campaign Management](../../../Game%20Master/Campaign%20Management.md) E18.2 and E18.2.1 |
| W5-V03 | Classification alone creates no wage entitlement; animals need care, sapient companions may have agreements under existing follower, economic and obligation procedures; one entity record; expenditures once; no score, schedule, currency, allowance or command-limit exception | [Mounts and Companions](../../../Rules%20and%20Mechanics/Mounts%20and%20Companions.md) section 5 rule 6 |
| SUP-V03 | Regatta example now a declared multi-round elimination bracket, each pairing an R01 opposed check, each advancement round affecting elimination; judging, wager, obligations and single prize recording preserved | [Personal Life](../../../Rules%20and%20Mechanics/Personal%20Life.md) section 3 |
| SUP-V04 | Stage 3 and rule 4 rewritten; discovery, prototype, fictional testing, mechanical authorization, reliability, reproducibility and availability kept distinct; experimental prototypes documented as such; example split into A (within established mechanics enters play) and B (new capability stays mechanically unavailable until owner approval); clarification 37 and SUP-2b dependency kept | [Information and World Activity](../../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md) section 6 |

Scenario checks (`verify_fix3.py`) cover: ordinary untrained device operation permitted and competency prerequisite not bypassed; rewards resolve to E18.4; ordinary animal companion needs care without wages; sapient companion with an agreement keeps its obligations on one entity record; multi-round contest consistent with declared rounds; invention within established mechanics enters ordinary play; tested prototype with an unapproved new capability stays mechanically unavailable. Items not reopened (E11-MOUNT, SUP-V01, SUP-V02, RD-008, links, GM-03 anchor, roadmap dependencies) are asserted unchanged. Results are in the read-back note below.

Read-back: content commit `58c1b11d5f822006c12039d31f0f857053c0b7aa`; a fresh clone matched it. Results (self-verification): `verify_fix3.py` 47 of 47, `verify_fix.py` 60 of 60, `verify_sup.py` 194 of 194, link check over Development, Rules and Mechanics, Templates, Game Master and the evidence file: 0 broken. No unresolved discrepancy.

## Owner acceptance (CF-290, 2026-12-25 01:25Z)

After Atlas's independent substantive and targeted integration verification (all eleven targeted findings of the two remediation cycles verified as resolved), the owner formally accepted SUP-1, SUP-2a, SUP-3 and SUP-4a at baseline `e0c5ca6`. The sections above remain **implementation-agent self-verification**; Atlas's independent verification and the owner's acceptance are separate events recorded here and in the registers. **Human playtesting, calibration, paper-play usability and final publication or release acceptance are not complete.**
