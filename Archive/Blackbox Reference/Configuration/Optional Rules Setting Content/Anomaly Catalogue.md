# U21 Anomaly Catalogue (source-game reference, A-01 to A-12)

**GM ONLY.** The source game's twelve original anomalies, moved whole out of the universal [Optional Rules](../../../../Rules%20and%20Mechanics/Optional%20Rules.md#f25-anomalies-and-optional-horror) under owner decision U21-D15 (CF-093, 2026-12-24). They are inherited setting content, not Foundation content. No game needs them, and they have **no active authority** unless a derived game adopts them deliberately as its own setting material. The universal F25 framework, its rules and a neutral example stay active in Optional Rules.

Provenance: repository `Stormchyld2/Cindrix-ttrpg-foundation`, revision `e564e3233ba5a351c26b05fc30c2563cb3ad5d4c`. Each original is the verbatim text at that revision, with its file, line numbers and approval status, and the SHA-256 of the original (UTF-8, lines joined by LF, exactly as shown between the fences, without the trailing newline). Every affected file is identical at the reviewed baseline `65730d2f9a3f14afee24973a51f93d49657cec2d`. Links inside the originals are left as they were and may not resolve from here. Owner approval: directive of 2026-12-24 16:52Z.

## Approval history

| Date | Event |
|---|---|
| 2026-11-25 | Direction approved by the owner; "Approved by Jason as the working catalogue" |
| 2026-12-06 | Owner's Block 3 ruling on A-02 and A-05: ordinary F14 stress recovery is preserved |
| 2026-12-24 | CF-073 (U20-D06): classified as source-game reference, to be kept intact; the Game Master copy archived in [U20 - Setting Content](../Game%20Master%20Setting%20Content/U20%20-%20Setting%20Content.md) |
| 2026-12-24 | CF-093 (U21-D15): the owning copy relocated here, unchanged |

Upstream source recorded by the owning file: `Rules/World-Systems/F25-Anomalies-and-Optional-Horror.md` in `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`, blob `7dbdbf24561cd8d25e7eec322ec1f073917cea46` (F25 framework). Neither Blackbox repository was changed.

## Entry index

Line numbers are in `Rules and Mechanics/Optional Rules.md` at the revision above. Each checksum covers that one line without its line break.

| ID | Name | Category | Line | SHA-256 | Specific rulings |
|---|---|---|---:|---|---|
| A-01 | The Insistent Memory | Psychological | 806 | `7d38c3725088101c49ad92acaf865d7270b11324c0b0a925ac8304e7f20fe177` | None beyond the general ones |
| A-02 | Shared Sleep | Psychological | 808 | `d451aba6b6d4850720a2014d4ce25496cee5b27b5a672cf229013a8fb943952f` | Pressure only on a genuinely distinct troubling night; never halves F14 stress recovery (rulings 1, 2, 3; block lines 835, 840) |
| A-03 | The Answering Line | Technological | 811 | `26fa5c2ff4bb658c999ae51f38fc9bced45738be0aab47aa1510c3b574bf7f9d` | None beyond the general ones |
| A-04 | Ghost Schedule | Technological | 813 | `da1d38e0b57db782c7feb2fcd7229c0b1244fa9c7d58c566d1b22bb24b641006` | Harm needs contact or exposure, not discovery (rulings 1, 3) |
| A-05 | The Quiet Bloom | Biological | 816 | `6490ca9e0b1af2e2e4365775600221eb8fd527608106ba7342d8af381a456228` | Blocks physical recovery only, while exposed; F14 stress recovery unchanged (rulings 1, 2, 3; block lines 835, 840) |
| A-06 | Hollow Hive | Biological | 818 | `4cf879c6c8274137e162b63bc127f21b004ec51917b8d1346314196cf565ff79` | Stings need contact or exposure (rulings 1, 3) |
| A-07 | Whiteout Pocket | Environmental | 821 | `b2efaaf2ccbb801c7ae755a3cf382201cab08f7b13476cc8fe667c514dc2719b` | None beyond the general ones |
| A-08 | The Long Echo | Environmental | 823 | `5bfe19df7623c099cce4fd7e1890f7e38bf56b9aa162ffbe6e38f4848b3db39d` | None beyond the general ones |
| A-09 | Return Visitors | Paranormal | 826 | `3e86a7f717af2777fef4cadaa40b0c1e30ba19d855be32f7ba7d4859b7db1481` | None beyond the general ones |
| A-10 | The Counting House | Paranormal | 828 | `6718583e7ebe2098a656908de9b63cf4f5d237f0ca25f68330949b40c9de0a6d` | High pressure only where the stated person-related condition holds (rulings 1, 3) |
| A-11 | Borrowed Hours | Cosmic | 831 | `12a18667208c8192ef80f1afd0d68de6547a067d31b11de1e6fd7952c708bd07` | None beyond the general ones |
| A-12 | The Wrong Sky | Cosmic | 833 | `25a542bad88c9d74c8803f3ab44d7c5aefacff3b5d7f33de78580a2522175d5d` | None beyond the general ones |

