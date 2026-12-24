# E01 to E18 Development Plan and Readiness Assessment

Cindrix TTRPG Foundation. Planning record of the read-only assessment of `main` at `d14b692c555afafc5afe91c969e1f219d3b47caf`, 24 December 2026, with a check of the five later owner commits to `f78cd8d` (documentation only).

**Status.** Decisions 1 to 5 were approved by the owner on 24 December 2026 and are recorded as CF-105 to CF-109 in the [Decision Register](DECISION-REGISTER.md). The package specifications, the FEX reconciliation and the coverage matrices are recorded under the owner's Phase 2 Wave 0 documentation assignment (CF-116) as the planning baseline for E01 to E18. **This document approves no mechanic and no number, authorizes no implementation, reopens no U package and does not certify Foundation v1.0.** The original FEX register is preserved in [Cindrix Foundation - Expansion Register FEX-01 to FEX-41](../Research/External%20References/Cindrix%20Foundation%20-%20Expansion%20Register%20FEX-01%20to%20FEX-41.md).

## 1. Conclusion

**E01 to E18 are not ready for rules to be written into the repository, but design work can start now that Decisions 1 to 5 are approved.** No package can be implemented as it stands, because the repository gives each one only a title. The design direction behind those titles is much further along: the approved research, the U-series and RD-031 settle most of how these systems must work. What is missing is the specification that joins them, a small number of owner choices, and all of the new numbers.

- **Strongest starting point (6):** E03, E04, E05, E08, E10 and E17. Each has an approved design direction detailed enough to specify from.
- **Partly specified (8):** E01, E02, E06, E09, E11, E12, E16 and E18. Interfaces are approved, but a central procedure is missing.
- **Least specified (4):** E07, E13, E14 and E15. Mostly interfaces and boundaries, with little procedure of their own.

**Five decisions were needed before development starts. The owner approved them on 24 December 2026** (section 8, Decisions 1 to 5):

1. What to do about FEX-01 to FEX-40, which the research cites but the repository never defines. The owner then supplied the register itself, and section 5 reconciles every entry.
2. Where the approved supplementary areas that no E package owns are developed.
3. Whether to build one shared ability framework first, inside E03, and where nine unassigned subjects belong.
4. Whether the Foundation supplies working numbers or only procedures.
5. How the outstanding compatibility audit is done.

The other thirteen can be settled inside the package that needs them. Decisions 6, 8 and 9 are answered in the separate E01 decision package. Decision 7 is shared: that package covers ordinary size, and creature durability is settled in E10. No accepted U package needs to be reopened. Section 6 lists nine places where an accepted rule and a planned package meet awkwardly, each with a fix.

**Recommended order:** shared ability framework and species first; then equipment, creatures and magic; then the specialized powers and companions; then technology, vehicles and mass conflict; then encounters and adventures last, because they assess everything else.

### How to read the references

| Reference | Meaning |
|---|---|
| U01–U21 | Accepted universal packages (closed under CF-103 and CF-104) |
| E01–E18 | The packages assessed here |
| F- and R01–R06 | Rule sections inside Rules and Mechanics and Game Master, such as F12 Combat |
| R01–R88 (topics) | Research topics in the Comparative Research Register. Written "topic R51" here, to avoid confusion with rules R01–R06 |
| RD-003 to RD-031 | Owner-approved research decisions |
| FEX | Expansion references cited by the research decisions |
| UPT, RDA | Universal Progress Tracking; Resource Depletion and Availability |

## 2. Deliverable A: Baseline verification

| Check | Result |
|---|---|
| Baseline commit | `d14b692c555afafc5afe91c969e1f219d3b47caf`, "Record formal owner acceptance and closure of U21" |
| Changes on `main` since `d14b692` | None when the assessment was made. Five owner documentation commits followed, with no mechanics. 0699dde adds the Universal Character Sheet Architecture: each module defines its own record fields, and printable templates wait until after E01 to E18. 958de7b, 5174fac, e7f0dfe and f78cd8d record the Rules Reference and GM Screen working design, which stays in Phase 4: derived games inherit from a designated Foundation version and publish self-contained libraries; search is the primary navigation; the complete library holds every rule with an audience tag (Player, GM or Shared). This plan includes these points. Head checked at f78cd8d |
| Package status | U01 to U21 complete, 21 of 21 (CF-104). E01 to E18 all Proposed and Outstanding, "no implementation" (Development Register, W-E01 to W-E18) |
| Stated dependency | "Phase 1 completion" for all 18, now met. No other dependency between packages is recorded |
| Changes made by this assessment | None: no files, commits, branches or pull requests |

### What was examined

| Material | Extent |
|---|---|
| AGENTS, Roadmap, Development Register, Mechanical Index, Integration Guide, Parking Lot, Template Inventory | Read in full |
| Approved Research Decisions (RD-003 to RD-031) | Read in full, except chapters 1 to 3, which are the discussion behind the implemented resource and progress rules |
| Comparative Research Register | All 88 topics and all 20 design principles |
| Comparative SRD Research | Entries 001 to 017 read, some in part. Entry 018 by heading only; its subject, progress tracking, is implemented |
| Repository Standards, Development Lifecycle, Rules Development Standards | Read, including every provision that affects E packages |
| Rules and Mechanics; Game Master | Read by section: every section that names an E package, Phase 2, species, class, supernatural, magical, psychic or technological content, plus the owning procedures those sections rely on |
| Decision, Issue and Owner Approval Registers | Issue Register entries, plus every entry that names an E package. Not read line by line |
| Archive | The recovered GM-02 durability guidance and the superseded passages that name E packages |

### Limits

- The large occupation, competency, equipment, construction and property catalogues were not read record by record. No finding here depends on individual records.
- This is a design assessment. It is not the rule-level compatibility audit that the Research Register still requires, and it is not independent verification.
- The register the owner supplied gives each FEX entry an id, a category and a title only. Detailed scope comes from the research decisions and the Roadmap.
- The only calculation is the durability estimate in section 7. No playtesting was done.

### The FEX register

The repository defines FEX-41 (RD-030) and nothing from FEX-01 to FEX-40. The owner supplied the full register of 41 entries on 24 December. It is preserved in the repository, and section 5 reconciles each entry. An earlier inference from citations alone was right for most entries but missed four: FEX-04 includes attribute scaling beyond the current ceilings, FEX-14 covers alternate planes, FEX-23 covers virtual environments, and FEX-26 to 30 cover exploration and operations, not combat alone. Eleven ids that could not be identified before are now identified.

## 3. Deliverable B: Readiness matrix

**Direction** means approved design guidance exists. **Procedure** means a rule could be written from existing approved text. **Numbers** means approved values exist.

| Package | Direction | Procedure | Numbers | Readiness | Must follow |
|---|---|---|---|---|---|
| E01 Species, ancestry, physiology | Yes | Partial | Human only | Partly specified | Decisions 1 to 5 (approved); E01 follows E03 Part 1 acceptance (E01-M1 and E01-M2 after E03-M1); **implemented and self-verified 2026-12-24 (CF-168), awaiting independent verification** |
| E02 Classes, subclasses, specializations | Yes | Partial | None | Partly specified | E03 framework |
| E03 Talents, traits, advantages, disadvantages | Yes | Strong for abilities, none for disadvantages | One creation advantage | Strong | Decisions 1 to 5 |
| E04 Magic and spellcasting | Yes | Strong | None | Strong | E03 framework |
| E05 Rituals and enchantment | Yes | Rituals strong, enchantment partial | UPT sizes only | Strong | E04; E16 for items |
| E06 Divine and supernatural abilities | Yes | Partial | None | Partly specified | E03, E04 |
| E07 Psychic abilities | Limited | Little | None | Least specified | E03, E04 |
| E08 Summoning and transformation | Yes | Strong | None | Strong | E01, E03, E10 |
| E09 Alchemy, curses, corruption | Yes | Alchemy strong, curses and corruption little | F21 only | Partly specified | E03, E16 |
| E10 Creature and adversary creation | Yes | Strong up to large animals | Yes, within limits | Strong | E01 |
| E11 Mounts, familiars, companions | Yes | Partial | Horse and three working animals | Partly specified | E10; control rule from E08 |
| E12 Mounted, aerial, naval, vehicle combat | Yes | Ground vehicles yes, others partial | Yes, for listed vehicles | Partly specified | E11, E16 |
| E13 Mass combat and siege | Boundary only | Force clashes only | Provisional ratings 1 to 5 | Least specified | E10, E12, E16 |
| E14 Technology levels, advanced technology | Limited | Little | None | Least specified | E16 |
| E15 Cybernetics and augmentation | Limited | Little | None | Least specified | E01, E03, E14 |
| E16 Equipment creation and balancing | Yes | Record formats yes, balancing no | F12A and F21 values | Partly specified | E01 harm and resistance rule |
| E17 Encounters and threat assessment | Yes | Strong | GM-02A budget | Strong | E10; final check after all others |
| E18 Adventure, dungeon, campaign design | Yes | Partial | None needed for most | Partly specified | E17 |

## 4. Package specifications

Each package below covers the ten points in the assignment brief. "Owner decisions" refers to section 8. **All 18 also share the common test set in section 10**, so only their own tests are listed here. Proposed file names are suggestions; all fit the existing Rules and Mechanics and Game Master folders.

### E01. Species, ancestry and physiology

| Point | Assessment |
|---|---|
| Approved scope | Title only. Boundaries come from Attributes §4 (species modifiers, exceptional ceilings, size, movement, aging), Survival §11 (eight physiological needs), Time and Actions §4 (natural flight), Injuries §1 and §5 (health exceptions, regeneration), and Combat §5 (natural armor) |
| Research | RD-031 area 7 (aging and life stages); RD-016 item 13 names physiology, size and resistance interfaces; FEX-02 and 03 in full, FEX-04 for size, FEX-17 for the single resistance rule |
| Reusable mechanics | F06 formulas; F07 stages 3 and 7; F07A age trade; F13 health; F17 load; F20 needs; F12 armor; area-effect profile steps |
| Missing | Mechanical species profile; size categories and their effects; harm resistance, immunity and vulnerability; natural armor and attacks; non-walking movement; senses; lifespan mapping; mixed ancestry; non-living physiology |
| Dependencies | E01 implementation follows acceptance of E03 Part 1 (E03-M1) (CF-135, CF-163). E01-M1 (species profile core, D01 to D07 and D09 to D18, including D17 and D18) and E01-M2 (innate abilities, D08, written in the E03 ability format) therefore both need E03-M1: E01 says which abilities a species has, E03 says how they work, and there is no separate species ability subsystem (E01-D08, owner clarification). Supplies E08, E10, E11, E12 and E15 |
| Configuration | Which species exist, their profiles, whether ancestry matters, playable life stages |
| Procedures | Player: choose species at stage 3, apply the profile, revalidate. GM: author a profile, check its budget, handle needs only when they matter |
| Examples and tests | Human reference reproduces today's results exactly; a small, a large, a non-breathing and a non-aging species; a no-species game; species change of age bands. Culture is never derived from species (RD-031 area 2) |
| Owner decisions | 6 (harm and armor), 7 (size and durability), 8 (species budget), 9 (life stages) |
| Readiness | **Partly specified.** Start in wave 2, after E03 Part 1 is accepted. Proposed file: `Species and Physiology.md` |

