# U21 Implementation and Verification

> **U21 was formally accepted by the owner and closed on 2026-12-24 (CF-103), after Atlas's independent verification at `b2c1fa5`.** See [Final Independent Verification and Formal Owner Acceptance](Formal%20Owner%20Acceptance.md). Statements below that verification or acceptance is pending describe the position before that.

> **Later the same day:** the joining conflict described in sections 2, 3, 5 and 13 was resolved by the owner (CF-097, CF-098), and the thirteen judgments and the shortage conversion were accepted (CF-099, CF-100). See [Combat Timing Correction](Combat%20Timing%20Correction.md). Atlas has since completed independent verification at `3c76dd4` (CF-102); see [Final Reconciliation and Independent Verification](Final%20Reconciliation%20and%20Independent%20Verification.md). The text below records the position before that.

## 1. Status

U21 is **implemented and self-verified, awaiting Atlas's independent verification and formal owner acceptance. It is not closed.** All checks here were made by the implementing agent. None is independent verification, calibration or human playtesting.

| Item | Value |
|---|---|
| Owner directive | 2026-12-24 16:52Z; all seventeen decisions, alternative A, with Atlas's refinements |
| Reviewed baseline | `65730d2f9a3f14afee24973a51f93d49657cec2d` |
| Starting revision | `e564e3233ba5a351c26b05fc30c2563cb3ad5d4c`. One owner commit after the baseline (research topic titles, one research file), preserved |
| Base of the implementation commit | `37358a5aa2308289a74601acf708fcf2b1d30938`. The owner added fourteen more research and roadmap commits while this work was in progress (RD-008 to RD-030, FEX-41). They touch no rules file and are preserved |
| Records | CF-079 to CF-096, CH-0038, DL-0049, CM-0025 |

## 2. Decisions

| Decision | Record | Approved | Result |
|---|---|---|---|
| U21-D01 | CF-079 | A | Stale statuses corrected in Optional Rules and the owning files. Animal travel and mounted combat now have separate rows. Dice wording and editorial defects fixed |
| U21-D02 | CF-080 | A | Regional Map Exploration recorded as approved optional. No grids, tactical positioning or required maps |
| U21-D03 | CF-081 | A | F19C and F19C.1 are conditional core in all six presets. No campaign must include hazards |
| U21-D04 | CF-082 | A | F20A case procedure used when an illness is established. No routine illness roll. Epidemic clock elective |
| U21-D05 | CF-083 | A | Depletion and availability off by default, elected separately in any preset, never Custom. Stage plus tally is the only pool record; loaded rounds and reserve are separate |
| U21-D06 | CF-084 | A | The controlling principle is stated word for word, with a table of what does and does not make a campaign Custom |
| U21-D07 | CF-085 | A | Custom uses the −30 cap unless the campaign records "no penalty cap". Raw −40 feasibility is unchanged |
| U21-D08 | CF-086 | A | Four approved differences named, and default-on detail separated from detail only offered |
| U21-D09 | CF-087 | A | No tone, preset or lethality setting switches on anomalies, the circumstance die or any other module |
| U21-D10 | CF-088 | A | Help, basic Take cover, Use item, Operate or interact and Joining approved. Aim, dedicated Hide, special surprise, Hunker down, Delay and Ready stay Proposed. **One joining case returned for review** (section 5) |
| U21-D11 | CF-089 | A | F18C split. Nothing Proposed was ratified |
| U21-D12 | CF-090 | A | Whole-day to fractional conversion written beside B05 |
| U21-D13 | CF-091 | A | One module configuration table, 71 rows; three older lists archived |
| U21-D14 | CF-092 | A | Source-game budgets, funds, market, service and handbook wording archived and neutralized. The human-only sentence is gone; no species rule was added |
| U21-D15 | CF-093 | A | Whole anomaly block and specific rulings relocated; universal F25 rules kept |
| U21-D16 | CF-094 | A | The Bell That Rings Alone added as a complete, noncanonical dossier |
| U21-D17 | CF-095 | A | One configuration record in any of three places. GM-14 only confirms. GM-18 unchanged |
| Implementation | CF-096 | — | Complete implementation, documentation and commits to main authorized |

