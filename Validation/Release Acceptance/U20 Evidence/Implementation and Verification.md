# U20 Implementation and Verification

> **U20 was formally accepted by the owner on 2026-12-24 (CF-077), after Atlas's targeted independent verification at `52edc67`.** See [Atlas's Independent Verification and Formal Owner Acceptance](Atlas%20Verification%20and%20Owner%20Acceptance.md). Statements below that acceptance or independent verification is pending describe the position before that.

GM Rules and Campaign Management. Date: 2026-12-24.

## 1. Status

| Kind | State |
|---|---|
| Owner-approved design | U20-D01 to U20-D08, as revised in the directive of 2026-12-24 16:13Z |
| Implemented | Yes, all within U20 scope |
| Self-verified | Yes, by the implementing agent; results below |
| Independently verified | No. For Atlas |
| Formally accepted by the owner | No |
| Human playtesting, numerical calibration, paper-play usability | Not done |

Reviewed baseline: `bd173241a06527a267a95777b5636e318c27afff`. Main had moved one owner commit to `18cde2d5a941dcd66f8eb54b733203bab377cd2b`, which adds the Comparative Research Register only. Two more owner commits to that same register arrived during the work (`6ecf126`, `9d97969`). All three are kept unchanged, and none of the research they classify is implemented here. All line numbers below are at that revision; every file edited here is the same in both.

"Desk example" below means the rule was followed on paper by the implementing agent. No table has played any of this.

## 2. Decisions

