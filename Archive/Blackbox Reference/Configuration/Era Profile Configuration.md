# Blackbox reference configuration: era profile values

This is the **named historical reference configuration** for the three-era structure of the source game (Blackbox Protocol "Core", Signal Lost, Dead Zone), preserved intact under owner decision CF-027 (resolving OQ-11). It sits outside the active Foundation defaults: no active Foundation rule requires it to operate. A derived game defines its own campaign profiles (see [Campaign Profiles](../../../Rules%20and%20Mechanics/Campaign%20Profiles.md)); it may adopt this configuration deliberately, but it is not a default.

## How to apply this configuration (restoration)

Each slot below (`PS-nnn`) stands in one table row of the active rules. To apply the Blackbox configuration, replace the slot cell of that row (header cell "Profile-supplied values") with the **original row** given here: the non-profile cells of the active row are identical to the original row's non-profile cells, and the original row supplies every era-specific cell in its original column position. Equivalence check: for every slot, the active row's non-profile cells equal the original row's non-profile cells, and the original row's SHA-256 matches the value recorded here (checked by the verification record for this batch).

Provenance: the originals are verbatim from Cindrix revision `07d10bfae03de7fbb8720ec14d5df57286fb1e59` (immediately before this change); their own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded, rounded or re-balanced; no value was added.

---

## PT-01: Rules and Mechanics/Advancement and Training.md (original table at line 1358)

Original header and separator rows:

~~~~
| Family | Blackbox Protocol | Signal Lost | Dead Zone |
|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-001** · SHA-256 `88f3254a8b730abc72e4df3c886daff4602656a725a87104b65f17cad37e98bb`

~~~~
| Investigator | Criminal Detective | Crisis Investigator | Settlement Investigator |
~~~~

**PS-002** · SHA-256 `b6a28021828971a29f30ecb29d8bba5954d5fee1f96fd7315f77fff1342b5764`

~~~~
| Law Enforcement | Sheriff's Deputy | Crisis Sheriff | Settlement Marshal |
~~~~

**PS-003** · SHA-256 `f0a82b07b2ece07549147325be88820640eb73b859eee20bf2ea193986233b9a`

~~~~
| Military | Military Officer | Military Crisis Coordinator | Militia Officer |
~~~~

**PS-004** · SHA-256 `eef541905fc67d4ed547aa725dc53f480f235c0ca3fa3c4d5d18ec1a924d44ba`

~~~~
| Medical | Physician | Triage Physician | Settlement Physician |
~~~~

**PS-005** · SHA-256 `922d9045b015c831d9d9dc036d8a7732bd5b07b0cca8525be4fddda37a522f59`

~~~~
| Scientist | Environmental Scientist | Water Quality Scientist | Water Scientist |
~~~~

**PS-006** · SHA-256 `d6ef77b9f1a7feac5e1baabcd2077669b256e8d8915841059347a4572732b9cd`

~~~~
| Technology Specialist | Radio Communications Specialist | Emergency Communications Technician | Signal Keeper |
~~~~

**PS-007** · SHA-256 `f730223e340ceb5d0255110e22339f257be7a2137db6754c02a143c5d8dbeb7a`

~~~~
| Engineer | Civil Engineer | Infrastructure Engineer | Reconstruction Engineer |
~~~~

**PS-008** · SHA-256 `320cd21fe72c04718c34695cd09b855e7a6ba5028eb34827d9dbad32bf158e67`

~~~~
| Tradesperson | Welder | Emergency Fabricator | Fabricator |
~~~~

**PS-009** · SHA-256 `f61a0443fb8b8d629adc6c947643e201bd0dfe73c37bed572bd8a2f26f4da567`

~~~~
| Outdoorsman | Wilderness Guide | Evacuation Guide | Pathfinder |
~~~~

**PS-010** · SHA-256 `6ad45b4be2574bb37eab51d74f28e227a14620a1016ea4d885167572d680a984`

~~~~
| Agriculturalist | Crop Farmer | Emergency Food Producer | Agricultural Cooperative Manager |
~~~~

**PS-011** · SHA-256 `f8fdb012feee7d4d2e8c4baf0327ccfd9d90a3fcfd4c1a934f6723d3bf24a573`

~~~~
| Emergency Responder | Firefighter | Disaster Response Coordinator | Community Fire Warden |
~~~~

**PS-012** · SHA-256 `6f6a3ffb4b57879ef7853876742e6cefa157d2fe4874beaa6c211813308e1b02`

~~~~
| Criminal | Smuggler | Black Market Trader | Merchant |
~~~~

**PS-013** · SHA-256 `efba6d443c70f22ac3a92d3e2ecb3073aec5ebdbf5622e1286319c9d62364403`

~~~~
| Academic & Researcher | Librarian | Knowledge Preservation Specialist | Knowledge Keeper |
~~~~

**PS-014** · SHA-256 `28336d6a5c4638e837c446ce16812e52bacf45c691176ff881d859bfd0eab156`

~~~~
| Civilian | Chef | Emergency Kitchen Manager | Settlement Cook |
~~~~

---

## PT-02: Rules and Mechanics/Advancement and Training.md (original table at line 1323)

Original header and separator rows:

~~~~
| Skill | Default governing attribute | BP-trained, unfamiliar SL | BP-trained, unfamiliar DZ |
|---|---|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-015** · SHA-256 `2169232613a11caa1f69bb00452d0b7a80a4ead04693f5a09c46f11e14cd7c80`

~~~~
| Athletics | STR | 0 | 0 |
~~~~

**PS-016** · SHA-256 `4a6cc18cc08e9cabdfc03d73b6fcbcc59798f58fd712ac31c29faa330a34b2b7`

~~~~
| Endurance | CON | -5 | -10 |
~~~~

**PS-017** · SHA-256 `35e0d425f26086b27871f18e11ab1d3db683e6b4330082583c17ab11e541d3c1`

~~~~
| Close Combat | DEX | 0 | 0 |
~~~~

**PS-018** · SHA-256 `84203d24ad04bac96a5de0d9ce6aa7f38d892ad030c26a2f16bdd7d7c3a76e38`

~~~~
| Firearms | DEX | 0 | 0 |
~~~~

**PS-019** · SHA-256 `1bb80f1cbd98dc66ea528f6056c4f3d4677481d91fe1b7754b28bdde8821e062`

~~~~
| Archery | DEX | 0 | 0 |
~~~~

**PS-020** · SHA-256 `75da8e7463d055ba316e0d353854dde1af39a725e3ebb8485fa1a961c83cb327`

~~~~
| Stealth | DEX | 0 | 0 |
~~~~

**PS-021** · SHA-256 `33c20737a89aa0214a25d4143b55734d7fed48ddee4660e6ef1038cf2b9b8d49`

~~~~
| Vehicle Operation | DEX | -5 | -10 |
~~~~

**PS-022** · SHA-256 `cf1bddd82351520847e05a8e8f83ad48808517b761d947a3ce3bf8241689943c`

~~~~
| Search | PER | 0 | 0 |
~~~~

**PS-023** · SHA-256 `d7040ee73c4f7f932308f0f73e240c5e0154db46d62390b7945ef26709d50947`

~~~~
| Surveillance | PER | -10 | -15 |
~~~~

**PS-024** · SHA-256 `0e302c8d1fdf7db5efef3efbd2e63b3ba0bf8de58f5c1f725ccf794fbeded42c`

~~~~
| Forensics | INT | -15 | -20 |
~~~~

**PS-025** · SHA-256 `9579cc1215e6533cd1606d992137ef8b423e9db4851a6789fe277dd8f2084323`

~~~~
| Research | INT | -15 | -20 |
~~~~

**PS-026** · SHA-256 `5ddcc98295641985234ea2a6ff1610fd9395ec3be71b2f927c7bc4db2ea8489e`

~~~~
| Streetwise | PER | -10 | -15 |
~~~~

**PS-027** · SHA-256 `0d5e9445b87864183bd8eb326f056a9528b277d0f9e65be53bcb9f5169da4326`

~~~~
| Electronics | INT | -10 | -15 |
~~~~

**PS-028** · SHA-256 `2d2186be763676f7f85b513ec14f55e5151cb92970bb1048ef39b32545e9c41f`

~~~~
| Mechanics | INT | -5 | -10 |
~~~~

**PS-029** · SHA-256 `4bff147de3954c52c9931778538156424764d09140b51649dd1d604a4562906a`

~~~~
| Computing | INT | -15 | -25 |
~~~~

**PS-030** · SHA-256 `f197e0b99d0aa6732d9712a121138a038cfb0f05f0b263e2a6c20a9811323a0e`

~~~~
| Science | INT | -10 | -15 |
~~~~

**PS-031** · SHA-256 `d9058a4d390a92c4cdf7a8634cb2a564b2f620c2bce378e39044bb94eb05a2ac`

~~~~
| Communications | INT | -15 | -20 |
~~~~

**PS-032** · SHA-256 `2ccc5758f017dea4f80564958c2b768f652cd52ef5a86bbaef7e3b54534be6de`

~~~~
| Medicine | INT | -10 | -20 |
~~~~

**PS-033** · SHA-256 `ef3ba3d1371ec4606a000c3ddda1d352d21db98b0cd8befa5459f58d60dc1033`

~~~~
| Crafting | DEX | -5 | -10 |
~~~~

**PS-034** · SHA-256 `8b775426edead993240250f1a8c5c7e530657ea82aa490d1baa1420228c0fe06`

~~~~
| Construction | INT | -5 | -10 |
~~~~

**PS-035** · SHA-256 `91bdd5cf912ecc4a205e6ec3ef2ab401a5310e2dd13a716a83d15f38c56a8b91`

~~~~
| Agriculture | INT | -10 | -15 |
~~~~

**PS-036** · SHA-256 `b21b32270aee677e46fbc4d63170debcc27ccbcb70e5317a69aa64f3fceee562`

~~~~
| Animal Husbandry | INT | -5 | -10 |
~~~~

**PS-037** · SHA-256 `52ab274d0465d4ad6bfe274aeab78b6add772919837c6e9403370f678e737f11`

~~~~
| Survival | CON | -10 | -15 |
~~~~

**PS-038** · SHA-256 `90ea2e307dafc3322ab748bfcb52b8cf045462dd81bec6f40d21f928db1a6540`

~~~~
| Navigation | PER | -10 | -15 |
~~~~

**PS-039** · SHA-256 `475f02c75d36a9f076f6ca9ca876ae495af92d6e21544fc5c246dd897d2d1557`

~~~~
| Scavenging | PER | -5 | -10 |
~~~~

**PS-040** · SHA-256 `bd4160044586fb2a55a23a3321bd17024ed31cd86b59e3b1978ae1af217ca4fc`

~~~~
| Resource Management | INT | -10 | -15 |
~~~~

**PS-041** · SHA-256 `c5d6b53ae59635cac9a432eaee5c95aacc58ef3e9d5687e21fd25c888000ef3b`

~~~~
| Persuasion | PRE | 0 | 0 |
~~~~

**PS-042** · SHA-256 `baa5a96ec552c200de6ed4f3eb145b2a4dfebf820767a1f4f88c69a18490cacd`

~~~~
| Intimidation | PRE | 0 | 0 |
~~~~

**PS-043** · SHA-256 `6af19ce0ceb4cb5fdab1d09afa769795b32fbca4a79e457b681a49b260c807e8`

~~~~
| Leadership | PRE | -5 | -10 |
~~~~

**PS-044** · SHA-256 `f69f74589297b1bd1b9c5c04e8b6e8cf850c337ffdd98403289fb5b979ef3c8a`

~~~~
| Deception | PRE | 0 | 0 |
~~~~

---

## PT-03: Rules and Mechanics/Character Creation.md (original table at line 256)

Original header and separator rows:

~~~~
| Allocation | Blackbox Protocol | Signal Lost | Dead Zone |
|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-045** · SHA-256 `b54c76c04f0674ac273834f489b5462946822d1d5b6b5d856db121a91079eb5d`

~~~~
| Attributes (stage 04) | 345, then the five-point primary award, total 350 | same | same |
~~~~

**PS-046** · SHA-256 `424073c438e0b3c2ee06ec04abfd5fb9585cb064436d63923399acb980eda5c8`

~~~~
| Occupational skill points (stage 06), 100 total | Primary 100 (30/25/20/15/10) | Primary 80 (25/20/15/10/10), one secondary 20 (10/5/5) | Primary 60 (20/15/10/10/5), two secondaries 20 each (10/5/5) |
~~~~

**PS-047** · SHA-256 `52e399134ac70bcf18f144ff13819eb35c5adf000ebffcbf8ad062ac276bb389`

~~~~
| Personal skill points (stage 07) | 100 | 100 | 100 |
~~~~

**PS-048** · SHA-256 `9759427d0e593711f25072ef1d765936eeef3fe47d4c388263761c2ac695b5ba`

~~~~
| Personal competency points (stage 08) | 10 | 15 | 20 |
~~~~

---

## PT-04: Rules and Mechanics/Construction.md (original table at line 614)

Original header and separator rows:

~~~~
| ID | Form | Trade unit | Bulk / small | Exact DZ BVU per unit | Core / Signal Lost per unit |
|---|---|---|---:|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-049** · SHA-256 `c74c3ba5cfa712058ace83d221c10c8d25ef6d075b997d0becbbc4f05cb69b42`

~~~~
| MAT-086 | Asphalt shingle | bundle | 40 / 1 | 2.25 | Quote |
~~~~

**PS-050** · SHA-256 `bd7f5b18daae5598f82c86190a5ca29a78c145e662202843f63808b5d7004d95`

~~~~
| MAT-087 | Clay roof tile | square foot of coverage | 100 / 10 | 0.75 | Quote |
~~~~

**PS-051** · SHA-256 `5b23c113a79972702de2ac165e69320dbb55c2a39b38736db9f7e8af542cdc2a`

~~~~
| MAT-088 | Fibre batt insulation | roll | 10 / 1 | 1.875 | Quote |
~~~~

**PS-052** · SHA-256 `bc653811e9a31d0fe0317f34d1b52c738d7f00515aed045c9fd7cf569d86c3fb`

~~~~
| MAT-089 | Loose-fill insulation | bag | 20 / 1 | 1 | Quote |
~~~~

**PS-053** · SHA-256 `bcc6c426b271b6fbc46b9278be078d178a9094b3635d669c4d3be23ead6d3e71`

~~~~
| MAT-090 | Weather membrane | roll | 4 / 1 | 2.25 | Quote |
~~~~

**PS-054** · SHA-256 `5abdf5958c04d6beb2d40825cb48eae8ad044e4393e06b35e37ca777ee81503b`

~~~~
| MAT-091 | Sealant cartridge | cartridge | 12 / 1 | 0.75 | Quote |
~~~~

**PS-055** · SHA-256 `a0156abedcf6c654a34072d1ecffc39005381758bcfdc99bb12350f9430c56b9`

~~~~
| MAT-092 | Window glass sheet | square foot | 102 / 6 | 0.625 | Quote |
~~~~

**PS-056** · SHA-256 `366f937330ce5b7e70e173f4b7b9b3e9a55a76cf7784c4edaf28fefdebc809bc`

~~~~
| MAT-093 | Copper pipe, 1/2 inch | foot | 100 / 10 | 0.25 | $4.31 |
~~~~

**PS-057** · SHA-256 `c39eb544a5f40dfbe495b3f19c2ece610dcf1d4cb35fe3ee238e50233ef37e92`

~~~~
| MAT-094 | Plastic pipe, 1/2 inch | foot | 100 / 10 | 0.1875 | Quote |
~~~~

**PS-058** · SHA-256 `3caf69ab4142ff8c1a17e7a562dd012449fe1cfd504697de40d74b059a9f1858`

~~~~
| MAT-095 | Building wire, 12 AWG cable | foot | 250 / 25 | 1 | $0.47 |
~~~~

**PS-059** · SHA-256 `acb9fcf55fa36bea44841cf42fbe41355758f56f4e19ad45d0ad44a941feeac6`

~~~~
| MAT-096 | Toilet fixture | each | 4 / 1 | 7.5 | Quote |
~~~~

**PS-060** · SHA-256 `f412b26412b09ce8779525a9767aff331e8b08d391f4f5ffc6027eec4fcb0fdf`

~~~~
| MAT-097 | Lavatory basin | each | 4 / 1 | 5 | Quote |
~~~~

**PS-061** · SHA-256 `aa90092eaa805d00a12c76f60b523fbdcde54ede551d69598d468606b862dc4f`

~~~~
| MAT-098 | Duct section | each | 20 / 1 | 1.875 | $21.32 |
~~~~

**PS-062** · SHA-256 `c645ff97d1aedf09e0012e024bab33c087ea7656acdeefa12458a5c56c99ce34`

~~~~
| MAT-099 | Louvred vent | each | 20 / 1 | 0.75 | $15.99 |
~~~~

**PS-063** · SHA-256 `64962aa9d1c7d72d8a6c785bf332afca6c66db3d2dd03d66ca1835330edb0414`

~~~~
| MAT-100 | Portland cement | bag | 40 / 1 | 16 | Quote |
~~~~

**PS-064** · SHA-256 `0c80d91f7b78f442f64c3d9b79c2648cb0db9ddf37cbb237568f0a222cce9d50`

~~~~
| MAT-101 | Hydrated lime | bag | 40 / 1 | 6.25 | Quote |
~~~~

**PS-065** · SHA-256 `6908c2b26df945dd52d4a14d3acf67eb4a62f0f08ff497e331619cc49ea63ca9`

~~~~
| MAT-102 | Structural steel angle, 2 x 2 x 1/4 inch | foot | 100 / 6 | 3.9875 | $12.11 |
~~~~

---

## PT-05: Rules and Mechanics/Construction.md (original table at line 551)

Original header and separator rows:

~~~~
| Id | Family | Form | Trade unit | Net oz per unit | Shipping oz per unit | Bulk / small (units) | DZ BVU per unit | Availability (SL/DZ) |
|---|---|---|---|---:|---:|---|---:|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-066** · SHA-256 `335406597ec835862010fa6843858dc18ab95a969ef893eac2ed844f10299356`

~~~~
| MAT-086 | Roofing | Asphalt shingle | bundle (one bundle covering about 33 square feet) | 1040.0 | 1092.0 | 40 / 1 | 2.25 | C/C |
~~~~

**PS-067** · SHA-256 `82e1bacc7491b76d4c02d56f2cd223bfe3efdb98156c1dd4dd790d9342e1f734`

~~~~
| MAT-087 | Roofing | Clay roof tile | square foot of coverage (one square foot of finished roof) | 160.0 | 200.0 | 100 / 10 | 0.75 | C/C |
~~~~

**PS-068** · SHA-256 `0a1d04c09d985f1b594cd2e5fd6c7f2bf6cae89bfb985ab853d49b769b2d6ff4`

~~~~
| MAT-088 | Insulation | Fibre batt insulation | roll (one roll covering about 40 square feet) | 160.0 | 168.0 | 10 / 1 | 1.88 | C/C |
~~~~

**PS-069** · SHA-256 `f1552c750ac7e3977fe1552bb9ffc6f366a4b30af1603283e974fba66dcfbec9`

~~~~
| MAT-089 | Insulation | Loose-fill insulation | bag (one bag of 25 lb net) | 400.0 | 408.0 | 20 / 1 | 1.00 | C/C |
~~~~

**PS-070** · SHA-256 `2672735d4dc3bbbad493e222388a1e40e1bba8daf0f5fba351acf691210ff456`

~~~~
| MAT-090 | Weatherproofing | Weather membrane | roll (one roll covering 150 square feet) | 192.0 | 201.6 | 4 / 1 | 2.25 | C/C |
~~~~

**PS-071** · SHA-256 `3370a9aaf488d9ce722c063b692e002b9c0f289bef21c2e7814beb9ab2980e54`

~~~~
| MAT-091 | Weatherproofing | Sealant cartridge | cartridge (one 10 fl oz cartridge) | 14.4 | 15.8 | 12 / 1 | 0.75 | C/Ra |
~~~~

**PS-072** · SHA-256 `274654d670afc6aa24ee2a84836455071b532f14862b23a911a3940cc9ee5efe`

~~~~
| MAT-092 | Glazing | Window glass sheet | square foot (one square foot of 1/8 inch sheet) | 26.2 | 34.1 | 102 / 6 | 0.625 | C/Ra |
~~~~

**PS-073** · SHA-256 `285c71e5755b930d5f56221d2abf35e82da8deab30b20d94fc1f67973ad314a5`

~~~~
| MAT-093 | Pipe | Copper pipe, 1/2 inch | foot (one foot of 1/2 inch nominal pipe) | 4.6 | 5.1 | 100 / 10 | 0.25 | C/Ra |
~~~~

**PS-074** · SHA-256 `64926d3872892ee049d1e0ff7009b0f4a849b267716e49c93a7cdfa382d2f857`

~~~~
| MAT-094 | Pipe | Plastic pipe, 1/2 inch | foot (one foot of 1/2 inch nominal pipe) | 2.6 | 2.9 | 100 / 10 | 0.19 | C/Ra |
~~~~

**PS-075** · SHA-256 `12a2f824e3bb8cd33afd7acd54490c2e802e2a17f108242f0dc172cd592f90e7`

~~~~
| MAT-095 | Building wire | Building wire, 12 AWG cable | foot (one foot of insulated twelve-gauge cable) | 0.5 | 0.5 | 250 / 25 | 1.00 | C/Ra |
~~~~

**PS-076** · SHA-256 `a7345f7c86a1c4298dc4b3d5f576eb4eb574a0c31cc8b2b853b3f71a82e33373`

~~~~
| MAT-096 | Sanitary fittings | Toilet fixture | each (one complete fixture) | 1120.0 | 1288.0 | 4 / 1 | 7.50 | C/Ra |
~~~~

**PS-077** · SHA-256 `494dc511c33e5b42b679b402371cbd649b8c21d49aced5192f8b9d2e23f3118b`

~~~~
| MAT-097 | Sanitary fittings | Lavatory basin | each (one basin with fittings) | 480.0 | 552.0 | 4 / 1 | 5.00 | C/Ra |
~~~~

**PS-078** · SHA-256 `9da8ecc9a38f690f3fa37286000782f39c76e19cb22532d155c1e8f9811598de`

~~~~
| MAT-098 | Ventilation | Duct section | each (one 6 inch by 5 foot sheet-metal duct) | 64.0 | 70.4 | 20 / 1 | 1.88 | C/Ra |
~~~~

**PS-079** · SHA-256 `9c2766da01633534f816f39627eaad7ef5ebcd51bac3559dfe724f679c6ee282`

~~~~
| MAT-099 | Ventilation | Louvred vent | each (one wall or roof vent) | 48.0 | 52.8 | 20 / 1 | 0.75 | C/C |
~~~~

**PS-080** · SHA-256 `afa50faf8ae947d963bd42d38c563efb20ba3fb8e1aacdc08aa6bb3e5a3175dd`

~~~~
| MAT-100 | Binder | Portland cement | bag (one 94 lb bag) | 1504.0 | 1549.1 | 40 / 1 | 16.00 | C/Ra |
~~~~

**PS-081** · SHA-256 `fbd907cb9e2137dcf9a07c759ccd803fa08a2a5a2c995a5b19f1ac39f1e713d2`