## 3. Findings

All 34 are accounted for: 27 substantive (F01 to F27) and 7 editorial (F28 to F34).

| Finding | Subject | Disposition | Decision |
|---|---|---|---|
| U21-F01 | Stale Proposed labels on approved subjects | Resolved: all statuses in one table; stale lines corrected in the owning files, two of them found during implementation (Disease; Travel and Environment, F19) | D01 |
| U21-F02 | Regional Map Exploration conflict | Resolved: approved optional | D02 |
| U21-F03 | "Only required dice" | Resolved in Campaign Profiles and Resolution (two places) | D01 |
| U21-F04 | Financing described without its lender condition | Resolved. Every financing number stays Proposed | D01 |
| U21-F05 | Status stated in up to four places | Resolved: one table | D13 |
| U21-F06 | Modules missing from the closure table | Resolved: every module named by the finding has a row | D13 |
| U21-F07 | When is a campaign Custom | Resolved | D06 |
| U21-F08 | "Presets never change arithmetic" | Resolved in Optional Rules, Psychology and Human Playtest | D08 |
| U21-F09 | Custom without a cap rule | Resolved in Combat, Resolution, Psychology and Optional Rules | D07 |
| U21-F10 | Place of F19C in the presets | Resolved: conditional core | D03 |
| U21-F11 | Everyday actions unapproved | Resolved for the approved actions; one joining case returned to Atlas and the owner | D10 |
| U21-F12 | No conversion to the fractional method | Resolved; Quick Start, Casual and Custom methods also stated | D12 |
| U21-F13 | Depletion and availability missing from matrices | Resolved | D05 |
| U21-F14 | Illness procedure: normal or opt-in | Resolved: conditional core; epidemic clock elective | D04 |
| U21-F15 | Harrowing switched anomalies on | Resolved; the R04 scheduling is gone too | D09 |
| U21-F16 | Complexity dial listed three presets | Resolved: all six | D01 |
| U21-F17 | F18C without a preset row | Resolved: two rows, approved and Proposed | D11 |
| U21-F18 | Four places for the same record | Resolved | D17 |
| U21-F19 | "A horse" and mounted combat | Resolved; mounted combat is Undeveloped (E12) | D01 |
| U21-F20 | Casual wealth read as Means | Resolved in Optional Rules and Economics and Trade | D06 |
| U21-F21 | Three descriptions of provisional actions | Resolved: Proposed and not used, everywhere. Combat and the glossary also stated the surprise procedure as if in force; corrected | D10 |
| U21-F22 | EQ-052 shown unresolved | Resolved: settled by OD-27 | D01 |
| U21-F23 | Twelve anomalies in active rules | Resolved | D15 |
| U21-F24 | Rulings on named anomalies in player-visible text | Resolved: principles stay, named rulings archived | D15 |
| U21-F25 | No complete neutral dossier | Resolved | D16 |
| U21-F26 | Human-only sentence in Resolve | Resolved | D14 |
| U21-F27 | Source-game values as defaults | Resolved | D14 |
| U21-F28 | F19C heading marked (P) | Resolved; old anchor kept | D01 |
| U21-F29 | Team Resolve wording | Resolved: wording only | D01 |
| U21-F30 | Repeated words in the homebrew line | Resolved | D01 |
| U21-F31 | Two descriptions of the matrices | Resolved | D01, D13 |
| U21-F32 | Preset tables repeated in subject files | Resolved for the true duplicate (Survival). The other subject tables agree and describe only their own subject, so they stay | D13 |
| U21-F33 | Register rows for Optional Rules | Resolved in the register commit | D01 |
| U21-F34 | Succession called proposed | Resolved in Campaign Management and Advancement and Training | D01 |