E01 also corrects the known "Human characters only" wording in F07B, which U21 left for this package.

### E02. Classes, subclasses and specializations

| Point | Assessment |
|---|---|
| Approved scope | Title, plus Skills (U05-16 to 20), Occupations (coexistence), Character Creation §2 and Training §§6 and 8. Settled: classes are optional, have no levels, do not lock general skills, coexist with occupations, and give no second starting package |
| Research | RD-010 (starting experience), RD-019 (access gates), topics R32, R34, R35 |
| Reusable mechanics | F07 budgets and 80/20 and 60/20/20 splits; F08 occupation record; F10 training; competency levels I to V; validation stage 17 |
| Missing | Class record; how a class shares the creation budget; ability unlock rule; joining, leaving and combining classes; subclass gates; obligations of a class and what breaking them does |
| Dependencies | E03-M1 and E01-M1. Caster examples need E04, E06 and E07, but the class rules do not |
| Configuration | Class-based, occupation-based, classless or hybrid; class list; starting experience |
| Procedures | Player: choose, qualify, train, unlock. GM: approve entry and transitions |
| Examples and tests | One martial, one ability-using and one classless character on equal budgets; class plus occupation without double grants; entry during play with no new creation points; lost class obligation keeps learned skills |
| Owner decisions | 10 (class budget). RD-010 numbers need approval inside the package |
| Readiness | **Partly specified.** Proposed file: `Classes and Specializations.md` |

### E03. Talents, traits, advantages and disadvantages

| Point | Assessment |
|---|---|
| Approved scope | Title; F07 stage 13; one grounded primary advantage at creation; F07A prompts carry no modifiers |
| Research | FEX-05 and FEX-11 (the framework). RD-005 (25-field ability record, five activation types), RD-011 (action exceptions), RD-012 (12 balance dimensions), RD-014, RD-019 and RD-021. These rules are shared by E04 to E09 and E15 |
| Reusable mechanics | F10 training and credentials; F11 action budget; competency unlocks (U06-10); F28A Resolve as an existing optional reward |
| Missing | The implemented framework itself; the difference between a trait, talent, advantage and ability; acquisition cost; any disadvantage rule |
| Dependencies | None. Supplies E02, E04 to E09, E15 and E16 |
| Configuration | Whether talents or disadvantages are used; permitted categories |
| Procedures | Player: acquire, note on sheet, activate. GM: check gates and interactions. Designer: write a complete record |
| Examples and tests | One ability of each activation type; reaction already spent; duplicate acquisition; lost prerequisite and restoration; two similar effects; a non-magical game using talents only |
| Owner decisions | 3 (framework here), 11 (disadvantages) |
| Readiness | **Strong.** Start in wave 1, framework first. Proposed file: `Abilities and Talents.md`, with an ability template |

### E04. Magic and spellcasting

| Point | Assessment |
|---|---|
| Approved scope | Title. The Roadmap adds that the Foundation says how a spell is learned, cast, resisted and resolved, and each game says which spells exist |
| Research | FEX-06 to 08 and FEX-14. RD-013 (12 rules for paradigms), RD-014 (counteracting), RD-021 (maintenance), topics R25 and R53, RD-031 area 12 |
| Reusable mechanics | D100 checks; F12 attack, harm and area effects; F10 learning; F13 Stamina; F17 components; RDA for uncounted materials; F15 investigation limits |
| Missing | Paradigm record; casting procedure step by step; magical skills; spell learning units; resistance procedure; the choice of cost; magical movement; bounded improvised magic |
| Dependencies | E03 framework; E01 resistance rule |
| Configuration | Paradigms in use, access, permitted effects, cost type, whether improvisation is allowed |
| Procedures | Player: qualify, learn, cast, maintain, end. GM: check permission, resistance, consequences |
| Examples and tests | RD-013's list: no magic, one paradigm, two paradigms sharing and not sharing costs, interrupted casting, cross-training. Add harm, protection, healing (HP only, injury remains) and information effects |
| Owner decisions | 3 (supernatural travel placement), 4 (numbers) |
| Readiness | **Strong.** Proposed file: `Magic.md` |

### E05. Rituals and enchantment

| Point | Assessment |
|---|---|
| Approved scope | Title; Crafting §9 (enchantment, runes, scrolls, artifacts; workmanship and magical power stay separate); Inventory §10 |
| Research | FEX-09 and FEX-10. RD-020 (13 rules for rituals); RD-003 part D gives an illustrative enchantment integration; RD-031 area 12 |
| Reusable mechanics | UPT stages, danger tracker and its ritual example; R02 assistance; F21 recipes, labor and workmanship; F17 item records |
| Missing | Ritual record; enchantment record, capacity and limits per item; charges and recharge; stored spells; breaking, transferring and identifying enchantments |
| Dependencies | E04-M1. E16-M1 sets item limits before enchantment is developed (E05-M2). Rituals (E05-M1) do not wait for E16 |
| Configuration | Whether rituals or enchantment exist, materials, places, who may lead |
| Procedures | Player: lead, assist, supply. GM: set size, interval, interruption and consequence before work starts |
| Examples and tests | Solo ritual, group ritual, lost leader, missing component, danger completing first; superior sword without magic; ordinary sword with magic; no second crafting roll for the same work |
| Owner decisions | None before start; enchantment limits need approval inside the package |
| Readiness | **Strong** for rituals, partial for enchantment. Proposed file: `Rituals and Enchantment.md` |

### E06. Divine and supernatural abilities

| Point | Assessment |
|---|---|
| Approved scope | Title; Injuries §5 divine healing and §10 optional resurrection; Inventory sacred relics |
| Research | RD-030 (FEX-41) section 4: gaining, keeping, losing and restoring powers, intervention, optional favor. RD-013, RD-019; RD-031 areas 14 and 15 |
| Reusable mechanics | E03 and E04 rules; F16 obligations; F23 institutions; F11 calendars |
| Missing | Granted-power record; suspension and restoration procedure; intervention procedure; supernatural abilities that are neither magic nor divine |
| Dependencies | E03, E04. Works with the religion ruleset but must not need it |
| Configuration | Whether divine power exists; whether it needs belief, office or a vow; intervention on or off |
| Procedures | Player: use a granted power, keep terms, restore access. GM: apply stated terms, never judge morality |
| Examples and tests | Devout character with no power; empowered character with no religion; suspended power keeps training; intervention switched off; nonmagical religion |
| Owner decisions | 12 (divine favor and devotion), 13 (continued existence) |
| Readiness | **Partly specified.** Proposed file: `Divine and Supernatural Abilities.md` |

### E07. Psychic abilities

| Point | Assessment |
|---|---|
| Approved scope | Title; Combat §9 psychic combat; Social §11 telepathy; Psychology §7 (mind control and psychic affliction kept apart from stress) |
| Research | FEX-15. No decision of its own. RD-012 uses psychic perception as an example. RD-005, RD-014, RD-019 and RD-021 apply; RD-031 area 15 |
| Reusable mechanics | E03 and E04; Willpower and Resilience; F14 pressure; F15 evidence levels; opposed checks |
| Missing | Nearly everything specific: contact, range without sight, consent, mental resistance, reading versus influence, lasting effects, limits against player characters |
| Dependencies | E03, E04 |
| Configuration | Whether it exists; whether it counts as magic for counteracting; permitted effect categories |
| Procedures | Player: activate, resist, end. GM: state what is learned and how reliable it is |
| Examples and tests | Willing contact; resisted reading; false impression; influence that never takes over a player's choices; no second mental health pool; psychic and magic used together |
| Owner decisions | None before start. RD-013 already allows it to be treated as another paradigm |
| Readiness | **Least specified**, but small: E04 supplies the structure. Proposed file: `Psychic Abilities.md` |

### E08. Summoning and transformation

| Point | Assessment |
|---|---|
| Approved scope | Title; Roadmap Phase 2 breadth |
| Research | FEX-12 and FEX-13. RD-015 (14 rules) and RD-016 (14 rules), RD-031 area 14 |
| Reusable mechanics | NPC records and tiers; F23A command limit; F11 own turn for each helper; F13 state carried through change |
| Missing | Entity contract; compact form record; limits on number and duration; reanimation; which HP result applies when a form changes the maximum |
| Dependencies | E01, E03, E10. E04 for magical methods only |
| Configuration | Which methods exist, autonomy, consent, persistence, permitted forms |
| Procedures | Player: call, direct, dismiss, change, revert. GM: run autonomous entities, apply loss of control |
| Examples and tests | RD-015's and RD-016's lists. Most important: changing form and back never heals, repeated summoning never resupplies, summoned beings never give free actions |
| Owner decisions | 13 (continued existence), 14 (one control limit) |
| Readiness | **Strong.** Proposed file: `Summoning and Transformation.md` |

### E09. Alchemy, curses and corruption

| Point | Assessment |
|---|---|
| Approved scope | Title; Crafting §9; Inventory §10 (potions, cursed artifacts); Psychology §7 (corruption is a separate module, never ordinary mental illness) |
| Research | FEX-16. RD-031 area 13 (alchemy, full procedure); topic R27 (afflictions: future supernatural afflictions extend the existing record); RD-014 |
| Reusable mechanics | F21 recipes and quality; F17 stock; F20A and F13 affliction and exposure; F14 for ordinary dread only |
| Missing | Substance record and shelf life; curse record (trigger, terms, removal); corruption procedure: what causes it, what it does, how it ends |
| Dependencies | E03, E16; E04 or E06 only for magical removal |
| Configuration | Mundane, industrial or magical substances; curses on or off; corruption on or off |
| Procedures | Player: prepare, use, resist, seek removal. GM: state terms, avoid duplicate penalties |
| Examples and tests | Non-magical remedy; HP restored but injury kept; one item consumed once; a curse removed by its terms; corruption and stress from one event not both charged; corruption never forces a player's choice |
| Owner decisions | Whether corruption is tracked (see section 7, item 9) is settled inside the package |
| Readiness | **Partly specified.** Alchemy can start after E16. Proposed file: `Alchemy, Curses and Corruption.md` |

### E10. Creature and adversary creation

| Point | Assessment |
|---|---|
| Approved scope | Title; Roadmap breadth (natural weapons, resistances, swarms, elites, behavior) |
| Research | FEX-04 (scaling above 100) and FEX-21 (construct records). RD-004 topics R43 to R47: three record tiers, nine roles, grouping, event-driven morale, nonlethal defeat |
| Reusable mechanics | GM-05A quick builds, 12 archetypes, AN-01 to 12 animals, F12C groups, F06 formulas |
| Missing | Building outside 15 to 80 attributes; large and very large creatures; swarms; special abilities; strong single opponents that do not gain extra turns; morale procedure |
| Dependencies | E01 physiology; E03 for special abilities |
| Configuration | Creature catalogue, natural and supernatural limits, morale exceptions |
| Procedures | GM: concept, tier, size, capabilities, behavior, withdrawal. Players see only observable facts |
| Examples and tests | Existing builds unchanged; one tiny, one very large, one swarm, one construct, one leader with followers; group split keeps injuries; the durability table in section 7 |
| Owner decisions | 6 and 7 |
| Readiness | **Strong** within current limits. Proposed location: extend `Game Master/NPCs.md`; add a creature template |