~~~~
| MAT-101 | Binder | Hydrated lime | bag (one 50 lb bag) | 800.0 | 824.0 | 40 / 1 | 6.25 | C/Ra |
~~~~

**PS-082** · SHA-256 `d500d4ffcc00c4f5563035717e6c9a1bc4f97c30d1419ae1b847bafa0510be7b`

~~~~
| MAT-102 | Structural steel | Structural steel angle, 2 x 2 x 1/4 inch | foot (one foot of angle) | 51.0 | 52.0 | 100 / 6 | 3.99 | C/Ra |
~~~~

---

## PT-06: Rules and Mechanics/Construction.md (original table at line 426)

Original header and separator rows:

~~~~
| Generic class | Dead Zone base hours | Core hours (scale, crew max) | Signal Lost hours (scale, crew max) | Dead Zone hours (scale, crew max) |
|---|---:|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-083** · SHA-256 `5fad5ba8a97efed4cd2658c18cce19ba240b276729fa4f4248c09c1beb116987`

~~~~
| Small (shed, latrine) | 40 | 16 (3, 2) | 28 (4, 2) | 40 (4, 2) |
~~~~

**PS-084** · SHA-256 `cb49a8e5b932e970e1b1ab95d434626c7bc53e31c2bd66c1cbd841473405441f`

~~~~
| Medium (cabin, workshop) | 400 | 164 (6, 4) | 280 (6, 4) | 400 (6, 4) |
~~~~

**PS-085** · SHA-256 `f2d87fd3ca7c8819bdc4aa99394311ebc32979fb9d5afcbcf10f91723d2d4905`

~~~~
| Large (clinic, barn) | 2,000 | 820 (7, 6) | 1,400 (8, 8) | 2,000 (8, 8) |
~~~~

**PS-086** · SHA-256 `d977be5021658418ea60b386bb66596ede0082290f9ec80c74eb96f6079cca43`

~~~~
| Major (water system, defensive wall) | 8,000 | 3,280 (9, 12) | 5,600 (9, 12) | 8,000 (9, 12) |
~~~~

---

## PT-07: Rules and Mechanics/Construction.md (original table at line 414)

Original header and separator rows:

~~~~
| Structure | Generic hours | Core (percent of generic) | Signal Lost | Dead Zone |
|---|---:|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-087** · SHA-256 `89f58fd0054413add909ff9ce7453682c5375519c7f0c380feacb3a6079767f2`

~~~~
| latrine | 40 | 10 (−75.0%) | 17 (−57.5%) | 24 (−40.0%) |
~~~~

**PS-088** · SHA-256 `b2c5274326ddc1a3f0f7a2b4558f8992a6bddc073f0809cbb9934ad120c06dcc`

~~~~
| workshop | 400 | 820 (+105.0%) | 1,400 (+250.0%) | 2,000 (+400.0%) |
~~~~

**PS-089** · SHA-256 `08b16b95515e755fed4f62f614eaa8bb3334c93f532670e1bc57d7d9325752ff`

~~~~
| clinic | 2,000 | 1,845 (−7.8%) | 3,150 (+57.5%) | 4,500 (+125.0%) |
~~~~

**PS-090** · SHA-256 `adbf79f18bda7c9412f2ac39ae5afac0ee7643606939392eea62e203fcf646a8`

~~~~
| barn | 2,000 | 1,230 (−38.5%) | 2,100 (+5.0%) | 3,000 (+50.0%) |
~~~~

---

## PT-08: Rules and Mechanics/Construction.md (original table at line 332)

Original header and separator rows:

~~~~
| Item | Unit | Example input quantity | Hours per unit | Baseline hours | Core hours | Signal Lost hours | Dead Zone hours | Dead Zone, severe site |
|---|---|---:|---:|---:|---:|---:|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-091** · SHA-256 `6dc2a8c8f538e5864c61bfb417991a62150efa99c1b05217610ffc5aac1ff740`

~~~~
| hand-dug well, lined | foot of depth | 40 | 10 | 400 | 164 | 280 | 400 | 600 |
~~~~

**PS-092** · SHA-256 `445921bca00a71904e900f3be400e5cb9db70abd26a837356ba102a87454e0e8`

~~~~
| water distribution, trenched | foot of line | 500 | 0.60 | 300 | 123 | 210 | 300 | 450 |
~~~~

**PS-093** · SHA-256 `c42ef028e75d37f4e45498ee807ded9470e0fdaf697e95006dfd14b2a2962a9d`

~~~~
| latrine pit and shelter | each | 1 | 24 | 24 | 10 | 17 | 24 | 36 |
~~~~

**PS-094** · SHA-256 `9c032197e38c86181e52c0029bd81690196367df959928900cd9f875d0b543d3`

~~~~
| septic or sanitation system | each | 1 | 80 | 80 | 33 | 56 | 80 | 120 |
~~~~

**PS-095** · SHA-256 `03f22f04f73c1bac2eb10e275a0b6aa8254b9e506ddcc427b0ac09547490536a`

~~~~
| small power installation | kW installed | 3 | 40 | 120 | 49 | 84 | 120 | 180 |
~~~~

**PS-096** · SHA-256 `9f0da89addc897700c956d818c413883b6fb413d3644e16755618ac43b056efe`

~~~~
| power wiring run | foot of run | 300 | 0.10 | 30 | 12 | 21 | 30 | 45 |
~~~~

**PS-097** · SHA-256 `06b4e98661266ec69c0c3e1766304b0f2832b66666c41be9d77cf488a1582fe0`

~~~~
| gravel track or road | foot of length at 10 ft width | 500 | 0.60 | 300 | 123 | 210 | 300 | 450 |
~~~~

**PS-098** · SHA-256 `e2e34c56aa55c7cfd0095e1a47230c19d26bf5a9566ff6ba65305d80326f355d`

~~~~
| post-and-rail fence | foot of length | 1000 | 0.30 | 300 | 123 | 210 | 300 | 450 |
~~~~

---

## PT-09: Rules and Mechanics/Construction.md (original table at line 314)

Original header and separator rows:

~~~~
| Item | Unit | Hours per unit | Example quantity | Example hours (DZ) | Example hours (Core) | Lead competency | Level | Mixed-crew BVU (DZ) |
|---|---|---:|---:|---:|---:|---|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-099** · SHA-256 `15c72cd1c1234666ab6a8234f6a4212545cb44a00b48bfc59a9d5913f054b1ce`

~~~~
| hand-dug well, lined | foot of depth | 10 | 40 | 400 | 164 | G-043 or DZ-G-051 | 3 | 165 |
~~~~

**PS-100** · SHA-256 `c6522e3d3169f49b6afa31b85f37af76efbb71fea5418d88303fb77fda546023`

~~~~
| water distribution, trenched | foot of line | 0.60 | 500 | 300 | 123 | G-043 | 3 | 124 |
~~~~

**PS-101** · SHA-256 `c2eff6f8d9f2e5a1fcbf85140a038bcc863c731f8efb264e3db8e3b1d46140a3`

~~~~
| latrine pit and shelter | each | 24 | 1 | 24 | 10 | G-041 | 2 | 8 |
~~~~

**PS-102** · SHA-256 `7f57e816d0914f91a765460786ec791d89662569a2231b459bf1cab5011ef401`

~~~~
| septic or sanitation system | each | 80 | 1 | 80 | 33 | G-043 | 4 | 44 |
~~~~

**PS-103** · SHA-256 `31aaff34b289a9ba00ef2fb6b50b13e7bc5ad045653e3e79e8466a9014542913`

~~~~
| small power installation | kW installed | 40 | 3 | 120 | 49 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 4 | 67 |
~~~~

**PS-104** · SHA-256 `2684b16116cf24766e167eb1492db552cb6cd129d441642f98c935c6c01a0a3a`

~~~~
| power wiring run | foot of run | 0.10 | 300 | 30 | 12 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 3 | 12 |
~~~~

**PS-105** · SHA-256 `8e449511d48b57d2d364425dabc7319a0d19ca02788577448adfb52739b15661`

~~~~
| gravel track or road | foot of length at 10 ft width | 0.60 | 500 | 300 | 123 | G-050 | 2 | 99 |
~~~~

**PS-106** · SHA-256 `5585c4a4873eeea4106dbd8d717baa03f93eb1533baa42685d8528297a43082e`

~~~~
| post-and-rail fence | foot of length | 0.30 | 1000 | 300 | 123 | G-041 | 1 | 94 |
~~~~

---

## PT-10: Rules and Mechanics/Construction.md (original table at line 244)

Original header and separator rows:

~~~~
| Facility | Scale (base) | Core hours | Signal Lost hours | Dead Zone hours | DZ mixed-crew BVU | DZ all-specialist BVU | DZ elapsed days at max crew |
|---|---:|---|---|---|---:|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-107** · SHA-256 `e2ceaa34cb1d89ca66e103fa1ca5e2ad3000a446a9f78b9471e95b6ab30aba7a`

~~~~
| shelter hut | 6 | 92 (s5) | 158 (s6) | 225 (s6) | 125 | 225 | 7.0 |
~~~~

**PS-108** · SHA-256 `78242f30cbd6847126e41126d808b9d85898fc424350f5258d81263d5f67b477`

~~~~
| small dwelling | 7 | 328 (s6) | 560 (s7) | 800 (s7) | 610 | 1200 | 16.7 |
~~~~

**PS-109** · SHA-256 `e793386418574e97ef896a0bdcf176cf8d7158fa29d13c48bfd3638f9c4cc6b5`

~~~~
| family house | 8 | 820 (s7) | 1400 (s8) | 2000 (s8) | 1525 | 3000 | 31.2 |
~~~~

**PS-110** · SHA-256 `519c9e333d2cf88da2232a496cac4f0256a084406b9e5936addd82d90ceebfdd`

~~~~
| granary or storage | 7 | 369 (s6) | 630 (s7) | 900 (s7) | 686 | 1350 | 18.8 |
~~~~

**PS-111** · SHA-256 `252cdfffe55a4ee934a6371f42ad80c29d28c7db7a7db035abfdca9c319f4f21`

~~~~
| barn | 8 | 1230 (s8) | 2100 (s8) | 3000 (s8) | 2288 | 4500 | 46.9 |
~~~~

**PS-112** · SHA-256 `8b3f053705d8ecd59a6d7c72183469d93d53a16cdaf1daae67d7bc024eea5378`

~~~~
| workshop | 8 | 820 (s7) | 1400 (s8) | 2000 (s8) | 1525 | 3000 | 38.2 |
~~~~

**PS-113** · SHA-256 `dfd3b3669e60c7b057018a46abdbc1ab6a0acc74540c67a22c4abcc3eb084cd1`

~~~~
| office | 8 | 656 (s7) | 1120 (s7) | 1600 (s8) | 1220 | 2400 | 25.0 |
~~~~

**PS-114** · SHA-256 `52b90889f5da7cda06db1cdfffb1eef88e5d0b5b57654b0cee298aee6ce11b38`

~~~~
| kitchen or restaurant | 9 | 1476 (s8) | 2520 (s8) | 3600 (s9) | 2745 | 5400 | 44.5 |
~~~~

**PS-115** · SHA-256 `d544132c38c0f3c8b2d46134cbfaaf1271b929e6cee54fcbfd0c0a0b1a0cfdb1`

~~~~
| clinic | 9 | 1845 (s8) | 3150 (s9) | 4500 (s9) | 3431 | 6750 | 53.9 |
~~~~

**PS-116** · SHA-256 `2279906e1fa7d06b3b38c5cd9d3d67a3a23e0d2a3e6f9eb351edefe79c5d6ae0`

~~~~
| school | 9 | 1538 (s8) | 2625 (s8) | 3750 (s9) | 2859 | 5625 | 46.1 |
~~~~