## 4. Archived passages

133 original passages (368 lines) are archived whole. Each entry gives the file, lines, approval status, controlling decision, reason and SHA-256.

| Archive | Contents | Entries |
|---|---|---:|
| [U21 Optional Rules and Complexity Presets](../../../Archive/Superseded%20Material/U21%20Optional%20Rules%20and%20Complexity%20Presets.md), Part A | Superseded, stale or reclassified wording | 114 |
| Same file, Part B | Duplicated material | 3 |
| [Configuration Wording](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Optional%20Rules%20Setting%20Content/Configuration%20Wording.md) | Source-game configuration | 12 |
| [Anomaly Catalogue](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Optional%20Rules%20Setting%20Content/Anomaly%20Catalogue.md) | Whole GM-only block and three passages of specific rulings | 4 |

| Source file | Passages | Lines |
|---|---:|---:|
| Characters/Character Sheets.md | 1 | 1 |
| Game Master/Campaign Management.md | 5 | 13 |
| Game Master/Game Master Rules.md | 2 | 2 |
| Game Master/Human Playtest.md | 2 | 2 |
| Rules and Mechanics/Advancement and Training.md | 1 | 1 |
| Rules and Mechanics/Campaign Profiles.md | 1 | 1 |
| Rules and Mechanics/Combat.md | 6 | 6 |
| Rules and Mechanics/Disease.md | 1 | 1 |
| Rules and Mechanics/Economics and Trade.md | 2 | 2 |
| Rules and Mechanics/Game Foundations.md | 6 | 7 |
| Rules and Mechanics/Optional Rules.md | 66 | 263 |
| Rules and Mechanics/Psychology.md | 4 | 4 |
| Rules and Mechanics/README.md | 1 | 1 |
| Rules and Mechanics/Resolution.md | 4 | 4 |
| Rules and Mechanics/Survival.md | 3 | 11 |
| Rules and Mechanics/Time and Actions.md | 23 | 44 |
| Rules and Mechanics/Travel and Environment.md | 5 | 5 |

**Comparison.** Each archived original was read back from the written archive and compared with the file at the starting revision: 133 of 133 match exactly and every SHA-256 recomputes. Every active line that was changed or removed is covered by an entry.

## 5. The D10 actions and joining

### Original operative wording (starting revision, [Time and Actions](../../../Rules%20and%20Mechanics/Time%20and%20Actions.md))

**Help** (line 398)

> Spend a **main action** to materially assist one ally who is within reach of the task (engaged range for physical help, otherwise whatever the fiction allows). The ally's **next check before the helper's next turn** gets **+5**. This is the R02 helper bonus: up to two helpers may contribute and the total from all helpers never exceeds +10. The helper shares any consequences R02 gives to helpers. Help cannot be used where space, knowledge or circumstances prevent contribution (R02). It cannot raise a reaction that the ally has already declared.

**Take cover and Hunker down** (line 404)

> Spend **movement** to reach a position that grants partial or substantial cover (F12: −10 or −20 to attacks against the character). If the character is already beside the cover, getting behind it is incidental. **Hunker down** is a **main action**: the character makes no attacks and ranged attacks against them treat partial cover as substantial (−20). Hunker down never gives more than −20 and cannot be combined with a second cover modifier. Cover that does not actually block a line of fire gives nothing.

**Use item** (line 407)

> The equipment entry or the GM states the cost. By default: an item already in hand is **free to use** if the use is incidental, **movement** to draw or switch an item that is ready (a holstered weapon, a belt tool, the next magazine), and **main action** to retrieve an item from a pack or to use anything complex. An action that needs a skill (applying a bandage, bypassing a lock) uses the check named by the system that owns it. Using an item does not create an extra action: it spends the action it costs.

**Operate or interact** (line 410)