### E11. Mounts, familiars and companions

| Point | Assessment |
|---|---|
| Approved scope | Title; Travel §6 lists what future mount profiles must contain; CF-024 removed the horses-only rule |
| Research | RD-024 (transport and mount records); RD-031 area 16 (husbandry); topic R68 complete; FEX-25 |
| Reusable mechanics | F19A gaits, stamina, load, feed; F23A helpers and loyalty; F20A herds; F22 housing |
| Missing | Non-horse mounts; flying and swimming mounts; training an animal; familiars and their link; companions that improve; bonding |
| Dependencies | E10; shared control rule with E08 |
| Configuration | Which animals can be ridden, whether familiars exist, breeding on or off |
| Procedures | Player: acquire, train, ride, direct, care. GM: run its judgment and limits |
| Examples and tests | Horse results unchanged; one flying mount; exhausted mount; herd animal becoming a companion without being counted twice; familiar loss; animal training never uses the player's training record |
| Owner decisions | 14 |
| Readiness | **Partly specified.** Proposed file: `Mounts and Companions.md`, with F19A still owning travel |

### E12. Mounted, aerial, naval and vehicle combat

| Point | Assessment |
|---|---|
| Approved scope | Title; Combat §9; module table row E12-COMBAT, "no rule exists" |
| Research | FEX-26 to 30. RD-024; RD-022 (fuel and operator kept apart); topic R41 (positions without maps) |
| Reusable mechanics | F12B vehicle combat, Hull, ramming and pursuit timing; F19E aircraft and ships; F12 chases; mounted combat line in F19A §4 |
| Missing | Joint turn of rider and mount; falling; height and depth in words; boarding; crew stations; large ships beyond Hull 20; spacecraft; underwater and weightless fighting |
| Dependencies | Part a: E11-M1 and E16-M1. Part b: E01-M1 and E14-M1 (zero-gravity movement belongs to advanced technology, Time and Actions §4). Part c: parts a and b and the E14-M1 technology provisions; automated vessels also wait for E14-M2 |
| Configuration | Which modes exist; detailed or simple crews |
| Procedures | Player: act as rider, driver, gunner or crew. GM: set feasible speeds and positions |
| Examples and tests | Car chase results unchanged; mounted charge; aerial pursuit; boarding; sinking without automatic deaths; a crew that never multiplies vehicle actions; no map needed |
| Owner decisions | 15 (F19A values), 3 (underwater and weightless placement) |
| Readiness | **Partly specified, and larger than its title.** Three internal parts, with no new ids: (a) mounted and vehicle combat; (b) environment profiles for water, air, vacuum and zero gravity (FEX-26, 27, 29); (c) large vessels and spacecraft after E14 (FEX-28, 30). Extend `Combat.md` F12B and Travel and Environment |

### E13. Mass combat and siege warfare

| Point | Assessment |
|---|---|
| Approved scope | Title; module row E13-MASS; F12C states that no mass combat system is authorized |
| Research | FEX-31. RD-031 area 17 (siege coverage and limits); RD-004 grouping |
| Reusable mechanics | F12C force ratings; F22 fortifications; F20 supply; F23 projects; F24 events; UPT |
| Missing | Any battle procedure above one clash; force quality and equipment; fortification damage; blockade; losses and recovery; how characters change the outcome |
| Dependencies | E10, E12, E16; E04 for magic at scale |
| Configuration | Force scale, whether sieges matter, equipment by profile |
| Procedures | Player: lead, or act in decisive scenes. GM: set objectives, resolve clashes, apply losses once |
| Examples and tests | A small battle with character scenes; a relieved siege; negotiated surrender; supply shortage recorded once; characters never averaged into a force; no grid |
| Owner decisions | 16 |
| Readiness | **Least specified.** Proposed file: `Mass Conflict and Sieges.md` (GM procedures in Game Master) |

### E14. Technology levels and advanced technology

| Point | Assessment |
|---|---|
| Approved scope | Title; Inventory §9 (what decides availability); Combat §5 energy shields; Time §4 weightless movement |
| Research | RD-018, RD-022; topic R64; RD-031 areas 8 and 12; FEX-20 to 24 |
| Reusable mechanics | Technology and supply domain in Campaign Profiles; F17D availability codes; RDA stock; F15B systems; F20 hazards; F21 production |
| Missing | Meaning of a technology level; device record; power sources and shared reserves; automation and remote operation; communications technology; exotic harm; robots and AI as records (FEX-21, 22); virtual scenes (FEX-23); protective fields (FEX-20); device-assisted checks (FEX-24) |
| Dependencies | E16; E01 for resistance |
| Configuration | Levels used, mixed levels by region, devices that exist |
| Procedures | Player: operate, supply, repair. GM: decide what exists, separately from what is in stock |
| Examples and tests | One-level and mixed-level games; depleted but undamaged device; one generator, three devices, one reserve; no level at all |
| Owner decisions | None before start. A level must describe what exists and never override the separate availability and economy settings (CF-044) |
| Readiness | **Least specified, and wider than its title.** Two internal milestones, with no new ids: E14-M1 (technology levels, device record, power and shared reserves) and E14-M2 (robots and AI as records, virtual scenes, protective fields, device-assisted checks). Proposed file: `Technology.md` |

### E15. Cybernetics and augmentation

| Point | Assessment |
|---|---|
| Approved scope | Title; Attributes §4; Injuries §9 prosthetics and §10 cloning and consciousness transfer; Inventory §10 implants |
| Research | FEX-18 and FEX-19. RD-022 (powered prosthesis example), RD-019; RD-031 areas 14 and 15 |
| Reusable mechanics | Base and Modifier recording; F13 care and recovery; F17 records; E03 gates |
| Missing | Installation and removal; compatibility; limits on amount; upkeep; failure; natural versus augmented ability; non-electronic augmentation, such as biological or magical |
| Dependencies | E01, E03, E14, E16 |
| Configuration | Types allowed, limits, legal status |
| Procedures | Player: obtain, install, recover, maintain. GM: check compatibility and access |
| Examples and tests | Prosthesis that restores and adds nothing; enhancement; unpowered implant; removal keeps learned skill; no "humanity" score, since the approved rules allow no morality or sanity pool |
| Owner decisions | 13 (consciousness transfer) |
| Readiness | **Least specified**, but small once E03 and E14 exist. Proposed file: `Augmentation.md` |

### E16. Equipment creation and balancing

| Point | Assessment |
|---|---|
| Approved scope | Title; standard weapon record (Combat §4), equipment record (Inventory §3), recipe record (Crafting §5); U08-18 requires explicit balancing |
| Research | RD-022; topics R60 to R64; RD-031 area 12 |
| Reusable mechanics | F12A weapon and armor values; four harm profiles; armor 0 to 3; F21 workmanship; condition states |
| Missing | Method for creating a balanced item; shields; property list with values; item modification; materials; durability (1 to 5 is Proposed only) |
| Dependencies | E01 harm and resistance rule; E03 for item abilities |
| Configuration | Catalogue, prices, availability, which properties exist |
| Procedures | Designer: concept, profile, properties, check against F12A, approve. Player: modify and maintain |
| Examples and tests | Every F12A entry can be rebuilt with the method; shield with and without a reaction; over-strong item rejected; workmanship gives no automatic bonus |
| Owner decisions | 6. The durability scale is approved or dropped inside the package |
| Readiness | **Partly specified.** Part 1 (E16-M1: method, item limits, shields, records) comes first and precedes enchantment development. Part 2 (E16-M2: advanced equipment and enchantment integration) follows E05-M2 and E14-M1. Proposed file: `Equipment Design.md` |

### E17. Encounter generation and threat assessment

| Point | Assessment |
|---|---|
| Approved scope | Title; CF-078 assigns the recovered durability guidance here for evaluation |
| Research | RD-004 topics R46 to R49: complications, retreat, six threat dimensions, five threat levels, no challenge rating; RD-006 |
| Reusable mechanics | GM-02 questions and warnings; GM-02A budget and tables; F19C hazards; UPT danger tracker |
| Missing | One threat vocabulary; how groups, special abilities, large creatures and vehicles count; morale at the table; an encounter template |
| Dependencies | E10 for the main version; a final check after every package that adds a capability |
| Configuration | Tone, frequency, encounter tables |
| Procedures | GM: purpose, circumstances, dimensions, warning, complications, exits. Players: learn danger through observation |
| Examples and tests | Existing GM-02A examples give the same result; one creature with special abilities; noncombat encounter; overwhelming threat with warning; no modifier from a threat label |
| Owner decisions | 17 (threat words), 18 (durability guidance) |
| Readiness | **Strong.** Extend `Game Master Rules.md` |

### E18. Adventure, dungeon and campaign design

| Point | Assessment |
|---|---|
| Approved scope | Title; Travel §9 (location framework named, dungeon generation left to Phase 2); Roadmap breadth |
| Research | Topics R69, R70, R82 and R85; RD-017 (retrospective preparation, off by default); RD-004 topic R48; PL-001 stays in Phase 4 |
| Reusable mechanics | U20 campaign management, GM-16 Session Zero, F19C.1 hidden obstacles, F19D exploration, F15 clues, F24 world list, adventure template |
| Missing | Location record and generation; puzzles; treasure and rewards; adventure structure; campaign arcs; one complete example of each |
| Dependencies | E17; benefits from all |
| Configuration | Structure, reward style, use of generation tables |
| Procedures | GM: build a location, place clues, hazards and rewards, connect to the world list |
| Examples and tests | One location in three genres; no essential clue behind a single roll; rewards are real recorded assets, not experience points; no map required |
| Owner decisions | 3 (placement of traps, puzzles and treasure) |
| Readiness | **Partly specified.** Last package. Extend `Campaign Management.md`; add location and encounter templates |

## 5. Deliverable C: Research and FEX coverage

The five kinds of placement are the ones in the assignment brief, plus "remains open":

- **E package:** developed inside E01 to E18.
- **Satisfied:** an accepted rule already does this. Only a check is needed.
- **Extension:** adds to an existing accepted ruleset, on the supplementary track (Decision 2).
- **Module:** a separate optional ruleset.
- **Game setting:** supplied by each derived game.

### Approved research decisions

