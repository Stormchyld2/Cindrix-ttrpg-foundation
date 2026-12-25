# Human playtesting plan (Decision A) and Phase 4 readiness (Decision B)

Read-only plan. Baseline Cindrix main `dae6ccf`. **No playtest has been performed.** `Validation/Playtesting/README.md` states that no human playtest of the Foundation has been performed. This plan invents no participants, sessions, observations or results. Durations are my planning estimates, not measurements, and are marked as such.

## Part 1. Human playtesting plan

### 1.1 Gate and rules of the road (already decided)
- Starts only after Closing Package 1 (final integration) is accepted and the minimum paper-play materials in Part 2 exist.
- FEX-35/36/40 depend on real play; no value changes before evidence (Decision G). Findings go to the owner as proposals, never as edits.
- Existing procedure to reuse, not reinvent: `Game Master/Human Playtest.md` (ground rules, evidence standard, five finding classes: blocking mechanical defect, rules ambiguity, balance concern, usability issue, optional improvement; preset validation matrix) and `Templates/PLAYTEST-REPORT.md`. Rule: run the rule as printed; if it does not answer, log "missing procedure" and stop; never improvise canon. Every track starts at the Standard preset.
- Playtest statuses stay separate from Implemented, Independently verified and Owner-accepted (Decision H).

### 1.2 Participant requirements (roles, not people)
| Role | Count | Requirement |
|---|---|---|
| Facilitating GM | 1 per table | Has not written the rule under test where possible; runs from printed materials only |
| Players | 3–5 per table | At least 2 across the whole program who have **not** read the rules, for onboarding sessions |
| Recorder | 1 per table | Not a player; logs findings in the five classes and times lookups |
| Owner/observer | optional | Does not rule on the spot; flags findings only |
| Independent reviewer (Atlas or other) | 1 | Reads the findings log after each block |

Practical minimum: one table of four people (GM, two players, recorder) can run every block; a second table is needed only for onboarding comparisons and the cross-configuration block. Not every session needs different people, but onboarding sessions require players new to the rules. I do not know who is available; **participants are to be named by the owner.**

### 1.3 Proposed session schedule
Hours are planning estimates for scheduling only. Configuration column: each configuration uses the Foundation with a derived game's own profile; none is a Blackbox claim.

| # | Block | Focus (from directive) | Configuration | Est. length | Evidence produced |
|---|---|---|---|---|---|
| S1 | Onboarding and character creation | Paper-play onboarding, Character Creation, worksheets, time to a playable sheet, usability | Fantasy | 2 sessions, ~2–3 h each | Time to complete, questions asked, sheet errors, lookup times |
| S2 | Core resolution | D100 roll-under, clamp 1–99, opposed checks, D20 harm, circumstance D20, cap on bonuses | Contemporary | 1–2 sessions | Rulings that needed GM improvisation; ambiguity log |
| S3 | Combat, injury, recovery | Initiative, actions, harm, conditions, recovery, stabilization; approved working procedures from U21-D10 (Help, Take cover, Use item, Operate) | Fantasy then Science fiction | 2–3 sessions | Balance and swinginess notes; combat reference usability |
| S4 | Advancement | Skill checkpoints, training, downtime | Contemporary | 1–2 sessions spanning an in-fiction interval | Checkpoint bookkeeping load |
| S5 | Resource depletion and availability | Availability tables, depletion, supply tracking, survival | Contemporary, Science fiction | 2 sessions | Bookkeeping load vs. "minimal bookkeeping" goal |
| S6 | Social, investigation, world simulation | Social ladder, evidence and clocks, events, calendar | Fantasy, Contemporary | 2–3 sessions | Clue fallback, clock handling |
| S7 | Advanced capability interactions | Abilities, magic, ritual, psychic, technology, creatures, force records; shared resistance procedure | Fantasy, Science fiction | 2–3 sessions | Interaction conflicts, stacking cases |
| S8 | Construction, economics, property | F22 chain, labor/time (FEX-35), wages and valuation (FEX-36), no-market and market profiles | Contemporary, Fantasy | 2 sessions | Provisional-value findings, never value edits |
| S9 | Optional module compatibility | Module on/off, presets (quick-start to simulation), dependency and Custom checks per the preset matrix | All three | 2 sessions plus a read-only Simulation walk | Dependency failures |
| S10 | Paper-play usability | Cold start for a new GM, GM Screen and reference aids, one-minute lookup test | Any | 2 sessions | Lookup times, "usability issue" class |
| S11 | Provisional-value and prior-concern sweep | Items recorded as provisional or "playtest required" (see table in F22 file and Optional Rules rows with "calibration and playtest outstanding") | As needed | 1–2 sessions | Candidate calibration proposals |

Total planning envelope: roughly 20–28 sessions in the order S1 → S2 → S3 → S5 → S6 → S4 → S8 → S7 → S9 → S10 → S11, because character creation and core resolution feed everything else. S10 needs Phase 4 reference aids from Part 2 and is the last block where aids are the thing under test.

