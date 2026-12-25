# SUP-2b: Implementation and Verification

**Status.** SUP-2b is implemented and **self-verified** on 2026-12-25 (CH-0073, DL-0085, CM-0061). **Self-verification is not independent verification and is not owner acceptance.** Independent verification (Atlas) and owner acceptance are outstanding; nothing is accepted. Human playtesting, calibration, paper-play usability and release acceptance are not complete. Baseline: `2b464e4` (E12-Mc read-back; accepted baseline `4357b84`, CF-291). Waves 8 to 10 are not started.

## 1. Decision and clarification coverage

| Decision | CF | Implemented in [Information and World Activity](../../../Rules%20and%20Mechanics/Information%20and%20World%20Activity.md) Part 2 |
|---|---|---|
| SUP2b-D01, advanced networks, prototypes and utilities use the E14-M1 device and power records and the E16-M2 valuation method | CF-282 | Sections 14 (device, power and service references), 15 (network elements and authoritative records), 16 (valuation, collective balance review, acceptance) |
| SUP2b-D01, prototype passes the collective balance review before it is an accepted item | CF-282 | Section 16 steps 3 to 5; example 3 and 4; scenario test 10 and 11 |
| SUP2b-D01, communications technology is a channel record with a technology label, no level number | CF-282 | Section 13 and section 14; Channel Record template |
| SUP2b-D01, no capacity figure, device table or research currency | CF-282 | Section 11 closing paragraph; section 15 rule 7; scenario test 1 |
| Clarification 36, information reliability distinct from channel reliability; failures only through established dependencies; enterprise records reference existing ledgers | CF-270 | Section 12 rules 2 and 3; section 14 rules 3 and 5; section 15 rules 1 to 6; section 17; scenario tests 4 to 8 and 14 |
| Clarification 37, discovery, prototype and approved capability distinct; research success does not make a prototype safe, reliable, reproducible or available; ordinary inventions need no owner approval | CF-270 | Section 12 rules 4 and 5; section 16 table and rules 2, 6 and 7; examples 3 to 6; scenario tests 12 and 13 |

Applied unchanged: Technology sections 3 to 5 and 14 (label versus level, device, power, device-assisted checks), Equipment Design sections 3, 15, 16 and 17 (method, "not available for play", collective review, modification; section 19 untouched), Part 1 sections 3, 5 and 6 (channel, network, research stages, including the stage 3 capability rule, which is not restated as a second gate).

## 2. Changed files

New: Part 2 of Information and World Activity (sections 11 to 23); template RESEARCH-RECORD (47 templates). Extended: CHANNEL-RECORD and NETWORK-RECORD (technology label, device, power, service and per-element references; no numeric field). Changed: Optional Rules (new row SUP2B-TECH; row SUP2A-WORLD wording "SUP-2b is gated" replaced), Technology and Equipment Design (link rows in interface tables only), Rules and Mechanics README, Template Inventory, MI-065 (both tables), CAN-090, CH-0073, DL-0085, CM-0061, Development Register, Roadmap, the Supplementary package table. Superseded text: [SUP-2b Implementation](../../../Archive/Superseded%20Material/SUP-2b%20Implementation.md) (seven entries, SHA-256 recomputed).

## 3. Scenario tests (desk, paper)

The fifteen scenario tests of section 20 of the rule, and the eight worked examples of section 19: (1) a communications technology channel (wired telegraph) naming device, power and service references, with one dependency failure and no second penalty; (2) a utility network with a power element (generator fuel exhausted, pump intact, clinic stopped, bakery protected by a written alternative, refuelling does not repair, repair does not refuel); (3) a prototype failing the collective balance review (cap of 3 exceeded, unavailable until an owner exception); (4) the redesigned prototype passing and still not reproducible or on sale; (5) an ordinary invention needing no owner approval; (6) a new capability staying an experimental prototype; (7) an enterprise referring to ledgers; (8) a magical channel with charges at its enchantment record. No example needed a number, a roll, a table or a capability that is not already approved.

## 4. Judgments for Atlas

J4 to J8 (section 22 of the rule). A new template, RESEARCH-RECORD, was added because Part 1 carried no research template; it is the one new template. The module row SUP2B-TECH is separate from SUP2A-WORLD (the readiness note allowed either).

## 5. Results and remaining gates

Results: see the read-back note below. Unresolved findings: none known. Remaining gates: Atlas's independent verification and owner acceptance of SUP-2b. Waves 8 to 10 are not started.

## 6. Read-back (self-verification)

Fresh clone of `main` at `7fc8dba`: 44 of 44 scripted checks passed (decision and clarification coverage, Part 2 sections 13 to 21, no gated wording left, no forbidden level or currency term, 12-cell module rows for SUP2A-WORLD and SUP2B-TECH, 47 templates and inventory counts, MI-065 in both tables, CAN-090, CH-0073, DL-0085, CM-0061 unique, archive SHA-256 recomputation for all entries, template extensions, 0 broken links in Rules, Templates, Development and Validation files, Part 2 anchors resolve). Removed lines in the four changed rule and template files are exactly the archived passages (status line, scope paragraph, interaction paragraph, outstanding line, SUP2A-WORLD row, two whole templates). Mounted and Vehicle Combat and Large Vessels and Spacecraft are untouched by this commit. Self-verification only.

## Owner acceptance (2026-12-25, CF-293)

Atlas's independent substantive verification passed and the owner formally accepted SUP-2b at accepted baseline `cda09f0`; the supplementary expansion track is fully accepted. The NETWORK-RECORD template now references authoritative condition records and never duplicates condition values (superseding any wording that restated a condition state). Calibration, human playtesting, paper-play usability and final release acceptance are outstanding.