**PS-117** · SHA-256 `796807d83a60cc953efba8ca48d0556b907b4ebcfb9ed85d9902b68129947d94`

~~~~
| warehouse | 9 | 1845 (s8) | 3150 (s9) | 4500 (s9) | 3431 | 6750 | 46.9 |
~~~~

**PS-118** · SHA-256 `b8418bacfa0935728aef58cc6e84f878c59417bd3dc4a7bccd061d1112c03087`

~~~~
| community hall or headquarters | 9 | 2050 (s8) | 3500 (s9) | 5000 (s9) | 3812 | 7500 | 59.1 |
~~~~

**PS-119** · SHA-256 `f42e72cc99f4061ce7ddcf929fabcf1087ac03d121532a09f9418159ff97432b`

~~~~
| multi-unit residence | 10 | 3936 (s9) | 6720 (s9) | 9600 (s10) | 7320 | 14400 | 67.0 |
~~~~

**PS-120** · SHA-256 `1e0f24142329cfcce19f5c2501f4cf2f4fd25fc70129bafd36191d5dd8f51bff`

~~~~
| industrial hall | 10 | 7380 (s9) | 12600 (s10) | 18000 (s10) | 13725 | 27000 | 140.5 |
~~~~

---

## PT-11: Rules and Mechanics/Inventory Rules.md (original table at line 1071)

Original header and separator rows:

~~~~
| Kit reference | Core product rows and Signal Lost overlay keys | Dead Zone legacy rows |
|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-121** · SHA-256 `9f1fd250b6658f21467f57e545effb53411287dccdd97a1a742d2afad58b772e`

~~~~
| EQ-029 | SKU-0113 through SKU-0116 | SKU-0113 through SKU-0116 |
~~~~

**PS-122** · SHA-256 `8f9aa4c1ac9deadd6025b2f649a03798ad7490a628d6432925e8203bd1ece9be`

~~~~
| EQ-053 | SKU-0209 through SKU-0212 | SKU-0209 through SKU-0212 and SKU-EQ-053 |
~~~~

**PS-123** · SHA-256 `a4f4152b78679b087574aa50259f8cc798f1405997d466e8393f5fd996b5d49d`

~~~~
| EQ-094 | SKU-0373 through SKU-0376 | SKU-EQ-094 |
~~~~

**PS-124** · SHA-256 `679e33ace89f3517fb1405c42f14351dee347bddb218aba286deaaa424cff5c8`

~~~~
| EQ-135 | SKU-0535 through SKU-0538 | No matching legacy link |
~~~~

---

## PT-12: Rules and Mechanics/Occupations.md (original table at line 85)

Original header and separator rows:

~~~~
| Occupation family | Occupation ID range | Blackbox Protocol (Core) | Signal Lost | Dead Zone | Total |
|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-125** · SHA-256 `bc73335519d1e69caaa1f99ac9c725bdcc000f27fe62dc5073ce6292bb031b69`

~~~~
| Investigator | O-001 to O-017 | 7 | 5 | 5 | 17 |
~~~~

**PS-126** · SHA-256 `d9d3744e19b2140241908ea115977eda5ea35d3f5ac94e8bf533cf2602136e7b`

~~~~
| Law Enforcement | O-018 to O-034 | 7 | 5 | 5 | 17 |
~~~~

**PS-127** · SHA-256 `15356b7515f38a17b7013a69ce98634cb07a67700c6b18bb9835876cfa83e65b`

~~~~
| Military | O-035 to O-054 | 9 | 5 | 6 | 20 |
~~~~

**PS-128** · SHA-256 `77d93f189b5c84ecff60239657f967a72b311d406adeb12ca4d94e1a5397555e`

~~~~
| Medical | O-055 to O-081 | 11 | 7 | 9 | 27 |
~~~~

**PS-129** · SHA-256 `1ec52073cc7024f14a8273b7e950626492bc9eec7775f670888f22dfe484959c`

~~~~
| Scientist | O-082 to O-104 | 10 | 6 | 7 | 23 |
~~~~

**PS-130** · SHA-256 `71e90eec0c46d48d8cc79877eaa78ab32ce26e1518e27e8eeab18230cb5b7f12`

~~~~
| Technology Specialist | O-105 to O-124 | 8 | 6 | 6 | 20 |
~~~~

**PS-131** · SHA-256 `34633b4eeaa1946c363f09da921a7ee20030e5e3add1b751b434c5750b195c52`

~~~~
| Engineer | O-125 to O-144 | 8 | 6 | 6 | 20 |
~~~~

**PS-132** · SHA-256 `61b703dce0b562d8e14009843c09cb3f91f68b7d4f658220c4c08e8c9a58c21c`

~~~~
| Tradesperson | O-145 to O-179 | 14 | 7 | 14 | 35 |
~~~~

**PS-133** · SHA-256 `5250276a1236bd335d49ecf1671e3819574ad7e04796998af7f2c98c79dfbec0`

~~~~
| Outdoorsman | O-180 to O-200 | 8 | 5 | 8 | 21 |
~~~~

**PS-134** · SHA-256 `2cbc79fda08bc95132b4624ee485d34e1cec57a69bce35462494be2fe79a4070`

~~~~
| Agriculturalist | O-201 to O-228 | 10 | 6 | 12 | 28 |
~~~~

**PS-135** · SHA-256 `1dbfd3e06fa1f9d8f866e015851110bd3920ba1eb466c23c93d4c4910d3b51a2`

~~~~
| Emergency Responder | O-229 to O-248 | 8 | 6 | 6 | 20 |
~~~~

**PS-136** · SHA-256 `4995110f76b0679195e3589a4d3ca1cda261771e4dbc0656ce42e72d643d8947`

~~~~
| Criminal | O-249 to O-267 | 8 | 5 | 6 | 19 |
~~~~

**PS-137** · SHA-256 `67a263e3be5d8a13bdc9a3ed28f2ce52caa28b7290eb92168a81c96106174eee`

~~~~
| Academic & Researcher | O-268 to O-290 | 11 | 5 | 7 | 23 |
~~~~

**PS-138** · SHA-256 `d934f1521903e276972f36f2c758303b14ab0965c77f387be407892305ee17d3`

~~~~
| Civilian | O-291 to O-352 | 26 | 12 | 24 | 62 |
~~~~

**PS-139** · SHA-256 `5aac5312e11c1a10ca1540afda23e744ad2b7f064be64383408c648a4fdc4882`

~~~~
| **Total** | O-001 to O-352 | **145** | **86** | **121** | **352** |
~~~~

---

## PT-13: Rules and Mechanics/Property and Facilities.md (original table at line 557)

Original header and separator rows:

~~~~
| Facility | Core labor value $ | Core rent $/yr | Core rent with materials sensitivity | DZ labor value BVU | DZ rent BVU/yr | DZ with materials sensitivity | DZ rent in level III worker-days (share of usable days) |
|---|---:|---:|---:|---:|---:|---:|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-140** · SHA-256 `448bcee0549a3dbf8fdad741d6a77d085a0ce38b0235cd12ea29df0b0dc2fc19`

~~~~
| family house | 22024 | 991 | 1487 | 1525 | 69 | 103 | 13.8 (0.05) |
~~~~

**PS-141** · SHA-256 `346414301402efe0e0bb1840e133394dc1e261165896d1a637fea271ccb481e0`

~~~~
| kitchen or restaurant | 39644 | 5418 | 6144 | 2745 | 375 | 425 | 75.0 (0.28) |
~~~~

**PS-142** · SHA-256 `ec0dba9c0206c199bf0b588fbdd97471bf4dfc368d0f1c86720053c83b258e01`

~~~~
| barn | 33036 | 4791 | 5534 | 2288 | 332 | 383 | 66.4 (0.25) |
~~~~

**PS-143** · SHA-256 `b9b13cfd7acb7d30fab2e0269e2aa5c88fcaf6a41d3e4e7218199c49b2d8e74d`

~~~~
| industrial hall | 198218 | 26264 | 29485 | 13725 | 1818 | 2041 | 363.6 (1.37) |
~~~~

**PS-144** · SHA-256 `05220cb7840d7f2a6181996260dbf844e1060f9de5a79dc4ffd1334629ff4a4f`

~~~~
| workshop | 22024 | 3010 | 3413 | 1525 | 208 | 236 | 41.6 (0.16) |
~~~~

---

## PT-14: Rules and Mechanics/Property and Facilities.md (original table at line 546)

Original header and separator rows:

~~~~
| Level | Core $ per day | Dead Zone BVU per day | Core blended $ | Dead Zone blended BVU |
|---:|---:|---:|---:|---:|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-145** · SHA-256 `b75af22486852b714524b45c4f9ef8fe3aa0e9cadfebd27a9e9d345ad7ef6b75`

~~~~
| 1 | 101.38 | 2 | 110.60 | 2.50 |
~~~~

**PS-146** · SHA-256 `9cd87191c4b754bed976f42734402b2166860a07a0e80b1ca16023327d45c1fc`

~~~~
| 2 | 119.82 | 3 | 113.37 | 2.65 |
~~~~

**PS-147** · SHA-256 `c00491450300d8301b8cde32c464a2f4e1203c8a441d100819b65d24437baba6`

~~~~
| 3 | 172.81 | 5 | 127.77 | 3.30 |
~~~~

**PS-148** · SHA-256 `b894e14f1267b16a7a39a656d1699d9f91246648c8f4c2cc0a3eb617c2290bf1`

~~~~
| 4 | 264.98 | 8 | 160.14 | 4.45 |
~~~~

**PS-149** · SHA-256 `8f92ac33e4627c0e22baa6d26b4bf0b833144ff431237b1a40e4d3ed24d7447c`

~~~~
| 5 | 414.75 | 12 | 214.87 | 6.10 |
~~~~

---

## PT-15: Rules and Mechanics/Property and Facilities.md (original table at line 345)

Original header and separator rows:

~~~~
| | Core | Signal Lost | Dead Zone |
|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-150** · SHA-256 `e8161a5b1cbd53008771366faa987a116e3bfa8f4a823a173fdaf7de3793d84f`

~~~~
| Basis of holding | Conventional legal title; leases; custody by employer or agreement | Existing title persists; emergency restrictions may suspend access or use | Possession; recognized settlement claim; negotiated transfer; custody by local agreement |
~~~~

**PS-151** · SHA-256 `f84608f7d53293a4656b15aedaeb74ab458ced807a7f89c502788dc747007dea`

~~~~
| Acquire | F22B route: purchase, lease or construction; seller consent and a recorded F18 transaction | Same, where institutions still record; otherwise a written or witnessed agreement | Take possession of a place with no holder, or negotiate a transfer with the holder; price in labor, goods or agreement, never converted from dollars |
~~~~

**PS-152** · SHA-256 `045862338bd26d7ff9d52dcfc00992574f45117c383c98902a125089b7329e3f`

~~~~
| Transfer | Seller consent plus payment, then the record changes | Seller consent plus agreement; an evacuation order or requisition moves access or use only, for the period and issuer recorded | Recorded agreement between holder and recipient, recognized by the settlement authority where it has jurisdiction (required) |
~~~~

**PS-153** · SHA-256 `f508fffb320688287f95654276b33f7e1ab6da4eeca67661af794a0836ba1a0b`

~~~~
| Leave or lose | Title ends only by sale, gift, inheritance or a legal consequence under F16A | Displacement keeps title and may lose access; no automatic loss | **Abandonment claim:** one full maintenance year without contact, occupation or maintenance (F22C) gives **grounds for an abandonment claim**. It does not extinguish ownership automatically; the claim is decided under section 3 |
~~~~

**PS-154** · SHA-256 `4c2bbe6ca7c790f1bc97e8163b31ef3da5409059a699c86760ef7c22667ec8d5`