All twelve are also byte for byte the same in the U20 archive of the Game Master copy.

## Part 1. The complete GM-only block

### Entry 1: Rules and Mechanics/Optional Rules.md, lines 781–842

- Finding: U21-F23, U21-F24
- Controlling decision: U21-D15
- Original approval status: Approved by the owner as the source game's working catalogue, 2026-11-25; classified source-game reference by CF-073
- Reason: Inherited setting content. The whole GM-only block moves to the archive; the universal template and rules stay in F25
- Replacement authority: Rules and Mechanics/Optional Rules.md
- SHA-256 of the original: `0829dc2f1ab8eb41255c711d254e47a1236e2b606e4114fdfd39e0a491f9f6a9`
- Active replacement: none in place; see the reason above

Original text (verbatim):

~~~~~~
**GM ONLY — BEGIN**

# Anomaly catalogue — twelve original anomalies (approved direction, 2026-11-25)

Status: **Approved by Jason as the working catalogue.** Original concepts; descriptions may be refined in the Anomaly Compendium. Owning book: Anomaly Compendium. Optional module (F25): the core game is complete without it, and every anomaly has a grounded reading.

## Template (F25 dossier, existing rules only)
Each entry has: category, observable signs, triggers, effects, limits, discovery routes (at least two independent, F15), counterplay, and **three readings**: *Grounded* (a mundane explanation the GM can choose), *Ambiguous* (evidence supports more than one view; the GM may leave it open), *Optional supernatural* (only if the group opts in). Effects use only Section 4.3 condition penalties (−10/−20/−30), Section 4.4 pressure events (low 5, moderate 10, high 20; one check per distinct event, no repeated farming) and Section 4.2 harm profiles. No new dice, no sanity track, no automatic condition (F25). GM truth stays out of handouts.

| # | Name | Category |
|---|---|---|
| A-01 | The Insistent Memory | Psychological |
| A-02 | Shared Sleep | Psychological |
| A-03 | The Answering Line | Technological |
| A-04 | Ghost Schedule | Technological |
| A-05 | The Quiet Bloom | Biological |
| A-06 | Hollow Hive | Biological |
| A-07 | Whiteout Pocket | Environmental |
| A-08 | The Long Echo | Environmental |
| A-09 | Return Visitors | Paranormal |
| A-10 | The Counting House | Paranormal |
| A-11 | Borrowed Hours | Cosmic |
| A-12 | The Wrong Sky | Cosmic |

## Psychological
**A-01 The Insistent Memory.** *Signs:* several unconnected people recall the same detailed event that no record supports. *Trigger:* exposure to a specific location or object. *Effect:* moderate pressure event on discovering the contradiction; −10 to tasks needing confident recall until resolved. *Limits:* only memory, never behaviour control; affects people who touch the object. *Discovery:* conflicting witness statements; the object traced to a common source. *Counterplay:* remove the object; document and cross-check records. *Grounded:* suggestion and a viral false story. *Ambiguous:* a group belief that has taken on a life of its own. *Supernatural:* the place keeps an imprint.

