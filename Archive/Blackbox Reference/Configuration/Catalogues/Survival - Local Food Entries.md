# Survival - Local Food Entries

Part of the Blackbox reference configuration (owner decision CF-031, resolving the catalogue part of IS-006). Original catalogue records relocated intact from the active rules: **Dead Zone local food reference entries**. They have no active authority and no active rule requires them to operate; a campaign supplies its own catalogue (see [Catalogue Interfaces](../../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). To apply the Blackbox configuration, restore the run below at its stub in the stated file.

Provenance: verbatim from Cindrix revision `ad33cab762c401ce2e95bf29e9c1cc76a3bb1b44` (the revision immediately before this relocation; the text at that revision already carries the CF-032 unit notation VU for the source game's BVU, restorable from the [currency record](../Currency%20Unit%20BVU.md)); the records' own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded.

---

## Run: Rules and Mechanics/Survival.md, lines 623 to 1108 at that revision (486 lines)

- SHA-256 of the original text (lines joined by LF): `38e12335e0a8654da654a0ed545259c452a93435c642ac2bf6f37dc11d2c7fd3`

Original text (verbatim):

~~~~~~
#### DZ-LOCAL-001 · Animal feed

- **ID** — DZ-LOCAL-001
- **Name** — Animal feed
- **Sale Unit** — lb
- **Value Kind** — not human food
- **Variants** — None
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: not human food; gives no ration units
- **Ration Units** — none
- **Notes** — Fodder is not a human ration, so no human energy value applies. Livestock feeding uses the F20A grain row and the hen feed table, not this conversion.

#### DZ-LOCAL-018 · Carrots

- **ID** — DZ-LOCAL-018
- **Name** — Carrots
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — single
- **Notes** — Cooked or dried carrots are different records and are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| carrots, raw | Carrots, raw | USDA FoodData Central SR Legacy, FDC id 170393 | 41 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 185.9728717 | 0.09298643585 |

#### DZ-LOCAL-036 · Dried apples

- **ID** — DZ-LOCAL-036
- **Name** — Dried apples
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried, uncooked
- **Value Kind** — single
- **Notes** — Rehydrated or stewed apples are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| apples, dried, sulfured | Apples, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 171691 | 243 | refuse 0; edible yield 100% | 1102.2294591 | 0.55111472955 |

#### DZ-LOCAL-038 · Dried berries

- **ID** — DZ-LOCAL-038
- **Name** — Dried berries
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried, sweetened
- **Value Kind** — single
- **Notes** — Unsweetened or other berries differ; the value is for the sweetened blueberry record only.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| blueberries, dried, sweetened | Blueberries, dried, sweetened | USDA FoodData Central SR Legacy, FDC id 168158 | 317 | refuse 0; edible yield 100%; the record is sweetened | 1437.8878129 | 0.71894390645 |

#### DZ-LOCAL-039 · Dried fish

- **ID** — DZ-LOCAL-039
- **Name** — Dried fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried and salted, uncooked
- **Value Kind** — single
- **Notes** — Shares the Salted fish record; a lean white fish. Fattier dried fish holds more energy.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod, dried and salted | Fish, cod, Atlantic, dried and salted | USDA FoodData Central SR Legacy, FDC id 174190 | 290 | refuse 0; edible yield 100% | 1315.417873 | 0.6577089365 |

#### DZ-LOCAL-040 · Dried food

- **ID** — DZ-LOCAL-040
- **Name** — Dried food
- **Sale Unit** — lot of 1 lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — lot of 1 lb of identified dried edible food (catalogue lotDefinition)
- **Preparation State** — as identified
- **Value Kind** — by identified contents
- **Variants** — None
- **Notes** — No single value: the catalogue lot must record its ingredients, so it converts by the identified ingredient's record. A lot with no identified contents is not a valid lot under its own definition and has no conversion.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

#### DZ-LOCAL-041 · Dried fruit

- **ID** — DZ-LOCAL-041
- **Name** — Dried fruit
- **Sale Unit** — lot of 1 lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — lot of 1 lb of identified dried fruit (catalogue lotDefinition)
- **Preparation State** — dried, uncooked
- **Value Kind** — by identified contents
- **Notes** — Converts by the fruit the lot records. The four references bracket 240 to 317 kcal per 100 g; no mixed-fruit average is invented.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| apples, dried | Apples, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 171691 | 243 | refuse 0; edible yield 100% | 1102.2294591 | 0.55111472955 |
| apricots, dried | Apricots, dried, sulfured, uncooked | USDA FoodData Central SR Legacy, FDC id 173941 | 241 | refuse 0; edible yield 100% | 1093.1576117 | 0.54657880585 |
| prunes, dried | Plums, dried (prunes), uncooked | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 240 | pitted weight as listed | 1088.621688 | 0.544310844 |
| blueberries, dried, sweetened | Blueberries, dried, sweetened | USDA FoodData Central SR Legacy, FDC id 168158 | 317 | refuse 0; edible yield 100%; the record is sweetened | 1437.8878129 | 0.71894390645 |

#### DZ-LOCAL-042 · Dried meat

- **ID** — DZ-LOCAL-042
- **Name** — Dried meat
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried
- **Value Kind** — single
- **Notes** — Beef jerky is the approved default reference. Cured dried beef (153 kcal per 100 g) is kept as a documented alternative variant. The two are different preparation methods and are not interchangeable.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — beef jerky is the default reference (410 kcal per 100 g, 1 lb); cured dried beef is a documented alternative variant; the two are not interchangeable

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| beef jerky, chopped and formed (default reference) | Snacks, beef jerky, chopped and formed | USDA FoodData Central SR Legacy, FDC id 167536 | 410 | refuse 0; edible yield 100% | 1859.728717 | 0.9298643585 |
| beef, cured, dried (documented alternative variant) | Beef, cured, dried | USDA FoodData Central SR Legacy, FDC id 170604 | 153 | refuse 0; edible yield 100% | 693.9963261 | 0.34699816305 |

#### DZ-LOCAL-050 · Fermented cabbage

- **ID** — DZ-LOCAL-050
- **Name** — Fermented cabbage
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — fermented, solids and liquids
- **Value Kind** — single
- **Notes** — Very low energy per pound.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| sauerkraut, canned, solids and liquids | Sauerkraut, canned, solids and liquids | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 19 | solids and liquids | 86.1825503 | 0.04309127515 |

#### DZ-LOCAL-053 · Fish oil

- **ID** — DZ-LOCAL-053
- **Name** — Fish oil
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 870.64476
- **Sale Unit Definition** — 1 US qt = 946.353 mL; density 0.92 g/mL (CAMEO states 0.918 to 0.927)
- **Preparation State** — oil
- **Value Kind** — single
- **Notes** — Density is from CAMEO (Museum of Fine Arts, Boston), not from the nutrient record. A quart is a large quantity: the energy is in oil, which is not a complete food.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod liver oil | Fish oil, cod liver | mirror: nutritionvalue.org page citing USDA SR Release 28 (FDC id not retrieved) | 902 | oil, no refuse | 7853.2157352 | 3.9266078676 |

#### DZ-LOCAL-059 · Fresh fish

- **ID** — DZ-LOCAL-059
- **Name** — Fresh fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g of fillet or flesh
- **Preparation State** — raw flesh
- **Value Kind** — by identified contents
- **Notes** — Use the applicable edible fish reference for edible flesh. For unidentified whole fish use the gross-pound entry in [Agriculture §5c-ii](Agriculture.md). Never apply both to the same lot.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| lean fish: Atlantic cod, raw | Fish, cod, Atlantic, raw | USDA FoodData Central SR Legacy, FDC id 171955 | 82 | refuse 0 in the record (fillet weight); whole-fish yield not retrieved | 371.9457434 | 0.1859728717 |
| fatty fish: chinook salmon, raw | Fish, salmon, chinook, raw | USDA FoodData Central SR Legacy, FDC id 173688 | 179 | refuse 0 in the record (fillet weight); whole-fish yield not retrieved | 811.9303423 | 0.40596517115 |

#### DZ-LOCAL-060 · Fresh vegetables

- **ID** — DZ-LOCAL-060
- **Name** — Fresh vegetables
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — by identified contents
- **Notes** — Converts by the vegetable; the references span 18 to 41 kcal per 100 g. Starchy vegetables (potatoes) are already in the approved table.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| carrots | Carrots, raw | USDA FoodData Central SR Legacy, FDC id 170393 | 41 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 185.9728717 | 0.09298643585 |
| onions | Onions, raw | USDA FoodData Central SR Legacy, FDC id 170000 | 40 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 181.436948 | 0.090718474 |
| cabbage | Cabbage, raw | USDA FoodData Central SR Legacy, FDC id 169975 | 25 | total refuse 0 in the record | 113.3980925 | 0.05669904625 |
| tomatoes | Tomatoes, red, ripe, raw, year round average | USDA FoodData Central SR Legacy, FDC id 170457 | 18 | total refuse 0 in the record | 81.6466266 | 0.0408233133 |

#### DZ-LOCAL-065 · Goat milk

- **ID** — DZ-LOCAL-065
- **Name** — Goat milk
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 976
- **Sale Unit Definition** — 1 US qt = 976 g (FDC portion weight)
- **Preparation State** — fluid
- **Value Kind** — single
- **Notes** — 
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| goat milk, fluid | Milk, goat, fluid, with added vitamin D | USDA FoodData Central SR Legacy, FDC id 171278 | 69 | fluid; 1 quart = 976 g in the record | 673.44 | 0.33672 |

#### DZ-LOCAL-073 · Hard bread

- **ID** — DZ-LOCAL-073
- **Name** — Hard bread
- **Sale Unit** — each
- **Grams Per Sale Unit** — 48.1941893125
- **Sale Unit Definition** — one hardtack cracker, 1.7 oz = 48.1941893125 g (historical reference weight from the 1.6 to 1.8 oz range, Civil War Monitor); a standardized catalogue reference, not a universal historical cracker weight
- **Preparation State** — baked, dry
- **Value Kind** — single
- **Notes** — USDA holds no hardtack record, so a flour-and-water cracker is used as an analog. Cross-check: the historical Union ration was 9 to 10 crackers a day, which is about 1,800 kcal at this value, close to one ration.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — 1.7 oz (48.1941893125 g) per cracker with the USDA matzo analog; a standardized catalogue reference, not a universal historical weight

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| matzo, plain (analog) | Crackers, matzo, plain | USDA FoodData Central SR Legacy, FDC id 172740 | 395 | analog for a flour-and-water baked cracker; refuse 0 | 190.367047784375 | 0.0951835238921875 |

#### DZ-LOCAL-074 · Hard cheese

- **ID** — DZ-LOCAL-074
- **Name** — Hard cheese
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — hard, aged
- **Value Kind** — single
- **Notes** — Cheddar stands in for hard cheese in general.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cheddar cheese (analog) | Cheese, cheddar | USDA FoodData Central SR Legacy, FDC id 173414 | 403 | analog for hard cheese; refuse 0 | 1827.9772511 | 0.91398862555 |

#### DZ-LOCAL-075 · Hay

- **ID** — DZ-LOCAL-075
- **Name** — Hay
- **Sale Unit** — lb
- **Value Kind** — not human food
- **Variants** — None
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: not human food; gives no ration units
- **Ration Units** — none
- **Notes** — Hay is livestock fodder. F20A counts it as forage acres and winter stored feed, not as human rations.

#### DZ-LOCAL-078 · Honey

- **ID** — DZ-LOCAL-078
- **Name** — Honey
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — liquid or crystallized
- **Value Kind** — single
- **Notes** — 
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| honey | Honey | USDA FoodData Central SR Legacy, FDC id 169640 | 304 | no refuse | 1378.9208048 | 0.6894604024 |

#### DZ-LOCAL-083 · Jam

- **ID** — DZ-LOCAL-083
- **Name** — Jam
- **Sale Unit** — each
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — standard catalogue jar: net edible contents 16 oz (1 lb) = 453.59237 g; container weight is excluded from nutrition and included in physical inventory weight where applicable; an approved catalogue sale-unit definition, not a USDA packaging specification
- **Preparation State** — preserved
- **Value Kind** — single
- **Notes** — Energy 278 kcal per 100 g (calculated, not analytical).
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — the standard catalogue jar is 16 oz (1 lb, 453.59237 g) of net edible contents, 278 kcal per 100 g; container weight is excluded from nutrition and counted in inventory weight where applicable; a catalogue sale-unit definition, not a USDA packaging specification

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| jams and preserves | Jams and preserves | USDA FoodData Central SR Legacy, FDC id 169641 | 278 | calculated, not analytical; refuse 0 | 1260.9867886 | 0.6304933943 |

#### DZ-LOCAL-101 · Onions

- **ID** — DZ-LOCAL-101
- **Name** — Onions
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — raw
- **Value Kind** — single
- **Notes** — Cooked or dried onions are not covered.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| onions, raw | Onions, raw | USDA FoodData Central SR Legacy, FDC id 170000 | 40 | record lists no refuse figure in the retrieved portions; sale lb taken as edible weight | 181.436948 | 0.090718474 |

#### DZ-LOCAL-105 · Pickled vegetables

- **ID** — DZ-LOCAL-105
- **Name** — Pickled vegetables
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — pickled, drained
- **Value Kind** — single
- **Notes** — Other pickled vegetables vary; this is the cucumber record only.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| sour cucumber pickles | Pickles, cucumber, sour | USDA FoodData Central SR Legacy, FDC id 169379 | 11 | refuse 0; drained pickles | 49.8951607 | 0.02494758035 |

#### DZ-LOCAL-110 · Preserved fruit

- **ID** — DZ-LOCAL-110
- **Name** — Preserved fruit
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — canned in syrup, solids and liquids
- **Value Kind** — single
- **Notes** — A canned fruit record stands in for preserved fruit; the syrup strength varies.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| fruit cocktail, canned, extra heavy syrup | Fruit cocktail, canned, extra heavy syrup, solids and liquids | USDA FoodData Central SR Legacy, FDC id 173029 | 88 | solids and liquids; the record is extra heavy syrup | 399.1612856 | 0.1995806428 |

#### DZ-LOCAL-123 · Salt

- **ID** — DZ-LOCAL-123
- **Name** — Salt
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dry
- **Value Kind** — single
- **Notes** — No energy; salt is a preservative and a seasoning, not a ration.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| table salt | Salt, table | USDA FoodData Central SR Legacy, FDC id 173468 | 0 | no energy | 0.00000 | 0.00000 |

#### DZ-LOCAL-124 · Salted fish

- **ID** — DZ-LOCAL-124
- **Name** — Salted fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — dried and salted, uncooked
- **Value Kind** — single
- **Notes** — Shares the Dried fish record.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cod, dried and salted | Fish, cod, Atlantic, dried and salted | USDA FoodData Central SR Legacy, FDC id 174190 | 290 | refuse 0; edible yield 100% | 1315.417873 | 0.6577089365 |

#### DZ-LOCAL-140 · Shellfish (seasonal)

- **ID** — DZ-LOCAL-140
- **Name** — Shellfish (seasonal)
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — standard catalogue sale unit: one pound of shucked edible shellfish meat (453.59237 g)
- **Preparation State** — raw shucked meat
- **Value Kind** — single
- **Notes** — For unidentified in-shell mollusks use recorded gross pounds under [Agriculture §5c-ii](Agriculture.md). Use the shucked value only for edible meat. Crustaceans require a separate applicable reference.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment
- **Approved Interpretation** — the standard sale unit is one pound of shucked edible shellfish meat; shellfish sold in the shell uses the applicable approved gross-weight conversion in [F20A §5c-ii](Agriculture.md#5c-ii-r-02--additional-food-conversions-author-approved-2026-12-12); the shucked value is never applied to gross in-shell weight

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| clams, raw, edible meat | Mollusks, clam, mixed species, raw | mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved) | 86 | edible meat; 1 lb in the shell yields 68 g meat (about 15%) | 390.0894382 | 0.1950447191 |

#### DZ-LOCAL-142 · Smoked fish

- **ID** — DZ-LOCAL-142
- **Name** — Smoked fish
- **Sale Unit** — lb
- **Grams Per Sale Unit** — 453.59237
- **Sale Unit Definition** — 1 avoirdupois lb = 453.59237 g
- **Preparation State** — smoked, regular
- **Value Kind** — single
- **Notes** — Lox is a mild-cure product; hot-smoked dry fish would hold more energy.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| chinook salmon, smoked (lox) | Fish, salmon, chinook, smoked (lox), regular | USDA FoodData Central SR Legacy, FDC id 171985 | 117 | refuse 0; edible yield 100% | 530.7030729 | 0.26535153645 |

#### DZ-LOCAL-155 · Vinegar

- **ID** — DZ-LOCAL-155
- **Name** — Vinegar
- **Sale Unit** — US qt
- **Grams Per Sale Unit** — 956
- **Sale Unit Definition** — 1 US qt = 4 cups of 239 g (FDC portion weight)
- **Preparation State** — liquid
- **Value Kind** — single
- **Notes** — Low energy; a condiment and preservative.
- **Status** — Approved (author 2026-12-10, C5)
- **Verification** — Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment

##### Variants

| Label | Record | Source | kcal Per 100g | Edible Yield | kcal Per Sale Unit | Rations Per Sale Unit |
|---|---|---|---|---|---|---|
| cider vinegar | Vinegar, cider | USDA FoodData Central SR Legacy, FDC id 173469 | 21 | no refuse; 1 cup = 239 g in the record | 200.76 | 0.10038 |
~~~~~~