| Decision | Register | Result |
|---|---|---|
| D01 Working guidance | CF-068 | GM-02, GM-11, GM-12, GM-13, GM-14, GM-16, GM-17 and F26 now say "approved working GM guidance", with playtesting still required. GM-02 owns the questions, labels and warnings; GM-02A is the optional starting budget. No calculation changed |
| D02 One source | CF-069 | Copies of 11 rule blocks and the money rules replaced by named pointers. All old headings still resolve. Publication safeguard in [Publication Standards](../../../Governance/PUBLICATION-STANDARDS.md#one-source-complete-manuals) and the readiness template |
| D03 Authority statement | CF-070 | Adopted word for word in [Game Foundations](../../../Rules%20and%20Mechanics/Game%20Foundations.md#gamemaster-and-player-authority). Other files refer to it |
| D04 Reward basis | CF-071 | 2, 5, 20, 60 and 150% of the campaign's own modest month, per character. Descriptive sizes where there is no such cost. Goods at the local quote |
| D05 Manual content | CF-072 | Eight subjects required, as a minimum. Dice clarified. [Standards](../../../Governance/PUBLICATION-STANDARDS.md#required-gamemaster-manual-content) and [template](../../../Templates/PUBLICATION-READINESS-REPORT.md) updated |
| D06 Anomalies | CF-073 | The GM copy is archived whole. The twelve entries, with the rulings for A-02, A-04, A-05, A-06 and A-10, stay in Optional Rules, which is unchanged. Moving them, and any neutral example, waits for U21 |
| D07 Campaign settings | CF-074 | One optional block in GM-16. All six presets listed. GM-14 points to the block and does not copy it |
| D08 Recovery | CF-075 | Complete text of GM-02 and GM-15 recovered and compared (section 7). Nothing activated |

## 3. Findings

"Done" means corrected or reconciled inside U20 and self-verified.

| Finding | What was done | Verified by | Disposition |
|---|---|---|---|
| F01 Extended-task example | The copy that held it is replaced by a pointer to GM-01 and Universal Progress Tracking | Examples 1, 2 | Done |
| F02 Reward goods | Multipliers up to ×20 removed; local quote, or F18C once in a disrupted market | Example 3 | Done |
| F03 Shortage method | OW guidance uses the whole-day lookup; fractional counters kept while a switch to Standard is pending (B05) | Example 16 | Done |
| F04 F19C status | Headings and notes in Survival, Travel and Environment and the GM guidance show the 2026-12-15 approval | Term search | Done; Optional Rules rows **deferred to U21** |
| F05 GM-02 and GM-02A | Relationship stated once; checklist and index point to both | Examples 4, 5 | Done |
| F06 Crop yields | Points to U17-11 to U17-17; livestock biological figures still Proposed | Example 17 | Done |
| F07 Narrow stock rule | Copy removed from Campaign Management; Inventory Rules section 5 unchanged | File comparison | Done |
| F08 GM-13 | Universal procedure, record, templates, coverage check and table use restored, with a neutral example. Zero Day kit untouched | Example 13 | Done |
| F09 F03 statement | Adopted (D03) | Text comparison | Done |
| F10 Reward basis | Adopted (D04) | Examples 6, 7 | Done |
| F11 Pregenerated route | Offered only if the game supplies validated characters | Example 9 | Done |
| F12 Duplicates | Every copied line compared with its owner before removal (section 5) | Section 5 | Done |
| F13 Teaching sequence | Neutral outline; source adventure references archived | Term search | Done |
| F14 US money | Campaign's own currency, funds and month. Dollar examples that remain are labelled illustrative | Example 8 | Done; F18A tables **deferred** to the Economics follow-up |
| F15 Cindrix Financial | Copy archived; pointer to the owner; no percentage approved | File comparison | Done; ratification **deferred** |
| F16 Marketplace | Copy archived; owner unchanged | File comparison | Done; its status in Economics **deferred** |
| F17 Anomalies | GM copy archived; universal framework referenced | File comparison | Done; relocation and neutral example **deferred to U21** |
| F18 Overlay framework | Universal steps kept; source-game publication plans archived | Reading | Done |
| F19 Setting terms | Era names and assumed scarcity removed from GM procedures | Term search | Done |
| F20 Session records | GM-18's session close is the one minimum record. Other lists are optional prompts | Example 12 | Done |
| F21 GM-07 heading | Owner's heading now matches OD-29; old anchor kept | Link check | Done |
| F22 Illness and Resolve | Statuses match OD-31; still optional and unplaytested | Term search | Done |
| F23 Package notices | Brought up to date | Reading | Done |
| F24 Citations | Obsolete documents replaced by current rules; GM-15 note corrected | Link check | Done |
| F25 Software wording | Playtest steps can be done on paper from Optional Rules | Reading | Done |
| F26 Manual requirements | Eight subjects (D05) | Section 9 | Done |
| F27 Setup choices | Settings block, six presets, depletion and availability | Examples 8, 26, 27 | Done |

## 4. Archived passages

| Archive | Entries | Contents |
|---|---:|---|
| [Superseded and duplicated](../../../Archive/Superseded%20Material/U20%20GM%20Rules%20and%20Campaign%20Management.md), Part A | 76 | Superseded, stale or reclassified wording |
| Same file, Part B | 11 | Second copies of rules that remain active elsewhere |
| [Setting content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/U20%20-%20Setting%20Content.md) | 31 | Source-game names, dates, money, plots and publication plans |

118 entries hold 915 original lines. A script compared each entry with the pinned revision: all 118 texts and checksums match, and each recorded replacement is in the active file. A second check found every changed or removed content line of the edited rule, governance and template files in an entry. Two horizontal separator lines are not archived. The rows changed in registers and in the template inventory are not rule text; their history is in Git.

## 5. Comparison of removed copies

Every line of the copies in Game Master Rules (695 to 1315) and Campaign Management (489 to 684) was compared with its owning file. No unique approved rule was found only in a copy. The differences:

| Copy | Difference | Outcome |
|---|---|---|
| MC-06 | Owner's wording on slots is fuller | Owner stands |
| GM-03 | Owner has an extra OD-31 sentence | Owner stands |
| GM-01 | Copy had the retired extended-task example and progress line, and "all three eras" for dice | Obsolete text archived; the dice line in Resolution now matches D05 |
| GM-07 | Copy carried the OD-29 approval note that the owner's heading contradicted | Note moved into the owner's heading |
| GM-09 | Copy linked to the Disease Profiles | Link kept in the pointer |
| GM-10 and marketplace | Era labels | Archived |
| All | Link paths and "copied reference" headings | Old anchors kept |

## 6. GM-13 restoration

Source: the GM-13 section inside the recovered [Zero Day](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/83ab535bed0596561356a465d32ea745d43029d5/Adventures/Zero%20Day.md) file. The principles, handout record, three templates, coverage check and table guidance came across. The Zero Day kit (H-1 to H-7) stayed in the archive. Two wording changes: the first principle now asks for two routes to every *essential conclusion a handout supports*, which matches F15 (the source asked it of every handout), and the line about showing pages on a screen no longer implies software.

## 7. GM-02 and GM-15 recovery

Recovered read-only and stored with repository, revision, path, lines, classification, owner context and SHA-256 in [Source Recovery, Game Master](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Source%20Recovery/Game%20Master/README.md): two whole upstream files and two verbatim extracts of the later tabletop versions. All four match their sources.

| Recovered content | Active equivalent | Result |
|---|---|---|
| Six encounter questions, danger descriptions, warnings | [GM-02](../../../Game%20Master/Game%20Master%20Rules.md#gm-02--encounter-danger) | Already active, same content |
| Difficulty, degrees, opposed checks, help and retries | Resolution R01 to R06, GM-01 | Restated; nothing new |
| Actions, attacks, harm, armor, zones, dying, groups | Combat, Time and Actions F11, Injuries and Recovery | Restated; nothing new |
| Extended-task progress 4/3/2/1 and sizes 3/6/10 | Universal Progress Tracking | **Superseded** by CF-052; must not be used |
| Dangerous and Severe labels (upstream) | Serious and Grave | Superseded at source by OD-19 |

**No further adoption is needed for the active GM rules to be complete.** The following exist only in the recovered text. They are returned to the owner and Atlas for discussion and are not active:

1. A complete example of play. It uses the source game's setting and the old progress values, so it would need rewriting.
2. Rough durability prompts for opponents: 3 to 5, 6 to 10, and 11 or more HP.
3. A one-page combat round sequence, with a checklist for incapacitation and aftermath.
4. Copyable encounter, check and extended-task records. These overlap the parked Phase 4 toolkit (PL-001).
5. A "decide whether and what to roll" table with a worked retry.

## 8. Verification examples

Numbers 1 to 14 are the baseline report's examples. The rest are the directive's additional checks. "Script" results were computed from the committed text; "desk" results were worked through by reading the rules.

| # | Example | Actual result | Method |
|---|---|---|---|
| 1 | Size 6: standard, strong, failure, exceptional, standard, strong | 1+1+0+2+1+1 = 6, complete in six intervals | Script |
| 2 | Retired four-roll sequence (failure, standard, strong, exceptional) | 0+1+1+2 = 4 of 6, not complete | Script |
| 3 | Goods worth 100, Critical disrupted market | 100 × 2.00 = 200, not 500 or 2,000 | Script |
| 4 | Party at 50, 55, 60, 35 against 45 and 50 | A 7, B 4: Serious | Script |
| 5 | Same party against one at 50; four at 70; one that can drop someone in one hit | B 2 Manageable; B 12 Grave; B 2 Grave | Script |
| 6 | Modest month of 60 crowns | 1.2, 3, 12, 36, 90 crowns each, before final rounding | Script |
| 7 | Barter valley, no living cost | "Moderate" agreed as boots, a week of meals and use of a mule. No coin value set | Desk |
| 8 | Fantasy campaign fills in GM-16 and GM-14 | Silver crowns, 40 each, Reckoning of Tides calendar. No dollar, year 2026 or era name asked for | Desk |
| 9 | Game with no pregenerated characters | Guided and full creation are offered; play proceeds | Desk |
| 10 | Group skips Session Zero | GM-16 says a campaign may start without it, and GM-14 can be used alone | Desk |
| 11 | Calming a crowd by singing; no rule | Nearest procedure, a social check, chosen before the roll. Same ruling next time | Desk |
| 12 | Two travelers for 2 hours, two workers for 8, from 09:00 | Clock stops at 11:00, then runs to 17:00: 8 hours pass, not 10. One session record | Desk |
| 13 | Handout made from GM-13 alone | Toll ledger page, its GM record and a second route. No archive needed | Desk |
| 14 | Links, checksums, retired terms | Section 10 | Script |
| 15 | Goods in an ordinary market | Local quote; F18C factor not applied | Desk |
| 16 | Standard play, water missing for 3 whole days, food met | Severely deprived (threshold 3): −20; 15 stamina lost at 5 a day. Four fully supplied days in a row remove one counted day | Desk |
| 17 | One cultivated acre of grain, normal year | 547 net rations, the approved U17 reference. Livestock figures are marked Proposed | Desk |
| 18 | Carpenter hangs a door, right tools, no hurry | Routine. Done, no roll | Desk |
| 19 | Talking open a vault with nobody inside | Impossible. The GM says so, no roll | Desk |
| 20 | Crossing thin ice | GM names the soaking and the cold, then the check | Desk |
| 21 | The guide is lying | Players hear what characters could notice. The GM need not announce the lie | Desk |
| 22 | GM rolls unseen for a sentry, who hears the party | Result stands even though it spoils the plan | Desk |
| 23 | Injury penalty charged twice | Corrected openly; the roll succeeded | Desk |
| 24 | Same ruling needed a third time | One line under house rules on the campaign agreement. No ruling log | Desk |
| 25 | Calendar with its own template | GM-16 names it; details stay in the template | Desk |
| 26 | Depletion for lamp oil and arrows only | One line in the block, link to the module; the extra dice come with that module | Desk |
| 27 | No optional modules | Lines left blank; D100 and D20 are enough | Desk |

## 9. Publication requirements

All eight subjects are in Publication Standards and in the readiness template, numbered the same way. The U19 time rule line is unchanged. The safeguard is present in both files. The dice line in Resolution, the standards and the template agree: D100 and D20 always, others with an elected module.

## 10. Links, anchors and terms

- Repository links outside the older archives: 0 broken before the work and 0 after it.
- Every heading anchor that existed at the starting revision in the ten most-linked edited files still resolves, 463 anchors in all.
- Links from active GM files to the archive are provenance notes. No procedure needs one of them to be carried out.
- "Zero Day", "Dead Air", "Signal Lost", "Dead Zone", "three eras" and the integer-tick method no longer appear in the visible text of Game Master Rules or Campaign Management.
- Economics and Trade, Inventory Rules, Optional Rules and the parking lot are byte-identical to the starting revision.
- The added text contains no hex, battle map, mandatory software, new tracker, new record that must be kept, new resolution or advancement rule, or currency conversion. The added settings block and examples are optional.

## 11. Implementation judgments

These were not settled word for word by the directive. Each is reversible.

1. The authority statement lives in Game Foundations, beside Session Zero, because F03 is indexed there.
2. The statement has eight short table examples in Game Master Rules. They are labelled as adding no rule.
3. GM-13's first principle was narrowed to essential conclusions (section 6).
4. The bridge handout, the 60-crown campaign and the barter reward are new illustrations, labelled as such.
5. GM-14's session-close blanks became prompts, so the same facts are not written twice.
6. GM-02A's heading was raised one level so that it is a section of its own.
7. Four stale statuses of the F22 kind were corrected although the directive did not name them: Injuries and Recovery line 314 and Game Foundations lines 680, 682 and 723.
8. Two contemporary dollar examples in Game Master Rules, and the Shared Workshop walkthrough, stay as labelled illustrations.
9. The Human Playtest preset exercises no longer rely on archived adventure tracks.
10. An unpaired "GM ONLY" marker in Campaign Management was removed with the passage around it.
11. Project Initialization, the Gamemaster Guides README and the template inventory were updated because they repeat the manual requirement.
12. Copies of financing, banking and marketplace text were filed as setting content, not superseded rules, because the owning text is unchanged.

## 12. Left alone

Seen during the work and outside scope: Disease line 124 still says "existing proposed physical effect"; Campaign Profiles rule 5 speaks of the "only required dice" without mentioning elected modules; two headings in Survival still say Proposed for a catalogue outline and a Block 4 note; the Optional Rules rows listed below.

## 13. Deferred

| Item | Goes to |
|---|---|
| Optional Rules: F19C, F19A and F18B rows; F28 matrices and preset coverage | U21 |
| Moving the twelve anomalies and writing a neutral example (approved direction, U20-D06) | U21 |
| Encounter generation and threat assessment beyond GM-02A | E17 |
| Adventure, dungeon and campaign design expansion | E18 |
| RD-004 research (R43 to R49) | Its own scheduling |
| Printed reference toolkit | Phase 4 (PL-001) |
| Financing percentages, marketplace status, F18A dollar tables | Economics follow-up |
| Settlement stock section with a founding year | Inventory follow-up |
| Reward sizes, danger budget, rank table, checklist length | F36 human playtesting |

## 14. Limits

There are no blockers and no known incomplete requirement within U20 scope. Blackbox repositories were read from local clones and not changed. U21 and the E-series have not been started. Codex was not used.