> Opening an unlocked door, working a switch or lever, hauling oneself over a low obstacle, handing an item to an ally and similar tasks cost **movement** if brief and **main action** if they need strength, care or two steps. A locked, jammed or secured barrier is not interaction: use physical security (F15A) or the athletics and breaching rules there.

**Joining and leaving** (line 333)

> *Provisional.* A participant who joins an encounter already in progress (arrives, becomes aware, is drawn in) **rolls initiative when they join**: D20 + IM. If their score places them later in the current round than the participant whose turn it is, they act in that place this round with a full action budget; otherwise they first act in the next round. Joiners are not surprised (surprise is round 1 only), but an unaware participant has no reaction until aware, as before. A participant who leaves or is removed is dropped from the order; a participant unable to act skips their turn. If a participant returns, they keep their original score if they never left the encounter, otherwise they roll again as a joiner.

### Assessment against the owner's safeguards

| Procedure | Cost as written | Assessment |
|---|---|---|
| Help | Main action | Compatible. +5 inside R02, at most +10 in total; no second assistance bonus |
| Basic Take cover | Movement; incidental if already beside the cover | Compatible. The cover must actually block the line. Hunker down separates cleanly and stays Proposed |
| Use item | Free, movement or main; an entry's own cost governs | Compatible. Reload costs in F12A govern. No preparation step or prerequisite is waived |
| Operate or interact | Movement if brief, main if demanding | Compatible. Locked, jammed or secured barriers are excluded |
| Joining, first arrival | None; roll initiative on joining | Compatible. The joiner acts this round only in a place still to come, otherwise next round. No free, duplicate or retrospective action |
| Returning in the same round after leaving | "Roll again as a joiner", with "a full action budget" | **Conflict, returned for review** |

**The conflict.** Someone acts on 15, leaves, returns during the same round and rolls 6. Read literally, the joining text gives a second full turn. F11 section 4 allows one main action, one movement allowance and one reaction in a round. The original text is preserved. Section 4 controls until the owner decides, so nobody takes a second turn. No replacement timing was written.

**Owner research recorded meanwhile.** RD-011 (R42, action timing) keeps the F11 budgets as the universal default and leaves Ready and Delay provisional. That agrees with D10 and with section 4 controlling here. It is not implemented by U21.

**Two smaller silences,** noted and not filled: whether a new joiner has a reaction before their first turn, and how "becomes aware" applies to someone already in the order, who under the text keeps their score.

**What stays Proposed.** Aim, the dedicated Hide action, the special surprise procedure, Hunker down, Delay and Ready keep their full text and numbers, and no preset uses them. Hiding and ambush use ordinary opposed Stealth and awareness, which were already approved.

## 6. The D12 conversion

