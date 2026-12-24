# Blackbox Configuration Bundles

Part of the Blackbox reference configuration (CF-044). It states how the source game bundles the independent configuration domains of [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md) under its three profile names. It has no active authority; a derived game may adopt it deliberately or define its own selections. Every value below already appears in the active rules, labelled as a Blackbox reference value, and in the archived slot tables of [Era Profile Configuration](Era%20Profile%20Configuration.md); nothing here is new.

| Domain and parameter | Core | Signal Lost | Dead Zone | Source of the value |
|---|---|---|---|---|
| Character creation: occupational allocation scheme | primary 100, distributed 30/25/20/15/10 | primary 80 distributed 25/20/15/10/10, plus secondary 20 | primary 60 distributed 20/15/10/10/5, plus two secondary 20 each | Character Creation, canonical reconciliation |
| Character creation: secondary distribution | not used | 10/5/5 | 10/5/5 (each secondary) | same |
| Character creation: personal competency budget | 10 | 15 | 20 | same; PS-048 |
| Training capacity: slot base | 2 | 3 | 4 | same (CCDD-12 slot rule) |
| Training capacity: maximum slots | 8 | 9 | 10 | Advancement and Training, MC-05 (archived rows) |
| Training capacity: career retraining subset | 1 | 1 | 2 | same |
| Technology and supply: construction method factor | 0.41 (highly mechanized) | 0.70 (partially mechanized) | 1.00 (low mechanization) | Construction 6.3, PT-10 |
| Technology and supply: availability context order | first | second | third | Inventory Rules, F17D |
| Currency and value: unit | dollars | dollars | VU | Economics and Trade, F18 |
| Currency and value: starting funds | 2,500 | 1,500 | 100 VU | Economics and Trade, Character Creation |
| Local economic condition | functioning markets | disrupted markets (F18C states) | barter, labor and custody | Economics and Trade, F18 and F18C |
| Chronology (optional) | default start year 2026 | after Core | date window begins 2046 | Game Foundations; Inventory Rules F17B |

**Transitions (optional).** The source game's dated chronology, regional thresholds, indicators and forward-only order are in [Regional Transition Configuration](Regional%20Transition%20Configuration.md) (relocated by U19-08, CF-061).

## Restoration

To restore the source game: select, for a character, region, market or project, the values of one column in each domain and use the availability order above. The archived slot tables restore the profile-slot values (285 rows). Worked desk checks that restore these selections and recompute approved results are in the [IS-006 desk verification](../../../Validation/Release%20Acceptance/IS-006%20Evidence/Desk%20Verification.md).