### 1.4 Outputs
One filled PLAYTEST-REPORT per block, a findings log with the five classes, and a calibration proposal list. Nothing is promoted: a "Human-playtested" status needs the owner's acceptance of that block's report.

## Part 2. Phase 4 readiness (conditionally authorized after Closing Package 1 acceptance)

### 2.1 Scope and non-negotiables
Reference materials are derived aids, never a competing authority; each states the source rule and version; paper-first; no software. Genre-neutral. Player aids omit GM-only material.

### 2.2 Current baseline
- Templates: 50 files in `Templates/` including README and inventory; the inventory records 6 of 24 Phase 4 types outstanding or partial.
- Outstanding or partial per the inventory: spells and abilities (individual spells, powers, rituals), weapons and armor statistics, creatures and adversary statistics, NPC statistics, crafting recipes (dependent on catalogues, IS-002 and E16), environmental hazards (hazard record; the environment profile exists).
- Characters: Character Sheets, Character Creation Worksheet, Universal Character Sheet Architecture exist; printable species profiles and module-specific sheets do not. Species template (SPECIES) is lore only.
- Approved designs not yet built: RD-025 (combat reference aids), RD-026 (progressive onboarding), RD-027 (point-of-use information), RD-028 (Gamemaster Reference Toolkit), RD-029 (accessible paper aids), PL-001 (comprehensive GM toolkit, parked, owner-approved for Phase 4).

### 2.3 Work packages
1. Remaining template types and printable species profiles.
2. Character sheets and worksheets per module (each module defines its own record fields).
3. Rules Reference (derived, versioned).
4. Combat reference aids (RD-025): player sheet, GM encounter reference, condition reference, optional inserts selected by module.
5. Progressive onboarding (RD-026) and point-of-use information (RD-027).
6. Gamemaster Reference Toolkit and screen inserts (RD-028, PL-001), accessible printable aids (RD-029).
7. Print validation: margins, readability, ink-friendly versions, non-color cues.

### 2.4 Source conflict on the GM screen (new, decision P-1)
| Source | Screen geometry |
|---|---|
| Closure Directive (2026-12-25) | Three panels, each 11.5 × 10 in; accepts 8.5 × 11 in inserts; margins and layout to be validated, not assumed |
| PL-001 (2026-12-22, `Development/Development Parking Lot.md`) | "four physical panels, each 10 × 11.5 inches"; recommended four-sheet starter set; proposed 0.5 in margin |

The directive is the later owner statement and governs. I did not invent a resolution of the PL-001 starter set: with three panels, the four-sheet starter set (core resolution, combat, conditions and recovery, writable GM tracking) does not fit one panel per sheet. Also the panel dimensions are reversed (10 wide × 11.5 tall vs. 11.5 wide × 10 tall); the orientation of an 8.5 × 11 in insert depends on it, and the panel may not be able to take a full 11 in dimension at all. This needs a physical measurement of the owner's screen before any layout.

**Disposition update (owner clarification 2026-12-25 05:01Z, CF-296).** The conflict above is resolved by the owner's specification: Master's Tome reference screen; **three panels of 11.5 × 10 in; US Letter (8.5 × 11 in) inserts in landscape (11 in wide × 8.5 in high); proposed 0.5 in margins subject to physical print validation.** Panel count, panel size, paper size and orientation are no longer owner decisions, and PL-001 was updated accordingly (originals archived). The toolkit supports this screen first, stays configurable for other screens, lets the GM choose the sheets per panel, supports sheets beyond three and independent printing, excludes disabled modules and derives content from the authoritative rules. **Still open and not claimed:** (1) usable pocket dimensions and insert clearance, (2) printable margins and printer compatibility, (3) font size, density and readability, (4) physical print and insertion testing. Documentation only; no Phase 4 implementation.

### 2.5 Readiness conclusions
- Ready to begin once Closing Package 1 is accepted: items 1–2 (templates and sheets, drawing on accepted E-series records), 3, 5 (RD-026, RD-027 designs are approved).
- Depends on playtest evidence for final layout: combat aids (RD-025 says layout is determined through actual table use), screen inserts.
- Depends on catalogue treatment (Decision D): crafting recipe and equipment statistics templates stay structural only; no catalogue entries or values are invented.
- Phase 4 does not change any approved rule; discrepancies found while drawing aids are logged as findings.

### 2.6 Scope note
`Research/External References/...` and `Research/Cindrix Rules Reference and GM Screen - Working Design.md` describe the Rules Reference and GM Screen as an application with settings, saved configurations and display modes. The directive says no software implementation is authorized, so I treat that document as a **content and arrangement specification for printed aids only**; the application-specific parts (settings, light/dark modes, saved configurations) stay unbuilt and are not asked about.