~~~~
| Dispute | F16A applies; GM adjudicates | Compare documents, witnesses and the issuing institution's standing; GM adjudicates | Ladder below |
~~~~

---

## PT-16: Rules and Mechanics/Inventory Rules.md (original table at line 1208; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-155** · SHA-256 `f848b41a9506b31e55c895b53de5e4d61e05b2ad4dbbfd506b21da216d9ca22f`

~~~~
| EQ-001 | GMRS handheld radio pair | short range voice; licence in BP | C/R/Ra | 12 oz | $40–$120 | Game-reference estimate, 2026-11-25; Two handheld units with batteries |
~~~~

**PS-156** · SHA-256 `9202b61a428858be5f127bc31cd52e2c63109349972db4b13b5f38af1a73aba0`

~~~~
| EQ-002 | Amateur handheld radio | licence in BP; programmable | C/R/Ra | 10 oz | $40–$150 | Game-reference estimate, 2026-11-25; Handheld with battery |
~~~~

**PS-157** · SHA-256 `4597cbd51e7957eae70421845756f909d123e0d3da40625745cc4daccfc21995`

~~~~
| EQ-003 | HF base radio and antenna | long range; needs power and antenna work | R/R/Ra | 15 lb | $700–$1,800 | Game-reference estimate, 2026-11-25; Base radio, antenna and power supply |
~~~~

**PS-158** · SHA-256 `3ccac66f73d86b7a85e3382efae0f673e24e0aef18900adbc611847e07ae22a9`

~~~~
| EQ-004 | CB radio (vehicle) | short range; no licence | C/R/Ra | 2 lb | $60–$150 | Game-reference estimate, 2026-11-25; Vehicle radio unit |
~~~~

**PS-159** · SHA-256 `86b33e38d246f01d0a2e06f202a8a419f6d67f524671f4992972778ed0765eee`

~~~~
| EQ-005 | Smartphone | needs network; useless without service | C/Ra/U | 7 oz | $150–$900 | Game-reference estimate, 2026-11-25; General-purpose smartphone |
~~~~

**PS-160** · SHA-256 `ee68780957165804e10978a6b03feeba09af071d23582013099044bbdc7f3997`

~~~~
| EQ-006 | Satellite messenger | text only; subscription | R/Ra/U | 3.5 oz | $250–$400 | Game-reference estimate, 2026-11-25; Rechargeable satellite text messenger; service separate |
~~~~

**PS-161** · SHA-256 `a04015dd71a9807fd28f0164b173134e23a07d7d902e2cfadba1325a64c8a97d`

~~~~
| EQ-007 | Hand-crank emergency radio | receive only; self-powered | C/C/R | 1 lb 8 oz | $40–$90 | Game-reference estimate, 2026-11-25; Broadcast receiver with crank and rechargeable battery |
~~~~

**PS-162** · SHA-256 `64b17e8b752ef5871dae94003644cbf2c7f5a778254b0553a2c69f259033ae9e`

~~~~
| EQ-008 | Antenna and cable kit | improves range of a radio | C/R/Ra | 1 lb | $30–$100 | Game-reference estimate, 2026-11-25; General radio antenna and cable |
~~~~

**PS-163** · SHA-256 `bf4b327bdfef0d6d88534af0fba9387d991c0c9c8b36245b39e5b51e6ecf9f37`

~~~~
| EQ-009 | Signal mirror | line-of-sight signalling | C/C/C | 2 oz | $8–$20 | Game-reference estimate, 2026-11-25; Pocket signalling mirror |
~~~~

**PS-164** · SHA-256 `fd612877294a5dbf738107aa0225e5b71512863c8c255d13ae8df9089c552c34`

~~~~
| EQ-010 | Whistle | simple alert | C/C/C | 1 oz | $5–$15 | Game-reference estimate, 2026-11-25; Emergency whistle |
~~~~

**PS-165** · SHA-256 `1002994eccda72f02ba7e08f978920a7b909654f07f02c7eb03133e3f0e1f52b`

~~~~
| EQ-011 | Signal flare kit | one-use visible signal | R/R/Ra | 1 lb | $20–$50 | Game-reference estimate, 2026-11-25; Packaged emergency signalling kit |
~~~~

**PS-166** · SHA-256 `5f15d12e956e9eed898bfe64d8aa7ae31dca2e54c2e32ec4d6253341f3eac305`

~~~~
| EQ-012 | Field intercom set | wired site communications | R/R/Ra | 5 lb | $80–$250 | Game-reference estimate, 2026-11-25; Two-station wired intercom set |
~~~~

---

## PT-17: Rules and Mechanics/Inventory Rules.md (original table at line 1227; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-167** · SHA-256 `eb7d50ebd1dc076e2ed405b778918a02af53826501bcc4c096d2dd5c599aa66c`

~~~~
| EQ-013 | Portable power station | battery pack with inverter | C/R/Ra | 13 lb | $250–$600 | Game-reference estimate, 2026-11-25; Portable battery station, approximately 500 Wh |
~~~~

**PS-168** · SHA-256 `ef960dd13adcf048d8a737d4bda889c1ab801a08add0d329cbfec6ac43160e1f`

~~~~
| EQ-014 | Solar panel 100 W | recharges power station in daylight | C/R/Ra | 9 lb | $100–$250 | Game-reference estimate, 2026-11-25; Foldable 100 W panel |
~~~~

**PS-169** · SHA-256 `0eee74b31a27f44f5f010c50066c394c351dc395b6b5dac9de0558178b5cc18d`

~~~~
| EQ-015 | Inverter generator | fuel-powered electricity; noisy | C/R/Ra | 47 lb 6 oz | $500–$1,200 | Game-reference estimate, 2026-11-25; Portable inverter generator, dry weight; price band spans budget/new and used units through higher-tier models, not a verified premium-model price range |
~~~~

**PS-170** · SHA-256 `98363e318c5872e590abc38695a778839a9239ebe72848544bdd9273f3520718`

~~~~
| EQ-016 | Fuel can 20 L | fuel storage; stock tracked in F20 uses | C/R/Ra | 8 lb | $35–$80 | Game-reference estimate, 2026-11-25; Empty five-gallon fuel container |
~~~~

**PS-171** · SHA-256 `2e2932566e7ae8a00f1c7c298b69168135b19ce6f7d7aad0f55c0d17f0016034`

~~~~
| EQ-017 | Deep-cycle battery | heavy; needs charger | C/R/Ra | 55 lb | $120–$250 | Game-reference estimate, 2026-11-25; 12 V deep-cycle battery, approximately 100 Ah |
~~~~

**PS-172** · SHA-256 `6a769e34c826cca5b572d79ad1195fe5e128732312401446f2c7dc63ece00086`

~~~~
| EQ-018 | Rechargeable battery set (AA) | small devices | C/R/Ra | 4 oz | $10–$25 | Game-reference estimate, 2026-11-25; Four rechargeable AA cells |
~~~~

**PS-173** · SHA-256 `9f1c4940039a028781880a83d75a48f961a8059e1abfbcc2323984a3cd4c3455`

~~~~
| EQ-019 | Hand-crank charger | slow, self-powered | C/C/R | 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Manual emergency charger |
~~~~

**PS-174** · SHA-256 `08d293055677d1240b9cecbfafea2298e390fe0822a666543c908d912c018bac`

~~~~
| EQ-020 | Extension cord and power strip | distribution | C/R/Ra | 5 lb | $30–$70 | Game-reference estimate, 2026-11-25; 50 ft extension cord and power strip |
~~~~

**PS-175** · SHA-256 `b91aa147f465a317aaa7d6737c7b1bdae8a60d1687941cd8452d7cce0a3c0b5b`

~~~~
| EQ-021 | Battery charger (mains) | needs mains or generator | C/R/Ra | 1 lb | $15–$40 | Game-reference estimate, 2026-11-25; Four-slot household battery charger |
~~~~

**PS-176** · SHA-256 `043d5da4155b96d26739a0ee52781abf1a70d4d7572a12b6f774c5f99bd57083`

~~~~
| EQ-022 | Wind or micro-hydro kit | small renewable source; needs setup (Construction) | R/R/R | 35 lb | $300–$1,000 | Game-reference estimate, 2026-11-25; Small renewable generation kit; installation materials separate |
~~~~

---

## PT-18: Rules and Mechanics/Inventory Rules.md (original table at line 1244; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-177** · SHA-256 `7cdd273401ce4fb552d5dae575911210f8511b478279a7fd96f5dcd4f5e4070d`

~~~~
| EQ-023 | LED flashlight | needs batteries | C/C/R | 6 oz | $15–$50 | Game-reference estimate, 2026-11-25; Handheld LED light with batteries |
~~~~

**PS-178** · SHA-256 `03392931035a1c9e5be9f61b7e840fd4ea72be9a80240a6a8ac9bc6aaf48a98b`

~~~~
| EQ-024 | Headlamp | hands-free light | C/C/R | 3.2 oz | $15–$35 | Game-reference estimate, 2026-11-25; Headlamp with batteries |
~~~~

**PS-179** · SHA-256 `8a7fec4041670460cfe0b64399eb57b7ca02d21e594fe4efb33bec836e123293`

~~~~
| EQ-025 | Battery lantern | area light | C/C/R | 1 lb | $20–$50 | Game-reference estimate, 2026-11-25; Portable battery lantern |
~~~~

**PS-180** · SHA-256 `6786bc88b2ce26e4b3bcf82387155066aa7e0d1b1c7aaf9005200c3a57fcc93a`

~~~~
| EQ-026 | Oil lamp | fuel-burning light | C/C/C | 1 lb 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Empty household oil lamp |
~~~~

**PS-181** · SHA-256 `3fc8134cc3c271f5a509a050226a49c158b8175d781d4f6030aec7108421c8b4`

~~~~
| EQ-027 | Candles (pack) | simple light, fire risk | C/C/C | 1 lb | $5–$15 | Game-reference estimate, 2026-11-25; Pack of household candles |
~~~~

---

## PT-19: Rules and Mechanics/Inventory Rules.md (original table at line 1256; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-182** · SHA-256 `88fdb1c4c7c14dcd4c3165e3899d65d2b4f000c3a9110941f2a363cbd2065b51`

~~~~
| EQ-030 | Hand saw | — | C/C/R | 1 lb 4 oz | $15–$35 | Game-reference estimate, 2026-11-25; General-purpose hand saw |
~~~~

**PS-183** · SHA-256 `da8a6f16a75291c7252fb512f688773c53ecbc6ad92dc206822ec5b65b0fb3e5`

~~~~
| EQ-033 | Shovel | — | C/C/R | 4 lb | $20–$50 | Game-reference estimate, 2026-11-25; Full-size shovel |
~~~~

**PS-184** · SHA-256 `a5a985776b5cc76bcdc7a122a7a4af254e8a9a0f18725b97602f8b56ea643c7a`

~~~~
| EQ-035 | Pliers set | — | C/C/R | 2 lb | $20–$60 | Game-reference estimate, 2026-11-25; Three-piece pliers set |
~~~~

**PS-185** · SHA-256 `11701075295b02033b62ecc2b4e0dfee52ddda80e2ea955fc16ea5f345cd9770`

~~~~
| EQ-036 | Wrench and socket set | — | C/C/R | 8 lb | $40–$150 | Game-reference estimate, 2026-11-25; General mechanic socket and wrench set |
~~~~

**PS-186** · SHA-256 `96ec377b91ba50cfe0cf7faa0bbf40d9946980bb4905e7e7f24ff98b71815466`

~~~~
| EQ-037 | Screwdriver set | — | C/C/R | 2 lb | $15–$50 | Game-reference estimate, 2026-11-25; Assorted screwdrivers |
~~~~