| Decision | Subject | Placement | Status today |
|---|---|---|---|
| RD-003 | Complexity ratings, index, integration guide | Extension; every package adds its own index rows | Partly implemented. Core or optional labels for individual rules are outstanding |
| RD-004 | NPCs and encounters (topics R43 to R49) | E10 (R43 to R47), E17 (R46 to R49), E18 (R48) | Design only |
| RD-005 | Ability record | E03 framework | Design only |
| RD-006 | Hazard records (R71, R72) | E17, with the hazard template | Mechanics satisfied by F19C; the record format is outstanding |
| RD-007 | 62 automatic dispositions | See the topic table below | Audit outstanding |
| RD-008 | Emergency exertion (R24) | Extension of F13, optional and off | Costs need approval |
| RD-009 | Injury feedback (R29) | Satisfied | Playtest only |
| RD-010 | Starting experience (R32) | E02 | Budgets need approval |
| RD-011 | Action exceptions (R42) | E03 framework | Design only |
| RD-012 | Ability balance (R52) | E03 framework, applied by E04 to E09, E14 and E15 | Design only |
| RD-013 | Magic paradigms (R53) | E04 | Design only |
| RD-014 | Counteracting (R55) | E03 framework, first used by E04 | Design only |
| RD-015 | Summoning and binding (R56) | E08 | Design only |
| RD-016 | Transformation (R57) | E08, using E01 | Design only |
| RD-017 | Retrospective preparation (R83) | E18, as an optional procedure, off by default | Design only |
| RD-018 | Availability by genre (R40) | Extension of Campaign Profiles, in wave 1 | Design only |
| RD-019 | Ability access (R59) | E03 framework | Design only |
| RD-020 | Rituals (R54) | E05 | Design only |
| RD-021 | Maintenance and interruption (R58) | E03 framework | Design only |
| RD-022 | Operator and equipment resources (R62) | E14, applied by E12, E15 and E16 | Design only |
| RD-023 | Relationships and obligations (R38) | Extension of F16 and F23 | Design only |
| RD-024 | Transport and mount records (R67) | E11 and E12 | Design only |
| RD-025 to RD-029 | Combat aids, onboarding, reference layout, GM toolkit, accessible paper (R50, R81, R84, R86, R87) | Phase 4, unchanged | Deferred by the owner |
| RD-030 | FEX-41 religion | Module, plus E06 for divine power | Design only |
| RD-031 | Twenty supplementary areas | See below | Design only |

No section is labelled RD-001 or RD-002. The research file's first three chapters (resource depletion and availability, the availability tables, and universal progress tracking) are implemented, and the file refers to them only inside the ranges "RD-001 to 006" and "RD-001 to 029". This plan assigns no RD identifier to those chapters and leaves them intact. The numbering discrepancy is recorded separately as IS-011 and needs documentary evidence or an owner ruling.

### The twenty RD-031 areas

"Owner approval" lists only what RD-031 itself reserves for the owner. The full required coverage in RD-031 stays in force for every area; this table places it and does not replace it.

| Area | Placement | Existing owner | What is genuinely missing | Owner approval |
|---|---|---|---|---|
| 1 Law, justice, governance | Extension | F16A, F16B, F23, F24 | Civil disputes, overlapping jurisdiction, hearings and appeals, offices and succession, pardons | Any new threshold |
| 2 Culture, customs, status | Extension; records are a game setting | F16, F07B | Familiarity and etiquette procedure; status and privilege record | None foreseen |
| 3 Family, kinship, inheritance | Extension | F07A, F22E, F18 | Guardianship, wills, contested claims, heirs kept separate from successor characters | None foreseen |
| 4 Organizations, guilds | Extension | F23, F23A, F10 | Admission, membership, rank, discipline, departure | Any link between standing and rank |
| 5 Education | Extension | F10, F22F | Admission, enrolment, recognition between institutions | None foreseen |
| 6 Diplomacy | Extension | F16, F19D, F23, F24 | Authority to negotiate and ratify, treaty record, breach | None foreseen |
| 7 Aging and life stages | **E01** | F07A | Mapping for other lifespans; non-aging beings | Decision 9 |
| 8 Information networks | Extension; advanced technology in **E14** | F15, F24 | Channel record; lost, altered and misread messages | None foreseen |
| 9 Reputation and fame | Extension; mostly satisfied | F16, F16B, F23 | Recognition kept apart from attitude; aliases | None foreseen |
| 10 Recreation, competition | Extension; mostly satisfied | F19D §§6 and 7 | Entry rules, multi-round events, wagers | Any new scoring |
| 11 Disasters, displacement | Extension | F19C, F20, F22, F24, RDA | Evacuation, reception and return as linked records | None foreseen |
| 12 Research, innovation | Extension; special cases in **E04, E05, E09, E14, E16** | F19D §2, F15, UPT, F21 | The step from finding to prototype to accepted item | New capabilities one by one |
| 13 Alchemy | **E09** | F21, F17 | Substance record, shelf life, interactions | Effects and strengths |
| 14 Death and continued existence | **E08** owns the shared contract; **E01, E06, E09, E14, E15** supply methods | F13, F07A | Everything beyond ordinary death | Decision 13 |
| 15 Dreams, altered states | Module; methods from **E06, E07, E09, E14, E15** | F14, F25, F15 | Entry, exit, time and what carries over | Any lasting effect |
| 16 Animal husbandry | Extension; companions and training in **E11**, creatures in **E10**, species in **E01** | F20A, F19A | Animal training, breeding option, herd to individual | Yields and training needs |
| 17 Siege warfare | **E13** | F12C, F22, F20 | Fortification damage, blockade, relief | Decision 16 and all values |
| 18 Commercial enterprises | Extension; mostly satisfied | F22A to F22G, F18 | One procedure joining existing parts | Any economic number |
| 19 Infrastructure, utilities | Extension | F22F, F22, F24 | Networks, dependencies, communications, waste (section 6, finding 8) | New capacity figures |
| 20 Sanctions | Extension | F16A, F18, RDA, F23 | Sanction record: scope, enforcement, exceptions, end | None foreseen |

**Result:** three areas belong wholly to E packages (7, 13, 17), one is shared among them (14), one is a separate module (15), and fifteen extend accepted rules. Six of those fifteen also have a part inside an E package (8, 12, 16) or are mostly satisfied already (9, 10, 18).

### Dependencies and acceptance for the twenty areas

Every area also meets RD-031's seven acceptance conditions: a complete route when selected, no burden when disabled, one profile and several, one authoritative state, references that resolve, desk checks recorded apart from independent verification and playtesting, and printable aids without software or a grid.

| Area | Depends on | First acceptance test |
|---|---|---|
| 1 Law | F16A, F16B; area 4 for offices | A dispute between two jurisdictions is settled once, with no second court engine |
| 2 Culture | F07B | Culture is never derived from species; one custom change needs one record |
| 3 Family | Areas 1 and 7; F22E | An heir and a successor character stay separate; property conserved |
| 4 Organizations | F23, F23A | Join, rank, discipline and leave, all on the one standing scale |
| 5 Education | Area 4; F10 | Enrolment credit is counted once with F10 |
| 6 Diplomacy | Areas 1 and 4; F24 | A treaty is ratified, then breached |
| 7 Aging | E01 | A long-lived and a non-aging species run a whole campaign with no extra record |
| 8 Information networks | F15, F24; E14 | A message is lost or altered, with no software |
| 9 Reputation | F16, F16B | Fame, attitude and an alias stay separate |
| 10 Recreation | F19D §§6 and 7 | A multi-round contest with wagers and no new die |
| 11 Disasters | F24, F19C; area 19 | Evacuation and return, with shelter counted once |
| 12 Research | F19D §2, UPT; E16 | Discovery, prototype and accepted item, each hour used once |
| 13 Alchemy | E09, F21 | A remedy restores HP but leaves injury; one item consumed once |
| 14 Death | E08; E01, E06, E09, E14, E15 | One contract; each method states identity, consent and cost |
| 15 Dreams | E06, E07, E09, E14, E15 | Shares one alternate-scene contract with FEX-23 |
| 16 Husbandry | E10, E11; F20A | A herd animal becomes a companion without double counting |
| 17 Siege | E13 | A siege is relieved or ends in surrender; supply counted once |
| 18 Commercial | F22A to F22G, F18 | One business runs end to end with no double counting |
| 19 Infrastructure | F22F; area 11 | A utility chain fails and is repaired; communications work as a service |
| 20 Sanctions | F16A, F18, RDA | A sanction states scope, enforcement, exceptions and end |

### FEX-01 to FEX-40, entry by entry

The owner supplied the register on 24 December. It gives each entry an id, a category and a title. The scope behind each title comes from RD-003 to RD-031 and the Roadmap, so those are the sources used here. None of the 40 needs a package of its own. **One is mostly satisfied, 30 belong to E packages (some shared), three go to the supplementary track and six are closing work.** E02, E06 (apart from FEX-41), E16, E17 and E18 own no register entry; the Roadmap and the research decisions cover them.