**A-02 Shared Sleep.** *Signs:* a group dreams the same setting for a week. *Trigger:* shared shelter or proximity. *Effect:* a low pressure event on a genuinely distinct troubling night; unchanged repetition is not a new pressure event. Eligible sleep and quiet rest recover stress normally under F14; exposure may make rest ineligible only under F14's ordinary conditions. *Limits:* ends when the group separates for a few days. *Discovery:* dream journals; a shared environmental cause such as noise or a gas leak. *Counterplay:* change shelter, separate, seek medical review. *Grounded:* shared stressor plus conversation. *Ambiguous:* an unknown environmental trigger. *Supernatural:* a place or presence reaching out.

## Technological
**A-03 The Answering Line.** *Signs:* an out-of-service phone or radio line answers with partial voices. *Trigger:* dialing a specific number or tuning a frequency at night. *Effect:* moderate pressure event the first time; no harm. *Limits:* audio only, certain devices only. *Discovery:* call logs, device teardown, spectrum scan. *Counterplay:* disconnect, trace, shield. *Grounded:* crosstalk and a buffer replaying old calls. *Ambiguous:* an unexplained signal source. *Supernatural:* the dead speaking.

**A-04 Ghost Schedule.** *Signs:* automated systems run tasks nobody scheduled, at the same hour. *Trigger:* one building's control system. *Effect:* resource drain or misdirected machinery; harm only if people stand in the way (4.2 environmental, high). *Limits:* confined to one network. *Discovery:* system logs; maintenance records. *Counterplay:* isolate or reset the system. *Grounded:* an orphan script and a clock fault. *Ambiguous:* tampering by an unknown party. *Supernatural:* a will in the machine.

## Biological
**A-05 The Quiet Bloom.** *Signs:* an unfamiliar fungus-like growth spreads in damp rooms; people nearby feel lethargic. *Trigger:* extended stay in the affected rooms. *Effect:* −10 to physical tasks after repeated days, and physical recovery is blocked while exposed. Psychological recovery remains governed by F14, with no anomaly-specific restriction. *Limits:* needs humidity; dies in dry conditions. *Discovery:* sample analysis; local medical clustering. *Counterplay:* dry and ventilate, remove material, seek care. *Grounded:* ordinary mold of an unusual species. *Ambiguous:* a novel organism. *Supernatural:* something feeding on the building.

**A-06 Hollow Hive.** *Signs:* an apiary or colony abandons its home overnight with food stores intact. *Trigger:* a nearby specific plant or chemical. *Effect:* resource loss; stings if disturbed (low harm). *Limits:* affects only insect colonies and a few animals. *Discovery:* the site and field notes; a plant survey. *Counterplay:* remove the source, relocate colonies. *Grounded:* collapse from pests or chemicals. *Ambiguous:* an unidentified toxin. *Supernatural:* the colonies fled something unseen.

## Environmental
**A-07 Whiteout Pocket.** *Signs:* a patch of terrain where fog and sound dampen unpredictably and navigation gear misreads. *Trigger:* entering at certain temperature and wind. *Effect:* getting lost (Navigation at −20), stress if separated. *Limits:* fixed area; ends when conditions change. *Discovery:* local guides; weather and terrain survey. *Counterplay:* markers, rope lines, avoidance. *Grounded:* microclimate and magnetic ore. *Ambiguous:* an unusual atmospheric effect. *Supernatural:* ground that wants visitors.

**A-08 The Long Echo.** *Signs:* a valley repeats sounds seconds late and altered. *Trigger:* a loud sound inside the valley. *Effect:* low pressure event; may mask real danger sounds (Search −10). *Limits:* acoustic only. *Discovery:* sound recording and mapping. *Counterplay:* avoid, or use non-sound signals. *Grounded:* terrain acoustics. *Ambiguous:* an unexplained delay. *Supernatural:* the valley remembering.

## Paranormal
**A-09 Return Visitors.** *Signs:* a closed house is entered at night; items are moved, nothing is taken. *Trigger:* an anniversary or a family member's presence. *Effect:* moderate pressure event; no harm. *Limits:* only moves objects, never attacks. *Discovery:* cameras, logs, neighbour accounts. *Counterplay:* secure the house, investigate, talk to family. *Grounded:* a hidden resident or sleepwalker. *Ambiguous:* unexplained motion. *Supernatural:* a lingering presence.