**PS-187** · SHA-256 `eccce2bdc55b069fe8062dbe446ea219a2fae44976b09b085cd2f17e9a294f36`

~~~~
| EQ-038 | Multimeter | Electronics checks | C/C/R | 12 oz | $20–$100 | Game-reference estimate, 2026-11-25; Digital multimeter |
~~~~

**PS-188** · SHA-256 `0d36237957d64733ca7844e9da83ad9973932265fcfa908d8a42fded3d871fc6`

~~~~
| EQ-039 | Soldering iron | needs power | C/R/Ra | 8 oz | $15–$50 | Game-reference estimate, 2026-11-25; Electric soldering iron |
~~~~

**PS-189** · SHA-256 `233764ef9f6d45c1103667cc99331b32dc97e45e591d381ba3a669535ce732ed`

~~~~
| EQ-040 | Cordless drill | needs battery power | C/R/Ra | 4 lb | $80–$200 | Game-reference estimate, 2026-11-25; Drill with battery and charger |
~~~~

**PS-190** · SHA-256 `64c43f269e273790b995f1e666d8e378b7b954bce7e23f6bb3bec2def015e53d`

~~~~
| EQ-041 | Hand drill and bits | no power needed | C/C/R | 3 lb | $30–$80 | Game-reference estimate, 2026-11-25; Manual drill and assorted bits |
~~~~

**PS-191** · SHA-256 `c7ffcbf37f2d7f9f71d2136d190836dbc27a2bbe640f49e9030b303f6639fa55`

~~~~
| EQ-042 | Chainsaw | harm High profile if misused; needs fuel | C/R/Ra | 12 lb | $150–$350 | Game-reference estimate, 2026-11-25; General chainsaw, dry |
~~~~

**PS-192** · SHA-256 `62057a257a6023fa5756ff77dd249b1d37fe4f966cde8999a43f08a4b21b1829`

~~~~
| EQ-043 | Bolt cutters | — | C/C/R | 5 lb | $25–$70 | Game-reference estimate, 2026-11-25; General bolt cutters |
~~~~

**PS-193** · SHA-256 `55ac4be4046cf5aa967a63117d6948cea11eade83d5803527d8735eed1d2f330`

~~~~
| EQ-044 | Tape measure and level | — | C/C/R | 2 lb | $20–$50 | Game-reference estimate, 2026-11-25; Tape measure and spirit level |
~~~~

**PS-194** · SHA-256 `9f760539083beccf93b8a70db2681d14d0b2916be275feea6a279b04f8681211`

~~~~
| EQ-045 | Rope 15 m | — | C/C/R | 2 lb | $15–$40 | Game-reference estimate, 2026-11-25; Approximately 50 ft utility rope |
~~~~

**PS-195** · SHA-256 `b5d0742c950fc7af26741b9a9ba8d21a0294a7b083df7554387eabe987e04d8a`

~~~~
| EQ-046 | Duct tape and zip ties | repair supplies | C/C/R | 1 lb | $10–$25 | Game-reference estimate, 2026-11-25; One tape roll and assorted ties |
~~~~

**PS-196** · SHA-256 `7d61b550290e3601ce3f1f35714dfdd91ef7cc28a24da0c074a1e90e2ef1bd44`

~~~~
| EQ-047 | Tarpaulin | shelter or cover | C/C/R | 3 lb | $15–$40 | Game-reference estimate, 2026-11-25; General utility tarp |
~~~~

**PS-197** · SHA-256 `730404e566df63946d4b2508b2d10267844ad3952b1c9492fa79de37c4b1b19f`

~~~~
| EQ-048 | Work gloves | — | C/C/R | 5 oz | $10–$30 | Game-reference estimate, 2026-11-25; Pair of work gloves |
~~~~

**PS-198** · SHA-256 `b457746800ae404669751c1a9bcde4c9e991b643f300e5ad96a1db5adbfe52a3`

~~~~
| EQ-051 | Multitool | — | C/C/R | 8 oz | $25–$100 | Game-reference estimate, 2026-11-25; General multitool |
~~~~

**PS-199** · SHA-256 `5e0f4d2868128c30ea958001632b61ef5c915e4f5b335d464fede4232155095e`

~~~~
| EQ-054 | Welding kit | needs power and fuel; scale 4+ projects | R/R/Ra | 55 lb | $250–$800 | Game-reference estimate, 2026-11-25; Portable welding equipment; consumables separate |
~~~~

---

## PT-20: Rules and Mechanics/Inventory Rules.md (original table at line 1281; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-200** · SHA-256 `95077bed1e2ca33a4d7a7fa1b4d4cd7fb8053126a8d544f9c74de65d31eacad0`

~~~~
| EQ-055 | First aid kit | supports routine care; 1 care-use per daily assessment | C/R/Ra | 1 lb 8 oz | $25–$75 | Game-reference estimate, 2026-11-25; General household or field first aid kit |
~~~~

**PS-201** · SHA-256 `e573adfb2a1dbc819cb633afcccae0f2e8ecfd15ff78f3d325ac40f2851fe57a`

~~~~
| EQ-056 | Trauma kit | supports stabilization attempts (one use each) | R/R/Ra | 2 lb | $60–$180 | Game-reference estimate, 2026-11-25; Packaged trauma supplies |
~~~~

**PS-202** · SHA-256 `3fbb4e3dc97490f044e00430bc0e06b1d66b438caaa38b374c11d15ddd477bcc`

~~~~
| EQ-057 | Bandage and dressing set | — | C/R/Ra | 8 oz | $10–$30 | Game-reference estimate, 2026-11-25; Assorted dressings |
~~~~

**PS-203** · SHA-256 `80f73098e543aedf19f25c3e6e06a4e763c5b5441aaa34e44e1494e82478ab73`

~~~~
| EQ-058 | Antiseptic and wound-care set | — | C/R/Ra | 12 oz | $10–$30 | Game-reference estimate, 2026-11-25; Packaged wound-care supplies |
~~~~

**PS-204** · SHA-256 `7f642cf3879fbefd83ce4493cc2bbac2a444538a34512561a088a54b3954b772`

~~~~
| EQ-059 | Splint set | — | C/R/Ra | 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Portable splint set |
~~~~

**PS-205** · SHA-256 `2560a1f732c6bf3593299737ce115700096c8a27dba2cf617556a80b89a0f923`

~~~~
| EQ-060 | Stethoscope and thermometer | assessment aids | R/R/Ra | 8 oz | $25–$100 | Game-reference estimate, 2026-11-25; Basic assessment instruments |
~~~~

**PS-206** · SHA-256 `54c90bc0fe84c4b403bd7777b6b6301f2dcdb04cdf6d5998e2c347284bab88a5`

~~~~
| EQ-061 | Pulse oximeter | assessment aid; needs battery | C/R/Ra | 2 oz | $20–$50 | Game-reference estimate, 2026-11-25; Battery-powered fingertip instrument |
~~~~

**PS-207** · SHA-256 `d91ec6eae13f925c530359da85b5bf1536e2fcce6eea0fc4b2fc5ccf34ce9c19`

~~~~
| EQ-062 | Blood pressure cuff | assessment aid | C/R/Ra | 1 lb | $25–$60 | Game-reference estimate, 2026-11-25; Manual blood pressure instrument |
~~~~

**PS-208** · SHA-256 `2d6a98723a342453a95325282a7be4cfeac1bcd297c64d0b1cf11136496d76d0`

~~~~
| EQ-063 | Field surgical kit | qualified use; restricted | R/R/Ra | 2 lb | $100–$300 | Game-reference estimate, 2026-11-25; Specialist medical instrument kit |
~~~~

**PS-209** · SHA-256 `6769631a9219bd891172e664d7345b43f7e8a783fc693fb494bd1134429128a8`

~~~~
| EQ-064 | Common medications (assorted) | supports care; expiry tracked | C/R/Ra | 8 oz | $15–$50 | Game-reference estimate, 2026-11-25; Assorted nonprescription supplies |
~~~~

**PS-210** · SHA-256 `7da8f98a9960c97f30df6ff5cb6b9fcde61c8fc44a2ea3c3d7234b5985e35581`

~~~~
| EQ-065 | Hygiene and sanitation kit | sanitation supplies | C/R/Ra | 2 lb | $20–$50 | Game-reference estimate, 2026-11-25; Personal hygiene kit |
~~~~

**PS-211** · SHA-256 `6b5d3ce039c9123a161a498782bf046e3ca5f9e988b4614db3def867035359cf`

~~~~
| EQ-066 | Water purification tablets | safer water supplies | C/C/R | 1 oz | $10–$20 | Game-reference estimate, 2026-11-25; Packaged water treatment tablets |
~~~~

---

## PT-21: Rules and Mechanics/Inventory Rules.md (original table at line 1300; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-212** · SHA-256 `00a2a4481c535aa32d3939a9b8b7ae82ced8f703b1a60d848f210d376a9b3b3e`

~~~~
| EQ-067 | Backpack 40 L | carries load | C/C/R | 3 lb | $60–$180 | Game-reference estimate, 2026-11-25; Approximately 40 L backpack |
~~~~

**PS-213** · SHA-256 `e96fd88caef3bf6f0df8da62e7f578df4cdef244d94849bce90aa15d7ba194c5`

~~~~
| EQ-068 | Tent, two person | shelter | C/C/R | 3 lb 4 oz | $100–$550 | Game-reference estimate, 2026-11-25; Two-person three-season tent, packaged |
~~~~

**PS-214** · SHA-256 `66d06616a6e33356169ae163e8df38c68ca533adc507c1e1cff2022566062782`

~~~~
| EQ-069 | Sleeping bag | cold weather protection | C/C/R | 3 lb | $50–$180 | Game-reference estimate, 2026-11-25; General three-season sleeping bag |
~~~~

**PS-215** · SHA-256 `4da6948b2c6abf4fdf2b244dee8568640d404714d93d550679222a6c14e1b310`

~~~~
| EQ-070 | Sleeping pad | — | C/C/R | 1 lb 4 oz | $25–$100 | Game-reference estimate, 2026-11-25; Single-person sleeping pad |
~~~~

**PS-216** · SHA-256 `12903866c0787585a260ae51694d17de97b716d428299687a17bd73149a03a8d`

~~~~
| EQ-071 | Water filter (pump or squeeze) | safe water source; replacement elements are a supply | C/C/R | 8.2 oz complete reference kit; 3 oz filter only | $45.95–$45.99 | 2026-11-25: https://www.sawyer.com/product/squeeze-water-filter-system ; https://www.rei.com/product/103050/sawyer-squeeze-water-filter-system ; 0.1 micron hollow fiber, two pouches and cleaning accessories; squeeze reference variant |
~~~~

**PS-217** · SHA-256 `deede027892cb6530699bfcb76d210b65dc07f3b0bcad157be0f32e62a3a389b`

~~~~
| EQ-072 | Water bottle or bladder | — | C/C/R | 6 oz | $10–$35 | Game-reference estimate, 2026-11-25; Empty one-quart container |
~~~~

**PS-218** · SHA-256 `029101eed971a323dfbd2dada9dc827510a5b201c0625bb12b95710b79966a21`

~~~~
| EQ-073 | Collapsible water jug | storage | C/C/R | 1 lb | $15–$35 | Game-reference estimate, 2026-11-25; Empty collapsible five-gallon jug |
~~~~

**PS-219** · SHA-256 `23de54ccf32e0e5b79b60d568393f5f510167d65d35106ca9f15c79fbbba024c`

~~~~
| EQ-074 | Camp stove | needs fuel canisters | C/R/Ra | 12 oz | $25–$80 | Game-reference estimate, 2026-11-25; Portable camp stove without fuel |
~~~~

**PS-220** · SHA-256 `95778d4620d6d3eae514c7557eb14f999ba68a02234262c3904100d1d650ceff`