| FEX | Title | Placement | Exists today | Depends on | Acceptance |
|---|---|---|---|---|---|
| 01 | Universal setting and module profiles | Mostly satisfied. Extension of Campaign Profiles, finished in wave 1 | Campaign Profiles, Catalogue Interfaces, module table, six presets (CF-031 to 036, CF-044) | RD-018; Character Sheet Architecture | RD-018's list: a disabled module has no effect; a missing dependency is refused; an unavailable entry cannot be acquired; qualifications survive a profile change; one profile and several both work |
| 02 | Generic playable species framework | E01 | Hooks only: Attributes §4, F07A | E01 decisions D01 to D08 | Human reference unchanged; a no-species game; one non-human profile |
| 03 | Nonhuman physiology, senses and natural abilities | E01 | Survival §11 needs; Time and Actions §4 flight row | E01 D09, D11, D13; E03 for abilities | Needs changed or not applicable; senses; a natural attack that adds no action |
| 04 | Creature size and extraordinary attribute scaling | Split. Size in E01; scaling above 100 in E10 | U02-06 allows exceptional ceilings; GM-05A stops at 15 to 80 | E01 D12; Decision 7 | One very large creature; skill targets still 1 to 99; Health formula unchanged |
| 05 | Extraordinary abilities and special effects | E03 framework | Design approved (RD-005); nothing implemented | None | 25-field record; five activation types; access gates; a game with no magic |
| 06 | Magic and spellcasting | E04 | Design only (RD-013) | E03 | RD-013's test list |
| 07 | Magical learning and advancement | E04, using F10 | F10 learning rules | E03; F10 | Learning credited once; no second advancement ledger |
| 08 | Magical resources and casting limitations | E04 | RDA, F13 Stamina, F17 stock | E03 (RD-012 balance); Decision 4 | A cost chosen per paradigm; no mandatory pool |
| 09 | Ritual magic | E05 | UPT; assistance rule | E04 | RD-020's test list |
| 10 | Enchantment and magical item creation | E05, with E16 | Crafting §9; Inventory §10 | E04; E16-M1 | One limit per item; workmanship never adds power |
| 11 | Sustained effects, dispelling and counterspells | E03 framework, used by E04 to E09 | None | E03 | RD-014 and RD-021 test lists |
| 12 | Summoning and binding | E08 | None | E01, E03, E10 | RD-015's test list; no free actions |
| 13 | Transformation and shapeshifting | E08 | None | E01 | RD-016's test list; changing form never heals |
| 14 | Alternate planes and dimensional travel | E04 for the ability; transport record in Travel and Environment; locations in E18 | Travel table row; direction approved in U14-15, mechanics not developed | RD-024; E04; E18 | Passage with and without the ability; arrival hazards; return; no map |
| 15 | Psychic and psionic abilities | E07 | None | E03, E04 | E07's tests |
| 16 | Supernatural corruption and exposure | E09; exposure through the hazard record | Psychology §7 keeps it apart from stress; F19C hazards | E03; RD-006 | Exposure counted once; never forces a player's choice; optional |
| 17 | Extraordinary resistance, immunity and vulnerability | Shared. E01 owns the single rule; E04, E14 and E16 apply it | Armor 0 to 3, cap 3 (Combat §5) | E01 decision D10 | Nothing stacks past 3; immunity only where an exposure cannot arise **[Reconciled with E01-D10 and E03-D11 (CF-163): harm protection from every source counts inside the cap of 3 and nothing stacks past 3; resistance checks decide whether an effect affects a target, and the cap is not applied to them; exceptional immunity is also allowed through a specifically approved module or profile, with no unrestricted stacking, no additional numerical value and no duplicate resistance system. The wording "immunity only where an exposure cannot arise" is retained above for traceability and is not the complete rule.]** |
| 18 | Cybernetics and body augmentation | E15 | Prosthetics (Injuries §9); Inventory §10 | E01, E03, E14 | E15's tests |
| 19 | Implant compatibility, condition and maintenance | E15, with F21 repair | None | E14, E16 | An incompatible pair refused; upkeep counted once |
| 20 | Advanced protective fields and energy shields | E14 defines; E16 balances | Combat table row "future technology module" | E01 cap; E16 | A shield plus armor never exceeds 3 |
| 21 | Robotics and autonomous constructs | E14 device record; E10 creature record; E08 control rule | GM-05A archetypes | E08, E10, E14 | A construct acts on its own turn; one control limit |
| 22 | Artificial intelligence | E14, using E10 NPC records | None | E10, E14 | An AI is an NPC or a device; no sanity or humanity pool |
| 23 | Virtual environments and digital encounters | E14, sharing one alternate-scene contract with dreams (RD-031 area 15) | F15B abstract technology intrusion | E14; area 15 | Entry, exit, time and what carries over; no software |
| 24 | Technology-assisted skills | E14 with E16 | Favorable and assistance modifiers in Resolution | E16 | A device effect is never counted twice |
| 25 | Exotic and supernatural mounts | E11 | F19A (horse values) | E08, E10 | RD-024's test list; a flying mount |
| 26 | Underwater exploration and encounters | E12 part b (environments) | Aquatic hazard category; water transport | E01 breathing; RD-006 | Submersion; a fight with no grid |
| 27 | Aerial exploration and encounters | E12 part b | F19E aircraft | E01 flight; E11 | Pursuit; a fall |
| 28 | Space travel and spacecraft | E12 part c, after E14 | Travel row; "development provision" | E14; hazard profiles | A journey; vacuum exposure |
| 29 | Zero-gravity and extraterrestrial environments | E12 part b, with hazard profiles | Time and Actions §4 row; Survival category needs approved profiles | E01, E14 | Movement and exposure without a grid |
| 30 | Large vessel and capital ship operations | E12 part c; fleet clashes in E13 | F12B Hull up to 20 | E13, E14 | Crew stations; ship sections |
| 31 | Mass combat and strategic warfare | E13 | F12C force clashes; "no mass combat system is authorized" | E10, E12, E16; Decision 16 | E13's tests |
| 32 | Optional randomized lifepath generation | Supplementary, personal life group; extends F07A and Character Creation | Random generation of attributes only; F07A prompts | E01, E02, E03 | Procedure only; no modifier unless the owner approves one; off by default |
| 33 | Active and reserve character rotation | Supplementary; extends Campaign Management and F07A | Withdrawal and retirement exist; no reserve roster | Character Sheet Architecture; F10 | A reserve character gains no training or standing on its own; one record per character |
| 34 | Significant personal connections | Supplementary (RD-023) | F10A connections; F16 standing; F23A | RD-023 | RD-023's test list |
| 35 | Construction labor, costs and time calibration | Closing: calibration | Construction rates are provisional adjustable defaults (DR-06 to DR-08) | Human playtesting | Owner approval of each changed value; no rate changed before then |
| 36 | Economic balance, wages and property valuation | Closing: calibration | F18A approved working; F22G and F18B terms Proposed | FEX-35; playtesting | Nothing in F18B or F22G ratified by other work |
| 37 | Optional property maintenance approval | Closing: owner review of F22C | Mixed labels; see below | One batch with FEX-38 | Each part of F22C classified once by the owner |
| 38 | Reconcile outdated Proposed and Approved classifications | Closing: documentation | Examples below | RD-007; R39 classification | No label contradicts its owning section |
| 39 | Replace references to unavailable Blackbox-specific catalogues with appropriate setting references | Closing: documentation and verification | IS-001, IS-002 and IS-006 remediated; Catalogue Interfaces | Independent verification | One derived game resolves every cited key, or applies the rule without its optional alternative |
| 40 | Complete human playtesting and mechanical balance validation | Closing: playtesting | No human playtest recorded (Validation/Playtesting) | Everything else | Section 10, milestones 3 and 4 |

**FEX-37 and FEX-38 examples.** Property and Facilities lines 231 to 233 say the backlog model was approved (DR-05, Option B) and, two lines later, that the backlog procedure is "Proposed and awaiting approval". Game Foundations lines 770 and 773 still list F22C's backlog and F22F as Proposed, while Property and Facilities line 382 says F22F's framework was approved (DR-10, Option B) and also "not canonical". The one-step-a-year cap and the household rule in F22C §5 are Proposed. Recommended: one owner review of F22B to F22H that relabels without changing any number. Registered as IS-021.

**FEX-39 state.** The 139 equipment ids the rules cite now all have a row, and the three catalogues sit in the archive as source-game reference. About 170 citations in active rules still use that game's catalogue keys (DZ, SL and CO families). Catalogue Interfaces says a derived game maps them to its own records. What is missing is independent verification, which the register lists as pending for IS-001 to IS-005 and IS-007 to IS-010.

### FEX-41: all seventeen components

FEX-41 is a separate module, developed in three layers. Layers 1 and 2 go to the supplementary track and layer 3 to E06.

| Components | Placement | Uses |
|---|---|---|
| Belief systems; doctrine and tenets; religious affiliation; religious knowledge | Module, layer 1 | F07A, F09, F10. No check for belief |
| Worship and devotion; ceremonies; sacred locations; religious calendars | Module, layer 1 | F11, F22, F24; E05 only when a ceremony has power |
| Institutions; hierarchy; religious standing; religious conflict | Module, layer 2 | F16, F23, F23A, and area 4 above |
| Oaths and vows | Module, layer 2; E06 when a vow grants power | F16 obligations, RD-023 |
| Deities and pantheons; divine intervention; divine abilities | Layer 3, developed with E06 | E03, E04 |
| Sacred objects | F17; E05 and E16 when enchanted | F21 |

The settled limits remain: no Faith attribute, no morality score, religious authority and divine power never imply each other, and nonmagical games can use layers 1 and 2 alone.

### All 88 research topics

| Placement | Topics |
|---|---|
| Implemented; keep | R11, R12, R14, R15, R16, R17, R18, R19, R20, R21 |
| Complete; keep | R68, R76, R77, R78 |
| Shared ability framework (E03) | R05, R10, R25, R42, R51, R52, R55, R58, R59 |
| Checked against the core rules once, in wave 1 | R01, R02, R03, R04, R06, R07, R08, R09, R13, R22, R23, R26, R28, R29, R40 |
| E01 | R36, R73 |
| E02 | R30, R31, R32, R33, R34, R35 |
| E04 | R53 |
| E05 | R54 |
| E08 | R56, R57 |
| E09 | R27 |
| E10 | R43, R44, R45, R46, R47 |
| E11 and E12 | R41, R67 |
| E14 and E16 | R60, R61, R62, R63, R64 |
| E17 | R48, R49, R71, R72 |
| E18 | R69, R70, R82, R83, R85 |
| Supplementary track, extending accepted rules | R24, R37, R38, R65, R66, R74, R75, R79, R80 |
| Every package | R39, R88 |
| Phase 4 | R50, R81, R84, R86, R87 |

A placement says where a topic is checked or developed. It does not mean a new rule is needed: for many, RD-007 already says to keep the existing approach.

## 6. Deliverable D: Architecture and dependencies

### Rule ownership

The architecture is sound: one core engine, optional modules, and games that supply content. The main risk is that six E packages would each write their own version of the same rules for access, cost, duration, resistance and stacking. These owners prevent that.

| Subject | Single owner | Used by |
|---|---|---|
| What an ability is, access, activation, maintenance, stacking, counteracting | E03 framework | E02, E04 to E09, E15, E16 |
| Harm types, resistance, armor limit | F12 Combat, extended in E01 | All that cause or prevent harm |
| Bodies: size, movement, senses, needs | E01 | E08, E10, E11, E15 |
| Actions per round | F11 | All |
| Directing others | F23A, extended in E08 | E10, E11, E13 |
| Item records and limits | F17 and E16 | E05, E09, E14, E15 |
| Power, fuel and charges | F17 and RDA, extended in E14 | E12, E15, E16 |
| Extended work | UPT | E05, E09, E13, area 12 |
| Standing, membership, obligations | F16 and F23 | E02, E06, FEX-41, areas 1 to 6 |
| Danger | GM-02, extended in E17 | E10, E12, E13, E18 |

### Cross-package interactions

| Group in the assignment brief | Main risk | Resolution |
|---|---|---|
| Species, classes, talents, advancement | The same capability paid for by species, class, talent and occupation | One creation budget and one grant check (stage 17). Each grant names its source; duplicates merge at the highest level, as competencies already do |
| Magic, divine, psychic, rituals, resources | Five resource pools and five resistance rules | One framework; cost is a choice per paradigm; one resistance procedure. No pool is compulsory |
| Summoning, transformation, creatures, companions | Free turns, free healing, unlimited helpers | One control limit; own turns under F11; state carries through every change |
| Alchemy, crafting, equipment, technology | Two crafting engines; an item and its enchantment both giving the same bonus | F21 makes the object, the ability record defines its effect, E16 limits the total |
| Vehicles, tactical, mass, siege | Three damage scales that do not convert | HP for people, Hull for vehicles, ratings for forces, condition for structures. E13 defines when to change scale; harm is applied at one scale only |
| Institutions, religion, law, factions, commerce, governance | Several standing scales and membership records | F16 and F23 stay the only standing scale. Area 4 supplies membership for guilds, temples, schools and offices |
| Aging, family, inheritance, death, continuity | Heir, successor character and restored character confused; experience duplicated | F07A owns the player's next character, F22E owns property, E08 owns continued existence |
| Research, education, innovation, technology | One hour counted as study, project and invention | F10 credits learning, UPT tracks the project, F21 makes the prototype; one hour has one use |
| Encounters, threat, campaign design | Threat words becoming modifiers; two danger methods | E17 owns the words; no label changes a roll |

### Circular dependencies and how each is broken

