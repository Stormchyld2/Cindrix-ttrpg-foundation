# Profile Rows - Property and Facilities

Part of the Blackbox reference configuration (owner decision CF-031 and CF-027, resolving the catalogue and era-profile parts of IS-006). Original records relocated intact from the active rules: **era-labelled profile rows**. They have no active authority and no active rule requires them to operate; a campaign supplies its own rows (see [Campaign Profiles](../../../../Rules%20and%20Mechanics/Campaign%20Profiles.md) and [Catalogue Interfaces](../../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). To apply the Blackbox configuration, restore each run below at its stub in the stated file.

Provenance: verbatim from Cindrix revision `bd10d7ae22653adc5fb5ac37e9913ff171ebb837` (the revision immediately before this relocation; the text already carries the CF-032 unit notation VU for BVU); the records' own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded.

---

## Run 1: Rules and Mechanics/Property and Facilities.md, lines 588 to 597 (10 lines)

- SHA-256 of the original text (lines joined by LF): `58df5bfb985373be07337e90536d191acb55a483429c1808d1f62e2ae05d3963`
- Table header in the original (kept in the active file):

~~~~~~
| Facility | Era | Cost rent | Productive value | 25% cap | Reference rent | Cap binds | Margin (cap minus cost rent) |
|---|---|---:|---:|---:|---:|---|---|
~~~~~~

Original text (verbatim):

~~~~~~
| family house | Core | 991 | not defined | not defined | 991 | not evaluated | not applicable |
| family house | Dead Zone | 69 | not defined | not defined | 69 | not evaluated | not applicable |
| kitchen or restaurant | Core | 5,418 | not defined | not defined | 5,418 | not evaluated | not applicable |
| kitchen or restaurant | Dead Zone | 375 | not defined | not defined | 375 | not evaluated | not applicable |
| barn | Core | 4,791 | not defined | not defined | 4,791 | not evaluated | not applicable |
| barn | Dead Zone | 332 | not defined | not defined | 332 | not evaluated | not applicable |
| industrial hall | Core | 26,264 | 1,103,219 | 275,805 | 26,264 | no | 249,541 (10.5 times) |
| industrial hall | Dead Zone | 1,818 | 31,920 | 7,980 | 1,818 | no | 6,162 (4.4 times) |
| workshop | Core | 3,010 | 137,902 | 34,476 | 3,010 | no | 31,466 (11.5 times) |
| workshop | Dead Zone | 208 | 3,990 | 998 | 208 | no | 790 (4.8 times) |
~~~~~~

---

## Run 2: Rules and Mechanics/Property and Facilities.md, lines 615 to 624 (10 lines)

- SHA-256 of the original text (lines joined by LF): `689a54f92728e857eacaa1db23a0a57f75f695c598d98aed5be60b6e1d8564b1`
- Table header in the original (kept in the active file):

~~~~~~
| Facility | Era | Life (years) | Depreciation | Owner return | Upkeep | Depreciation share | Upkeep share | Rent without depreciation |
|---|---|---:|---:|---:|---:|---:|---:|---:|
~~~~~~

Original text (verbatim):

~~~~~~
| family house | Core | 40 | 550.6 | 440.5 | 0 | 55.6% | 0.0% | 440.5 |
| family house | Dead Zone | 40 | 38.1 | 30.5 | 0 | 55.6% | 0.0% | 30.5 |
| kitchen or restaurant | Core | 60 | 660.7 | 792.9 | 3964 | 12.2% | 73.2% | 4756.9 |
| kitchen or restaurant | Dead Zone | 60 | 45.8 | 54.9 | 274 | 12.2% | 73.1% | 328.9 |
| barn | Core | 40 | 825.9 | 660.7 | 3304 | 17.2% | 69.0% | 3964.7 |
| barn | Dead Zone | 40 | 57.2 | 45.8 | 229 | 17.2% | 69.0% | 274.8 |
| industrial hall | Core | 80 | 2477.7 | 3964.4 | 19822 | 9.4% | 75.5% | 23786.4 |
| industrial hall | Dead Zone | 80 | 171.6 | 274.5 | 1372 | 9.4% | 75.5% | 1646.5 |
| workshop | Core | 60 | 367.1 | 440.5 | 2202 | 12.2% | 73.2% | 2642.5 |
| workshop | Dead Zone | 60 | 25.4 | 30.5 | 152 | 12.2% | 73.1% | 182.5 |
~~~~~~