**A-10 The Counting House.** *Signs:* an archive keeps correct counts of things that should be unknowable. *Trigger:* asking it a count. *Effect:* an information advantage with a declared cost (time, a favor); high pressure event if the count concerns a person. *Limits:* answers numbers only. *Discovery:* records, repeated queries. *Counterplay:* stop using it, destroy records. *Grounded:* an unusually clever filing system. *Ambiguous:* a hidden informant. *Supernatural:* an entity that counts.

## Cosmic
**A-11 Borrowed Hours.** *Signs:* clocks in one building disagree with the outside by exactly one hour, growing daily. *Trigger:* staying inside long enough. *Effect:* confusion and schedule failures; moderate pressure event on realization. *Limits:* returns to normal on leaving. *Discovery:* synchronized clocks and logs. *Counterplay:* leave, use outside timekeeping. *Grounded:* a faulty network time source. *Ambiguous:* unexplained timing drift. *Supernatural:* time bending around the place.

**A-12 The Wrong Sky.** *Signs:* observers see the same unfamiliar star pattern for a few minutes on clear nights. *Trigger:* a specific night and location. *Effect:* high pressure event for those who study it; no physical harm. *Limits:* visual only; does not recur on schedule. *Discovery:* photographs, telescope data, sky charts. *Counterplay:* record it, avoid dwelling on it. *Grounded:* an atmospheric or satellite effect. *Ambiguous:* an unidentified object. *Supernatural:* a sky from somewhere else.

**Owner-approved Block 3 reconciliation:** A-02 and A-05 preserve ordinary F14 stress recovery whenever its eligibility requirements are met. Neither causes permanent stress loss; A-05's physical restriction does not modify F14.

## Block 3 production notes (Proposed)
Open with campaign opt-in, agreed boundaries and grounded/ambiguous/optional supernatural readings (F25). Organize the existing A-01–A-12 dossiers by their six catalogue categories; preserve original concepts. Each dossier separates observable player-facing information from GM truth and records triggers, limits, independent discovery routes, counterplay, exposure and resolution. Link F15, F12/F13, F14 and F24 for their respective procedures rather than reprinting alternate mechanics.

A-02 and A-05 now follow Jason's approved recovery reconciliation: eligible F14 rest recovers stress normally; no automatic or permanent psychological loss. A-05's physical recovery restriction is separate. A-02 repeated exposure requires a distinct event to trigger pressure. Record the interpretation chosen for each campaign without making it universal canon.

**GM ONLY — END**
~~~~~~

## Part 2. The specific rulings

These stood outside the GM-only markers in the active file. The general principles in them stay active in F25; the rulings on named entries are kept here.

### Ruling 1: Rules and Mechanics/Optional Rules.md, line 65

- Finding: U21-F23, U21-F24
- Controlling decision: U21-D15
- Original approval status: Approved (rulings on named source-game entries; general principles universal)
- Reason: Specific rulings move with their entries; the general principles stay active
- Replacement authority: Rules and Mechanics/Optional Rules.md
- SHA-256 of the original: `1601ebae74e415ef6cc96aa898843e9cb48976551d6afdfc66a2a2aeb8af777e`
- Active replacement (verbatim):

~~~~~~
### Rules every anomaly follows

*Owner-approved principles, kept from the Block 3 rulings (U21-D15). They create no new mechanic.*

- **Pressure needs a distinct event.** Each genuinely new and troubling event is one F14 pressure event. Meeting the same unchanged thing again gives no extra pressure.
- **Discovery is not exposure.** Finding or studying a phenomenon causes no harm. Harm needs actual contact or exposure in the fiction.
- **Physical and stress recovery are separate.** An effect that blocks physical recovery while exposure continues does not touch F14 stress recovery, and an effect on stress does not touch healing. Eligible rest restores stress normally under F14. Nothing here causes permanent stress loss or an automatic psychological condition.
- **Stronger pressure needs a stated condition.** If an anomaly can cause a high (20) event, its dossier says exactly when. Otherwise the ordinary intensity applies.
- **Leaving ends exposure while the character is away.** It does not by itself cure an effect already suffered, and it does not prevent return.
- **The reading belongs to the campaign.** Record which interpretation this campaign uses. It is not canon for any other campaign.
~~~~~~