Rule: [Survival, beside B05](../../../Rules%20and%20Mechanics/Survival.md#b05-reverse). **B = max(0, D − 0.25 × R)**, food and water apart.

| Case | Result |
|---|---|
| D 2, R 0 | 2.00; eight full days under either method |
| D 2, R 3 | 1.25; five full days under either method |
| D 0 | 0 |
| Food D 5, R 0; water D 3, R 2 | 5.00 and 2.50, converted apart |
| A fourth full day falls due on the day of the change | Whole-day review first: D drops by 1 and R becomes 0, then convert. The day is credited once |
| Streak broken by a missed or half-supplied day | R 0; nothing credited |
| Change agreed partway through a day | The shortage method waits for that day's whole-day review |
| Change back before the balances clear | B05 keeps the fractional method running; returning cancels the pending change with no second conversion |
| Shortage stamina already lost | Unchanged, protected until both balances are zero |
| Streak never recorded | Stays unknown until the GM establishes it |

**All cases:** for every D from 0 to 12 and every R from 0 to 3, the remaining fully supplied days are the same before and after conversion.

**One effect to know about.** The ongoing penalty is read from the new balance. Water at D 2 and R 3 was Deprived (2 or more, −10); at 1.25 it is not. This follows from the approved formula and the approved thresholds. It is written into the rule with that example.

## 7. Anomalies

- The whole GM-only block (lines 781 to 842) is in the archive byte for byte: SHA-256 `0829dc2f1ab8eb41255c711d254e47a1236e2b606e4114fdfd39e0a491f9f6a9`.
- Twelve of twelve entries match the starting revision and the U20 archive, and each has its own checksum.
- The rulings on A-02, A-04, A-05, A-06 and A-10 are kept: general principles in active F25, named rulings in the archive.
- No named entry remains in an active file. All nine old headings keep working anchors, and both glossary links and the Game Master Rules pointer were repaired.

## 8. Resource Depletion and Availability

- The rules file gained one pointer line. Nothing was removed or changed.
- The [reference tables](../../../Rules%20and%20Mechanics/Resource%20Availability%20Reference%20Tables.md), 320 values, are identical to the starting revision.

## 9. Desk checks

The 31 baseline examples and 21 targeted checks. At the baseline, examples 6 and 18 were gaps in the rules, 28 was a conflict between two texts, and 30 was a duplicated record, not a mechanical failure. All four now pass.

| # | Check | Result |
|---|---|---|
| 1 | Quick Start target 30 | Pass |
| 2 | Casual target 30 | Pass |
| 3 | raw -60 infeasible in all six | Pass |
| 4 | Advanced target 20 | Pass |
| 5 | Simulation target 20 | Pass |
| 6 | Custom 30, or 20 when no cap is recorded (was F09) | Pass |
| 7 | Resolve plus lingering injuries is Custom | Pass |
| 8 | every module has a stated off result | Pass |
| 9 | only the two resource modules need extra dice | Pass |
| 10 | depletion alone [(3, 8), (2, 8), (1, 6)] | Pass |
| 11 | availability alone: 40 at 30% = 12 | Pass |
| 12 | both: merchant 12-10=2, one step up D6 to D8, no unit in both places | Pass |
| 13 | neither: F17 exact counts and ordinary restock | Pass |
| 14 | return on day 4 keeps the column; after 12 days one refresh | Pass |
| 15 | continuing trip: no refresh (rule text unchanged) | Pass |
| 16 | stock 40-15=25, kept at 25%, up to 60 at 75% | Pass |
| 17 | B05: water 2.0 clears in 8 days | Pass |
| 18 | reverse conversion written: 2,R0=2.0; 2,R3=1.25 (was F12) | Pass |
| 19 | half water four days: 0 and no loss, or 2.0 and 12 stamina | Pass |
| 20 | Resolve off: fail at 55, push allowed | Pass |
| 21 | Resolve on: 60, 99; 2,5,10 | Pass |
| 22 | lethality: 70, 60, 60 or 65 | Pass |
| 23 | lingering injury -10 to -5 | Pass |
| 24 | illness procedure core, epidemic clock elective | Pass |
| 25 | hazard harm 3; F19C core | Pass |
| 26 | transition reversible if stated | Pass |
| 27 | condition not met: nothing happens | Pass |
| 28 | Harrowing without anomalies is valid (was F15) | Pass |
| 29 | Bell example uses F15, F14 and one -10 | Pass |
| 30 | GM-14 confirms and does not ask again (was F18) | Pass |
| 31 | printed play complete | Pass |
| T1 | Custom capped 30, uncapped 20 | Pass |
| T2 | raw -50 infeasible either way | Pass |
| T3 | all 26 electives together never change a preset name | Pass |
| T4 | overrides need Custom below Advanced only | Pass |
| T5 | Custom-only selections | Pass |
| T6 | joiner: later place this round, else next; never two turns | Pass |
| T7 | Help 5, 10, 10 | Pass |
| T8 | cover must block | Pass |
| T9 | locked barrier still needs its own procedure | Pass |
| T10 | fallbacks give no Proposed benefit | Pass |
| T11 | food 5,R0 and water 3,R2 convert apart: 5 and 2.5 | Pass |
| T12 | D=2 after a day already removed: R=0, so nothing is credited twice | Pass |
| T13 | interrupted streak | Pass |
| T14 | partial day | Pass |
| T15 | to whole-day and back while pending: balance still 1.25 | Pass |
| T16 | stamina loss preserved | Pass |
| T17 | fractional to whole-day stays pending | Pass |
| T18 | Proposed and undeveloped are off everywhere | Pass |
| T19 | all four RDA combinations, any preset | Pass |
| T20 | no Session Zero needed | Pass |
| T21 | one record | Pass |

These combine worked arithmetic with a check that the governing text is present. They show that the written rules give one answer. They do not show how the rules play.

## 10. Changed numbers, links and anchors

- **Numbers.** Numbers in every changed active file were compared before and after. No approved, provisional or Proposed value changed. The only removals are the source game's starting funds (archived), "0–6" in two summary cells (World Simulation still owns it), "round 1" in two surprise summaries (the procedure itself is unchanged) and reference codes. Additions are decision codes, dates, section references, and existing values restated or worked in an example.
- **Links.** No new broken link or anchor in the active tree or the new archives. Two older ones in the IS-006 evidence predate this work and were already recorded as out of scope.
- **Anchors.** Every anchor in the changed files still resolves.

## 11. Implementation judgments

1. **One table.** All eleven fields the directive lists, plus a Kind column, are in one 71-row table instead of several.
2. **Session Zero wording.** Where an owning rule says a module is elected at Session Zero, a group without one makes the same agreement before play or at a campaign boundary.
3. **Persistent pressure conditions** are elective by agreement in any preset, since they never override a preset procedure.
4. **Ammunition loads** count as a preset-defined procedure, so choosing them below Advanced makes a campaign Custom, like encumbrance.
5. **Functional objectives and disuse review** are treated the same way below Advanced.
6. **Older fallbacks dropped.** Three old rows told the GM to invent numbers in place of F19A, F19C or F20A. Those procedures are now conditional core, so the rows are archived.
7. **Ordinary awareness is spelled out** beside the Proposed surprise text, using approved rules only.
8. **Combat and glossary surprise lines** were outside the original inventory. They stated the Proposed procedure as if in force, so they were corrected.
9. **Two more stale statuses** found and fixed: Disease (OD-31) and the F19 travel summary (F19C).
10. **Survival's second preset table** was removed as a true duplicate. Other subject tables stay.
11. **"Grounded thriller"** was made neutral, and Grounded tone now says which readings of an anomaly suit it if a group has chosen anomalies.
12. **The F18C fallback** for the Proposed purchase limits is actual stock and an agreed quote, from F18.
13. **Quick Start and Casual** use the Standard shortage method, as the F28.5 text already said; Survival and the character sheet now agree.

## 12. Left alone

- Every Proposed value, including the financing percentages, F20A biological figures, F21 multipliers and recipes, and F22A detailed operation.
- "Human characters only" in Character Creation F07B, which belongs to the species question (E01).
- Factions and Followers and Universal Progress Tracking, already consistent.
- Both Blackbox repositories, U18 to U20, E01 to E18, Phase 4, FEX-41, the recovered GM material and external research, including RD-008 to RD-030.

## 13. Outstanding

- The owner's decision on returning to a fight in the same round (section 5).
- Atlas's independent verification and formal owner acceptance.
- Human playtesting and calibration of every module, first the newly approved actions and joining, the conversion, uncapped penalties in Advanced, and how much writing Simulation needs.
- Paper-play usability of the 71-row table.

## 14. Limits

One agent wrote the changes, the scripts and this report, and could repeat its own mistakes in all three. The checks compare text and arithmetic; they do not judge whether a rule is clear or fun at the table.