| Loop | Break |
|---|---|
| E02 needs abilities; abilities need class access | E03-M1 defines access first. E02-M1 refers to abilities by record. Caster classes are tested in the integration pass |
| E01, E08 and E10 each need bodies and forms | E01-M1 owns bodies; E10-M1 builds creatures; E08 borrows a creature or form record. E01 follows acceptance of E03 Part 1 (E03-M1), and E03-M1 needs nothing from E01, so E01 and E03 do not depend on each other in a circle |
| E05 enchants items; E16 balances enchanted items | E16-M1 sets item limits; E05-M2 adds enchantment; E16-M2 integrates advanced equipment and enchantment |
| E08 and E11 both control creatures | The control rule is written once in E08-M1 and used by E11-M1 |
| E06 and FEX-41 | E06 needs only "a source with stated terms". Religion is one possible source |
| E12 and E13 | E12-Ma and E12-Mc finish individual vehicles and ships first; E13-M1 follows |
| E12 part c needs technology; E14 needs vehicles | E14-M1 (technology levels, devices, power) comes first; E12-Mc follows it; E14 never needs E12 |
| E14, E15 and E16 | E16-M1, then E14-M1, then E15-M1; E16-M2 follows E05-M2 and E14-M1 |
| E17 assesses what E18 builds, and everything else | E17-M1 releases a main version after E10-M1; E18-M1 follows it; E17-M2 is the final check after every capability milestone; E18-M2 comes last |

The milestone graph in section 9 contains every dependency above. It was checked by script and has no cycle.

### Nine points where accepted rules and planned packages meet

None is a reason to reopen a U package. Each is handled when the named package is authorized. They are registered as IS-012 to IS-020, in this order.

| # | Finding | Fix |
|---|---|---|
| 1 | F19A §4 contains approved mounted combat values (−10 to attack at a gallop, +10 to hit a mount), while the module table says mounted combat has no approved procedure | E12 decides (Decision 15). Until then the module table's statement stands |
| 2 | F12C still says large-scale play is "reserved for the future supplement after the initial twelve planned books", wording from the source game's publishing plan. E13 is on the Roadmap | E13 replaces that sentence (Decision 16) |
| 3 | Two approved stamina rules can apply to one animal: floor(CON / 2) for travel animals, floor((CON + WIL) / 2) for quick-build creatures | E10 states which applies to which record; E11 follows it. Horse results must not change |
| 4 | GM-02 uses Manageable, Serious and Grave. RD-004 approves Minimal, Manageable, Significant, Severe and Overwhelming | E17 (Decision 17) |
| 5 | F12C says a group's flight is the GM's call and not a roll, and F23A has no morale roll. RD-004 approves event-driven D100 morale checks | E10: the check is optional, used only when the answer is uncertain. F23A helpers keep standing as their only measure |
| 6 | Minor NPCs, and so NPC Groups, are defined as human. RD-004 expects swarms and undead groups | E10 widens eligibility and keeps the numbers |
| 7 | F23A calls every helper "a full NPC" with seven attributes. RD-004 allows shorter records, and animal records list four attributes | E10 and E11 accept a short record when the missing values never matter |
| 8 | F22F's utility list is closed at water, sanitation and power, and treats communications as equipment. RD-031 area 19 requires energy, communications, waste and transport services | Supplementary track: add services as named infrastructure and leave F22F's three-utility rule intact |
| 9 | Delay, Ready, Aim, the dedicated Hide action and the special surprise procedure are Proposed and unused | No E package may depend on them. Anything that needs them must ask first |

## 7. Deliverable E: Improvements to the specifications

"Gap" means the specification is incomplete. "Deferred" means the mechanic was postponed on purpose and the plan only gives it a place.

| # | Gap and type | Source | Recommended solution | Reuses | Where | Owner approval |
|---|---|---|---|---|---|---|
| 1 | Package scope is a title only (gap) | Roadmap Phase 2; W-E01 to W-E18 | Adopt section 4 as the scope of each package | Existing ids | All | This plan |
| 2 | Shared ability rules have no owner (gap) | RD-005, 011, 012, 014, 019, 021 | Write one framework as the first part of E03 | F11, F10, R01 to R06 | E03 | Decision 3 |
| 3 | Harm types have no resistance rule; armor limits do not cover barriers, natural armor or shields (deferred) | Combat §§5 and 6; U08-06, 08, 18 | Total protection stays capped at 3. Resistance is natural armor against named harm, inside that cap. Vulnerability raises the harm profile one step. Immunity only where the exposure cannot affect the being, or through a specifically approved module or profile (E01-D10 clarification, no stacking) | The armor rule; the profile step already used for area effects | E01, in F12; shields in E16, barriers in E04 and E14 | E01-D10 |
| 4 | Nothing larger or tougher than about 20 HP can be expressed (deferred) | GM-05A; Attributes §4; F13 | See the calculation below | F06 formula | E10 | Decision 7 |
| 5 | Species benefits have no cost (deferred) | Character Creation §7; U02-06 | Attribute changes sum to zero; innate traits have no price and are reviewed as a whole package | F07A total-neutral trade | E01 | E01-D05 and D08 |
| 6 | Class and occupation grants can overlap (deferred) | Occupations L48; Skills, U05-18 | Class takes a share of the existing 100 background points | 80/20 and 60/20/20 splits | E02 | Decision 10 |
| 7 | Casting has no cost model (deferred) | RD-013 item 8 | Each paradigm picks from named existing costs: time, Stamina, materials, charges, obligation. No default pool | F11, F13, F17, RDA | E04 | Decision 4 for numbers |
| 8 | No enchantment limit per item (gap) | Crafting §9; Inventory §10 | One limit per item, set by E16. Workmanship never raises it automatically | F17, F21, UPT | E05, E16 | Inside package |
| 9 | Curses and corruption have no procedure (deferred) | Psychology §7; topic R27 | Extend the affliction record: cause, onset, effect, interval, removal. Corruption adds stated stages only if a game elects it | F20A, F13 | E09 | Inside package |
| 10 | Directing many beings has several possible limits (gap) | F23A §2; RD-015 items 6 and 14 | One shared limit | max(1, floor(PRE / 25)) | E08, E11 | Decision 14 |
| 11 | Continued existence spans six packages (gap) | Injuries §10; RD-031 area 14 | One contract: eligible state, method, identity, what is kept, cost, failure | F13, F07A | E08 | Decision 13 |
| 12 | Vehicles stop at Hull 20 and have no crew roles (deferred) | F19E; F12B §4 | Keep Hull for scene-scale vehicles; large ships use sections or stations, not larger pools | F12B, F19E | E12 | Inside package |
| 13 | Technology level is undefined (gap) | Inventory §9; CF-044 | A level is a short description of what exists. Availability, price and training stay separate settings | Campaign Profiles, F17D | E14 | Inside package |
| 14 | Two threat vocabularies (gap) | GM-02; RD-004 topic R49 | One set of five words, with the GM-02A arithmetic unchanged | GM-02A | E17 | Decision 17 |
| 15 | The Mechanical Index covers only E04 to E09 (row MI-010) (gap) | Mechanical Index; RD-003 part C | Each package adds or splits its own rows on completion | Next free MI numbers | All | None |
| 16 | Species, class, ability, creature, encounter and recipe templates are missing (deferred) | Template Inventory | The package that settles a mechanic also writes its template | Existing templates | E01, E02, E03, E10, E16, E17 | None |
| 17 | Fifteen supplementary areas have no schedule (gap) | RD-031 sequencing table | Supplementary track | RD-031's own five groups | Existing owners | Decision 2 |
| 18 | Register entries FEX-20 to 24, 26 to 30, 32 and 33 name subjects that the Roadmap titles for E12 and E14 do not mention (gap) | Foundation expansion register | Place as section 5 shows: environments and ships as parts of E12; AI, robots, virtual scenes and protective fields in E14; lifepath and reserve rotation on the supplementary track | RD-006 hazard record; RD-024; F15B; F07A | E12, E14, supplementary track | Decision 2 |
| 19 | Conflicting Proposed and Approved labels on property maintenance and facility capacity (incomplete documentation) | Property and Facilities lines 231 to 233 and 382; Game Foundations lines 770 to 773 | One review of F22B to F22H, then relabel without changing any number (FEX-37, 38) | Phase 1 Approval Register; RD-007 | Documentation batch | Owner classification of each part |

### Durability calculation behind Decision 7

With natural attributes at 100, the current formula gives at most 20 HP. The table shows average rounds until one opponent falls to four attackers who each have a target of 50. The opponent defends once per round, also at 50.