Original text (verbatim):

~~~~~~
**Reading the entries.** A-02's nightly low-pressure wording is a new event only for a distinct night; a repeated, unchanged event gives no extra pressure. Harm from A-04's machinery and A-06's stings needs contact or exposure, not mere discovery. A-10's high pressure applies only where its stated person-related condition holds. A-02 never halves otherwise eligible stress recovery. A-05 restricts physical recovery only; psychological recovery follows F14. Leaving prevents exposure while a character is absent; it does not by itself cure an effect or prevent return.
~~~~~~

### Ruling 2: Rules and Mechanics/Optional Rules.md, lines 67–72

- Finding: U21-F23, U21-F24
- Controlling decision: U21-D15
- Original approval status: Owner-approved Block 3 ruling, 2026-12-06 (named source-game entries)
- Reason: Specific rulings move with their entries; the general principle is in the rules above
- Replacement authority: Rules and Mechanics/Optional Rules.md
- SHA-256 of the original: `8d7b73d58d1e664c576c39bacc6e26ffd7d17832c4cb2dd4e03de83a94b23835`
- Active replacement: longer than this entry; it is the current text at the same place in Rules and Mechanics/Optional Rules.md

Original text (verbatim):

~~~~~~
## Owner-approved recovery reconciliation (Block 3)
A-02 Shared Sleep and A-05 The Quiet Bloom use normal F14 stress recovery whenever rest qualifies. A-02 applies pressure only for a genuinely distinct event; it does not halve eligible recovery. A-05's exposure restriction applies to physical recovery only. The earlier open recovery discrepancy is resolved by Jason's written ruling; F14 remains authoritative. Existing reference results remain historical, not human playtests.


**Owner-approved Block 3 ruling (2026-12-06):** A-02 applies pressure only for a genuinely distinct troubling night and does not reduce eligible F14 stress recovery. A-05 may block physical recovery while exposure continues but does not alter F14 psychological recovery. These are separate effects; no new recovery mechanic is introduced.

~~~~~~

### Ruling 3: Rules and Mechanics/Optional Rules.md, line 471

- Finding: U21-F23, U21-F24
- Controlling decision: U21-D15
- Original approval status: Approved (mixed: general rules and rulings on named entries)
- Reason: Specific rulings move with their entries; the general sentences stay
- Replacement authority: Rules and Mechanics/Optional Rules.md
- SHA-256 of the original: `3271f739bf7326393d11e6f70f524426365950271ca3aeda5cd4a19faee72ab6`
- Active replacement (verbatim):

~~~~~~
- F15 essential discoveries retain independent routes (minimum two); F14 owns pressure/recovery, F12/F13 effects/harm, F24 scheduling. Declare feasible effects/stakes; unchanged exposure cannot repeat pressure by replay. Avoidance, investigation, containment or negotiation may be viable; no guaranteed combat solution. Pressure only for genuinely distinct events; qualifying F14 stress recovery stays normal; an exposure restriction on physical recovery affects physical recovery only; harm requires actual fictional contact or exposure; high pressure only under a condition the dossier states. Departure prevents exposure while absent, not universal cure. The full wording is under [F25](#rules-every-anomaly-follows).
~~~~~~

Original text (verbatim):

~~~~~~
- F15 essential discoveries retain independent routes (minimum two); F14 owns pressure/recovery, F12/F13 effects/harm, F24 scheduling. Declare feasible effects/stakes; unchanged exposure cannot repeat pressure by replay. Avoidance, investigation, containment or negotiation may be viable; no guaranteed combat solution. A-02 distinct nights only; normal qualifying F14 stress recovery, no halving. A-05 normal qualifying stress recovery, exposure restriction physical recovery only. A-04/A-06 harm requires actual fictional contact; A-10 high pressure only under its stated person-related condition. Departure prevents exposure while absent, not universal cure.
~~~~~~