~~~~
| EQ-075 | Fuel canisters | consumable | C/R/Ra | 13 oz | $6–$12 | Game-reference estimate, 2026-11-25; Single full camp fuel canister |
~~~~

**PS-221** · SHA-256 `1d37509b7eb89fe4c83854f225754efc788ac509196f90742c55e08253323632`

~~~~
| EQ-076 | Cookset | — | C/C/R | 2 lb | $25–$80 | Game-reference estimate, 2026-11-25; Compact camp cookware |
~~~~

**PS-222** · SHA-256 `e78353c96a3530de990754fe9c04461f3ce5e16cfd6210904383d97f5a492b6b`

~~~~
| EQ-077 | Emergency food rations (pack) | food units per F20 | C/R/Ra | 2 lb | $15–$35 | Game-reference estimate, 2026-11-25; Packaged emergency ration assortment |
~~~~

**PS-223** · SHA-256 `8e59722116b0249b775dbb19748838de44d80b19314804ac66168411ad34defc`

~~~~
| EQ-078 | Canned food (case) | food units; long shelf life | C/R/Ra | 12 lb | $15–$35 | Game-reference estimate, 2026-11-25; Case of twelve standard cans |
~~~~

**PS-224** · SHA-256 `9df1dbe791689e3ba17f13142c3f48da1eee94215e1dd29010f9e974274038f6`

~~~~
| EQ-079 | Compass | Navigation | C/C/R | 2 oz | $15–$50 | Game-reference estimate, 2026-11-25; Baseplate compass |
~~~~

**PS-225** · SHA-256 `b9141c3ced19a78bc3ee3903c95d5cd219cc43d3ceaf44de76f2dc95b7f22870`

~~~~
| EQ-080 | Paper map set (regional) | Navigation | C/C/R | 8 oz | $10–$30 | Game-reference estimate, 2026-11-25; Regional printed map set |
~~~~

**PS-226** · SHA-256 `3b78f641b8f307c315f96d541519df60dd424c87d849cb5dda36daa805928d2e`

~~~~
| EQ-081 | Handheld GPS | needs batteries and signal | C/Ra/U | 8 oz | $100–$350 | Game-reference estimate, 2026-11-25; Battery-powered handheld navigation device |
~~~~

**PS-227** · SHA-256 `18248b3fe9d9a581048c9e3e57e80e6b4011c304004f4b038e6c6f4a099ebd56`

~~~~
| EQ-083 | Fire starter kit and lighter | — | C/C/R | 4 oz | $10–$25 | Game-reference estimate, 2026-11-25; Packaged fire-starting supplies |
~~~~

**PS-228** · SHA-256 `bf0900c4fb5c2347bac64dc72810420f2b1e7b30d6730988fec8d8890b0ef2b0`

~~~~
| EQ-084 | Rain jacket | weather protection | C/C/R | 12 oz | $40–$150 | Game-reference estimate, 2026-11-25; Packable rain shell |
~~~~

**PS-229** · SHA-256 `56c3c2a3c9d2fa61e59b6515ab29141934f762f2eb87dafb7cffb564b88c111e`

~~~~
| EQ-085 | Hiking boots | — | C/C/R | 3 lb | $80–$200 | Game-reference estimate, 2026-11-25; Pair of hiking boots |
~~~~

**PS-230** · SHA-256 `160210fd21705bb893cf26ea39af27900754b6b5a64cf3c8f3aae3a060bba5fd`

~~~~
| EQ-086 | Winter coat | cold protection | C/C/R | 3 lb | $80–$250 | Game-reference estimate, 2026-11-25; Insulated winter coat |
~~~~

**PS-231** · SHA-256 `7cc4272157ffefc8d8cba9d6c65c8b133707b15e480c0f62f0c5c262a9214be9`

~~~~
| EQ-087 | Wool blanket | — | C/C/R | 4 lb | $40–$100 | Game-reference estimate, 2026-11-25; Full-size wool blanket |
~~~~

**PS-232** · SHA-256 `5ec968fa14bb8e551406c41c092c7bc5da1ba65687b93f5ef5255f19d36683c1`

~~~~
| EQ-088 | Fishing kit | food source; needs time and skill | C/C/C | 1 lb | $20–$60 | Game-reference estimate, 2026-11-25; Compact fishing tackle kit |
~~~~

**PS-233** · SHA-256 `23ba8938969c7fc77481a5985a8e57e80c566f6642da29a65172839b79bc8dc1`

~~~~
| EQ-089 | Seed packet set | Agriculture; seasonal | C/R/R | 4 oz | $10–$30 | Game-reference estimate, 2026-11-25; Assorted vegetable seed packets |
~~~~

---

## PT-22: Rules and Mechanics/Inventory Rules.md (original table at line 1329; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-234** · SHA-256 `d8ebee931131fff629efdda097109a5d6ffe3dcf2116a293c99da4f16834a843`

~~~~
| EQ-090 | Heavy work clothing | armor 1 against abrasion and minor impacts | C/C/R | 4 lb | $50–$120 | Game-reference estimate, 2026-11-25; Work shirt and trousers |
~~~~

**PS-235** · SHA-256 `6f25b53855b9df3d32cfc8c8b01d770bb3e30ba2e9ab2be8870a3fdd626ec9d4`

~~~~
| EQ-091 | Hi-visibility vest | — | C/C/R | 4 oz | $8–$25 | Game-reference estimate, 2026-11-25; High visibility work vest |
~~~~

**PS-236** · SHA-256 `a6c10200a7549dea2d9614ba6893dc296e66d0cf469812477c0e9b22300f1a09`

~~~~
| EQ-092 | Hard hat | armor 1 against falling debris | C/C/R | 14 oz | $15–$50 | Game-reference estimate, 2026-11-25; Industrial hard hat |
~~~~

**PS-237** · SHA-256 `9d0daefad1b56a00a9641ef491049e0a9e0132b725dc990828bd50c2e1cc0260`

~~~~
| EQ-093 | Safety glasses | — | C/C/R | 2 oz | $8–$25 | Game-reference estimate, 2026-11-25; Safety eyewear |
~~~~

**PS-238** · SHA-256 `a54e1d5b6f34bbc132cb8eccc0b6b7db1cce828dbbd91db48301f035a396a1c6`

~~~~
| EQ-095 | Protective vest | armor 2 against the harm types it covers | R/R/Ra | 8 lb | $200–$600 | Game-reference estimate, 2026-11-25; Fictional protective vest |
~~~~

**PS-239** · SHA-256 `0ab738da00954e91f8228cdddde3b482dfc104567822fbb94c326412a771f371`

~~~~
| EQ-096 | Rigid helmet | armor 1 head protection | R/R/Ra | 3 lb | $80–$250 | Game-reference estimate, 2026-11-25; Fictional rigid protective helmet |
~~~~

---

## PT-23: Rules and Mechanics/Inventory Rules.md (original table at line 1343; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-240** · SHA-256 `52c53e4b9a35674788721c23a47f71fb4d76c977c7ee979833ca218093aef92a`

~~~~
| EQ-108 | Bicycle | — | C/C/C | 30 lb | $200–$600 | Game-reference estimate, 2026-11-25; General adult bicycle |
~~~~

**PS-241** · SHA-256 `22d9933cadf296bc26cb99df104f38c42fcb56286414e184570497a3ddd72f0f`

~~~~
| EQ-109 | Electric bicycle | needs charging | C/R/Ra | 55 lb | $700–$2,000 | Game-reference estimate, 2026-11-25; Adult electric bicycle |
~~~~

**PS-242** · SHA-256 `adb43500d855bee0445f482ba18e73e75826f651ca9784b5e41d70c4f6b265f3`

~~~~
| EQ-110 | Motorcycle | — | C/R/Ra | 450 lb | $3,000–$8,000 | Game-reference estimate, 2026-11-25; General used road motorcycle |
~~~~

**PS-243** · SHA-256 `bc7b87a4a9c6d15cf59cd5f7971a2260931596b780e86afc00f2d423d8a6be6b`

~~~~
| EQ-111 | Passenger car | — | C/R/Ra | 3,200 lb | $6,000–$20,000 | Game-reference estimate, 2026-11-25; Used passenger car, curb weight |
~~~~

**PS-244** · SHA-256 `7c98ed7f53a1d6c5ad8ed73747a0adf5859d34733f8b8d4083f3ef59da86cf9b`

~~~~
| EQ-112 | Pickup truck | cargo and towing | C/R/Ra | 5,000 lb | $10,000–$30,000 | Game-reference estimate, 2026-11-25; Used pickup, curb weight |
~~~~

**PS-245** · SHA-256 `96766d7bf6c640f4cf89a11910acb5b57afbd4255050c9ba83d2d90f1df48ff1`

~~~~
| EQ-113 | Cargo van | — | C/R/Ra | 5,500 lb | $10,000–$30,000 | Game-reference estimate, 2026-11-25; Used cargo van, curb weight |
~~~~

**PS-246** · SHA-256 `5ef75dc5f24e14bfebf1e0ac89f02131e893f4e6da259e1cde86396f128225f8`

~~~~
| EQ-114 | Farm tractor | needs fuel; Agriculture work | C/R/Ra | 3,500 lb | $8,000–$25,000 | Game-reference estimate, 2026-11-25; Used compact farm tractor |
~~~~

**PS-247** · SHA-256 `7cfba6b889f2988fcf2faff3f59c2236aff387a3ae0c9944c6f5155b178eeb15`

~~~~
| EQ-115 | All-terrain vehicle | — | C/R/Ra | 650 lb | $3,000–$8,000 | Game-reference estimate, 2026-11-25; General utility ATV |
~~~~

**PS-248** · SHA-256 `4a3ee02684be6914118cc60068870887e2dfb6f03bcfc5cf3f5764448f2b8cc8`

~~~~
| EQ-116 | Rowboat or canoe | — | C/C/C | 75 lb | $400–$1,200 | Game-reference estimate, 2026-11-25; Two-person canoe |
~~~~

**PS-249** · SHA-256 `e36e5cd418d06778190d26c3d41b55941c8ac4c9b3e9eb08dff9b185900f2f6f`

~~~~
| EQ-117 | Utility trailer | — | C/R/R | 750 lb | $1,000–$3,000 | Game-reference estimate, 2026-11-25; Empty utility trailer |
~~~~

**PS-250** · SHA-256 `b9f2840ea4a608ff9fc02133915a85890c49cdb47863107653e9269487842008`

~~~~
| EQ-119 | Riding horse and tack | animal care required (Animal Husbandry) | R/C/C | 1,100 lb | $1,500–$6,000 | Game-reference estimate, 2026-11-25; Horse and tack combined; animal mass not carried inventory |
~~~~

---

## PT-24: Rules and Mechanics/Inventory Rules.md (original table at line 1361; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-251** · SHA-256 `97cd1c406bcdf9bac8b5260e380e4b2ccf54010c172a3a4cf551e50aef5bbd11`

~~~~
| EQ-120 | Hand tool set (garden) | — | C/C/C | 8 lb | $40–$100 | Game-reference estimate, 2026-11-25; Assorted manual garden tools |
~~~~

**PS-252** · SHA-256 `972a9892665aaceb9a172dfd6d00d317e2627972f68d8bd551cfc2663a5e76cc`

~~~~
| EQ-121 | Irrigation hose and fittings | — | C/C/C | 12 lb | $30–$80 | Game-reference estimate, 2026-11-25; 50 ft hose and fittings |
~~~~

**PS-253** · SHA-256 `f92cf1c45a303190ec1cedb1ad6fade3d05000ec4279ce2006e89b0cd0299ecc`

~~~~
| EQ-122 | Fencing kit | — | C/C/C | 60 lb | $100–$250 | Game-reference estimate, 2026-11-25; Small fencing supply bundle |
~~~~