| Attack profile | Armor | 14 HP (large creature today) | 20 HP (today's maximum) | 40 HP (STR and CON of 200) |
|---|---|---|---|---|
| High | 0 | 1.4 | 2.0 | 4.1 |
| High | 1 | 1.8 | 2.5 | 5.0 |
| High | 3 | 3.3 | 4.7 | 9.5 |
| Moderate | 3 | 5.5 | 7.8 | 15.6 |

Today's toughest possible creature therefore lasts about two rounds without armor. That is acceptable for an animal or a person. It is short for a giant or a dragon. These are averages from exact probabilities, dividing HP by mean harm per round. They ignore withdrawal, conditions and healing, and are not a substitute for playtesting.

## 8. Deliverable F: Owner decision register

Option A is the recommendation in every case. Decisions 1 to 5 were approved together, option A each. Decisions 6 to 18 are settled inside the named packages, **except that Decisions 6, 8 and 9 are answered in the E01 decision package (E01-D01 to D18, approved with Option A each on 24 December 2026 and recorded as CF-117 to CF-135; see the [E01 package](E01-Baseline-Review-and-Owner-Decision-Package.md)) and Decision 7 waits for E10.** They keep a number here so that other packages can refer to them. No question is asked twice.

### Needed before development starts

**Decision 1. FEX-01 to FEX-40**

| Option | Consequence |
|---|---|
| **A. Supply the original FEX list if the owner or Atlas has it. If it cannot be found, record the ids as citations only, and let RD-003 to RD-031 and this plan define the scope** | Nothing is lost if the list exists, and work is not blocked if it does not. No ids are invented or renumbered |
| B. Wait until the list is found | Safest for completeness, but may stop all E work indefinitely |
| C. Drop the ids now | Fastest, but any requirement recorded only in that list would be lost |

**Outcome of Decision 1.** Option A was applied. The register the owner supplied is now the definition of each entry's title and category, and the research decisions give the scope. Nothing was invented, renumbered or dropped.

**Decision 2. The approved areas that no E package owns (fifteen RD-031 areas, FEX-41 layers 1 and 2, FEX-32, FEX-33, FEX-34 (RD-023), RD-008 and RD-018)**

| Option | Consequence |
|---|---|
| **A. Run a supplementary track beside E01 to E18, using RD-031's five groups, with each area extending its existing owner. Required before v1.0** | Full approved scope is delivered. No new package ids. Uses separate assignments, so v1.0 comes later |
| B. The same track, but after v1.0 | Earlier v1.0, but the approved scope would be incomplete at release |
| C. Fold them into E packages | Fewer assignments, but mixes law, commerce and family rules into unrelated packages |

FEX-32 and FEX-33 joined this decision after Decisions 1 to 5 were approved, because they appear in the register the owner supplied afterwards. The owner's Wave 0 assignment then recorded their placement, and that of FEX-34, in the supplementary track (CF-111). They follow the same option and change no order.

**Decision 3. Shared framework and placement of nine unassigned Roadmap subjects**

| Option | Consequence |
|---|---|
| **A. Build the framework as part 1 of E03, and place the subjects as listed below** | One set of ability rules, usable by nonmagical games. No new package |
| B. Build it inside E04 | Nonmagical games would depend on the magic rules |
| C. Let each package write its own | Fastest start, but duplicate and conflicting rules, which the design principles forbid |

| Subject | Place |
|---|---|
| Necromancy | E08 for raised beings; its powers use E04 or E06 |
| Supernatural travel | E04 for the ability; F19 for the journey |
| Innate powers | E01 when they come with a body; E03 otherwise |
| Size and very large creatures | E01 for the rule; E10 for the creatures |
| Underwater, weightless and other environmental combat | E12 |
| Morale | E10 for the procedure; E17 for its use |
| Traps and puzzles | E18, extending F19C.1 |
| Treasure and rewards | E18 |
| Energy and power systems | E14 |

**Decision 4. Numbers**

| Option | Consequence |
|---|---|
| **A. The Foundation supplies working defaults marked Provisional, with a few neutral worked examples per package. Games supply catalogues and may change defaults** | Rules can be played and tested. Matches how the U packages were done |
| B. Procedures only, no numbers | Less to approve, but nothing can be tested and each game repeats the work |
| C. Full catalogues of spells, species and creatures | Most complete, but adds setting content that the Roadmap excludes |

**Decision 5. The outstanding compatibility audit**

| Option | Consequence |
|---|---|
| **A. Check the core topics once in wave 1. After that, each package checks only the rules it touches, as its first step** | Meets the audit requirement without another discovery cycle |
| B. One full audit of all 88 topics first | Most thorough, but delays everything and must be repeated as rules change |
| C. No audit | Fastest, but breaks the Research Register's condition for implementation |

### Settled within the named package

For 6, 8 and 9, the recommendation shown is the one in the E01 decision package. The owner's answer there governs. This plan first suggested that resistance lower the harm profile one step. The E01 review found that this would let armor 3 block 4, so that suggestion is withdrawn.

| # | Question | Needed for | Recommendation (A) | Alternative and its consequence |
|---|---|---|---|---|
| 6 (see E01-D10) | How do resistance, natural armor, shields and barriers combine? | E01; E04, E14 and E16 for barriers and shields | Total protection stays capped at 3. Resistance is natural armor against named harm. Vulnerability raises the harm profile one step | B: raise the cap for special cases. Tougher creatures, but at 5 an ordinary Moderate hit does nothing |
| 7 (size: see E01-D12) | How tough can very large creatures be? | E10 | Let creature attributes exceed 100 and keep the HP formula. Check targets stay limited to 99 | B: separate size multiplier. Also works, but adds a second formula. C: leave at 20 HP. No giant opponents |
| 8 (see E01-D05, D08) | What do species benefits cost? | E01 | Attribute changes sum to zero, so the total stays 350. Innate traits have no price; the whole package is reviewed for balance | B: extra points for some species. Simpler to write, but some species become plainly better |
| 9 (see E01-D15, D16) | How do life stages work for other lifespans? | E01 | Each species maps its own ages to the four existing bands. One with no match uses the middle band. The aging review stays Proposed | B: a new table per species. More detail and more numbers to approve |
| 10 | What does a class cost at creation? | E02 | A class takes the primary or secondary share of the existing 100 background points; occupation takes the rest | B: a separate class allowance. More powerful starting characters, and every benchmark must be redone |
| 11 | Do disadvantages give points back? | E03 | No. They are voluntary and may earn Resolve only where F28A is chosen | B: yes. Familiar to many players, but invites collecting harmless drawbacks |
| 12 | Are divine favor and devotion points part of the Foundation? | E06 | No numbers. The Foundation states the limits a game must follow if it adds them | B: supply an optional tracker. Ready to use, but adds a resource the design principles discourage |
| 13 | Is a restored, copied or transferred character the same person, and who plays them? | E08, then E06 and E15 | Each method must state it before play, the player must agree, and a copy never doubles possessions or advancement. No method is on by default | B: one universal answer. Simpler, but forces one view of identity on every genre |
| 14 | Is there one limit on beings a character directs? | E08, E11 | Yes. Helpers, summoned beings and companions share max(1, floor(PRE / 25)). Independent beings do not count | B: separate limits. More variety, but allows many extra turns per player |
| 15 | What happens to the mounted combat values in F19A §4? | E12 | E12 takes them as its starting values. Not in use until E12 is accepted | B: treat them as in force now. Usable sooner, but contradicts the accepted module table |
| 16 | What does mass combat build on? | E13 | F12C force clashes, extended, with the old reservation sentence replaced. No unit grid | B: a new system. More freedom, but duplicates approved force rules |
| 17 | Which threat words are used? | E17 | The five from RD-004. GM-02A results map across: Manageable stays, Serious becomes Significant, Grave becomes Severe. Minimal and Overwhelming are set by judgment | B: keep the three GM-02 words. No change to accepted text, but leaves the later approval unused |
| 18 | Is the recovered durability guidance adopted (3 to 5, 6 to 10, 11 or more HP)? | E17 | Yes, as optional advice beside GM-02A, always using current HP | B: reject it. Loses a quick check; GM-02A still works |

**Decisions already made and not reopened here:** no levels or experience points; no mandatory magic pool, sanity pool or challenge rating; no Faith attribute or morality score; no grids; classes optional; emergency exertion optional and off; retrospective preparation optional and off; software never required.

## 9. Deliverable G: Implementation sequence

Every package is authorized separately. Packages are developed through **internal milestones** (E03-M1, E01-M2 and so on). A milestone is a stage of an existing package, not a new package, and no E identifier is added or renumbered. Each milestone starts only when every milestone it needs is accepted, so the order below has no circular dependency (checked by script). Milestones in the same wave can run in parallel.

### Milestones

| Milestone | Content | Needs | Wave | Decisions |
|---|---|---|---|---|
| E03-M1 | Ability framework: ability record, activation and access gates, sustained effects, interruption, counteracting, balance questions (RD-005, 011, 012, 014, 019, 021); profile validation (RD-018); core topic check | Wave 0 | 1 | None |
| E01-M1 | Species profile core: interface for game-defined species and ancestry, attribute interplay, size, needs, movement, senses, the single resistance rule, life stages, the creation record and the rules file with its small corrections (E01 decisions D01 to D07 and D09 to D18, including D17 and D18; D08 innate abilities belong to E01-M2). Follows acceptance of E03 Part 1 (E03-M1) | E03-M1 | 2 | E01 package decisions; 6, 8, 9 |
| E03-M2 | Talents, traits, advantages and disadvantages | E03-M1 | 2 | 11 |
| E01-M2 | Innate abilities of species, written in the E03 ability format | E01-M1, E03-M1 | 3 | None |
| E02-M1 | Classes, subclasses and specializations | E01-M1, E03-M1 | 3 | 10 |
| E04-M1 | Magic paradigm record, casting, learning, resistance | E01-M1, E03-M1 | 3 | None |
| E10-M1 | Creature and adversary record, quick builds within current limits, groups, morale | E01-M1 | 3 | None |
| E16-M1 | Equipment method, item limits, shields, records (part 1) | E01-M1 | 3 | None |
| E04-M2 | Supernatural travel (FEX-14) | E04-M1 | 4 | None |
| E05-M1 | Rituals | E04-M1 | 4 | None |
| E06-M1 | Divine and supernatural abilities | E03-M1, E04-M1 | 4 | 12 |
| E07-M1 | Psychic abilities | E03-M1, E04-M1 | 4 | None |
| E08-M1 | Shared control rule and entity contract | E01-M1, E03-M1, E10-M1 | 4 | 13, 14 |
| E09-M1 | Alchemy | E03-M1, E16-M1 | 4 | None |
| E09-M2 | Curses and corruption | E03-M1, E04-M1 | 4 | None |
| E10-M2 | Creature special abilities and extraordinary scaling above 100 | E03-M1, E10-M1 | 4 | 7 |
| E14-M1 | Technology levels, device record, power and shared reserves | E01-M1, E16-M1 | 4 | None |
| E17-M1 | Encounter generation and threat assessment, main version | E10-M1 | 4 | 17, 18 |
| E05-M2 | Enchantment | E05-M1, E16-M1 | 5 | None |
| E08-M2 | Summoning, binding and transformation methods | E01-M1, E04-M1, E08-M1 | 5 | None |
| E11-M1 | Mounts, familiars and companions | E08-M1, E10-M1 | 5 | None |
| E12-Mb | Part b: environment profiles for water, air, vacuum and zero gravity | E01-M1, E14-M1 | 5 | None |
| E14-M2 | Robots and AI as records, virtual scenes, protective fields, device-assisted checks | E03-M1, E08-M1, E10-M1, E14-M1 | 5 | None |
| E15-M1 | Cybernetics and augmentation | E01-M1, E03-M1, E14-M1, E16-M1 | 5 | None |
| E18-M1 | Adventure, dungeon and campaign design, first version | E17-M1 | 5 | None |
| E12-Ma | Part a: mounted and vehicle combat | E11-M1, E16-M1 | 6 | 15 |
| E16-M2 | Part 2: advanced equipment and enchantment integration | E05-M2, E14-M1, E16-M1 | 6 | None |
| E12-Mc | Part c: large vessels and spacecraft | E12-Ma, E12-Mb, E14-M1 | 7 | None |
| E13-M1 | Mass combat and siege warfare | E10-M1, E12-Ma, E12-Mc, E16-M1 | 8 | 16 |
| E17-M2 | Final threat check across every capability milestone | E17-M1, E03-M1, E01-M1, E03-M2, E01-M2, E02-M1, E10-M1, E16-M1, E04-M1, E04-M2, E05-M1, E06-M1, E07-M1, E08-M1, E09-M1, E09-M2, E10-M2, E14-M1, E05-M2, E08-M2, E11-M1, E14-M2, E15-M1, E12-Mb, E12-Ma, E16-M2, E12-Mc, E13-M1 | 9 | None |
| E18-M2 | Adventure, dungeon and campaign design, final version | E18-M1, E17-M2 | 10 | None |

### Waves

Wave 0 is the approved planning step: Decisions 1 to 5 (CF-105 to CF-109), the FEX register, this plan and the register updates. It is complete only when independently verified and accepted by the owner.

| Wave | Milestones | Finishes when |
|---|---|---|
| 1 | E03-M1 | The framework (E03 Part 1) is accepted. **Nothing in wave 2 starts earlier, including E01** |
| 2 | E01-M1, E03-M2 | The species core is accepted (E01-M1), and talents are written |
| 3 | E01-M2, E02-M1, E04-M1, E10-M1, E16-M1 | One species with an innate ability, one class, one creature, one spell and one item pass their tests |
| 4 | E04-M2, E05-M1, E06-M1, E07-M1, E08-M1, E09-M1, E09-M2, E10-M2, E14-M1, E17-M1 | Extraordinary modules, the technology base and the threat vocabulary pass their combined tests |
| 5 | E05-M2, E08-M2, E11-M1, E12-Mb, E14-M2, E15-M1, E18-M1 | Enchantment, forms, companions, devices, implants and environments share one resource and one action rule |
| 6 | E12-Ma, E16-M2 | Mounted and vehicle combat, and advanced equipment with enchantment, are integrated |
| 7 | E12-Mc | Large vessels and spacecraft are playable on paper |
| 8 | E13-M1 | Mass conflict and siege reuse the force rules without a second engine |
| 9 | E17-M2 | Every capability milestone has been checked for threat and balance |
| 10 | E18-M2 | The last package; then the integration pass across all packages (section 10, line 1) |

**Supplementary track (Decision 2), in RD-031's groups.** It is required Foundation v1.0 development scope. Groups can start after wave 0 unless a prerequisite is named.

| Group | Scope | Needs | Reason |
|---|---|---|---|
| SUP-1 | Social and institutional: areas 1 to 6, 9, 20; FEX-41 layers 1 and 2; FEX-34 (RD-023). Do area 4 first, because religion, schools and offices use its membership record | Wave 0 | Extends accepted rules only |
| SUP-2a | Information and world: areas 8, 11, 12, 19 (accepted-rule parts) | Wave 0 | Extends accepted rules only |
| SUP-3 | Enterprise: area 18 | Wave 0 | Extends accepted rules only |
| SUP-4a | Personal life: area 10; RD-008; FEX-33 | Wave 0 | Extends accepted rules only. Area 3 is in SUP-1 and area 7 is in E01 |
| SUP-2b | Information and world: technology and equipment parts of areas 8, 12 and 19 | SUP-2a, E14-M1, E16-M2 | After E14-M1 and E16-M2 |
| SUP-4b | Personal life: FEX-32 optional lifepath | SUP-4a, E01-M1, E02-M1 | After E01-M1 and E02-M1. Lifepath tables are game content, so the Foundation supplies the procedure only |
| SUP-5 | Specialist: areas 15 and 16; FEX-41 layer 3 | SUP-1, E06-M1, E07-M1, E11-M1, E14-M2 | Needs E06-M1, E07-M1, E11-M1 and E14-M2. Area 15 uses the alternate-scene contract written in E14-M2 for FEX-23 |

**Closing work (FEX-35 to FEX-40).** It is separate from the E packages and stays open until done. FEX-37 and FEX-38 are one documentation batch that touches no mechanic and does not depend on any E package; it can be authorized at any time and is best done before wave 1, so that later packages read consistent labels. FEX-39 needs independent verification and can follow it. FEX-35 and FEX-36 wait for playtesting, and FEX-40 comes last. No closing item is closed by this documentation.

**Phase 4 deferrals preserved.** RD-025 to RD-029 (R50, R81, R84, R86, R87); the Gamemaster Reference Toolkit and the PL-001 items; the Rules Reference and GM Screen application and its rules library design (958de7b, 5174fac, e7f0dfe, f78cd8d); and printable character-sheet templates, which wait until after E01 to E18 (0699dde). None expands the mechanical scope of E01 to E18.

**Critical path:** E03-M1, E01-M1, E10-M1, E08-M1, E11-M1, E12-Ma, E12-Mc, E13-M1, E17-M2, E18-M2 (ten waves). Delay in E03-M1 delays everything, because E01 and every other capability milestone follow it.

**First assignment recommended, once the owner authorizes Wave 1:** E03-M1 (E03 Part 1) with the fifteen-topic core compatibility check as its first step. E01-M1 follows E03 Part 1 acceptance and is not started with it.

### Amendment record (CF-163): superseded wording preserved

Owner directive 2026-12-24 19:52Z, after Atlas's targeted review at `2f134f8`. The approved requirement is that E01 implementation follows E03 Part 1 acceptance. The wording replaced above is kept here for traceability. It has no active authority.

| Place | Superseded wording |
|---|---|
| E01-M1 milestone row | `\| E01-M1 \| Species profile core: interface for game-defined species and ancestry, attribute interplay, size, needs, movement, senses, the single resistance rule, life stages (E01 decisions D01 to D16 without innate abilities) \| Wave 0 \| 1 \| E01 package decisions; 6, 8, 9 \|` |
| Wave 1 row | `\| 1 \| E01-M1, E03-M1 \| The framework and the species core are accepted. **Nothing in wave 2 starts earlier** \|` |
| Wave 2 row | `\| 2 \| E01-M2, E02-M1, E03-M2, E04-M1, E10-M1, E16-M1 \| One species with an innate ability, one class, one creature, one spell and one item pass their tests \|` |
| E01 package dependencies | `\| Dependencies \| E01-M1 needs no other E package. Innate abilities (E01-M2) need the E03 ability framework (E03-M1) and must be written in its format: E01 says which abilities a species has, E03 says how they work, and there is no separate species ability subsystem (E01-D08, owner clarification). Supplies E08, E10, E11, E12 and E15 \|` |
| Readiness matrix, E01 | "Decisions 1 to 5 (approved); E01-M2 after E03-M1" |
| E01 readiness | "Start in wave 1." |
| Circular dependency row | `\| E01, E08 and E10 each need bodies and forms \| E01-M1 owns bodies; E10-M1 builds creatures; E08 borrows a creature or form record. E01 innate abilities (E01-M2) wait for the E03 framework (E03-M1), so E01 and E03 do not depend on each other in a circle \|` |
| Critical path | `**Critical path:** E01-M1, E10-M1, E08-M1, E11-M1, E12-Ma, E12-Mc, E13-M1, E17-M2, E18-M2 (nine waves). Delay in the two wave 1 milestones delays everything.` |
| First assignment | `**First assignment recommended, once the owner authorizes Wave 1:** E03-M1 with the core topic check, together with E01-M1.` |
| FEX-17 acceptance wording | "Nothing stacks past 3; immunity only where an exposure cannot arise" (kept inside the row, now reconciled) |

Effect: E01-M1 now needs E03-M1, so E01-M1 moves from wave 1 to wave 2, later milestones move by one wave where they depend on E01-M1, and the critical path is ten waves. The topological check was re-run on the amended graph and found no cycle. No new package and no new number was introduced.

### How each package should run

1. **Check** the accepted rules it touches, and list real gaps only.
2. **Decide:** bring the owner any remaining choices with recommendations, once.
3. **Write** the rules, example, template, record fields, module row and index row together.
4. **Verify** by desk check, then independent verification by Atlas.
5. **Accept:** the owner's formal acceptance closes it. Calibration and playtesting stay open.

This is the method that closed U18 to U21. The difference is that section 4 replaces the separate discovery stage.

The Rules Reference and GM Screen design (958de7b, 5174fac, e7f0dfe, f78cd8d) stays in Phase 4 and adds no work here, with one exception: its library will filter by approval status, module and audience, so each rule needs a stable identifier, a status label and an audience tag (section 10).

## 10. Deliverable H: Completion criteria

These six are separate, and one never implies another.

| Milestone | Met when |
|---|---|
| 1. Implementation complete | Each package has a complete paper procedure for every point in section 4; one owner per rule; every value labelled Approved or Provisional; module table, Mechanical Index, template and links updated; record fields defined; each rule has a stable identifier, an approval status label and an audience tag (Player, GM or Shared) for the later reference library; superseded text archived intact |
| 2. Independent verification | Atlas has checked the package against its approved scope at a named commit. Self-checks do not count |
| 3. Human playtesting | Real people have played the listed cases, with written playtest reports. Simulated play does not count |
| 4. Calibration | Provisional values have been kept or changed on playtest evidence and approved by the owner |
| 5. Paper-play usability | New users can find and apply the rules from paper, without software, a map or a grid, and without extra records for modules not in use |
| 6. Release acceptance | All U and E packages, the approved supplementary track, Phase 4 material and open issues are finished or formally set aside by the owner. Only then can the owner certify v1.0 |

### Common tests for every package

1. **Off:** a game without the module has no extra dice, fields or duties.
2. **Three genres:** one nonmagical, one fantasy and one technological example, with no setting content in the rule.
3. **Profiles:** works with one campaign profile and with several.
4. **One record:** no hour, item, cost, injury or event is counted twice.
5. **Actions:** no free action, extra reaction or recursive effect without a stated exception.
6. **State:** changing form, controller, preset or module never heals, refills or resets.
7. **Outcomes:** routine, impossible, success, failure and critical results are all stated.
8. **Agency:** no effect silently takes over a player character or decides their beliefs.
9. **Existing results:** every approved example still gives the same answer.
10. **Ordinary characters:** an equal-budget character without special powers still contributes.
11. **Paper:** playable in words, without a map, grid or software. The module lists its own character record fields, and only those appear when it is active.

### Combined tests before the E-series is called complete

- A transformed, injured summoner on a flying mount loses consciousness.
- An augmented character with an enchanted weapon faces a resistant creature.
- An alchemical remedy treats a cursed injury during a siege.
- A character changes class, joins an order, gains a divine power, breaks a vow and loses access.
- A character dies, leaves property to an heir, and returns by an approved method.
- One new game is configured from each genre using only the rules and templates.

## 11. Readiness statement

**Are the specifications ready for development?** Ready to begin wave 1 design: Decisions 1 to 5 are approved, and only the owner's authorization to start a package is missing. Wave 1 does not begin until Wave 0 has been independently verified and accepted. Not ready for all eighteen to start at once.

| Resolve before development | Can be resolved safely during packages |
|---|---|
| Nothing left: FEX register supplied (Decision 1) | Harm, size, species and life stages, in the E01 decision package (Decisions 6, 8 and 9); creature durability in E10 (Decision 7) |
| Supplementary track and v1.0 scope (Decision 2) | Class and disadvantage costs (Decisions 10 and 11) |
| Shared framework and placements (Decision 3) | Divine favor, continued existence, control limit (Decisions 12 to 14) |
| Policy on numbers (Decision 4) | Mounted values, mass combat, threat words, durability guidance (Decisions 15 to 18) |
| Audit method (Decision 5) | All individual numbers, as Provisional |

### Implementation status of E03-M1 — 2026-12-24 (CF-165)

E03-M1 (E03 Part 1, the universal ability framework) is **implemented and self-verified**, awaiting Atlas's independent verification and owner acceptance: `Rules and Mechanics/Abilities and Talents.md` (Part 1) and `Templates/ABILITY.md`, after the fifteen-topic core compatibility check (no genuine conflict). The proposed file name in the E03 assessment above was used. Wave 1 is otherwise not extended: E03-M2, E01-M1, E01-M2 and every other milestone are not started and each needs its own authorization. This note changes no milestone dependency, wave or decision. Evidence: [E03 Evidence](../Validation/Release%20Acceptance/E03%20Evidence/Implementation%20and%20Verification.md).

**What this record does and does not do:** it sets the scope, order and tests for E01 to E18 and the supplementary areas. It approves no number, marks no research as implemented, reopens no U package and does not certify v1.0. Implementation starts only when the owner authorizes a package.

