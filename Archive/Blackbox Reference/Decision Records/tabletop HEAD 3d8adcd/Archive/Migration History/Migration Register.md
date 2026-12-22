# Migration Register

Historical decisions, provenance and acceptance evidence. [Development Register](../../Development/Development%20Register.md) controls current work. Read earlier pending items against subsequent dispositions. Historical assignments confer no authorization.

Source baseline: `c7802a998b21f92d883dadb69f96e56fb7d1db89`.

Initial source discovery from `tests/fixtures/canonical-manifest.json` (blob `5fc631d919f2f5483cbef7cf79320f6143e71c01`). This is not a complete repository inventory; History, non-manifest records and pending PRs require separate discovery. All rows below are candidate mappings, not evidence of migration or approval. Each source must be checked for authoritative sections, superseded text, dependencies and disclosure before copying. Final validation must account for every required source and unresolved mechanic. Migration status is recorded below. Source-text verification does not establish final mechanics, dependency closure or disclosure clearance.

**Status update 2026-12-13 (administrative only).** Statuses below reflect evidence recorded in this repository. "Recovered" is not independently verified source parity, approval or paper-play readiness. Migration is not complete. Rows marked Pending remain unverified.

| Source path | Candidate destination | Status |
|---|---|---|
| `Mechanics/Characters/CAREER-INDEX.md` | Rules and Mechanics/Occupations.md | Source text verified — final reconciliation pending |
| `Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md` | Rules and Mechanics/Character Creation.md | Source coverage verified across Character Creation and Attributes; links and duplicate rules pending |
| `Mechanics/Characters/F08-Occupational-Framework.md` | Rules and Mechanics/Occupations.md | Source text verified — final reconciliation pending |
| `Mechanics/Characters/F09-Skills-and-Specializations.md` | Rules and Mechanics/Skills.md; Competencies.md (separate at migration) | Partial — framework present; approved prerequisite and CDR decisions restored (016c6bc); residual source comparison open |
| `Mechanics/Characters/F10B-Advancement-Checkpoints.md` | Rules and Mechanics/Advancement and Training.md | Source text verified — final reconciliation pending |
| `Mechanics/Characters/F10C-Training-Credit-Reconciliation-2026-12-01.md` | Rules and Mechanics/Advancement and Training.md | Reviewed — sheet requirements carried into the Character Sheets text specification; sheet is an outstanding development deliverable (Rev3 intentionally withheld as unfinished; Rev4 and Rev5 authorized for inclusion as development drafts 2026-12-13; neither is canonically approved or publication ready) |
| `Mechanics/Characters/OCCUPATION-INDEX.json` | Rules and Mechanics/Occupations.md | Partial — held fields, adaptation and practice records remain excluded; batch commit 46c36a4, 8035a1f, f5fd9ad, b65378d, f2e9758; compare structured profile fields with Markdown |
| `Mechanics/Characters/OCCUPATION-PACKAGES.md` | Rules and Mechanics/Occupations.md | Source text verified — final reconciliation pending |
| `Mechanics/Characters/OPEN-LEARNING-TRAINING-RULES-2026-11-26.md` | Rules and Mechanics/Advancement and Training.md | Source text verified — final reconciliation pending |
| `Mechanics/Characters/SKILL-NOTES.md` | Rules and Mechanics/Skills.md; Competencies.md (separate at migration) | Partial — 550 roster IDs and numeric progression recovered (392178b); detailed assessment and resource records blocked |
| `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md` | Rules and Mechanics/Advancement and Training.md | Source text verified — final reconciliation pending |
| `Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md` | Rules and Mechanics/Combat.md (review disclosure and abstraction) | Partial — abstract tabletop extract verified; remaining game mechanics and source abstraction review pending |
| `Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md` | Rules and Mechanics/Injuries and Recovery.md | Source text verified — final reconciliation pending |
| `Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md` | Rules and Mechanics/Psychology.md | Source text verified — final reconciliation pending |
| `Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json` | Rules and Mechanics/Combat.md (review disclosure and abstraction) | Excluded — firearm statistics, safety and scope screen |
| `Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json` | Inventory (era-specific item records); Rules and Mechanics/Construction.md | Recovered, reconciliation open — field-level parity unverified; batch commit d43af7d |
| `Mechanics/Crafting-and-Construction/CRAFTING-MARKETPLACE-CROSSWALK.json` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Recovered — batch commit 583538d |
| `Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Recovered — batch commit bf99f3f |
| `Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Recovered — batch commit 376a349 |
| `Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Recovered — batch commit ff7ddeb |
| `Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Source text verified — final reconciliation pending |
| `Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md` | Rules and Mechanics/Construction.md | Source text verified — final reconciliation pending |
| `Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md` | Rules and Mechanics/Construction.md | Source text verified — final reconciliation pending |
| `Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md` | Inventory (era-specific item records); Rules and Mechanics/Construction.md | Source text verified — final reconciliation pending |
| `Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md` | Rules and Mechanics/Crafting.md; Inventory (item records only) | Migrated text verified — supplier portal phrase excluded; final reconciliation pending |
| `Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md` | Rules and Mechanics/Inventory Rules.md | Source text verified — final reconciliation pending |
| `Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md` | Rules and Mechanics/Economics and Trade.md | Source text verified — final reconciliation pending |
| `Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md` | Rules and Mechanics/Economics and Trade.md | Tabletop sections verified; dashboard detail retained in original; final reconciliation pending |
| `Mechanics/Travel-and-Survival/F19B-Travel-Speed-and-Exertion-Calibration.md` | Rules and Mechanics/Travel and Environment.md | Source text verified — final reconciliation pending |
| `Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md` | Rules and Mechanics/Disease.md | Source text verified — final reconciliation pending |
| `Publications/Anomaly-Compendium/ANOMALY-COMPENDIUM.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 08963df |
| `Publications/Dead-Zone/DEAD-ZONE.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Divergent-Futures/DIVERGENT-FUTURES.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 0c714b7 |
| `Publications/Equipment-Compendium/EQUIPMENT-COMPENDIUM.md` | Publications or Adventures (review; derivative only) | Partial — draft conventions only; weapon-specific material excluded; batch commit 533dc58 |
| `Publications/Equipment-Compendium/Manuscript/CORE-EQUIPMENT-DRAFT.md` | Publications or Adventures (review; derivative only) | Partial — draft conventions only; weapon-specific material excluded; batch commit 533dc58 |
| `Publications/F29-Publication-Structure.md` | Publications or Adventures (review; derivative only) | Excluded — publication production structure, not gameplay |
| `Publications/F30-Licensing-and-Intellectual-Property.md` | Publications or Adventures (review; derivative only) | Excluded — rights administration, not gameplay |
| `Publications/GM-Handbook/GM-HANDBOOK.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Homebrew-Creators-Guide/HOMEBREW-CREATORS-GUIDE.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Investigation-Handbook/INVESTIGATION-HANDBOOK.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Players-Handbook/00-OUTLINE.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/CORE-RULEBOOK.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — roleplay box and scope notes transferred; remainder not stated; batch commit 3c7b48e |
| `Publications/Players-Handbook/Chapters/01-what-this-game-is.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit 9db3732 |
| `Publications/Players-Handbook/Chapters/01.01-welcome-to-blackbox-protocol.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit 9db3732 |
| `Publications/Players-Handbook/Chapters/01.02-what-is-a-tabletop-roleplaying-game.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit 9db3732 |
| `Publications/Players-Handbook/Chapters/02-resolution.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit a21685f |
| `Publications/Players-Handbook/Chapters/12-creating-a-character.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit a21685f |
| `Publications/Players-Handbook/Front-Matter/F01-recovered-classified-document.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 92f58c1 |
| `Publications/Players-Handbook/Front-Matter/F03-credits-copyright-publication.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — front matter ordering pending; batch commit 6129b2f |
| `Publications/Players-Handbook/Front-Matter/F05-creators-foreword.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit d45b1a8 |
| `Publications/Players-Handbook/Front-Matter/F07-how-to-use-this-book.md` |  Publications/Player Handbook (derivative) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit d45b1a8; not character creation authority |
| `Publications/Players-Handbook/Front-Matter/F08-what-you-need-to-play.md` |  Publications/Player Handbook (derivative) | Recovered, reconciliation open — references and consistency with owning rules unverified; batch commit d45b1a8; not occupation authority |
| `Publications/Players-Handbook/Layout/00-front-matter.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/01-how-to-play.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/02-characters.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/03-playing-the-game.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/04-gear-money-and-travel.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/05-development.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/06-running-the-game.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/07-blackbox-protocol-era.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/08-back-matter.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Players-Handbook/Layout/README.md` | Publications or Adventures (review; derivative only) | Deferred — publication planning and layout (author confirmed 2026-12-13) |
| `Publications/Quick-Start-Rules/Manuscript/THE-LATE-RETURN.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 662b0ae |
| `Publications/Quick-Start-Rules/QUICK-START-RULES.md` | Publications or Adventures (review; derivative only) | Partial — roster and compatibility decisions only; batch commit 2ba7015 |
| `Publications/README.md` | Publications or Adventures (review; derivative only) | Pending |
| `Publications/Signal-Lost/SIGNAL-LOST.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Survival-Handbook/SURVIVAL-HANDBOOK.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 517111b |
| `Publications/Transition-Handbook/TRANSITION-HANDBOOK.md` | Publications or Adventures (review; derivative only) | Recovered, reconciliation open — extract; consistency and scope unconfirmed; batch commit 05fed40 |
| `Publications/Zero-Day/Manuscript/DEAD-AIR.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 99ff2f8 |
| `Publications/Zero-Day/Manuscript/HANDOUT-PAGES.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 99ff2f8 |
| `Publications/Zero-Day/ZERO-DAY.md` | Publications or Adventures (review; derivative only) | Recovered — batch commit 58bc17d |
| `Rules/CANON-AND-SESSION-ZERO.md` | Rules and Mechanics/Game Foundations.md | Source text verified — final reconciliation pending |
| `Rules/Characters/F07.1-Character-Creation-Sequence.md` | Rules and Mechanics/Character Creation.md | Source text verified — final reconciliation pending |
| `Rules/Characters/F07A-Personal-Identity-Age-and-Succession.md` | Rules and Mechanics/Character Creation.md | Source text verified — final reconciliation pending |
| `Rules/Characters/F07B-Languages.md` | Rules and Mechanics/Character Creation.md | Source text verified — final reconciliation pending |
| `Rules/Characters/F09B-General-Skill-Examples.md` | Rules and Mechanics/Skills.md; Competencies.md (separate at migration) | Blocked — 30 skill names and scopes present; proposed examples and worked checks not migrated |
| `Rules/Characters/F10-Advancement-and-Career-Evolution.md` | Rules and Mechanics/Advancement and Training.md | Source text verified — final reconciliation pending |
| `Rules/Characters/F10A-Everyday-Life-and-Personal-Development.md` | Rules and Mechanics/Advancement and Training.md | Source text verified — final reconciliation pending |
| `Rules/Combat-and-Health/F11-Time-and-Action-Economy.md` | Rules and Mechanics/Time and Actions.md | Source text verified — final reconciliation pending |
| `Rules/Combat-and-Health/F11A-Standard-Actions.md` | Rules and Mechanics/Time and Actions.md | Source text verified — final reconciliation pending |
| `Rules/Combat-and-Health/F12-Combat.md` | Rules and Mechanics/Combat.md (review disclosure and abstraction) | Partial — abstract tabletop extract verified; remaining game mechanics and source abstraction review pending |
| `Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md` | Rules and Mechanics/Combat.md (review disclosure and abstraction) | Partial — abstract tabletop extract; condition and vehicle sections added (eb1b21f); remaining sections and source abstraction review pending |
| `Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md` | Rules and Mechanics/Combat.md (review disclosure and abstraction) | Partial — abstract tabletop extract; optional group and force rating tables added (2882013); omitted examples and source abstraction review pending |
| `Rules/Combat-and-Health/F13A-Lingering-Injuries.md` | Rules and Mechanics/Injuries and Recovery.md | Source text verified — final reconciliation pending |
| `Rules/Combat-and-Health/F14A-Fear-and-Pressure-Examples.md` | Rules and Mechanics/Psychology.md | Source text verified — final reconciliation pending |
| `Rules/Foundation/F01-GAME-IDENTITY.md` | Rules and Mechanics/Game Foundations.md | Source text verified — final reconciliation pending |
| `Rules/Foundation/F02-SETTING-STRUCTURE.md` | Rules and Mechanics/Game Foundations.md | Source text verified — final reconciliation pending |
| `Rules/Foundation/FOUNDATION-SUMMARY.md` | Rules and Mechanics/Game Foundations.md | Source text verified — final reconciliation pending |
| `Rules/Foundation/R01-R06-CORE-RESOLUTION.md` | Rules and Mechanics/Resolution.md | Source text verified — final reconciliation pending |
| `Rules/GLOSSARY-AND-RULES-INDEX.md` | Rules and Mechanics (subject review pending) | Recovered, reconciliation open — historical rulings and source-relative pointers unreconciled; batch commit e72cc50 |
| `Rules/Optional-and-Configuration/F27-Homebrew-and-Extensibility.md` | Rules and Mechanics/Optional Rules.md | Partial — tabletop extract; dependency and continuity clauses recovered (75bf943); mixed package rule still flagged; software cleanup pending |
| `Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md` | Rules and Mechanics/Optional Rules.md | Partial — tabletop extract; dependency and continuity clauses recovered (75bf943); mixed F27 package rule still flagged; software cleanup pending |
| `Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md` | Rules and Mechanics/Optional Rules.md | Source text verified — final reconciliation pending |
| `Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md` | Rules and Mechanics/Optional Rules.md | Source text verified — final reconciliation pending |
| `Rules/README.md` | Rules and Mechanics (subject review pending) | Pending |
| `Rules/World-Systems/F15-Investigation-and-Evidence.md` | Rules and Mechanics/Investigation.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F15A-Physical-Security-and-Entry.md` | Rules and Mechanics/Investigation.md | Partial — abstract tabletop extract verified; remaining game mechanics and source abstraction review pending |
| `Rules/World-Systems/F15B-Technology-Intrusion.md` | Rules and Mechanics/Investigation.md | Partial — abstract tabletop extract verified; remaining game mechanics and source abstraction review pending |
| `Rules/World-Systems/F15C-Infiltration-and-Heist.md` | Rules and Mechanics/Investigation.md | Partial — abstract tabletop extract verified; remaining game mechanics and source abstraction review pending |
| `Rules/World-Systems/F16-Social-Interaction-and-Reputation.md` | Rules and Mechanics/Social Interaction.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F16A-Law-and-Legal-Consequences.md` | Rules and Mechanics/Social Interaction.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F17-Equipment-and-Inventory.md` | Rules and Mechanics/Inventory Rules.md | Tabletop sections verified; software-only detail retained in source; final reconciliation pending |
| `Rules/World-Systems/F17B-Dead-Zone-Campaign-Date-Applicability.md` | Rules and Mechanics/Inventory Rules.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F17C-Dead-Zone-Local-Candidates.md` | Rules and Mechanics/Inventory Rules.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F17D-Availability-Codes-and-Era-Access.md` | Rules and Mechanics/Inventory Rules.md | General tabletop access rules migrated; item-specific examples retained in source; final reconciliation pending |
| `Rules/World-Systems/F18-Economics-and-Trade.md` | Rules and Mechanics/Economics and Trade.md | Tabletop sections verified; software-specific passages retained in original; final reconciliation pending |
| `Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md` | Rules and Mechanics/Economics and Trade.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F19-Travel-and-Environment.md` | Rules and Mechanics/Travel and Environment.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md` | Rules and Mechanics/Travel and Environment.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F19C-Core-Environmental-Hazards.md` | Rules and Mechanics/Travel and Environment.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F19D-Exploration-and-Extended-Activities.md` | Rules and Mechanics/Travel and Environment.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F20-Survival-and-Resources.md` | Rules and Mechanics/Survival.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F20A-Agricultural-Production-Procedure.md` | Rules and Mechanics/Agriculture.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F20B-Dead-Zone-Subsistence-Economy-Intent.md` | Rules and Mechanics/Survival.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md` | Rules and Mechanics/Survival.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md` | Rules and Mechanics/Agriculture.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22A-Property-and-Headquarters.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22E-Ownership-and-Claims.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22F-Facility-Service-Capacity.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md` | Rules and Mechanics/Property and Facilities.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F23-Factions-and-Organizations.md` | Rules and Mechanics/Factions and Followers.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md` | Rules and Mechanics/Factions and Followers.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F24-Persistent-World-Simulation.md` | Rules and Mechanics/World Simulation.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F25-Anomalies-and-Optional-Horror.md` | Rules and Mechanics/Optional Rules.md | Source text verified — final reconciliation pending |
| `Rules/World-Systems/F26-Adventures-and-Campaign-Design.md` | Game Master/Campaign Management.md | Recovered — batch commit 09d97d3 |
| `World/Characters/CHARACTER-COMPANION.md` | Characters or Game Master (subject review pending) | Recovered — batch commit 56b46d6 |
| `World/Characters/NPC-ARCHETYPES.md` | Characters or Game Master (subject review pending) | Recovered — batch commit a7eac11 |
| `World/Characters/PREGENERATED-CHARACTERS.md` |  Characters/Pregenerated Characters.md | Recovered — batch commit 71bf981; derivative character records |
| `World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — values already present in Travel and Environment (inventory checkpoint after bde22da); RF-104 remains open |
| `World/Equipment-and-Commerce/CATALOGUE-AUTHORITY-INDEX.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 75093ca |
| `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` | Inventory/Core Inventory.md; Inventory/Signal Lost Inventory.md | Partial — withheld product and listing IDs remain; batch commit 1799593, c4283d6, b5f1355 |
| `World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 2408ad0 |
| `World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered, reconciliation open — category count overlap unreconciled; batch commit 0e24159 |
| `World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 36bfe53 |
| `World/Equipment-and-Commerce/DZ-LOCAL-CANDIDATE-ASSESSMENT.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit be2fea7 |
| `World/Equipment-and-Commerce/DZ-WATER-VESSELS.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit b2d89ca |
| `World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 042a3d0 |
| `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Partial — held or mixed EQ entries remain; batch commit 75093ca |
| `World/Equipment-and-Commerce/MARKET-PRODUCTS.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/MARKET-RECONCILIATION-R7.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/MARKET-RETAIL-ACCESS-R10.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/MARKET-VEHICLES-R9.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 7aac449 |
| `World/Equipment-and-Commerce/MARKETPLACE-OPERATIONS.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered, reconciliation open — F18/F18B financing, wallet and Means wording not compared; batch commit 18e3dd4 |
| `World/Equipment-and-Commerce/MARKETPLACE-TOOLS-EXPANSION.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Blocked — not migrated; automatic approval review rejected the write (weapon-related content) |
| `World/Equipment-and-Commerce/PACKAGED-FOOD-RATIONS.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered, reconciliation open — 1.6 lb versus 756 g unreconciled; batch commit 291c221 |
| `World/Equipment-and-Commerce/RETAIL-EXPANSION-R6.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/RETAIL-EXPANSION-R7.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Excluded — historical provenance only per Catalogue Authority Index |
| `World/Equipment-and-Commerce/RETAILER-REGISTRY.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Blocked — not migrated; automatic approval review rejected the write (weapon-related content) |
| `World/Equipment-and-Commerce/STARTING-INVENTORIES.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit c337eb6 |
| `World/Equipment-and-Commerce/STARTING-INVENTORIES.md` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit c337eb6 |
| `World/Equipment-and-Commerce/VETERINARY-ARCHETYPE.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 042a3d0 |
| `World/Setting/ANOMALY-CATALOGUE.md` | Worldbuilding (subject review pending) | Recovered — batch commit 08963df |
| `World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md` | Worldbuilding (subject review pending) | Recovered — batch commit d35e40a |
| `World/Setting/CORPORATE-AND-RETAIL-GUIDE.md` | Worldbuilding (subject review pending) | Recovered, reconciliation open — name screening and historical contradictions open; batch commit f4c5d0e |
| `World/Setting/CRIMINAL-ORGANIZATION-CLASSIFICATION.md` | Worldbuilding (subject review pending) | Recovered, reconciliation open — faction and name conflicts open; batch commit 76fada4 |
| `World/Setting/DEAD-ZONE-WORLD-EXPANSION.md` | Worldbuilding (subject review pending) | Recovered — batch commit c8e9ec0 |
| `World/Setting/HAZARDS-AND-ANIMALS.md` | Worldbuilding (subject review pending) | Recovered — batch commit 50258d2 |
| `World/Setting/ORGANIZATIONS.md` | Worldbuilding (subject review pending) | Recovered, reconciliation open — faction and name conflicts open; batch commit 76fada4 |
| `World/Setting/REGIONS-AND-SETTLEMENTS.md` | Worldbuilding (subject review pending) | Recovered, reconciliation open — relationship to 2051 atlas and Zero Day location unreconciled; batch commit 922ab8d |
| `data/dead-zone/DEAD-ZONE-CATALOGUE.json` | Inventory/Dead Zone Inventory.md | Partial — legacy IDs and supplier links withheld; batch commit 8405e8d, c8accf8, 38cbd49 |
| `data/dead-zone/commerce-channels.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 74d8d5b |
| `data/dead-zone/equipment-catalogue.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered, reconciliation open — GM review flag differences open; batch commit 8405e8d |
| `data/dead-zone/proprietor-identities.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 6027544 |
| `data/dead-zone/settlement-payments.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 9f6a7a2 |
| `data/dead-zone/settlement-pricing.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered, reconciliation open — GM review flag differences open (12 equipment, 111 channel); batch commit c8accf8 |
| `data/dead-zone/supplier-branches.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 226979e |
| `data/dead-zone/supplier-master-inventories.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Partial — legacy supplier links withheld; batch commit 8405e8d, 38cbd49 |
| `data/dead-zone/supplier-operations.proposed.json` | Inventory or Rules and Mechanics (authority/status review; legacy records excluded) | Recovered — batch commit 6027544 |

## Open work at baseline

PR #185 and #186 are outside the pinned source baseline. Review for useful changes without merging automatically. Inventory will be separated into three files per the newer creator directive. Verify pending changes and final source coverage before changing authority.

## Disclosure gate

The destination is public. Do not migrate GM-only or restricted source material until repository access and publication boundaries are explicitly resolved.

## Retroactive verification — 2026-12-10

The 11 previously migrated subjects were compared against pinned source text. Character Creation and Attributes together account for every nonblank source line in F07.2–F07.12 (heading normalization only). Foundation Summary was restored and both F16 documents were migrated into Social Interaction, with source-text readback verification. Skills and Competencies remain incomplete; no abbreviated roster may be declared complete. Occupational structured fields and character sheet requirements remain unresolved. Original repository unchanged. Final mechanical reconciliation, link repair and disclosure review are still required. Follow AGENTS.md before proceeding.

## Inventory rules verification

F17–F17D consolidated in Rules and Mechanics/Inventory Rules.md. Committed file verified against intended text; F17A–C preserved verbatim, F17 software-only sections and F17D item-specific restricted-equipment examples remain in the original source. Actual item catalogues and cross-subject references still pending. No new rules or price values assigned.

## Economics and trade verification

F18–F18C consolidated into Rules and Mechanics/Economics and Trade.md. Committed content verified by readback; F18A and F18C preserved verbatim. Three application-specific paragraphs in F18/F18B were replaced with tabletop wording or source pointers. Original source remains intact. No prices, terms, numerical defaults or approval statuses changed intentionally. Final review must confirm the excluded paragraphs contain no unique gameplay requirements, reconcile historical references, and verify consistency with the three era inventories and character creation.

## Tabletop-only cleanup and travel verification

Reviewed all 14 existing subject files for application-specific prose. Revised Game Foundations, Character Creation, Time and Actions, Economics and Trade, and Inventory Rules; readback matched the intended edits. Previous source-text verification predates these editorial changes; final source review must ensure no unique gameplay provisions were removed. F19–F19D are consolidated in Rules and Mechanics/Travel and Environment.md; all five original source texts were verified verbatim by readback. No new mechanics or numbers introduced. Cross-subject dependencies and playtest status remain open.

## Survival, disease and agriculture verification

Six pinned source documents consolidated into three subject files. Each committed file was read back and every source document was confirmed verbatim within its assigned subject. Distinct approval and proposal statuses preserved, including unresolved subsistence affordability and agricultural dependencies. No application interface specifications added. Historical test references are not new software requirements or a claim of gameplay completeness. Cross-subject links, supporting data, and final tabletop reconciliation remain open.

## Crafting, construction and property verification

Eleven Markdown source documents consolidated into three subjects, readback verified. Ten sources reproduced verbatim; the progressive crafting plan excludes a software supplier-portal phrase. The structured crafting recipe, material, discipline, crosswalk and purchase records and construction material/equipment data remain pending reconciliation. No new mechanics, values or approval changes. These subjects are not certified complete; cross-subject links and source authority checks remain open.

## Factions, world simulation and optional rules verification

Eight pinned Markdown sources consolidated into three subject files. Six reproduced verbatim; F27 and F28 are tabletop extracts with software sections removed or restated. All destination writes were verified; F27/F28 remain partial until every omitted or modified passage is checked for unique gameplay requirements and remaining mixed software/audit prose is removed. No new mechanics or approval changes intended. Generic GM-only visibility rules are included, not actual confidential setting dossiers. Final mechanical reconciliation and supporting structured configuration coverage remain open.

## Combat and investigation migration

Two subject files established; committed text verified by readback. F15 investigation/evidence source preserved verbatim. Seven other Markdown sources are partial extracts, not complete migrations. Detailed equipment tables, operational examples and associated procedures remain in the original source; abstract game procedures require further reconciliation. FIREARM-COMBAT-STATS.json remains pending abstraction review. No new game values assigned. All 26 planned rules subject files now exist, but the folder is not complete and source authority has not transferred.

## Supplemental authority discovery — 2026-12-10

| Source | Destination | Status |
|---|---|---|
| `Development/DESIGN-NOTES.md` | Existing subject files only; no standalone duplicate decision register | Pending — source authority and unique tabletop content reconciliation |
| `Rules/Optional-and-Configuration/F28-module-manifest.v1.json` | Rules and Mechanics/Optional Rules.md | Compared — 163 owner and preset rows matched; software rows excluded; one mixed F27 package rule flagged (inventory checkpoint after bde22da) |

## Rules-folder audit — 2026-12-10

Re-read all 26 destination files on main; all exist. This is a source-reference and content-gap screening, not a complete line-by-line audit. Confirmed partial areas: F09/F09B, 550 competency records and 2,750 progression rows, structured occupation profiles, F12/F15 extracts, structured crafting and construction material/recipe records, F27/F28 and module manifest, glossary, authoritative calibration/decision sections in DESIGN-NOTES, F10C sheet fields, inventory and food/resource supporting tables. Original relative links persist in multiple subjects and require repair. Mixed historical software/test prose remains in multiple files, especially Optional Rules. No authority transferred. Do not proceed to worldbuilding until unique tabletop rules and required supporting records have been reconciled or explicitly assigned to later approved subject files; do not copy implementation or confidential content. Source discovery extends beyond the original 171 manifest-derived rows; repository-wide completeness is not established by this screening. No gameplay values changed by this audit.

## Retained branch and PR assignments — 2026-12-10

All eleven outstanding non-main sources are assigned below. This is a source-discovery disposition, not completion or approval. Subject filenames without a folder refer to Rules and Mechanics unless otherwise noted. Planned destinations are labels for existing owner-directed organization, not authorization to create empty files or begin deferred publication/history work. Review against pinned baseline and current authority; keep original sources intact. No software implementation, restricted material or unapproved values may be copied. Reconcile during the assigned subject's review; do not block wider source discovery solely on these assignments.

| Source | Assigned subject | Pending reconciliation |
|---|---|---|
| Blackbox-Protocol: `organizations-factions-development` | History/Core History.md (planned); Factions and Followers.md only for distinct approved gameplay provisions | Compare 16 historical profiles with current canon and approved renames; disclosure review before copying. |
| Blackbox-Protocol: `ge03-manuscript-development` | History/Core History.md (planned) | Compare historical chapter and global events with successor records; preserve only authoritative, nonduplicative public history. |
| Blackbox-Protocol: `publication/core-quickstart-foundation` | Existing rules subjects where unique; Quick Start publication work deferred | Separate research/outlines from unique approved paper-play requirements; reconcile with F29 and newer Quick Start scope. |
| Blackbox-Protocol: `qs01-publication-reconciliation` (closed unmerged #47) | Optional Rules.md; Game Foundations.md where applicable; publication work deferred | Compare successor #60 and current F28/F29, preserve approval and disclosure boundaries; no rollback to older rules. |
| Blackbox-Protocol: open PR #42 | Inventory Rules.md; Core and Signal Lost inventory files (planned) | Reconcile null-only Proposed marketplace overlay against canonical records; no promotion or automatic stock assumptions. |
| Blackbox-Protocol: open PR #185 | Construction.md | Compare paper-first construction pricing against current approved values; retain unresolved scope. |
| Blackbox-Protocol: open PR #186 | Three planned era inventory files | Use snapshot as supplemental reference only; independently reconcile identity, counts, authority and era separation. |
| Blackbox-GM-Command: `claude/project-thread-4j5hxc` (#85) | Investigation.md; Time and Actions.md; Game Foundations.md (disclosure requirements only) | Compare generic player/GM information boundaries; exclude notifications, interface and implementation. Do not expose restricted content. |
| Blackbox-GM-Command: `claude/project-thread-sfetx8` (#78) | Dead Zone Inventory.md (planned) | Legacy supplier provenance only; canonical 15 chains, 78 settlements and 15 master inventories take precedence; check unique legitimate records and status. |
| Blackbox-GM-Command: `inventory-block-5-completion` (#86) | Inventory Rules.md; Economics and Trade.md | Review Proposed stock defaults, stock initialization and returns against canonical decisions; never adopt code as independent rule authority. |
| Blackbox-GM-Command: `inventory-marketplace-integration` (#82) | Economics and Trade.md; Inventory Rules.md | Compare order, return, settlement and custody concepts with existing tabletop rules; exclude software implementation and retain unresolved decisions. |

Branch accounting: 205 non-main branches screened, 194 excluded as independent tabletop sources, 11 retained and now assigned (four original divergent, four supplemental, three original open PRs). Assignment does not change exclusion counts or authorize merges. Main-branch supplemental source audit remains outstanding.

## Supplemental main-branch source screening — 2026-12-10

Recursive inventories: GM Command 622 files, Publisher 22, website 276, standalone Dice Tray 126; no truncation. This is targeted discovery and screening, not full file-by-file content certification. Candidate mappings below are pending unless explicitly noted.

| Source group | Assigned subject | Disposition |
|---|---|---|
| GM Command main: approved OS decisions, Financial, Missions and Jobs, Shop and Trade | Economics and Trade; Inventory Rules; future adventure material | Compare compensation, credit, exchange and GM authority; exclude application behavior. |
| GM Command main: Inventory Stock and Alerts | Inventory Rules; Economics and Trade | Compare dated implementation contract against later canonical restock decisions. |
| GM Command main: Rules Coverage, Campaign Plan, Character Creator Plan, Optional Rules Plan, Evidence | Existing rules subjects; GM reference aids and character sheets | Reconcile canonical references, superseded decisions and generic disclosure; no implementation migration. |
| GM Command main: generated reference and three catalogue/module JSON files | Competencies, Occupations, Optional Rules and era inventories as applicable | Check source revision and parity; generated records are not independent authority. |
| Website main: world/core/global-events.md and historical-timeline.md | Core History (planned) | Different blobs from original repository; compare substantive public history; overview blob identical. |
| Website main: corporation Markdown, supplier page, public game/book descriptions | Corporate History; Dead Zone Inventory; publication scope | Compare against original public canon, canonical supplier data and F29; no web layout migration. |
| Publisher main: prototype manuscript fixtures | No gameplay destination | Read sample chapter and reference: explicitly synthetic layout fixtures, not approved rules; exclude these files. |
| Standalone Dice Tray main: README and implementation | Game Foundations (reference only if needed) | README describes software and dice behavior; compare dice terminology against current canonical rules; no app migration. |

Website public overview verified byte-identical by blob SHA. Global events and timeline differ from original public copies; do not infer direction of authority from length. Corporate records still need comparison. Main-branch software code and generated data have not undergone exhaustive semantic parity review. No gameplay files changed; no whole repository newly excluded.

## Tabletop source-location closure — 2026-12-10

Original main tree verified untruncated: 1,037 files at pinned baseline c7802a998b21f92d883dadb69f96e56fb7d1db89. All top-level source groups screened by path. Supplemental main inventories and 205 non-main branch dispositions are recorded above. This closes broad location discovery at folder/source-group level, not exhaustive semantic content parity. Owner directs tabletop only and defers character-sheet correction. No further software audit workstream.

| Original source group | Assigned subject or disposition | Notes |
|---|---|---|
| Rules/ (57 files) and Mechanics/ (30 files) | 26 existing Rules and Mechanics subjects | Existing register mappings; include glossary, session zero, remaining data and source authority. |
| World/Equipment-and-Commerce/ (26), data/dead-zone/ (9), Mechanics supporting records | Three era inventory references and owning rules subjects | Use catalogue authority index; reconcile revisions, proposals and overlap; no software or restricted operational content. |
| World/Characters/ (3) | Character Sheets and GM Resources | Pregens, NPC archetypes, character companion; verify status and disclosure later. |
| Resources/Character-Sheets/ (20) | Character Sheets | December 6 five-page blank PDF is working paper sheet; six pregen PDFs, December 3 three-page PDF and trackers PDF retained as sources; structure and README are authority notes. Nine PDFs total. HTML/generators excluded from migration; mechanical and visual corrections deferred. |
| Resources/GM-Support/ (19), Resources/Reference/ (5) | GM Resources and existing owning rules subjects | GM-01 through GM-18, open-world walkthrough, charts, mission boards, random tables and supporting content; disclosure and abstraction review. |
| History/Core (43), Signal-Lost (8), Dead-Zone (5), Shared (15), Reference (21), Website (23) | Public history by era and subject | Preserve public canon and approved/proposed distinctions; compare website copies and live https://blackboxprotocol-ttrpg.com when accessible. |
| History/GM-Classified (21); data/visibility (6) | Original restricted sources only | Do not copy confidential content or visibility implementation into public destination; retain source pointers and review publication boundaries separately. |
| World/Setting (8), World/Travel (1) | History, worldbuilding and owning rules subjects | Reconcile organizations, regions, settlements, anomalies, hazards and transport against existing canonical records. |
| Adventures/ (6), Publications/ (41) | Deferred adventures and manuscripts | Preserve original drafts, design notes, handouts, outlines, publication scope and status; no new production or confidential adventure disclosure. |
| Resources/Artwork (5), Resources/Publication-Standards (1) | Deferred publication assets | Preserve existing art and print standards; no redesign now. |
| Development/Playtesting (26), Audits (113), Archives (20), DESIGN-NOTES, owner decision log, gap register and remaining development records | Owning subjects and deferred playtest resources | Source pointers only; screen for unique approved tabletop decisions and human playtest forms, not software/test implementation; historical reports are not approval. |
| Development/Licensing, Marketing, Roadmaps; marketing/ | Deferred publication and project records | Retain original sources; no software or marketing workflow migration. |
| Development/Software, dice-tray, scripts, tests, tools, workflows and implementation files | Excluded as migration targets | No further software audits. Existing authority references can be consulted only to locate written tabletop sources, not to recreate application behavior. |

Live website access attempted 2026-12-10 and unavailable to browser retrieval; repository public copies remain identified, live comparison deferred to history reconciliation. No source copied or deleted. Next: reconcile existing tabletop rules subjects and supporting written data, then inventories and public history; publication and character sheet correction remain deferred.

## Substantive comparison — Block 1 (2026-12-10)

Pinned source revision `c7802a998b21f92d883dadb69f96e56fb7d1db89`. Destination main read before source comparison. 30 source documents/records reviewed in this block: 28 ordinary Markdown documents and two catalogue records (29 Markdown and one JSON total). Comparison checks each nonblank source line for literal occurrence in assigned destination text (F07.2–F07.12 across Attributes and Character Creation); catalogue comparison checks identifiers and row representation, not semantic field parity. Line presence is not proof of correct order, approval precedence, complete dependencies or gameplay readiness. No gameplay edits.

| Source (original paths in register) | Source lines / records | Unmatched lines / finding | Disposition |
|---|---:|---|---|
| F01 | 35 | 1 software reference | Scope exclusion review |
| F02 | 40 | 1 mixed passage | Verify tabletop meaning preserved |
| FOUNDATION-SUMMARY | 53 | 5 software specifications | Excluded |
| CANON-AND-SESSION-ZERO | 41 | 1 table logistics entry | Verify tabletop meaning preserved |
| R01-R06 | 42 | 0 | Text present |
| F07.1 | 158 | 0 | Text present |
| F07.2-F07.12 | 74 | 0 | Text present |
| F07A | 82 | 1 mixed age-trade/sheet status passage | Verify printed requirement and status preserved |
| F07B | 22 | 0 | Text present |
| F08 | 25 | 0 | Text present |
| CAREER-INDEX | 556 | 0 | Text present |
| OCCUPATION-PACKAGES | 3111 | 0 | Text present |
| F10B | 64 | 0 | Text present |
| F10C | 26 | 24 | Review-only sheet reconciliation; defer to Character Sheets, check unique paper field requirements |
| OPEN-LEARNING-TRAINING-RULES | 17 | 0 | Text present |
| TRAINING-PROGRESSION-REVISION | 14 | 0 | Text present |
| F10 | 50 | 0 | Text present |
| F10A | 42 | 0 | Text present |
| F09 | 20 | 15 | Partial extract; distinguish historical audit prose from authoritative tabletop decisions |
| F09B | 65 | 65 | Proposed examples not reproduced verbatim in Skills; compare existing paraphrases and retain abstract game coverage |
| SKILL-NOTES (blob ae0330117c089369f6b0dc60b603da24bf483277) | 550 unique IDs, 2750 level rows | All 550 IDs found; 0 literal per-level rows in destination | Partial; recover eligible tabletop progression and assessment content, not new mechanics |
| OCCUPATION-INDEX.json (blob 2ff65404c28a5cebeb7209cca0aef6c788a572fb) | 352 profiles, 335 careers, 862 tags | All 352 profile IDs found; no career/tag IDs found in Occupations.md | Structured-field parity unverified; compare semantic mapping before deciding what is missing |
| F11 | 36 | 3 | Verify modified passages |
| F11A | 62 | 0 | Text present |
| F13 | 38 | 0 | Text present |
| F13A | 50 | 0 | Text present |
| F14 | 17 | 0 | Text present |
| F14A | 67 | 0 | Text present |
| F16 | 24 | 0 | Text present |
| F16A | 64 | 0 | Text present |

The 30-source count includes 28 ordinary Markdown documents plus SKILL-NOTES Markdown and OCCUPATION-INDEX JSON. 19 ordinary Markdown sources have zero unmatched lines; 9 ordinary Markdown sources have differences. No genuine design gap established by this block. Do not rebuild existing mechanics. Preserve original source, proposal status and disclosure restrictions. Remaining substantive comparison includes other canonical source documents, current decision records and assigned retained sources. No software audits or gameplay changes authorized.

## Historical preservation audit — reopened branch exclusions, block 1

Original repository pinned main c7802a998b21f92d883dadb69f96e56fb7d1db89. First 30 branches in alphabetical API listing (archive/pre-c5-layout-2026-12-03 through audit/f22e-ownership) returned complete trees. Compared tabletop candidate blob identities against pinned main globally, including renamed paths. Each branch has differing candidate revisions; none is cleared solely on merged ancestry. First ten candidate counts: 64,57,68,66,69,56,58,60,61,65 (initial filter); next twenty: 58,59,61,67,73,73,73,74,61,72,57,58,64,66,63,68,68,68,66,67. Counts include repeated versions and historical reports; not counts of lost mechanics. Deduplication and semantic review remain open.

Archive notes/DESIGN-NOTES.md at 7f2fc05a6cb039223298cf383dcd1d2b104cf081 compared to current Development/DESIGN-NOTES.md: 1422 nonblank historical lines, 1398 literal matches, 24 differences; 8 resolved by path normalization, 16 still need classification. Review topics: historical gap and NPC decisions, facility upkeep, glossary links, anomaly scope, competency and occupation records, canon principles, starting funds, manuscript references and financing; software-only portions excluded. No loss or supersession inferred from difference alone. Blocks 5–7 decision heading survives in main. Prior conversation summaries identify candidate decisions, not independent proof of source preservation. Full historical chat retrieval remains pending. No gameplay changes.

## Historical preservation audit — block 2

Original branch listing positions 31–60, audit/f28-resolve through claude/block4-crafting-economy; all 30 trees complete. Candidate counts in order: 59,67,72,72,62,60,70,61,64,65,63,61,61,60,60,42,42,42,182,44,1,47,88,0,3,4,45,44,44,44. Counts are historical blob differences, not unique missing content. RF07 glass-dollar branch has zero candidates under current filter. Priority source paths absent at same path on main: World/Equipment-and-Commerce/MASTER-INVENTORY.md (f2da442d544ff2c22e546120a86143fc80c8ab41; blob 344f397c0706b3b6fabfeb7e7a556b1841903074), MARKET-DEFAULTS-R11.json (109fe9d24fa614bd393263ef63dc5423221db01c); former F17A availability and F18B market procedure paths; pre-C5 notes. Read master inventory source and current catalogue authority index; full content parity still pending. ChatGPT and Claude branch families require semantic comparison. 60/205 snapshots screened, not 60 cleared. Prior block committed separately. No gameplay changes.

## Historical preservation audit — block 3

Original branch listing positions 61–90, claude/block5-survival-equipment through claude/data-completion-c3-rf106; all 30 trees complete. Candidate counts in listing order: 44,44,18,13,14,74,72,69,74,68,68,69,69,61,64,65,63,62,62,69,70,62,63,64,68,69,62,39,49,23. Screening compared global blob identity against the pinned original main, using document/data extensions and excluding obvious implementation paths. Counts include repeated revisions and are not missing-rule counts; filter is preliminary, not a semantic scope determination. Positions 67–90 yielded one repeated absent-at-original-path revision, Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md, blob 72e863fdad8fc50b57a676160475e4615be381b4, example branch tip 9d6cac3274c97179777aefd327dfbfcecd68cd45, observed in 20 branches. Positions 61–66 were screened in the prior session with a narrower absent-path reporting filter; full absent-path reporting for those six remains pending. F17A successor parity and all historical candidate semantic dispositions remain open. Checkpoint: 90 original branch snapshots screened; denominator 205 is the combined inventory of 176 original and 29 supplemental non-main branches per AGENTS.md, not 205 original branches. No new exclusions, gameplay changes, source modifications or authority transfers.

## Historical preservation audit — block 4

Original branch listing positions 91–120, claude/dr05-f22c-gaps through claude/pregens-ten; all 30 trees complete. Counts in order: 78,78,78,78,78,77,77,77,75,81,66,75,77,78,78,28,82,62,25,23,24,25,54,29,60,48,45,43,168,164. Global blob comparison against pinned original main; preliminary document/data filter, not semantic disposition. F17A former path has another distinct revision, blob 081534fb4c7bbb66654b6501656cc84e51592e74, example tip 38ab1df92a24e3c6591dd82bb9f19883e4c195ec, present in 14 branches in this block. Historical pre-reorganization trees at pregens-full-points (d2959a4894493dd5446ba1e4c26ed5d25a9d6356) and pregens-ten (ecf1c6e8f52278964f17d4f5777f2026c8deae7d) contain old paths across docs, lore, manuals and notes, including distinct pregen and character-creation revisions, solo introduction, printable character sheet and trackers. Prioritize these for rename-aware semantic comparison, including disclosure review; do not equate old paths with missing rules. No content copied or authority changed. 120/176 original non-main snapshots screened (120/205 combined); no new exclusions. Existing-path differences remain pending.

## Historical preservation audit — block 5

Original branch listing positions 121–150, claude/preset-penalty-clarification through claude/rf93-dr-matrix; all 30 trees complete. Candidate counts in listing order: 33,152,160,160,153,135,164,162,88,163,163,164,164,160,167,134,134,135,47,5,49,52,45,48,52,62,78,62,80,80. Absent-at-original-path candidate counts: 0,148,156,156,149,131,160,158,0,159,159,160,160,156,163,130,130,131,0,0,0,0,0,0,0,0,1,0,1,1. Historical project-thread families contain pre-reorganization tabletop sources; prioritize rename-aware comparison of paper character sheets, pregens, occupation records, design decisions and solo adventure sources. Absent-path identities for the last three nonzero RF branches remain to be resolved; counts only, not unique missing content. Preliminary document/data filter does not establish semantic scope or preservation. Owner paper-only presentation standard recorded in AGENTS.md at commit 40ec883; no software migration or gameplay changes. 150/176 original snapshots screened (150/205 combined). No new exclusions or authority transfers.

## Historical preservation audit — block 6

Original branch listing positions 151–177, excluding main at position 171 (26 non-main branches), claude/rf94-decisions-rf70-reconciliation through retail-expansion; all 26 trees complete. Candidate counts in order: 63,46,7,43,43,11,44,16,43,39,93,93,15,160,76,80,78,76,77,75,79,82,80,77,68,185. Absent-at-original-path counts: 0,0,0,0,0,0,0,0,0,0,0,0,15,156,0,2,0,0,1,1,2,81,4,0,1,171. Historical GE03 cross-era audit and manuscript, approved organization histories, Quick Start foundation records and pre-reorganization player handbook, retail and history sources remain semantic comparison candidates; Dice Tray historical design notes and Quick Start references only, no software migration. Repeated F17A revisions match earlier recorded candidates. Global blob comparison against pinned original main with preliminary document/data filter, not semantic disposition. Original branch enumeration verified 177 entries including main (176 non-main); all 176 screened, 29 supplemental non-main branches remain for historical screening. Earlier partial reporting gaps remain open. No new exclusions, gameplay changes, source modifications or authority transfers. Screening completion is not substantive preservation or paper-play readiness.

## Historical preservation audit — block 7

Supplemental branch inventory reconfirmed: GM Command 24 non-main, Publisher 3, website 2, Dice Tray 0; all 29 branch trees complete. Compared global blob identity against each repository's main snapshot: GM Command 44a90283eefcfbd97e226f949f5c77a18d8c1dc3; Publisher 70e7a3e6a807459fd238152588bf1e70c7ab79dd; website 7ce2eb160d1492769ef0e1eaacccc2e64307fad6. GM Command document/data candidate counts in alphabetical branch order excluding main: 15,7,7,7,3,7,7,6,8,0,13,14,16,5,5,0,3,3,0,1,3,3,3,13. Recurring secondary evidence includes historical approved-decision and rules-coverage documents, generated reference/market data, legacy supplier data; no software behavior or generated data promoted to tabletop authority. Publisher counts 0,8,0; package specification and publication templates are secondary publication evidence, implementation excluded. Website counts 10,8 (HTML included); retain public history/game/book and supplier content for targeted parity, exclude website implementation. Dice Tray main only; no historical branch. Preliminary extension/path screen, not semantic clearance; code-only prior unresolved findings remain subject to paper-rule authority comparison, not software migration. 205/205 historical branch snapshots screened across repositories. Earlier reporting gaps, main content review, deduplication, substantive parity, prior conversation decisions, printable sheet checks and disclosure review remain pending. No new exclusions, source modifications, gameplay changes or authority transfers.

## Historical deduplication — block 8A

Re-screened original branch positions 1–30 against pinned original main c7802a998b21f92d883dadb69f96e56fb7d1db89 using a consistent document/data extension filter (md/json/csv/txt/pdf; obvious implementation directory exclusions). Exact global blob identity against main, then within each six-branch batch. Positions 1–6: 544 occurrences, 294 distinct blobs, 250 repeated; 7–12: 395/116/279; 13–18: 447/137/310; 19–24: 408/123/285; 25–30: 430/108/322. Total 2224 occurrences, at most 778 distinct blobs across these batches, at least 1446 repeats (65.0%). Cross-batch overlap not yet computed; no global unique count claimed. This filter differs from earlier screening filters, so counts are not directly comparable. Source provenance remains in original branch trees; no deletion, gameplay change, software migration, or semantic disposition. Next: positions 31–60; ultimately need global hash union and subject-level canonical comparison, including disclosure restrictions.

## Historical deduplication — block 8B

Re-screened original branch positions 31–60 against pinned original main using block 8A filter and exact blob identity within each six-branch batch. Positions 31–36: 420 occurrences, 130 distinct, 290 repeated; 37–42: 414/131/283; 43–48: 679/275/404; 49–54: 629/383/246; 55–60: 189/75/114. Block total 2331 occurrences, at most 994 distinct, at least 1337 repeated. Cumulative positions 1–60: 4555 occurrences, at most 1772 distinct, at least 2783 repeated (61.1%). Cross-batch union not computed; no global unique count claimed. All trees complete. No source deletion, gameplay changes, software migration, or semantic disposition. Next positions 61–90.

## Historical deduplication — block 8C

Re-screened original branch positions 61–90 against pinned original main using block 8A filter and exact blob identity within each six-branch batch. Positions 61–66: 207 occurrences, 136 distinct, 71 repeated; 67–72: 420/102/318; 73–78: 384/103/281; 79–84: 390/93/297; 85–90: 310/146/164. Block total 1711 occurrences, at most 580 distinct, at least 1131 repeated. Cumulative positions 1–90: 6266 occurrences, at most 2352 distinct, at least 3914 repeated (62.5%). Cross-batch union not computed; no global unique count claimed. All trees complete. No source deletion, gameplay changes, software migration, or semantic disposition. Next positions 91–120.


## Phase 7.1A — foundational reconciliation (2026-12-10)

Owner reconfirmed seven attributes. F07.2 four lines absent in Character Creation are preserved in Attributes, with controlling cross-reference; no restoration required. F07A age-trade status and printed-sheet recording requirement survive the paper-focused rewrite; sheet correction deferred. R01–R06: 42/42 nonblank source lines present; precedence review remains open. F09 approved supporting-prerequisite equivalency and CDR revision restored verbatim from pinned source in Skills.md, commit 016c6bcb52f55aeca5942f85a01e83dd2f097c50, exact readback verified. Historical audit prose not promoted to rules. Remaining: foundation mixed passages, F09B examples, competency-level and occupation-field parity, other subject reconciliation. No new mechanics, software or authority transfer.


## Phase 7.1B — Game Foundations (2026-12-10)

Compared F01 (35 nonblank lines), F02 (40), FOUNDATION-SUMMARY (53), CANON-AND-SESSION-ZERO (41) against destination. Eight unmatched lines involve mixed or software-specific passages. Applied 18 targeted paper-scope editorial replacements in Game Foundations.md, commit 8e26d013cd62080ad0c16a8c8ee773a3e9c643d6; exact readback verified. Approved design principles, manual play, campaign continuity, materials and Session Zero retained. Historical source text remains in pinned original. No numerical or approval changes. Current preset precedence and cross-reference validation remain pending; this is not full foundation certification.


## Paper-only editorial cleanup checkpoint — 2026-12-11

Owner requires exclusively paper tabletop gameplay documents. All 26 rules documents screened at the prior verification baseline; remaining identified technical citations corrected, with targeted readback checks. Final correction commits: ae8b6da (Agriculture), c7c6046 (Inventory Rules), cbf5e4c (Social Interaction), 0c20abd (Time and Actions), 26c142b (README). Psychology also rechecked. Governance directive bcf87d3 verified. Preserve in-world technology and fictional character occupations; historical source provenance and exclusion records remain in governance only. No new mechanics or intentional balance or approval changes. No original repositories modified. Identified paper-scope cleanup findings closed; exhaustive semantic verification, source-rule parity, cross-rule dependencies and human playtesting remain open. Resume substantive Phase 7.1 reconciliation rather than repeat preliminary screening.


## Phase 7.1C — resolution precedence (2026-12-11)

Verified N-011 against pinned source GAP-REGISTER, GLOSSARY-AND-RULES-INDEX and CONDITION-FUNCTIONAL-COVERAGE-2026-12-06: creator Option B retires standalone Condition Rating; existing subject rules retain ownership, R05 removes separate psychological pressure die, R04 remains independently optional. Resolution updated in 8732a6ae00fe6a84d99e6d45712d2cf0cc386c69. Verified F28A/F28B controlling provisions: Resolve concept approved, detailed procedure Proposed, off in all presets except explicit Custom playtest with table agreement; Forgiving does not activate it. Contradictory summary wording clarified in 488677234c3695f14aa6cb6c52cdb9ef437c4030. Both exact readbacks verified. No new numeric rules or approval promotions. Detailed competency and occupation parity next; full cross-rule verification and character sheet comparison remain open.


## Repository scope and preliminary tabletop completeness audit — 2026-12-11

Pinned destination baseline 5804bc421a80ea723ba60b608d704cc2d6e1b774: complete untruncated tree, 29 Markdown files (26 rules subjects, 3 governance). All 29 retrieved and screened; no matches for targeted companion-product, implementation, technical test or script terms in gameplay files. Governance exclusion/provenance records retained. This is a targeted scope screen, not exhaustive semantic certification. README plan enumerates 55 subject files: rules 26/26 present; history 0/4, inventory 0/3, worldbuilding 0/8, GM 0/4, adventures 0/4, characters 0/2, publications 0/4. Presence is not completeness. Existing subject headers explicitly identify partial combat/investigation abstractions, competency assessment/resource/level records, occupation structured-field parity, crafting discipline/material/recipe references and construction material/equipment records as incomplete. Inventory catalogues absent; cross-rule links, approval precedence, table execution, character sheet concordance and playtesting outstanding. Prioritize recovery of existing approved paper content and abstract game procedures; no new mechanics or placeholder files. Source authority unchanged; missing destination files do not establish missing original content. Public disclosure boundary remains in force. No gameplay edits made by this audit.


## History migration — initial public history block (2026-12-11)

Owner directed migration in README subject order beginning with History. Created four substantive destination files (not placeholders) from pinned original c7802a998b21f92d883dadb69f96e56fb7d1db89: Corporate History (05-CORPORATE-HISTORY.md, 9ad57288baa66aeb6bd2494dd34417f1739360b2); Core History (History/Website/Core/OVERVIEW.md, a54999e3a7756d60ac0babbd62b372d8cb31d231); Signal Lost History (07-SIGNAL-LOST-HISTORY.md, 63251b73c4808d4b81e938b52fca002e6f04b006); Dead Zone History (08, 08A, 08B histories, a06c847f60bd4a728a7211051a153db00f9e69e0). All six source texts exact-match verified against destination readback. Dead Zone contains 21 distinct region IDs and 78 distinct settlement IDs; 08A/08B retain creator approval dated 2026-12-02. Expanded histories, website comparison, chronology, corporate identities, infrastructure and disclosure reconciliation remain pending. Older Core manuscripts must be checked against later disclosure rulings before inclusion; GM-classified documents excluded while destination remains public. No canon promotions or original source changes. Next: expand corporate public history and reconcile later published biographies before proceeding through Core, Signal Lost and Dead Zone; then inventory and remaining README subject groups.


## History expansion checkpoint — 2026-12-11

Core History: 06, 06A and public HW-02 through HW-04 recovered in 817846dd2cbea7616def131c30a40a5c0d8a8d81; three non-reader-facing editorial boundaries excluded. Corporate History: 05A expanded draft and 05K approved secondary retailer histories recovered in 03d15159bfddcf09f1c6e0a5ecabd8ba455288d3, exact source text verified apart from trailing whitespace. Both batches passed targeted paper-only screening and destination readback. Approval statuses retained. 05E still requires detailed public-history review; 05F, 05H and 05I are GM-reference records held for disclosure review. Remaining corporate, Core, Signal Lost and Dead Zone historical sources, branch and website reconciliation still open. No original source changes or canon promotions.


## History source precedence and cross-repository review — 2026-12-11

Owner directs latest substantive revision to be presumptive authority, subject to explicit creator approvals, disclosure rules and continuity. Do not restore older wording merely because it differs. Scope: seven Blackbox repositories only (Protocol, Tabletop, GM Command, Character Creator, Publisher, website, standalone Dice Tray); unrelated repositories excluded. Branch enumeration: 211 total (177 Protocol, 25 GM Command, 4 Publisher, 3 website, 1 Dice Tray, 1 Tabletop, 0 Character Creator). Earlier file-tree screening plus targeted historical recheck does not establish embedded-content completeness. Website corporate Markdown: 19/20 exact blob matches to pinned Protocol history; Cindrix differs editorially. Website global events and timeline are older differing sources; retain expanded main pending disclosure screening and embedded HTML comparison. GE03 main integration commit 6eb2030ba542d583c94d5e87d452af05ffddb858 (2026-12-06) is newer than development revision a4280e7b97e028879cbc6e647a1252eefc2ed909 (2026-12-05); subsequent main manuscript updates through 168c5c5ea5a25f7dc04c4730db43365de6408def (2026-12-09). GE03 public reconciliation and GE04 branch lines contained in main after whitespace normalization; development branch 76 unmatched lines predominantly expanded or reorganized. No wholesale restore. Specific tsunami warning dates, Katrina supply accountability and connected infrastructure wording remain possible omissions; verify individually before restoration. Earlier corporate facility headquarters uncertainty superseded by December 9 creator ruling. Corporate history recovery commits 0c07ef7fbf5617dfc9f623c9d5a985ac6851691e (partial 05E), b79007e97ca4d59799fc412896d542c9d99b5741 (Northreach public), d1d435292adf7d84119d86cf08acce8e30e88b06 (eight public dossiers), a0d009e44086af19f1c1712f5e975ba9101c0eac (nine), 24f16989828ed79f649a2255daaba22c039cf687 (two). All 20 original public corporate dossiers recovered; expanded family records and continuity review outstanding. No original source changes or canon promotions.

## Corporate reconciliation checkpoint — 2026-12-11

Owner supersedes earlier repository-visibility exclusion: fictional GM material may reside in the unified subject files; GM-only publication boundaries must remain explicit (AGENTS.md commits 1c55030 and 25449ec). Halden public headquarters statement restored and verified (c7909e2). Corporate History recoveries verified by source readback: 05D d41f4ca, 05G 3396274, 05F 74e7330, 05H 4227da8, 05I 39fa216, continuity matrix a37c60a, Northreach detailed 05E section 6dee6af, and 05C e212d8a. Latest approved appointments and governance decisions take precedence; proposed details remain proposed. All 20 public corporate dossiers have matching current source blob references; full passage-level audience and content review remains open. Source 05B (ed2ce6cd38162aeda40aac51202a067ee54f18d9) compared with GM master history (c04c4936e07d01588ff5f42f35c41cfce8ebdf2d): broad institutional lineage and contractor role align; individual fictional incidents remain proposed and are not established by this comparison. Preserve the source in place; detailed incident migration remains outstanding. Step 2 is not certified closed. Earlier GE03 tsunami, Katrina and connected infrastructure comparisons reported preserved; broader history and embedded website checks remain open. No original source changes or new canon.


## Cindrix 05B reconciliation — 2026-12-11

Owner approved the four fictional historical incidents (Ashfall 1994, Saltline 1999, Northlight 2006, Quiet Ledger 2014) at the narrative level. Corporate History commit e3be56b90aa1f5e6b8a6d211e3183da80abf2511 records names, years and broad historical outcomes within paired GM-only publication tags; destination readback verified. Source 05B blob ed2ce6cd38162aeda40aac51202a067ee54f18d9 remains unchanged. This resolves the incident-level canon approval gap, not full source parity. Other proposed fields, detailed operational material and remaining unreviewed 05B sections are deferred in the original source; passage-level audience review of earlier corporate recoveries also remains open. Step 2 remains open pending substantive disposition of outstanding content and final completeness verification. No new gameplay mechanics or original-source changes.


### 05B supplemental continuity checkpoint — 2026-12-11

Source inventory: 205 lines, blob ed2ce6cd38162aeda40aac51202a067ee54f18d9. Destination commit d39bc987efe6faaf2264cef815f4abd79bb16433 verified by readback. Recovered selected institutional continuity, proposed historical dates and character, corporate limitations, publication boundaries and unresolved relationships; existing 05C/05D retain authority. No additional canon promotions. Remaining detailed incident narratives, operational descriptions, Part III specifics and final development-direction section remain deferred in original source. Full parity not established; Step 2 stays open. No original source changes.


### 05B legacy and GM guidance checkpoint — 2026-12-11

Corporate History commit 5460555d600f2adb24c05f904cf8318686615eab verified by readback. Recovered selected non-operational narrative guidance and proposed legacy material from Part III (lines 159–183); no canon promotions or new mechanics. Source remains unchanged. Section accounting: lines 1–11 source status superseded only for four approved historical incidents; lines 12–88 institutional context addressed by earlier recoveries; lines 89–158 detailed origin and incident narratives not fully migrated; lines 159–183 selected narrative material recovered, not full text; lines 184–199 reconciliation and governance references addressed in prior checkpoint; lines 200–205 development-direction content remains deferred. These are section-level dispositions, not passage-level parity certification. Step 2 remains open; deferred source content is not deleted or represented as migrated.


### 05B historical reconciliation checkpoint — 2026-12-11

Corporate History commit 41420d52809d5bf920ab13cc9d4ec2a7e1979647 verified by destination readback. Recovered remaining broad early contracting chronology (lines 89–98), non-operational incident aftermath and narrative hooks (lines 99–158), and approved international setting development direction (lines 200–205) at summary level. Additional proposed details remain Proposed; December 11 incident-level approval is unchanged. Detailed operational descriptions intentionally not reproduced; original 05B remains intact. This accounts for the outstanding sections at a high level but does not establish full-text parity. Step 2 remains open pending independent corporate completeness and publication-audience audit. No original source changes or new mechanics.


### Independent corporate audit checkpoint — 2026-12-11

Destination Corporate History blob 0146b966b9b180efe5b00edbfba32570ea8c45dd. All 20 public corporate dossiers from Protocol main History/Website/Core/Corporations independently compared in four batches: 2,077 whitespace-normalized source lines longer than 25 characters matched, zero unmatched. Prior independent comparison of ten major corporate sources likewise returned zero unmatched among 1,052 lines under the same filter. All 12 GM-only boundary pairs balance without nesting. Outside-boundary explicit audience/GM-heading screen returned one player-safe audience declaration; this is a label screen, not a semantic passage classification. Short lines, ordering, duplicate occurrences, embedded website content and full audience classification are not certified by these tests. 05B intentional operational exclusions remain documented. Step 2 remains open pending remaining substantive audience review and source coverage; no source or gameplay changes.


### Public corporate dossiers — ordered full nonblank-line audit — 2026-12-11

All 20 public corporate Markdown source dossiers independently rechecked against destination Corporate History blob 0146b966b9b180efe5b00edbfba32570ea8c45dd, including short lines, headings and repeated occurrences. All 2,198 nonblank whitespace-normalized source lines occur in source order (subsequence comparison) for their respective documents; zero missing lines. This is stronger than the preceding length-filtered membership test but does not verify blank-line formatting, contiguous placement, semantic audience classification or independent website HTML content. No source changes. Step 2 remains open for outstanding audience, website and exclusion review.


### Independent website corporate HTML comparison — 2026-12-11

Website main tree inventory identified 20 corporate HTML pages and 20 companion Markdown files. Checked main-content paragraphs, list items, headings and selected cells longer than 30 normalized characters from all 20 HTML pages against Corporate History blob 0146b966b9b180efe5b00edbfba32570ea8c45dd: 1,942 blocks, 21 unmatched as contiguous text. Twenty are identical website navigation breadcrumbs (excluded as interface); the remaining Cindrix paragraph combines headquarters text already present at line 2091 with leadership and family text at line 1879. No unique substantive discrepancy detected within this screen. This is not exhaustive HTML parity: shorter content, other element types and independent website Markdown editorial differences remain subject to review. No website or gameplay source changes. Passage-level audience classification and documented 05B exclusions remain open; Step 2 not certified closed.


### Corporate audience and website editorial checkpoint — 2026-12-11

The independently differing website Cindrix Markdown blob 2530e7ca016d8c64bdcd1ee65adff002890f5e6d has one unmatched normalized nonblank line; its constituent headquarters and leadership/family passages are already present in Corporate History. No unique lore detected in that difference. Source-boundary audit of destination blob 0146b966b9b180efe5b00edbfba32570ea8c45dd confirms 20 public corporate dossier source headers outside GM-only boundaries, classified 05B/05C/05D source headers inside, and mixed corporate reference dossiers conservatively inside. Northreach detailed biography remains restricted pending finer classification. The early player-facing corporate history includes editorial/provisional status notes (notably lines 365–367); these are not automatically publication-ready. Source-level placement is verified, but semantic passage-level classification, short website HTML elements and remaining 05B exclusions are not certified complete. No original source or game content changes. Step 2 stays open.


### Recovery-first G01 batch — 2026-12-11

Step 2 outstanding editorial/audience checks and prior exclusions remain deferred, not certified closed. Recovered `History/Core/Regional/G01-REGIONAL-OVERVIEW.md` (blob `b0941264d431581f28fea596a772d075773a2bd2`); `History/Core/Regional/G01-CA-PUBLIC-HISTORY.md` (blob `84ab74f3808500c5b57c9b0d5aabbd043a9e8e16`); `History/Core/Regional/G01-US-PUBLIC-HISTORY.md` (blob `73fb87be28a8a4179691c137574a39908a9f7b26`) into `History/Core History.md`; destination exact readback verified at commit `52dd3c4fff2ecb7fb42778a25554143eea165998`. Original draft and working-fiction status retained; cross-references, conflicting older biographical wording and publication fact-checking deferred. No original source changes. G01 restricted companion remains separately pending. Next: G02 regional public dossiers.


### Recovery-first regional batch A — 2026-12-11

Recovered 9 public dossiers into `History/Core History.md`; 0 exact existing copies skipped. Destination readback matched submission at commit `cdf58fefb23ce7f6395ef90486874ccf33847e9d`. Source approval and working-fiction labels preserved. Authority conflicts (including older Northreach biography), links and publication review deferred. Original sources unchanged. Sources:

- `History/Core/Regional/G02-CARIBBEAN-PUBLIC-HISTORY.md` — `f52f14cfec56d4dc6f0815f2bae4da7143a13fef`
- `History/Core/Regional/G02-CENTRAL-AMERICA-PUBLIC-HISTORY.md` — `51579c29739ae044a4a132b71d8317802891d1f2`
- `History/Core/Regional/G02-MX-PUBLIC-HISTORY.md` — `24d83ac213f96b70d8076658dee951f4e231bfc5`
- `History/Core/Regional/G02-REGIONAL-OVERVIEW.md` — `08bc1310466f683c870f624c00dee17463804cb2`
- `History/Core/Regional/G03-AR-PUBLIC-HISTORY.md` — `052ca1aca6e4f4f7e7efdb035aa24c67e44e9be7`
- `History/Core/Regional/G03-BO-PUBLIC-HISTORY.md` — `3c295d3f6d4dfe8c03b552be2477778945c680a4`
- `History/Core/Regional/G03-BR-PUBLIC-HISTORY.md` — `4a0380b9c6e35b1f402f5b71abf7f4691420cb30`
- `History/Core/Regional/G03-CL-PUBLIC-HISTORY.md` — `142fc0192b3eacfd89a1f012f8410e93856ff31e`
- `History/Core/Regional/G03-CO-PUBLIC-HISTORY.md` — `12225570be78998fd30ef8666668b1f3dc27dfbb`


### Recovery-first regional batch B — 2026-12-11

Recovered 9 remaining G03 public regional dossiers into `History/Core History.md`; 0 exact existing copies skipped. Destination readback matched submission at commit `854f29f9f9c3c4cb52da23e1756ed8e20dd36f63`. Source approval and draft labels retained. Together with G01 and batch A this accounts for all 21 public Markdown dossiers in the inspected original main-branch History/Core/Regional directory, not worldwide regional coverage or all branches. Restricted companions, cross-references and final editorial reconciliation remain pending. Original sources unchanged. Sources:

- `History/Core/Regional/G03-EC-PUBLIC-HISTORY.md` — `ffa6e742eb76e1b32bc659efe1e6a0fabafda097`
- `History/Core/Regional/G03-GF-PUBLIC-HISTORY.md` — `967eee28e6d9271e961fb40ba407852e3717e473`
- `History/Core/Regional/G03-GY-PUBLIC-HISTORY.md` — `70ce654decca0073af444fc11d753f7a40a47912`
- `History/Core/Regional/G03-PE-PUBLIC-HISTORY.md` — `a3b8f66449dc2eec68c24ee4207419b6125d93ae`
- `History/Core/Regional/G03-PY-PUBLIC-HISTORY.md` — `b10488bab54be8cd37c931b6d4abbeee5ddf4f5e`
- `History/Core/Regional/G03-REGIONAL-OVERVIEW.md` — `ac5325ae9d5084c12f68c439472422b149c851f5`
- `History/Core/Regional/G03-SR-PUBLIC-HISTORY.md` — `00959d0c3b9ca6cf87c03b97891ef132fa7e692e`
- `History/Core/Regional/G03-UY-PUBLIC-HISTORY.md` — `352df662aafd49905defcc9774e026e00be1ed9b`
- `History/Core/Regional/G03-VE-PUBLIC-HISTORY.md` — `121a4fa13d28a445e97b0160527060d7b4a6d044`


### Recovery-first global public history batch — 2026-12-11

Recovered 5 public historical manuscripts into `History/Core History.md`; 0 exact existing copies skipped. Destination readback matched submission at commit `750f562da7bccc86ac3aaf332b36c5ad48ff1ac8`. Source statuses retained, links and editorial reconciliation deferred. The mixed-era master timeline and short biographical register remain pending for appropriate era/audience placement; no original sources changed. Sources:

- `History/Shared/01-GLOBAL-EVENTS.md` — `21c1a96bd9896af0f9ad9d57d097aaab88ed359c`
- `History/Shared/01A-GLOBAL-EVENTS-IN-DEPTH.md` — `2fbc568a617accaa985be821fa6f62a238581f9a`
- `History/Shared/02A-NOTABLE-PEOPLE-IN-DEPTH.md` — `1e2c1ba14e68a3e94662ebbbf86d6ad7f5d6851b`
- `History/Shared/04-HISTORICAL-LOCATIONS.md` — `45033bab1f95e79f32fb486eade3f6a81bd65a00`
- `History/Shared/04A-HISTORICAL-LOCATIONS-IN-DEPTH.md` — `87486abcb776a422d8c425c1b87ba6ac99fcca3d`


### Recovery-first mixed-era historical references — 2026-12-11

Recovered `History/Shared/00-MASTER-HISTORICAL-TIMELINE.md` (blob `d795f456d8b8f5d156c57b33afb62039dc8af781`); `History/Shared/02-NOTABLE-PEOPLE.md` (blob `6e917c1681861e0d5def9fd6282da1cbf0c26c48`) into `History/Core History.md` as conservatively GM-only cross-era reference blocks, not Core player knowledge. Destination readback matched submission at commit `5f236eb542c1b1244906b5ddabc94dbcdfebbd6b`. Source statuses retained; newer approved incident canon takes precedence over older proposed labels. Final era placement, link repair and passage-level player-publication classification deferred. Original sources unchanged. All seven identified timeline/events/people/locations manuscripts now recovered; remaining history sources and branches still in scope.


### Recovery-first Signal Lost and Dead Zone historical batch — 2026-12-11

Recovered or confirmed the following source manuscripts in their era history files. Existing source approval and provisional labels retained; cross-reference repair, editorial reconciliation and separation of any mechanical requirements into authoritative rules remain deferred. Original source files unchanged. Faction continuity dossiers remain pending.

- `History/Signal-Lost/07A-SIGNAL-LOST-HISTORY-IN-DEPTH.md` (blob `08b2028a894252c52f85cdab1d10f795b946ff10`) → `History/Signal Lost History.md`: verified, commit `b8521fce2171abed1e2f2c77261525319574c610`.
- `History/Dead-Zone/DZ-INF-INFRASTRUCTURE-AND-RECONSTRUCTION.md` (blob `e39e1f9d67cbef1c894f78b427d3f6276ddc93c0`) → `History/Dead Zone History.md`: verified, commit `9bb6c2fe9bae6b8544479f19d6e1f7b10c14e16e`.
- `History/Dead-Zone/DZ-INF-REGIONAL-SETTLEMENT-REGISTER.md` (blob `2d48393b20aeae0189d30b0de2ceb782281361d3`) → `History/Dead Zone History.md`: verified, commit `9bb6c2fe9bae6b8544479f19d6e1f7b10c14e16e`.


### Recovery-first Core faction history batch — 2026-12-11

Recovered 5 fictional organizational history dossiers into `History/Core History.md`; conservatively marked GM-only pending public/GM passage reconciliation. Destination exact readback verified, commit `fac825ebd8f39c0cd88a85983b7061e47ba0659c`. Existing canon and source statuses retained. No original changes; separate restricted dossiers remain pending. Sources:

- `History/Core/Organizations/BLACK-WIRE-UNION.md` — `9b4e5e68222b9346b1c333438c4bbee6675a6c21`
- `History/Core/Organizations/BRACA-VUKOVIC.md` — `aa5642e71a80c4366110b0b6fb8420d00f868a9a`
- `History/Core/Organizations/LUNG-SING-SOCIETY.md` — `6284ccadbb63266ce66c6abf73cec6d0da11d84b`
- `History/Core/Organizations/ORLOV-CAPITAL.md` — `5b2e5a1bc77610a0e7f9387e9d172bf9d1295cde`
- `History/Core/Organizations/VOLCHYA-BRATVA.md` — `88bceed0e12609badcc842f7a8a7e7a251e2df6f`


### Recovery-first faction continuity batch — 2026-12-11

Recovered 6 cross-era faction continuity records into `History/Signal Lost History.md`; 0 exact existing copies skipped. Destination readback matched submission at commit `9d0b89fd7c5711be30d03543fe9550a8d884a647`. Source approval, established outcomes and unresolved successor details preserved. Conservative GM-only boundaries applied pending era placement and publication classification; separate Core restricted dossiers and organization branch history remain pending. No source or rules changes. Sources:

- `History/Signal-Lost/AEGIS-ZERO-CONTINUITY.md` — `16d97aa4028033e2613f3fb971e99418631f93c0`
- `History/Signal-Lost/BLACK-WIRE-UNION-CONTINUITY.md` — `26efd0aa6910b5659f063545b8bd219bbaa87cb1`
- `History/Signal-Lost/BRACA-VUKOVIC-CONTINUITY.md` — `298a40bdb0a62f98a494c16bd3f9cebcfd6e1de7`
- `History/Signal-Lost/LUNG-SING-SOCIETY-CONTINUITY.md` — `0a501b3dd47ff2fc06e6c9ede6169f33436e86c3`
- `History/Signal-Lost/ORLOV-CAPITAL-CONTINUITY.md` — `8526b8e1d33865fa24fb5d29bc10ff0e56abcb6c`
- `History/Signal-Lost/VOLCHYA-BRATVA-CONTINUITY.md` — `08d785e811be468937869edae627a3c9510b572c`


### Recovery-first restricted faction histories — 2026-12-11

Recovered 6 GM-exclusive fictional faction and organization dossiers into `History/Core History.md`, each bounded GM-only; 0 exact existing copies skipped. Destination exact readback matched submission at commit `8808a92beb741d9a642dc220af14bdc9dc11c660`. Source status and unresolved details preserved. Original sources unchanged; no rules or software changes. Final link and audience reconciliation deferred. Additional organization branches and other classified historical sources remain pending. Sources:

- `History/GM-Classified/AEGIS-ZERO-GM.md` — `d576eb1759e649396d75e333a68555c9aa61ce84`
- `History/GM-Classified/BLACK-WIRE-UNION-GM.md` — `fec140407bc653580cf8d31c5e600b4c43ee8a08`
- `History/GM-Classified/BRACA-VUKOVIC-GM.md` — `ae1c8f38805502372ec3b0d31b5dcd34c92b4f51`
- `History/GM-Classified/LUNG-SING-SOCIETY-GM.md` — `10bca268aa88bb9997ca6517fcb861900746c7ed`
- `History/GM-Classified/ORLOV-CAPITAL-GM.md` — `a23300f15f9da85438ef56bbf39ede42f21affc7`
- `History/GM-Classified/VOLCHYA-BRATVA-GM.md` — `66307a7e7ee4d1ee9ec83b2bf90f3bd7a993c1b1`


### Recovery-first HW public history batch — 2026-12-11

Recovered 3 public HW historical companions into `History/Core History.md`; 0 exact existing copies skipped. Destination exact readback matched commit `64722f1604edfb627cea3e47afd88395cebe6c94`. Working-fiction status and editorial boundaries retained; GM companions and branch inventory remain pending. Original sources and mechanics unchanged. Sources:

- `History/Core/HW-05-ACCOUNTABILITY-PUBLIC-HISTORY.md` — `9b9c2a05ef0bcd98d85ca3d55bf398e5479a963d`
- `History/Core/HW-06-MERIDIAN-ACCORDS-PUBLIC-HISTORY.md` — `6179fd11af4f9a6202de8bdd97ee1fb4e7c51a33`
- `History/Core/HW-07-INSTITUTIONAL-DEPENDENCE-PUBLIC-HISTORY.md` — `fec1bcca88654c40a68cff4d73dbb9dab1d34b96`


### Recovery-first HW restricted history batch — 2026-12-11

Recovered 6 GM-exclusive institutional history manuscripts into `History/Core History.md`, individually bounded GM-only; 0 exact existing copies skipped. Destination exact readback matched commit `fe106c8cf7b48bd2423e038be6651c773eeb86ae`. Original source statuses and newer canon precedence retained; editorial and link reconciliation deferred. No original, rules or software changes. Other classified sources remain pending. Sources:

- `History/GM-Classified/HW-02-HALDEN-INSTITUTE-IDEOLOGICAL-HISTORY-GM.md` — `d58a2f02a4c09cda6f1445f91b912d958b865a74`
- `History/GM-Classified/HW-03-LOOKING-GLASS-INTERNATIONAL-HISTORY-GM.md` — `372aab56bef011249e24e326823caed9669de529`
- `History/GM-Classified/HW-04-BLACKBOX-INITIATIVE-FIRST-DECADE-GM.md` — `378e3cb7e58cc6993957b2ec8145de37e46a67a0`
- `History/GM-Classified/HW-05-POLITICAL-CORRUPTION-OVERSIGHT-GM.md` — `37bdb6694a07cb719f3b23ac41f10f301be9a37e`
- `History/GM-Classified/HW-06-ESTABLISHMENT-OF-BLACKBOX-PROTOCOL-GM.md` — `4cfe376656f0e5e3d0aa8806dc72ed558efda038`
- `History/GM-Classified/HW-07-INSTITUTIONAL-AUTONOMY-FRAGMENTATION-GM.md` — `50280cded75efb5c3f5881907c7685acd9f97937`


### Recovery-first organization branch manuscript — 2026-12-11

Recovered `Development/Approved-Organization-Histories.md` from `Stormchyld2/Blackbox-Protocol`, branch `organizations-factions-development`, source blob `d148552b29e1c65592b71643c3a169d286ab9c2a`, into `History/Core History.md`. All 16 historical profiles retained as the source manuscript, including original approval record and draft/proposed labels. Destination blob readback verified at commit `c2c77a87fd6d05a43dd51515f738b9d62654151d`. Cross-era material temporarily bounded GM-only; older names, canon conflicts and publication classification deferred. No original source changes, new mechanics or software migration. This manuscript is recovered; other branch content disposition is not certified by this transfer.


### Recovery-first G01 GM companion — 2026-12-11

Recovered `History/GM-Classified/G01-GM-COMPANION.md` (source blob `7d194502c2fff5463c4051e559cb6141b26cb86d`) into `History/Core History.md` with GM-only boundaries. Full source text verified by destination readback at commit `56bfb06d3324288d7d46992fd04360e7ff2370cd`. Owner explicitly directs later correction and historical canon review: reconcile legal instruments and signatories, unresolved geography and organizational/actor details, jurisdiction, source verification, Indigenous consultation references, and cross-region continuity. Preserve existing canon and working-fiction status pending review. Other regional GM companions remain unconfirmed, not assumed missing. No original source changes or new mechanics.


### Recovery-first G02 and G03 GM companions — 2026-12-12

Source: `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. Destination: `History/Core History.md` on main, commit `1772e6edbd1b3c05d3bc39481c96bd9aacb1b447`.

- `History/GM-Classified/G02-GM-COMPANION.md` — blob `211e29d6c8ebcb47d56afd907f3c0b4d29dc69f3`
- `History/GM-Classified/G03-GM-COMPANION.md` — blob `1c3d76b12ff7651a707a929f94f5f7ce1c0cd65c`

Verified by reading back the entire destination at that commit. Both manuscripts occur once in separate paired GM-only boundaries, with the preceding file unchanged. G02-IC01 remains proposed. The Belize decision retains its own approval. G03-GM01 through GM04 retain concept approval only, including the limits on further development. Both OF02 corrections remain in place. No omissions from these two files. The pinned History tree lists G01–G03 as the only files named Gxx-GM-COMPANION.md. This does not establish coverage under other names or on other revisions.

Carry forward Step 2 audience and editorial review, G01 corrections, regional continuity and later authority checks, and independent paper-play verification. No source changes or authority cutover.


### Recovery-first GE03 CV03 restricted historical variants — 2026-12-12

Recovered `History/GM-Classified/GE03-HISTORICAL-SOURCE-PRESERVATION.md` from `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`, blob `e65dbcb8857fc22ad56a6b8d1c7b2cb2d5340c35`, into `History/Core History.md` at `56b7935f2e7daf1d9402010bb6ef429a90ed9782`. Full destination readback matched the previous file plus one paired GM-only section containing the exact companion. All 136 original line entries retained with source blob references (alternate history 100, expanded global events 32, global events 4). No companion omissions.

GM/editorial only. Overlapping accounts are historical variants, not additional events. H05 and later creator rulings supersede old disclosure claims. GM Secret History and dedicated HW histories retain narrative priority. Separate GE03 development branch comparison, Step 2 editorial and audience review, conflict reconciliation and independent paper-play verification remain open. No new approval, source edits or authority transfer.


### Recover 2051 atlas geographic findings and authority limits — 2026-12-12

Source: `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. Destination: `History/Dead Zone History.md`, commit `721d055fef42de65326b0353bccba79a1ba29d46`. Full commit readback verified the previous content and exact addition.

- `Development/Audits/H05-G04-FACTION-FOUNDING-DATES.md` — `b531b9bde008656b3251931dba46555a1bb1870d`
- `Development/Audits/H05-G05-FACTION-LEADERSHIP-PROPOSAL.md` — `c87c3df08688c5a61f3339ccafc4fb70210d21c6`
- `Development/Audits/H05-GEOGRAPHIC-ASSIGNMENT-REGISTER.md` — `6422c26ea7e88e4e7d4ddd74034b60ab22b4511d`

Recovered GEO-01–10, G04 closing qualifications and G05 authority limitations. G05 is titled proposal but explicitly approved for 2051. Kept the source findings as recorded. Existing 08A regional profiles and assignment tables were not copied again. History/Reference mirrors contain the original texts. Excluded audit workflow, scan metadata and forward planning. The G05 identity check excluded 51 files. No claim of row-level reconciliation. Temporary GM boundaries pending Step 2. Exact Prairie Junction coordinates, smaller islands, dependency coverage, Urals course and marine and land boundaries remain open. No jurisdiction inferred, no source changes or authority transfer.


### Recover the 2051 jurisdiction legend and unlisted administrative seats — 2026-12-12

Source: `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. Destination: `History/Dead Zone History.md`, commit `56cf9580e7c302761cecf3ef92267c6aa423e74b`. Full commit readback verified the previous content and exact addition.

- `Development/Audits/H05-G03-ADMINISTRATIVE-CENTERS.md` — `c9268773fdde7eacd2da8369a23fa1f65a4a1a02`
- `Development/Audits/H05-G06-TERRITORIAL-JURISDICTION.md` — `0235ba8982d3c8a080f6a3e1cae76e7b7bbf073c`

Preserved the G03 exception for independent successor administrations, G06 approval, six relationship definitions, unknown status, overlapping relationships and atlas layer limits. Existing regional profiles, office and jurisdiction records, Heritage and Cape Breakwater qualifications and Antarctic caveat left in place without a second copy. No new seats assigned. Unlisted seats, office dates, consent histories, unknown affiliations and precise political boundaries remain unspecified. Temporary GM boundaries pending Step 2. Source tables have not undergone editorial reconciliation. No faction-standing changes or source edits.


### Recover hazard and animal catalogues — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/HAZARDS-AND-ANIMALS.md` — `7a4fa051a88b552bd3d90cebfc93c3df962cac57`

Destination `Worldbuilding/Hazards and Animals.md`, commit `50258d233b195c483fbae85add7f493d1832522f`. Complete file readback matched the submitted text at the commit and on main. All H-01–H-22 and AN-01–AN-12 rows and the F19C travel cross-reference retained verbatim. Approved direction, statistics provisional pending playtest. No changes to travel or harm rules. Temporary GM-only boundaries pending review. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the three-region sample settlement records — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/REGIONS-AND-SETTLEMENTS.md` — `0abe6135e1336cc2037ea6d70cff4ffb36b50236`

Destination `Worldbuilding/Settlements.md`, commit `922ab8d804a08e26ac913dde0f8b52a03a2246b9`. Complete file readback matched the submitted text at the commit and on main. Full F22 sample manuscript, R1–R3 and five settlements. Kept the region key with the records. Provisional examples only, including later-era states. No automatic changes inferred. Relationship to the 2051 atlas and the Zero Day location remains unreconciled. Temporary GM-only boundaries pending review. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Core transportation planning tables — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Travel/CORE-TRAVEL-AND-TRANSPORTATION.md` — `648485e5004131657e11d108feed6be9631ce2ea`

Destination `Rules and Mechanics/Travel and Environment.md`, commit `9507399318db7a407b5ab8c2fb0a4310447fec68`. Complete file readback matched the submitted text at the commit and on main. Complete three-era travel source including calculation, planning averages, examples and journey times. Expanded averages remain provisional. Vehicle calibration and consistency with F19A/B remain open. Separate pending item: F25 catalogue transfer blocked by public-repository review. No anomaly content transferred. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Player Handbook foreword and table materials — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/Front-Matter/F05-creators-foreword.md` — `7bf48f1b41513a777da5fb1020b1b143fbc35430`
- `Publications/Players-Handbook/Front-Matter/F07-how-to-use-this-book.md` — `c3de01ca4433e2562377f767d020c5a28c3b73db`
- `Publications/Players-Handbook/Front-Matter/F08-what-you-need-to-play.md` — `027d5340d08f6b6521fa651212b824e7fc4a541e`

Destination `Publications/Player Handbook.md`, commit `d45b1a8a44f67c191317a97e132ccebef8871c96`. Complete file readback matched the submitted text at the commit and on main. F05 intact. F07 book promotion and F08 digital modes excluded. Preserved paper requirements and optional materials. F01 disclosure and F03 publication metadata deferred. Derivative manuscript only. Chapter references and consistency with owning rules remain unverified. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Player Handbook opening chapter and sections — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/Chapters/01-what-this-game-is.md` — `c6870115819046ce11d70f0c9a7be61edf7ef85c`
- `Publications/Players-Handbook/Chapters/01.01-welcome-to-blackbox-protocol.md` — `5b11af0c13c6bfd80a30e7c6f0f8bfe2460e3279`
- `Publications/Players-Handbook/Chapters/01.02-what-is-a-tabletop-roleplaying-game.md` — `9acd7e370f403bc2377f08c9bcb84f4ef99f5a23`

Destination `Publications/Player Handbook.md`, commit `9db37321b1dffa86aaa55f57a1d241fd8c4c058a`. Complete file readback matched the submitted text at the commit and on main. Chapter 1 working draft (F01, F02.01, CCDD-15) and 1.1–1.2 manuscripts kept distinct without harmonizing overlap. Removed the app and software alternatives. Derivative manuscript only. Chapter references and consistency with owning rules remain unverified. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Player Handbook resolution and character chapters — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/Chapters/02-resolution.md` — `0162d8e12fb60df6518e58feea4f9fe221a48e4d`
- `Publications/Players-Handbook/Chapters/12-creating-a-character.md` — `754f3ec68c10c1118dd4a4df913b21fa65245c3c`

Destination `Publications/Player Handbook.md`, commit `a21685f0e47b674ad7881021180edffe78ee5732`. Complete file readback matched the submitted text at the commit and on main. Chapter 2 covers R01–R06 and remaining resolution defaults §1.4. Chapter 12 covers F07.1–12, F07A/B, F08, F09, F18, F28A, DESIGN-NOTES 1.5 and 2.3–2.6, CCDD-12/20 and starting inventories. F07.1 and standard F07A age bands approved 2026-12-01. Kept provisional numbers, Proposed language rules, worked examples and tables. Removed software review and digital parity text only. Chapters 3–11 absent from this batch. Derivative manuscript only. Chapter references and consistency with owning rules remain unverified. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover F26 adventure and campaign procedures — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/World-Systems/F26-Adventures-and-Campaign-Design.md` — `9964a587fcbeb2b7ff55c67cd01012b96fc46b77`

Destination `Game Master/Campaign Management.md`, commit `09d97d33a1d356963bc60cbac3f0baa099bcedd2`. Complete file readback matched the submitted text at the commit and on main. Delegated foundation, teaching outline, campaign records, employment policy and overlay references retained. Extracted tabletop consequences from verification passages. Omitted software board generation, interface decisions, fixture details and build checks. F36, accessible routes, branching, print and human acceptance remain open. No individual mission approved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Session Zero and first-session worksheets — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-16-SESSION-ZERO.md` — `ffdf1d79b32bd55fa9c93b998fe01cdd42e1e58d`
- `Resources/GM-Support/GM-14-FIRST-SESSION-CHECKLIST.md` — `9d3b857bdcca01716d77e1a6c11cf30fd24e9cc6`

Destination `Game Master/Campaign Management.md`, commit `1d43c3aca658f952b9e460f611c8deec608ee626`. Complete file readback matched the submitted text at the commit and on main. GM-16 procedure, questions, continuity options and GM-14 five sections retained. Proposed aids. Removed tool choices, test scripts and phase metadata. Resource tier follows DESIGN-NOTES 2.6. Human and physical trials pending. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-18 campaign creation and continuity — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-18-CAMPAIGN-CREATION-AND-CONTINUITY.md` — `c9b1dbcff3b01b097b2eeac9c63c72f016373144`

Destination `Game Master/Campaign Management.md`, commit `1f93c900956eef3eb369344dcbcffefd3b1fa1b6`. Complete file readback matched the submitted text at the commit and on main. Approved 2026-12-01 with later continuity rulings. Preserved both paths, rank distribution, split-party procedures and five printable records. Excluded reconstructed software acceptance and verification history. Source reports the historical eight-of-ten report missing. Human playtesting still required. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the Shared Workshop campaign example — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/OPEN-WORLD-CAMPAIGN-WALKTHROUGH.md` — `4f4502c4520e5666f604f6b905cae55d2ea36702`

Destination `Game Master/Campaign Management.md`, commit `f72f514443a68ee0c98dd85b56b6a7c165ffc72f`. Complete file readback matched the submitted text at the commit and on main. Draft only. Four sessions, alternate eras, desk checks, both creation paths and refusal branch retained. Removed software and runtime references. No live or print test. Illustrative prices and outcomes do not establish canon. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-17 optional circumstances and everyday activities — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-17-OPTIONAL-CIRCUMSTANCES-AND-ACTIVITY-EXAMPLES.md` — `513b4144df033437b9ce67260a68e8ea68b98569`

Destination `Game Master/Game Master Rules.md`, commit `42336f00c77d703e8dc7a9e5e155c7df09a28abc`. Complete file readback matched the submitted text at the commit and on main. Complete paper guidance, examples and status markers. Approved scope, proposed publication guidance. Retained the instruction to protect GM-only knowledge. No new mandatory rolls or defaults. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover five-page character sheet structure and tracker field references — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Character-Sheets/FIVE-PAGE-SHEET-STRUCTURE.md` — `58a8d33061306284c41469b114b02fae8bd5a8d0`
- `Resources/Character-Sheets/README.md` — `a296d041ea46185d9315291a7563c30791e15c19`

Destination `Characters/Character Sheets.md`, commit `dccc900f3793c284b511ade9ab6440f54de2821e`. Complete file readback matched the submitted text at the commit and on main. Structure, approved placements, F17 tracking note, tracker categories and field references only. No generated sheets or build instructions copied. Original mockup missing. Historical page 1 list and conditional addition text conflict with N-011 retirement of Condition Rating. Preserved both, no new field. Older three-page and Quick Start printable assets and physical validation remain outstanding. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover ten approved pregenerated character records — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Characters/PREGENERATED-CHARACTERS.md` — `26d187134b3b41cd35a9f78f8934385ae2abcb89`

Destination `Characters/Pregenerated Characters.md`, commit `71bf9810a12796f9e11c4743df844dfbe0f9a05b`. Complete file readback matched the submitted text at the commit and on main. All ten 2026-12-01 profiles, competency corrections, custody and load qualifications, and historical arithmetic report. Excluded script paths and execution descriptions. GM validation and playtests remain separate. No approval inferred for derivative sheets. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover twelve NPC archetypes across three tiers — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Characters/NPC-ARCHETYPES.md` — `478845f326406b4a02d030144872e046270cc2df`

Destination `Game Master/NPCs.md`, commit `a7eac11fec500a535baa8a87775038eb4234482a`. Complete file readback matched the submitted text at the commit and on main. Full profile tables and generation conventions, 36 baseline profiles. Format and content direction approved, values provisional. No human playtest or approval of additional archetypes claimed. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover 352 occupational starting packages and alternate lists — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/STARTING-INVENTORIES.md` — `557be4e33813ee2c1b040b95f45d769090856616`
- `World/Equipment-and-Commerce/STARTING-INVENTORIES.json` — `8083ccc44fad45992ad78e63da3575d0244330f9`

Destination `Rules and Mechanics/Character Creation.md`, commit `c337eb62bf15759ff0c376991e058766bd932514`. Complete file readback matched the submitted text at the commit and on main. Matched 352 distinct occupation IDs, names, settings, families and lead skills. Preserved the Markdown kit table, detailed extras, review flags, access candidates, role guidance and both sets of source mass and price totals (cents rendered in dollars). Ordinary EQ lists differ for O-201–O-228 and O-335 (29). Both retained, no resolution. No era exclusions populated. EQ-146 price unset for O-080. Detailed source reports 10 duplicates removed, 0 unavailable removed, 175 access moves, 966 restricted and 222 rare flags on 2026-11-25. No recalculation or balancing. File format descriptions excluded. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the glossary and rules index — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/GLOSSARY-AND-RULES-INDEX.md` — `b985f9dc7a714561f1aa57527bf817e81630a287`

Destination `Rules and Mechanics/Game Foundations.md`, commit `e72cc5010a4ba98e934e520f6d216a6723dfcc8d`. Complete file readback matched the submitted text at the commit and on main. Retained definitions, rule ownership, historical updates and proposed references including N-011. Software terminology, automatic job generation, tests and widget references omitted. Source-relative pointers and different historical rulings remain unreconciled. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover C4 Dead Zone vessel specifications — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/DZ-WATER-VESSELS.json` — `e5b2ad4ced41053d366bef537395d2e8b7443581`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `b2d89cafb214960de175f8881c0d7e5b55ceb3e7`. Complete file readback matched the submitted text at the commit and on main. Three vessel records including construction, capacity, empty and full mass, mass basis and five transfer rules. C3 mass constant retained. Formatted for paper. File metadata excluded.

Source evidence in record order, as cited in the pinned file. No external verification performed.

- **Sources** — https://howdybrewer.com/products/30-gallon-american-oak-wood-barrel (60 lb) · https://www.piwine.com/american-oak-barrel-30-gallon.html (78 lb) · https://morewinemaking.com/products/ak-american-oak-barrel-30-gal.html (85 lb)

- **Sources** — Core catalogue EXP-0063: Food storage container, 12 qt (24 oz) · Core catalogue EXP-1430: Food-grade storage bucket, 5 gal (40 oz) · https://www.webstaurantstore.com/1-gallon-128-oz-translucent-hdpe-jug-with-handle/500JBM050G.html · https://www.walmart.com/ip/101307158

- **Sources** — Core catalogue EXP-1430: Food-grade storage bucket, 5 gal (40 oz) Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover C1 and C2 packaged ration evidence — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/PACKAGED-FOOD-RATIONS.json` — `e5bd6fe4461b3d061d1f65d8a8d9021582932952`

Destination `Rules and Mechanics/Survival.md`, commit `291c22155be7c2c887ec7eda614708dd16af7c5f`. Complete file readback matched the submitted text at the commit and on main. Extends the existing F20 rule with SKU applicability, product and weight distinctions, reference calculations and three can alternatives. Existing F20 procedure remains in place. Source lists 1.6 lb alongside 756 g. No conversion corrected. Formatted for paper. File metadata excluded.

Source evidence in record order, as cited in the pinned file. No external verification performed.

##### Sources

| Title | Url | Facts |
|---|---|---|
| Emergency Food Rations, 5-Year Shelf Life Survival Bars (Canadian Red Cross store) | https://products.redcross.ca/products/3600-calorie-food-ration | 2,400 kcal (6 bars) and 3,600 kcal (9 bars) packs |
| 3600 Calorie 72HOURS Emergency Food Ration | https://72hours.ca/collections/all/products/3600-calorie-72hours-emergency-food-ration | 9 bars of 400 kcal, 3,600 kcal, product weight 1.6 lb (756 g) |
| Mainstay Emergency Food Rations (Aircraft Spruce) | https://www.aircraftspruce.com/catalog/pspages/emergencyfood.php | 3,600 kcal pack of nine 400 kcal portions |



https://world.openfoodfacts.org/product/0051000148803/campbell-s-chunky-chicken-noodle-soup

https://fdc.nal.usda.gov/portal-data/external/175195

https://world.openfoodfacts.org/product/0071846922436 Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover C5 Dead Zone food conversion records — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json` — `ec7cb4aceca631e18f6dbdf98043a6603b63d9d8`

Destination `Rules and Mechanics/Survival.md`, commit `0e24159ca4e02e6fb9bd79412350059bf77190df`. Complete file readback matched the submitted text at the commit and on main. Preserved 26 records, 31 variant rows, four earlier interpretations, conditional cases and counts. Filename retains proposed suffix but embedded C5 status reports approval. The count of four by identified contents overlaps or exceeds a simple partition of 26 with 23 energy and two non-food records. Not reconciled. Formatted for paper. File metadata excluded. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover proposed DR-04 food price comparisons — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json` — `95c195c573603581299e9798149d7dddfe7ae8cb`

Destination `Rules and Mechanics/Economics and Trade.md`, commit `36bfe5304880a428a774f0de4de1185c38cb5b83`. Complete file readback matched the submitted text at the commit and on main. 42 observations including 39 conversions. Dried food without identified contents and in-shell shellfish remain unresolved. Salt is not applicable. Kept historical assumptions separate from C5 approvals. No prices changed. Formatted for paper. File metadata excluded. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover proposed DR-04 household affordability scenarios — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json` — `6cfe5450634a3b78c9d1e5dd4334adee806e8860`

Destination `Rules and Mechanics/Economics and Trade.md`, commit `2408ad051cc5b01bf88b7f0076e56023a1091017`. Complete file readback matched the submitted text at the commit and on main. All parameter sets, earner and household scenarios, seasonal and recovery cases. Undefined non-food costs, price factor assumption and employment limits retained. No proposed value adopted. Formatted for paper. File metadata excluded. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-01 difficulty and checks reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-01-DIFFICULTY-AND-CHECKS-REFERENCE.md` — `8afdf8f8c7849261f6b4a5efcdfa9cd464601a79`

Destination `Rules and Mechanics/Resolution.md`, commit `b9f3d37e9c423c668fa64503056956347f10f5d2`. Complete file readback matched the submitted text at the commit and on main. R01–R06, F11 and F15–16. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-03 injury and recovery reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-03-INJURY-AND-RECOVERY-REFERENCE.md` — `77504393f77a57bc93921dbd999a30a0e8f6227a`

Destination `Rules and Mechanics/Injuries and Recovery.md`, commit `784caaef5653600e485d1def49e9843e200c2b32`. Complete file readback matched the submitted text at the commit and on main. §§3.4 and 4.3, F12–13. Calibration provisional. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-04 stress and resilience reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-04-STRESS-AND-PSYCHOLOGICAL-PRESSURE-REFERENCE.md` — `93c691569113b51aceb3752a44c95bcaf9219fc0`

Destination `Rules and Mechanics/Psychology.md`, commit `110848f4c4d40a39feb7c867f3c004c533209400`. Complete file readback matched the submitted text at the commit and on main. §§3.4, 4.4, 4.4a and R01–05. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-05 NPC quick-build reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-05-NPC-QUICK-BUILD-AND-ARCHETYPE-REFERENCE.md` — `a6c1d058ee17883845d94b991785df72f69d4429`

Destination `Game Master/NPCs.md`, commit `5ea6d23f4af1f2254b00791707b079a7d1bd3a1e`. Complete file readback matched the submitted text at the commit and on main. NPC archetypes and §§3.4, 4.1–4.4, F07–09. Independent balance testing pending. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-06 evidence and investigation reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-06-INVESTIGATION-AND-EVIDENCE-REFERENCE.md` — `f83b60a2bdc1307967bd38037a554cc1fc0c1a13`

Destination `Rules and Mechanics/Investigation.md`, commit `9545d63e6379cf4a503e6584cea620e42fb44a1c`. Complete file readback matched the submitted text at the commit and on main. F15, R01–03 and F26. Retained the player handout disclosure restriction. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-07 social interaction reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-07-SOCIAL-INTERACTION-REFERENCE.md` — `380bebf98cf65a59294f52eb447679e9ff4b1b84`

Destination `Rules and Mechanics/Social Interaction.md`, commit `b3d6c1294cb9cf2efb79448568e9c3d624014f26`. Complete file readback matched the submitted text at the commit and on main. F16, R01–03, F18 and F23–24. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-08 travel and exertion reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-08-TRAVEL-AND-EXERTION-REFERENCE.md` — `07958ac587323b03e11127bd82c06f9c5f86e85c`

Destination `Rules and Mechanics/Travel and Environment.md`, commit `9133ef93fac49914d636d8678b4f2dbbd3550ac0`. Complete file readback matched the submitted text at the commit and on main. F11, F19, §§3.4, 4.1 and 7.3. F19B calibration requires playtesting. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-09 survival and resources reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md` — `1004f37eff72f4249a8b38ae875723541b224d39`

Destination `Rules and Mechanics/Survival.md`, commit `2bbe7eb3901a46be541ecb229dd7e8dca2919e40`. Complete file readback matched the submitted text at the commit and on main. F17, F19–20, §§7.3, 4.3–4.4. Human playtest pending. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-10 economy and monthly finances reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-10-ECONOMY-SCARCITY-AND-MONTHLY-FINANCES.md` — `b34bd99537c31959881f383b97d086a604d9f9b0`

Destination `Rules and Mechanics/Economics and Trade.md`, commit `37d6eb2e6bd5f972a6ecc444ab7e0d3e234d59de`. Complete file readback matched the submitted text at the commit and on main. F18 and §7.2. Omitted automatic account tracking. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-11 random tables reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-11-RANDOM-TABLES-AND-GENERATORS.md` — `2060a1ca380b1b7db624b81f633c793ca9181dc7`

Destination `Game Master/Game Master Rules.md`, commit `20639babdee20e68d573d9ce07ed9438bf17345c`. Complete file readback matched the submitted text at the commit and on main. Proposed RT-01 through RT-10 and generators. Excluded lookup software and test instructions. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover GM-12 reward guidance reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/GM-Support/GM-12-REWARDS-AND-TREASURE-GUIDANCE.md` — `d61d9203d8b5c16c4f70fcd25be73e01fb37e49f`

Destination `Game Master/Campaign Management.md`, commit `769963bee1eaf35cdd4f90effd6d4392faa3dd0d`. Complete file readback matched the submitted text at the commit and on main. Proposed guidance, including the $520 calibration example. Excluded automated test instructions. Preserved tabletop content and source status as a desk aid within the owning subject. Source paths kept in governance or replaced by subject references. No rule precedence or calibration conflicts resolved. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover F17C local candidate assessments — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/DZ-LOCAL-CANDIDATE-ASSESSMENT.proposed.json` — `91f165a8c3f661a71c3e8e0b4c260f81b641a360`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `be2fea7a0ab25fdf0d3f233c95b9e05668722c12`. Complete file readback matched the submitted text at the commit and on main. All 173 unique items, activation factors and 2046 and 2051 state counts. Repair materials and wash basins lack a resource basis. All production start dates unresolved, all defaults unassessed. No stock implied or R11 defaults applied. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the R9 vehicle profile overlay — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/MARKET-VEHICLES-R9.json` — `1ea3603ba9304bf97c176db32e0c17eab9b5a60d`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `7aac4494747ac2da77fd3dbc84c583494b277457`. Complete file readback matched the submitted text at the commit and on main. All 130 records. 82 existing candidates, 15 towed assets, 17 specialist fits and 16 without approved profiles. Dashes preserve empty values. No new profiles or automatic approvals. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover both EQ-146 veterinary kit records — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json` — `91406a69a6c557383ccaab81c492c681a277dcd2`
- `World/Equipment-and-Commerce/VETERINARY-ARCHETYPE.proposed.json` — `f8b85c62154b8296ce9a40bc5ebe8d0bd03a77c6`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `042a3d0324cb26d02bff5d47f1943beedcaa41a5`. Complete file readback matched the submitted text at the commit and on main. The proposed 96 oz, 13 h, 8.12 BVU version with price range differs from DR-17 at 60 oz, 9 h, 5.62 BVU and no dollar price. Component, availability and O-080 differences preserved. No selection, sum correction or price supplied. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the approved 2051 supplier directory — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/supplier-branches.json` — `ac00c186144cf35e1258ee41bfe8bbb4a62abe2e`

Destination `Inventory/Dead Zone Inventory.md`, commit `226979ebea6896086ee7f74caacd7d682e4ce14c`. Complete file readback matched the submitted text at the commit and on main. Verified 15 chains, 78 settlements, 283 distinct branch IDs and every chain-to-inventory reference. Preserved existing listing and approval statuses separately. H05.06B is the historical source. No stock, pricing, private identity or political control inferred. Master inventory contents remain outstanding. Separate blocker: public-repository review prevented the H05.06B history addition. H05.06C also deferred on that file. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover proposed 2051 settlement payment terms — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/settlement-payments.proposed.json` — `bc19802979c2d7b2c57fdfa92b519ed4be39c8ae`

Destination `Inventory/Dead Zone Inventory.md`, commit `9f6a7a244ae8edf724f7d3df40a9b0f0f7db54c9`. Complete file readback matched the submitted text at the commit and on main. Matched all 78 settlement IDs, names, regions and economic anchors to the directory. Retained payment methods, currency IDs, primary modes, issuer scope, redemption and consent constraints. Uniform terms stated once. No universal exchange rate or price adopted. Proposed only. Commercial publication approval, operations and private identities remain separate. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the optional F25 anomaly catalogue — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/ANOMALY-CATALOGUE.md` — `f5af9bdd01427189c219c4e529d82b7cfbb625b6`
- `Publications/Anomaly-Compendium/ANOMALY-COMPENDIUM.md` — `b87cb3bc19b757afd4d38ae8f15c4734b65dd21f`

Destination `Rules and Mechanics/Optional Rules.md`, commit `08963df0ea02123f5141b6afd9ec323a4d55ee7a`. Complete file readback matched the submitted text at the commit and on main. Owner explicitly authorized public migration of fictional GM material on 2026-12-12, with publication boundaries preserved. Supersedes prior visibility hold. All twelve dossiers, original status, template, six categories, F14 clarification and proposed interpretation guidance retained. Omitted digital enhancement, redundant scope, production and test instructions. Artwork and handouts pending. No human playtest claimed. Mixed dossier material bounded GM-only. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover H05.06B settlement capability reference — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Audits/H05-06B-REGIONAL-PRODUCTION-REGISTER.md` — `7f7d06141779cbdd14f008f6f937a22bb18bdd6e`

Destination `History/Dead Zone History.md`, commit `54590ce5afde2c1e2f977eeae8b71fff315ca531`. Complete file readback matched the submitted text at the commit and on main. Distinct paper lookup from existing 08A/08B histories. 78 settlement IDs. No production quantities or current stock established. Excluded audit workflow and automated verification instructions. Supplier allocation, historical eligibility and prices remain separate. Temporary GM boundaries for historical reference. Prior visibility hold lifted by explicit owner authorization. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover H05.06C trade and transport evidence — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Audits/H05-06C-TRADE-AND-TRANSPORT-REGISTER.md` — `4bcb074cac46ec4cb69b4589c26811c9e844619a`

Destination `History/Dead Zone History.md`, commit `57f968d88539c006d174703166d3b6bc6d2ad855`. Complete file readback matched the submitted text at the commit and on main. Distinct paper lookup from existing 08A/08B histories. 78 settlement IDs and 21 corridor rows. No verified routes or operating capacity. Excluded audit workflow and automated verification instructions. Supplier allocation, historical eligibility and prices remain separate. Temporary GM boundaries for historical reference. Prior visibility hold lifted by explicit owner authorization. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Zero Day manuscript and seven handouts — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Zero-Day/Manuscript/DEAD-AIR.md` — `ec939c8626e4655420e146a6c6fb0553093faef3`
- `Resources/GM-Support/GM-13-HANDOUTS-AND-PROPS.md` — `2fe013cffff6f4f09256b98e96a44f9906eebd64`
- `Publications/Zero-Day/Manuscript/HANDOUT-PAGES.md` — `a64c4120750b9e3c21e6cb8ad80a6b50569c8fc0`

Destination `Adventures/Zero Day.md`, commit `99ff2f892ae1b1a491de25c6909f57dca1a52989`. Complete file readback matched the submitted text at the commit and on main. DEAD-AIR.md identifies itself as Zero Day. One subject used to avoid duplicating the scenario under its other title. Proposed GM manuscript and GM-13 notes bounded separately. H-1 through H-7 player pages outside both boundaries. Consolidated 27 identical quoted lines. H-4 GM-set amount and player blank both retained. In-world fault preserved. Software test statements and old paths excluded. F36, naming and print review pending. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover The Late Return solo tutorial — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Quick-Start-Rules/Manuscript/THE-LATE-RETURN.md` — `c45f5f83f96649e0d61d986ccd8350e6334d9a8c`

Destination `Adventures/Solo Adventures.md`, commit `662b0aecf5bfd33d9e31d629ccc401b4a531241d`. Complete file readback matched the submitted text at the commit and on main. Approved scope, revised 2026-12-06. Tutorial remains solo player-facing. Remove-before-print notes isolated from the player text. Excluded software test reference. Human comprehension, layout and artwork pending. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover organization templates and cross-era classification — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/ORGANIZATIONS.md` — `70d8f3f1d6aec2afb4319dbc055ca2e9d4d5850e`
- `World/Setting/CRIMINAL-ORGANIZATION-CLASSIFICATION.md` — `2f7b5a8ebc00423279ce36b606ff49f016aac7e5`

Destination `Worldbuilding/Organizations.md`, commit `76fada4342e5b323746c5f4b187728c1467d0019`. Complete file readback matched the submitted text at the commit and on main. ORG-01 through ORG-04, generic templates, taxonomy, roster, survival decisions and exception retained. Mixed disclosure held GM-only with source labels intact. Removed website planning and shopping interface phrasing. In-world technology and January 2026 disclosure cutoff retained. Faction and name conflicts, relative links and historical screening remain outstanding. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover 2051 supplier operations and fictional contacts — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/supplier-operations.proposed.json` — `0a7281a597e6af8b3f8ac4bb4b3ae463031a7c0d`
- `data/dead-zone/proprietor-identities.proposed.json` — `d6ae719e59010627356a3745e1eb966082a0e866`

Destination `Inventory/Dead Zone Inventory.md`, commit `60275445f156c5bb0d7c1ce5be041e98fb8f884a`. Complete file readback matched the submitted text at the commit and on main. 283 branch records and 283 proposed contacts matched by branch, region, settlement, chain, role, operating form and contact ID. Repeated access and stock constraints stated once. Unestablished identity and proposed names kept separate. Name collisions remain unchecked. No stock or legal ownership inferred. GM-only. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover proposed commerce channels and coverage — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/commerce-channels.proposed.json` — `3c74a7e929cb070d3ee69f5ffb458d6a0d80cebe`

Destination `Inventory/Dead Zone Inventory.md`, commit `74d8d5b5bde05844b5bde6f238bf5425733f8c8b`. Complete file readback matched the submitted text at the commit and on main. 804 unique item IDs grouped by channel, GM review, stock status and reason. 283 branch records matched the branch and settlement pairs. All five coverage sums match source totals. Missing cells remain dashes. No legacy catalogues, price changes or inventory guarantees. GM-only. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover three era mission boards — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Reference/MISSION-BOARDS.md` — `7bc089ef106021d97285971d293fa5f86d7b96ff`

Destination `Game Master/Campaign Management.md`, commit `016e2117a8051e095d483809f732f44077278827`. Complete file readback matched the submitted text at the commit and on main. Ten sample missions per era. Core and Signal Lost boards approved, resolution notes retain draft labels. Dead Zone missions remain proposed. Mixed GM content bounded. Existing sample settlements and organizations referenced. No board generation or employment guarantee. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the proposed Core campaign foundation — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md` — `9d22e298b11c07276dea1a6c5666f51b2589b965`

Destination `Game Master/Campaign Management.md`, commit `d35e40aaddc2d84719fd84863c3bf75a99ecd028`. Complete file readback matched the submitted text at the commit and on main. Kept the twelve sections and editorial qualifications, including public versus GM publication rules. Mixed proposals held inside GM boundaries. Named incidents, people, locations and campaign premises have not received new approval. No continuity decisions made. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover worldwide settlement allocation and scope — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/DEAD-ZONE-WORLD-EXPANSION.md` — `0a7019768394154b11bf287d8a9ed22fbacfcc8d`

Destination `Worldbuilding/Settlements.md`, commit `c8e9ec03720294d09e81ffdb38bc611f8fe4d2be`. Complete file readback matched the submitted text at the commit and on main. All 21 region allocations and 78-settlement total preserved. Existing R1–R3 examples remain distinct from this worldwide framework. Excluded website filters, application planning and production sequence. Source references 08A, 08B, Heritage history and F18/F22/F23. Further established settlements and boundaries remain open. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the Core GM Secret History and campaign foundation — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `History/GM-Classified/BLACKBOX-PROTOCOL-GM-SECRET-HISTORY.md` — `c04c4936e07d01588ff5f42f35c41cfce8ebdf2d`

Destination `History/Core History.md`, commit `9e3c0b5a47a1070326bd904b032752d4132ef336`. Complete file readback matched the submitted text at the commit and on main. Entire classified manuscript including CV03, campaign frameworks, worksheet, historical variants and editorial register. Paired GM boundaries. Global status remains proposed with individual approvals intact. No inference that the 2026 mysteries or later outcomes are settled. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the fictional Halden memorandum HI-BP-2005-017 — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/Front-Matter/F01-recovered-classified-document.md` — `36c636e2a806da28057b192702072fc92f2b5d42`

Destination `History/Core History.md`, commit `92f58c139c7d9b1a00e5783b33545c030b830f4e`. Complete file readback matched the submitted text at the commit and on main. Full fictional recovered record with redactions, unverified archival integrity and missing annexes retained. Core History previously referred to the ID. Source placement in handbook front matter and in-world restriction both recorded. Held GM-only pending final publication classification. No annexes invented. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Core setting decisions and cross-era continuity guidance — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `History/Reference/CORE-SETTING-CANON-DECISIONS.md` — `eb6a8e7c778594aec7d4a91b8986486c635b3df1`
- `History/Reference/MODERATE-DIVERGENCE-STANDARD.md` — `49a5022f236a264339a3d2f7e678ba8e7d3b731f`
- `History/Reference/GLOBAL-STRESS-DOCTRINE.md` — `400aade6bcf259d2fc4fe4649797f841133b1f71`
- `History/Reference/BLACKBOX-FIELD-OPERATIONS-STANDARD.md` — `dc9d18e5c6ac22af519d6bdc361a1e1154010dc4`

Destination `History/Core History.md`, commit `e5b8b3021bf324e4b5f3733d2c9e47a50bc679ea`. Complete file readback matched the submitted text at the commit and on main. GM-only pending classification. Retained canon decisions through era firewall, approved divergence addendum, moderate divergence guidance, stress doctrine §§01–11 and fictional institutional field direction. Preserved fixed versus proposed material. Excluded documentation and repository maintenance, downstream website instructions, technical validation and work queue. HW-17/18, GE verification and unresolved history remain open. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the approved Zero Day design brief — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/ZERO-DAY-BRIEF.md` — `1adfff082a1827b6960a9f32eca4012e53af67eb`
- `Publications/Zero-Day/ZERO-DAY.md` — `dc9e64ed7173cdbb560899706b4efa9f7623644e`

Destination `Adventures/Zero Day.md`, commit `58bc17ddc4f8779ea91c14e9bf1ee6bfb3c19c13`. Complete file readback matched the submitted text at the commit and on main. Approved working basis retained distinctly from proposed manuscript. Zero Day publication outline reserves Dead Air for Dead Zone despite legacy filename. Four suggested pregen roles versus subsequent roster left open. Scope and acceptance preserved. Duplicate publication boilerplate, digital enhancement and production paths excluded. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover divergent world manuscript and HW-10 planning outline — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `History/Core/BLACKBOX-PROTOCOL-ALTERNATE-HISTORY.md` — `9bf8340ce61109f3ff233f2b6f4dcb21ffb7a7c2`
- `History/GM-Classified/HW-10-CLASSIFIED-OPERATIONS-INITIAL-OUTLINE-GM.md` — `a40829e4a0ff024504d33b4a43e14bd0f2dbe48a`

Destination `History/Core History.md`, commit `1bd8f25d2a3f2b00ba1ae9276fdbbd92c4a1a1b1`. Complete file readback matched the submitted text at the commit and on main. Draft 1 historical foundation and initial classified planning outline kept separately bounded. Full source text, public and restricted labels and approvals preserved. No new event adopted. Later source precedence and overlapping GE03 passages remain unreconciled. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover campaign overlays and six adventure seeds — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `History/Shared/COLLAPSE-SCENARIO-OVERLAY-FRAMEWORK.md` — `d3c52c6426727694c36ce2f1a2a4d6725c556d2b`
- `Resources/Reference/SUPPORTING-CONTENT.md` — `ce8385860fc55aab97361f5cdebe580b42ee3071`

Destination `Game Master/Campaign Management.md`, commit `4bc2e83895f8cd15dbcaec6294600c2e023b6ab3`. Complete file readback matched the submitted text at the commit and on main. Retained optional collapse framework, four planned showcase concepts, replay limits and S-01–S-06. Excluded software integration and distribution instructions. Free PDF distribution requirement remains a publication matter. No completed showcase manuscripts implied. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover three optional F24 event tables — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Reference/SUPPORTING-CONTENT.md` — `ce8385860fc55aab97361f5cdebe580b42ee3071`

Destination `Rules and Mechanics/World Simulation.md`, commit `ada9eb48b3f482a66f8c8b913f9f0a0a094d972d`. Complete file readback matched the submitted text at the commit and on main. Section 3 retained with era distinctions, indicator rule and one-step default. No automatic events. F27 technical formats and art briefs excluded from gameplay. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the historical vehicle record format — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Reference/SUPPORTING-CONTENT.md` — `ce8385860fc55aab97361f5cdebe580b42ee3071`

Destination `Rules and Mechanics/Travel and Environment.md`, commit `9ada14bc563fa1934150ae19a3ce9cb3964ea5f7`. Complete file readback matched the submitted text at the commit and on main. Section 2 preserved as provisional. Its statement about unapproved travel speeds predates later calibration. No new speed or mass values inferred. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover corporate powers and retailer setting guide — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Setting/CORPORATE-AND-RETAIL-GUIDE.md` — `f23e1cf6b8031c70f83895a13d9e069927a42f26`

Destination `Worldbuilding/Corporations.md`, commit `f4c5d0e838ef55178e1be44f348a5f5e2618220a`. Complete file readback matched the submitted text at the commit and on main. Historical creative direction, retailer profiles, illustrative listings, service distinctions, unresolved Dead Zone succession and ownership preserved. Removed interactive marketplace implementation and integration queue. Name screening, legal availability, later finance decisions and historical contradictions remain open. Corporate continuity matrix already matched verbatim in Corporate History. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the Quick Start roster and compatibility decisions — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Audits/QUICKSTART-PREGEN-SELECTION-2026-12-06.md` — `b5a0ca6d93aae1f73436da49f17fe4c50e0cf4ec`
- `Publications/Quick-Start-Rules/QUICK-START-RULES.md` — `0fe33eb793c7eb2b3dbb84056c3feddf4eeb917d`

Destination `Characters/Pregenerated Characters.md`, commit `2ba70152316f5b695bd7c29ee4a24b2c473bb196`. Complete file readback matched the submitted text at the commit and on main. Selection audit approves the six named characters on 2026-12-06, program still says pending. Both labels retained without adjudication. Preserved alternate suggestion, missing GM fill-ins, QS-Q1, F28 and creation guidance. Review history, implementation fixtures, release and layout planning excluded. No mechanical validation claimed. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover fictional checkout and delivery procedures — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/MARKETPLACE-OPERATIONS.md` — `94c0b03e85e5378c2372c8a155a1a42729154137`

Destination `Rules and Mechanics/Economics and Trade.md`, commit `18e3dd4c0e581f1a4b781c41156729d9c2342424`. Complete file readback matched the submitted text at the commit and on main. Proposed shipping, tax, delivery, collection, cancellation and returns, era and finance exceptions retained. Left historic catalogue counts, app architecture, tests and tool restrictions out. F18/F18B and earlier wallet, Means and load language still require comparison. No change to adopted prices. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the 335 career cross-references — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/OCCUPATION-INDEX.json` — `2ff65404c28a5cebeb7209cca0aef6c788a572fb`

Destination `Rules and Mechanics/Occupations.md`, commit `46c36a4b92ed22e8259e92d9633adb486a876595`. Complete file readback matched the submitted text at the commit and on main. Verified all career-to-profile links against the structured reverse references. No extra competencies or career grants. Individual sourcebook fields still pending. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover 862 descriptive specialization mappings — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/OCCUPATION-INDEX.json` — `2ff65404c28a5cebeb7209cca0aef6c788a572fb`

Destination `Rules and Mechanics/Occupations.md`, commit `8035a1f6593f1bbdfedbe87f1c5d7953602d6691`. Complete file readback matched the submitted text at the commit and on main. All 352 profiles, 1057 ordered links and 309 review candidates preserved. Every tag ID resolves. Exact competency and mapping ID arrays agree. No candidate promoted. Qualification, resource, variation and adaptation details still pending. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover occupation variation, qualification and advantage fields — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/OCCUPATION-INDEX.json` — `2ff65404c28a5cebeb7209cca0aef6c788a572fb`

Destination `Rules and Mechanics/Occupations.md`, commit `f5fd9ad022563d9c6c9fba05882cd43d8e55ec7b`. Complete file readback matched the submitted text at the commit and on main. Recovered 1,940 field groups across 351 profiles. Q1–12 and V1–5 are local lookup references for repeated qualification and verification text, not new identifiers for mechanics. No occupation grants changed. No additional section for O-234. Source review labels retained in original. Resource, competency and adaptation records separate. Mixed fields withheld from this batch for safety and scope review, including benign material in those fields.

- Alternative skills — O-004, O-008, O-021, O-035, O-037, O-050, O-065, O-083, O-091, O-129, O-164, O-181, O-188, O-193, O-202, O-234, O-247, O-249, O-251, O-254, O-257, O-259, O-260, O-263, O-264, O-265
- Advantage — O-004, O-023, O-041, O-050, O-053, O-055, O-057, O-062, O-063, O-067, O-074, O-082, O-083, O-084, O-086, O-088, O-089, O-096, O-097, O-098, O-101, O-107, O-129, O-158, O-168, O-172, O-181, O-194, O-195, O-201, O-216, O-234, O-255, O-265, O-293, O-299, O-324
- Specialist training — O-006, O-010, O-014, O-018, O-020, O-021, O-025, O-027, O-028, O-032, O-034, O-041, O-044, O-046, O-048, O-049, O-050, O-052, O-053, O-054, O-055, O-058, O-065, O-067, O-075, O-077, O-082, O-083, O-084, O-089, O-090, O-094, O-097, O-098, O-100, O-101, O-103, O-107, O-129, O-137, O-144, O-166, O-172, O-173, O-179, O-205, O-208, O-214, O-229, O-232, O-234, O-247, O-257, O-259, O-262, O-263, O-271, O-286, O-290, O-308, O-312, O-337, O-340, O-344
- Experience — O-021, O-038, O-050, O-065, O-082, O-083, O-091, O-093, O-096, O-129, O-172, O-234
- Credentials — O-021, O-035, O-046, O-065, O-086, O-091, O-093, O-096, O-181, O-229, O-234, O-251
- Authority — O-021, O-065, O-082, O-129, O-234, O-251, O-254, O-263

 Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover occupation-specific adaptation examples — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/OCCUPATION-INDEX.json` — `2ff65404c28a5cebeb7209cca0aef6c788a572fb`

Destination `Rules and Mechanics/Occupations.md`, commit `b65378dfd0ead96a03ea33aa0dce530fad51806a`. Complete file readback matched the submitted text at the commit and on main. 287 scenarios with governing skills, origin, context, reference deficits, bases, feasibility, milestone counts and demonstrations. Identical Section 5 rule stated once. Mixed entries held for safety or scope screening, including benign material. No new deficits applied. Deferred IDs — O-002, O-004, O-012, O-013, O-021, O-036, O-037, O-038, O-039, O-040, O-041, O-042, O-043, O-045, O-046, O-047, O-050, O-055, O-056, O-062, O-063, O-065, O-071, O-082, O-083, O-085, O-086, O-091, O-092, O-093, O-096, O-100, O-101, O-104, O-107, O-110, O-113, O-125, O-128, O-129, O-130, O-155, O-162, O-172, O-176, O-179, O-181, O-183, O-188, O-200, O-208, O-234, O-244, O-245, O-247, O-251, O-254, O-255, O-259, O-263, O-264, O-307, O-326, O-334, O-348. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover occupation training examples and resource cross-references — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/OCCUPATION-INDEX.json` — `2ff65404c28a5cebeb7209cca0aef6c788a572fb`

Destination `Rules and Mechanics/Advancement and Training.md`, commit `f2e9758ba1435f0991c9af578befd017e4d68a88`. Complete file readback matched the submitted text at the commit and on main. 1023 of 1370 linked practice records, with 310 distinct matching scopes and requirements. Joined by occupation, competency ID and level. Shared requirements stated once. CCDD-19 threshold language versus later global gate retirement unresolved. Deferred mixed records for safety or scope screening, including benign content. IDs by occupation follow.

- O-001 — G-161
- O-002 — P-011, P-004, G-162
- O-004 — P-013, G-162, P-004
- O-006 — P-016, G-162, P-011, P-004
- O-012 — P-017, P-011, P-004, G-162
- O-013 — G-162
- O-014 — G-163
- O-016 — G-163
- O-018 — P-001, G-161
- O-019 — P-001, G-034
- O-020 — P-011, P-004, G-162
- O-021 — P-001, P-003, P-010, G-101, G-161, G-124
- O-023 — P-001
- O-025 — P-001, G-161
- O-026 — P-001, G-161
- O-027 — P-048, G-169
- O-028 — G-161, G-124, G-093, G-101
- O-029 — G-106
- O-031 — G-161
- O-032 — G-126
- O-033 — G-106
- O-034 — G-161
- O-035 — P-021, G-167
- O-036 — P-027, P-022, P-039, G-141, P-026
- O-037 — P-021, G-167, G-101
- O-038 — P-028, P-041, P-043, G-119
- O-039 — P-081, G-120, G-050, P-021, G-113, G-116
- O-040 — P-023, G-091, G-093, G-092
- O-041 — P-024, G-181, G-137, G-182
- O-042 — G-101, P-029, G-106, G-108
- O-043 — P-021, P-119, G-169, G-093
- O-044 — P-021
- O-045 — P-040, P-030, G-187, P-022
- O-046 — P-050, P-048, G-167, G-169
- O-047 — P-024, G-181, G-167, G-187
- O-048 — P-030, G-187, G-170, G-150
- O-049 — G-170
- O-050 — G-141, G-143, G-187, G-124
- O-051 — G-027
- O-052 — G-167
- O-053 — G-181, G-137, G-040, G-143
- O-054 — G-167
- O-055 — G-106, P-052, P-053, G-112
- O-056 — G-106, P-052, P-053, G-112
- O-057 — G-106, G-103
- O-059 — P-070, P-053, G-137, P-060, G-112, G-104, G-103
- O-061 — P-053, G-112
- O-062 — P-019, G-162, G-118, G-112
- O-063 — G-106
- O-064 — G-106, G-114
- O-065 — P-065, G-118, G-112, G-145
- O-066 — G-101, G-106
- O-067 — G-106
- O-068 — G-106, G-103
- O-069 — G-106
- O-071 — P-069, G-117, G-106, G-119
- O-072 — P-070, G-137, SL-G-018, P-060, P-053, G-112, G-104, G-103
- O-073 — G-106, P-060, P-053, G-112
- O-074 — G-101
- O-075 — G-106
- O-076 — G-106
- O-077 — G-003, G-112
- O-079 — G-106
- O-080 — G-114
- O-081 — DZ-G-058, G-106
- O-082 — G-114, P-131, G-119, G-118
- O-083 — G-112, P-131, G-118
- O-088 — P-069, G-119, G-114, G-116
- O-089 — G-114, P-131
- O-090 — G-003, G-112, P-131
- O-091 — P-131, G-118, P-136, G-119
- O-092 — G-116
- O-093 — G-077, G-112, G-118
- O-094 — P-069, G-106
- O-095 — G-114
- O-096 — P-133, G-168, G-115, G-118
- O-098 — G-118
- O-099 — G-114
- O-101 — G-077, G-112
- O-104 — G-162
- O-107 — P-105, G-086, G-087, P-106, G-081
- O-108 — G-075
- O-109 — G-075
- O-112 — G-075
- O-115 — G-094, G-075
- O-117 — G-075
- O-120 — G-075
- O-122 — G-075
- O-123 — G-075, G-064
- O-126 — G-064
- O-129 — P-085, G-112, G-116, G-118
- O-130 — G-112
- O-135 — P-087, G-077
- O-139 — G-186
- O-143 — G-064
- O-146 — G-075
- O-148 — G-064
- O-149 — G-064
- O-150 — G-060
- O-152 — G-042, G-060
- O-153 — G-075, G-064
- O-154 — G-052, G-060
- O-155 — G-048, G-050, G-047
- O-156 — G-060
- O-159 — G-064
- O-160 — G-064
- O-162 — G-075
- O-163 — G-064
- O-164 — G-060
- O-166 — G-052, DZ-G-029, G-060
- O-168 — DZ-G-028
- O-170 — G-064
- O-171 — G-048
- O-172 — DZ-G-027, DZ-G-093, G-060
- O-175 — G-048
- O-176 — G-064
- O-178 — DZ-G-029, G-052, G-060
- O-179 — G-060
- O-180 — G-027
- O-181 — G-027
- O-182 — G-027
- O-183 — G-027
- O-184 — G-115, G-031, G-027
- O-185 — G-167
- O-186 — G-027
- O-187 — G-027
- O-188 — G-027
- O-190 — G-027
- O-193 — G-027
- O-194 — G-027
- O-196 — DZ-G-075
- O-197 — G-027
- O-198 — G-027
- O-200 — G-027
- O-204 — G-018, G-137
- O-209 — G-019, G-003
- O-210 — G-114
- O-221 — DZ-G-010, DZ-G-015
- O-223 — G-018, DZ-G-013
- O-228 — G-114
- O-229 — G-166
- O-234 — P-074, G-168, G-167
- O-236 — G-168
- O-245 — SL-G-004
- O-247 — G-167, G-168
- O-251 — G-040, G-137, G-140
- O-254 — G-081, G-087, G-086
- O-259 — G-040, SL-G-017, G-137
- O-263 — DZ-G-076, G-040, G-137
- O-264 — G-027
- O-265 — G-027
- O-268 — G-163
- O-270 — G-126
- O-273 — G-200
- O-274 — G-200
- O-275 — G-126
- O-278 — G-126
- O-283 — G-126
- O-289 — G-126
- O-291 — G-003
- O-292 — G-003
- O-293 — G-003
- O-303 — P-119
- O-308 — G-152
- O-310 — G-126
- O-313 — G-167
- O-317 — G-003
- O-318 — G-003
- O-319 — G-003
- O-322 — SL-G-020
- O-329 — G-003
- O-330 — G-003, G-064, G-060
- O-331 — G-003
- O-332 — G-003
- O-341 — G-003
- O-342 — G-167
- O-348 — G-126
- O-349 — G-027

 Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover crafting disciplines and material lots — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json` — `e599d4293cb106e8c0472c12fe50b52e57ad026e`

Destination `Rules and Mechanics/Crafting.md`, commit `bf99f3f87e56efb1128bc9203dbeba3e16542aad`. Complete file readback matched the submitted text at the commit and on main. 17 discipline reference sets and 85 material records. Existing discipline overview retained. No stock, conversion or pricing approval. Paper rendering omits schema metadata. Dashes represent absent values. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover container and package crosswalk — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Crafting-and-Construction/CRAFTING-MARKETPLACE-CROSSWALK.json` — `dfd04fe8b595d3b8573370384ca33dc8d0a6018c`

Destination `Rules and Mechanics/Crafting.md`, commit `583538d0a667db7af8f30e244b8adcdbc87e5792`. Complete file readback matched the submitted text at the commit and on main. Ten conditional container records and 45 unresolved references. No unconditional consumable conversion. The 945-item source count remains historical. Paper rendering omits schema metadata. Dashes represent absent values. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover material packages and specialty tool quotes — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json` — `5cf9e5d9da5189399d8f37bafbba6930fca394d3`

Destination `Rules and Mechanics/Crafting.md`, commit `376a3499c48b270420542c75e963c8ada20bb8c9`. Complete file readback matched the submitted text at the commit and on main. 85 material packages and 16 tool candidates, including the retired duplicate. Candidate status and overlap qualifications retained. No price or availability ratified. Paper rendering omits schema metadata. Dashes represent absent values. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover core crafting projects and output definitions — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json` — `d6a7693e656967cf84c5046329a233cd500af339`

Destination `Rules and Mechanics/Crafting.md`, commit `ff7ddeb60e9f0515d921b3403898cb95415e9ae2`. Complete file readback matched the submitted text at the commit and on main. 50 proposed game records and 33 output definitions. Preserved allocation, gates, abstract consumption, time, failure and cost fields. D8 approval pending. Software test counts excluded. No production or playtest certification. Paper rendering omits schema metadata. Dashes represent absent values. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover construction quantity and valuation assumptions — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json` — `afcd9d7e06e69297a589ab4b6e7ed4311186603f`

Destination `Rules and Mechanics/Construction.md`, commit `d43af7d9ac8a2c5ef6068de678b82a4168d87495`. Complete file readback matched the submitted text at the commit and on main. Additional mass, availability, package and labor bases for MAT-086–102, four existing forms and six equipment references. Preserved calibration figures. Existing construction tables and takeoff not recopied. Remaining field-level parity unverified. Paper rendering omits schema metadata. Dashes represent absent values. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the 2051 local goods directory and branch links — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/DEAD-ZONE-CATALOGUE.json` — `e537e31fc76d25da4875b79f53d7a0569694592c`
- `data/dead-zone/equipment-catalogue.proposed.json` — `7c42fcd95fd668ce6281a31c0f4777708f0b012d`
- `data/dead-zone/supplier-master-inventories.json` — `98cc1d9bff52c6cc0621048828521dc96491b463`

Destination `Inventory/Dead Zone Inventory.md`, commit `8405e8d4fe7e771be44fde7b90c7f01e5c69bb92`. Complete file readback matched the submitted text at the commit and on main. 176 provisional identities, matching equipment records and all 265 local links across 15 inventories. Verified all linked IDs. DZ-LOCAL-030, 112 and 147 are aliases without separate price records. No stock inferred. Legacy product section remains outstanding. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover settlement factors and local pricing proposals — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/DEAD-ZONE-CATALOGUE.json` — `e537e31fc76d25da4875b79f53d7a0569694592c`
- `data/dead-zone/settlement-pricing.proposed.json` — `fc221714e70b4b10bc9052d2b971304860352700`
- `data/dead-zone/commerce-channels.proposed.json` — `3c74a7e929cb070d3ee69f5ffb458d6a0d80cebe`

Destination `Inventory/Dead Zone Inventory.md`, commit `c8accf89f015ea7e91c1a8ef1e39bec43408c637`. Complete file readback matched the submitted text at the commit and on main. 173 local prices matched the standalone pricing source. All 78 profiles and coverage rows, 40 barter holds and whole-catalogue counts retained. RF-106 individual class decisions distinguished from overall proposed status. Pricing GM flags differ from equipment on 12 entries and from channel flags on 111. Both sets retained. Legacy pricing not included in this batch. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover shared Core product and retailer references — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` — `63b82a3880bbf67edaf39915110e631823aff0d3`

Destination `Inventory/Core Inventory.md`, commit `1799593c3f2dbfd9896f8070312bb8c24a32510d`. Complete file readback matched the submitted text at the commit and on main. Partial transfer including 2,059 of 2,274 distinct products and 2,145 of 2,360 listings. Matched every included product to at least one listing. Confirmed common access settings and equality of listing stock defaults and reference quantities. 129 local display groups factor repeated terms without granting mechanics. Excluded catalogue schema, build paths, checkout flags and logo tasks. Source marks release pending despite separate creator release direction. No release status changed. Specialist crafting tool supplements and excluded mixed or weapon-related entries remain outside this batch. The following IDs were withheld, including incidental matches.

SKU-0093, SKU-0094, SKU-0095, SKU-0096, SKU-0133, SKU-0134, SKU-0135, SKU-0136, SKU-0193, SKU-0194, SKU-0195, SKU-0196, SKU-0197, SKU-0198, SKU-0199, SKU-0200, SKU-0205, SKU-0206, SKU-0207, SKU-0208, SKU-0325, SKU-0326, SKU-0327, SKU-0328, SKU-0389, SKU-0390, SKU-0391, SKU-0392, SKU-0393, SKU-0394, SKU-0395, SKU-0396, SKU-0397, SKU-0398, SKU-0399, SKU-0404, SKU-0405, SKU-0406, SKU-0407, SKU-0408, SKU-0409, SKU-0410, SKU-0411, SKU-0412, SKU-0413, SKU-0414, SKU-0415, SKU-0416, SKU-0417, SKU-0418, SKU-0419, SKU-0420, SKU-0421, SKU-0422, SKU-0423, SKU-0424, SKU-0425, SKU-0426, SKU-0427, SKU-0468, SKU-0469, SKU-0470, SKU-0471, TL-0021, TL-0024, TL-0057, TL-0063, TL-0073, TL-0095, TL-0105, TL-0106, TL-0107, TL-0108, TL-0109, TL-0110, TL-0111, TL-0112, TL-0113, TL-0114, TL-0119, SKU-EQ-029, SKU-EQ-034, SKU-EQ-049, SKU-EQ-050, SKU-EQ-052, SKU-EQ-082, SKU-EQ-098, SKU-EQ-099, SKU-EQ-100, SKU-EQ-102, SKU-EQ-103, SKU-EQ-104, SKU-EQ-105, SKU-EQ-106, SKU-EQ-107, SKU-EQ-118, SKU-FW-001, SKU-FW-002, SKU-FW-003, SKU-FW-004, SKU-FW-005, SKU-FW-006, SKU-FW-007, SKU-FW-008, SKU-FW-009, SKU-FW-010, SKU-FW-011, SKU-FW-012, SKU-FW-013, SKU-FW-014, SKU-FW-015, SKU-FW-016, SKU-FW-017, SKU-FW-018, SKU-FW-019, SKU-FW-020, SKU-FW-021, SKU-FW-022, SKU-FW-023, SKU-FW-024, SKU-AX-001, SKU-AX-002, SKU-AX-003, SKU-AX-004, SKU-AX-005, SKU-AX-006, SKU-AX-007, SKU-AX-008, SKU-AX-009, SKU-AX-010, SKU-AX-011, SKU-AX-012, SKU-AX-013, SKU-AX-014, SKU-AX-015, SKU-AX-016, SKU-AX-017, SKU-AX-018, SKU-AX-019, SKU-AX-020, SKU-AX-021, SKU-AX-022, SKU-AX-023, SKU-AX-024, SKU-AX-025, SKU-AX-026, SKU-AX-027, SKU-AX-028, SKU-AX-029, SKU-AX-030, SKU-AX-031, SKU-AX-032, SKU-AX-033, SKU-AX-034, SKU-AX-035, SKU-AX-036, SKU-AX-037, SKU-AX-038, SKU-AX-039, SKU-AX-040, SKU-AX-041, SKU-AX-042, SKU-AX-043, SKU-AX-044, SKU-AM-C01, SKU-AM-C02, SKU-AM-C03, SKU-AM-C04, SKU-AM-C05, SKU-AM-C06, SKU-AM-C07, SKU-AM-C08, SKU-AM-C09, SKU-AM-C10, SKU-AM-C11, SKU-AM-C12, SKU-AM-C13, SKU-AM-C14, SKU-AM-C15, SKU-AM-C16, SKU-AM-C17, SKU-KN-001, SKU-KN-002, SKU-KN-003, SKU-KN-004, SKU-KN-005, SKU-KN-006, SKU-KN-007, SKU-KN-008, SKU-KN-009, SKU-KN-010, SKU-KN-011, SKU-KN-012, SKU-KN-013, SKU-KN-014, SKU-KN-015, SKU-KN-016, EXP-0012, EXP-0139, EXP-0303, EXP-0304, EXP-0305, EXP-0306, EXP-0307, EXP-0308, EXP-0328, EXP-0329, EXP-0330, EXP-0772, EXP-0773, EXP-0903, EXP-0960, EXP-0961, EXP-1078, EXP-1079

 Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the Signal Lost availability index — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` — `63b82a3880bbf67edaf39915110e631823aff0d3`

Destination `Inventory/Signal Lost Inventory.md`, commit `c4283d652075cc58632889511812ba974b6ec723`. Complete file readback matched the submitted text at the commit and on main. 2,145 listings linked by shared Core identity. Preserved full availability string, second position, access and reference stock, and all five proposed defaults. No assumption of service or current stock. Same withheld set as the Core batch. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover legacy supplier eligibility and quote references — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `data/dead-zone/DEAD-ZONE-CATALOGUE.json` — `e537e31fc76d25da4875b79f53d7a0569694592c`
- `data/dead-zone/equipment-catalogue.proposed.json` — `7c42fcd95fd668ce6281a31c0f4777708f0b012d`
- `data/dead-zone/settlement-pricing.proposed.json` — `fc221714e70b4b10bc9052d2b971304860352700`
- `data/dead-zone/supplier-master-inventories.json` — `98cc1d9bff52c6cc0621048828521dc96491b463`
- `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` — `63b82a3880bbf67edaf39915110e631823aff0d3`

Destination `Inventory/Dead Zone Inventory.md`, commit `38cbd4955b457d9808ef1fbbafda7acadd31797a`. Complete file readback matched the submitted text at the commit and on main. 450 legacy product records and 2,417 supplier links retained. All 20 shared product fields agree with the pinned Core file. The consolidated Dead Zone reference cites Core ccd2f049f72c2b6546be609a82a9d4f94afdb9d8, the master source cites 041afb654700838fcb08e54516ca785b0e3d1792 and the pinned file is 63b82a3880bbf67edaf39915110e631823aff0d3. Revision discrepancy preserved. Equipment, pricing, category and listing flags checked against component data. No routine stock or approval implied. 181 legacy IDs and 549 links withheld for scope and safety, including mixed or incidental matches. IDs — SKU-0133, SKU-0134, SKU-0135, SKU-0136, SKU-0193, SKU-0194, SKU-0195, SKU-0196, SKU-0197, SKU-0198, SKU-0199, SKU-0200, SKU-0325, SKU-0326, SKU-0327, SKU-0328, SKU-0389, SKU-0390, SKU-0391, SKU-0392, SKU-0393, SKU-0394, SKU-0395, SKU-0396, SKU-0397, SKU-0398, SKU-0399, SKU-0400, SKU-0401, SKU-0402, SKU-0403, SKU-0404, SKU-0405, SKU-0406, SKU-0407, SKU-0420, SKU-0421, SKU-0422, SKU-0423, SKU-0424, SKU-0425, SKU-0426, SKU-0427, SKU-0468, SKU-0469, SKU-0470, SKU-0471, SKU-AM-C01, SKU-AM-C02, SKU-AM-C03, SKU-AM-C04, SKU-AM-C05, SKU-AM-C06, SKU-AM-C07, SKU-AM-C08, SKU-AM-C09, SKU-AM-C10, SKU-AM-C11, SKU-AM-C12, SKU-AM-C13, SKU-AM-C14, SKU-AM-C15, SKU-AM-C16, SKU-AM-C17, SKU-AX-001, SKU-AX-002, SKU-AX-003, SKU-AX-004, SKU-AX-005, SKU-AX-006, SKU-AX-007, SKU-AX-008, SKU-AX-009, SKU-AX-010, SKU-AX-011, SKU-AX-012, SKU-AX-013, SKU-AX-014, SKU-AX-015, SKU-AX-016, SKU-AX-017, SKU-AX-018, SKU-AX-019, SKU-AX-020, SKU-AX-021, SKU-AX-022, SKU-AX-023, SKU-AX-024, SKU-AX-025, SKU-AX-026, SKU-AX-027, SKU-AX-028, SKU-AX-029, SKU-AX-030, SKU-AX-031, SKU-AX-032, SKU-AX-033, SKU-AX-034, SKU-AX-035, SKU-AX-036, SKU-AX-037, SKU-AX-038, SKU-AX-039, SKU-AX-040, SKU-AX-041, SKU-AX-042, SKU-AX-043, SKU-AX-044, SKU-EQ-029, SKU-EQ-034, SKU-EQ-049, SKU-EQ-050, SKU-EQ-082, SKU-EQ-098, SKU-EQ-099, SKU-EQ-100, SKU-EQ-101, SKU-EQ-102, SKU-EQ-103, SKU-EQ-104, SKU-EQ-105, SKU-EQ-106, SKU-EQ-107, SKU-EQ-118, SKU-FW-001, SKU-FW-002, SKU-FW-003, SKU-FW-004, SKU-FW-005, SKU-FW-006, SKU-FW-007, SKU-FW-008, SKU-FW-009, SKU-FW-010, SKU-FW-011, SKU-FW-012, SKU-FW-013, SKU-FW-014, SKU-FW-015, SKU-FW-016, SKU-FW-017, SKU-FW-018, SKU-FW-019, SKU-FW-020, SKU-FW-021, SKU-FW-022, SKU-FW-023, SKU-FW-024, SKU-KN-001, SKU-KN-002, SKU-KN-003, SKU-KN-004, SKU-KN-005, SKU-KN-006, SKU-KN-007, SKU-KN-008, SKU-KN-009, SKU-KN-010, SKU-KN-011, SKU-KN-012, SKU-KN-013, SKU-KN-014, SKU-KN-015, SKU-KN-016, TL-0021, TL-0024, TL-0057, TL-0063, TL-0073, TL-0095, TL-0105, TL-0106, TL-0107, TL-0108, TL-0109, TL-0110, TL-0111, TL-0112, TL-0113, TL-0114, TL-0119. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover 120 supporting equipment archetypes — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/CATALOGUE-AUTHORITY-INDEX.md` — `5576ca1dad8a52d22a4be0b9489f7ccedbbb682f`
- `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` — `a982d808e5309dbde882d01ee005f515bc5726ae`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `75093cae77941dee8da1ceb025d92ffc4746889c`. Complete file readback matched the submitted text at the commit and on main. 2026-12-06 classification: EQ identifiers and availability definitions are supporting material only. F17D owns access. EQ-146 already recorded separately. Omitted technical checks, amendment workflow and weapon-related sections. Other held or mixed entries — EQ-028, EQ-029, EQ-031, EQ-032, EQ-034, EQ-049, EQ-050, EQ-052, EQ-053, EQ-082, EQ-094, EQ-097, EQ-118, EQ-135, EQ-136. The authority index classifies R6–R10 overlays including previously recovered R9 as historical only. Preserve its proposed label without using it as a rules or inventory authority. Only consolidated Core/Signal Lost and Dead Zone catalogues govern reference inventory. Proposal and supplier files remain supplemental. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the consolidated specialty tool supplement — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` — `63b82a3880bbf67edaf39915110e631823aff0d3`

Destination `Inventory/Core Inventory.md`, commit `b5f135590507d8bcaea7da919c2e038ab0e469f5`. Complete file readback matched the submitted text at the commit and on main. 13 specialty tool records and three consolidation records. Kept distinct from the 16 proposed purchase references. No formal listing approval or stock inferred. F21 adequacy unchanged. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the GM Handbook examples and associated scope briefs — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/GM-Handbook/GM-HANDBOOK.md` — `a4776debf0ce09c12bf849c4ef59f14fc5f5fae1`
- `Publications/Dead-Zone/DEAD-ZONE.md` — `a4ebfbd10f288e3ee322ff80fcba1e702806b470`
- `Publications/Signal-Lost/SIGNAL-LOST.md` — `ed5c881a71926d7189515eb7430e2c8a3f0dc740`
- `Publications/Transition-Handbook/TRANSITION-HANDBOOK.md` — `e08404a3ca72c307a08a24d312239c41ca6ba9dc`
- `Publications/Investigation-Handbook/INVESTIGATION-HANDBOOK.md` — `10d3017071a2311a097d9b998869f86533a1745a`
- `Publications/Homebrew-Creators-Guide/HOMEBREW-CREATORS-GUIDE.md` — `acc852b7ef58c5b758ef7057b6446b05f7283545`

Destination `Publications/Game Master Handbook.md`, commit `05fed4094ea377520a4f1a98f110175aae261afe`. Complete file readback matched the submitted text at the commit and on main. GM draft and proposed placement kept GM-only. Related design inputs cover era transitions, investigation and homebrew. No new mechanics, publication or license. Omitted digital options, cross-repository paths, test commands and repetitive production boilerplate. Historical twelve-title scope versus later additions remains open. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover the Player Handbook credits and reader notices — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/Front-Matter/F03-credits-copyright-publication.md` — `0712825786647a687654d15f2714ec9d517c32a7`

Destination `Publications/Player Handbook.md`, commit `6129b2fa317ccc4198548a378f9a8829a81a0334`. Complete file readback matched the submitted text at the commit and on main. Preserved F03 front matter including copyright, creator credit, fictional setting and reader notices. Appended for recovery only, front matter ordering pending. Stated intention for a separate SRD is not a license grant or an SRD release. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Survival Handbook catalogue guidance — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Survival-Handbook/SURVIVAL-HANDBOOK.md` — `2ed722693e8ae23448e1248a95f2c44328b5bbda`

Destination `Rules and Mechanics/Survival.md`, commit `517111bffd4b6a673243458b2c3eedea2928042b`. Complete file readback matched the submitted text at the commit and on main. Proposed catalogue and activity guidance, including horse-only mount limit and reference ownership. GM-facing editorial use. No duplicated hazard profiles or new disease procedures. Layout and playtesting open. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover seven noncanonical era playtest characters — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/08-ERA-PREGENS.generated.md` — `702a4ddb7bb1d0480b54bac2762e63d19059ac38`

Destination `Characters/Pregenerated Characters.md`, commit `d6de25be2c2b87d666886edceaf1a2d32695d564`. Complete file readback matched the submitted text at the commit and on main. File 08, Signal Lost B-1–3 and Dead Zone C-1–4. Printed snapshots only. No generator, no changes to approved roster. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover human playtest forms, era tracks and reference cards — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/00-README-AND-SOURCE-AUTHORITY.md` — `efa6c2b01f764daae6a6edbeea1e18609cfa8d7f`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/01-GM-GUIDE-SETUP-AND-FORMS.md` — `e55ce527264bba861d3af50d11bf92e83d6b8793`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/02-TRACK-A-CORE.md` — `d07ef709798aa647304e4d9e315053b20e52e9a3`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/03-TRACK-B-SIGNAL-LOST.md` — `239f51c3e016a3c462dd453fcbf7f9d932e9ae7f`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/04-TRACK-C-DEAD-ZONE.md` — `b13e5eb2fce56a899d0a2b06382ffe7f63cee60b`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/05-CROSS-ERA-AND-PRESET-VALIDATION.md` — `fcac9047455b95e5b28a8e96ec2754d0cecec6e4`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/06-REFERENCE-SHEETS.md` — `91df0a0ee1d5f2517d83110984b0a9c6cef7f6b1`
- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/07-COVERAGE-AND-BLOCKERS.md` — `ebc105b2d17c8ff6bdd9e1235483e79094a9e0b8`

Destination `Game Master/Human Playtest.md`, commit `0f7bca8db25fb1b5878a37a3de317a33d19bcd7a`. Complete file readback matched the submitted text at the commit and on main. Files 00 (ground rules) and 01–07. A2.2 weapon exercise withheld. Source filenames shortened to reference titles. RF-103, RF-104, RF-105 and Advanced drill scheduling remain open as recorded. No sessions claimed. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Core A1 walkthrough and facilitator script — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Development/Playtesting/HUMAN-PLAYTEST-PACKAGE/09-SESSION-A1-EXECUTION-KIT.md` — `45ffcb8e9390d6b0ffbc5cc3de1ee980e35e7585`

Destination `Game Master/Human Playtest.md`, commit `75a9fee3eeb303cb436586eb711bcb88cab1630a`. Complete file readback matched the submitted text at the commit and on main. File 09. Paper fixtures and original findings only. Package check omitted. No human results or issue resolutions inferred. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Core roleplay box and chapter scope notes — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Players-Handbook/CORE-RULEBOOK.md` — `cf589566f93903becc75793b160cba946f03048e`

Destination `Publications/Player Handbook.md`, commit `3c7b48ee494737466e85f94b240055053a601d31`. Complete file readback matched the submitted text at the commit and on main. Draft publication guidance only. Standard age trade and proposed 50+ review remain distinct. No reconciliation of age exceptions or tutorial placement. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Inventory checkpoint after `bde22da` — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Optional-and-Configuration/F28-module-manifest.v1.json` — `6a03f2c19430ed7a1518eba52734ceab99601457`
- `World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json` — `b5446f929b58f8b57995b09676372f210c115634`

No duplicate transfer. F28 manifest comparison matched 163 owner and six-preset rows after formatting normalization. Five software/export rows excluded. Of 25 selection phrases, 22 matched, two concern software and one mixed F27 package rule remains flagged. All seven animal water values already appear in Travel and Environment. This match does not close RF-104.

Human playtest files 00–09 are accounted for with the omissions above. No human test was performed. Mixed development decisions and historical variants remain subject to the existing unique-content and authority limits. Earlier withheld IDs and conflicts remain open. No source change, authority transfer or Step 2 sign-off.


### Recover all competency level values by complexity — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/SKILL-NOTES.md` — `ae0330117c089369f6b0dc60b603da24bf483277`

Destination `Rules and Mechanics/Competencies.md`, commit `392178b1ae3cc96bdb1894ad6cf6fe0c7ee3669c`. Complete file readback matched the submitted text at the commit and on main. Matched all 550 roster IDs and complexities. Each of 2,750 source rows matches its shared complexity table verbatim, including hours, days, PCP, both CDR columns and bonus. No new calculations or changes to access rules. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Record skipped competency assessment transfer — 2026-12-12

**Blocked and skipped — not migrated.** `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89` → `Mechanics/Characters/SKILL-NOTES.md` (blob `ae0330117c089369f6b0dc60b603da24bf483277`) → `Rules and Mechanics/Competencies.md` on main. Automatic approval review rejected the public update over mixed software and cybersecurity content and the full roster in the destination. The filtered attempt also failed. No assessment batch committed. All 550 detailed resource and evidence entries, the 2,750 assessment clauses and associated overlap notes remain outstanding. The verified numerical progression at `392178b` is distinct. Original preserved. Do not count exclusions as recovered.


### Record skipped F09B examples — 2026-12-12

**Blocked — not migrated.** `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89` → `Rules/Characters/F09B-General-Skill-Examples.md` (blob `98045f33a69bffe426b1ba12e52e5323939054ee`) → `Rules and Mechanics/Skills.md`. Automatic approval review rejected the public full-file write because the existing skill catalogue contains mixed weapons and computing entries. All 30 proposed example rows and six worked checks remain outside this batch. Existing framework unchanged. Original preserved.


### Recover optional F12C NPC group and force rating tables — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md` — `2801843d6f90430959f391f5f7266c59be762c06`

Destination `Rules and Mechanics/Combat.md`, commit `2882013f01416e7cc0aae323e35496ac03d4848b`. Complete file readback matched the submitted text at the commit and on main. Sections 2–6, all three numeric tables and quick reference, six judgment calls and provisional approval note. GM only. Abstract dice procedures only. Omitted task examples from §4 and test implementation from §7. Earlier pending note is historical. Playtesting and balance review remain open. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover homebrew dependency and continuity requirements — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Optional-and-Configuration/F27-Homebrew-and-Extensibility.md` — `1caa4087f61fc7bdec5e8ef935f4458b82f23fea`
- `Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md` — `661f6d2ea989527dbe1d39fc569e21b862ea76d5`

Destination `Rules and Mechanics/Optional Rules.md`, commit `75bf94326d712221b70fc0af03d189b432b2e6cf`. Complete file readback matched the submitted text at the commit and on main. F27 package contract, F28.12 selection and dependency clauses. Preserved indirect dependencies, cycles, missing approvals, version ranges, campaign copy and orphan checks. Implementation, import and export instructions and tests excluded. Mixed manifest row remains partial. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover F12B condition effects and vehicle records — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md` — `b53012a98ff445c5f74c07fd59cbfed689baa605`

Destination `Rules and Mechanics/Combat.md`, commit `eb1b21fc40b19b43eb231f0e06b618ab0765df2b`. Complete file readback matched the submitted text at the commit and on main. Section 1 including 12 conditions, five consciousness rules and the December 10 feasibility and cap sequence. Section 4 includes nine vehicle records, driving, Hull states and separate damage accounting. Partial only. Sections 2–3, attack and collision procedures, full judgment register and tests not included. The older F12B pointer remains historical. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover F12 opposed checks for holds and chases — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Combat-and-Health/F12-Combat.md` — `d083350a4e316d9e64b6fbeda8d585f18229e8a1`

Destination `Rules and Mechanics/Combat.md`, commit `15f805a613e8509dcc387a94872705918fcee602`. Complete file readback matched the submitted text at the commit and on main. Both sections verbatim, including action costs, tie outcomes, escape, four chase bands and the no-automatic-damage rule. Supplies the F12B references for held and restrained states and vehicle chases. Other mixed F12 material remains partial. No equipment procedures transferred. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Divergent Futures campaign material requirements — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Divergent-Futures/DIVERGENT-FUTURES.md` — `42a9d233846d1012cb4814e09e834b90574c7e23`

Destination `Game Master/Campaign Management.md`, commit `0c714b7a996267f574f1e5a0ca8509b4a0683e0c`. Complete file readback matched the submitted text at the commit and on main. GM publication brief only. Preserves shared-start preference, printable materials, character options and recovery paths. No new campaign, release or change of authority. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover Equipment Compendium draft conventions — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Publications/Equipment-Compendium/EQUIPMENT-COMPENDIUM.md` — `dda3bdc75f07611ef8a458e49fa7450a01a4b3d1`
- `Publications/Equipment-Compendium/Manuscript/CORE-EQUIPMENT-DRAFT.md` — `cd24eecb687b66de3a842a8840bc46620968db14`

Destination `Rules and Mechanics/Inventory Rules.md`, commit `533dc5851929a3258a07ccc83d8dabb2a534a70d`. Complete file readback matched the submitted text at the commit and on main. Preserves historical 145-item draft versus 146-archetype reference and differing load-unit wording without resolution. Catalogue not imported as new products. Weapon-specific material excluded. No certification. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Record blocked retailer planning and historical catalogue exclusions — 2026-12-12

**Not migrated.** Automatic review rejected the full public write to `Rules and Mechanics/Inventory Rules.md` because it included weapon-related content. At `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`, `World/Equipment-and-Commerce/RETAILER-REGISTRY.json` (blob `d73d73a1c68eba91f91054b2bfae5a378683422b`) and `World/Equipment-and-Commerce/MARKETPLACE-TOOLS-EXPANSION.md` (blob `d32539abab5b0598f3397d9a0c67dd549227bb21`) remain pending. No planning targets count as stock. The earlier Compendium transfer is separate. Per `World/Equipment-and-Commerce/CATALOGUE-AUTHORITY-INDEX.md`, the following are historical provenance only and excluded from new transfers: `World/Equipment-and-Commerce/MARKET-PRODUCTS.json`, `World/Equipment-and-Commerce/MARKET-RECONCILIATION-R7.json`, `World/Equipment-and-Commerce/MARKET-RETAIL-ACCESS-R10.json`, `World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json`, `World/Equipment-and-Commerce/RETAIL-EXPANSION-R6.md`, `World/Equipment-and-Commerce/RETAIL-EXPANSION-R7.md`. Originals preserved.


### Recover learning, capacity and transition reference charts — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Reference/MANUAL-CHARTS.md` — `7cb647a723a0faf95ae22ec0530a87487a1443d7`
- `World/Characters/CHARACTER-COMPANION.md` — `ce09fc9ef8962217c74b741fb1d69d16b3ce7a8a`

Destination `Rules and Mechanics/Advancement and Training.md`, commit `56b46d63e9c0ca6c56b3134f201096a1331a57f3`. Complete file readback matched the submitted text at the commit and on main. MC-01–07, MC-08 tables 6–8, MC-11 and only the B.1 paper training-day table. No app design, code or retired eligibility matrix. MC-08 table 5 older complexity 6–7 hour bases conflict with MC-03 and are deferred. Adaptation remains under review. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Recover transitional skill values and career examples — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Resources/Reference/MANUAL-CHARTS.md` — `7cb647a723a0faf95ae22ec0530a87487a1443d7`

Destination `Rules and Mechanics/Advancement and Training.md`, commit `4bde38b51dcf6342ad4783b15ad758e0c7494a0f`. Complete file readback matched the submitted text at the commit and on main. MC-08 source table 1 partial, 26 numeric rows. Close Combat, Firearms, Archery and Computing rows omitted. Original SL to DZ heading versus BP-trained total wording left unresolved. Table 2 retains 14 occupational families and 42 example roles. Both R06 tables 3 and 4 already matched Resolution verbatim, including all 17 numeric rows. No change to active profiles. Step 2 publication classification and independent paper-play review remain open. Sources unchanged.


### Record outstanding infrastructure questions and reference checks — 2026-12-12

Pinned source `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`. `History/Reference/DZ-INF-MECHANICAL-REQUIREMENTS.md` (blob `6d07472b53b15d1f2a8e50f44c62f39aac21bb0b`) is a historical handoff only. All eight questions remain unresolved. No settlement capacity, new procedure or authority is assigned.

| ID | Deferred review |
|---|---|
| IM01 | Determine whether existing settlement and property rules represent localized electricity, distribution, capacity and reliability independently. |
| IM02 | Review existing production, crafting and business dependencies on utilities; avoid duplicate modifiers or arbitrary thresholds. |
| IM03 | Review maintenance, construction and repair requirements against existing worker-day and material rules. |
| IM04 | Review healthcare, water, sanitation, food preservation and public service continuity against existing rules. |
| IM05 | Review occupational viability separately from character competency and training. |
| IM06 | Review Common Post correspondence and commerce against existing communication and economic procedures. |
| IM07 | Review settlement prosperity, governance, resilience and faction relationships as separate narrative variables; no automatic hostile encounter trigger. |
| IM08 | Review era applicability, campaign alternatives, data authority and disclosure. |

At `8be425c`, all 113 included data and header lines from the selected Manual Charts and B.1 tables matched `Rules and Mechanics/Advancement and Training.md`. The four omitted transition rows and the older hour bases remain outside that transfer. MC-08 table 9 is retired. MC-09 and MC-10 are pointers and illustration briefs. No revival of retired eligibility rules.

`Publications/Players-Handbook/00-OUTLINE.md` and `Publications/Players-Handbook/Layout/` are derivative planning and layout references. Historical open questions remain in source without adjudication. F29 production structure, F30 rights administration and application design outside the B.1 printed table are excluded from gameplay transfers. No independent paper-play certification or Step 2 sign-off. Blocked material remains unmigrated. Originals retained.


### Consolidated migration exceptions and missing content — 2026-12-12

**Recovery checkpoint `43a89b7` · main · partial.** This is a status report against the existing inventory and verified batch entries for `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`. No repeated discovery, branch audit, source deletion, rule changes or authority transfer. Later verified transfers supersede earlier pending labels only for the portions they explicitly cover. Original files and earlier batch entries retain the detailed provenance. Counts below overlap and must not be added together.

#### Blocked transfers — no credit for excluded content

Automatic approval review rejected these public full-file writes. Leave them skipped. A rejection of a file does not determine the status of every passage in it.

| Pinned source → intended destination | Still missing | What survived |
|---|---|---|
| Mechanics/Characters/SKILL-NOTES.md → Rules and Mechanics/Competencies.md | 550 detailed assessment and resource records, 2,750 assessment clauses, overlap notes. Mixed software and cybersecurity material and existing roster flagged. | Roster plus 2,750 **numeric** progression rows verified through seven shared tables. |
| Rules/Characters/F09B-General-Skill-Examples.md → Rules and Mechanics/Skills.md | All 30 proposed skill example rows and six worked checks. Existing weapons and computing entries flagged. | Existing F09 framework remains. |
| World/Equipment-and-Commerce/RETAILER-REGISTRY.json and MARKETPLACE-TOOLS-EXPANSION.md → Rules and Mechanics/Inventory Rules.md | Sixteen retailer planning targets and proposed department and tool guidance. Weapon-related material flagged. | Retailer identities, earlier specialty supplement and Compendium extracts are separate. Targets confer no stock. |
| Resources/Reference/MANUAL-CHARTS.md (blob `7cb647a723a0faf95ae22ec0530a87487a1443d7`) → Rules and Mechanics/Advancement and Training.md | MC-11 Section 5 origin-era qualification, particularly the documented Signal Lost training condition. Mixed technical, software and medical content in the destination triggered rejection. | Confirmed destination unchanged from `43a89b7`. Prior chart and transition batches stand. Do not infer absence of every underlying rule. |

#### Partial transfers and item-level exclusions

| Subject | Outstanding scope |
|---|---|
| Occupations | Six field groups have held entries across alternative skills, advantages, specialist training, experience, credentials and authority. 1,940 field groups recovered across 351 profiles. No added section for O-234. 65 adaptation scenarios withheld, 287 transferred. 347 of 1,370 linked practice records withheld. Mixed fields include incidental benign content. |
| Core and Signal Lost | 215 of 2,274 Core products and 215 of 2,360 listings excluded. Signal Lost shares that excluded set. No separate count for the same identities. |
| Dead Zone | 181 legacy product IDs and 549 supplier links withheld. 450 records and 2,417 links retained. DZ-LOCAL-030, 112 and 147 are aliases without separate prices. No inferred stock. |
| Equipment and crafting | 120 supporting archetypes transferred, EQ-146 handled separately. Fifteen other mixed EQ entries listed below by reference. Weapon-specific records excluded. Ten conditional container records leave 45 references unresolved. Construction field parity, tooling candidates, calibration, D8 approvals and output coverage remain open. |
| Rules and exercises | F12 and F12A equipment and operational passages, firearm statistics and related reference tables excluded. F12B sections 2–3, attack and collision procedures and full judgment list omitted. F12C task examples omitted. F15A–C are partial abstract extracts. Sensitive physical security, technical intrusion and operational examples remain outside the transfer. A2.2 exercise omitted. MC-08 table 1 excludes Close Combat, Firearms, Archery and Computing. No GM-02 transfer established by the recorded desk-aid batches. |

**Detailed exceptions by ID.** The following earlier entries in this register are part of this report. They record the precise field, linked competency and product lists without introducing a second inventory.

- Recover occupation variation, qualification and advantage fields — 2026-12-12
- Recover occupation-specific adaptation examples — 2026-12-12
- Recover occupation training examples and resource cross-references — 2026-12-12
- Recover shared Core product and retailer references — 2026-12-12
- Recover legacy supplier eligibility and quote references — 2026-12-12
- Recover 120 supporting equipment archetypes — 2026-12-12

#### Conflicts and unresolved decisions

- **Character creation.** Historical sheet fields conflict with N-011 retirement of Condition Rating. Preserve the ruling and the sheet discrepancy. Verify age-trade recording and proposed age 50+ exceptions. O-201–O-228 and O-335 have differing ordinary kits. O-080 lacks an EQ-146 price. Competing veterinary kits retain 96 oz / 13 h / 8.12 BVU and 60 oz / 9 h / 5.62 BVU, with different components and access.
- **Progression and optional rules.** CCDD-19 threshold text persists beside retirement of global eligibility gates. MC-08 transition headings and origin-era totals need comparison. Table 5 legacy hour bases differ from MC-03 for complexities 6–7. Table 9 is retired. Check R01–R06 precedence, preset wording, F27 mixed package controls and F28 dependencies. Five export-only rows and two software selections excluded. Resolve concept approval does not approve numerical or team procedures.
- **Food and travel.** RF-103 ration and water mass, RF-104 animal water realism, RF-105 tick versus whole-day language. The seven animal water values already match. C2 lists 1.6 lb alongside 756 g. C5 filename/status and overlapping category counts remain open. DR-04 dried food, shellfish, non-food costs, price factors, earning and employment assumptions need review. Source evidence was retained without independent external validation.
- **Markets.** Historical 145 versus 146 equipment counts, load units, wallet and Means language, F18/F18B financing and release status differ. F17C production dates, defaults and two resource bases remain unestablished. R9 includes 16 assets without approved profiles. Three Core source revisions differ in the Dead Zone legacy batch. Pricing GM flags disagree with equipment on 12 entries and channels on 111. Preserve 40 barter holds and distinguish RF-106 class rulings from overall proposal status.
- **History and setting.** Keep regional examples distinct from global allocations. Settlement boundaries, contact and faction name collisions, ownership, corporate family continuity, proposed 05B details, GE03 overlap, HW-17/18 and historical variants remain open. Four incident-level approvals and 20 public dossiers do not establish complete passage parity. Earlier possible omissions concern tsunami warning dates, Katrina supply accountability and connected infrastructure. Cindrix, website timeline and embedded variants remain comparison issues. IM01–IM08 are recorded directly above as historical questions only.
- **Adventure and publication.** Zero Day versus Dead Air naming and era, four suggested roles versus later roster, H-4 blank and GM amount, Quick Start approved six versus pending program label, missing GM fill-ins and QS-Q1 remain open. Preserve the original twelve-title plan and later supplement decision separately. Placement of The Late Return and front matter, manuscript links, historical credits, rights and name clearance remain open.

#### Missing sources, production gaps and deferred review

- The inventory has Player Handbook chapter sources for 1, 2 and 12. No standalone chapters 3–11 appear there. Outlines and layout plans do not fill manuscript gaps. Divergent Futures has a brief, no completed four-campaign manuscript. The Equipment Compendium remains a draft. The character sheet mockup and GM-18 historical eight-of-ten report are reported missing. Older three-page and Quick Start print assets, derivative pregen sheets and physical validation remain outstanding.
- Software, implementation, generated builds, tests, UI, unrelated repositories, private information, production logistics and license administration stay out. Retired R6–R10 overlays and legacy product drafts are provenance only. Do not confuse historical R9 reference recovery with active approval. Repeated material and already matched tables were not transferred again.
- Archived and mixed development notes, embedded variants, older comparisons and incidental matches lack full semantic clearance. The historical 8C deduplication checkpoint covered positions 1–90 without a global union. No renewed branch survey or editorial reconciliation was performed. Missing coverage is not proof of missing originals.
- Step 2 audience review, cross-references, source precedence, unresolved table values, printable sheets, accessibility, human comprehension, balance, Advanced drill scheduling and independent end-to-end paper play remain open. Earlier GM visibility holds were lifted for authorized fictional material including H05.06B/C. Keep the GM boundaries, provisional GM classifications and player handouts separate. No test results, release, SRD license or authority cutover inferred.

**Disposition.** No additional unblocked standalone transfer was established from the remaining recorded items in this pass. No new gameplay batch is counted. This report does not certify exhaustive recovery or paper-play readiness.


### Independent paper-play audit register — 2026-12-12

**Scope and limits.** Independent desk audit of the migrated paper procedures at [703adec](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/tree/703adec05330351f0fb4f75ee48a7436b88ac6a1). Phase 1 and the remaining subsystem checks are recorded together. Baseline for omission checks is `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`. Line references below use the frozen tabletop revision. Follow the preceding consolidated exceptions entry for exact withheld IDs, source status and exclusions. This is a governance record only. No ruling, content correction, human session, release certification or change of source authority.

**Disposition.** The rules support selected sessions. Full independent play remains uncertified. The highest-impact failures concern expansion setup, training assessment, incomplete scenario dependencies and detailed construction. Scope is the 43 documents indexed below and targeted source comparisons. Tests are representative paths and stated table checks, not exhaustive validation of every combination or physical print layout.

**Reading the findings.** M = material exists in source but is absent, withheld or partial in the migration. R = outdated reference or conflicting instructions. G = procedure or decision missing in the governing material itself. F = fixture, example or scheduling defect. V = validation, balance or publication question. D = deliberate GM discretion, optional detail or proposal. A missing lookup in the reviewed files is a candidate omission until located or ruled out elsewhere. High blocks a named path or changes a mechanical result. Medium creates ambiguity, incomplete coverage or extra adjudication. Low affects navigation or planning. All items remain observations. Historical issues with later decisions are flagged separately.

#### Phase 1 findings retained and cross-checked

| ID | Class and impact | Evidence and consequence |
|---|---|---|
| PP-001 | F/R · High | Human Playtest 126,151 and Pregenerated Characters 441–488 assign 10 personal competency points to all seven B/C characters. Character Creation 354 and Player Handbook 623 give 15 for Signal Lost and 20 for Dead Zone at creation. Shortfall 3×5 + 4×10 = 55. No reduced-budget exception identified. This comparison is for new characters, not transitions. |
| PP-002 | F · High | Same records versus Character Creation 352 and Player Handbook 583–591. The three B profiles allocate 80 of 100 occupational points and four C profiles 60 of 100. Secondary allocations absent, 220 points in aggregate. Each separate personal general pool totals 100. Underlying creation rule is present. |
| PP-003 | R · High | Human Playtest 12,170,271,316 still stops water calculations under RF-103. Inventory Rules 109,279–296 supplies 33.6 oz per quart, so 120 quarts = 4,032 oz plus 1,248 oz empty = 330 lb. No universal food-energy-to-mass conversion is intentional. |
| PP-004 | R · High | Human Playtest 143,172,317 retains four units for a horse and treats RF-104 as open. Travel and Environment 94–110 gives 36 quarts daily. This changes planning by 32 quarts per horse-day. |
| PP-005 | R · High | O-218 ordinary lists differ by EQ-118 (Character Creation 827,993). Line 1547 also labels it GM access only. Line 1253 reports 263 oz versus C-4 at 270 oz (Pregenerated Characters 488). Different mass bases may explain some variation. Neither a new total nor a grant is inferred. The register names 29 differing kits. |
| PP-006 | M · High | 550 roster IDs versus 310 distinct matches in Advancement and Training 313–629 leaves 240 without a matching resource row in that appendix, including G-003. This is narrower than the 550 missing full assessment records. All 2,750 numeric rows are represented by shared tables. Eligibility, evidence and final GM approval cannot be independently checked for every case. |
| PP-007 | R · High | Advancement and Training 311–313 labels the CDR wording historical but then calls thresholds mandatory. The later revision retires global eligibility gates while retaining capacity effects. A reader using the appendix alone could wrongly block training. |
| PP-008 | M · High | Human Playtest 104–105,303 omits A2.2 but counts it in coverage. A2.3 also cites GM-02, whose transfer is unconfirmed. Injuries and Recovery 15,21 still supplies the governing procedure. The complete scripted sequence cannot be reproduced. |
| PP-009 | G/R · High for Advanced load | Inventory Rules 45–58,73–83 and pinned F17A §2 leave 50–51% and 75–76% fractional interiors unassigned. At 1,000 oz capacity, 505 or 755 oz fits no literal band. Rounding capacity to ounces does not round the ratio. Human Playtest 169 also omits the Athletics multiplier from the general formula. Its C-1 example has Athletics 32 so the example alone does not expose that omission. |
| PP-010 | F · Medium | Human Playtest 120,128 explicitly calls out one restricted item. Signal Lost Inventory 274,785 marks both SKU-0155 and SKU-EQ-077 R. Normal supply is separate from access. The governing reference is available. |
| PP-011 | F · Medium | Human Playtest 151–153,167 permits three players and an optional fourth traveler, budgets for four, calls four days a round trip and then asks for a return trip. Party-days and closing stock are ambiguous. |
| PP-012 | F · Low | Human Playtest 79–111,116–134,139–175. Against about 180 minutes per session, A1 sums to 190 with the parallel task, A2 has 130 specified plus the omission, B1 200, C1 210, C2 185. Estimates only, no observed session lengths. |

#### Additional findings by subsystem

| ID | Class and impact | Evidence and consequence |
|---|---|---|
| PP-013 | D/V · High for detailed crafting | Crafting 683 onward records 45 unresolved package references. For example the two seed packets at 687–688 cannot support a numerical seed conversion. Missing package quantity is a data dependency, not a failed skill check. Details intentionally outside approved conversions remain outside play. |
| PP-014 | D · Medium | Crafting 2760–2798,5665–5674. All 33 explicit definition IDs resolve to rows. CO-BP-045 names two outputs but its definition explicitly blocks inventory use. Recipe completion alone cannot establish a transferable catalogue item. Proposed projects and D8 approval remain distinct. |
| PP-015 | G · High | Construction 103–111 and original F22D line 61. Pricing a crew with no qualifying lead is possible. Permission to use that crew is expressly undefined in the valuation example. A cost calculation cannot establish eligibility. Explicit supervising-lead requirements at scales 9–10 remain relevant. |
| PP-016 | G · High for detailed takeoffs | Construction 234–243. Lining quantities per foot, pipe quantities, sanitation tank requirements, wire lengths and fence components lack complete approved takeoffs. Some referenced materials are proposed. This affects detailed procurement, not the simple scale check. |
| PP-017 | R/V · Medium | Construction 69–84,106,327. Three displayed minimum durations round below exact labor requirements. Hut 225 hours at four workers takes 7.03125 eight-hour days versus 7.0 displayed. Family house and workshop each take 31.25 days versus 31.2. The shortfalls are 1 and 3.2 labor hours respectively if displayed days are used as exact ledger quantities. Human Playtest 156 repeats 7.0. |
| PP-018 | V/R · Medium | Property and Facilities 130–135. RF-29 changes backlog to immediate deterioration below 50%. This is a balance cliff with defined behavior. Earlier restoration and unusable-property gaps RF-30/31 have later decisions. |
| PP-019 | R/V · Medium | Property and Facilities 352–388. The earlier list of blockers predates D3 and the warehouse amendment. RF-49/53/54 have later dispositions. RF-50 uses 32 storage units after reserving the bay, with the hut exception retained. RF-51/52 utility output calibration and RF-55 competency mapping remain review items. |
| PP-020 | R/V · Medium | Property and Facilities 503–548 and Construction 109–113. RF-56–61 cover the limited cap, materials basis, depreciation and upkeep overlap, affordability and low-tier wage inversion. RF-63/66/68 remain review issues. RF-62/64 have later decisions. Lines 526 and 548 differ on whether RF-65/67 are closed. Do not infer rent affordability from theoretical output. |
| PP-021 | G/D · High for indivisible transactions | Agriculture 167,215,229–239. RF-88 lacks rounding for indivisible food and tenant shares. RF-89 needs actual seller stock. RF-92 prevents double occupancy but does not rank competing claimants. The last two need campaign facts or adjudication. A theoretical yield cannot prove availability. |
| PP-022 | R/G · Medium | Agriculture 226–250,269–278,306–330. Later rulings cover RF-86/87/90/93. D-94A removes late credit and limits supported area by required windows. RF-94 remains open, especially the unknown split of tending across two quarters and within-window deadlines. An equal split is not approved. The 0.48 residual reconciles annual time but is not field labor. |
| PP-023 | R · Medium | Both Agriculture 7 and Disease 7 use F20A in the pinned originals and destination. Optional Rules 308–310 uses that identifier for illness while cultivation references use it for production. A bare F20A citation cannot uniquely locate a table. |
| PP-024 | D/V · Medium | Disease 9,31–35,68–75. Twelve profiles are retained but detailed parameters and community clocks remain proposed. A crisis at six marks has no universal numeric service reduction. Settlement circumstances and GM adjudication determine consequences. No invented mandatory penalty or simultaneous-clock tie rule was assumed. |
| PP-025 | R · Medium | Factions and Followers 14–26 and Optional Rules 401,670 allow a positive project target. Game Master Rules 186 and DESIGN-NOTES §8.4 list 4/6/8/12. Five steps has no direct listed standing tier. Twelve is regional in the project list and major for the standing effect. Those two labels serve different purposes. F16 allows evidenced GM judgment. |
| PP-026 | M candidate · High for regional simulation | World Simulation 31, Optional Rules 406 and Game Master Rules 109 reproduce thresholds. The complete printed roster and scale key were not located together in the reviewed files. Original Development/DESIGN-NOTES.md line 199 lists twelve dimensions. The four named essentials alone cannot test eight of twelve. This is a reference dependency, not missing transition arithmetic. |
| PP-027 | R/D · Medium | Optional Rules 125,130,383–385,478–487. Helper limits and pay, detailed Resolve and granular illness settings are not standard entitlements. Desk examples can look executable alone. Forgiving does not activate Resolve. F25 is opt-in and ordinary grounded play requires no anomaly. |
| PP-028 | M/V · High for publication | Character Sheets 7,15,19,44 retains the old field list and explicit N-011 retirement. Physical forms, earlier mockup, Quick Start fill-ins, GM-18 historical report and Player Handbook chapter sequence remain incomplete or unverified. Standalone chapters 3–11 were absent from the recorded inventory. These publication gaps do not establish absence of the owning rules. |
| PP-029 | M/R · High for full coverage | Earlier consolidated exceptions remain in force, including F09B, MC-11, occupation field and practice omissions, partial F12/F15 extracts, withheld product and supplier IDs, retailer planning, EQ-146 variants, 12 and 111 pricing visibility mismatches and earlier authority conflicts. No blocked operation retried. No excluded record credited as migrated. |

#### Procedure checks and reproducible results

| Path | Observed result at the audited revision |
|---|---|
| Resolution, attributes and time | Resolution 28–50,70. Enumerating 10,000 ordered D100 pairs for each of the six printed target pairs reproduced all 24 percentages. Solo Adventures 20–27 matches the degree boundaries at 55 and 50. B-1 attributes sum to 350. In Time and Actions 18,50 and Campaign Management 194, two people each working the same six hours advance the shared clock six hours, with twelve labor hours. A due event interrupts progression. |
| Crafting | Crafting 14–18,34–43. A qualified routine project can take Standard. For a rolled level-3 project at target 60, rolls 1–6 give Exceptional, 7–39 Superior, 40–51 Standard, 52–60 Basic and 61–100 fail. Critical status remains separate. Missing inputs prevent starting. A definition link alone does not establish approval. |
| Construction and property | All 14 typical areas × 2 × facility factor reproduce the listed labor hours in Construction 71–84. At 250 worker-days the 15/35/50 mix gives 1,525 BVU and 30/30/40 gives 1,800. Property and Facilities 34,44–51,388. Capacity 10/6/4 delivers at most four. With normal demand 20, capacity 25 and the stated costs, the five D20 bands give −500, 250, 1,000, 1,750 and 1,750 dollars. The weighted uncapped demand multiplier is 1.00. The corrected warehouse check gives (3,000 − 1,000)/62.5 = 32. |
| Agriculture, livestock and survival | Agriculture 61,120,169,272,307–330. (800 − 409) × 0.90 = 351.9 rations carried forward. 266 × 0.60 = 159.6 productive days. Four quarters of 39.78 plus 0.48 match that budget. Half of each required window supports half the area without a second yield penalty. A hen at 0.3 quart/day requires 109.5 annually. Survival 46–58,766 already uses the Standard whole-day lookup despite historical tick wording in the playtest. Four fully supplied days remove one counted day. |
| Illness, stress and injury | Disease 31–35,47,55–75 contains D-01 through D-12. In the proposed interval procedure an odd five-interval case needs three recovery progress. Profiles and granular approval differ. Psychology 12–20 at resilience 50 gives bands 25/50/75. Eligible eight-hour sleep removes 20 stress once, not eight hourly reductions plus sleep. Injuries and Recovery 15,56,181–182 distinguishes stability, stamina and eligible recovery at index 59 versus 60. Combat 204 applies feasibility before the Standard penalty cap. The −60 example is infeasible while −40 reaches the cap. No excluded material was reconstructed. |
| Economy, inventory and trade | Economics and Trade 50–52,225–243. Core 3,800 − 2,600 − 300 = 900 planned remainder, separate from actual balances. Signal Lost 649 cents × 1.50 rounds to 974 cents for one purchase. The three B1.4 IDs resolve in Core and Signal Lost. All eight C2.3 shared IDs occur in Core and Dead Zone. Existence does not establish stock, price approval or mass equivalence. C1 uses BVU without a dollar conversion. |
| Investigation, social interaction, NPCs and followers | Investigation 12,93 requires two independent routes. Zero Day 75–77 supplies three candidate routes for each of three conclusions. Independence still depends on actual access. NPCs 10 gives lead/support 30/15, 50/35, 70/55. Social Interaction 26 and Factions and Followers 14–20 agree on event scope and bounds. A significant positive event at +9 clamps to +10. Attitude does not compel an outcome. Proposed helper procedures remain gated. |
| World state, optional rules and transitions | World Simulation 12–16,31,43–52. Each of three tables has all 20 result positions. Two essential indicators at 2 for six days fall short, seven qualifies for consideration. Eight at 2 for 365 days still require no expected outside restoration. No automatic transition. A simultaneous claim on the same asset goes to GM adjudication, with one history entry per actual effect. Game Master Rules 109 preserves balances, stock, conditions and training without new creation grants. Optional Rules 478–487 keeps tone and lethality independent of presets. |
| Campaign, adventure and audience | Campaign Management 191–196 carries commitments, scoped standing, elapsed time, conditions, resources and training through session close and restart. Solo Adventures 54–84 reaches the decision via either order of sections 3 and 4. Zero Day 1–109 and 114–232 are GM sections with player pages beginning at 237. All 43 checked documents have equal counts of opening and closing GM markers. That count cannot certify passage-level disclosure or safe print separation. |
| Remaining limitations | Hazard and animal calibration, homebrew compatibility in real campaigns, historical continuity, hidden information review, physical sheets, actual workload, balance and comprehension remain untested by humans. Prior IM01–08, history, production, rights and cross-source issues remain tracked above. An unsupplied campaign fact is not automatically a design defect. |

#### Frozen evidence index

[Human Playtest](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Game%20Master/Human%20Playtest.md) · [Pregenerated Characters](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Characters/Pregenerated%20Characters.md) · [Player Handbook](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Publications/Player%20Handbook.md) · [Resolution](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Resolution.md) · [Character Creation](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Character%20Creation.md) · [Survival](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Survival.md) · [Advancement and Training](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Advancement%20and%20Training.md) · [Competencies](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Competencies.md) · [Economics and Trade](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Economics%20and%20Trade.md) · [Inventory Rules](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Inventory%20Rules.md) · [Travel and Environment](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Travel%20and%20Environment.md) · [Skills](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Skills.md) · [Time and Actions](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Time%20and%20Actions.md) · [Injuries and Recovery](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Injuries%20and%20Recovery.md) · [Psychology](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Psychology.md) · [Character Sheets](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Characters/Character%20Sheets.md) · [Core Inventory](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Inventory/Core%20Inventory.md) · [Signal Lost Inventory](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Inventory/Signal%20Lost%20Inventory.md) · [Dead Zone Inventory](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Inventory/Dead%20Zone%20Inventory.md) · [Occupations](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Occupations.md) · [Investigation](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Investigation.md) · [Social Interaction](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Social%20Interaction.md) · [Crafting](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Crafting.md) · [Construction](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Construction.md) · [Property and Facilities](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Property%20and%20Facilities.md) · [Agriculture](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Agriculture.md) · [Disease](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Disease.md) · [Factions and Followers](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Factions%20and%20Followers.md) · [World Simulation](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/World%20Simulation.md) · [Optional Rules](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Optional%20Rules.md) · [Combat](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Combat.md) · [Game Foundations](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Game%20Foundations.md) · [Campaign Management](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Game%20Master/Campaign%20Management.md) · [Game Master Rules](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Game%20Master/Game%20Master%20Rules.md) · [NPCs](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Game%20Master/NPCs.md) · [Zero Day](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Adventures/Zero%20Day.md) · [Solo Adventures](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Adventures/Solo%20Adventures.md) · [Hazards and Animals](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Worldbuilding/Hazards%20and%20Animals.md) · [Core History](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/History/Core%20History.md) · [Signal Lost History](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/History/Signal%20Lost%20History.md) · [Dead Zone History](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/History/Dead%20Zone%20History.md) · [Game Master Handbook](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Publications/Game%20Master%20Handbook.md) · [Attributes](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/blob/703adec05330351f0fb4f75ee48a7436b88ac6a1/Rules%20and%20Mechanics/Attributes.md)

Original comparisons include `Development/DESIGN-NOTES.md`, `Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md`, `Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md`, `Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md`, `Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md`, `Rules/Foundation/F02-SETTING-STRUCTURE.md`, `Rules/World-Systems/F20A-Agricultural-Production-Procedure.md`, `Rules/World-Systems/F22A-Property-and-Headquarters.md`, `Rules/World-Systems/F22F-Facility-Service-Capacity.md`, `Rules/World-Systems/F23-Factions-and-Organizations.md`. The original remains authoritative. This entry closes the document-based audit pass only. All discrepancies are left for owner review.


### Dependency-ordered tabletop remediation plan — 2026-12-12

Baseline [ae1cb3b](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/ae1cb3ba5e77aca2670977c654e493374b8c68a8). The preceding audit is the issue list. Preserve approved mechanics, statuses, audience boundaries, original sources and exclusions. Recover eligible text before considering design work. Hold any unsupported change for a specific owner ruling. Work in order, verify and commit each completed phase, and record evidence here. Planning does not authorize new rules or authority transfer.

#### Authority check before Phase 1

Pinned original `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Rules/Characters/F07.1-Character-Creation-Sequence.md` · `b031223881d2c4802ebe98b45549faaa6eb3318f`
- `Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md` · `468897e7ffd2a70290182a239b0a86c11eff5619`

F07.1 §7.1.5 (approved 2026-12-01) and F07.2 agree for all three eras. **350 is the final total. The additional pool is 140.** STR, CON, DEX, INT, PER, WIL and PRE start at 30 each. Seven times 30 gives 210. Reclaiming up to 15 per attribute adds the same amount to the spendable pool at 1:1. The example 20/25/50/80/70/60/45 reclaims 15, leaving 195 plus 155 to allocate = 350. Creation bounds 15–80. The age trade stays inside that total. Occupational and personal skill pools are each 100. Personal competency budgets are 10/15/20 for new Core/Signal Lost/Dead Zone characters. No new creation grant on transition.

#### Ordered work and acceptance criteria

P0 blocks fundamental consistency, P1 blocks a major path, P2 requires interpretation, P3 needs validation.

| Phase | Priority and issues | Work and exit check |
|---|---|---|
| 1. Authority | P0 · PP-007, PP-023, PP-027 | Distinguish retired CDR gates from slot thresholds. Disambiguate both F20A subjects without renumbering. Check approval and activation of helpers, Resolve, illness and anomalies. Historical examples cannot activate a proposal. |
| 2. Creation and advancement | P0 · PP-006, PP-001, PP-002 | Classify assessment and resource coverage across 550 competencies, retaining all 2,750 numeric rows. Track 347 held practice links and 65 adaptation scenarios. Verify all seven B/C budgets and primary plus secondary allocations. No invented backgrounds or certifications. |
| 3. Inventory and trade | P0–P1 · PP-029, PP-005, PP-009, PP-010 | Maintain exclusions throughout. Compare 29 kits, O-218 masses, both EQ-146 records, O-080 pricing, disclosure flags and revision conflicts. Check custody, shared identities, access versus supply and every fractional encumbrance boundary. |
| 4. Survival and agriculture | P1 · PP-003, PP-004, PP-021, PP-022, PP-024 | Check 2.1 lb/quart, seven animal values, no universal food mass, Standard whole days, one 159.6-day productive budget and approved windows. Track RF-88/89/92/94. Trace disease, settlement and recovery handoffs without assuming granular approval. |
| 5. Crafting | P1 · PP-013, PP-014 | After 2–4 trace eligibility, 45 package references, reservations, tools, facilities, labor, time, workmanship, failure, rework and inventory posting. Account for 50 projects, 33 definitions and D8 holds. No automatic output. |
| 6. Construction and property | P1–P2 · PP-015, PP-016, PP-017, PP-018, PP-019, PP-020 | Test crew legality, quantities, exact hours versus displayed days, maintenance, utility limits, valuation and wages. Preserve 14 mappings, crew mix, 50% threshold, warehouse 32, restoration and unusable-property decisions. Track RF-29/32/51/52/55–61/63/65–68. Balance testing P3. |
| 7. Persistent world | P1 · PP-025, PP-026 | Trace project tiers, standing effects, the twelve indicators, scale, regional guidance and shared event clock. Check continuity without automatic transition, duplicated effects or new grants. IM01–08 remain deferred unless needed for a dependency. |
| 8. Integrated sessions | P2–P3 · PP-008, PP-011, PP-012 | Trace Core creation, introduction and continuity, Signal Lost markets, Dead Zone expedition and household, settlement development, persistent events and transition. Verify prerequisites, travelers, elapsed time, ledgers and scene duration. Mark blocked exercises untested. Separate arithmetic from observed human sessions. |
| 9. Publication | Deferred · PP-028 | Chapters 3–11, sheets, mockups, printable assets, layouts, art, organization, accessibility, licensing, release, Divergent Futures and Compendium production remain deferred. Software is outside all phases. |

#### Decision queue and tracking

Only escalate after exhausting the controlling sources. CD-01 secondary backgrounds, CD-02 competing kits, CD-03 fractional bands, CD-04 conversions, CD-05 output approval, CD-06 crew eligibility, CD-07 takeoffs, CD-08 duration rounding, CD-09 facility and value calibration, CD-10 indivisible transactions, CD-11 seasonal dependencies, CD-12 illness and community procedures, CD-13 clock classifications. These are candidates, not rulings.

Retain PP identifiers. Record Open, Existing ruling identified, Recovery pending, Creator decision required, Blocked, Corrected, Verified, Playtest pending or Deferred as applicable. Verify source authority, affected dependencies, exact committed content and applicable calculations before marking an issue verified. Gates A–E cover authority, mechanical coverage, dependency integrity, arithmetic and campaign continuity. Gate F requires independent human paper play. Gate G publication is deferred. Gate H requires separate owner authorization for cutover.


### Phase 1 authority and consistency checkpoint — 2026-12-12

Plan commit `f601c44b431d74730c681b018daa20805a688516` verified at its revision and on main. **Phase 1 remains open. Two findings verified, one blocked.** No new creator ruling requested. Only the existing approved interpretations were applied. No original files, exclusions, catalogue values, preset selections, publication files or authority changed.

| Finding | Disposition | Verification |
|---|---|---|
| PP-007 | Existing ruling identified · edit blocked | The approved training revision removes global CDR eligibility gates and retains extra slot thresholds. Advancement and Training lines 311–313 still carry conflicting historical language. Automatic approval review rejected a full public replacement of the mixed training file as outside the scope of the targeted wording change. Its content at this checkpoint matches ae1cb3b exactly. No retry or closure credited. This is a delivery blocker, not a missing mechanic. |
| PP-023 | Verified for reference disambiguation | Both original F20A IDs remain. Game Foundations indexes Agriculture and Disease separately, with different approval scopes and working subject links. Checked both targets and the mixed survival, recovery, GM and preset references. Subject-qualified shorthand remains within its own context. No renumbering. |
| PP-027 | Verified for approval and activation labels | Checked the summary against F28 detail rows and the owning texts. F23A procedures remain proposed for explicit Custom playtest only. F25 is independent opt-in. Resolve is approved in concept, with proposed numbers only by explicit Custom playtest agreement. Forgiving does not activate it. Twelve disease profiles are retained, while unapproved granular procedures and epidemic clocks stay proposed. No preset or example confers new approval. |

**Attribute check.** The Attributes reference matches F07.1 and F07.2 above. Seven starting scores of 30 plus 140 gives 350. The source example sums to 350 after 15 reclaimed and 155 allocated. No attribute correction was needed.

**Verified commits.** Full text read back at each revision and on main, then checked together at `c51e79444c1ee87d65c49d9e0ae1eb7e0d2ad6b4`.

- [Rules and Mechanics/Game Foundations.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/31993741515a8ca092fca96c0715218c2f2a80f4) · `31993741515a8ca092fca96c0715218c2f2a80f4`
- [Rules and Mechanics/Optional Rules.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/4042ddd0cee1c4622437d35589e0de34a608521d) · `4042ddd0cee1c4622437d35589e0de34a608521d`
- [Game Master/Human Playtest.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/91aae4a75e768f541cb46d59a255e077296ce7a8) · `91aae4a75e768f541cb46d59a255e077296ce7a8`
- [Game Master/Game Master Rules.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/2fe5e74f367a2f3dc7bf099e7f640d0d0a87558e) · `2fe5e74f367a2f3dc7bf099e7f640d0d0a87558e`
- [Rules and Mechanics/Survival.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/ffa45f5274fcb56ac9fe0a73edcb86b651dd4862) · `ffa45f5274fcb56ac9fe0a73edcb86b651dd4862`
- [Rules and Mechanics/Injuries and Recovery.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/c12c017589c860f758c87df408e6b58ac07873cd) · `c12c017589c860f758c87df408e6b58ac07873cd`
- [Rules and Mechanics/Psychology.md](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/c51e79444c1ee87d65c49d9e0ae1eb7e0d2ad6b4) · `c51e79444c1ee87d65c49d9e0ae1eb7e0d2ad6b4`

**Ruling sources.** Original `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`, in addition to the two creation sources recorded above.

- `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md` · `9012a918f545aad312e0f3d25c9a606163fab4af`
- `Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md` · `71b28ab65e88374c81bc7a7bdc3b0e0d2bf732df`
- `Rules/World-Systems/F20A-Agricultural-Production-Procedure.md` · `19074376d9702107058725535cad8eaf343232d1`
- `Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md` · `661f6d2ea989527dbe1d39fc569e21b862ea76d5`
- `Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md` · `1f2d0a3005ac846695ae0f203fe690e61187a529`
- `Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md` · `b4efa5a30c1160ac1cc3bcf963e58f29f9c27138`
- `Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md` · `003dcc29f172a74e84b2467554e01a27770fb675`
- `Rules/World-Systems/F25-Anomalies-and-Optional-Horror.md` · `7dbdbf24561cd8d25e7eec322ec1f073917cea46`

Gate A remains open on PP-007. The next phase and its potential owner decisions have not been started.


### Phase 2 character creation and competency coverage checkpoint — 2026-12-12

Owner authorized Phase 2 with PP-007 retained as a documented blocker. Starting checkpoint `7e4e70e`. Only the noncanonical playtest sheets, their two setup scenes and this register changed. Approved Core profiles and pre-existing exclusions remain intact. No new mechanics, authority transfer or publication changes.

#### PP-001 and PP-002 — verified for playtest setup

- [Pregenerated Characters](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/8cea8d3760850a910263fc165e1c239118cb3859) · `8cea8d3760850a910263fc165e1c239118cb3859`
- [Human Playtest](https://github.com/Stormchyld2/Blackbox-Protocol-Tabletop/commit/c8bb5bc7a0f477f2521bbfd5f5f59ac41fc13b18) · `c8bb5bc7a0f477f2521bbfd5f5f59ac41fc13b18`

Both files matched the submitted text at their commits and on main. Rechecked both together at the second commit. Material before file 08 is unchanged. Only B1.2 and C1.1 changed in the facilitator package.

| Sheet | Attributes | Primary | Secondary points to assign | Occupational budget | Personal general allocated | Personal competency budget | Printed skills recomputed |
|---|---:|---:|---:|---:|---:|---:|---:|
| B-1 | 350 | 80 | 1 × 20 | 100 | 100 | 15 | 11 |
| B-2 | 350 | 80 | 1 × 20 | 100 | 100 | 15 | 8 |
| B-3 | 350 | 80 | 1 × 20 | 100 | 100 | 15 | 10 |
| C-1 | 350 | 60 | 2 × 20 | 100 | 100 | 20 | 12 |
| C-2 | 350 | 60 | 2 × 20 | 100 | 100 | 20 | 8 |
| C-3 | 350 | 60 | 2 × 20 | 100 | 100 | 20 | 11 |
| C-4 | 350 | 60 | 2 × 20 | 100 | 100 | 20 | 12 |

All 72 printed pre-secondary skill values matched the governing attribute base plus the primary and personal general allocations. All eleven secondary slots are explicit (220 points). The corrected personal competency budgets restore 55 available points across seven characters. They are not automatic awards. At the table, document actual backgrounds, distribute each 10/5/5 across three distinct relevant skills, enforce the occupational +30 and underlying 85 caps and update affected values. No unrecorded career histories or fixed skill choices were invented. CD-01 requires no new mechanical decision for these player-completed sheets. Final player choices, access and prerequisites still require table validation. No transition grants or kit changes. PP-005 remains separate.

#### PP-006 — coverage verified, assessment transfer blocked

All 550 unique roster IDs match the pinned original. All 2,750 numeric progression rows match their shared complexity tables. The source has 550 resource and revised evidence records. The prior full-file assessment transfer remains blocked. No retry, substitution or credit for those 550 detailed assessments. The separate training appendix has 310 title-matched scope and resource summaries, not full individual assessment rubrics. Every one of the 1,023 retained practice links points to a summary. The 347 distinct withheld occupation/competency pairs have zero overlap with the retained pairs. The earlier 65 held adaptation scenarios remain excluded.

**Lookup by competency ID.** Combine the prefix with a hyphen and the three-digit suffix. Listed IDs lack a resource summary in the training appendix. All other roster IDs in that prefix have a summary only. The last column is a coverage classification, not an eligibility rule.

| Prefix | Roster | Summary present | Summary absent | Absent suffixes |
|---|---:|---:|---:|---|
| G | 200 | 154 | 46 | 003, 007, 017, 018, 022, 027, 029, 033, 037, 038, 044, 045, 046, 052, 060, 064, 066, 068, 069, 075, 083, 096, 100, 106, 112, 114, 118, 125, 126, 136, 162, 163, 167, 168, 171, 172, 173, 175, 176, 177, 179, 180, 192, 193, 195, 197 |
| P | 150 | 61 | 89 | 001, 004, 006, 007, 009, 011, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030, 031, 032, 033, 034, 035, 036, 037, 038, 039, 040, 042, 044, 045, 046, 048, 049, 050, 053, 056, 058, 065, 066, 067, 069, 070, 072, 074, 077, 078, 085, 097, 100, 102, 104, 105, 106, 107, 108, 109, 110, 112, 115, 116, 117, 118, 119, 122, 123, 124, 125, 127, 128, 129, 130, 131, 132, 137, 140, 142, 143, 144, 146, 147, 148, 150 |
| SL-G | 35 | 21 | 14 | 001, 003, 005, 010, 013, 014, 019, 022, 024, 025, 029, 032, 033, 035 |
| SL-P | 15 | 4 | 11 | 001, 002, 003, 005, 006, 007, 009, 011, 012, 013, 015 |
| DZ-G | 120 | 62 | 58 | 003, 006, 007, 010, 011, 013, 016, 018, 019, 022, 024, 026, 027, 028, 029, 030, 031, 033, 038, 039, 042, 043, 045, 046, 048, 050, 053, 054, 058, 060, 061, 063, 073, 077, 078, 082, 083, 084, 091, 092, 093, 094, 095, 096, 097, 098, 099, 100, 101, 103, 104, 110, 111, 113, 115, 116, 117, 118 |
| DZ-P | 30 | 8 | 22 | 002, 003, 004, 005, 007, 008, 009, 010, 012, 015, 017, 018, 019, 020, 021, 022, 023, 025, 026, 027, 029, 030 |
| Total | 550 | 310 | 240 | |

Advancement and Training, Competencies and Occupations matched the starting checkpoint exactly. The source evidence exists, so no new mechanical ruling is requested for the blocked records. PP-006 remains open for full assessment coverage and PP-007 remains blocked. No claim of human playtest or complete competency certification.

**Authority checked** · `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`

- `Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md` · `468897e7ffd2a70290182a239b0a86c11eff5619`
- `Mechanics/Characters/F08-Occupational-Framework.md` · `807037ce31959ee77e3e4ca3ac51ba42e0d2e5c7`
- `Development/DESIGN-NOTES.md` · `e6530996cc1ce96d8a65fa3802650baa477e73e5`
- `Mechanics/Characters/SKILL-NOTES.md` · `ae0330117c089369f6b0dc60b603da24bf483277`


### Phase 2 supplemental verification — 2026-12-11

- Character Sheets specification corrected at `4ea0309b9ee6c99004714005184ded254df0f23e`; exact main readback verified. N-011 retirement and three approved tracking labels reconciled. Printable PDF and physical usability remain unverified.
- PP-006 exclusion ledger checked: 347 unique occupation/competency pairs across 178 occupations; 65 unique adaptation scenario IDs. Existing exclusions remain in force. Recorded rationale is mixed-content safety or scope screening; individual decisions are not established. No excluded content transferred or credited. Detailed assessment coverage remains open.
- Pinned original F10 (`0bfa678c9699749e324423d05df35201b1f4e2d5`) and F10C (`22af084aed7c3392a5956afa38ef235763a7806c`) checked against the reviewed character creation and sheet provisions: no second creation budget on transition; earned progress retained; current-era capacity applies; no global CDR eligibility gate; CDR awards and extra slots retained. No new ruling or numerical change. Physical form verification and exhaustive dependency review remain outstanding.
- Phase 2 remains partially open. No authority transfer or human-playtest certification.


### Phase 2 — Work Package 1 governing competency framework verification

Reviewed the owning Competencies, Advancement and Training, Character Creation and occupational framework references against the pinned approved training revision, F10/F10C and CCDD-12 authority. All 35 shared numerical progression rows were checked against the approved formulas for effective hours, cumulative active days, personal competency point costs, incremental CDR, cumulative CDR and proficiency bonuses: 210 comparisons, zero discrepancies. The six additional-slot thresholds and era base/maximum capacities are present in MC-05 and MC-08 source table 6; no duplicate table is required. Existing grant arithmetic, maximum-level duplicate handling, training credit, pause/failure retention and era continuity provisions were reviewed. C5/C6 cumulative-hour inversion is an existing approved value and remains a balance observation only. No rules or numerical values changed.

General numerical framework verified for the reviewed provisions. Individual occupational grant validation, competency-specific assessment coverage, excluded practice/adaptation material, physical paper sheet and independent human validation remain outstanding. PP-006 remains open; no excluded transfer retried or credited. No canonical authority transfer.


### Phase 2 — Printable character assets recovered

Owner authorized copying existing printable PDFs into the paper-only repository. Source: `Stormchyld2/Blackbox-Protocol@c7802a998b21f92d883dadb69f96e56fb7d1db89`, `Resources/Character-Sheets/` and `Quick-Start/`. Commit `64e59229e4e43a6a45a95cc7b3f009aa34a05719` recovered the five-page blank sheet, table trackers and legacy three-page sheet; commit `6400374dcb56e0ddcf31086c4dfa214c3c8047b4` recovered six original five-page pregen sheets. All nine destination PDF blobs and byte sizes independently matched the pinned source directory listings on main. `Characters/Character Sheets.md` links the recovered assets at `fb6e00ea42fd54635e7db28d2b8966ce3b6ef71b`. No source changed, no generator or software transferred. Legacy three-page sheet isolated under `Characters/Printable/legacy/`.

Recovery is complete for these nine assets, not mechanical or physical-print certification. PDFs remain unchanged provisional sources. Blank source layout inspection confirms the retired Condition Rating label is absent but the three newly specified tracking labels still require printable reconciliation. Actual PDF rendering and field verification, pregen mechanical reconciliation and human paper validation are outstanding. PP-006 and previously documented exclusions unchanged; no authority transfer.

### Phase 3 — Inventory, equipment and commerce checkpoint — 2026-12-12

Verified on main through `bdac3e6d48975afab43d1735c2efc9fe99118645`. Retains the Phase 2 supplements through `608a4eb`. Source baseline remains Stormchyld2/Blackbox-Protocol at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. No original changed, publication certification or authority transfer.

- **PP-005 verified for retained kits.** Character Creation `e02362c` and Pregenerated Characters `4d70d91`. Compared STARTING-INVENTORIES JSON and Markdown against the approved shared-access correction. Of 352 sets, 323 agreed directly. All 31 differences across 29 sets were GM access candidates (28 EQ-118, two EQ-124, one EQ-125). No personal grants missing. Access alone grants neither stock nor carried mass. Both tiers for those 29 and O-080 yielded 60 matching mass and price-range checks against EQUIPMENT-CATALOGUE and DR-17. The approved EQ-146 bundle totals 60 oz and 9 hours, with 5.625 BVU recorded as 5.62. USD remains unset and excluded from sums. Keep the 96 oz proposal historical. O-080 totals 258/292 oz. All seven B/C kit lists and maximum planning masses checked. O-218 moves from 263 to 270 oz with the two heavier variants (+1 and +6 oz).
- **PP-009 verified.** Human Playtest `97a8c5a` includes Athletics before final ounce rounding. STR 60 with +5% gives 1,111 oz versus 1,058 base (B-1, C-3, C-4). Owner decided CD-03 on 2026-12-12. Inventory Rules `f1cabd0` and Human Playtest `bdac3e6` use exact L/C′. Only exceeding 50%, 75% or 100% moves up. All 9,693 whole-ounce loads from zero through twice each capacity (705, 970, 1,000, 1,058, 1,111 oz) matched integer comparisons with exactly one band. At 1,000 oz, 505 is Encumbered and 755 Heavily Encumbered. Standard and travel effects unchanged.
- **PP-010 verified.** Human Playtest B1.4 `97a8c5a` checks both Signal Lost R permissions separately, subject to surviving service and stock. Under F18C, Food 2,500 cents × 1.5 gives 3,750, rice 649 × 1.5 gives 974 after half-up rounding, Tools at Normal remains 3,699. Compared 2,145 retained retailer/product pairs (2,059 distinct products) across Core and Signal Lost with CORE-INVENTORY-CATALOGUE. No discrepancies in checked masses, prices, availability codes or stock references.
- **PP-029 remains open.** Preserve all prior exclusions, including withheld products, legacy links and blocked retailer planning in Inventory Rules. No blocked transfer retried or credited. Retain catalogue revision conflicts and separate Dead Zone values (176 local records, 173 priced). GM visibility discrepancies against equipment (12) and channel (111) remain unresolved. No disclosure change or currency conversion. PP-006 and PP-007 remain open. Printable reconciliation, physical checks and independent human validation remain outstanding.

Next planned subsystem is Phase 4, survival and agriculture.

### Phase 1 closure and Phases 2–3 verification — 2026-12-12

**Phase 1 closed.** This entry supersedes the earlier open status of PP-007 and Gate A. The owner's PP-007 clarification in Advancement and Training, already present at `2386a66`, precedes the historical mandatory-threshold sentence and explicitly overrides all conflicting eligibility text. It agrees with the November 26 revision and the training sequence. Low CDR alone cannot block a project. An unavailable slot still delays it and unmet prerequisites still apply. Awards, capacity, hours, resources and assessment stand. PP-023 and PP-027 retain their verified dispositions. No blocked file replacement retried.

**Phase 2, retained rules verified through `c5df854`.** Owner's two-field convention applied in Attributes `57c4704`, Character Sheets `e089b51`, Character Creation `317f29c`, Resolution `681c66e` and Player Handbook `c5df854`. Each read back at its commit and on main, then together. Base 65 and Modifier +3 give effective 68, challenging target 58, underlying skill base 32 and an alternative half-score difference of +2 when replacing a default 65 with effective 68. Effective STR 68 with Athletics +5% gives 1,259 oz. No changes to allocation, advancement, age trade, target limits or the prior PP-001/002 player choices.

Checked 352 distinct Occupations baselines against the 550-entry Competencies roster and approved progression. All 1,370 listed grants resolved to catalogue IDs. All 348 prerequisite links met listed level requirements within the conditional sets. Recomputed cumulative CDR as the sum of 100 × complexity × (2^level − 1) per unique grant. All 352 totals matched, including six zero baselines. Conditional history, assessor evidence and permissions still require table validation. The seven B/C sheets remain unchanged from the Phase 3 checkpoint. Retain the prior 72 skill checks and 11 player-completed slots.

**Phase 2 remains partial for PP-006 and print.** No credit for excluded assessment, practice, adaptation or MC-11 material. Retain the 240 appendix gaps, 550 full assessment gaps, 347 held practice pairs and 65 held scenarios. Owner is revising the printable sheet. Recovered PDFs unchanged. Check signed fields, tracking labels, pregens, actual print and independent play separately.

**Phase 3 retained scope confirmed.** Inventory Rules and Human Playtest matched the prior checkpoint before Phase 4. Rechecked 9,693 loads for unique band assignment. The new notation feeds effective STR into capacity once. PP-005/009/010 stand. PP-029 and all documented exclusions and visibility conflicts remain open. No original, software or authority change.

### Attribute field reconciliation — 2026-12-12

Owner clarification governs Core, Signal Lost and Dead Zone. Permanent Base includes earned advancement. Modifier is the net temporary adjustment authorized for that attribute after stacking limits. Effective Attribute = Base + Modifier, calculated on demand. A check penalty stays on the check unless explicitly assigned to the attribute. No score-derived ability bonus.

Checked original Blackbox-Protocol at `c7802a9` against F07.1 (`b031223`), F07.2–12 (`468897e`), F09 (`1457961`), R01–06 (`ee75eb0`) and F11 (`b12eb31`). F10 monthly progress tests underlying Base. Preserve its +1 ceiling 100, prerequisites and evidence. Keep the 350 creation total, 15–80 creation range, permanent skill bases, effective derived inputs, single alternative adjustment and final D100 clamp. F11's 15–80 lookup illustrates creation values. Interpreting it as a permanent clamp would conflict with earned advancement. The formula is unchanged. Game Foundations' old pending wording yields to approved F07/F09. No automatic age bonus. Retain the elected creation trade.

Verified the 13 changed references together at `87aea332faa9bf38368fb25a0fd6d969eccdc731`. Latest edits by file: Attributes `2416d4a`, Character Sheets `6e7cfdb`, Character Creation `844af1b`, Resolution `e714022`, Player Handbook `8560fbf`, Skills `4d737f8`, Time and Actions `2ace5d2`, Game Foundations `0203fbd`, Pregenerated Characters `9596a8d`, NPCs `5200f89`, Human Playtest `87aea33`, Optional Rules `47d3e1d`, Campaign Management `c46ea41`. Checked all 17 printed attribute vectors, maxima, resilience, initiative, movement, recovery, walk and base carry values with zero discrepancies. DEX 65 +3 and PER 52 give Initiative 60 and IM +1. Expiry gives 58 and IM 0 with the original die. Physical forms and PP-006 remain outstanding. No historical PDF, exclusion or authority change.

### Phase 4 — Survival and agriculture checkpoint — 2026-12-12

Separate from the attribute changes registered at `9ab6e04`. Human Playtest `92d1379` and Agriculture `1a2ca38` verified at their commits and on main. Compared together at `1a2ca38` with Survival, Travel and Environment, Inventory Rules and Disease.

- **PP-003 and PP-004 reconciled.** RF-103/104 references now follow F17A §7, F19A §6a and F20. Standard counts items and keeps separate whole-day shortage counters. At least half supplied counts as supplied. Four consecutive fully supplied days remove one counted day. No generic food mass. In mass modes, 120 × 33.6 oz plus 1,248 oz tare gives 330 lb. Water removed leaves the vessel. Horse water is 36 quarts daily (144 over four days), distinct from four food units. Annual reference checks in table order give 13,140 / 16,060 / 36,500 / 547.5 / 2,920 / 2,190 / 109.5 quarts. All five Agriculture overlaps match. Consumption alone adds no carried mass.
- **PP-021 / CD-10, RF-88 resolved by owner.** Transfer whole units, carry the exact fraction between the same parties and count only delivered food. This governs indivisible shares when reading the older rounding note. No change to production rates. Checked all 10,201 ordered pairs of yields from 0 to 100 at 25%. Total deliveries matched the whole part of the combined obligation. RF-89 still requires seller stock and RF-92 requires allocation by the responsible authority. No assumed availability or priority.
- **PP-022 partial.** Preserve RF-86/87/90/93 and D-94A. Per worker 266 − 106.4 = 159.6 productive days. Four ceilings of 39.78 total 159.12. The 0.48 reconciliation cannot fund field labor. No double booking or late credit. The approved zero-supported cases for all late work and wrong-quarter planting stand. RF-94 remains open for seasonal dependencies including tending distribution and within-window deadlines. No equal split assumed.
- **PP-024 deferred.** The proposed individual profiles and community clocks remain subject to approval. Settlement services depend on the fiction. Recovery returns to F13/F14. No universal penalty or clock tie rule added.

Retain PP-006, PP-029, provisional print assets, human validation and prior exclusions. No publication or canonical transfer. Phase 5 has not started.

### Occupational Attribute Development — approved primary-only revision, 2026-12-12

Owner-approved change after Phase 4 checkpoint `0987afa39ff585b292741f4c6ef1964eba06385d`. Supersedes earlier 140-discretionary references for native characters in all three eras. Historical checks above describe their original revisions. No source rewrite or authority transfer.

**Allocation authority.** [Unmodified supplied CSV](../../Rules%20and%20Mechanics/Occupational_Attribute_Allocations_Rebalanced_Proposed.csv), SHA-256 `53cb3cde007b22f64435843464cc2d368767409a34d1e9f73f09c45bba432431`. The retained Proposed label is provenance. The owner approved the seven numeric columns keyed by canonical O-ID. [Paper lookup and procedure](../../Rules%20and%20Mechanics/Occupational%20Attribute%20Development.md) covers 145 Core, 86 Signal Lost and 121 Dead Zone profiles. All 352 IDs, names and families matched. Each row totals five, with no entry over three. No earlier draft allocation or secondary sequence applies.

**Decisions.** Establish backgrounds before allocation. Use 210 + 135 discretionary + five primary = 350. Secondaries add zero attributes. For custom primaries record one GM-approved reference O-ID based on documented demands solely for attributes. Leave unmatched cases pending. Preserve 1:1 reclamation up to 15 from each initial score. Protect 15 plus the award per attribute through the starting age trade and respect 80. Preserve the natural ceiling of 100. No later award, replacement or stacking. Skills use permanent Base, derived statistics use effective scores. Keep all qualification and assessment checks.

**Verification.** Across 162,624 individual score tests, 160,864 fit and 1,760 required discretionary adjustment. Checked 42,240 directional starting trade boundaries. All 17 pregens reconstruct from 345 without reclamation and keep their printed statistics. Checked 300 Core and 72 pre-secondary skill ratings, 43 Core competency entries, all seven era baseline sets and existing derived values. The earlier 352 conditional CDR totals, 1,370 grants and 348 prerequisite links still agree. No changes to the roster, training, CDR, slot or assessment mechanics. B/C history and personal choices remain player-completed.

**Scope.** Updated Attributes, Character Creation, Occupations, Skills, Game Foundations, Optional Rules, Player Handbook, Campaign Management, Human Playtest, Pregenerated Characters and Character Sheets specification alongside the two allocation references. Printable and editable forms untouched. All earlier exclusions and outstanding remediation findings remain, including PP-006, PP-029, Phase 4 dependencies, physical validation and independent play. No finding closed by this revision. Resume the existing plan at Phase 5.

### Focused character creation enhancements — CC-01 through CC-10 — 2026-12-12

Owner-approved scope from `793fa78` for all three eras. F07.2 now offers point allocation, Standard Array or paired Random Generation. The 210 + 135 ledger remains specific to point allocation. All methods give 345 before the same full primary +5. Keep the protected starting age trade, temporary Modifier distinction, skill and competency rules, advancement and transition restrictions.

Checked all 400 ordered two-die results and 59,319 distinct ordered triples of first values. Every pair sums to 100. With the seventh 45 all triples give 345. Generated entries range from 30 to 70, leaving room for every award (maximum +3). Checked three representative assignments against 352 primary rows (1,056 totals and limits) and worked O-001 derived statistics and skill bases. Existing point-built sheets remain valid.

F07A and page 5 now cover optional personality and identity prompts, persistent condition references, specific audiences for reputation, relationships, settlement ties, residence, property and obligations. Existing F14/F16/F23/F22 and starting asset rules govern. No new allowances or scores. The GM chance procedure in Resolution applies only outside ability and existing procedures. All five reference probabilities checked. Preserve optional R04 and F28A.

No changes to the supplied allocation chart, competency or advancement mechanics, printable PDF or Word forms, or canonical authority. Prior remediation findings including PP-006 and PP-029 remain open where previously outstanding. Keep other completeness-review areas for separate targeted verification. Phase 5 remains paused.

### CC-02 — Personal Traits — 2026-12-12

F07A and the page 5 specification now allow a blank Personality Traits field or two to four player-chosen traits, including original descriptions. Players may revise them during play. No occupational restriction, creation cost, mechanical bonus, penalty or required behavior. Existing findings and printable forms remain unchanged.

### CC-03 — Personality Trait Catalogue — 2026-12-12

Author approved the [F07A catalogue](../../Rules%20and%20Mechanics/Character%20Creation.md#personality-traits) for Core, Signal Lost and Dead Zone. Replaced the short sample list with 60 unique traits in six categories of ten and four illustrative behaviors. The existing page 5 field supports CC-02 unchanged. Players retain control and can leave it blank, choose or write two to four traits and revise them during play. No mechanical dependencies or changes to Resolve. All outstanding remediation findings remain open where previously recorded.

### CC-04 — Standard Array — 2026-12-12

Author-approved clarification of the existing [F07.2 Standard Array](../../Rules%20and%20Mechanics/Attributes.md#standard-array-at-native-creation). Choose one method at native creation. Match all seven entries once before adding the primary row. Point Allocation remains available separately. The sheet specification records the method and original assignment. The handbook and F07.1 follow the same order.

Verified 5,040 distinct permutations against all 352 approved O-ID rows. All 1,774,080 combinations (730,800 Core, 433,440 Signal Lost, 609,840 Dead Zone) gave 345 before occupation and 350 after. Base scores ranged from 30 to 68. Checked five-point donor and recipient bounds per score against 15 plus its primary award and 80. Any permitted F07A redistribution conserves the total. Checked derived calculations at zero temporary adjustment, including base carry before Athletics, and 53,222,400 underlying skill bases. No changes to skills, competencies, qualifications, CDR, advancement, transitions, pregens or printable forms. All prior outstanding findings including PP-006 remain outstanding. CC-05 not started.

### CC-05 — Random Attribute Generation — 2026-12-12

Author-approved native creation procedure for Core, Signal Lost and Dead Zone. [F07.2](../../Rules%20and%20Mechanics/Attributes.md#random-attribute-generation), F07.1, the Player Handbook and sheet specification now document dice, pairs, assignment including repeats, the primary award and any starting age trade. No mixed methods, selective rerolls, reclamation or redistribution.

Checked all 400 ordered D20 outcomes. First values span 32–70 and complements 30–68. Three sums of 100 plus 45 guarantee 345 in any assignment. All 352 primary rows add five once for 350. Tested 42,240 boundary trades across opposite attribute groups, both directions and amounts 1–5. At the extremes the donor retains 25 plus its award and the recipient reaches at most 78. The O-001 worked example with no trade or temporary adjustment gives health 10, stamina and resilience 42 each, initiative 53, movement 49, recovery 42, base carry 1,022 oz and Computing base 27.

Point Allocation, Standard Array, occupational values, existing progression and Resolve remain unchanged. All outstanding remediation findings including PP-006 are preserved. No pregens or printable forms changed. CC-06 remains separate.

### CC-06 through CC-10 — focused character creation completion — 2026-12-12

Owner-approved follow-up to CC-05 at `ed6c64c`. Applies to Core, Signal Lost and Dead Zone.

- **CC-06** — F07A and the Player Handbook use F16/F23 relationships and audience-specific standing. Keep known scope and reasons separate from GM information. Retain normal zero starts, specific exceptions, event tiers ±1/2/3 once per affected standing and limits −10 to +10. No global score.
- **CC-07** — Resolution and player guidance distinguish an unmodified GM probability roll from personal Luck and rewards. Checked targets 1–19 against all 20 faces, including the five reference probabilities. No automatic critical effect. D100, optional R04 and other established procedures take precedence. F28A remains proposed and optional, unchanged.
- **CC-08** — Reused CC-04 (`4e05a8f`) and CC-05 verification. Rechecked all three O-001 examples for 345 + 5, protected limits, a permitted five-point INT to STR starting trade, and the printed no-trade derived statistics, carry and Computing bases. An 80 cannot receive more. The original assignment is checked before the award and age trade. Verified the 60 descriptive traits and existing player agency provisions. No new mechanical conflict identified in the affected references.
- **CC-09** — Character Sheets retains method and provenance, Base and Modifier, backgrounds and era rules. Page 5 includes the approved identity prompts, fears, weaknesses, significant relationships and established F14 conditions. No chance field.
- **CC-10** — Personal settlement, residence, responsibility, property, occupancy, lease and business interests link to existing records and F18 obligations. No settlement operations, acquisition bypass or new allowance.

This completes the focused CC-01–CC-10 rules and specification work only. Preserve all outstanding findings including PP-006 and PP-029, physical sheet reconciliation and independent human validation. No changes to pregens, printable documents, occupation rows, competencies, CDR, advancement or approval classifications. Migration remediation remains paused.

### Phase 5 — Reconcile crafting checks and output holds — 2026-12-12

From 27ad47d. Crafting, F21 Block 4, approved 2026-11-30 thresholds, proposed package crosswalk and project records. PP-013 remains partial. Ten conditional container rows and 45 distinct unresolved SKU rows, zero unconditional consumable conversions. Missing quantities and compatibility require source evidence. No estimates added.

PP-014 reference reconciliation verified. All 50 proposed projects have lead IDs in the 550 roster and fields for level, workspace, tools, capacity, consumption, labor, elapsed time, resolution, quality, failure and rework. Eleven repairs and six existing-stock transformations do not create new catalogue products. All 33 manufacture references match definition units and quantities. 32 proposed definitions and one blocked (CO-BP-045). D8 remains pending for the recipes. At T=60 the Superior and Standard margins are 21 and 9. CR-BP-001 illustrates 120 labor minutes plus 30 rework minutes if required, with no free retry. These are desk checks only. PP-006 still limits assessment evidence. No held output approved.

### Phase 6 — Reconcile workdays and property decisions — 2026-12-12

After c2c4104. PP-017 corrects 14 baseline rows (area × 2 × factor, hours ÷ daily crew capacity). The session reference follows in Phase 8. PP-015 crew pricing remains distinct from permission without a lead. PP-016 detailed takeoffs remain incomplete. PP-018 retains backlog at exactly half and immediate deterioration below half, A1/B1 restoration and unusable-property decisions, RF-29/32 review. PP-019 applies D3/D4, 32 warehouse units and the hut exception. RF-51/52/55 remain. PP-020 follows §9a for RF-62/64 and preserves review of RF-56–61/63/65–68. Monthly pay divided by 21.7 reproduces 101.38, 119.82, 172.81, 264.98 and 414.75, independent of 266 agricultural days. DR-06 default blends remain 2.50, 2.65, 3.30, 4.45 and 6.10 BVU. No balance approval inferred.

### Phase 7 — Restore the regional key and reconcile project tiers — 2026-12-12

After 26c9e0f. PP-025 reference reconciled using pinned Development/DESIGN-NOTES.md §8.4 and F16. Five steps has no automatic tier. A twelve-step regional project uses major standing only for evidenced effects. PP-026 roster omission corrected from c7802a9 line 199. Four essentials plus eight other indicators, proposed scale retained. Isolated boundary checks with other indicators operational, scores at threshold and uninterrupted days: four at 3 fail day 13 and qualify day 14, two essentials at 2 fail day 6 and qualify day 7 for Signal Lost. Eight at 2 fail the Dead Zone duration on day 364 and qualify day 365 only without expected outside restoration. No automatic transition, reversal or repeated grant. IM01–08 remain deferred.

### PP-029 — Reconcile catalogue counts and alias lookups — 2026-12-12

After 6f456ea. Economics and Trade now separates identities, listings, supplier links and aliases using retained checks 38cbd49 and 8405e8d. Core 2,274 − 215 = 2,059 products and 2,360 − 215 = 2,145 listings. Signal Lost shares the exclusion. Dead Zone legacy 450 + 181 withheld = 631 IDs and 2,417 + 549 withheld = 2,966 links. Local 173 priced + 3 aliases = 176 with 265 links across 15 inventories. No inference of price, availability or release. PP-029 remains partial for differing revision citations, 12 equipment and 111 channel visibility discrepancies (overlap unknown), 40 barter holds and the existing exception lists. Preserve the four blocked transfers, all source IDs, classifications and variants. No retry or reclassification.

### Phase 8 — Reconcile retained sessions and record the audit handoff — 2026-12-12

After cae8de6. Noncanonical session references only. PP-008 corrects coverage and points to F13. A2.2 remains excluded, GM-02 unconfirmed, encounter-dependent work untested. PP-011 uses the actual roster and one round-trip ledger. For d outbound days and 4 − d returning, three or four travelers consume 12 or 16 ordinary traveler-days before delays. Travel day three occurs once. PP-017 hut work is 225 hours, 225/32 or 225/24 days for four or three workers. PP-012 planned totals from scene rows are 190 (parallel A1.3), 130 retained, 200, 210 and 185 minutes. No timing observations.

**Desk continuity check.** Use the frozen Core setup, post the A1.6 purchase once and restore the ledger at A2.1. The monthly 3,800 − 2,600 − 300 = 900 balance is separate from the 36.99 cash purchase. Signal Lost B1.3 distinguishes unavailable water from limited power. B1.4 checks both restricted entries independently of supply. Carry the B1.7 choice into stock or elapsed time. For Dead Zone, deduct only delivered whole shares from a household transfer and carry fractions between the parties. Reserve the warehouse bay before using 32 storage units. Check shared labor and inventory before advancing a settlement project, post one evidenced effect per audience and retain the ledger on a GM-declared transition. These are desk traces, not human results.

#### Baseline for independent review

Phase 1 remains closed including PP-007 (preceding owner ruling controls), PP-023 and PP-027. Preserve CC-01–10 at 27ad47d. Phases 5–8 have received the eligible reference and fixture corrections above. Original authority remains Stormchyld2/Blackbox-Protocol at c7802a998b21f92d883dadb69f96e56fb7d1db89. No transfer of authority or publication approval.

- Verified within recorded bounds: PP-001/002 setup, PP-003/004 resource rulings, PP-005 retained kits, PP-009/010 encumbrance and access. PP-011 fixture arithmetic, PP-017 duration references, PP-025 tier references and PP-026 printed key reconciled. PP-014 references resolve but D8 and the held output remain pending.
- PP-006 blocked. 550 competencies, 2,750 numerical rows, 310 resource summaries and 240 missing. All 550 detailed assessments (2,750 clauses) absent. No independent proof of assessment evidence from numerical tables. Practice links 1,023 retained and 347 held. Adaptations 287 retained and 65 excluded. 1,940 supplemental field groups across 351 profiles, O-234 without that section. Preserve existing exception lists and no retry.
- PP-029 remains partial per cae8de6 and consolidated exceptions. F09B (30 proposed rows and six checks), MC-11 §5, 16 retailer targets and guidance remain blocked. Preserve F12/F15, MC-08, EQ and related omissions and all setting and provenance holds. No implied disclosure or stock.
- PP-013/015/016 need package quantities and compatibility, authority for crew eligibility without a lead, and approved material takeoffs respectively. PP-018–020 retain Phase 6 calibration, mapping, affordability and review flags. PP-021 RF-88 resolved, RF-89 stock and RF-92 competing claims require scenario evidence or adjudication. PP-022 RF-94 seasonal timing remains unspecified. PP-024 detailed disease profiles and clocks remain proposed.
- PP-008 incomplete as above. PP-012 observed pacing pending. PP-028 and Phase 9 deferred, including physical sheet fit, mockups, handbook chapters 3–11 and publication aids. No printable edits or independent human tests.
- Author review when ready: crew eligibility within existing supervision rules, seasonal timing, proposal disposition (including D8 and detailed community clocks), disputed disclosure and source precedence. Distinguish missing data and play balance from new rule decisions. No change to exclusions.
- Independent audit queue, not started: first trace certification and retained kit/market authority, then resource conservation from package through household, labor and settlement, then project and era continuity. Finally run available timed sessions and physical sheet checks separately. Log unavailable evidence as untested.

### Signal Lost — Correct B1 payment and travel continuity — 2026-12-12

Preliminary audit baseline 031e9c2a2b48e86d56c878d5eddb762ab0af6b2c preserved. Noncanonical Human Playtest only.

- PA-07 corrected. B1.6 takes two days including shelter. With ordinary consumption the three travelers have one day of water left. Only the B1.7 detour consumes it. Day three is supplied.
- PA-08 corrected. B1.4 quotes SKU-0155 without posting. B1.5 settles once and transfers one iron on delivery, or leaves the ledger unchanged if no sale occurs.
- PA-03 remains open. No approved five-pound EXP-0017 conversion located in F20 Block 5, F20A Agriculture §5a or pinned PACKAGED-FOOD-RATIONS.json (e5bd6fe). The $9.74 quote does not establish days of need under F18C §3. An approved package conversion is still needed to verify the default limit. No ration amount inferred.

### PA-03 and PA-04 — Reconcile approved food references and package dependencies — 2026-12-12

After 6167cf1. PA-03 remains open. PA-04 reference corrections apply C5 (2026-12-10) in Agriculture §5c-i and Human Playtest C1.2/RF-12. Checked 26 records against pinned blob ec7cb4a, including 31 variant quantities across 23 energy records, two fodder exclusions and one contents-only lot. F20 Block 5 item 8 governs EQ-077 (1.8 rations) and EQ-078 (2.0655 per case, 0.172125 per can). Corrected all ten affected F21 references. Energy does not establish usable ingredient weight.

#### PA-03 and PA-04 conversion decisions

| Catalogue ID and item | Listed quantity | Required conversion | Rule | Approved for this use? | Evidence or decision needed |
|---|---|---|---|---|---|
| EXP-0017 · rice | 5 lb bag | Rations per bag for group purchase limit | F18C §3, F20 Block 5 §8, F20A Agriculture §5a | None located | Approve documented edible energy for this package. Price and generic grain values do not establish it. |
| DZ-LOCAL-059 · fresh fish | lb, whole form only | Gross to edible weight before species lookup | Agriculture §5c-i | Edible references only | Approve a documented yield if whole weight is used |
| DZ-LOCAL-140 · seasonal shellfish | lb shucked, in-shell equivalent unspecified | In-shell to edible weight | Agriculture §5c-i | Shucked only | Approve a documented yield only if gross in-shell lots are needed |
| EQ-089 · Seed packet set | 4 oz set | Packet and viable seed counts separately (MAT-067 · MAT-068) | F21 | No for crafting | Verify packet contents and viable counts |
| EQ-124 · Livestock feed | 50 lb bag | Usable feed oz by species (MAT-073) | F21 | No for crafting | Verify net suitable feed and species |
| EQ-129 · Fertilizer or compost supply | 40 lb bag | Mature compost oz (MAT-071) | F21 | No for crafting | Verify composition and mature compost quantity. No fertilizer substitution |
| EQ-143 · Spare parts bundle (generic) | 5 lb bundle | Compatible parts and fasteners by count (MAT-045 · MAT-021) | F21 | No for crafting | Identify and count each usable component |
| EQ-046 · Duct tape and zip ties | 1 lb assortment, one roll plus ties | Compatible fasteners by count (MAT-021) | F21 | No for crafting | Verify tie type and count. No blanket equivalence |
| EQ-078 · Canned food | 12 lb case, 12 cans | Compatible prepared ingredient oz (MAT-056) | F21 | No for crafting | Verify net ingredient and recipe fit |
| EQ-077 · Emergency food rations | 2 lb pack, nine bars | Compatible prepared ingredient oz (MAT-056) | F21 | No for crafting | Verify net ingredient and recipe fit |
| EQ-008 · Antenna and cable kit | 1 lb kit | Compatible detachable cables by count (MAT-040) | F21 | No for crafting | Verify detachable contents and avoid double credit |
| EQ-071 · Water filter (pump or squeeze) | 8.2 oz kit or 3 oz filter only | Compatible replacement elements by count (MAT-042) | F21 | No for crafting | Verify removable element and compatibility. No device equivalence |

F21 means Crafting, Block 4 and proposed container and package crosswalk. Each EQ row groups the five corresponding SKU entries under Unresolved package references (45 distinct SKUs). Quantities are F17 Inventory Rules references, not usable yields. Verify each lot first. Author approval is needed for a standard conversion if desired, not to leave a package unconverted. Keep the ten conditional reusable container references separate. DZ-LOCAL-040 requires identified contents and DZ-LOCAL-041/060 require matching variants. No generic averages, new grants or pricing changes.

### R-01 — Common assessment approval and integration — 2026-12-12

Author approved the common five-level fictional tabletop rubric (0525ccd), F09/F10 advancement workflow and shared ledger clarification (eefe095). The [approval record](../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md) is referenced by Competencies (ee3aa09) and Advancement and Training (133e6e8). No competency, training-hour, access, prerequisite, CDR, bonus, capacity or occupational grant changes. Missing mandatory individual evidence keeps the affected project pending or paused; the shared rubric does not waive it.

Independent roster-to-resource ID comparison: Core general 154/200 and professional 61/150; Signal Lost general 21/35 and professional 4/15; Dead Zone general 62/120 and professional 8/30. Total 310/550, 240 missing, zero unmatched appendix IDs. No missing resource or assessment records recovered in this pass. The earlier blocked assessment transfer was not retried; 550 individual assessment records, 347 withheld practice links and 65 excluded adaptation scenarios remain accounted for. PP-006 and PA-01 remain open. Further eligible recovery requires independently established source evidence within existing exclusions. Approval of a common rubric is not individual assessment coverage.

### R-02 — Approved food and package conversion decisions — 2026-12-12

Implemented the twelve author-approved game-reference decisions in Agriculture §5c-ii (90abf00) and Crafting package accounting (b9bb8e0). Reconciled both Survival shellfish references (454892f) and the F18C purchase limit reference (a0c7306). EXP-0017 now has an exact reference of 4.13903037625 energy-equivalent rations per 5 lb dry rice bag, resolving the missing conversion identified in PA-03. Unidentified whole fish and in-shell mollusks have standardized gross-weight yields; existing edible-species references remain unchanged.

PA-04 remains partial. Canned food, emergency rations, compatible feed and mature compost have conditional generic net quantities. The four-packet seed set resolves packet count, not viable seed count or crop capacity. Four other archetypes use identified-content accounting rather than invented component counts. The earlier 45-SKU list remains provenance; no claim that all item-specific quantities or recipe dependencies are resolved. No new recipe authorization, output, prices, inventory grants, nutritional equivalence, or excluded material transfer. PP-006 unaffected.

Numerical verification: 5 × 453.59237 × 365 / 100 / 2000 = 4.13903037625; 453.59237 × 0.45 × 100 / 100 / 2000 = 0.10205828325; 453.59237 × 0.15 × 80 / 100 / 2000 = 0.0272155422. Cans 12 × 12 = 144 oz; bars 9 × 3 = 27 oz; feed 50 × 16 = 800 oz; compost 40 × 16 = 640 oz. Values are author-adopted tabletop conventions, not verified product specifications. Human playtest and full recipe reconciliation remain pending.

### R-01 — Link assessment evidence to paper advancement — 2026-12-12

Start at d277dc5. R-01.1–3 and F09/F10 retained. Competency Assessment Approval adds a paper lookup and exception index. Checked all 550 unique roster IDs against I–V and seven complexity tables (2,750 applications), hours, cumulative CDR, bonuses and supporting ID chains. No missing prerequisite IDs or cycles. All 310 appendix skills match. All 1,023 retained examples match occupation, baseline ID and level across 315 occupations. The 310 IDs with examples have summaries. Of 363 IDs in baselines, 53 lack summaries. Another 17 summarized IDs have a supporting chain touching a gap. These are evidence checks, not automatic disqualifications. Computing (INT) covers 21 IDs, 11 without summaries. Fictional competencies remain separate from implementation material. O-001/G-122 III cannot serve as IV approval.

PP-006/PA-01 partial. No independent complete substitute located among retained resource, practice and grant records. Keep 240 resource gaps, 550 detailed records unavailable, 347 practice links held and 65 adaptations excluded. No rejected transfer retried, individual cases invented or real demonstrations required.

### R-02 — Match 45 package references to project requirements — 2026-12-12

After 5761b13. R-02 decisions and Crafting F21 input rows checked for nine unique projects and all 45 distinct legacy SKUs. Four eligible 32 oz inputs and 16 oz left from 144 oz versus a 5 oz deficit from 27 oz. Feed and compost allow 25 and 40 input lots respectively under their conditions. An installed water filter supplies no spare cabin filter. CR-BP-038 assesses one packet, with no viable yield implied by CM-068. PA-04 partial for crop-specific counts and rates, actual contents, compatibility and D8. PA-03 remains resolved under Agriculture §5c-ii, F18C and F20. No additional grants.

### R-03 — Apply crew gates, stage accounting and property precedence — 2026-12-12

After 2d590f1. F22D §7a implements owner R-03.1/2/5/6. PP-015 resolved. Losing required supervision pauses affected work. Standard scope, itemized lots and detailed procurement share one ledger. D13 condition does not create yield. PP-016/PA-05 partial. Checked MAT-001–085 against F22H 086–102, no duplicate forms added. Pinned pricing decision 62d3f8e supplies all 17 exact DZ references, five dollar references and twelve quotes. DR-14 form approval and later pricing do not approve quantities, stock, dates or shipping assumptions.

§7b is provisional. Checked all 14 facility mappings and two generic cases. Seven shares sum to each base total across four profiles. The same 128-unit house survives labor changes across eras. Bulk lots remain proposed. Pinned afcd9d7 displayed lines sum to 3,051 vs reported 3,050. No universal calibration follows. Missing physical lists, infrastructure quantities and unsupported assemblies remain open.

F22A/C/F/G review clarifies PP-018/019/020 and PA-09. Tested 99/100/200 and backlog against R 200, staffing bottleneck and service outage. RF-58 settled, RF-59/60 closed by scope. Preserve RF-29/32/51/52/55/56/61/63/65–68 review. RF-57 floor procedure applies. No activation of hypothetical rents, proposals or transfer of authority.

### R-04 — Connect seasonal deadlines to household production — 2026-12-12

After 8ca684d. F20A Agriculture §§1–4, F20D §§13/15/16 and D-94A now govern step 4 explicitly. PA-06/PP-022 partial. Verified four × 39.78 plus 0.48 = 159.6, household 106.4 gives 266. Checked 35 + 2 + 2.78 against quarter capacity. Half spring planting remains half after late labor. Missing planting gives no support despite annual hours. No new allocation rule. Existing quarter windows are executable with documented requirements. Missing crop/activity splits for arbitrary plots, unresolved peak timing, intra-quarter deadlines and extra penalties remain RF-94 issues. No implied approval of D-94B/C.

### R-05 and R-06 — Reconcile market limits, payment and review flags — 2026-12-12

After 7d0a6fb. R-05 verified 6167cf1 B1.4–7 unchanged. PA-07/08 remain corrected. R-06 F18/F18C and F22 use dollar quotation and accepted payment separately. Four bags at Shortage cost 3,894 cents in one sale versus 3,896 if four separate sales. With 19.2 rations remaining, four fit and five fail. Preserve stock and individual allocation limits. Core housing is not charged twice. Assigned housing is not saleable title.

PA-10/PP-029 partial. Matched 173 local pricing units to equipment. Equipment/pricing/channel GM review flags are No/No/Yes for 111, No/Yes/Yes for 12 and Yes/Yes/Yes for 50. Thus 123 distinct differences, not 123 established disclosure errors. Preserve all fields, three aliases, 40 holds and conflicting revision citations. No relabeling, revaluation, approval of proposed availability or retry of exclusions.

### PA-02 — Connect the encounter clock and investigation records — 2026-12-12

After 1dc3153. Game Master Rules now joins independently retained F11 §§4–5, F12 encounter entry/exit, R02, F15 and GM-06. Two full rounds and a recorded three-second remainder add 15 seconds once. Two progress remain two through interruption and reach three only on the next completed standard success. Tested a shared clue bottleneck against separate sources. GM-only guidance stays in paired boundaries. PA-02 partial. No excluded procedure reconstructed, no approval change or GM-02 dependency. Existing F12/F15 omissions still prevent full specialist resolution and the A2.2 exercise remains excluded.

### R-03 — Align infrastructure lookups with approved forms and prices — 2026-12-12

Cross-check after a661751. F22D §§1–4 and 6.4 now direct play to the extended scales, optional F22C maintenance, F22F functions, D1 leads, DR-14 forms and RF-05/07 prices. In particular MAT-095 has an established reference per foot but no approved quantity per foot of infrastructure. RF-38/42/43 calibration, quantities and method applicability remain distinct. No new infrastructure costs or approval of unavailable equipment.

### R-03 infrastructure references and preliminary remediation matrix — 2026-12-12

Work baseline d277dc5388bd69896cb64a5c7dd039fdbb196d20. Retain the original audit at 031e9c2. This entry supersedes earlier pending labels only within the stated decisions. Following 0ba0073 the six corresponding infrastructure rows now carry the form and pricing distinctions explicitly. Source authority and exclusions remain unchanged.

#### Remediation matrix PA-01 through PA-10

| ID and original gap | Authority | Implemented and verified | Residual consequence | Status |
|---|---|---|---|---|
| PA-01 individual assessments | F09/F10, R-01.1–3 | 5761b13. Checked 550 × 5 for progression, prerequisites and rubric mapping. Expanded exception ranges match exactly 240 absent summaries. | Individual assessments unavailable. Check 17 additional dependent chains. Missing mandatory evidence leaves a project pending. No player technical demonstrations. | Partial, PP-006 open |
| PA-02 encounter and specialist omissions | F11 §§4–5, F12, F15, R02, GM-06 | a661751 shared time, interruption and evidence handoff. Two rounds plus three seconds give 15 seconds for all participants. | Excluded F12 and F15 material, A2.2 omission and unconfirmed GM-02 preclude full exercise coverage. | Partial, restricted |
| PA-03 five-pound rice | R-02, Agriculture §5c-ii, F18C §3 | 90abf00 through d277dc5, 1dc3153. 4.13903037625 per dry bag. Four fit a remaining 19.2, five do not. | Actual stock, access and previous purchases still matter. | Resolved at rule level |
| PA-04 package yields | R-02, F17/F20/F21 | 2d590f1 crosswalk. 45 of 45 references mapped to nine relevant proposed projects. One pack at 27 oz cannot meet 32 oz. | Lot identity, usable counts, viable seed and crop rates unresolved. D8 pending. | Partial |
| PA-05 construction gates and quantities | R-03, F22D, DR-14, F22H §9 | 8ca684d, 0ba0073 and current rows. No required lead means no affected work. Checked 14 named and two generic budgets. Changing a 38.4 share to 39.4 failed the total check. | Detailed bills, unsupported assemblies and rates still block affected procurement. | PP-015 resolved, PP-016 partial |
| PA-06 seasonal capacity | RF-87, D-94A, F20D §§15–16 | 7d0a6fb seasonal ledger. Four quarterly ceilings plus residual fit 266 including household work. Late effort cannot cure a missed planting window. | Unspecified activity shares and timing can prevent exact supported area. | Partial, PP-022 open |
| PA-07 third-day water | F19/F20, 6167cf1 | 1dc3153 verified two days leave one water day. Only a detour consumes it. | No shortage on the supplied last day. Human timing untested. | Corrected fixture |
| PA-08 duplicate purchase | F17/F18, 6167cf1 | 1dc3153 verified B1.4 quotes, B1.5 settles once or no exchange. | No outstanding transaction defect identified in that sequence. | Corrected fixture |
| PA-09 maintenance, utilities and affordability | F22C §6d, F22F D3/D4, F22G §§13–17 | 8ca684d and 1dc3153 separate optional upkeep, services, obligations and housing. R 200 at 99 vs 100 changes step to backlog. Unavailable required water stops service. | Facility calibration, specialist staffing and low-tier wage review outstanding. Missing unit values leave valuation floors. | Partial, PP-018–020 |
| PA-10 competing authority and visibility | F17B, F18, F18C, RF-106, F22G §9a | 1dc3153. Compared all 173 local units, reconciled three aliases and separated 123 distinct review differences by field. | Revision citations, publication clearance, provisional classifications and 40 holds remain. No inferred seller stock. | Partial, PP-029 open |

#### Consolidated author decision register

| Decision | Scope and evidence needed | Until decided |
|---|---|---|
| AD-1 | Individual assessment authority where independently permitted evidence cannot be established. Any substitute would require separate authorship and approval. | Preserve missing cases and all restrictions. No certification by hours alone. |
| AD-2 | Adopt crop-specific seed rates or verified product conventions only with supporting data. Decide D8 recipe and held output status separately. | Count actual identified stock. No generic viable yield or new product. |
| AD-3 | Calibrate CMU scale, four profiles, building assignments, shed/cabin areas and bulk lots against approved itemized examples. Resolve the one-BVU source difference, uncertain infrastructure rates and missing bills including tanks and fencing. | Use §7 ordinary scope and actual quantities. No CMU exchange rate. |
| AD-4 | Decide crop activity shares, timing within quarters, any extra missed-window effects and peak allocation where observed work is insufficient. | D-94A only. No equal split, extra penalty or added field capacity. |
| AD-5 | Review maintenance threshold balance, utility defaults, competency mapping, productive-value cap and wage calibration including RF-32/61. | Keep the current rules and optional detail separate. No new maintenance charge. |
| AD-6 | Determine authority for conflicting legacy revisions, disputed audience fields, holds and remaining proposed market assumptions. | Retain each review field and the restrictive disclosure boundary. No blanket release. |

**Paper readiness.** Core can use posted purchases, lifestyle and the common evidence procedure. Signal Lost adds access, market limits and accepted settlement. Dead Zone uses the separate BVU, lot, household and facility records. Character Sheets pp. 1–5 support initiative and conditions, advancement, stock, funds and interests respectively, with existing activity and encounter trackers. No new required sheet, executable, account or external calculation service. Physical fit is untested. The added GM passages are paired. No reassignment of publication audience.

**Next verification.** Independent review can begin now on retained procedures with the matrix as exceptions. Before unrestricted coverage, resolve the evidence, takeoff and seasonal dependencies above or explicitly bound those exercises. For human sessions prepare paper sheets and trackers, record access and seller stock, select supported training and project examples and retain elapsed-time and consumption ledgers. Exclude A2.2, log unavailable prerequisites, compare actual timing and do not score unrun scenes. No human results, publication clearance or authority cutover claimed.

## Post-audit corrections against 02e9998 — 2026-12-13

Owner authorized remediation following the frozen paper audit. The earlier baseline and original sources remain intact. No approval or disclosure changes.

| Finding | Change and verification | Boundary |
|---|---|---|
| N01, N03, N04 | ed03c3a reconciles Agriculture §6 water to F19A §6a, F17A to one final ounce rounding and Agriculture, Survival and Economics to R-02 §5c-ii. The seasonal addition in 630d520 reverted the Agriculture edits. This entry restores both alongside the worksheet. Five daily values times 365 give 16,060 for draft cattle, 36,500 for milking cows, 2,920 for goats, 2,190 for sheep and 109.5 for hens. STR 50 at +20% gives 1,058 oz before the over-capacity boundary. | No new species, package, condition factor or change to proposed biology. |
| N02, N06 | ed03c3a provides the Standard half-supply correction and continuation fields in Character Sheets. Human Playtest now calls for them with the old pack. | Physical footer remains stale. Use the correction with every legacy copy. Print fit and actual handoff pending. |
| N07, N08 | 9335ee7 applies D1 to ten Core setup instructions and F07.6 to labels and unique competency costs. Recalculated 17 attribute and derived records and underlying skills. No statistic changes. | Seven later-era starts still require choices. No automatic specialization mapping. |
| N05 | 9335ee7 adds F17 lookup links for four EQ references. Checked 16 Core model keys and 10 Dead Zone legacy links. Of 175 affected profiles, 115 still have at least one unsupported era lookup (44 Core, 21 Signal Lost, 50 Dead Zone). | Identifiers alone establish neither exact variant nor access. Keep held entries and project requirements separate. No retried transfers. |
| PA-01, PP-006 | 630d520 indexes direct supporting IDs and missing summaries for 17 indirect exceptions in Competency Assessment Approval. | All individual assessment evidence gaps and the 240 absent resource summaries remain open. No change to 550 definitions or awards. |
| PA-04/05/06/09 | 630d520 adds linked paper entries to Construction, Agriculture and Property and Facilities. Test reservation 10 less 4 consumed leaves 6, including 2 still reserved until release. RF-88 example carries 0.3 after delivering 2 of 2.3. | No seed-rate assumption, CMU conversion, crop split, utility default or additional property charge. |

### Remaining approvals and evidence

Retain AD-1 through AD-6 above. No change to PA-02 or PP-029 exclusions. PA-03/07/08 stay resolved. PA-10 and N12 still require chronology, authority and audience review. N09 and N11 keep unapproved finance and optional settings outside defaults. N10 and N13–17 require the exact Rev3 document, independent human trials, later publication work, decisions on broader solo and adventure scope and permitted evidence for held learning references. No physical document replacement, publication work, software, source recovery or authority transfer in this pass.

## Author clarification — character sheet and publication deferral (2026-12-13)

Administrative correction. Earlier entries are kept as written; this entry governs where they differ.

- Character Sheet Rev3 was intentionally withheld from the repository because it was unfinished. Its absence is not an unsuccessful file transfer.
- Character Sheet Rev4 is under active development and is not yet approved for repository inclusion. It is an outstanding development deliverable. *(Superseded 2026-12-13: see "Author authorization" below.)*
- This supersedes the reading of N10 (exact Rev3 document required) and Phase 1 audit finding MIG-09 as a migration gap. Sheet validation, printable reconciliation and physical validation remain outstanding.
- Publication planning and layout remain deferred.
- No mechanic, approval classification, gameplay document or other finding changes.

## Author authorization — Rev4 inclusion and Rev5 correction (2026-12-13)

- Rev4 is authorized for repository inclusion as a development draft (added at `b471caa`).
- Rev5 was produced from Rev4 under the authorized correction assignment and is stored beside it in `Characters/Printable/`.
- Development inclusion is not canonical approval or publication readiness. Rev5 awaits final author approval; printable reconciliation and physical validation remain outstanding.
- Language capability is approved as a standard mechanic. F07B calibration stays provisional and playtest required; the F07B migration row status is unchanged and source parity is not newly claimed.
- Still unresolved: missing DESIGN-NOTES authority; abstract combat reference completeness; language calibration, hours per modality, translation prerequisites and the G-100 overlap; Resolve calibration; credential procedures; PP-006; adaptation transition examples.

## Authorized canonical authority remediation (2026-12-13)

Migration is **not** declared complete. Phase 2 validation and the completeness audit have not begun.

**Source.** `Stormchyld2/Blackbox-Protocol`, `Development/DESIGN-NOTES.md`, commit `c7802a998b21f92d883dadb69f96e56fb7d1db89`, blob `e6530996cc1ce96d8a65fa3802650baa477e73e5`. Unchanged and not copied as a whole.

### Recovered provisions

| Provision | Source section | Destination | Classification (unchanged) |
|---|---|---|---|
| Language rules: native clause, additional languages, slot, ledger type, per-modality advancement | §3.3, §5.7 | Character Creation F07B; Advancement and Training §5 | Delegated working default; author decisions 2026-12-13; numbers provisional |
| Translation and interpretation rating requirements | §3.3 | Competencies, Professional language competencies; O-275, O-283 | Delegated working default; applied by author decision 2026-12-13 |
| Transition rows (Close Combat, Firearms, Archery, Computing), headings, origin-era calculation | §1.7, §5.3 | Advancement and Training, source table 1 | Delegated; provisional |
| Cascade, Quiet Spread, Insolvency (GM only) | §8.3 | Campaign Management | Approved 2026-11-25; provisional, playtest required |
| Professional access routes | CCDD-22 | Competencies | Delegated correction |
| Task-to-skill guidance | §3.2 | Skills | Delegated working default |
| Health scale commentary | §3.5 | Injuries and Recovery | Provisional calibration |
| D100 and D20 only | §7.2a | Resolution | Owner approved 2026-11-26 |

### Superseded and not restored

Combined spoken and receptive language rating (four modalities); undefined language prerequisites; D4/D6/D8/D10 harm dice; global CDR eligibility gate (including its mention in CCDD-22); earlier transition column headings; G-100 as a measure of signing ability; the Effective field on sheet page 1. The §8.3 recurring organizations proposal was not transferred.

### DESIGN-NOTES references (152 identified)

114 controlling references replaced, with provenance kept. 38 retained as history or records: 21 historical notes, 3 history dossier source lists, 14 register entries. Replacing a reference does not establish source parity: matching numbers were not treated as parity, and source notes, the occupational roster and excluded tables remain uncompared or excluded.

### Open findings and outstanding dependencies

| ID | Finding |
|---|---|
| AR-01 | No language assessment standard (assessor, evidence, pass criteria, use of a roll). |
| AR-02 | G-099: confirm it covers both spoken interpretation and written translation, and whether a level earned in one applies to the other. |
| AR-03 | Rating required while training toward G-099 or G-100 levels III–V before assessment is unstated. |
| AR-04 | Whether supporting-prerequisite equivalency may satisfy a language rating; treatment of levels already recorded without ratings. |
| AR-05 | G-100 has no individual assessment record, resource summary, practice line or occupation grant. |
| AR-06 | O-283 practice line describes translating texts, while interpretation needs spoken modalities. |
| AR-07 | CCDD-22 says G-063 requires mechanical troubleshooting; the roster lists G-062 Small engine maintenance. |
| AR-08 | Source F-notes and the §2.2 roster not compared line by line; some source equipment and combat tables excluded; full parity of §§7.1–8.4 not verified. |
| AR-09 | Controlling specifications not fully in this repository: SKILL-NOTES (individual records), MANUAL-CHARTS, OCCUPATION-PACKAGES, CAREER-INDEX, TRAINING-PROGRESSION-REVISION-2026-11-26, OPEN-LEARNING-TRAINING-RULES-2026-11-26, Block completion reviews and the 2026-12-02 to 03 owner decision log, individual competency assessments (PP-006). |
| AR-10 | World indicator 0–6 descriptive scale remains Proposed. |

## Consolidated authority corrections (2026-12-13)

Baseline `7a41efb`. Migration is **not** declared complete. Phase 2 validation and the completeness audit have not begun.

| Decision | Applied in | State |
|---|---|---|
| D1 language assessment | Character Creation F07B; Optional Rules | Implemented; numbers still provisional |
| D2 G-099 applications | Competencies; Advancement and Training; Character Sheets specification | Implemented; second-application accounting open (AR-11) |
| D3 professional language prerequisites | Competencies | Implemented |
| D4 G-100 | Competencies; Advancement and Training | Existing standards recorded; new wording Proposed (AR-05) |
| D5 O-283 practice example | Advancement and Training | Implemented |
| D6 G-063 prerequisite | Competencies note only | **Not implemented.** The original SKILL-NOTES row has not been verified; reading it was blocked by the session's access control. Roster unchanged (AR-07) |

Also: the G-063 reverse index entry now identifies O-149, and the duplicate upload `Blackbox Character Sheet Rev5 all pages.docx` was removed after confirming it was byte-identical to `Blackbox_Character_Sheet_Rev5_Template.docx`, which is retained.

### Status of findings

| ID | Status |
|---|---|
| AR-01 | Closed by D1. |
| AR-02 | Coverage and carry-over closed by D2; accounting moved to AR-11. |
| AR-03, AR-04 | Closed by D3. |
| AR-05 | Open: G-100 level descriptions, assessment criteria, training, resources, practice example and occupational applicability are Proposed. No occupation grants it. |
| AR-06 | Closed by D5. |
| AR-07 | Open: replacement approved subject to source verification. |
| AR-08, AR-09, AR-10 | Open. |
| AR-11 | New, open: hours and overlap, CDR and creation PCP for a second G-099 application. |
| AR-12 | New, open: the Occupations reverse index disagrees with the roster baselines in 326 of 550 entries (245 omit a granting occupation; 163 list an occupation whose baseline does not grant it; some entries do both). Only the G-063 entry was corrected. For example, O-149 grants G-062 but the G-062 entry omits it. |

Also still open: missing controlling specifications; unverified source parity; PP-006 assessment records; missing resource summaries; provisional language calibration and playtesting; provisional Resolve calibration; credential procedures; adaptation transition examples.

## D6 resolution and Phase 1 follow-up (2026-12-13)

Baseline `1880db5`. This section supersedes the D6, AR-05, AR-07 and AR-12 entries in "Consolidated authority corrections". Migration is **not** declared complete.

### G-063 prerequisite (AR-07)

| Item | Record |
|---|---|
| Source conflict | `Mechanics/Characters/SKILL-NOTES.md` (commit `c7802a9`, blob `ae0330117c089369f6b0dc60b603da24bf483277`), row at about line 911, requires G-062 Small engine maintenance. CCDD-22 (`Development/DESIGN-NOTES.md`, same commit, blob `e6530996cc1ce96d8a65fa3802650baa477e73e5`) corrects G-063 to require mechanical troubleshooting. |
| Verification | The SKILL-NOTES row was verified by Atlas and reported by the author. It was not independently re-read during this implementation. The CCDD-22 wording had been read under the earlier authorization. |
| Author resolution | Adopt the CCDD-22 correction. |
| Implementation | The Competencies roster requires G-064 (I/I/II/III/IV by target level). G-062 is recommended learning only. |
| Preserved | ID, name, governing skill, complexity, level progression, earned levels, training credit, CDR, occupational awards (O-149 keeps G-062 I) and the O-149 reverse index entry. |
| Disposition | **AR-07 closed:** conflict recorded, source verified, author decision applied, roster and dependent references checked. |

### G-100 (AR-05)

The five level descriptions are author-approved as **provisional playtest standards**. Assessment cases and criteria, training requirements, resources, the practice example and occupational access remain Proposed. No occupational grant was added. **AR-05 stays open** for those items.

### Reverse-index integrity (AR-12)

**Substantive data-integrity finding, open.** 326 of 550 entries disagree with the occupational roster baselines. It requires a complete roster-to-index reconciliation; no further entries were corrected.

### G-099 second application (AR-11)

**Open.** Training hours, overlapping credit, CDR and creation PCP need separate mechanical review and author decisions.

### Dependency noted during D6 checks

G-064 has no individual resource summary (already listed under Resource exceptions in [Competency Assessment Approval](../../Rules%20and%20Mechanics/Competency%20Assessment%20Approval.md)). G-063 now depends on G-064, but that file's list of records whose prerequisite chain reaches a missing summary does not include G-063. The list was not edited. This stays under the open finding for missing resource summaries; a missing summary alone does not invalidate an independently evidenced gate.

## Phase 1 completion (2026-12-13)

Baseline `77d2f45`. Migration is **not** declared complete. Phase 2 has not begun.

### P1-A: occupational reverse index (AR-12)

Authority used: the `Qualified baseline` line of all 352 occupations (1,370 grants) and the two O-002 specialization options (P-014, P-015). All 1,023 occupation practice rows in Advancement and Training agree with those baselines. Career targets and family discovery associations confer no grant.

| Measure | Before | After |
|---|---:|---:|
| Entries out of step with the grants | 323 | 0 |
| Missing occupation-competency pairs | 553 | 0 |
| Pairs with no grant behind them | 1,342 | 0 |
| Duplicates within an entry | 0 | 0 |
| Entries marked Unassigned | 317 (138 wrongly) | 185 |
| Pairs in the index | 2,161 | 1,372 |

The earlier figure of 326 entries counted the two specialization options as errors and predates the G-063 correction. Occupation entries, grants, levels and career targets were not edited. Removed pairs can be read from `77d2f45`. **AR-12 closed.**

### New finding

| ID | Finding |
|---|---|
| AR-13 | Open: 443 granted occupation-competency pairs (161 competencies) have an occupation family that the separate family-level Career discovery index does not list for that competency. That index is a search recommendation from CAREER-INDEX and confers no grant; it was not edited. |

### P1-B: competency supporting records (PP-006)

| Record | Present | Missing | State |
|---|---:|---:|---|
| Roster entry and level table (shared by complexity) | 550 | 0 | Complete |
| Resource summary | 310 | 240 (G-100 has a Proposed row only) | Open |
| Individual assessment record | 0 | 550 | Open |
| Practice links for baseline grants | 1,023 | 347 | Open |
| Adaptation scenarios | 287 recorded retained | 65 recorded excluded | Open; counts carried from the 2026-12-11 check |

- G-063: resource summary and O-149 practice link present; individual assessment record absent. Its prerequisite G-064 has no resource summary.
- G-064: resource summary, practice links and individual assessment record absent.
- Of 363 competencies granted by occupations, 53 lack a resource summary.
- The dependency list in Competency Assessment Approval now has 18 entries (G-063 added).
- No new material was recovered or drafted. The source holds these records, but the earlier full-file transfer was blocked by content screening, and no further source read is currently authorized. **PP-006 stays open.**

## Phase 1 finding status and author decision package (2026-12-13)

Baseline `ee97a7a` (includes the owner's Anti-Hamster Protocol). This section is the current status of open findings; earlier sections remain as history. Phase 1 is **not** closed. Closure needs explicit author approval. Phase 2 has not begun.

### Progress accounting

Scope of count: identifiers PP-001–029, AR-01–13 and AD-1–6, using the PP entry where a PA, CD or N item repeats it. Baseline is `7a41efb`, where this remediation assignment began.

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 30 | PP-006–008, 012–016, 018–022, 024, 026, 028, 029; AR-01–10; AD-1, 2, 6 |
| Existing findings resolved | 7 | PP-007, AR-01, 02, 03, 04, 06, 07 |
| New unique findings | 3 | AR-11 (split from AR-02), AR-12 (resolved), AR-13 |
| Reopened | 0 | None |
| Open at the end | 25 | Listed below |
| Net reduction | 5 | |

AD-3, AD-4 and AD-5 are counted through PP-016, PP-022 and PP-018. Closure evidence: PP-007, the mandatory sentence and historical note in [Advancement and Training](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md) no longer state an eligibility gate; AR-01–04 and 06, the D1–D5 decisions under "Consolidated authority corrections"; AR-07, D6 section; AR-12, P1-A section.

### Open findings

| ID | Source | Required correction | Acceptance criteria | Status |
|---|---|---|---|---|
| PP-006 | Competencies; Competency Assessment Approval | 550 assessment records, 240 resource summaries (G-100 Proposed only) | Every ID has both, from permitted authority or approved authorship | Blocked: Q1, D7 |
| PP-008 | Human Playtest; Injuries and Recovery | A2.2 and GM-02 handoff | Scripted sequence runs from vault text | Blocked: Q1 |
| PP-012 | Human Playtest timing | Observed session lengths | Timed human play | Playtest pending |
| PP-013 | Crafting | 45 package references | Quantity or approved hold for each | D8 |
| PP-014 | Crafting, CO-BP-045 | Output definition | Both outputs defined, or hold approved | D8 |
| PP-015 | Construction | Crew with no qualifying lead | Explicit ruling | D9 |
| PP-016 | Construction takeoffs | Missing bills of materials | Approved bill for each affected assembly, or GM-priced by rule | D9 |
| PP-018 | Property and Facilities | Maintenance threshold calibration | Ruling or recorded playtest result | D10 |
| PP-019 | Property and Facilities | RF-51, 52, 55 | Utility output and competency mapping decided | D10 |
| PP-020 | Property and Facilities | RF-56–61, 63, 65–68 review | Each decided or confirmed provisional | D10 |
| PP-021 | Agriculture, RF-89, RF-92 | None proposed: GM adjudication from campaign facts | Author confirms this is complete | D10 |
| PP-022 | Agriculture, RF-94 | Activity shares and timing within quarters | Supported area computable for every case | D11 |
| PP-024 | Disease | Twelve profiles and community clocks are Proposed | Adopted as playtest standard, or out of Phase 1 scope | D6 |
| PP-026 / AR-10 | World Simulation | 0–6 indicator scale is Proposed | Adopted or rejected | D6 |
| PP-028 | Character Sheets and publication aids | Deferred publication work | Author confirms outside Phase 1 | D12 |
| PP-029 | Migration exclusions | Withheld and excluded material | Recovered, re-authored or accepted as permanent exclusions | Blocked: Q1, D7 |
| AR-05 | Competencies, G-100 | Remaining Proposed items | Each approved or replaced | D2 |
| AR-08 | Source parity | Line-by-line comparison | Comparison recorded, or author waives it for Phase 1 | Blocked: Q1 |
| AR-09 | Controlling specifications outside the vault | Recover or replace | Vault is self-sufficient for each rule | Blocked: Q1 |
| AR-11 | Competencies, G-099 | Second-application rules | Questions D1a–D1f answered and applied | D1 |
| AR-13 | Occupations family discovery index | 443 pairs, 161 competencies not listed | Author says whether the index must cover grants | D13 |
| AD-1 | Assessment authority | Who authors missing assessments | Ruling | D7 |
| AD-2 | Crop and seed conventions, D8 recipe | Supporting data or hold | Ruling | D8 |
| AD-6 | Legacy revisions, audience fields, holds, market assumptions | Authority ruling | Ruling | D12 |

### Author decision package

Recommendations are **not adopted**. Answering "accept all recommendations" is enough, with any exceptions named.

**D1. G-099 second application (AR-11)**

| Item | Question | Recommendation | Alternative |
|---|---|---|---|
| D1a Hours | Hours per level for the second application | The same complexity 2 table (8/16/32/64/128); a scoped equivalency assessment may satisfy a level only for what it demonstrates | Half hours |
| D1b Overlap | What counts as overlapping learning | An hour is credited once, to one application | GM apportions shared hours |
| D1c CDR | CDR for the second application | CDR once per level of G-099, at the higher of the two applications | Separate CDR per application |
| D1d Creation PCP | Buying the second application at creation | Not at creation; acquired through play | Charge c×[M(L)−M(O)] again, with O = 0 |
| D1e Progression | Level sequence and assessment | Each application advances I–V and is assessed separately; a career target applies to the granted application | One shared level with a second assessment |
| D1f Language pair | Recording | Record application, pair and direction; the level covers any pair that meets the minimum ratings | Each new pair needs its own assessment |

**D2. G-100 (AR-05).** Recommendation: adopt the Proposed assessment criteria, training requirements, resources and practice example in the [G-100 supporting record](../../Rules%20and%20Mechanics/Competencies.md#g-100-supporting-record) as provisional playtest standards, with the assessment cases; allow O-275 and O-283 to pursue G-100 with no grant.

**D3. Credentials.** The [professional credential rule](../../Rules%20and%20Mechanics/Advancement%20and%20Training.md) gives record fields and GM-determined institutional requirements, with no time, cost, renewal or revocation procedure. Recommendation: accept GM determination as the complete rule. Alternative: request a procedure.

**D4. Language calibration.** Ratings, ceilings, hours and assessment are all stated. Recommendation: keep them provisional, playtest required, and treat them as mechanically complete.

**D5. Resolve.** [F28A](../../Rules%20and%20Mechanics/Optional%20Rules.md) section 5 states pool, refresh, earning, spends and Team Resolve, all Proposed. Recommendation: adopt them as provisional playtest values; the module stays off in every preset.

**D6. Other Proposed material (PP-024, PP-026).** Recommendation: adopt the 0–6 indicator scale as a provisional playtest standard; keep disease profile parameters Proposed and optional, outside Phase 1 completion.

**D7. Missing assessments and resource summaries (PP-006, PP-029, AD-1).** Source recovery under Q1 comes first. For what cannot be recovered, recommendation: authorize new tabletop authorship, labelled Proposed, in a separate assignment. Excluded sensitive material stays excluded and is replaced only by abstract game records.

**D8. Food and crafting packages (PP-013, PP-014, AD-2).** Recommendation: hold unverified seed packets and the CO-BP-045 output as non-transferable, and accept the hold as the rule until supporting data exists.

**D9. Construction (PP-015, PP-016).** Recommendation: no qualifying lead means the affected work cannot start; missing bills are set by the GM from actual quantities and recorded on the project.

**D10. Property and agriculture review flags (PP-018–021).** Recommendation: keep current values as provisional, playtest required, and confirm GM adjudication for RF-89 and RF-92.

**D11. Seasonal timing (PP-022).** Recommendation: the player declares each activity's days per quarter before the quarter starts; the existing four ceilings and D-94A apply; no new penalty.

**D12. Publication and legacy items (PP-028, AD-6).** Recommendation: record publication aids and physical validation as outside Phase 1; keep the restrictive disclosure boundary on disputed fields.

**D13. Career discovery index (AR-13).** Recommendation: state that it is a search aid combined with the occupation reverse index, and leave it unedited.

### Q1. One source authorization request (AR-08, AR-09, PP-006, PP-008, PP-029)

Repository `Stormchyld2/Blackbox-Protocol`, revision `c7802a998b21f92d883dadb69f96e56fb7d1db89`, read only. Purpose: recover controlling tabletop text and compare it with the vault. No source modification. Excluded sensitive material is not transferred.

| Path | Purpose |
|---|---|
| `Mechanics/Characters/SKILL-NOTES.md` | Individual assessment records, resource summaries, roster parity |
| `Mechanics/Characters/OCCUPATION-PACKAGES.md` | Grant and package parity |
| `Mechanics/Characters/CAREER-INDEX.md` | Family discovery parity (AR-13) |
| `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md` | Hour and level parity |
| `Development/DESIGN-NOTES.md` | Roster §2.2 and F-note comparison |
| `Resources/Reference/MANUAL-CHARTS.md` | Table parity |
| `Rules/Characters/F09B-General-Skill-Examples.md` | PP-029 F09B rows, subject to screening |

Not yet located, so no path is requested: `OPEN-LEARNING-TRAINING-RULES-2026-11-26`, Block completion reviews and the 2026-12-02 to 03 decision log. Authorizing a directory listing of that revision would locate them. An earlier session control blocked a read of `SKILL-NOTES.md`; if it blocks again, the author can add the files to this repository instead.

### Character sheet desk check

Rev5 pages 1–5 were compared with the vault on 2026-12-13: skills and governing attributes, derived formulas, slot bases, CDR thresholds, retraining limits, load bands, Athletics bonus, deprivation thresholds, starting funds and language ceilings. No mechanical discrepancy was found. No sheet image was edited. Print fit and human use were not tested.

## Phase 1 remediation under author decisions D1–D13 and Q1 (2026-12-13)

Current finding status. Earlier sections remain as history. Phase 1 is **not** closed and needs explicit author approval. Phase 2 has not begun.

### Progress accounting

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 25 | PP-006, 008, 012–016, 018–022, 024, 026, 028, 029; AR-05, 08–11, 13; AD-1, 2, 6 |
| Resolved | 23 | PP-006, 008, 012–016, 018–022, 024, 026, 028; AR-05, 09, 10, 11, 13; AD-1, 2, 6 |
| New unique findings | 1 | AR-14 |
| Reopened | 0 | None |
| Open at the end | 3 | PP-029, AR-08, AR-14 |
| Net reduction | 22 | |

PP-028 is resolved by author disposition (D12): the publication work is deferred, not performed. PP-012 is removed from Phase 1 by the owner directive in AGENTS.md (commit `8a2b408`): human playtesting and observed timings are the owner's later responsibility. No timing was observed and no human validation is claimed.

### Measured before and after

| Category | Before | After | Status of added material |
|---|---:|---:|---|
| Competency resource summaries (of 550) | 310 | 550 | 239 recovered; G-100 accepted under D2 |
| Individual assessment records (of 550) | 0 | 550 | 549 recovered family-based drafts; G-100 under D2; playtest required |
| Occupational practice links (of 1,370 grants) | 1,023 | 1,370 | 347 Proposed |
| Occupational adaptation examples (of 352) | 287 | 352 | 65 Proposed |
| Missing family discovery associations | 239 | 0 | 161 competencies; no award changed |
| General skills with example difficulties (of 30) | 0 | 30 | Proposed, with six worked checks |
| Scripted playtest scene A2.2 | missing | present | Proposed replacement, not run |

### Closure evidence

| ID | Evidence |
|---|---|
| PP-006, AD-1 | Resource appendix in Advancement and Training and "Individual assessment records" in Competency Assessment Approval each hold all 550 IDs |
| PP-008 | Human Playtest A2.2 replacement cites sections present in this vault; GM-02 is not required |
| PP-012 | Owner directive, `8a2b408`; earlier planned-minute estimates are preserved as estimates |
| PP-013, PP-014, AD-2 | Crafting: non-transferable hold with stated effect on play; 45 package rows and CO-BP-045 (D8). No quantity invented |
| PP-015, PP-016 | Construction, "Author rulings D9" |
| PP-018, PP-019, PP-020 | Property and Facilities, "Author ruling D10" |
| PP-021, PP-022 | Agriculture, section 17: seller stock, competing claims, quarterly declaration (D10, D11) |
| PP-024 | Disease, "Completing the clock"; parameters stay optional and provisional (D6) |
| PP-026, AR-10 | World Simulation: 0–6 scale provisional (D6) |
| PP-028, AD-6 | D12 disposition; no disclosure field changed |
| AR-05 | Competencies, G-100 supporting record (D2) |
| AR-09 | Listed specifications read at `c7802a9` under Q1: tabletop rules already present or now recovered; decision log and Block reviews hold status and software decisions |
| AR-11 | Competencies, G-099 second application (D1) |
| AR-13 | Occupations career discovery index lists every granting family (D13) |

Also applied: D3 credential procedure (Advancement and Training §4), D4 language status, D5 Resolve status.

### Source parity recorded under Q1

| Compared | Result |
|---|---|
| SKILL-NOTES, 550 records | Skill and complexity identical; approved differences in G-100 title and G-063, G-099, G-100 prerequisites; 311 previously present resource rows matched |
| DESIGN-NOTES §2.2 roster | 352 of 352, no difference |
| OCCUPATION-PACKAGES, 352 profiles | Family, grants, career targets, CDR and allocation lines identical |
| CAREER-INDEX, 550 rows | Only the G-100 title differs |
| Training progression and open-learning files | Text present in Advancement and Training |
| MANUAL-CHARTS | No table or modifier found missing |
| DESIGN-NOTES §§7.1–8.4 | Selected values checked and found; not a clause-by-clause comparison |

### Open findings

| ID | Required correction | Acceptance criteria | Status |
|---|---|---|---|
| PP-029 | Remaining exclusions: partial F12, F12A–C and F15A extracts; withheld product and supplier IDs; retailer planning; EQ-146 variants; 12 equipment and 111 channel visibility differences; revision citations | Author accepts them as permanent Phase 1 exclusions, or authorizes named sources | Author decision. Their sources were outside Q1 |
| AR-08 | Clause-by-clause comparison of DESIGN-NOTES notes outside the structured data | Comparison recorded, or author waives it for Phase 1 | Author decision. Wording differs widely, so automated matching cannot settle it |
| AR-14 | Rev5 page 1 still labels Resolve "Proposed" | Label reads provisional, or author accepts the difference | Author decision; sheet layout is frozen |

### Character sheet revalidation

Rules changed under D1–D13 were checked against the sheet specification. No attribute, formula, threshold or page layout changed. Credential recording is noted in Character Sheets. The only difference found is AR-14. The sheet image was not edited or print-tested.

## Phase 1 final findings: PP-029, AR-08 and AR-14 (2026-12-13)

Current finding status. Earlier sections remain as history. Phase 1 is **not** closed and needs explicit author approval. Phase 2 has not begun.

### Progress accounting

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 3 | PP-029, AR-08, AR-14 |
| Resolved | 4 | PP-029, AR-08, AR-14, AR-15 |
| New unique findings | 1 | AR-15 (assessment families that did not fit their competency) |
| Reopened | 0 | None |
| Open at the end | 0 | None |
| Net reduction | 3 | |

### Closure evidence

| ID | Evidence |
|---|---|
| AR-14 | Rev5 page 1 Resolve label reads "Provisional"; only that image area changed |
| AR-08 | Comparison method and corrections below |
| PP-029 | Exclusion classification and stand-ins below |
| AR-15 | Seventeen records reassigned as Proposed in Competency Assessment Approval; eight matching resource entries and fourteen Proposed practice rows brought into line |

### AR-08: DESIGN-NOTES comparison

Source: `Development/DESIGN-NOTES.md` at `c7802a9`. The roster table (lines 386–1034) was compared earlier and not repeated. The rest was split into 2,521 clauses. A script matched 369 by shared four-word sequences (75% or more); those are software matches, and the inexact ones containing numbers were also read. The other 2,152 were read, and the rules they name were checked against the vault. History, software, publication plans and superseded proposals were not carried over.

Corrected: transition Character Development Plan and daily training-time guidance (Advancement and Training); one primary occupational advantage and its five types, and creation of a transitional or replacement character (Character Creation); class harm profiles (Combat); four retired damage-die entries converted to harm profiles (Core Inventory). Superseded rules were not restored.

### PP-029: exclusion classification

| Exclusion | Classification | How play works without it |
|---|---|---|
| Software, application design, implementation | Permanent | Paper procedures only |
| Retailer planning targets and department guidance | Permanent | Catalogue and market rules stand |
| Operational weapon, security and intrusion detail; per-model firearm statistics | Permanent | Class harm profiles; Proposed range, ammunition, area and collision rules (Combat) |
| F12A per-class range modifiers and other approved table values | Not transferred | Approved bow ruling and class profiles, plus Proposed stand-ins; no approved value replaced |
| F15A–C detailed grades and procedures | Permanent for operational detail | Proposed barrier, intrusion and operation procedures (Investigation) |
| F12C task examples | Permanent | Group procedures already present |
| Withheld product, listing and supplier IDs | Permanent | Catalogue rows and market rules stand |
| Kit items with no catalogue row | Required; resolved | Mass and price derived from kit totals (Inventory Rules). EQ-082 has no recorded name and has a Proposed handling |
| Unresolved package contents and barter holds | Unresolved source data | Stated non-transferable hold; held barter needs an explicit agreed exchange |
| Price and channel visibility differences | Not a rules gap | Proposed: GM-private until learned |
| EQ-146 variants; revision citations | Not a rules gap | Both records kept; citations are provenance |

MC-08 table 1 and MC-11 section 5 were found already present.

### Closure checks

- Assessment records: 550 of 550 present, with unique titles and focus lines. They are shared evidence families (25) applied to each competency's title and focus, with the GM setting tolerances before the assessment. They are not individually scripted scenarios.
- Proposed records: 347 practice links, 65 adaptation examples and playtest scene A2.2 have their required fields.
- Package holds: each held package states its effect on play.
- Internal links and whitespace checks pass. No human playtest was performed.

## Phase 1 targeted remediation and author dispositions (2026-12-13)

Current finding status. Earlier sections remain as history; where they say the F12A values were not transferred or EQ-082 has no name, this section supersedes them. Phase 1 is **not** closed and needs explicit author approval. Phase 2 has not begun.

The author withheld closure and authorized a read-only review of `Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md` in `Stormchyld2/Blackbox-Protocol` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. No other source file was read for this remediation, and the source was not modified.

### Progress accounting

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 0 | |
| Reopened | 1 | PP-029: author directive (approved F12A values and the EQ-082 identity) |
| Resolved | 1 | PP-029 |
| New unique findings | 1 | AR-16 |
| Open at the end | 1 | AR-16, awaiting author decision |
| Net change | +1 | |

### F12A reconciliation

| Earlier Proposed rule | Disposition |
|---|---|
| Class harm table | Replaced by the approved table, which also covers thrown, SMG, PDW, light rifle, chainsaw and named entries |
| Near +0, far −20 for unstated ranged weapons | Replaced by approved range bands by class |
| Standard does not count ammunition | Replaced: approved rule is one abstract use per firing encounter |
| Replenishing takes a main action | Replaced by approved loads and reload costs by feed |
| Lower of two armor ratings | Replaced by approved armor table; EQ-096 is 1 |
| Area effects and vehicle collision | Retained as Proposed; F12A has no equivalent. See AR-16 |

Also recorded: FW-001 to FW-024 class, profile, loads, feed and tags (checked row by row against the source), range bands, heavy weapons and armor coverage. Source analytical figures, test references and operational wording were not transferred. Suppress resolution (main action, no roll) is Proposed: F12A states its load cost and area only.

**EQ-082:** Binoculars. Verified from the vault: the Criminal family package lists Binoculars as its only extra where the matching kit records list only EQ-082, and the Outdoorsman package lists Binoculars and Tent against EQ-082 and EQ-068.

### Author dispositions

- Seventeen assessment reassignments: accepted as Proposed. Shared assessment patterns accepted where they give meaningful competency-specific fictional criteria.
- Newly authored Proposed procedures with no approved equivalent: retained where mechanically complete (barrier, intrusion, operation; EQ-082 handling no longer needed).
- DESIGN-NOTES comparison method: accepted.
- Rev5 Resolve label correction: accepted.

### Open

| ID | Finding | Decision needed |
|---|---|---|
| AR-16 | `F12B-Conditions-Area-Effects-and-Vehicles.md` is recorded as holding an approved area-effect rule, and its omitted sections may cover collisions. It was outside this authorization, so the two Proposed rules above are unreconciled | Authorize a read of F12B at the pinned revision, or accept the two Proposed rules |

Verification covered the changed files only: internal links, whitespace and the weapon table comparison. No human playtest was performed.

## Phase 1 AR-16: F12B reconciliation (2026-12-13)

Current finding status. Earlier sections remain as history. Phase 1 is **not** closed and needs explicit author approval. Phase 2 has not begun.

The author authorized a read-only review of `F12B-Conditions-Area-Effects-and-Vehicles.md` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`; its path there is `Rules/Combat-and-Health/`. No other source file was read and the source was not modified.

### Progress accounting

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 1 | AR-16 |
| Resolved | 1 | AR-16 |
| New unique findings | 1 | AR-17 |
| Reopened | 0 | None |
| Open at the end | 1 | AR-17 |
| Net reduction | 0 | |

### AR-16 evidence

| Earlier Proposed rule | Disposition |
|---|---|
| Area effects: DEX evasion success avoids | Replaced by the approved one-roll procedure, evasion ladder, distance falloff, cover, armor, riders and effect classes |
| Vehicle collision: occupants use their own armor | Replaced by the approved collision procedure; worn armor does not mitigate |

Also recorded: weapon-linked conditions, shooting from a vehicle, attacking a vehicle and ramming. Conditions, vehicle records, driving and Hull states already matched the source. Balance figures, test references and the judgment register were not transferred. The source states that explosive entries are abstract game classes with no construction or deployment detail.

**Suppress check.** The Proposed resolution agrees with the approved Suppressed condition (F12B), its load cost and area (F12A), the one-main-action economy and the unlisted-action rule (F11A). No conflict was found with those.

### Open

| ID | Finding | Decision needed |
|---|---|---|
| AR-17 | F12A refers to an existing "F12 Suppress" rule. That rule is in `F12-Combat.md`, is not in this vault and was outside this authorization, so the Proposed resolution cannot be confirmed as having no approved equivalent | Authorize a read of the Suppress passage in `Rules/Combat-and-Health/F12-Combat.md`, or accept the Proposed resolution |

Verification: internal links, whitespace and a line comparison of the transferred F12B text. No human playtest was performed.

## Phase 1 AR-17: F12 Suppress reconciliation and final dispositions (2026-12-13)

Current finding status. Earlier sections remain as history. Phase 2 has not begun.

The author authorized a read-only review of the Suppress passage in `Rules/Combat-and-Health/F12-Combat.md` at `c7802a998b21f92d883dadb69f96e56fb7d1db89`. The text search used to locate it also displayed the adjacent Press, harm and companion-number paragraphs; nothing from them was transferred. The source was not modified.

### Progress accounting

| Measure | Count | Identifiers |
|---|---:|---|
| Open at the start | 1 | AR-17 |
| Resolved | 1 | AR-17 |
| New unique findings | 0 | |
| Reopened | 0 | None |
| Open at the end | 0 | None |
| Net reduction | 1 | |

### AR-17 evidence

The Proposed resolution (no roll) is replaced by the approved F12 rule: one Firearms D100 check, then −10 to attacks in the area until the shooter's next turn. Checked against F12A areas and loads, the F12B Suppressed condition, the F11 one-main-action economy and NPC Group pinning.

**Load cost precedence.** F12 says an earlier automatic free-attack and fixed six-load draft is not adopted. F12A, approved by Jason on 2026-11-30 as drafted, assigns itself the ammunition numbers and lists Suppress at 6 loads in judgment call 6, which notes the figure previously appeared only in validation scenarios. The vault applies F12A's 6 loads. The free attack stays not adopted.

### F12B comparison differences

| Difference | Disposition |
|---|---|
| Balance paragraph not transferred | Now recorded as a table; unarmored and armor 2 figures reproduced by enumeration |
| Vehicle introductory sentence had been reworded by the agent, without author authority | Source wording restored; only the file path became a vault link |

### Author dispositions

The previously disclosed, mechanically complete Proposed records are accepted. Their approval status is unchanged; they remain Proposed and require playtest. Human playtesting is not a closure criterion.

### Closure position

No Phase 1 finding is open. No blocker is known. Phase 1 is ready for the author's formal closure and is not closed until the author approves it.

## Phase 1 formal closure (2026-12-13)

**Phase 1 (migration and remediation) is closed** under the author's conditional authorization of 2026-12-13.

### Source precedence determination

| Item | Record |
|---|---|
| Controlling authority | F12A, Weapons, Ranges and Armor: Suppress costs 6 loads (judgment call 6) |
| Superseded provision | F12 Combat: "The earlier automatic free-attack and fixed six-load draft is not adopted", as to the six-load cost only |
| Not changed | The automatic free attack stays not adopted |
| Approval history | F12A approved by Jason 2026-11-30 as drafted, including its judgment calls; precedence determination approved by the author 2026-12-13 |
| Rationale | F12A is the later explicitly approved specification, owns the ammunition numbers and states the Suppress cost expressly |
| Source repository | Unchanged; read only, at `c7802a998b21f92d883dadb69f96e56fb7d1db89` |

### Closure verification (corrected material only)

| Check | Result |
|---|---|
| Active rules stating a Suppress load cost | One: Combat, at 6. No active rule states another value |
| Dependencies | Suppressed condition (F12B), one main action, ammunition and reload tables, unlisted-action rule (F11A): consistent; unchanged |
| Status notes made false by completed work | Corrected in README, Skills and Occupations |
| Open Phase 1 findings | None |
| Known canonical contradictions | None specific on record. See the note below |
| Proposed records | Classifications unchanged |
| Internal links, whitespace, record counts | Pass; 550 assessments, 550 resource rows, 1,370 practice links, 352 adaptations |

Other migration-time file banners ("migration draft", "final reconciliation remains pending", "not compared line by line") are superseded by this closure as to migration status only. They do not change any approval or playtest status.

**Note on older history entries.** Migration notes of 2026-12-12 mention further editorial comparison of history and setting material (overlapping GE03 accounts, name screening, corporate family continuity). They carry no Phase 1 finding ID, name no specific conflicting pair here, and have stated precedence (overlapping accounts are variants; dedicated histories and the GM Secret History have narrative priority). They were not re-audited.

Human playtesting and physical print testing are outside scope and are not closure criteria. Phase 2 has not begun.

Closure commit: `08016bd9448e814f6d7bcb5135a8fc57899a8203`. [Phase 2 entry evidence](../Audit%20and%20Verification/Phase%202%20Execution%20Record.md#phase-2-entry-evidence).

## Phase 2 findings and decision register

Maintained during Phase 2 execution (authorized 2026-12-13). This is the single Phase 2 findings and decision register. Phase 2 is not closed.

### Findings

| ID | WP | Severity | Deficiency and source | Correction and acceptance | Status | Evidence |
|---|---|---|---|---|---|---|
| P2-001 | 1 | Low | Resolution pointed to three sections as pending (3.2, item 4.4, item 7.4) although the mechanics exist elsewhere | Point to the owning files; no pending pointer remains | Resolved | Resolution R01, R05, R02 |
| P2-002 | 1 | Medium | R03 stated no universal modifier cap without pointing to the approved Standard-preset penalty cap in Combat | Cross-reference the cap from R03 | Resolved | Resolution R03 |
| P2-003 | 2 | Medium | Secondary background 10/5/5 split did not say how the three skills are chosen; the rule appeared only on the era pregens | State it in the controlling creation rule | Resolved | Character Creation, canonical reconciliation |
| P2-004 | 2 | Low | Pregen Callum Reid listed G-027 under Survival; the catalogue governs it by Search | Match the catalogue; totals unchanged | Resolved | Pregenerated Characters |
| P2-005 | 3 | Medium | Competencies introduction said prerequisites, complexity, assessment and mapping remain pending although all are present | State the completed, checked position; keep classifications | Resolved | Competencies introduction |
| P2-006 | 3 | Low | MC-07 said adaptation mechanics await an audit, contradicting the complete F10 procedure | Remove the stale pending statement | Resolved | Advancement and Training MC-07 |
| P2-007 | 4 | Low | F17A worked example gave 63 lb 5 oz by scaling a rounded capacity, against its own round-once rule | 63 lb 6 oz, 94.8 percent | Resolved | Inventory Rules F17A section 5 |
| P2-008 | 4 | Medium | No-movement line cited C although section 4 moves every threshold to the Athletics-adjusted capacity | Cite C prime | Resolved | Inventory Rules F17A section 2 note 2 |
| P2-009 | 4 | Medium | No procedure for load when a carried item has no listed mass (Dead Zone local goods sold by count or volume) | State how mass is recorded, following the EQ-118 handling; labelled Proposed | Resolved | Inventory Rules F17A section 2 |
| P2-010 | 5 | Medium | Attacking a vehicle gave difficulty at near and far but none at engaged range | Engaged uses the near value (+10), labelled Proposed | Resolved | Combat F12B section 4 |
| P2-011 | 6 | Medium | GM-10 scarcity table and checkout addendum still gave x2 to x5 and x5 to x20 Signal Lost ranges, conflicting with the approved five market states (DR-20) | GM sheet shows the F18C states; old ranges marked superseded | Resolved | Economics and Trade GM-10 and addendum |
| P2-012 | 6 | Low | F18 sent readers to F18B for category limits and merchant rate, which are in F18C; three F18B and F18C links and one F22G link pointed to files that do not exist in the vault | Point to the in-file sections | Resolved | Economics and Trade; Property and Facilities |
| P2-013 | 7 | Medium | GM construction table still printed crews of 6, 12 and 30, superseded by the ladder (RF-47) | Show ladder crews 4, 8 and 12 to 20 | Resolved | Game Master Rules construction table; Construction 6.5b and 6.5c |
| P2-014 | 7 | Low | Valuation finding said condition 0.65 lowers rent about 11 percent, computed before residential upkeep was removed | State 35 percent for a residence and about 11 percent for the barn | Resolved | Property and Facilities F22G section 4 |
| P2-015 | 7 | Low | Shelter hut annual upkeep shown as 22 hours against the 10 percent rule on 225 hours | 22.5 | Resolved | Construction F22D section 2 |
| P2-016 | 8 | High | Two approved travel speed sets conflicted (25 November miles-per-hour table and F19B); foot, bicycle, road vehicle and boat journeys had two different times | F19B governs where it gives a speed, as F19D and the later approval state; older table kept for other modes | Resolved | Travel and Environment, Core Travel precedence note |
| P2-017 | 8 | Low | Wagon row in the animal table was missing its ID cell, shifting every column | Add the cell | Resolved | Travel and Environment F19A section 5 |
| P2-018 | 8 | Medium | D-04 had no defined interval count, and its two texts disagreed on what treatment does Independent verification — Disease catalogue D-04 line 58 says treatment stops further intervals while §5 line 102 requires up to two further days. | Align both catalogue cells with D-P2-04. Failed attempts continue daily. After success test progress on the first subsequent interval and no progress through both. Neither path stops immediately. | Resolved | Disease section 5  WP8 independent replay at 6a29c47; corrected 58a9dfe |
| P2-019 | 8 | Medium | Seven illness entries gave no result for a successful treatment check | Proposed default: shorten by 1 interval | Resolved | Disease section 5 |
| P2-020 | 8 | Medium | D-08 contagion was Routine (no check) without saying whether that avoids or causes infection | Proposed: exposure in crowded quarters infects | Resolved | Disease section 5 |
| P2-021 | 8 | Low | Household production text still listed seller stock and competing claims as open after the D10 rulings | Point to section 17 | Resolved | Agriculture F20D sections 9 and 10 |
| P2-022 | 9 | Low | Physical security, intrusion and heist text pointed to a security-grade scale and judgment-call sections that do not exist | Remove the stale references | Resolved | Investigation F15A, F15B |
| P2-023 | 9 | Low | Noticed alert state had no defined effect or end; heist preparation had no stated size | Proposed clarification: Noticed definition, return to Quiet, one difficulty step | Resolved | Investigation F15B, F15C |
| P2-024 | 9 | Medium | Legal process clock had no advance rule or completion result, and size was not linked to severity | Proposed legal clock procedure | Resolved | Social Interaction F16A section 4 |
| P2-025 | 9 | Medium | Helper price was undefined for a hirer with no daily earning | Proposed fallback to a comparable recorded wage | Resolved | Factions and Followers F23A section 3 |
| P2-026 | 9 | Low | Faction split, merger and disputed ownership listed as open with no procedure | Proposed single-owner procedure | Resolved | Factions and Followers F23 |
| P2-027 | 9 | Low | Indicator limits and repeated same-instant triggers had no stated outcome | Proposed clamp and once-per-instant rule | Resolved | World Simulation F24 update cycle |
| P2-028 | 10 | Medium | No single statement of each optional module's prerequisites, conflicts and fallback when off Independent verification — F28.9 line 889 disables burden multipliers with F17A off. Travel and Environment F19B line 188 labels its burdened example Standard and applies both speed and stamina penalties. | Mark the worked burden case as load-enabled or give separate Standard results. On a feasible 9 km Steady trail without load detail expect 3 hours and 6 stamina. Enabled burden gives 4 hours and 16 stamina. | Resolved | Optional Rules F28.9  WP10 F28 preset row 257 and F19B §§1–3 and lines 252–253. Keep P2-034 fallback additions.; corrected 58a9dfe |
| P2-029 | 10 | Low | Resolve option B pointed to section 4 but the module is section 5 | Correct the reference | Resolved | Optional Rules F28A section 3 |
| P2-030 | 11 | Low | First-session checklist listed four of the six presets | List all six | Resolved | Campaign Management GM-14 section 1 |
| P2-031 | 11 | Medium | Monthly income ladder gives bands with no way to choose the figure | Proposed: player proposes, GM agrees, recorded | Resolved | Economics and Trade F18A section 0 |
| P2-032 | 11 | Medium | Listed primary allocation called Suggested while creation treats occupational points as mandatory Independent verification — Fixed points pass. Character Creation lines 108 and 278 explicitly allow unlisted alternatives. Occupations lines 19 and 5673 and the final disposition limit the substitution to one listed alternative. | Conform F07 and its acceptance test to D-P2-09 and the later disposition. O-001 listed Surveillance may replace one slot with history and approval. An unlisted skill cannot. Keep the slot weight and all caps. | Resolved | Occupations overview  WP2/11 independent substitution test at 6a29c47; corrected 58a9dfe |
| P2-033 | 4 | Medium | Vehicle cargo had a record field but no value and no procedure for loading | Proposed: GM declares and records capacity | Resolved | Travel and Environment, vehicle record format |
| P2-034 | 10 | Medium | Optional module closure table left a named clock procedure (legal step 5, outbreak) undefined with F23 off, and omitted F11 delay/ready, F13A, minor NPC groups and F15C | Fallbacks completed and four rows added under D-P2-08 | Resolved | Optional Rules closure table; 97e26c7 |
| P2-035 | 9 | Low | Phase 2 legal clock wording omitted the 4-segment minor size and gave no basis for judgment | Sizes 4/6/8 as in the step 5 row; judgment rests on recorded evidence and hearing results | Resolved | Social Interaction, Legal clocks; 97e26c7 |
| P2-036 | 11 | Medium | Phase 2 Walkthroughs lines 10–17, 25–30 and 38–43 omit severe injury and eligible rest from carry records. F13 A-7 (Injuries and Recovery line 55) requires both full HP and seven eligible days. | Carry severity, remaining effects and actual eligible days into the next session. At full HP on days 5 and 2 Dana and C-1 still have 2 and 5 eligible days left respectively. Test day 7 with and without full HP and leave B-2 active until both gates pass. | Resolved | Independent resume test, Phase 2 Execution Record, 6a29c47; corrected 58a9dfe |

Earlier progress before independent verification — 35 findings reported resolved.

**2026-12-14 independent verification of 6a29c47.** Started with 0 open. No corrections made. 32 upheld, 3 reopened, 1 new, 4 open at end (net reduction −4). See [Execution Record](../Audit%20and%20Verification/Phase%202%20Execution%20Record.md). Retest these four exceptions and their immediate dependencies only. Existing author decisions stand. Phase 2 remains open.

### Resolution of independent verification findings (2026-12-13)

Corrections for the four findings raised against `6a29c47` (verification commit `9aef566`). The findings above keep the verifier's text. These are desk checks by the correcting agent, not a second independent verification.

#### P2-018

- **Original deficiency:** D-04 catalogue said treatment stops further intervals; section 5 required up to two more days.
- **Authority:** D-P2-04; F20A section 5.
- **Correction:** Catalogue treatment cell conformed; section 5 states that success never stops the illness at once and later checks change nothing.
- **Scenarios:** Untreated; failed; successful; progress on the first later interval; no progress; second treatment.
- **Results:** Untreated: one interval a day with no natural end. Failure: continues, retry next day. Success: two further days. Progress on the first ends it; with none, it ends after the second. A later success changes nothing.
- **Commit:** `58a9dfe0c2ec4d52f4a2656c55305a09f37a365e`.
- **Disposition:** Resolved.

#### P2-028

- **Original deficiency:** The Standard example applied burden penalties although F28.9 turns them off with F17A off.
- **Authority:** D-P2-08; F28 preset rows for F17A and F19B burden; F19B.
- **Correction:** F19B states when burden is in use; same-route comparison added; long example labelled burden-in-use; F28.9 row and GM quick line agree.
- **Scenarios:** 9 km Steady trail both ways; 26 km example both ways; six presets.
- **Results:** Off: 3 h, stamina 6. In use: 4 h, 16. 26 km: 9 h 40 min and 20 against about 13 h and 52 in planning blocks. Quick Start and Casual: feasibility only. Standard: off unless a burden is declared. Advanced and Simulation: F17A bands. Custom: its selected mode.
- **Commit:** `58a9dfe0c2ec4d52f4a2656c55305a09f37a365e`.
- **Disposition:** Resolved.

#### P2-032

- **Original deficiency:** F07 allowed unlisted alternative skills; Occupations and D-P2-09 allowed one listed alternative.
- **Authority:** D-P2-09; author disposition of 2026-12-13; F07 assignment.
- **Correction:** F07 rule and acceptance test conformed; Occupations overview and variation rule say one listed substitution.
- **Scenarios:** O-001 (lists Surveillance, Streetwise), O-009 Signal Lost, O-013 Dead Zone.
- **Results:** O-001 Surveillance for Computing with approval: passes, 30/25/20/15/10. Without approval: fails. Communications (unlisted) with approval: fails. Surveillance and Streetwise together: fails. Totals stay 100, 80, 60. O-009 Surveillance for Research 25 plus secondary 10 caps at 30, excess 5 moves among secondary skills. O-013 Leadership for Persuasion 20 plus two secondary 10s caps at 30, excess 10 moves. An alternative already among the ordered skills fails the distinct-skill rule. A result above 85 at creation is rejected.
- **Commit:** `58a9dfe0c2ec4d52f4a2656c55305a09f37a365e`.
- **Disposition:** Resolved.

#### P2-036

- **Original deficiency:** Walkthrough carry records dropped active injuries and eligible rest.
- **Authority:** F13; author decision A-7.
- **Correction:** All three walkthroughs keep severity, penalty, eligible days and HP; next-check rows and resume cases added.
- **Scenarios:** Full HP first; time first; both; interrupted; calendar against eligible days; session resume; separate condition.
- **Results:** Dana 2 and C-1 5 eligible days outstanding at full HP; B-2 at 5 HP with 0 of 7. Targets while active: Dana Endurance 15, B-2 Endurance 30, C-1 Athletics 12 (values corrected below; the first record gave 20 and 17). Penalty ends only with full HP and 7 eligible days; interruption adds calendar time only.
- **Commit:** `58a9dfe0c2ec4d52f4a2656c55305a09f37a365e`.
- **Disposition:** Resolved.

**Progress for this assignment.** Outstanding at start 4; resolved 4; new 0; reopened 0; outstanding now 0; net reduction 4.

#### P2-036 final correction (2026-12-14)

- **Second check, as reported by the owner:** Codex passed P2-018, P2-028 and P2-032 and found P2-036 partly resolved.
- **Remaining deficiency:** the walkthroughs used Endurance 40 for B-2 and Athletics 37 for C-1. Those are the Core source characters' values, not the era pregenerated characters'.
- **Authority:** Pregenerated Characters (B-2, C-1, Dana Reyes); Skills; F13 and decision A-7.
- **Correction:** walkthrough next-check rows and the recovery release row. No character statistic or mechanic changed.
- **Results:** Dana Endurance 25 + 0 + 10 = 35, injured 15; B-2 Endurance 25 + 10 + 15 = 50, injured 30; C-1 Athletics 27 + 5 + 0 = 32, injured 12 (half governing Base + primary occupation + personal general). Each returns to 35, 50 and 32 when the injury clears. No secondary background points are assigned to the three checked skills. Recovery records unchanged: Dana 5 eligible days with 2 outstanding, B-2 0 with 7, C-1 2 with 5. No other dependent outcome uses these two values.
- **Commit:** `3b27e2eb4e5619cf302999aa2d53c99433622b62`.
- **Disposition:** Resolved.

**Progress.** Outstanding at start 1; resolved 1; new 0; outstanding now 0; net reduction 1.

### Author decisions

Answered by the author on 2026-12-13.

| ID | Question | Disposition | Affects |
|---|---|---|---|
| D-P2-01 | EQ-146 dollar price | Implemented: $40–$120, reference 8000 cents, Core and Signal Lost; DZ 5.62 BVU unchanged; O-080 totals updated | Inventory Rules; inventories; Character Creation |
| D-P2-02 | Attack on a vehicle at engaged range | Retained: +10, still Proposed. Consistent with R03: one difficulty step applied once, target clamped 1–99 | Combat F12B section 4 (no change) |
| D-P2-03 | Travel speeds | Implemented: F19B controls; highway 90, ordinary road 60, damaged 30, open rough 10 km/h; older mph tables removed or converted | Travel and Environment |
| D-P2-04 | Wound infection | Accepted and completed: one check a day until success, then two intervals; no natural end while untreated | Disease section 5 |
| D-P2-05 | Default illness treatment | Accepted: removes one interval once per illness; specific treatments take precedence; no negative count | Disease section 5 |
| D-P2-06 | Skin infestation in crowded quarters | Implemented: automatic infection removed; Standard (0) CON infection check | Disease catalogue and section 5 |
| D-P2-07 | Campaign procedures | Reviewed and retained as Proposed; legal clock (P2-035), wage fallback, splits/mergers and blocked events completed | Investigation; Social Interaction; Factions and Followers; World Simulation |
| D-P2-08 | Optional module fallbacks | Accepted; table reviewed and completed (P2-034) | Optional Rules F28.9 |
| D-P2-09 | Starting skill points | Implemented: primary allocation fixed; 346 profiles reworded | Occupations; Character Creation; Pregenerated Characters; Human Playtest |
| D-P2-10 | Income | Implemented: player proposes, GM approves within the band, amount recorded | Economics and Trade |
| D-P2-11 | Vehicle cargo | Implemented: abstract capacity by category, recorded GM exceptions, inventory accounting | Travel and Environment; Combat |

### Author dispositions on delegated choices

| Item | Author disposition (2026-12-13) |
|---|---|
| Delegated implementation judgment calls | Accepted. Existing approval classifications unchanged |
| Alternative occupational skill | Retain the GM-approved substitution of one listed alternative skill. A controlled exception; it does not authorize redistributing fixed occupational allocations |
| Travel values (highway 90, farm tractor 20 and 10, off-road difficult terrain 5 km/h) | Accepted as provisional values |
| Vehicle cargo and passenger figures | Accepted as provisional values |
| Default illness treatment once per illness | Accepted |
| EQ-146 price $40–$120, reference 8000 cents | Accepted subject to consistency with catalogue conventions. Checked 2026-12-13: reference price is the range midpoint and masses agree, as for all 127 shared items with both rows; Signal Lost row present; price table row present. Dead Zone inventory carries only a subset of shared items, so no row was added; 5.62 BVU stays in Inventory Rules |
| Standard-mode declared burden (2026-12-14) | Confirmed: declared burden is distinct from detailed F17A encumbrance. No mechanical change |

## Phase 2 formal closure

**Phase 2 closed 2026-12-14** by owner authorization ("Close and go to 3"), on verified baseline `3692f83c090a16e56a7711fce7bf585e3002f880`. All 36 findings resolved; provisional and Proposed classifications are unchanged. The owner authorized Phase 3, character sheet reconciliation, in the same instruction. Phases 4 and 5 are not authorized.

The P2-036 final skill values were checked by the correcting agent and were not independently retested before closure.

## Phase 3 findings and decision register

Character sheet reconciliation, authorized 2026-12-14. Baseline: Phase 2 closure commit. Method: rendered the Rev5 Word draft and reviewed its five pages against the governing rules and the changes made to them since its 2026-12-13 desk check; recalculated the 17 pregenerated sheets (attributes, derived statistics, base carry, skills, occupational and personal totals; competency costs, bonuses and CDR for the ten Core characters).

| ID | Finding | Resolution | Status |
|---|---|---|---|
| P3-001 | The creation worksheet required by Character Creation 7.1.16 did not exist | Added [Character Creation Worksheet](../../Characters/Character%20Creation%20Worksheet.md) | Resolved |
| P3-002 | Illness records from the Phase 2 rules had no stated place on the sheet | Recording convention added to Character Sheets; no layout change | Resolved |
| P3-003 | Transition development plan had no stated place among the paper records | Recording convention added to Character Sheets | Resolved |
| P3-004 | Blank, pregenerated and legacy PDFs predate Rev5 but were listed without saying which to use | Marked historical; Rev5 named as the sheet for play. PDFs unchanged | Resolved |
| P3-005 | No printable Rev5 copies of the pregenerated characters | Deferred to publication production by D-P3-02; underlying records completed and verified | Resolved |
| P3-006 | Rev5 showed four deterioration boxes without the default limit of three | Page 1 label now reads "Deterioration (unstable; default 3)"; one label in one page image, no layout change; recording note added | Resolved |
| P3-007 | Advanced injury fields, shortage streaks, stress events and owned vehicle or animal had no stated recording place | Locations stated in Character Sheets | Resolved |
| P3-008 | Kit mass, load band and era CDR were not recorded for the pregenerated characters | Load and CDR record added to Pregenerated Characters | Resolved |
| P3-009 | The worksheet had no per-attribute point allocation ledger, ruleset version format or age 50 skill note | Worksheet completed; version date stated in Character Creation 7.1.16 | Resolved |
| P3-002 (reopened) | The first illness convention omitted exposure and incubation fields | Now uses the existing one-line illness record | Resolved |

Results of the first pass (superseded on the Word file by P3-006): All 17 pregenerated sheets recalculated without discrepancy. Era pregens still leave secondary backgrounds and personal competency choices to the table, as designed.

Noted for Phase 4, not a sheet defect: the combat quick reference listed in Character Sheets is still not produced.

Progress, first pass: 0 outstanding at start, 5 new, 4 resolved, 0 reopened, 1 outstanding.

Progress, final remediation: 1 outstanding at start, 4 new (P3-006 to P3-009), 6 resolved (including the reopened item), 1 reopened (P3-002), 0 outstanding; net reduction 1. Evidence: [validation matrix](../Audit%20and%20Verification/Phase%203%20Validation%20Matrix.md) and [execution record](../Audit%20and%20Verification/Phase%203%20Execution%20Record.md).

### Author decisions

All decided 2026-12-14.

| ID | Decision |
|---|---|
| D-P3-01 | Ruleset version is the authoritative rules revision date, YYYY-MM-DD |
| D-P3-02 | Formatted Rev5 pregenerated sheets deferred to publication production; underlying records completed now |
| D-P3-03 | Rev5 accepted as the baseline sheet on successful Phase 3 verification |

## Phase 3 formal closure

**Phase 3 closed 2026-12-14** under the owner's conditional authorization of the same date ("Phase 3 closure is conditionally authorized once all outstanding verification tasks are completed..."). Conditions met: matrix complete, nine findings resolved, no open author decision, no blocker. Rev5 is the baseline character sheet (D-P3-03). The verification was performed by the remediating agent and was not independently retested. Phase 4 is not authorized.

## Phase 3 author dispositions on judgment calls (2026-12-14)

Recorded without reopening Phase 3: the ruleset revision date of 2026-12-14 is accepted, and the intentional player-selected secondary backgrounds and personal competency allocations in the Signal Lost and Dead Zone pregenerated characters are preserved.

## Phase 4 findings and decision register

Five-question completeness audit, authorized 2026-12-14. Baseline `be37fd31d92c8ba8d45205a37ccc1bccf5eff703`. Matrix: `Phase 4 Validation Matrix.md`. Continuation: `Phase 4 Execution Record.md`.

| ID | Finding | Resolution | Status |
|---|---|---|---|
| P4-001 | 339 relative links in History, Worldbuilding and Rules pointed to the old repository layout and resolved to nothing | 292 retargeted to the migrated section; 47 pointing to files outside this edition turned into plain text naming the historical source. Link and anchor check: none broken | Resolved |
| P4-002 | Hide action (Time and Actions, F11A 3.3) awarded concealment to an observer who "does not lose", the reverse of F11 4.2 | Now "an observer who does not win loses track of the hider" | Resolved |
| P4-003 | Rules are cited by code (F13, GM-05) with no table saying which vault file holds each code | Added "Where each rule code lives" to Game Foundations | Resolved |
| P4-004 | Play text pointed by bare name to old-repository documents (Session Zero, NPC archetypes, starting packages, hazards, marketplace, anomaly catalogue, mission boards, a condition audit) | Retargeted to the tabletop sections | Resolved |
| P4-005 | Twenty subject files still carried "Migration draft / in progress" headers after Phase 1 closure | Status words removed; approval and playtest statements kept | Resolved |
| P4-006 | Creation point budgets appeared only at the end of Character Creation, not in the creation sequence | Added a summary table at the start of the sequence; values unchanged | Resolved |
| P4-007 | References to GM-15 (desk reference), absent from this edition | Pointed to GM-01; edition note added to Human Playtest | Resolved |
| P4-008 | GM-02 (encounter danger guidance) was cited but never transferred. Dead pointers removed; the GM guidance itself is still missing | Needs author decision D-P4-01 | Resolved: GM-02 written as Proposed guidance (D-P4-01) |
| P4-009 | Play rule files carried software and audit apparatus: dated verification and handoff notes, open-gate lists about concurrent writers and rollback, and about 14,000 words of module inventories and publication audit inside Optional Rules (AGENTS rule 15) | Notes rewritten as short play rules in eight files; the audit blocks moved verbatim to `F28 Reconciliation Record.md` | Resolved |
| P4-010 | Blank lines split tables in Optional Rules and Hazards and Animals, so later rows did not print as table rows | Rows rejoined | Resolved |
| P4-011 | Hazards and Animals repeated the severity word forty times ("high High profile") | Duplicate words removed | Resolved |
| P4-012 | Seven rule files still said final reconciliation was pending after Phases 1 to 3 closed it | Sentences removed | Resolved |
| P4-013 | Agriculture still called the seasonal allocation rule missing although D11 supplies it; the Survival subsistence analysis still called RF-75 to RF-77 open although F20D closed them | Both now point to the governing later rule | Resolved |
| P4-014 | Core resale: item-for-item counteroffer scope, listing visibility, other characters' participation and listing reservations are stated as unresolved | Needs author decision D-P4-02 | Resolved: Core listing procedure added to F18 (D-P4-02) |
| P4-015 | The character sheet record list showed the combat quick reference as not yet produced (carried from Phase 3) | Added a summary of existing rules to Combat and linked it | Resolved |
| P4-016 | Play rules named data files absent from the vault as their authority or record: inventory catalogues, water vessels and animal water, food energy and price records, crafting plan and data, starting packages. Crafting also still carried review and acceptance lists | Pointed to the tabletop tables and the three inventory files; crafting notes rewritten as rules | Resolved |
| P4-017 | Software test and acceptance wording remained in Optional Rules, Advancement, World Simulation and Factions | Rewritten as table rules (preset-change continuity kept) or removed | Resolved |
| P4-018 | My P4-001 link repair labelled rules present in the vault as historical source files not included, in the Game Foundations current-state summary | Rows now name and link the tabletop files; stale roadmap references removed | Resolved |
| P4-019 | Four history files opened by calling themselves unfinished migrations pending reconciliation | Replaced with a status and use statement; entry statuses unchanged | Resolved |
| P4-020 | Rules still pointed to old-repository folders as sources of detail, and README barred GM material that AGENTS rule 13 permits | Pointers removed or replaced with tabletop files; README aligned with AGENTS | Resolved |
| P4-021 | Creation, occupation and competency rules still announced pending examples, reconciliation, review and assessment material that exists or has no mechanical effect | Reworded to state what applies | Resolved |
| P4-022 | The README destination plan names subject files and two adventures that do not exist (Encounters, Factions, Countries and Regions, Notable People, Technology and Culture, Fractured Authority, Dead Air) | Awaiting D-P4-04; not written, since the plan is marked unfrozen and empty placeholders are barred | Resolved: roadmap and item-by-item disposition in README (D-P4-04) |
| P4-023 | Play text relied on a calculation tool: livestock seasonal shares, and notes on floor-area shares and a reference run | Tool references removed; livestock figures stated as annual with the existing seasonal peaks as GM guidance | Resolved |
| P4-024 | Player-facing history carried editorial notes naming GM-only matters (firewall register for named people; a project name in a corporate safeguard; a hint at one person's earlier career) | Notes placed inside GM-only markers or trimmed; no canon changed | Resolved |

### Phase 4 author decisions

| ID | Question | Options | Recommendation | Disposition |
|---|---|---|---|---|
| D-P4-01 | How should the GM judge encounter danger, given that GM-02 is absent? | A: draft a short abstract qualitative warning guide, marked Proposed. B: authorize a read of the source GM-02. C: accept the omission | A: stays inside the abstract game and needs no other repository | Approved 2026-12-14 (A); implemented |
| D-P4-02 | How are Core resale listings handled (who sees them, who may answer, reservations, item counteroffers)? | A: the GM decides each at the time of listing, stated in one paragraph. B: draft a full listing procedure, marked Proposed. C: remove the resale listing feature | A: needs no new mechanic | Approved 2026-12-14 (A, with a default procedure); implemented |
| D-P4-03 | Does the wage-only household shortfall (RF-22) stand as intended Dead Zone hardship? | A: yes, recorded as intended setting pressure. B: recalibrate wages or food values | A: matches your approved subsistence intent (DR-26 Option A) and changes no value | Approved 2026-12-14 (A; RF-22 closed); implemented |
| D-P4-04 | The README destination plan lists files that do not exist: Encounters, Factions, Countries and Regions, Notable People, Technology and Culture, the adventures Fractured Authority and Dead Air, and four Publications | A: treat them as outside tabletop completeness (recommended; the plan is marked an unfrozen working plan) / B: require named ones to be written | A (recommended) | Approved 2026-12-14 (A, with item-by-item review); implemented |

### Phase 4 independent verification (Codex, baseline dd7ba1c, accepted by the owner 2026-12-14)

| Verification ID | Carried under | Finding | Disposition |
|---|---|---|---|
| P4-IV-001 | P4-008 (reopened) | GM-02 gave a counted trigger ("two or more questions") for the Serious description | Replaced with qualitative wording; categories, judgment, warnings and Proposed status kept. Resolved |
| P4-IV-002 | P4-018 (reopened) | Game Foundations, and two references to it, described transition authority inconsistently | Scale stated as provisional, thresholds as approved, transitions as GM-controlled with no automatic transition or reversal. No value changed. Resolved |
| P4-IV-003 | P4-018 (reopened) | A Game Foundations index row still said encounter-danger guidance was not in this edition | Row now links GM-02 and keeps its Proposed mark. Resolved |

**Phase 4 progress accounting (2026-12-14, after independent verification).** Carried in: 1 (RF-22). Discovered in Phase 4: 24 (P4-001 to P4-024); the verification findings add no new identifier. Reopenings to date: 3 (the P4-001 repair, corrected as P4-018; then P4-008 and P4-018 under verification), all resolved again. Resolved: 25 of 25. Remaining: 0. (Position before closure; see "Phase 4 formal closure".)

### Carried outside Phase 4

**Earlier economic observations.** RF-21, RF-23, RF-24, RF-25, RF-28, RF-78, RF-83 and the DR-11 to DR-13 observations keep the status recorded in the rules. They concern balance and need playtesting; they are not counted as Phase 4 findings. RF-78 now has a note in Survival that crew cost figures are wages only.

**Worldbuilding completeness audit (author-approved, after Phase 5).** Not performed. In scope then: end-to-end reading of history and setting for continuity; Factions, Countries and Regions, Notable People, and Technology and Culture coverage; details marked as remaining to be developed; Meridian Accords instruments and signatories; completeness of the GM Secret History; overlapping organization accounts and name screening.

## Phase 4 formal closure

**Phase 4 closed 2026-12-14** by owner authorization ("Phase 4 Closure and Phase 5 Authorization"), on independently verified commit `60e592581c077a2d9ec04828acc24a7c65237c82`. The owner accepted Codex's final independent verification report.

| Closure item | Position |
|---|---|
| Registered findings | 25 of 25 resolved (RF-22 and P4-001 to P4-024) |
| Outstanding findings | 0 |
| Outstanding author decisions | 0 |
| Substantive blockers | 0 |
| Independent verification corrections P4-IV-001 to 003 | All three passed |

Proposed and provisional classifications are unchanged. Phase 4 is not to be reopened or re-verified. The owner authorized Phase 5, Final Readiness and Rules Freeze, immediately after this closure.

## Phase 5 findings and decision register

Phase 5 authorized 2026-12-14. Records: [readiness](../Audit%20and%20Verification/Phase%205%20Final%20Readiness%20Record.md), [freeze](../../Development/Mechanical%20Rules%20Freeze%20Record.md). Phase 5 is not closed and the freeze is not active.

| ID | Finding | Correction and acceptance | Status |
|---|---|---|---|
| P5-001 | Agriculture sections 9 and 11 presented settled household-production and RF-86 dependencies as open | Mark as first-recorded and name the superseding sections; no value changes | Resolved |
| P5-002 | Pregenerated Characters context note said selection awaited approval | State the 2026-12-06 approval | Resolved |
| P5-003 | Property and Facilities calls property maintenance not complete for publication readiness (RF-29) | Owner ruling D-P5-01, then wording matches it | Resolved: statements removed; threshold mechanically complete and Provisional |

| ID | Question | Recommendation | Disposition |
|---|---|---|---|
| D-P5-01 | How should RF-29 stand at the freeze? | A: complete provisional rule, playtest required; replace the incompleteness wording; keep the threshold | Approved 2026-12-14 (A); implemented |

**Phase 5 progress accounting (2026-12-14, first report).** Outstanding at start: 0. New: 3. Resolved: 2. Reopened: 0. Outstanding at end: 1 (P5-003).

**Owner approval, source authority (2026-12-14).** `main` of this repository is the authoritative source for tabletop mechanics and supporting mechanical records; historical repositories are provenance only. Implemented in AGENTS.md, README, Character Creation and Inventory Rules. This ends the authority position recorded in earlier sections ("no transfer of authority"), which remain as history.

**Phase 5 progress accounting (2026-12-14, after D-P5-01).** Open at start of assignment: 1. Resolved: 1 (P5-003). New: 0. Reopened: 0. Open at end: 0. Outstanding author decisions: 0. Mechanical baseline: `ead27806fd16330286ff2873b35c57b7009b7075`. Phase 5 closure and freeze activation await independent verification and owner confirmation.

## Phase 5 formal closure and Mechanical Rules Freeze activation

**2026-12-14, owner authorization.** Phase 5 closed; the five-phase mechanical development process closed; Mechanical Rules Freeze active.

| Item | Position |
|---|---|
| Independently verified commit | `5a5d7cd6b473d556af1cbdb751525b8e9e7b5600` |
| Mechanical freeze baseline | `ead27806fd16330286ff2873b35c57b7009b7075` |
| Rules revision date; character sheet | 2026-12-14; Rev5 |
| Codex result (reported by the owner) | 8 of 8 passed; not waived |
| Phase 5 findings; author decisions; blockers | 3 of 3 resolved; 0; 0 |

Approval classifications, historical comparison limits, playtesting requirements, disclosure boundaries and controlled revision are unchanged. The owner also authorized an assessment-only worldbuilding completeness audit to follow. Atlas's comparative design packages await a separate directive and are not to be assessed or implemented.

**Integrated development, Stage A, first pass (2026-12-14).** Disclosure and editorial corrections under IDP-01 and IDP-02; no controlling mechanical document changed. Item status is kept only in [Development Register](../../Development/Development%20Register.md); source authority in [Canon Authority Record](../../Canon%20Authority%20Record.md); open owner choices in [Stage A Owner Review](../Owner%20Decisions/Stage%20A%20Owner%20Review.md).

**Stage A owner decisions (2026-12-14).** Owner-authorized limited freeze exception: status lines only in `Game Master/Campaign Management.md` (Dead Zone board; Core and Signal Lost mission resolution notes). No mechanics, values or procedures changed, so the rules revision date is unchanged. Detail in [Development Register](../../Development/Development%20Register.md).


**Stage A final reconciliation (2026-12-14).** Second owner-authorized limited freeze exception: approved character name substitutions in `Game Master/Campaign Management.md` (Judith Amsel, Dana Holloway, Sheriff Helen Stallard, Ruth Harless). Under the existing status exception, approval status lines for C-05, C-06 and the expanded C-03. No mechanics, values or procedures changed, so the rules revision date is unchanged. Detail in [Development Register](../../Development/Development%20Register.md).


**Stage A targeted remediation (2026-12-15).** Disclosure corrections in `History/Signal Lost History.md`, guardrail authority and status declarations, and register updates, after independent verification. No frozen mechanical document changed; the rules revision date is unchanged. Detail in [Development Register](../../Development/Development%20Register.md).

**Stage A formal closure (2026-12-15).** Owner-approved closure of Stage A, IDP-01 and IDP-02 after independent Codex verification (PASS). Administrative only. No mechanical document changed; the Mechanical Rules Freeze remains active and the rules revision date is unchanged. Stage B is not authorized or started. Detail in [Development Register](../../Development/Development%20Register.md).

**D-10-1 documentation amendment (2026-12-15).** Owner-approved, limited freeze exception: one guidance section, "Table communication and reading results", added to the GM-01 part of `Rules and Mechanics/Resolution.md` (before the difficulty ladder). Guidance and clarification only: no dice, probability, threshold, penalty, reward, advancement or outcome definition changed, so the rules revision date stays 2026-12-14. Two owner corrections were applied to the proposed wording. Detail in [Stage C Owner Review](../Owner%20Decisions/Stage%20C%20Owner%20Review.md) and [Mechanical Rules Freeze Record](../../Development/Mechanical%20Rules%20Freeze%20Record.md).

**IDP-10 closure (2026-12-15).** Package closed after independent verification (PASS on `5427e48`). D-10-1 verified. No mechanical document changed in closing; rules revision date 2026-12-14 unchanged. IDP-11 authorized.

**IDP-11 assessment (2026-12-15).** Sixteen candidates assessed against current rules; no mechanical document changed. Decision D-11-1 (optional F10A guidance, limited freeze exception) is pending owner approval. Pending independent verification.

**IDP-11 completion (2026-12-15).** Owner approved D-11-1 (Alternative B, three wording clarifications). Documentation amendment: new optional guidance section F10A §7 in `Advancement and Training.md`; limited freeze exception recorded in the Mechanical Rules Freeze Record. No mechanical behavior, eligibility, reward or sheet field changed; rules revision date 2026-12-14 unchanged; Rev5 unchanged. Candidate accounting corrected to 10 + 2 + 4 = 16. Pending independent verification.

**IDP-11 closure (2026-12-15).** Package closed after independent verification (PASS on `12fba7d`). D-11-1 verified; F10A §7 unchanged. Reusable portions of CGD-029 and CGD-030 verified; both remain open in IDP-09. No mechanical document changed in closing; rules revision date 2026-12-14 unchanged. IDP-12 authorized.

**IDP-12 assessment (2026-12-15).** Seven candidates assessed against current rules (1 already supported, 6 navigation or guidance deficiencies). No mechanical document changed. Decision D-12-1 (Campaign Management navigation section; Occupations family index; two limited freeze exceptions) is pending owner approval. Pending independent verification.

**IDP-12 implementation (2026-12-15).** Owner approved D-12-1 (Alternative B, four corrections). Documentation amendments: Campaign Management navigation section; Occupations family index (counts verified 145/86/121 = 352). Two limited freeze exceptions recorded. No mechanical behavior changed; rules revision date 2026-12-14 unchanged; Rev5 unchanged. Pending independent verification.

**IDP-13, IDP-14 and early dependency assessment (2026-12-15).** Ten IDP-13 items, eight IDP-14 items and ten early dependencies assessed against current rules. No rules document changed. Decisions D-13-1, D-14-1 and D-EF-1 (three limited freeze exceptions: Campaign Management, Game Master Rules) are pending owner approval. Primary Stage B packages not closed; CGD-042 stays with setting development. Pending independent verification.

**Stage C consolidated implementation (2026-12-15).** Owner approved D-13-1, D-14-1 and D-EF-1 (Alternative B, with corrections). Documentation amendments: Campaign Management guidance section; Game Master Rules blank regional starting card (ME-01) and settlement sheet (ME-02). Two limited freeze exceptions recorded. No mechanical behavior changed; rules revision date 2026-12-14 unchanged; Rev5 unchanged. IDP-12, IDP-13, IDP-14 and early dependency dispositions complete and pending consolidated independent verification; none formally closed.

**F12B consciousness approval (2026-12-15).** Owner expressly authorized writing the existing consciousness/incapacitation procedure as Approved while retaining the mechanical freeze. Three (P) markers removed in `Rules and Mechanics/Combat.md`; owner approval dated, with no change to numerical procedures. Rules revision updated to 2026-12-15 in `Rules and Mechanics/Character Creation.md`. Cross-checked F13 stabilization: stabilization stops deterioration but does not immediately restore consciousness; F12B governs later waking. Independent verification and playtest are not claimed. F19C remains Proposed; exposure timing and suffocation/radiation profile guidance remain unresolved. Freeze stays active.

**F19C environmental hazard approval (2026-12-15).** Owner approved the unified exposure procedure with the next consequential interval declared in advance (no retroactive shortening, no double-counting, exposure checks end when clear) and Moderate/High suffocation and radiation profiles declared before resolution. `Rules and Mechanics/Travel and Environment.md` updated under explicit mechanical-freeze exception. F11 timing, F12 harm and F13 resistance, injury and recovery remain authoritative. F19C is approved in design, but F36 playtesting and independent verification are outstanding; no claim of mechanical balance validation or package closure. Freeze stays active.

**B01–B04 (2026-12-15).** Jay authorized four limited freeze exceptions on audited main `491fd45dabf9ecd0da019fdeadd273aafadc5853`. Worldbuilding/Hazards and Animals.md aligns H-12 to F12B. Rules and Mechanics/Combat.md clarifies usable contact classes, second-driver resolution and independent F12C caps with shared eligibility. B04 is an explicit balance decision. Checked against F11 timing, R02 assistance, F12 chase exits, F12B Hull and occupant adjustments, F19B travel and F12C summary. Same-day revision 2026-12-15 per Character Creation §7.1.16. No other freeze exception, phase reopening, independent sign-off or human playtest implied.

## B05 comparative remediation

Jay approved B05 under Final Mechanical Remediation and Closure §§1–3 on baseline d8d8bcca43debc2bad7f641248793a5676a2751c. Rules revision 2026-12-16. [F20 handover](../../Rules%20and%20Mechanics/Survival.md#b05) and dependent references implemented. [Targeted acceptance evidence](../Audit%20and%20Verification/Phase%204%20Validation%20Matrix.md#b05-targeted-validation) passes. Opening 1 P3, 0 newly discovered or reopened, 1 formally closed, ending 0, net reduction 1. Claude's independent verification of 2026-12-15 (Blackbox `b0f2767c1c0882131a16fe7da707f3de6417066b`, research evidence `34ec21c731485b75d2020d128740e9990d8431e6`) accepted B05 and closed the final comparative audit and the current rules and mechanics audit. B01–B04 remain closed. P1, P2 and P3 are 0, no author decision is outstanding, and no mechanic changed in the closure. Human playtesting (F36) remains a separate downstream requirement. Quick Start preparation is the next production stage and has not begun. No further general audit.

## Final development status reconciliation

[Development Register](../../Development/Development%20Register.md#stage-c-evidence) controls the four approved decisions and Stage C evidence disposition. Jay subsequently supplied the [Stage C verification evidence](../Audit%20and%20Verification/Stage%20C%20Verification%20Record.md). The recorded PASS did not itself close the outstanding packages; subsequent owner closure is recorded below. No repeated checks or new gameplay findings. The earlier entries record status at implementation. Archive moves preserve source and approval history. The cleanup gate is complete. Claude’s comparative closure at `1265fbc647924ed0e4fff171955005e07e86e6bf`, active freeze, revision 2026-12-16 and F36 remain unchanged. IDP-16 and Quick Start have not begun.

**Formal universal scope closure (2026-12-15).** Owner accepted the recovered Codex PASS and separately closed external comparative audit. IDP-12 and IDP-14 closed; IDP-13 universal scope closed; ten reusable dependency portions accepted without changing primary assignments. D-12-1, D-13-1, D-14-1 and D-EF-1 independently verified and accepted. [Development Register](../../Development/Development%20Register.md#stage-c-evidence) controls status. Setting-dependent obligations, F36 and existing classifications preserved. Freeze active; revision 2026-12-16 unchanged. Administrative only; no extraction authorized.

## Source investigation history

From AGENTS.md at `1bed9798e5c032b48da767cfe17d8a480181065c`, lines 46–399. Missing source comparisons remain provenance only unless separately authorized.

Source baseline: Stormchyld2/Blackbox-Protocol at c7802a998b21f92d883dadb69f96e56fb7d1db89. It is provenance only. Source PRs #42, #185 and #186 are outside it and are not part of the tabletop baseline.

These dated checkpoints preserve scope exclusions, held comparisons and source provenance. They do not authorize further scans.

## Source scan exclusions (historical record, owner direction 2026-12-10)

16. The list and checkpoints below record the closed migration scan. Entries marked pending, remaining or unreviewed are not open work and do not override this vault. No further scanning without explicit owner authorization; do not delete branches.

**Excluded repositories:** `Stormchyld2/Catalyst` and `Stormchyld2/Catalyst-Character-Builder` (different software line, owner directive). `Stormchyld2/Blackbox-Character-Creator` and `Stormchyld2/Cindrix-ttrpg-foundation` (zero-size, no branches at time of check; reconsider only if populated).

**Original Blackbox-Protocol branches to ignore as separate sources:** `archive/pre-c5-layout-2026-12-03` (main comparison: zero ahead). The following branch tips were each verified identical to the head of a PR merged into main. Use main for their current material and retain PR history only for authority disputes.

| Branch | Merged PR |
|---|---:|
| `audit/agriculture` | #88 |
| `audit/comprehensive-audit` | #102 |
| `audit/construction-materials` | #100 |
| `audit/construction-materials-families` | #109 |
| `audit/crafting-materials` | #87 |
| `audit/cross-skill` | #86 |
| `audit/d15` | #91 |
| `audit/property-audit` | #95 |
| `audit/dr01-energy-bases` | #114 |
| `audit/dr01-followup-dr02` | #115 |
| `audit/d7-construction-mapping` | #98 |
| `audit/design-notes-84-reconcile` | #104 |
| `audit/dr03-livestock` | #116 |
| `audit/dr04-food-pricing` | #117 |
| `audit/dz-local-candidates` | #111 |
| `audit/o080-vet-archetype` | #110 |
| `audit/f22b-valuation-rental` | #108 |
| `audit/facility-capacities` | #107 |
| `audit/f22d-crew-mechanization` | #106 |
| `audit/f20a-conversions-livestock` | #105 |
| `audit/f22c-f22e-amendments` | #103 |
| `audit/f22b-lease-validation` | #101 |
| `audit/f22e-ownership` | #99 |
| `audit/property-maintenance` | #97 |
| `audit/f20a-assumptions` | #96 |
| `audit/f20a-revision` | #94 |
| `chatgpt/rf07-glass-dollar` | #184 |
| `chatgpt/rf07-pricing-approval` | #183 |
| `claude/rf05-rf07-construction-pricing` | #182 |
| `claude/rf103-close` | #181 |
| `claude/rf104-shared-water-table` | #180 |
| `claude/c2-canned-case` | #179 |
| `claude/c5-food-energy-approval` | #178 |
| `claude/c1-c4-ration-vessel-data` | #177 |
| `claude/rf106-proposal-data-decisions` | #176 |
| `claude/data-completion-c3-rf106` | #175 |
| `claude/group4-dz-market` | #174 |
| `claude/group3-property-upkeep` | #173 |
| `claude/group5-ration-mass-animal-water` | #172 |
| `claude/group2-property-economy` | #171 |
| `claude/f28-f13-row-split` | #170 |
| `claude/preset-penalty-clarification` | #169 |
| `claude/trauma-kit-penalty-cap` | #168 |
| `claude/combat-chain-corrections` | #167 |
| `claude/m2-reconciliation` | #166 |
| `claude/session-a1-kit` | #165 |
| `claude/rf105-standard-deprivation` | #164 |
| `claude/playtest-package` | #163 |
| `claude/rf104-animal-water` | #162 |
| `claude/rf103-editorial` | #161 |
| `claude/post-simplification-impl` | #160 |
| `claude/block6-integration` | #159 |
| `claude/block5-survival-equipment` | #158 |
| `claude/block4-crafting-economy` | #157 |
| `claude/rf47-rf50-corrections` | #156 |
| `claude/block3-construction-property-utilities` | #155 |
| `claude/block2-sl-dz-basic-living` | #154 |
| `claude/block1-core-income-housing` | #153 |
| `claude/rf100-damage-events` | #152 |
| `claude/property-economics-implementation` | #151 |
| `claude/rf57-99-100-101-reconciliation` | #150 |
| `claude/n1-n2-reconciliation` | #149 |
| `claude/construction-upkeep-housing-investigation` | #148 |
| `claude/rf08-rf01-implementation` | #147 |
| `claude/rf08-rf01-investigation` | #146 |
| `claude/history-corporate-matrix-registration` | #145 |
| `claude/rf62-rf64-wage-investigation` | #144 |
| `claude/mutation-suite-repair` | #143 |
| `claude/final-audit-decouple` | #142 |
| `claude/rf70-option-a-rf94-clarifications` | #141 |
| `claude/rf94-decisions-rf70-reconciliation` | #140 |
| `claude/rf86-rf94-labor-feasibility` | #139 |
| `claude/dr17-eq146-vet-kit` | #138 |
| `claude/dr25-f17d-rename` | #137 |
| `claude/final-audit-2026-12-09` | #136 |
| `claude/dr14-dr17-dr18-dr20` | #135 |
| `claude/rf87-rf90-partial-labor` | #134 |
| `claude/rf93-dr-matrix` | #133 |
| `claude/rf86-rf70-labor-budget` | #132 |
| `claude/dr26c-household-cycle` | #131 |
| `claude/dr26b-household-production` | #130 |
| `claude/dr26-subsistence-intent` | #129 |
| `claude/dr13-land-value` | #128 |
| `claude/dr12-core-wage-mapping` | #127 |
| `claude/dr11-rent-reference` | #126 |
| `claude/dr10-facility-capacity` | #125 |
| `claude/dr09-size-classes` | #124 |
| `ge06-public-reconciliation` | #123 |
| `ge05-manuscript` | #122 |
| `claude/dr08-infrastructure-rates` | #121 |
| `claude/dr07-era-site-factors` | #120 |
| `claude/dr06-crew-mix` | #119 |
| `claude/dr05-f22c-gaps` | #118 |
| `audit/final-audit-readiness` | #113 |
| `audit/final-register` | #112 |
| `audit/kit-corrections` | #93 |
| `audit/proposed-classes` | #92 |
| `audit/property` | #90 |
| `audit/kit-table` | #89 |
| `audit/d10-d11` | #85 |
| `audit/s4-deps` | #84 |
| `audit/dz-occupations` | #83 |
| `audit/dz-nine` | #82 |
| `audit/f28-resolve` | #81 |

**Not excluded:** open PR branches `chatgpt/r11-market-defaults` (#42), `chatgpt/rf07-paper-reference` (#185), `chatgpt/master-inventory-reference` (#186); remaining unreviewed branches and GM Command/Blackbox OS, Publisher, website and Dice Tray sources. No claim of exhaustive branch or file reconciliation yet.

### Branch scan block — 2026-12-10

Verified zero commits ahead of main (ignore as independent sources; reopen if branch head changes):

- `chatgpt/block-3-rules`
- `chatgpt/block-4-rules`
- `chatgpt/blocks-5-7-gameplay`
- `chatgpt/c5-repository-organization`
- `chatgpt/gm18-campaign-continuity`
- `chatgpt/publication-readiness-stage1`
- `claude/cica-b1-baseline`
- `claude/cica-b2-docs`
- `claude/cica-b3-disclosure`
- `claude/cica-b4-verification`
- `claude/cica-b5-canonical`
- `claude/cica-b5c-history-survey`
- `claude/cica-b7-scenarios`
- `claude/cica-b7b-combat-scenarios`
- `claude/cica-d14-falls`
- `claude/cica-governance`

Compared but not excluded: the following diverged branches require merged-PR and tip verification or content reconciliation:

- `audit/d5-amend`
- `audit/d5-sl-market`
- `audit/d13-verification`
- `audit/dz-history`
- `audit/r11-apply`
- `audit/r11-reconciliation`
- `audit/register-refresh`
- `claude/cica-d1`
- `claude/cica-d4-bvu`
- `claude/cica-d13-kits`
- `claude/cica-d13-labor`
- `claude/cica-d13-rev`
- `claude/cica-d13`
- `claude/cica-n011`

### Branch scan next block — 2026-12-10

Verified zero commits ahead of main; exclude as independent sources, subject to existing reopening rules:

- `claude/cica-quickstart-gap`
- `claude/cica-readiness-baseline`
- `claude/pregens-full-points`
- `claude/pregens-ten`
- `claude/project-thread-00of8o`
- `claude/project-thread-3lt361`
- `claude/project-thread-9232ms`
- `claude/project-thread-ak6lux`
- `claude/project-thread-axneo3`
- `claude/project-thread-f27rz6`
- `claude/project-thread-j8v34g`
- `claude/project-thread-nmafnk`
- `claude/project-thread-nmafnk-audit`
- `claude/project-thread-nmafnk-f10b-rulings`
- `claude/project-thread-nmafnk-mortality`
- `claude/project-thread-nqqwnb`
- `claude/project-thread-qf5pg4`
- `claude/project-thread-qvjp39`
- `claude/project-thread-v7rgpa`
- `claude/project-thread-vx9mwb`
- `core-inventory-catalogue-consolidation`
- `dead-zone-catalogue-consolidation`
- `dice-tray`
- `expanding-history`

Compared but not excluded; require merged-PR and tip verification or content reconciliation:

- `claude/cica-qs-a`
- `claude/cica-qs-d`
- `claude/cica-recon-1`
- `claude/project-thread-klos3r`
- `ge03-manuscript`
- `ge03-manuscript-development`

### Final initial branch comparison block — 2026-12-10

Verified zero commits ahead of main; exclude as independent sources:
- `ge03-public-history-reconciliation`
- `ge04-manuscript`
- `players-handbook`
- `qs01-publication-reconciliation-mainline`
- `retail-expansion`

Diverged; do not exclude pending reconciliation:
- `organizations-factions-development`
- `publication/core-quickstart-foundation`
- `qs01-publication-reconciliation`

### Reconciliation checkpoint — 2026-12-10 (supersedes earlier pending classifications for listed branches)

Each following branch was confirmed identical to the head SHA of its PR merged into main. Exclude as independent sources under rule 16.

| Branch | Merged PR |
|---|---:|
| `claude/cica-d4-bvu` | #59 |
| `claude/cica-qs-a` | #65 |
| `claude/cica-qs-d` | #66 |
| `claude/cica-recon-1` | #67 |
| `claude/cica-d1` | #68 |
| `claude/cica-d13` | #69 |
| `claude/cica-n011` | #70 |
| `claude/cica-d13-rev` | #71 |
| `claude/cica-d13-labor` | #72 |
| `claude/cica-d13-kits` | #73 |
| `audit/register-refresh` | #74 |
| `audit/r11-reconciliation` | #75 |
| `audit/d5-sl-market` | #76 |
| `audit/r11-apply` | #77 |
| `audit/d5-amend` | #78 |
| `audit/d13-verification` | #79 |
| `ge03-manuscript` | #49 |

Remaining diverged branches (not excluded):
- `audit/dz-history`
- `claude/project-thread-klos3r`
- `ge03-manuscript-development`
- `organizations-factions-development`
- `publication/core-quickstart-foundation`
- `qs01-publication-reconciliation`

PRs #42, #185, #186 rechecked and still open/unmerged; retain separately. Branch enumeration returned 177 unique branches including main, with no additional page. Corrected count: 176 non-main branches; 167 excluded, six unresolved diverged, three open PR branches. Earlier conversational cumulative counts were inconsistent and are superseded by this name-based inventory. Other repositories remain unverified.

### Divergence investigation — 2026-12-10

Superseding prior unresolved classifications: `audit/dz-history` (#80) and `claude/project-thread-klos3r` (#40/#41) are verified merged into main; current tips identical to latest merged PR head. Exclude as independent sources under rule 16.

Retain for content reconciliation:
- `organizations-factions-development`: approved organization histories source file exists on branch but not at same path on main; check canonical history locations and disclosure before migration.
- `publication/core-quickstart-foundation`: three publication foundation documents exist on branch but not at same paths on main; compare current Quick Start sources, distinguish research/editorial planning from gameplay.
- `ge03-manuscript-development`: historical manuscript chapter exists on branch but not at same path on main; compare successor history and publication locations.
- `qs01-publication-reconciliation`: PR #47 closed unmerged; branch tip matches that PR. Mainline successor PR #60 merged, but content parity is unverified. Preserve branch pending comparison; do not adopt old rules over newer approved sources.

Updated inventory: 169 exclusions, four unresolved divergent branches, three open PR branches, main separate. No gameplay content migrated in this investigation.

### Supplemental source discovery — 2026-12-10

Open PR metadata and changed-file lists reviewed; no merge or approval transfer: #42 marketplace defaults (Proposed overlay), #185 paper-first construction pricing, #186 master inventory paper snapshot. Retain all three for subject-level authority and data reconciliation. Reported PR counts are not independently verified totals.

Four remaining divergent source branches retained: organization histories (16 historical profiles, possible superseded names), GE03 manuscript (successor history identified, parity pending), Quick Start foundation (research/outlines/planning, check unique tabletop requirements), QS01 closed unmerged #47 (compare newer canonical rules and publication sources). Do not exclude until content disposition is verified.

Additional repositories discovered; main recursive file inventories complete, no truncation. Initial branch enumeration: `Stormchyld2/Blackbox-GM-Command` 622 files/25 branches; `Stormchyld2/Blackbox-Publisher` 22 files/4 branches; `Stormchyld2/blackboxprotocol-ttrpg` 276 files/3 branches; `Stormchyld2/dice-tray-standalone` 126 files/1 branch. Total 1046 files on main and 29 non-main branches. Branch tip comparisons and substantive source review pending. No repository newly excluded. Software-only material remains outside the vault; existing disclosure gate applies.

### Supplemental repository branch comparison — 2026-12-10

Compared all 29 identified non-main branches against their respective main branches. Eight zero-ahead branches are excluded as independent sources under rule 16; their incorporated content on main remains in scope.

Blackbox-GM-Command:
- `chatgpt/inventory-block-2-retailers`
- `f28-versioned-module-manifest`
- `inventory-atomic-trade`
- `inventory-block-4-migration`
- `inventory-block-5-marketplace`
- `inventory-campaign-persistence`
- `inventory-canonical-catalogue`

blackboxprotocol-ttrpg: `wa01-world-archive` (zero ahead).

The following 21 branches remain unexcluded pending merged-PR tip verification or substantive content disposition. Ahead counts are commit graph counts, not evidence of missing tabletop rules.

| Repository | Branch | Ahead |
|---|---|---:|
| Blackbox-GM-Command | `chatgpt/c5-source-compatibility` | 1 |
| Blackbox-GM-Command | `chatgpt/campaign-accessibility` | 6 |
| Blackbox-GM-Command | `chatgpt/campaign-recoverable-deletion` | 8 |
| Blackbox-GM-Command | `chatgpt/campaign-versioned-persistence` | 9 |
| Blackbox-GM-Command | `claude/creator-dashboard` | 5 |
| Blackbox-GM-Command | `claude/creator-save-flow` | 1 |
| Blackbox-GM-Command | `claude/creator-settings-dice` | 1 |
| Blackbox-GM-Command | `claude/initiative-modifier` | 1 |
| Blackbox-GM-Command | `claude/project-thread-4j5hxc` | 5 |
| Blackbox-GM-Command | `claude/project-thread-57mkla` | 8 |
| Blackbox-GM-Command | `claude/project-thread-b87dzf` | 2 |
| Blackbox-GM-Command | `claude/project-thread-lyxbhn` | 1 |
| Blackbox-GM-Command | `claude/project-thread-sfetx8` | 36 |
| Blackbox-GM-Command | `docs/inventory-marketplace-architecture` | 2 |
| Blackbox-GM-Command | `inventory-block-5-completion` | 114 |
| Blackbox-GM-Command | `inventory-marketplace-integration` | 6 |
| Blackbox-GM-Command | `shared-inventory-engine` | 5 |
| Blackbox-Publisher | `docs/publisher-foundation` | 11 |
| Blackbox-Publisher | `feature/publisher-workspace` | 20 |
| Blackbox-Publisher | `prototype/vivliostyle` | 1 |
| blackboxprotocol-ttrpg | `photography/run-46998890055-1` | 1 |

Standalone Dice Tray has only main. No entire repository newly excluded; source content on main remains unverified. No gameplay content changed.

### Supplemental branch reconciliation checkpoint — 2026-12-10

Supersedes earlier pending classifications for these branches. Current branch tips identical to PR heads merged into respective main branches:

| Repository | Branch | PR |
|---|---|---:|
| Blackbox-GM-Command | `chatgpt/campaign-versioned-persistence` | #55 |
| Blackbox-GM-Command | `claude/creator-dashboard` | #64 |
| Blackbox-GM-Command | `claude/creator-save-flow` | #65 |
| Blackbox-GM-Command | `claude/creator-settings-dice` | #66 |
| Blackbox-GM-Command | `claude/initiative-modifier` | #27 |
| Blackbox-GM-Command | `claude/project-thread-57mkla` | #67 |
| Blackbox-GM-Command | `claude/project-thread-b87dzf` | #73 |
| Blackbox-GM-Command | `shared-inventory-engine` | #68 |
| Blackbox-Publisher | `docs/publisher-foundation` | #1 |
| Blackbox-Publisher | `prototype/vivliostyle` | #2 |

Exclude `blackboxprotocol-ttrpg` branch `photography/run-46998890055-1` from tabletop source audit: complete changed-file listing contains only product image assets and image manifest; reopen if branch changes. No asset deletion.

Remaining supplemental branches: nine GM Command branches below and Publisher `feature/publisher-workspace`. Changed-file lists screened, but implementation-only classification and substantive parity remain unverified. In particular GM Command `claude/project-thread-sfetx8` contains approved decisions and supplier data; Publisher workspace includes publication templates; architecture/handoff documents require scope review. Code-only changes are not automatically proof of no unique game rules.

- `chatgpt/c5-source-compatibility`
- `chatgpt/campaign-accessibility`
- `chatgpt/campaign-recoverable-deletion`
- `claude/project-thread-4j5hxc`
- `claude/project-thread-lyxbhn`
- `claude/project-thread-sfetx8`
- `docs/inventory-marketplace-architecture`
- `inventory-block-5-completion`
- `inventory-marketplace-integration`

Cumulative: 188 excluded of 205 non-main branches; 10 supplemental and four original divergent branches remain for content disposition, plus three original open PRs. No gameplay changes or merges.

### Supplemental branch content screening — 2026-12-10

Exclude as independent tabletop migration sources (scope classification, not merged status): GM Command `chatgpt/c5-source-compatibility` (PR #76 source extraction/CI), `chatgpt/campaign-recoverable-deletion` (#51 application undo/storage), `claude/project-thread-lyxbhn` (#75 developer handoff, read in full; reiterates original rules authority), `docs/inventory-marketplace-architecture` (read architecture specification; implementation only). Preserve original branches and reopen if changes or specific authority conflicts arise. Publisher `feature/publisher-workspace` reviewed by changed-file inventory and template contents; older publication list is not canonical, no implementation migration; retain pending package specification comparison. GM `chatgpt/campaign-accessibility` (#49) retain for essential clue flags; `claude/project-thread-4j5hxc` (#85) retain pending code-level screening of encounter changes despite notification-focused PR; `claude/project-thread-sfetx8` (#78) retain for supplier provenance, R14 identifies legacy 5-settlement directory versus canonical 78-settlement data; do not treat legacy data as authority. `inventory-block-5-completion` (#86) and `inventory-marketplace-integration` (#82) retain for economic procedure/authority review; unmerged implementation is not approved rules. Earlier OS D11 widget decision does not override later canonical retirement of Condition Rating. No source content transferred. Cumulative 192 exclusions, six supplemental branches pending, four original divergent branches pending, three original open PR branches. Main content review remains pending.

### Targeted canonical comparison — 2026-12-10

Exclude GM Command `chatgpt/campaign-accessibility` (#49) as independent tabletop migration source: essential conclusion designation implements GM-06; canonical GM-06 and destination Investigation.md both preserve minimum two independent routes, preference for three, and destination preserves independent prerequisite and obvious evidence requirements. UI accessibility changes remain in software. Exclude Publisher `feature/publisher-workspace` (#3) as independent tabletop migration source: package specification, publishing pipeline and templates reviewed; twelve-title preset is superseded by canonical F29 publication revisions. No manuscript or gameplay authority inferred. Reopen either exclusion if branch changes or authority conflict arises.

Remaining supplemental branches: GM `claude/project-thread-4j5hxc` (player-facing encounter disclosure comparison), `claude/project-thread-sfetx8` (legacy supplier provenance), `inventory-block-5-completion` (Proposed playtest stock defaults and economic reconciliation), `inventory-marketplace-integration` (transaction procedure authority). No unmerged software behavior promoted to canonical rules. Cumulative 194 exclusions of 205; four supplemental and four original divergent branches plus three original open PRs remain. No gameplay files changed.

### Supplier and economic authority checkpoint — 2026-12-10

Canonical main supplier-branches.json read and parsed: 15 chains, 78 settlements. supplier-master-inventories.json read and parsed: 15 inventories, 176 local item records. GM Command `claude/project-thread-sfetx8` (#78) remains a legacy provenance reference, not a canonical supplier authority; exclude its interface and legacy directory as independent rules sources, retain provenance until item-level reconciliation. F18 main confirms the general paper exchange procedure; GM Command `inventory-marketplace-integration` (#82) remains supplemental pending order/return detail review. `inventory-block-5-completion` (#86) contains Proposed stock policy; no promotion or copying of unapproved defaults. `claude/project-thread-4j5hxc` (#85) remains pending disclosure comparison; GM-02 read but does not establish parity with the application-specific visibility projection. No new unconditional branch exclusions claimed; count remains 194 of 205. No gameplay files changed.

### Pregen and GM reference organization 2026-12-16

Jay explicitly authorized the same organizational restructuring as Cindrix in the Blackbox tabletop repository, preserving links. Starting main `83ab535bed0596561356a465d32ea745d43029d5`. Preserve all 17 character bodies, the original index path and shared ledger/validations; add the individual files; copy the 17 GM-specific source sections/passages to the existing three GM subject documents, with seven GM-only boundary pairs intact and source destinations corrected for the GM folder. Existing GM text and Rules and Mechanics remain unchanged; the copies confer no new mechanical authority. No change to Rev5, rules revision 2026-12-16, approval classifications, setting records, or development assignments. [Freeze exception](../../Development/Mechanical%20Rules%20Freeze%20Record.md#authorized-limited-exceptions) and [development record](../../Development/Development%20Register.md#pregen-and-gm-reference-organization). No human playtesting or additional independent audit claimed.

### Targeted mechanical recovery — ME-01, ME-02, AM-P01 to AM-P07 (2026-12-17)

Jay directed a targeted recovery of the omissions found by the rules and mechanics integrity review. Original `c7802a998b21f92d883dadb69f96e56fb7d1db89` (read-only); Tabletop baseline `5c0fc74`. Authority: the owner's 2026-11-25 decision in the original catalogue ([L963-L967](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md#L963-L967), "I approve what wasn't approved already"), which names the 17 parent ammunition packages, the 57 published specialty variant price bands and the recoverable-arrow/bolt four-tier procedure, and states that it is the latest status authority for those mechanics. The release-scope decision at [L974](https://github.com/Stormchyld2/Blackbox-Protocol/blob/c7802a998b21f92d883dadb69f96e56fb7d1db89/World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md#L974) retains the four-tier system, pricing and ammunition economy. The earlier closeout statement at L858 (the four-tier thresholds "remain outside approval") and the L960 "playtest proposal" wording are dated editorial history that the later approval supersedes; they are not edited. No later owner decision revoking or changing any of this was found in the original repository, and no Tabletop record contains one.

**The "weapon-specific material excluded" entries** (Inventory Rules and Equipment Compendium rows above) are migration scope notes about the public full-file writes of 2026-12-12, not owner decisions revoking approved mechanics, and the 2026-12-13 scope decision excludes operational examples and real-world weapon detail, which these fictional inventory labels and condition tiers do not contain.

| ID | Item | Disposition |
|---|---|---|
| ME-02 | Arrow and bolt condition procedure | **Recovered.** New "Arrow and bolt condition (Advanced and Simulation)" subsection in `Combat.md` carries the four tiers, six-step recovery sequence, soft/hard/extreme impact changes, Standard and Simulation handling, worked example and scope checks from original L596-L628, as approved at L963-L967. Standard play unchanged. Existing expenditure, reload and inventory rules unchanged. |
| AM-P06, AM-P07 | Arrow and bolt packages | **Recovered** to `Inventory Rules.md` ("Arrow and bolt packages"): six reusable projectiles; 0.6 lb, $25-$60 and 0.8 lb, $20-$50 from original L255-L256. Mass, quantity and price **approved exactly as restored by the owner on 2026-12-17 (OD-11)**. |
| ME-01 | 57 specialty ammunition variants | **Recovered** to `Equipment Catalogue.md` ("Specialty ammunition variants"): the pricing policy and price-band text, the 17 parent-to-variant lists and all 57 variant SKUs with factor and price band, byte-identical to original L900-L958, plus the core mechanical lock (variants use the parent's attack, damage and armor application). GM only by owner decision 2026-12-17 (OD-12); players keep normal ammunition purchasing through existing procedures. The per-variant stock and fit commentary, FMJ and JHP storefront variants (original L663-L682, not among the 57; restored in the later 2026-12-17 closeout below) and the unwritten combat effects were not restored and are not approved. |
| AM-P01 to AM-P05 | Generic ammunition archetypes | **Decided by the owner 2026-12-17 (OD-13): retained as historical archetypes only**, consistent with the original supersession statement (L499, L838). Not additional active stock. Source records and provenance preserved verbatim in `Inventory Rules.md`. The evidence that led to the question (proposed heading at L246, L476, L499, L838 and the L963 approval not naming them) is retained here. |

**Not changed.** The unresolved exceptions recorded in the consolidated migration exceptions section (2026-12-12) remain as recorded and were not re-audited: 215 Core products and listings, 181 Dead Zone legacy identifiers, 65 adaptation scenarios and 347 practice records. This targeted recovery does not declare the mechanical migration complete.

**Verification.** The 57 price-table rows were compared byte for byte with the original. `git diff --check` clean. Tabletop has no automated validation suite; link anchors and counts were checked by script and by reading the final diff. The Blackbox SRD draft, reconciled to revision 2026-12-16, was not re-reconciled.


**Owner approval confirmation (2026-12-17).** OD-11: AM-P06 and AM-P07 masses, quantities and price ranges approved as restored. OD-12: the 57-row specialty ammunition pricing table is GM-only; players retain normal access to purchasing appropriate ammunition through the existing equipment procedures. OD-13: AM-P01 to AM-P05 retained as historical archetypes only. Recorded in [Development Register](../../Development/Development%20Register.md#approved-owner-decisions). **Revision date:** 2026-12-17 was set because approved rules text (the arrow and bolt condition procedure) entered `Combat.md`, and Character Creation §7.1.16 requires the date to change whenever an approved rules change is made; it stays.

### Final targeted recovery — FMJ/JHP and ME-02 wording (2026-12-17)

Owner directed (2026-12-17, after `afa0e9c`). **FMJ/JHP storefront records (original L663-L689) restored** to `Inventory/Equipment Catalogue.md` (GM-only block, following OD-12): the design scope, the 17-parent applicability table in source wording (special-order, "not default stock", "not standard stock", "less common", ".22 LR not offered, use AM-C08-SOLID and AM-C08-HP", shotgun and muzzleloader "Not applicable"), the gameplay balancing boundary and the realism audit, with no combat effect, stock or ammunition mechanic added.

**Pricing.** Authority: the owner's pricing policy (original L856, "APPROVED AS GAME ECONOMY"): FMJ ×1.00, HP ×1.20, both endpoints of the parent range, nearest whole USD. That rule was first checked against all 57 existing rows and reproduces every one. **Superseded pricing evidence, preserved here:** the original design scope stated "They share the parent AM-C package count, weight estimate and base price range provisionally until market-economy balancing", and the realism audit stated "Prices for niche variants are pending review rather than fabricated fixed markups." These two statements were removed from the catalogue text, which carries the later policy; the equal-price statement is superseded by the policy (original L856 is later and explicit about HP ×1.20). Prices are shown only where the source gives a variant ID. None is shown for AM-C08 (not offered), AM-C10 to AM-C12 and AM-C15 (not applicable).

**Ambiguity stopped, not decided.** AM-C14 (.338 Northfield Magnum): the source gives no FMJ or JHP variant ID ("FW-020 only" and "Fictional dedicated cartridge; compatibility specified"; "Specialty variant stocking remains conditional"), so the source cells are preserved and no price or classification was added. Also unresolved: AM-C16 and AM-C17 carry "linked-feed specialty loads need explicit approval" while the 2026-11-25 approval does not name them individually; the prices follow the policy and the stock classifications ("not standard stock" for JHP) are the source's.

**ME-02 wording.** The Combat subsection now carries the original wording of the six steps, tier table, Standard, Simulation, worked example and balance paragraphs. The only remaining differences from original L596-L628: the heading; the status paragraph (the "pending owner approval", "proposed" and "not previously approved canon" statements replaced by the approval record, and the Standard-unchanged statement); "Proposed" removed from the "Condition tiers" label and step 4's "Condition change" label; "This proposal ... requires explicit sign-off" replaced by "This procedure is compatible ..."; a pointer to the Inventory Rules packages; and the approved L965 clarification "Unrecovered items are unavailable, not automatically destroyed" added to step 6 (step 2 already says "not necessarily destroyed"). No threshold, recovery outcome or Standard rule changed.

**Revision date** 2026-12-17 retained. **SRD:** `Publications/Licensing/Blackbox SRD.md` left unchanged; its reconciliation date remains 2026-12-16 and publication synchronization has not been verified.

**Owner decisions closing the recovery's open items (2026-12-17).** OD-14: AM-C14 conditional stocking preserved; no FMJ/JHP variant IDs, prices, availability classifications or mechanics added, so the ambiguity above is resolved by preservation. OD-15: AM-C16 and AM-C17 linked-feed specialty loads and their approved pricing retained as GM-authorized special-order options, not routinely available stock; source qualifications preserved. OD-16: the detailed FMJ/JHP storefront table is GM-only; players retain normal ammunition purchasing through existing procedures. OD-17: SRD synchronization deferred until the mechanical migration is substantively complete; the SRD was not modified and its reconciliation date remains 2026-12-16. Decisions recorded in [Development Register](../../Development/Development%20Register.md#approved-owner-decisions). The earlier statements above are retained as source evidence. **This closes the ME-01/ME-02 targeted recovery only; the overall mechanical migration is not declared complete.**

### Remaining mechanical migration — Phases 1 and 2: the four exclusion sets (2026-12-17)

Baseline `5549203`; original `c7802a998b21f92d883dadb69f96e56fb7d1db89` read-only. This entry updates the 2026-12-12 "Consolidated migration exceptions" and the PP-029 exclusion table, which are retained as history. It does not declare the migration complete.

| Set | Original authority | Finding and disposition |
|---|---|---|
| A. 215 Core products and 215 listings | `CORE-INVENTORY-CATALOGUE.json`; owner-authorized Finding 004 (2026-12-16, commit `7a6bb10`) rejected the permanent omission | **Already recovered; the earlier "excluded" status is superseded.** Re-checked 2026-12-17 against the JSON: all 2,274 products have a catalogue row with identical price and weight; all 2,360 listings are present (2,145 in retailer tables, 215 in "Recovered contemporary retailer and Signal Lost access links", whose era codes and stock match; 18 source nulls appear as a dash). Recovered records stay GM-only, reference-only and review-required. Operational specifications, detailed compatibility and item descriptions for those groups were not copied. |
| B. 181 Dead Zone legacy IDs | `DEAD-ZONE-CATALOGUE.json`; Finding 004 | **Already recovered; superseded.** All 631 legacy products, 176 local items and 2,966 supplier links (2,417 retained plus 549 recovered) are present: 549 recovered link rows and 181 recovered pricing rows were counted. |
| C. 65 adaptation scenarios | `OCCUPATION-INDEX.json`, `sourcebook.adaptationExample`, same source layer and status as the 287 already transferred. Owner decision D7 (2026-12-13) allowed Proposed new authorship only "for what cannot be recovered". The withholding itself was an automatic-review rejection (2026-12-12), not an owner decision | **Source recovered.** The 65 stand-ins differed from the source: none had the source scenario text, and 27 of 65 differed in skill, context, deficit or milestone count. The 65 source records are restored as the active entries in `Occupations.md` in the template that reproduces all 287 existing entries exactly (checked 287 of 287). Each stand-in is retained verbatim, not active, in a quoted provenance block under its occupation (no stand-in line lost). Screened: abstract fictional scenarios with no procedure; the cybersecurity, lock-making, chemistry and smuggling entries (O-107, O-155, O-083, O-129, O-251, O-254) are the most sensitive and are flagged for owner review of audience only. |
| D. 347 practice records | Same source layer (`resourceRequirements.occupationPractice`) and D7 condition | **Source recovered.** All 347 stand-in keys (occupation, competency, level) exist in the source. The source rows are restored; 1,369 of 1,370 rows now equal the source. The one difference, O-283 G-099 level 3, is a pre-existing approved text correction (the approved G-099 change recorded in the Q1 parity table) and was not touched. The 347 stand-ins are retained, not active, in "Proposed practice stand-ins (D7), not active" in `Advancement and Training.md`. Three source rows mention "weapon" only as "nonweapon stock" (forging). |

**Authority and limits.** No explicit owner approval of the individual source examples was found; approval rests on the identical source layer and status as the 287 and 1,023 records already accepted, and on D7's own condition. If the owner disagrees, the stand-ins are intact in the provenance blocks and can be reinstated. No mechanical value outside these 65 examples changed.

**Phase 1 inventory of the other items in the 2026-12-12 exceptions, from existing records only; not re-verified here.** Competency assessment and resource records (550) were recorded as complete and Proposed in 2026-12-13 remediation, and the 2,750 numeric progression rows as verified; the F09B skill examples (30), F12A values (author directive 2026-12-13), F12B and F12 Suppress (AR-16, AR-17), GM-02 and the A2.2 scene are recorded as resolved or Proposed; permanent exclusions by classification are retailer planning targets, software and operational detail, F12C task examples and F15A–C operational detail. These dispositions have not been independently re-compared against the source in this entry.

**Not done in this entry.** Phase 3 (remaining rules comparison), Phase 4 integration check, Phase 5 character sheet reconciliation, Phase 6 SRD (deferred, OD-17) and Phase 7 completeness review. Checks run: scripted identifier, price, weight, listing, count and text comparisons against the JSON sources; `git diff --check`. No playtest.

#### Authority correction and audience review for sets C and D (2026-12-17)

**Owner-authority correction.** The recovery of the 65 source adaptation examples and 347 source practice rows is accepted as a **preservation action only**. Matching the status of neighbouring records does not establish owner approval, and the earlier sentence resting approval on the shared source layer is withdrawn. Original evidence searched in `c7802a998b21f92d883dadb69f96e56fb7d1db89`: DESIGN-NOTES section 6.5 (L1276-L1282) records that all 352 `sourcebook` layers were "individually authored" and completed 2026-11-25 in review batches 6.5-B01 to 6.5-B14 (`OCCUPATION-REVIEW-CHECKPOINT.md`, 352 of 352 reviewed). It describes authoring and review, not an owner approval, and it labels the related alternative-skill convention "proposed, pending Jason's review". No owner decision approving the per-occupation adaptation examples or practice descriptions was found in `OWNER-DECISION-LOG-2026-12-02-03.md`, the decision matrix, the handoff prompt or the occupation tooling notes. **Classification: source-authored, owner approval undocumented, for these 65 examples and 347 rows, and equally for the 287 and 1,023 transferred earlier.** They stay as restored and the D7 stand-ins stay inactive provenance; nothing is reversed or promoted. The classification is **an unresolved owner decision**.

**Audience review of the six flagged scenarios.** Each source scenario, feasibility note, milestone and practice row was read in full (O-107, O-254, O-083, O-129, O-155, O-251). All six are abstract tabletop scenarios: fictional, supervised or reviewed by a named assessor, stated as outcomes, with no technique, reagent quantity, tool sequence, exploit, route or other actionable real-world procedure. O-107 and O-254 describe isolated-lab and sandbox practice without method; O-155 states making a ward lock as a milestone outcome without steps; O-083 and O-129 name test goals and safety drills without formulas; O-251 is barter tallies and journey planning. No issue was identified, so nothing was removed, rewritten or reclassified.

#### Owner decision OD-18 and verification of the recovered records (2026-12-17)

**Owner decision (2026-12-17).** The owner approved the recovered 65 adaptation scenarios and 347 practice records as active tabletop content, provided each is confirmed against the original intended source and no earlier owner rejection or later approved supersession applies. The O-283 G-099 level 3 correction is preserved. The D7 stand-ins remain inactive provenance.

**Conditions checked (existing records only; no approval inferred from neighbours).**
1. Source. The restored text equals `Mechanics/Characters/OCCUPATION-INDEX.json` at the pinned commit `c7802a9`. The 1,370 practice keys (occupation, competency, level) equal the 1,370 baseline grants exactly. Of the 65, 36 Blackbox Protocol-origin and 13 Signal Lost-origin examples conform to the approved source deficit table and the Signal Lost to Dead Zone rule, with no mismatch. The other 16 are Dead Zone local-context cases that the table does not cover; they are untested, not contradicted. Milestones equal the deficit divided by 5 in all 352 records.
2. Rejection. No owner rejection of these records in the original repository or in Tabletop Development, Owner Decisions or this register.
3. Supersession. The only relevant later change is the retired CCDD-19 global gate (approved 2026-11-26 revision). None of the 65 or 347 contains gate language.

**Result.** Conditions met for all 65 and 347; no record with conflicting authority identified. **Flagged, pending owner:** the held resource-rule and catalogue-requirement text elsewhere in the source still cites "CCDD-19 CDR thresholds" against the retired gate (not restored; unresolved as already recorded).

#### Phase 3 Group 1 (character creation, attributes, skills, occupations): occupation fields (2026-12-17)

Source `OCCUPATION-INDEX.json` (`c7802a9`) against `Occupations.md` "Occupation details". 252 detail blocks already equal the source; 99 held some fields and every existing line equalled a source line. Restored 153 held field lines (alternative-skill rationales, experience, credentials, authority, specialist training, advantage descriptions and limits) in those 99 blocks, in the existing template. Screened for weapons, poisons, explosives and intrusion wording; all are short qualification statements that require documented training or grant nothing, with no procedures. Classification: source-authored, owner approval undocumented (same as the 287 and 1,023); preservation action, not an approval. **Not restored:** O-234 Hazardous Materials Technician has no detail block (earlier register line: "No additional section for O-234"); 7 source fields remain absent and the reason for the exclusion is undocumented. Pending owner.

#### Phase 3 Group 1 (continued): F09B, A2.2 and PP-029 (2026-12-17)

**F09B.** Compared with `Rules/Characters/F09B-General-Skill-Examples.md` (`c7802a9`): all 30 skill rows (scope, three difficulty examples, not-this-skill) equal the source, and the six worked checks are present. Only the §8 judgment-call register was absent; restored in `Skills.md` as Proposed. §9 (automated test reference) is software-specific and permanently excluded. Status stays Proposed.

**A2.2.** The original scene is one benign abstract row (three armed opponents, no weapon procedure). Recorded in `Human Playtest.md` as a source record; the Proposed replacement stays the playable scene because the original depends on GM-02, whose transfer is unconfirmed (Group 3).

**PP-029 classification table.** Entries labelled Permanent are classifications written during migration. I found no owner decision approving them as permanent exclusions, so they are not treated as authorized exclusions: only the software and application design row is permanent under the paper-only directive. The F12/F15 operational-detail, F12A table values, F12C examples and withheld ID rows are examined in Groups 3 and 4 against the source. Pending owner: authority for permanent classification of those rows.

#### Phase 3 Group 2 (competencies, assessments, advancement, training) (2026-12-17)

Source `SKILL-NOTES.md` (550 records) against Competencies, Advancement and Training and Competency Assessment Approval. Resources text equals the source for 541 of 550 records; the 9 exceptions are G-100 (D2) and SL-G-013 to SL-G-020 (reassigned with the family corrections). Assessment evidence type and focus equal the source for all but the 17 Proposed family corrections and G-100 (37 apparent differences were capitalization only). The per-level I to V text is the shared family template with the competency title substituted, as the source wrote it. Effective-hour and active-day progression rows were verified earlier (35 rows). F10B, the open-learning rules, the training progression revision and F10C: every substantive sentence is present; the remainder is software or test-harness commentary (permanently excluded) or document headers.

**Correction.** Added the source resources, evidence type and focus for the 18 records the Proposed corrections replaced, as inactive provenance. **Pending owner:** confirm the 17 family corrections over the source families (SL-G-013 to SL-G-020, G-186, G-198, G-159, G-060, DZ-P-017, DZ-P-018, P-137, P-139, P-140).

#### Phase 3 Group 3 (combat, damage, F12A and F12B, Suppress, GM-02) (2026-12-17)

**Corrections to earlier notes.** The F12A values, F12 Suppress and the F12B conditions, area effects and vehicle rules are already in `Combat.md` (author-authorized recovery recorded under PP-029 and AR-16/AR-17); the PP-029 line "F12A per-class range modifiers not transferred" is superseded by that recovery. My Group 1 note that no author acceptance of permanent classifications was found stands: the register's PP-029 acceptance criterion was never marked accepted.

**Compared.** F12, F12B, F12C, F11, F11A against the destination text. Substantive sentences are present. The unmatched remainder is line-split text, test references, analytical probability figures (source analysis, not rules), digital-implementation notes and judgment-call index lines whose items are present in the sections they index. Weapon class harm, range bands, conditions, area effects, vehicle collision, Press, Suppress, reload and jam handling: present. The sentence "do not assume one Standard use equals six loads" is covered in meaning by the Standard-mode ammunition accounting (a six-pack is a purchase unit, not a conversion). The numeric values in original GM-02 (cover, damage table, armor cap of 3, initiative, force-clash table) equal the active owner files.

**Corrected.** Original GM-02 is preserved verbatim as an inactive source record (GM only) at the end of `Game Master Rules.md`, because the active GM-02 sections rewrite it ("recovered and expanded"). Its Manageable, Dangerous and Severe labels differ from the active Manageable, Serious and Grave; not changed. **Pending owner:** which danger labels are authoritative. A2.2 stays on the Proposed replacement until that and GM-02 are settled.

#### Phase 3 Group 4 (equipment, crafting, economy, survival, vehicles) (2026-12-17)

**Equipment archetypes.** All 146 EQ rows in `EQUIPMENT-CATALOGUE.md` exist in Inventory Rules. 130 equal the source. 16 rows (EQ-031, 032, 034, 049, 050, 052, 098 to 107) carried a uniform stand-in sentence ("Use applicable fictional equipment, access and action rules; no new combat or task modifier.") and "source archetype record" in place of the source gameplay note and description. Restored the source gameplay note and description in those rows; availability, weight and price were already equal. Notes are abstract harm profiles and access notes consistent with the class profiles in Combat (EQ-103 handgun and EQ-104 long gun match the F12A range table). The source note for EQ-101 and EQ-102 says "near and far at −20", while the later approved F12A table (2026-11-30) gives bows +0 at near; F12A controls, and the source note is retained as written. **Pending owner:** confirm EQ-101/102 note wording. EQ-096 (armor 1 versus 1–2) is already settled by approved F12A (armor 1). EQ-146 follows D-P2-01 and is unchanged.

**F17D.** The access workflow (six steps), category-specific guardrails and eight validation cases had been withheld; restored verbatim in Inventory Rules. They are abstract marketplace access rules with no weapon procedure and are consistent with OD-12, OD-14, OD-15 and OD-16. The F17D publication-split paragraph is a publication plan and was not restored (publication files untouched).

**Crafting and construction data.** 85 material packages: all 1,289 populated fields equal the source. 16 specialist tool candidates: equal except the source's software file-path references in availability. Recipe, material, discipline and construction-family identifiers: 90, 174 and 27, all present. The 45 unresolved package references are unresolved in the source itself (no package quantity); no estimate added.

**Economy, survival, property, travel.** F17B/C, F18, F18C, F19, F19A, F19C, F19D, F20 to F20D, F22A to F22G compared by sentence. Unmatched sentences are software behaviour (stock sync, notifications, Android and browser features, test fixtures) or verification status text, excluded for the paper-only repository; the rule sentences checked (half-ration rule, Signal Lost market states, purchase limits, per-audience standing) are present in condensed wording.

#### Phase 3 Group 5 (settlement, faction and GM procedures) (2026-12-17)

**Compared.** F22A to F22G, F23, F23A, F24, F25, F26, F28 to F28B, Session Zero and GM-01 to GM-18, by sentence. Unmatched sentences are software and verification text (fixtures, notifications, Android and browser behaviour, test results), which the paper-only repository excludes. The rule sentences checked in F23, F24 and F28 (hidden events give no GM-only knowledge, simultaneous events, blocked events, era thresholds give eligibility only, people are never bought, Proposed procedures excluded from presets, module disable keeps event records) are present in condensed wording. GM-13 handouts, GM-14 and GM-16 are present.

**Corrected.** The active GM-15 recovers and expands the source, so the original GM-15 (resolution desk reference, six worked examples and the example of play) is preserved verbatim as an inactive GM-only source record in `Game Master Rules.md`. No active text changed.

**Not examined here.** The A2.2 scene and GM-02 danger labels are recorded under Groups 1 and 3.

### OD-19 reconciliation — 2026-12-17

Owner authorization OD-19 (bounded implementation authority, six items). The owner decided what was authorized; the findings and dispositions below are my implementation findings from the source at `c7802a9`, not owner decisions.

| Item | Discrepancy | Authority and evidence | Correction | Disposition |
|---|---|---|---|---|
| 1 O-234 | Block missing from `Occupations.md` though its package existed | Source `OCCUPATION-INDEX.json` profile is valid; no exclusion or supersession found. Owner approval of the profile is not documented | Hazardous Materials Technician block restored verbatim (Q9, V5) | Resolved (source-authored; owner-approved 2026-12-17, OD-20) |
| 2 Seventeen family corrections | Proposed reassignments awaiting judgment | Examined individually against family definitions and each competency's evidence | 16 accepted and recorded in a table in `Competency Assessment Approval.md`; originals kept as inactive provenance. SL-G-014 (16 to 12) not accepted: family 16 retained by owner decision (follow-up below). G-100 not reopened | Resolved |
| 3 GM-02 labels | Original used Dangerous/Severe; active text uses Manageable/Serious/Grave | Both sets are qualitative with no number, roll or threshold | Four broken anchors fixed; original GM-02 record annotated as wording-only. No mechanic changed | Resolved |
| 4 EQ-101/102 | Notes said near and far at −20 | F12A (Combat): bow engaged −20, near +0, far −20; crossbow engaged −10, near +0, far −20 | Notes corrected; original wording kept as inactive provenance; no other active file conflicted | Resolved |
| 5 PP-029 | Exclusions called permanent without recorded authority | See table below | F15A, F15B, F15C and the retailer registry and expansion plan recovered verbatim as inactive source records | Partially Resolved |
| 6 CCDD-19 | `resourceRule` in 352 profiles cites CDR thresholds as mandatory | Advancement and Training (approved 2026-11-26 revision): CDR affects training slot capacity only; the gate is retired | Active wording was already corrected; original sentence kept as inactive provenance. No threshold invented. The per-resource `catalogueRequirement` strings contain no CCDD-19 text | Resolved |

#### PP-029 exclusions re-examined

| Exclusion | Controlling authority or justification | Result |
|---|---|---|
| Software, application design, implementation | Owner direction: no software content in the paper-only repo | Permanent, justified |
| Retailer planning targets and department guidance | Source status states they are planning targets, not stock or play rules | Recovered as inactive source records (`Inventory Rules.md`); not active rules |
| Operational weapon, security and intrusion detail; per-model firearm statistics | Review rejected an earlier public write; no owner ruling excludes it | **Unresolved.** F15A to F15C recovered as inactive source records; per-model firearm statistics not re-examined and not declared permanent |
| F12A per-class range modifiers | Already recovered (Combat, OD-19 item 4) | Resolved |
| F15A–C detailed grades and procedures | Source status: Stage 1 scope approved, grades Proposed | Recovered verbatim as inactive source records (`Investigation.md`); which set is active is an owner decision |
| F12C task examples | F12C has no task-example section; group procedures present | Nothing to restore |
| Withheld product, listing and supplier IDs | Recovered earlier by Finding 004 | Resolved |
| Kit items without catalogue row; package holds; EQ-146 variants; visibility differences | Not rules gaps; handled as recorded | Unchanged |

**Open for the owner.** Whether the F15A–C source set replaces the 2026-12-13 Proposed stand-ins; whether per-model firearm statistics from the source are wanted in the tabletop; SL-G-014; approval of the O-234 profile. (SL-G-014 is settled in the follow-up below.)

### Phase 5 and OD-19 follow-up — 2026-12-17

Owner direction of 2026-12-17 (09:59). Owner decisions are marked; the rest are my implementation findings.

#### Character Sheet Rev5 reconciliation (Rev5 stays Provisional, no layout change)

Checked against the active rules by reading the five page images and the rule files. No transcription or calculation error was found, so Rev5 is unchanged.

| Page | Checked | Result |
|---|---|---|
| 1 | Skill list and governing attributes; derived formulas; creation budget; skill ceilings; deterioration default; Resolve label; water counters 2 / 3 / 5 and food counters 4 / 7 / 21 | Match Skills, Attributes, Character Creation and the Survival deprivation lookup |
| 2 | Level bonuses +0 / +5 / +10 / +15 / +20; slot base 2 / 3 / 4; thresholds 10k +1 to 400k +6; retraining 1 / 1 / 2; adaptation milestone −5 | Match Advancement and Training (MC-05) and Game Foundations (milestone removes 5 deficit points) |
| 3 | Athletics bonus bands 40 / 55 / 70 / 85; four load bands and their skill, movement and foot-travel effects; over 150% and 200% lines | Match Inventory Rules sections 2 and 4 |
| 4 | Starting funds $2,500 / $1,500 / 100 BVU; Means and cash exclusive; no new grant at era transition | Match Economics and Trade (F18, starting funds by era, D1) |
| 5 | Language ratings 0 to 5 and ceilings 20 / 40 / 60 / 80 / 99; modalities; fields added in Rev5 | Match Character Creation language rules and the Rev5 field list |

No design decision arose that needs the owner for Rev5. The language ceilings are provisional in the rules, and the sheet labels them provisional.

#### SL-G-014 (owner decision)

Family 16 retained. The proposed change to family 12 has not demonstrated a classification error and is not to be implemented without new evidence. The active assignment table and the active resource row in Advancement and Training were returned to the original family 16 wording, so the source record is the active text again. No other family changed.

#### O-234 compatibility check (no mechanics altered)

Source recovery is not owner approval, and this record does not claim approval. Verified against the framework: Q9 (responder training, supervised experience, no automatic authority) and V5 (obvious identification without a roll; no free resources) match the block's wording; Endurance is a valid skill; the fixed primary allocation 30 + 25 + 20 + 15 + 10 totals 100 and its Science and Search match the governing skills of P-074 (Science) and G-168 and G-167 (Search); baseline CDR 4,700 recomputes from the catalogue (P-074 complexity 5 at III, 3,500; G-168 and G-167 complexity 2 at II, 600 each); no prerequisite is listed for the three grants. Compatible. The profile remains source-authored, approval undocumented.

#### F15A to F15C: recovered source against the 2026-12-13 Proposed stand-ins

| | F15A (physical entry) | F15B (technology intrusion) | F15C (infiltration) |
|---|---|---|---|
| Preserved in both | Never a dead end; consequences declared before the roll; law separate from ability (F16A); D100 on existing skills at R03 difficulty; R02 extended tasks with targets 3, 6 or 10; essential information keeps another route | Same principles; D100, R02 and R03 on Computing, Electronics or Communications; three alert states Quiet, Noticed, Locked down; one step per plausible detection; Locked down closes that way in; P-105 and P-106 defensive | Beats as the unit; one lead check per beat or an F15A or F15B task; prepared advantage lowers difficulty or adds a bonus once and does not stack; failure adds a complication and leaves a way forward; F16A, F23 and F24 afterward |
| In the original only | "Many ways in" principle; the barrier, detection and response parts; security grades 0 to 4 with difficulty, target, interval and tools; detection types and response arrival times; −20 without tools; forcing and breaching table; worked example; judgment register | Skills table; system grades 0 to 4 with difficulty, target and intervals; Noticed −10 to the next check; defender response times; defence and recovery (notice, trace, reduce alert, recover); worked example; judgment register | Five phases; preparation entries (information, access, tool, distraction) at +5 each for one beat, capped at +10 with helpers; roles; 3 to 6 beats; strong result gives +5 free advantage; fallback gives +5; alert −10 at Noticed; worked example; judgment register |
| In the stand-in only | Step list that omits the grade scale | "No numerical alert modifier applies"; GM returns the alert to Quiet only when the fiction removes the cause | Preparation lowers difficulty one step instead of +5 each; no numerical alert modifier |
| Later approved decisions | Stage 1 task-scope ruling (existing skills and competencies, EQ-052 wording unresolved) supersedes the original's Mechanics or Streetwise "higher of" proposal | Stage 1 alert-scope ruling: three states only, transition needs plausible fictional detection, one event resolved once, no new alert pool or universal response timetable | Stage 1 alert clarification applies; no new skill or bonus |
| Actual conflicts | None in the grade scale; it is Proposed in both its source and the stand-in | The original's alert rises on any critical failure and says defender response runs "in minutes" or "30 minutes to a few hours", against the ruling that a failed check alone does not establish detection without relevant monitoring and that there is no universal response timetable; the original Noticed −10 is a numeric effect the ruling leaves at its review status | Original +5 per entry and alert −10 at Noticed against the stand-in's one-step difficulty reduction and no alert modifier; the original critical-failure alert rise has the same causality question as F15B |

Neither version is ready for owner approval as it stands. The stand-ins are shorter, entirely Proposed, and omit the grade tables and numbers the source carries. The source carries the same Proposed status for its grades and intervals, and three of its alert and response rules need the owner's reading of the Stage 1 ruling before they could be activated. Nothing was replaced, deleted or promoted.

**Decisions for the owner:** (1) keep the stand-ins as active, or activate the source grade scale and tables (original numbers, still playtest required); (2) whether the source's critical-failure alert rise and response-time tables are consistent with the Stage 1 "no universal response timetable" ruling; (3) preparation: +5 per entry (source) or one difficulty step (stand-in).

#### Per-model firearm statistics: compatibility assessment

The source file `FIREARM-COMBAT-STATS.json` is marked "Approved by Jason 2026-11-30, playtest required", with the F12A file as the source of truth for the rule text. It holds 24 fictional models. Compared field by field with the active `Combat.md` entries and tables: names, classes, harm profiles, capacities, feeds and Press or Suppress tags match for all 24 (FW-001 to FW-024); the per-model range bands equal the F12A class table for every model; and every reload cost equals the active feed table. The only items not already written per model are the profile basis ("canon class default" or "approved exception" for light rifle, SMG and PDW), the explicit band tuple, and the handling text. It is a per-entry copy of the same system, not a competing one, and not optional simulation detail: it adds no value that differs. It contains no real ballistic or manufacturing data. The full table is preserved as an inactive source record at the end of `Combat.md`; nothing was activated or discarded.

**Design choice for the owner:** leave it as an inactive reference record, since every value is already active through the class table and entry list; or add the band tuple and handling to the active firearm table as columns, which would duplicate the class table.

#### PP-029 disposition after this follow-up

Software-only exclusions stay permanent. The weapon and intrusion material is not declared permanently excluded: the F15A to F15C source set and the firearm statistics are preserved as inactive source records, pending the owner decisions above. Per-model firearm statistics were previously labelled "Permanent"; that classification is withdrawn. No inactive record was reactivated.

#### History references

The five broken links in `Worldbuilding/Organizations.md` are acknowledged and left untouched, reserved for the owner's history reconciliation. No History file was modified.

### Phase 7 preparation: F15A to F15C reconciliation and decision package — 2026-12-17

No rule text changed in this step. File references are to `Rules and Mechanics/Investigation.md` (active stand-ins L39 to L50, L71 to L76, L95 to L104; recovered source records L148 onward).

#### F15A to F15C section-by-section reconciliation

Controlling owner decisions: the Stage 1 task-scope ruling (F15A source L256) and the Stage 1 alert-scope ruling (F15B source L362; F15C alert clarification, active L93). Both state that existing numerical effects and detailed grade and interval proposals remain at their existing review status. The 2026-12-13 stand-ins are migration authorship marked Proposed (D-P2-07 was a review disposition, not an owner ruling on values). The source numbers are also Proposed. Neither is owner-approved.

| # | Topic | Source wording (source L) | Active stand-in | Controlling decision | Conflict | Recommended disposition |
|---|---|---|---|---|---|---|
| 1 | Security grades 0 to 4 (F15A) | Five-row table: difficulty Routine/+10, 0, −10, −20, −30; targets n/a, 3, 6, 6, 10; intervals n/a, 1, 1, 5, 10 minutes; tools (L177) | None. Active text says R02 targets 3, 6 or 10 and "The vault does not use the security-grade scale named above" (L41), which points to a scale the active file does not contain | Stage 1: grade values remain Proposed | None with the ruling; active L41 refers to an absent scale | Restorable unchanged as Proposed |
| 2 | System grades 0 to 4 (F15B) | Same difficulty ladder; targets n/a, 3, 6, 6, 10; intervals n/a, 10, 10, 30, 60 minutes (L287) | None | Stage 1: Proposed | None | Restorable unchanged as Proposed |
| 3 | Routes and skills (F15A 4, F15B 2) | Mechanical bypass: Mechanics, "or Streetwise, whichever is higher" (L191); Stealth against Search; Athletics for forcing | "Relevant existing skill ... chosen from the fiction" | Stage 1 task scope (owner-approved): select by actual task, not highest percentage; EQ-052 wording unresolved | Source "whichever is higher" conflicts with the ruling | Restore with the ruling controlling; mark the "higher" wording superseded. Needs owner confirmation |
| 4 | Detection types and response arrival (F15A 5) | Five detection types; response times 10 to 20, 8 to 15, 2 to 5 minutes, police 10 to 20 or none in Dead Zone (L206) | None | Alert-scope ruling: "no universal response timetable" | Interpretive: the table is chosen per situation by the GM, not universal, but it is a timetable | Owner decision (see D3) |
| 5 | Forcing and breaching (F15A 6) | STR checks at −10 or −20, targets 1, 3, 6, loud, harm only through F13 Low profile on critical failure (L228) | None | None; Proposed | None | Restorable unchanged as Proposed |
| 6 | Critical failure, F15A | Mechanism jams (grade +1) or a tool use is lost (L191) | None | None | None | Restorable unchanged as Proposed |
| 7 | Alert causality (F15B 5) | Alert rises on an ordinary failure only where the system has active monitoring, on any critical failure, and on an R04 roll of 1 to 3 (L316) | "A failed check alone does not move it"; moves one step on plausible detection or response | Alert-scope ruling: a transition needs plausible fictional detection or institutional response; a failed check alone does not establish detection where no monitoring, witness or response exists | Only the "any critical failure" trigger can fire with no monitoring | Owner decision (D2) |
| 8 | Noticed effect | Next foothold or objective check takes −10 (L316) | "No numerical alert modifier applies" (L73) | Ruling: existing numerical effects remain at their existing review status | **Actual conflict:** the stand-in drops a numeric effect the ruling expressly leaves in place | Restore −10 as Proposed. This is the strongest case for restoration |
| 9 | Defender response timing (F15B 5) | Noticed: 30 minutes to a few hours; Locked down: minutes if on duty (L316) | None | Ruling: no universal response timetable | Likely conflict: a fixed timing per alert state is a universal timetable | Owner decision (D3); otherwise keep inactive |
| 10 | Defence and recovery (F15B 6) | Notice (Computing, challenging), Trace (R02 target 3 or 6), Reduce alert, Recover (L330) | "GM returns the state to Quiet only when the fiction removes the cause" | P-105 and P-106 retained as defensive; F09 governs nonstacking | Reduce-alert by check versus fiction-only return | Restore Notice, Trace and Recover unchanged; reduce-alert is part of D2 |
| 11 | Evidence and consequences (F15B 7) | Cover stage; failed Cover or alert leaves a record found by Forensics or Computing (L339) | None | None | None | Restorable unchanged as Proposed |
| 12 | F15C preparation | Each entry +5 on one beat; entries and helpers capped at +10 together (L391) | One difficulty step, no stacking (L100) | None approved | Different Proposed mechanics; neither owner-approved | Owner decision (D4) |
| 13 | F15C Noticed penalty | Next beat −10; Locked down, fallback or leave (L419) | None ("no numerical alert modifier") | Ruling as in row 8 | Same as row 8 | Restore −10 as Proposed |
| 14 | F15C critical failure and free advantage | Critical failure complication and alert +1; strong result gives +5 free advantage (L419) | Failure adds a complication; alert follows the intrusion procedure | Ruling as in row 7 | Alert rise on critical failure as in row 7 | Part of D2; free advantage restorable as Proposed |
| 15 | F15C roles, fallback, exit | Six roles; +5 on first beat after a declared fallback; chase and stealth exits (L404, L435, L439) | Fallback named in step 1 only; no bonus | None | None | Restorable unchanged as Proposed |
| 16 | Worked examples (all three) | L242, L347, L446 | None | None | Examples use the source numbers, so they go with the grade decision | Restore with D1 |

**Can be restored unchanged (no mechanical decision):** rows 1, 2, 5, 6, 11, 15 and the Notice, Trace and Recover parts of row 10, with their worked examples, as Proposed, playtest required.
**Needs a mechanical decision:** D1 whether the source grade tables replace the stand-ins as the active Proposed text; D2 whether a critical failure raises the alert with no monitoring and whether a check can reduce alert; D3 whether response times are consistent with the "no universal timetable" ruling; D4 preparation bonus (+5 per entry capped at +10, or one difficulty step). Row 3 needs only confirmation that the Stage 1 ruling controls.

#### O-234 approval package

Restored block: `Occupations.md` L7833, "O-234 · Hazardous Materials Technician (Q9, V5)", with the alternative skill Endurance; experience, credentials, authority and specialist-training fields; and the advantage (resource familiarity: recognizing hazardous materials from placards, container types, labels and visible reactions; identification only where obvious; unknown substances treated as hazardous until tested). Package at L2013: P-074 III, G-168 II, G-167 II; primary skills Science 30, Search 25, Medicine 20, Communications 15, Leadership 10; baseline CDR 4,700. Evidence: source profile in `OCCUPATION-INDEX.json` at `c7802a9`; no exclusion or supersession found; Q9 and V5 definitions match; allocation totals 100; governing skills align; CDR recomputes from the catalogue (3,500 + 600 + 600). Owner approval is absent. Recommended: approve as written, or return for revision.

#### Firearm columns restorable without changing F12A

Source: `FIREARM-COMBAT-STATS.json`, "Approved by Jason 2026-11-30, playtest required". Active table `Combat.md` L123 has ID, name, class, profile, loads, feed, tags. These source columns could be added without changing F12A, because each equals what the class table and feed table already give: profile basis; range bands engaged, near, far; reload cost wording; handling. The rapid-fire column duplicates the Press and Suppress tags. Naming differences to settle: the source calls FW-014's feed "chambers" (active: Break-action) and FW-023 and FW-024 "belt" (active: Belt box). All 24 source records are preserved at `Combat.md` L497 with the notation and the playtest requirement. Recommended: restore the four columns with the original notation, or leave as reference. Awaiting approval; nothing activated.

#### Phase 7 readiness

- **Owner decisions:** D1 to D4 (F15A to F15C); firearm columns; O-234 approval; acceptance of the remaining PP-029 classifications (kit items, package holds, visibility differences, EQ-146 variants), still open as recorded.
- **Source-verification tasks:** OD-18 confirmation of the 65 scenarios and 347 practice records against the original intended source; human playtest (none performed).
- **Deferred:** Phase 6 (SRD sync), OD-17.
- **Not blockers:** Rev5 (Provisional, reconciled); the five History links (reserved).

### Phase 7 controlled reconciliation — 2026-12-17

Authorized by the owner's instruction of 2026-12-17 (10:17). Bounded restoration; no redesign.

#### F15A to F15C restored (Investigation.md, all Proposed, playtest required)

Restored unchanged from the source at `c7802a9` into the active F15A, F15B and F15C sections: F15A security grades and tools paragraph; forcing and breaching; the critical-failure setback; the F15A worked example; F15B system grades with the air-gap note; the F15B attempt (Reach, Foothold, Objective, Cover); defence (Notice, Trace, Recover); evidence and consequences; the F15B worked example; F15C roles, fallback and abort, exit and aftermath. Section-number references now name the heading; nothing else was reworded. The owner-approved Stage 1 task-scope ruling was restored to the active F15A, so skills are chosen by the actual task and never by the highest percentage; the source's "whichever is higher" wording for the lock pick set is not restored. The broken reference to the missing grade scale (the vault sentence) now reads: the grade scale is an optional Proposed reference and the procedure stands without it. Not restored (kept in the source record, pending D2 to D4): detection and response tables, the "Reduce alert" bullet, the F15B alert table and its −10, the F15C preparation entries, beats and free advantage, and the F15C worked example.

The F15C worked example was not restored into the active text because it uses +5 preparation entries, which do not match the active one-step procedure. It stays at the F15C source record (worked example) and travels with D4.

#### Owner decisions (not implemented)

| ID | Decision | Alternatives (exact) | Consequence | Conflict with approved rulings |
|---|---|---|---|---|
| D1 | Do the original grade tables drive the procedure? | (a) Keep the stand-in: GM chooses an R03 difficulty from the fiction, R02 targets 3, 6 or 10. (b) Make the source grade tables the default: grade sets difficulty, target and interval for F15A and F15B | (a) loses fixed values; (b) is the source's design, still Proposed, and makes the two worked examples the governing illustration | None. Stage 1 leaves grade values at their review status |
| D2 | Alert causality and defender reduction | (a) Stand-in: the alert moves one step only on plausible fictional detection or response; the GM restores Quiet when the fiction removes the cause. (b) Source: a critical failure always raises the alert; an ordinary failure raises it only with monitoring; an R04 roll of 1 to 3 raises it; a defender's successful check lowers it one step | (b) can raise the alert where nothing is watching and lets a check reduce it | Possible conflict only for the critical-failure trigger with no monitoring, against the Stage 1 alert-scope ruling (a failed check alone does not establish detection without monitoring, witness or response). The reduce-alert check is not addressed by the ruling |
| D3 | GM response-time guidance | (a) None: record the response the fiction supplies (stand-in). (b) F15A response arrival 10 to 20, 8 to 15, 2 to 5 minutes, police 10 to 20 or none in Dead Zone; F15B 30 minutes to a few hours at Noticed, minutes at Locked down | (b) gives the GM defaults | Stage 1 ruling: "no new alert pool or universal response timetable". The F15B per-alert times are the likelier conflict; the F15A per-response-type table is GM-chosen |
| D4 | Preparation bonuses | (a) Stand-in: preparation that changes circumstances lowers the beat's R03 difficulty one step; no stacking. (b) Source: each entry +5 on one beat, entries and helpers capped at +10, Noticed −10 on the next beat, fallback +5 | (b) also decides the Noticed −10 and the fallback +5 already restored; the F15C worked example then applies | The Stage 1 ruling keeps existing numerical effects at their review status, which favours preserving (b)'s Noticed −10; it does not choose between (a) and (b) for preparation |

Where an original mechanic does not affect the active procedure it is preserved: the unchosen alternatives stay in the source record, and the restored fallback +5 and chase +5 stay as Proposed.

#### O-234 for owner approval

Preserved unchanged at `Occupations.md` (block "O-234 · Hazardous Materials Technician (Q9, V5)"). Contents: alternative skill Endurance; the source experience, credentials, authority and specialist-training fields; the resource-familiarity advantage; package P-074 III, G-168 II, G-167 II; primary allocation Science 30, Search 25, Medicine 20, Communications 15, Leadership 10 (total 100); baseline CDR 4,700 (3,500 + 600 + 600). Compatibility verified against Q9, V5 and the catalogue. Approval status: source-authored, owner approval pending. Not promoted.

#### Firearms: four columns verified

Checked all 24 models against the approved F12A text in `Combat.md`. Profile basis equals "approved exception" exactly where the class profile is marked (P), approved by the owner on 2026-11-30 (SMG, PDW, light rifle), and "canon class default" elsewhere. Range bands equal the class range table. Reload wording equals the feed reload table for every feed. Handling equals the one-hand rule for handguns, the two-hand rule otherwise, and the Heavy −10 and −20 entries. No difference. The rapid-fire column is not proposed, since Press and Suppress already express it. All 24 models, their statistics and the November 30 approval notation stay in the source record; nothing was activated.

Naming differences for owner disposition (not resolved by assumption): FW-014 feed, source "chambers", active "Break-action" (the catalogue says "two chambers"; reload cost is the same); FW-023 and FW-024 feed, source "belt", active "Belt box" (same cost). Options: keep the active terms, or adopt the source terms.

#### Unchanged

PP-029 classifications stay as recorded until individually approved. No SRD, History, Worldbuilding or character sheet file was touched. Phase 7 is not complete.

### OD-20 owner approvals — 2026-12-17

Explicit owner approvals of 2026-12-17 (10:22), recorded as OD-20. The owner decided; the verification below is my implementation finding.

| Approval | Implementation | Verification |
|---|---|---|
| O-234 profile approved as verified in the Phase 7 preparation report | Approval line added to the block in `Occupations.md`. Alternative skill Endurance, experience, credentials, authority, specialist training, resource-familiarity advantage, package P-074 III, G-168 II, G-167 II, primary allocation (total 100) and baseline CDR 4,700 are unchanged. The OD-18 Proposed practice records for O-234 in `Advancement and Training.md` keep their own status | Block compared with the source profile before and after; CDR recomputed (3,500 + 600 + 600) |
| FW-014 mechanical feed Break-action, "chambers" descriptive; FW-023 and FW-024 Belt box, "belt-fed" descriptive | Stated in a note under the firearm table in `Combat.md`; the Feed cells were not changed | Capacity, reload cost and statistics for the three models unchanged |
| Four descriptive columns for all 24 models (profile basis, range bands, reload, handling); no rapid-fire column | Added to the active firearm table in `Combat.md`; the 2026-11-30 approval notation and the playtest requirement are carried in a note and in the source record | All 24 rows: first seven columns identical to before; bands equal the F12A class range table; reload equals the feed table; handling equals the one-hand, two-hand and Heavy rules; profile basis matches the (P) marking; capacity equals the source |

No genuine conflict found. The earlier "owner approval pending" statements for O-234 and the "awaiting approval" statements for the firearm columns above are superseded by this record.

### OD-21 and OD-22 implementation — 2026-12-17

Owner decisions of 2026-12-17 (10:25). Verification below is my implementation finding.

#### D1 to D4 (`Investigation.md`)

| Decision | Implemented | Check |
|---|---|---|
| D1 grades | Grade tables for F15A and F15B are active. "Resolving a barrier" and "Resolving an intrusion" take difficulty, target and interval from the grade the GM chooses | Resolution R02 supports targets 3, 6 and 10 ("3 simple, 6 substantial, 10 complex"), progress values +4, +3, +2, +1, 0, the declared setback, routine +1 progress without a roll, and the interval and deadline rules. The R03 ladder has the −10, −20 and −30 steps the tables use. The tables fit the existing procedure; no incompatibility, no new accumulation procedure |
| D2 alert | F15B alert table and Noticed −10 restored; the alert can rise only where monitoring or a plausible detection mechanism could notice; a failed check does not automatically raise it; a critical failure adds complications but raises alert only with a plausible detection mechanism; the Reduce alert action restored with the cause requirement; the same causality applied to F15A detection and the F15C alert. The Stage 1 alert-scope ruling is unchanged | The source's "any critical failure raises the alert" and "monitored failure raises the alert" triggers were narrowed to match the ruling, and each narrowing is marked "owner decision D2" in the text |
| D3 response times | F15A response table and F15B defender response restored as optional GM guidance with the owner's wording; no universal schedule | Stage 1 ruling stated alongside |
| D4 preparation | F15C Preparation (+5 per entry, combined +10 cap with helpers), beats, free advantage, Noticed −10, fallback and the worked example restored; the stand-in step that lowered difficulty one step was replaced | Cap equals the R02 helper cap (two helpers at +5, total +10). The F15C worked example uses grade 2 challenging −10 with +5 preparation and matches the active text. The F15A and F15B worked examples match the grade tables |

The superseded stand-in text (one-step preparation, "No numerical alert modifier applies", the optional-grade sentence) was replaced; D2, D3 and D4 changes to restored wording are marked in the text. Not restored because no decision called for them: the "Many ways in" principle, the three-part security-situation table, the skills table and the F15C five phases; they remain in the source record.

#### OD-22 global occupation approval (`Occupations.md`, `AGENTS.md`)

Coverage verified by script: 352 distinct occupation IDs, O-001 to O-352, split 145 Blackbox Protocol, 86 Signal Lost and 121 Dead Zone. The same 352 IDs appear in the package entries, the detail blocks, the primary allocation chart in `Occupational Attribute Development.md` (352 rows) and the starting-kit table in `Character Creation.md` (352 kits). A single declaration at the top of `Occupations.md` establishes the approval; no line was added to the occupation blocks, and the O-234 approval line from OD-20 was removed as redundant. Occupation content, counts, identifiers, packages, values and era assignments are unchanged (the diff to `Occupations.md` touches only the declaration, the three superseded statements and the removed line).

Superseded approval-pending statements: "Proposed grants and career associations retain their existing status" (`Occupations.md`); "foundation working reference; individual profile editorial work remains separate" (status line, qualified); "generated mapping is a first pass ... do not treat as final occupational data" (marked superseded; its operating rules remain); the O-234 "approval pending" entries (already superseded by OD-20). The attribute-allocation CSV keeps its supplied "Proposed" filename as recorded in the Freeze Record; its classification is approved.

Ambiguities reported, not resolved by assumption: (1) the "Practice by occupation" table in `Advancement and Training.md` (1,370 source rows, of which 347 are the OD-18 records), which is training-record material; (2) the "Occupational adaptation examples" section in `Occupations.md` (OD-18); (3) competency catalogue entries that occupation packages grant, which are competency definitions. All three keep their existing classification.

#### Governance

A narrowly scoped bullet in `AGENTS.md` now requires explicit approvals to be recorded in the Development Register and the content classification. Phase 7 is not complete.

### OD-18 source confirmation and OD-23 (PP-029 and EQ-146) — 2026-12-17

#### OD-18 confirmation (my verification)

Rechecked by script against `Mechanics/Characters/OCCUPATION-INDEX.json` at `c7802a9` (source unmodified). Practice rows: 1,370 in `Advancement and Training.md`, keys (occupation, competency, level) identical to the 1,370 source `resourceRequirements`; 1,369 texts identical, and the one difference is O-283 G-099 level 3, the correction OD-18 preserves. Adaptation examples: all 352 blocks in `Occupations.md` (65 restored plus 287 earlier) equal the source `adaptationExample` in scenario, skill, origin, context, deficit, milestones, basis, feasibility and milestone. No change was made. The OD-18 source condition is met for all 65 and 347; the earlier rejection and supersession checks stand. The only flagged item remains the held CCDD-19 `resourceRule` wording, kept as inactive provenance.

#### OD-23 (owner decision)

The owner stated that the PP-029 classifications and EQ-146 should already have been approved. Recorded as approved: kit items with no catalogue row, unresolved package contents and barter holds, price and channel visibility differences, EQ-146 variants and revision citations, and the software exclusion. This supersedes the earlier "pending owner" and "acceptance criterion never marked accepted" statements. Rows overtaken by later owner decisions (F12A values, per-model firearms, F15A to F15C) stay governed by OD-19, OD-20 and OD-21. Changes: two labels in `Inventory Rules.md`; no value changed.

Interpretation to confirm: I read "EQ-146" as the variants classification (both records kept). The DR-17 bundle was already approved on 2026-12-09 with provisional components, and the older EQ-146 archetype is still labelled proposed; I did not change either status.

### Phase 7 targeted remediation disposition — 2026-12-18

Owner approved targeted remediation and conditional closure only. See the controlling [Development Register](../../Development/Development%20Register.md#phase-7-targeted-remediation-and-disposition--2026-12-18) and [targeted Phase 4 integration evidence](../Audit%20and%20Verification/Phase%204%20Validation%20Matrix.md#targeted-post-recovery-integration-verification--2026-12-18). Five Organization history references now resolve to the matching Core public profiles; restored GM-15 playtest pointer updated. Finding 003 closed in the migration/restoration scope. Finding 004 catalogue identity and listing recovery/readability verified; remaining supporting-field/disclosure boundary awaits owner disposition. EQ-052 remains the expressly reserved task/gear concordance pending owner decision. OD-18 source confirmation, OD-20–24 approvals, Phase 5 Rev5 provisional reconciliation, and OD-17 SRD deferral remain as previously recorded, as modified solely by the separate OD-25 limited SRD 1.7 edit. Human playtest/F36, timings and physical print tests deferred and not closure blockers. Phase 7 not closed; no mechanics changed and no new audit initiated.

### Phase 7 final owner decisions and closure — 2026-12-18

Owner approved recommendations OD-27 and OD-28 in the [Development Register](../../Development/Development%20Register.md#phase-7-final-owner-decisions-and-closure--2026-12-18). This supersedes the earlier open decision statements; no historical source is changed.

- EQ-052: amended only its active archetype skill wording and F15A task-scope ruling. Historical source records remain intact; no price, mass, access, competency, skill value or other mechanic changes. Rules revision 2026-12-18; Rev5 remains Provisional.
- Finding 004: read the pinned original contemporary and Dead Zone master blobs `63b82a3880bbf67edaf39915110e631823aff0d3` and `e537e31fc76d25da4875b79f53d7a0569694592c` at `c7802a998b21f92d883dadb69f96e56fb7d1db89` read-only, under OD-28. All 215 recovered contemporary mechanics fields match exactly; the basic names, price, mass, package and era-code fields match. Reviewed source descriptions, material design, delivery/tax, condition, functional requirements, maintenance, compatibility, and statuses. Added two columns to the existing GM-only recovered product table: tabletop descriptive reference and source delivery / tax class. Preserved original 13 fields exactly for all 215 rows. Dispositions: 101 descriptive texts, 17 named tool references with shared F17/F21 guidance, 24 fictional model references to existing F12A, 44 abstract fit requirements including four source fictional-model associations, 17 existing ammunition-parent references, 10 superseded old-dice references and one superseded EQ-052 description linked to current rules, one unknown description remains unknown. The exact technical specs, compatibility instructions and source-only metadata are not new active mechanics and remain in pinned provenance; no approved tabletop rule is discarded. The 134 source condition records retain condition states and existing repair/failure ownership; no invented wear clock. The earlier AM-C05 source model association differs from approved current mapping (OD-15); preserve current mapping. All 181 recovered inherited product layers equal the corresponding shared source fields; all 181 equipment, 181 pricing, 181 commerce and 549 legacy supplier records exactly match original Dead Zone fields; no inherited duplication needed. Source publication/review/GM-only classifications unchanged.
- Closure: current core catalogue recovery/readability evidence, this bounded source comparison and the owner disposition satisfy Finding 004. Finding 003 previously closed. Phase 7 closes in the approved migration/internal validation scope only. Deferred human playtest/F36, session timing, print tests, later publication extraction, GM-only disclosure review and any remaining generic SRD synchronization stay separate. Mechanical freeze active; no further development phase authorized.

## Phase 6 SRD resumption — 2026-12-18

Owner directed resumption after Phase 7 closure; see [Development Register](../../Development/Development%20Register.md#phase-6--owner-authorized-srd-resumption-and-scoped-verification-2026-12-18). OD-17 is historical deferral, OD-25/26 remain the approved derivative scope. Baseline `93e9e931f4a44647a144b3c035dcb48f43a88136`. Existing SRD 1.7 eleven sections and 43 tables preserved; targeted synchronization of frozen rules and associated scope/F30 metadata, not a new extraction or mechanic change. Probability tables independently enumerated; internal links and table structure checked. No named catalogue additions, new approval classification, changes to owning rules or release. Implementation and readback evidence in Development Log. **Phase 6 formally CLOSED on 2026-12-18 by Jay's explicit owner approval.** Implementation `5fbd68e438fcd115bbc2215fcc8356818b7da4ef`, verified main and log `8ef3959d9764337507a129d7956a0afd31dd3610`. Closure is limited to the approved synchronization scope; release and human testing obligations remain separate and are carried forward in the Development Register. Freeze ACTIVE; no new SRD work or public release authorized.

## OD-29 — Package 1 source restoration and approved dispositions (2026-12-18)

Jay authorized bounded corrections before Package 1 closure. Exact original scale 1–7 labor ceilings, crew maxima and competency gates recovered from DESIGN-NOTES §7.4 at `c7802a998b21f92d883dadb69f96e56fb7d1db89` (blob `e6530996cc1ce96d8a65fa3802650baa477e73e5`); later approved 8–10 and crew/stage precedence retained. Scoped F23A/F19A/F19D/F16A and abstract F15 approvals and dependency reconciliation documented in [Development Register](../../Development/Development%20Register.md#package-1-completion-checkpoint--od-29-2026-12-18). Source kept read-only. SRD coverage and F08/F09 acceptance limited to generic published scope; no full catalogue re-audit, removal or promotion outside the bounded decision. Freeze ACTIVE, revision 2026-12-18. Verification and commit in Development Log. Package 1 formally CLOSED on 2026-12-18, owner Jay's explicit direction. Acceptance implementation `2098e1e8971a0068089db2eefc2a8a04bd32610d`; verified evidence `afef12f0b168882781b8e198ce3d0a030df2b2fc`. Live obligations transferred to the controlling Development Register formal closure section; no release or automatic advancement.