**PS-254** · SHA-256 `4ca142e674413b20b7995d5d8ec687da259ef165fa9d0d7997da67816d074b36`

~~~~
| EQ-123 | Poultry coop kit | — | C/C/C | 100 lb | $200–$500 | Game-reference estimate, 2026-11-25; Small poultry shelter kit |
~~~~

**PS-255** · SHA-256 `6b9440ca9323bcd112241f5bc96a43975c7de5894446d729035957a3be3c5e9d`

~~~~
| EQ-124 | Livestock feed (bag) | food unit for animals | C/C/C | 50 lb | $15–$35 | Game-reference estimate, 2026-11-25; One bag of livestock feed |
~~~~

**PS-256** · SHA-256 `3a4c24a2e932fff833933e8d10557a72652ec5ec0d89d8979ffed84c99aa42de`

~~~~
| EQ-125 | Beehive kit | Animal Husbandry; seasonal | C/C/C | 35 lb | $100–$250 | Game-reference estimate, 2026-11-25; Empty starter hive equipment |
~~~~

**PS-257** · SHA-256 `11b441e917c854b02210b18de097a61dcd4d1bb1b6b453bbd2b923364b64603e`

~~~~
| EQ-126 | Food dehydrator | needs power or sun | C/R/Ra | 8 lb | $50–$150 | Game-reference estimate, 2026-11-25; Household electric dehydrator |
~~~~

**PS-258** · SHA-256 `ecfca26d154ab7a07ad34e423edd4bd1d95613bf1ce021e7cdd89f18b0bfd2e2`

~~~~
| EQ-127 | Canning and preserving kit | Food preservation; supplies consumed | C/C/C | 20 lb | $100–$250 | Game-reference estimate, 2026-11-25; Canner and starter jar set |
~~~~

**PS-259** · SHA-256 `2acf9230d151eb2886364aa9045c4f06be2a2dc8bd1a79432bb57cc8019af5b4`

~~~~
| EQ-128 | Hand grain mill | — | C/C/C | 12 lb | $70–$200 | Game-reference estimate, 2026-11-25; Manual grain mill |
~~~~

**PS-260** · SHA-256 `71de3e52811d36a8a0f9a73bdc2242e07a1c04dab053443d634d2070fa41e402`

~~~~
| EQ-129 | Fertilizer or compost supply | — | C/C/C | 40 lb | $8–$30 | Game-reference estimate, 2026-11-25; Bag of soil amendment |
~~~~

---

## PT-25: Rules and Mechanics/Inventory Rules.md (original table at line 1378; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-261** · SHA-256 `e4ba56c9a75390056116d287d5e69d63dbe903cf35757d52e1fd94da9bd9b66b`

~~~~
| EQ-130 | Laptop | needs power | C/R/Ra | 4 lb | $300–$1,000 | Game-reference estimate, 2026-11-25; General laptop with charger |
~~~~

**PS-262** · SHA-256 `eee9a2fc47450616c7fc01079cd04b2774e2a98fdf90e5e1d52642ab8738cfa6`

~~~~
| EQ-131 | Tablet | needs power | C/R/Ra | 1 lb 4 oz | $150–$600 | Game-reference estimate, 2026-11-25; General tablet with charger |
~~~~

**PS-263** · SHA-256 `8e0baaf10d927aec9c82af638d5089194ddf542deaf25cd12fc8c8f26f30d8fd`

~~~~
| EQ-132 | External storage drive | — | C/R/Ra | 8 oz | $50–$120 | Game-reference estimate, 2026-11-25; Portable external storage drive |
~~~~

**PS-264** · SHA-256 `7de855f97958fdbe97d5ca644e55a6e730052277cd5336de0a011e0083c3d97f`

~~~~
| EQ-133 | Digital camera | evidence capture | C/R/Ra | 1 lb 8 oz | $200–$700 | Game-reference estimate, 2026-11-25; General digital camera with battery |
~~~~

**PS-265** · SHA-256 `87e8c9c8e56a2ed49213d09a0005b2016ed7b7dfb552655ffd7757f7dc84acbe`

~~~~
| EQ-134 | Voice recorder | — | C/R/Ra | 4 oz | $30–$100 | Game-reference estimate, 2026-11-25; Portable digital voice recorder |
~~~~

**PS-266** · SHA-256 `79a2dbc28945e6e8107199c537dd571f151464593fe96579bc5126ad133799ae`

~~~~
| EQ-137 | Magnifier and UV light | Search | C/R/Ra | 8 oz | $20–$60 | Game-reference estimate, 2026-11-25; Hand magnifier and UV inspection light |
~~~~

**PS-267** · SHA-256 `56db2839ad6e7bfb43c36d1191f91d1ab5ccf37a71f16fbb7cd909e9fbd7f044`

~~~~
| EQ-138 | Notebook and printed forms | — | C/C/C | 1 lb | $5–$20 | Game-reference estimate, 2026-11-25; Notebook and assorted forms |
~~~~

**PS-268** · SHA-256 `047690ae7dd196f3e2c8d7ca91ba4ed965d1bf885468ab1a4dea5834bb721741`

~~~~
| EQ-139 | Drone (small) | Surveillance; battery limited | R/Ra/U | 2 lb | $200–$700 | Game-reference estimate, 2026-11-25; Generic small camera drone kit |
~~~~

**PS-269** · SHA-256 `43bd4e3b5df5fe5ca0aea0d7ea86ebb22a665003d594e76cb1a3cae007f14dab`

~~~~
| EQ-140 | Printed map and evidence board kit | case management | C/C/C | 5 lb | $25–$80 | Game-reference estimate, 2026-11-25; Portable case organization supplies |
~~~~

---

## PT-26: Rules and Mechanics/Inventory Rules.md (original table at line 1394; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-270** · SHA-256 `b8290975bb0575800b2f946bf5240d1311410149d2dce4ccf0cccf0dd729d6fa`

~~~~
| EQ-141 | Salt or spice supply | trade good | C/C/C | 2 lb | $5–$20 | Game-reference estimate, 2026-11-25; Packaged salt and spices |
~~~~

**PS-271** · SHA-256 `f77573e0a7e4139c9dd185ff90959737a10cbececda7fd7f630241f58e35c765`

~~~~
| EQ-142 | Tobacco or alcohol (small lot) | trade good | C/C/C | 2 lb | $15–$50 | Game-reference estimate, 2026-11-25; Abstract small trade lot |
~~~~

**PS-272** · SHA-256 `50e9a9cc604cb30aede19f732bf23dc4f3309d6c78278a4dde051d99555e9165`

~~~~
| EQ-143 | Spare parts bundle (generic) | repair supplies | C/C/C | 5 lb | $20–$100 | Game-reference estimate, 2026-11-25; Assorted general repair supplies |
~~~~

**PS-273** · SHA-256 `dff0269e2b347b3909070b9c7aa0febeeb77356cacef3c5f4a4efb058c166ae0`

~~~~
| EQ-144 | Medicine bundle (assorted) | trade good | C/R/Ra | 1 lb | $30–$100 | Game-reference estimate, 2026-11-25; Abstract assorted medical trade supplies |
~~~~

**PS-274** · SHA-256 `dc273c29c81440d1c77a0e648d27c0c7959326e57fd7a59c726a9802f2750d33`

~~~~
| EQ-145 | Fuel (small lot) | trade good | C/R/Ra | 6 lb 8 oz | $3–$6 | Game-reference estimate, 2026-11-25; One gallon of fuel with lightweight container allowance |
~~~~

**PS-275** · SHA-256 `417dda85b456ddcabad2e0da9ea07bd41fdc98df0ac351436f5fd1c4e05f73e1`

~~~~
| EQ-146 | Veterinary field kit | animal care only; no medication | C/C/C | 3 lb 12 oz | $40–$120 | Game-reference estimate, 2026-12-13 (D-P2-01); DR-17 bundle, provisional components |
~~~~

---

## PT-27: Rules and Mechanics/Inventory Rules.md (original table at line 1430; equipment availability, same method)

Original header and separator rows:

~~~~
| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date | Source line |
|---|---|---|---|---|---|---|---|
~~~~

Slots (original row, verbatim, with SHA-256):

**PS-276** · SHA-256 `30f8898b1f3c5b76a1ce5f942213263eb07d2df89f60c1e94da425f4c2199de6`

~~~~
| EQ-032 | Felling axe | harm High profile, two-handed | C/C/R | 5 lb | $35–$100 | Game-reference estimate, 2026-11-25; Full-size axe | | 79 |
~~~~

**PS-277** · SHA-256 `872f39bb80fe1d9100a5586b3236c8e1b906ed8add94aace6c639da894ab411e`

~~~~
| EQ-034 | Crowbar | harm Moderate profile | C/C/R | 3 lb | $15–$40 | Game-reference estimate, 2026-11-25; General pry bar | | 81 |
~~~~

**PS-278** · SHA-256 `754e24c8e458759bb401312b69f49e05c5d5a2514c189388b3994de09c63a7f2`

~~~~
| EQ-097 | Protective suit (chemical) | specialist hazard protection | R/R/Ra | 3 lb | $50–$200 | Game-reference estimate, 2026-11-25; Specialist protective garment | | 163 |
~~~~

**PS-279** · SHA-256 `2c45cddc634a48b2f4d4d31979e695f09afdce98ae5d4d6a3a413212f47ed2d5`

~~~~
| EQ-098 | Improvised weapon | harm Low–Moderate profile | C/C/C | 2 lb | $0–$20 | Game-reference estimate, 2026-11-25; Abstract improvised item | | 170 |
~~~~

**PS-280** · SHA-256 `f1ebe65f4baa874589aab6f249a25147692382eec62e423c12703e52ad23ddfd`

~~~~
| EQ-099 | Baton or club | harm Moderate profile, engaged | C/C/C | 2 lb | $10–$40 | Game-reference estimate, 2026-11-25; Generic fictional club | | 171 |
~~~~

**PS-281** · SHA-256 `ca9b1293f2553c4328289158391bf096c7e03f4e3776a3566a3f274916cb2b1d`

~~~~
| EQ-100 | Heavy hand weapon | harm High profile, engaged | R/C/C | 5 lb | $30–$100 | Game-reference estimate, 2026-11-25; Generic fictional heavy hand weapon | | 172 |
~~~~

**PS-282** · SHA-256 `90a397d7dd8c436f300204524a8b54a1bb1c4771453e01537f62ca315351a10a`

~~~~
| EQ-101 | Bow | harm High profile, near and far at −20 | C/C/C | 3 lb | $100–$300 | Game-reference estimate, 2026-11-25; Generic fictional bow | | 173 |
~~~~

**PS-283** · SHA-256 `9f5d13839838f21eb432e210d7948902386d461fe5ffd76a482496b8c9edf161`

~~~~
| EQ-102 | Crossbow | harm High profile, near and far at −20 | C/C/C | 7 lb | $150–$400 | Game-reference estimate, 2026-11-25; Generic fictional crossbow | | 174 |
~~~~

**PS-284** · SHA-256 `c98af426f4ef5495bc1ea046b12c045498acb19f3dc2dd7a693e819afced817a`

~~~~
| EQ-104 | Long gun (hunting) | harm Extreme profile, near and far | R/R/Ra | 8 lb | $400–$900 | Game-reference estimate, 2026-11-25; Fictional generic game category | | 176 |
~~~~

**PS-285** · SHA-256 `5d3df384b5b305493f628e72e639d851832291d9127cf77c92f1d483a763edc4`

~~~~
| EQ-118 | Hand cart or wheelbarrow | — | C/C/C | 35 lb | $60–$150 | Game-reference estimate, 2026-11-25; Empty wheelbarrow | | 196 |
~~~~
