# Competencies - Era Competency Records

Part of the Blackbox reference configuration (owner decision CF-031, resolving the catalogue part of IS-006). Original catalogue records relocated intact from the active rules: **Signal Lost and Dead Zone competency records**. They have no active authority and no active rule requires them to operate; a campaign supplies its own catalogue (see [Catalogue Interfaces](../../../../Rules%20and%20Mechanics/Catalogue%20Interfaces.md)). To apply the Blackbox configuration, restore each run below at its stub in the stated file.

Provenance: verbatim from Cindrix revision `fad5677200ff24149f48ae1496ef280e9b240912` (the revision immediately before this relocation); the records' own source is the Blackbox-Protocol-Tabletop baseline `83ab535bed0596561356a465d32ea745d43029d5` (EX-001, ratified CF-023). Nothing was reworded, rounded or re-balanced.

---

## Run 1: Rules and Mechanics/Competencies.md, original lines 583 to 782 (200 lines)

- SHA-256 of the original text (lines joined by LF): `0294589732a89fa8d3a0e0511205564d5eee2286025a7b2510e19f849fdf8a77`
- Table header in the original (kept in the active file):

~~~~~~
| ID | Competency | Governing skill | Complexity | Supporting prerequisites |
|---|---|---|---:|---|
| G-001 | Culinary fundamentals | Crafting (DEX) | 2 | none proposed |
| G-002 | Baking | Crafting (DEX) | 2 | G-001 Culinary fundamentals (I/I/II/III/IV by target level) |
| G-003 | Food safety | Science (INT) | 3 | none proposed |
| G-004 | Meal planning and nutrition | Resource Management (INT) | 2 | none proposed |
| G-005 | Food preservation | Crafting (DEX) | 2 | G-003 Food safety (I/I/II/III/IV by target level) |
| G-006 | Butchery and meat preparation | Crafting (DEX) | 3 | G-003 Food safety (I/I/II/III/IV by target level) |
| G-007 | Outdoor cooking | Crafting (DEX) | 2 | G-001 Culinary fundamentals (I/I/II/III/IV by target level) |
| G-008 | Bulk meal preparation | Crafting (DEX) | 2 | G-001 Culinary fundamentals; G-003 Food safety (I/I/II/III/IV by target level) |
| G-009 | Food inventory | Resource Management (INT) | 2 | none proposed |
| G-010 | Hospitality service | Persuasion (PRE) | 2 | none proposed |
| G-011 | Vegetable gardening | Agriculture (INT) | 2 | none proposed |
| G-012 | Field crop cultivation | Agriculture (INT) | 3 | G-013 Soil management (I/I/II/III/IV by target level) |
| G-013 | Soil management | Agriculture (INT) | 3 | none proposed |
| G-014 | Plant propagation | Agriculture (INT) | 2 | G-011 Vegetable gardening (I/I/II/III/IV by target level) |
| G-015 | Plant pest management | Agriculture (INT) | 3 | G-011 Vegetable gardening (I/I/II/III/IV by target level) |
| G-016 | Orchard management | Agriculture (INT) | 3 | G-013 Soil management (I/I/II/III/IV by target level) |
| G-017 | Greenhouse cultivation | Agriculture (INT) | 3 | G-011 Vegetable gardening (I/I/II/III/IV by target level) |
| G-018 | Poultry keeping | Animal Husbandry (INT) | 2 | none proposed |
| G-019 | Livestock care | Animal Husbandry (INT) | 2 | none proposed |
| G-020 | Beekeeping | Animal Husbandry (INT) | 3 | none proposed |
| G-021 | Sheltercraft | Survival (CON) | 2 | none proposed |
| G-022 | Firecraft | Survival (CON) | 2 | none proposed |
| G-023 | Wilderness camping | Survival (CON) | 2 | none proposed |
| G-024 | Foraging identification | Survival (CON) | 3 | none proposed |
| G-025 | Fishing | Survival (CON) | 3 | none proposed |
| G-026 | Wildlife tracking | Survival (CON) | 3 | none proposed |
| G-027 | Outdoor risk assessment | Search (PER) | 2 | none proposed |
| G-028 | Weather observation | Science (INT) | 2 | none proposed |
| G-029 | Cold weather living | Survival (CON) | 3 | G-023 Wilderness camping (I/I/II/III/IV by target level) |
| G-030 | Emergency evacuation planning | Resource Management (INT) | 3 | none proposed |
| G-031 | Map reading | Navigation (PER) | 2 | none proposed |
| G-032 | Compass navigation | Navigation (PER) | 2 | none proposed |
| G-033 | GPS navigation | Navigation (PER) | 2 | G-031 Map reading (I/I/II/III/IV by target level) |
| G-034 | Route planning | Navigation (PER) | 3 | G-031 Map reading (I/I/II/III/IV by target level) |
| G-035 | Land surveying fundamentals | Navigation (PER) | 3 | none proposed |
| G-036 | Road driving | Vehicle Operation (DEX) | 2 | none proposed |
| G-037 | Off-road driving | Vehicle Operation (DEX) | 3 | G-036 Road driving (I/I/II/III/IV by target level) |
| G-038 | Bicycle operation | Vehicle Operation (DEX) | 1 | none proposed |
| G-039 | Small boat handling | Vehicle Operation (DEX) | 3 | none proposed |
| G-040 | Travel logistics | Resource Management (INT) | 3 | none proposed |
| G-041 | Carpentry | Construction (INT) | 3 | none proposed |
| G-042 | Masonry | Construction (INT) | 3 | none proposed |
| G-043 | Plumbing fundamentals | Construction (INT) | 3 | none proposed |
| G-044 | Roofing | Construction (INT) | 3 | G-041 Carpentry (I/I/II/III/IV by target level) |
| G-045 | Painting and finishing | Construction (INT) | 3 | none proposed |
| G-046 | Insulation and weatherproofing | Construction (INT) | 2 | none proposed |
| G-047 | Building maintenance | Construction (INT) | 3 | none proposed |
| G-048 | Hand tool use | Crafting (DEX) | 1 | none proposed |
| G-049 | Power tool use | Crafting (DEX) | 2 | none proposed |
| G-050 | Site measurement | Construction (INT) | 2 | none proposed |
| G-051 | Metalworking fundamentals | Crafting (DEX) | 3 | none proposed |
| G-052 | Blacksmithing fundamentals | Crafting (DEX) | 4 | G-051 Metalworking fundamentals; G-060 Workshop safety (I/I/II/III/IV by target level) |
| G-053 | Welding fundamentals | Crafting (DEX) | 3 | G-060 Workshop safety; G-051 Metalworking fundamentals (I/I/II/III/IV by target level) |
| G-054 | Sheet metal fabrication | Crafting (DEX) | 3 | G-051 Metalworking fundamentals (I/I/II/III/IV by target level) |
| G-055 | Woodworking | Crafting (DEX) | 3 | G-048 Hand tool use (I/I/II/III/IV by target level) |
| G-056 | Sewing and textile repair | Crafting (DEX) | 2 | none proposed |
| G-057 | Leatherworking | Crafting (DEX) | 3 | none proposed |
| G-058 | Adhesives and fastening | Crafting (DEX) | 2 | none proposed |
| G-059 | Small appliance repair | Mechanics (INT) | 2 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| G-060 | Workshop safety | Crafting (DEX) | 2 | none proposed |
| G-061 | Automotive maintenance | Mechanics (INT) | 3 | none proposed |
| G-062 | Small engine maintenance | Mechanics (INT) | 3 | none proposed |
| G-063 | Diesel engine fundamentals | Mechanics (INT) | 4 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| G-064 | Mechanical troubleshooting | Mechanics (INT) | 4 | none proposed |
| G-065 | Hydraulics fundamentals | Mechanics (INT) | 3 | none proposed |
| G-066 | Pneumatics fundamentals | Mechanics (INT) | 3 | none proposed |
| G-067 | Lubrication and bearings | Mechanics (INT) | 3 | none proposed |
| G-068 | Bicycle maintenance | Mechanics (INT) | 2 | none proposed |
| G-069 | Equipment recovery | Mechanics (INT) | 2 | none proposed |
| G-070 | Spare parts management | Resource Management (INT) | 2 | none proposed |
| G-071 | Electrical fundamentals | Electronics (INT) | 2 | none proposed |
| G-072 | Battery systems | Electronics (INT) | 3 | none proposed |
| G-073 | Solar power fundamentals | Electronics (INT) | 3 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| G-074 | Generator operation | Mechanics (INT) | 3 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| G-075 | Electrical troubleshooting fundamentals | Electronics (INT) | 3 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| G-076 | Water collection | Survival (CON) | 3 | none proposed |
| G-077 | Water treatment fundamentals | Science (INT) | 2 | none proposed |
| G-078 | Pump maintenance | Mechanics (INT) | 3 | none proposed |
| G-079 | Household sanitation | Medicine (INT) | 3 | none proposed |
| G-080 | Energy conservation | Resource Management (INT) | 2 | none proposed |
| G-081 | Computer literacy | Computing (INT) | 1 | none proposed |
| G-082 | Operating system administration fundamentals | Computing (INT) | 3 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-083 | Spreadsheet analysis | Computing (INT) | 3 | none proposed |
| G-084 | Programming fundamentals | Computing (INT) | 4 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-085 | Database fundamentals | Computing (INT) | 3 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-086 | Network fundamentals | Computing (INT) | 3 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-087 | Digital privacy | Computing (INT) | 3 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-088 | Data backup and recovery | Computing (INT) | 2 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| G-089 | Digital document management | Computing (INT) | 2 | none proposed |
| G-090 | Open-source information research | Research (INT) | 3 | none proposed |
| G-091 | Radio fundamentals | Communications (INT) | 2 | none proposed |
| G-092 | Radio equipment maintenance | Electronics (INT) | 3 | G-091 Radio fundamentals (I/I/II/III/IV by target level) |
| G-093 | Message handling | Communications (INT) | 2 | none proposed |
| G-094 | Emergency communications | Communications (INT) | 3 | G-091 Radio fundamentals (I/I/II/III/IV by target level) |
| G-095 | Antenna fundamentals | Electronics (INT) | 3 | G-091 Radio fundamentals; G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| G-096 | Telephone and messaging systems | Communications (INT) | 2 | none proposed |
| G-097 | Public speaking | Persuasion (PRE) | 2 | none proposed |
| G-098 | Technical writing | Research (INT) | 2 | none proposed |
| G-099 | Translation fundamentals | Communications (INT) | 2 | language ratings; see Professional language competencies |
| G-100 | Sign language interpretation | Communications (INT) | 4 | language ratings; see Professional language competencies |
| G-101 | First aid | Medicine (INT) | 2 | none proposed |
| G-102 | CPR and AED awareness | Medicine (INT) | 2 | none proposed |
| G-103 | Human anatomy fundamentals | Medicine (INT) | 3 | none proposed |
| G-104 | Human physiology fundamentals | Medicine (INT) | 3 | G-103 Human anatomy fundamentals (I/I/II/III/IV by target level) |
| G-105 | Personal hygiene | Medicine (INT) | 1 | none proposed |
| G-106 | Infection prevention | Medicine (INT) | 2 | none proposed |
| G-107 | Caregiving | Medicine (INT) | 2 | none proposed |
| G-108 | Health observation | Medicine (INT) | 2 | none proposed |
| G-109 | Mental health literacy | Medicine (INT) | 2 | none proposed |
| G-110 | Physical conditioning | Athletics (STR) | 2 | none proposed |
| G-111 | Scientific method | Science (INT) | 3 | none proposed |
| G-112 | Chemistry fundamentals | Science (INT) | 3 | none proposed |
| G-113 | Physics fundamentals | Science (INT) | 3 | none proposed |
| G-114 | Biology fundamentals | Science (INT) | 3 | none proposed |
| G-115 | Environmental observation | Science (INT) | 3 | none proposed |
| G-116 | Mathematics | Science (INT) | 3 | none proposed |
| G-117 | Statistics fundamentals | Science (INT) | 3 | G-116 Mathematics (I/I/II/III/IV by target level) |
| G-118 | Laboratory safety fundamentals | Science (INT) | 3 | none proposed |
| G-119 | Research methodology | Research (INT) | 3 | none proposed |
| G-120 | Technical drawing | Science (INT) | 3 | none proposed |
| G-121 | Active listening | Persuasion (PRE) | 2 | none proposed |
| G-122 | General interviewing | Persuasion (PRE) | 2 | none proposed |
| G-123 | Negotiation | Persuasion (PRE) | 3 | none proposed |
| G-124 | Conflict resolution | Persuasion (PRE) | 3 | none proposed |
| G-125 | Public relations | Persuasion (PRE) | 2 | none proposed |
| G-126 | Cross-cultural communication | Persuasion (PRE) | 2 | none proposed |
| G-127 | Behavioral observation | Search (PER) | 2 | none proposed |
| G-128 | Group facilitation | Persuasion (PRE) | 3 | none proposed |
| G-129 | Teaching fundamentals | Persuasion (PRE) | 3 | none proposed |
| G-130 | Mentoring | Persuasion (PRE) | 3 | none proposed |
| G-131 | Bookkeeping | Resource Management (INT) | 2 | none proposed |
| G-132 | Personal finance | Resource Management (INT) | 2 | none proposed |
| G-133 | Budget planning | Resource Management (INT) | 2 | none proposed |
| G-134 | Retail operations | Resource Management (INT) | 2 | none proposed |
| G-135 | Sales | Persuasion (PRE) | 3 | none proposed |
| G-136 | Purchasing | Resource Management (INT) | 3 | none proposed |
| G-137 | Inventory management | Resource Management (INT) | 3 | none proposed |
| G-138 | Entrepreneurship | Resource Management (INT) | 3 | none proposed |
| G-139 | Market research | Research (INT) | 3 | none proposed |
| G-140 | Contract literacy | Resource Management (INT) | 3 | none proposed |
| G-141 | Team leadership | Leadership (PRE) | 3 | none proposed |
| G-142 | Project management | Resource Management (INT) | 3 | none proposed |
| G-143 | Personnel scheduling | Resource Management (INT) | 3 | none proposed |
| G-144 | Meeting administration | Resource Management (INT) | 2 | none proposed |
| G-145 | Records management | Research (INT) | 2 | none proposed |
| G-146 | Civic literacy | Research (INT) | 3 | none proposed |
| G-147 | Public policy literacy | Research (INT) | 3 | none proposed |
| G-148 | Legal research fundamentals | Research (INT) | 3 | none proposed |
| G-149 | Community organizing | Leadership (PRE) | 3 | none proposed |
| G-150 | Volunteer coordination | Leadership (PRE) | 2 | none proposed |
| G-151 | Photography | Crafting (DEX) | 3 | none proposed |
| G-152 | Video production | Crafting (DEX) | 3 | none proposed |
| G-153 | Audio recording | Crafting (DEX) | 3 | none proposed |
| G-154 | Graphic design | Crafting (DEX) | 3 | none proposed |
| G-155 | Creative writing | Research (INT) | 3 | none proposed |
| G-156 | Journalism fundamentals | Research (INT) | 3 | none proposed |
| G-157 | Music performance | Crafting (DEX) | 3 | none proposed |
| G-158 | Visual arts | Crafting (DEX) | 3 | none proposed |
| G-159 | Media literacy | Research (INT) | 2 | none proposed |
| G-160 | Event production | Resource Management (INT) | 3 | none proposed |
| G-161 | Observation and note taking | Search (PER) | 2 | none proposed |
| G-162 | Evidence preservation fundamentals | Forensics (INT) | 3 | none proposed |
| G-163 | Document examination fundamentals | Forensics (INT) | 3 | G-161 Observation and note taking (I/I/II/III/IV by target level) |
| G-164 | Missing-person search coordination fundamentals | Search (PER) | 3 | G-161 Observation and note taking (I/I/II/III/IV by target level) |
| G-165 | Personal safety planning | Search (PER) | 2 | none proposed |
| G-166 | Fire safety | Search (PER) | 2 | none proposed |
| G-167 | Workplace safety | Search (PER) | 2 | none proposed |
| G-168 | Hazard recognition | Search (PER) | 2 | none proposed |
| G-169 | Incident documentation | Research (INT) | 2 | none proposed |
| G-170 | Emergency preparedness | Resource Management (INT) | 2 | none proposed |
| G-171 | Swimming | Athletics (STR) | 2 | none proposed |
| G-172 | Running technique | Athletics (STR) | 2 | none proposed |
| G-173 | Climbing fundamentals | Athletics (STR) | 3 | none proposed |
| G-174 | Strength training | Athletics (STR) | 2 | none proposed |
| G-175 | Martial arts fundamentals | Close Combat (DEX) | 2 | none proposed |
| G-176 | Recreational archery | Archery (DEX) | 2 | none proposed |
| G-177 | Sport shooting safety | Firearms (DEX) | 2 | none proposed |
| G-178 | Equestrian fundamentals | Animal Husbandry (INT) | 3 | none proposed |
| G-179 | Team sports coaching | Persuasion (PRE) | 3 | none proposed |
| G-180 | Physical rehabilitation awareness | Medicine (INT) | 2 | G-103 Human anatomy fundamentals (I/I/II/III/IV by target level) |
| G-181 | Supply planning | Resource Management (INT) | 3 | none proposed |
| G-182 | Warehouse operations | Resource Management (INT) | 3 | none proposed |
| G-183 | Cargo handling | Resource Management (INT) | 2 | none proposed |
| G-184 | Resource rationing | Resource Management (INT) | 3 | none proposed |
| G-185 | Emergency shelter management | Resource Management (INT) | 3 | none proposed |
| G-186 | Disaster damage observation | Search (PER) | 3 | none proposed |
| G-187 | Mutual aid coordination | Resource Management (INT) | 3 | none proposed |
| G-188 | Emergency food distribution | Resource Management (INT) | 3 | none proposed |
| G-189 | Continuity planning fundamentals | Resource Management (INT) | 3 | none proposed |
| G-190 | Salvage assessment | Search (PER) | 3 | none proposed |
| G-191 | Household maintenance | Crafting (DEX) | 2 | none proposed |
| G-192 | Cleaning and disinfection | Medicine (INT) | 1 | none proposed |
| G-193 | Waste sorting and disposal | Crafting (DEX) | 1 | none proposed |
| G-194 | Childcare | Medicine (INT) | 2 | none proposed |
| G-195 | Elder support | Medicine (INT) | 2 | none proposed |
| G-196 | Animal first aid awareness | Animal Husbandry (INT) | 2 | none proposed |
| G-197 | Consumer product repair | Crafting (DEX) | 3 | none proposed |
| G-198 | Household emergency planning | Resource Management (INT) | 2 | none proposed |
| G-199 | Community gardening | Agriculture (INT) | 3 | none proposed |
| G-200 | Library and archive organization | Research (INT) | 3 | none proposed |
| P-001 | Patrol procedures | Leadership (PRE) | 3 | G-161 Observation and note taking; G-124 Conflict resolution (I/I/II/III/IV by target level) |
| P-002 | Police report standards | Research (INT) | 2 | none proposed |
| P-003 | Departmental communications | Communications (INT) | 2 | none proposed |
| P-004 | Police evidence handling | Forensics (INT) | 3 | G-162 Evidence preservation fundamentals (I/I/II/III/IV by target level) |
| P-005 | Custody procedures | Leadership (PRE) | 4 | none proposed |
| P-006 | Traffic enforcement | Leadership (PRE) | 4 | none proposed |
| P-007 | Police crisis intervention | Persuasion (PRE) | 4 | none proposed |
| P-008 | Police field supervision | Leadership (PRE) | 5 | none proposed |
| P-009 | Police administration | Leadership (PRE) | 5 | none proposed |
| P-010 | Police professional standards | Research (INT) | 4 | none proposed |
| P-011 | Criminal investigation | Forensics (INT) | 4 | P-004 Police evidence handling; P-012 Investigative interviewing (I/I/II/III/IV by target level) |
| P-012 | Investigative interviewing | Persuasion (PRE) | 4 | G-122 General interviewing (I/I/II/III/IV by target level) |
| P-013 | Crime scene examination | Forensics (INT) | 4 | P-004 Police evidence handling (I/I/II/III/IV by target level) |
| P-014 | Homicide case management | Forensics (INT) | 5 | P-011 Criminal investigation; P-013 Crime scene examination (I/I/II/III/IV by target level) |
| P-015 | Cold case review | Forensics (INT) | 5 | P-011 Criminal investigation (I/I/II/III/IV by target level) |
| P-016 | Financial crime investigation | Forensics (INT) | 5 | P-011 Criminal investigation; G-131 Bookkeeping (I/I/II/III/IV by target level) |
| P-017 | Missing-person investigation | Forensics (INT) | 4 | P-011 Criminal investigation; G-164 Missing-person search coordination fundamentals (I/I/II/III/IV by target level) |
| P-018 | Digital evidence examination | Computing (INT) | 5 | G-081 Computer literacy; G-162 Evidence preservation fundamentals (I/I/II/III/IV by target level) |
| P-019 | Forensic laboratory practice | Science (INT) | 5 | G-118 Laboratory safety fundamentals; G-112 Chemistry fundamentals (I/I/II/III/IV by target level) |
| P-020 | Case prosecution liaison | Research (INT) | 4 | P-011 Criminal investigation (I/I/II/III/IV by target level) |
| P-021 | Military service procedures | Leadership (PRE) | 3 | none proposed |
| P-022 | Military personnel administration | Resource Management (INT) | 4 | none proposed |
| P-023 | Military communications procedures | Communications (INT) | 4 | none proposed |
| P-024 | Military field logistics | Resource Management (INT) | 4 | none proposed |
| P-025 | Military training management | Leadership (PRE) | 5 | none proposed |
| P-026 | Military operational planning | Leadership (PRE) | 5 | none proposed |
| P-027 | Military command and staff work | Leadership (PRE) | 6 | P-026 Military operational planning; G-141 Team leadership (I/I/II/III/IV by target level) |
| P-028 | Military intelligence assessment | Research (INT) | 5 | none proposed |
| P-029 | Military medical support coordination | Resource Management (INT) | 5 | none proposed |
| P-030 | Military civil affairs | Leadership (PRE) | 5 | none proposed |
| P-031 | Joint staff coordination | Leadership (PRE) | 6 | P-027 Military command and staff work (I/I/II/III/IV by target level) |
| P-032 | Defense policy planning | Leadership (PRE) | 6 | P-027 Military command and staff work (I/I/II/III/IV by target level) |
| P-033 | Strategic resource allocation | Resource Management (INT) | 6 | none proposed |
| P-034 | Military readiness assessment | Leadership (PRE) | 6 | P-027 Military command and staff work (I/I/II/III/IV by target level) |
| P-035 | Installation management | Resource Management (INT) | 5 | none proposed |
| P-036 | Military transportation coordination | Resource Management (INT) | 5 | none proposed |
| P-037 | Defense acquisition | Resource Management (INT) | 5 | none proposed |
| P-038 | Coalition coordination | Leadership (PRE) | 5 | none proposed |
| P-039 | Military legal compliance | Research (INT) | 6 | none proposed |
| P-040 | Strategic crisis management | Leadership (PRE) | 6 | none proposed |
| P-041 | Intelligence analysis | Research (INT) | 5 | G-119 Research methodology (I/I/II/III/IV by target level) |
| P-042 | Intelligence collection management | Research (INT) | 5 | none proposed |
| P-043 | Intelligence reporting standards | Research (INT) | 4 | none proposed |
| P-044 | Counterintelligence assessment | Research (INT) | 6 | P-041 Intelligence analysis (I/I/II/III/IV by target level) |
| P-045 | Information security governance | Computing (INT) | 5 | none proposed |
| P-046 | Security clearance administration | Research (INT) | 4 | none proposed |
| P-047 | Protective service management | Leadership (PRE) | 5 | none proposed |
| P-048 | Security risk assessment | Research (INT) | 5 | none proposed |
| P-049 | Security incident management | Leadership (PRE) | 5 | none proposed |
| P-050 | Contract security administration | Resource Management (INT) | 5 | none proposed |
| P-051 | Clinical patient assessment | Medicine (INT) | 6 | G-103 Human anatomy fundamentals; G-104 Human physiology fundamentals (I/I/II/III/IV by target level) |
| P-052 | Clinical diagnostics | Medicine (INT) | 6 | P-051 Clinical patient assessment (I/I/II/III/IV by target level) |
| P-053 | Clinical pharmacology | Medicine (INT) | 7 | G-112 Chemistry fundamentals; G-104 Human physiology fundamentals (I/I/II/III/IV by target level) |
| P-054 | Internal medicine | Medicine (INT) | 7 | P-052 Clinical diagnostics; P-053 Clinical pharmacology (I/I/II/III/IV by target level) |
| P-055 | General surgery | Medicine (INT) | 7 | P-052 Clinical diagnostics; P-053 Clinical pharmacology (I/I/II/III/IV by target level) |
| P-056 | Anesthesia practice | Medicine (INT) | 7 | P-053 Clinical pharmacology; P-051 Clinical patient assessment (I/I/II/III/IV by target level) |
| P-057 | Emergency medicine | Medicine (INT) | 7 | P-052 Clinical diagnostics (I/I/II/III/IV by target level) |
| P-058 | Pediatric medicine | Medicine (INT) | 7 | P-052 Clinical diagnostics; P-053 Clinical pharmacology (I/I/II/III/IV by target level) |
| P-059 | Obstetric care | Medicine (INT) | 6 | P-051 Clinical patient assessment (I/I/II/III/IV by target level) |
| P-060 | Clinical documentation | Medicine (INT) | 3 | none proposed |
| P-061 | Nursing practice | Medicine (INT) | 6 | G-103 Human anatomy fundamentals; G-106 Infection prevention (I/I/II/III/IV by target level) |
| P-062 | Paramedic practice | Medicine (INT) | 6 | G-101 First aid; G-102 CPR and AED awareness (I/I/II/III/IV by target level) |
| P-063 | Dental practice | Medicine (INT) | 7 | G-103 Human anatomy fundamentals; G-106 Infection prevention (I/I/II/III/IV by target level) |
| P-064 | Veterinary medicine | Medicine (INT) | 7 | G-019 Livestock care; G-114 Biology fundamentals (I/I/II/III/IV by target level) |
| P-065 | Medical laboratory diagnostics | Science (INT) | 6 | G-118 Laboratory safety fundamentals; G-112 Chemistry fundamentals (I/I/II/III/IV by target level) |
| P-066 | Diagnostic imaging | Medicine (INT) | 6 | none proposed |
| P-067 | Physical therapy | Medicine (INT) | 6 | none proposed |
| P-068 | Clinical mental health practice | Medicine (INT) | 6 | G-109 Mental health literacy; G-122 General interviewing (I/I/II/III/IV by target level) |
| P-069 | Public health practice | Medicine (INT) | 7 | none proposed |
| P-070 | Pharmacy practice | Medicine (INT) | 7 | P-053 Clinical pharmacology (I/I/II/III/IV by target level) |
| P-071 | Fire service operations | Leadership (PRE) | 4 | none proposed |
| P-072 | Fire incident command | Leadership (PRE) | 5 | P-071 Fire service operations (I/I/II/III/IV by target level) |
| P-073 | Technical rescue coordination | Leadership (PRE) | 5 | none proposed |
| P-074 | Hazardous materials response management | Science (INT) | 5 | none proposed |
| P-075 | Emergency dispatch | Communications (INT) | 4 | G-093 Message handling (I/I/II/III/IV by target level) |
| P-076 | Disaster incident management | Leadership (PRE) | 5 | none proposed |
| P-077 | Emergency operations center management | Leadership (PRE) | 5 | P-076 Disaster incident management (I/I/II/III/IV by target level) |
| P-078 | Mass casualty coordination | Leadership (PRE) | 5 | P-076 Disaster incident management; G-101 First aid (I/I/II/III/IV by target level) |
| P-079 | Emergency shelter administration | Leadership (PRE) | 5 | none proposed |
| P-080 | Search and rescue management | Leadership (PRE) | 5 | none proposed |
| P-081 | Civil engineering practice | Construction (INT) | 6 | G-113 Physics fundamentals; G-116 Mathematics (I/I/II/III/IV by target level) |
| P-082 | Structural engineering practice | Construction (INT) | 6 | P-081 Civil engineering practice (I/I/II/III/IV by target level) |
| P-083 | Mechanical engineering practice | Construction (INT) | 7 | G-113 Physics fundamentals; G-116 Mathematics (I/I/II/III/IV by target level) |
| P-084 | Electrical engineering practice | Electronics (INT) | 7 | G-071 Electrical fundamentals; G-116 Mathematics (I/I/II/III/IV by target level) |
| P-085 | Chemical engineering practice | Science (INT) | 7 | G-112 Chemistry fundamentals; G-116 Mathematics (I/I/II/III/IV by target level) |
| P-086 | Environmental engineering practice | Construction (INT) | 7 | G-115 Environmental observation; G-116 Mathematics (I/I/II/III/IV by target level) |
| P-087 | Water utility operations | Construction (INT) | 6 | none proposed |
| P-088 | Power utility operations | Construction (INT) | 6 | none proposed |
| P-089 | Telecommunications infrastructure engineering | Communications (INT) | 6 | none proposed |
| P-090 | Engineering inspection | Construction (INT) | 6 | none proposed |
| P-091 | Industrial electrical installation | Electronics (INT) | 5 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| P-092 | Commercial plumbing installation | Mechanics (INT) | 5 | G-043 Plumbing fundamentals (I/I/II/III/IV by target level) |
| P-093 | HVAC service | Mechanics (INT) | 5 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| P-094 | Industrial machining | Mechanics (INT) | 5 | G-050 Site measurement; G-051 Metalworking fundamentals (I/I/II/III/IV by target level) |
| P-095 | Certified structural welding | Mechanics (INT) | 5 | G-053 Welding fundamentals (I/I/II/III/IV by target level) |
| P-096 | Industrial maintenance | Mechanics (INT) | 5 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| P-097 | Heavy equipment operation | Mechanics (INT) | 5 | none proposed |
| P-098 | Industrial process control | Mechanics (INT) | 5 | none proposed |
| P-099 | Industrial quality assurance | Mechanics (INT) | 5 | none proposed |
| P-100 | Occupational safety management | Mechanics (INT) | 5 | none proposed |
| P-101 | Enterprise systems administration | Computing (INT) | 5 | G-082 Operating system administration fundamentals (I/I/II/III/IV by target level) |
| P-102 | Enterprise network engineering | Computing (INT) | 5 | G-086 Network fundamentals (I/I/II/III/IV by target level) |
| P-103 | Software engineering practice | Computing (INT) | 5 | G-084 Programming fundamentals (I/I/II/III/IV by target level) |
| P-104 | Database administration | Computing (INT) | 6 | G-085 Database fundamentals (I/I/II/III/IV by target level) |
| P-105 | Cybersecurity operations | Computing (INT) | 6 | G-086 Network fundamentals (I/I/II/III/IV by target level) |
| P-106 | Digital incident response | Computing (INT) | 6 | P-105 Cybersecurity operations (I/I/II/III/IV by target level) |
| P-107 | Cloud infrastructure administration | Computing (INT) | 6 | P-101 Enterprise systems administration (I/I/II/III/IV by target level) |
| P-108 | Enterprise data governance | Computing (INT) | 5 | none proposed |
| P-109 | Industrial network administration | Computing (INT) | 5 | G-086 Network fundamentals (I/I/II/III/IV by target level) |
| P-110 | IT service management | Computing (INT) | 5 | none proposed |
| P-111 | Commercial road transport | Vehicle Operation (DEX) | 5 | none proposed |
| P-112 | Rail operations | Vehicle Operation (DEX) | 5 | none proposed |
| P-113 | Commercial maritime operations | Vehicle Operation (DEX) | 6 | none proposed |
| P-114 | Aircraft piloting | Vehicle Operation (DEX) | 7 | none proposed |
| P-115 | Aircraft maintenance | Mechanics (INT) | 7 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| P-116 | Air traffic services | Communications (INT) | 6 | none proposed |
| P-117 | Transport dispatch management | Resource Management (INT) | 5 | none proposed |
| P-118 | Fleet management | Resource Management (INT) | 5 | none proposed |
| P-119 | Aviation safety management | Vehicle Operation (DEX) | 6 | none proposed |
| P-120 | Transport infrastructure operations | Vehicle Operation (DEX) | 5 | none proposed |
| P-121 | Public administration | Leadership (PRE) | 5 | none proposed |
| P-122 | Legislative procedure | Research (INT) | 5 | none proposed |
| P-123 | Regulatory administration | Research (INT) | 5 | none proposed |
| P-124 | Diplomatic practice | Persuasion (PRE) | 6 | none proposed |
| P-125 | Public finance administration | Resource Management (INT) | 6 | none proposed |
| P-126 | Legal practice | Research (INT) | 6 | none proposed |
| P-127 | Judicial procedure | Research (INT) | 6 | none proposed |
| P-128 | Corrections administration | Leadership (PRE) | 6 | none proposed |
| P-129 | Public procurement | Resource Management (INT) | 5 | none proposed |
| P-130 | Government continuity management | Leadership (PRE) | 6 | none proposed |
| P-131 | Professional laboratory research | Science (INT) | 6 | none proposed |
| P-132 | Clinical research administration | Science (INT) | 6 | none proposed |
| P-133 | Environmental field research | Science (INT) | 6 | none proposed |
| P-134 | Geological surveying practice | Science (INT) | 6 | none proposed |
| P-135 | Agricultural science practice | Science (INT) | 6 | none proposed |
| P-136 | Scientific instrumentation | Science (INT) | 6 | none proposed |
| P-137 | Research ethics administration | Research (INT) | 4 | none proposed |
| P-138 | Professional classroom instruction | Persuasion (PRE) | 5 | none proposed |
| P-139 | Educational administration | Leadership (PRE) | 5 | none proposed |
| P-140 | Academic program management | Leadership (PRE) | 5 | none proposed |
| P-141 | Professional accounting | Resource Management (INT) | 6 | G-131 Bookkeeping (I/I/II/III/IV by target level) |
| P-142 | Financial auditing | Resource Management (INT) | 6 | P-141 Professional accounting (I/I/II/III/IV by target level) |
| P-143 | Banking operations | Resource Management (INT) | 5 | none proposed |
| P-144 | Insurance assessment | Resource Management (INT) | 5 | none proposed |
| P-145 | Commercial supply chain management | Resource Management (INT) | 5 | none proposed |
| P-146 | Human resources administration | Resource Management (INT) | 5 | G-143 Personnel scheduling (I/I/II/III/IV by target level) |
| P-147 | Commercial facility management | Resource Management (INT) | 5 | none proposed |
| P-148 | Corporate governance | Resource Management (INT) | 6 | none proposed |
| P-149 | Institutional food service management | Resource Management (INT) | 5 | none proposed |
| P-150 | Commercial agricultural management | Resource Management (INT) | 5 | none proposed |
~~~~~~

Original text (verbatim):

~~~~~~
| SL-G-001 | Emergency water storage | Resource Management (INT) | 2 | none proposed |
| SL-G-002 | Emergency signaling | Communications (INT) | 2 | none proposed |
| SL-G-003 | Ropework and knotcraft | Crafting (DEX) | 2 | none proposed |
| SL-G-004 | Wilderness first aid | Medicine (INT) | 3 | G-101 First aid (I/I/II/III/IV by target level) |
| SL-G-005 | Heat and desert survival | Survival (CON) | 3 | G-023 Wilderness camping (I/I/II/III/IV by target level) |
| SL-G-006 | Field sanitation | Medicine (INT) | 3 | none proposed |
| SL-G-007 | Emergency equipment maintenance | Mechanics (INT) | 3 | none proposed |
| SL-G-008 | Hunting | Survival (CON) | 3 | none proposed |
| SL-G-009 | Trapping | Survival (CON) | 3 | none proposed |
| SL-G-010 | Emergency lighting management | Resource Management (INT) | 2 | none proposed |
| SL-G-011 | Temporary power distribution | Electronics (INT) | 3 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| SL-G-012 | Portable refrigeration management | Mechanics (INT) | 3 | G-003 Food safety (I/I/II/III/IV by target level) |
| SL-G-013 | Household fuel conservation | Resource Management (INT) | 3 | none proposed |
| SL-G-014 | Emergency heating safety | Electronics (INT) | 3 | none proposed |
| SL-G-015 | Temporary shelter repair | Construction (INT) | 3 | none proposed |
| SL-G-016 | Emergency transport coordination | Resource Management (INT) | 3 | none proposed |
| SL-G-017 | Vehicle fuel management | Resource Management (INT) | 3 | none proposed |
| SL-G-018 | Supply substitution planning | Resource Management (INT) | 3 | none proposed |
| SL-G-019 | Household ration planning | Resource Management (INT) | 3 | none proposed |
| SL-G-020 | Community needs assessment | Resource Management (INT) | 3 | none proposed |
| SL-G-021 | Displaced household support | Resource Management (INT) | 3 | none proposed |
| SL-G-022 | Family reunification support | Research (INT) | 3 | none proposed |
| SL-G-023 | Emergency animal sheltering | Animal Husbandry (INT) | 3 | none proposed |
| SL-G-024 | Temporary sanitation facilities | Medicine (INT) | 3 | none proposed |
| SL-G-025 | Emergency laundry management | Crafting (DEX) | 2 | none proposed |
| SL-G-026 | Offline information access | Research (INT) | 2 | G-081 Computer literacy (I/I/II/III/IV by target level) |
| SL-G-027 | Paper-based record continuity | Research (INT) | 3 | none proposed |
| SL-G-028 | Community rumor verification | Research (INT) | 3 | none proposed |
| SL-G-029 | Emergency volunteer reception | Resource Management (INT) | 3 | none proposed |
| SL-G-030 | Donation sorting and distribution | Resource Management (INT) | 3 | none proposed |
| SL-G-031 | Temporary market organization | Resource Management (INT) | 3 | none proposed |
| SL-G-032 | Emergency cash management | Resource Management (INT) | 2 | none proposed |
| SL-G-033 | Neighborhood welfare checks | Search (PER) | 3 | none proposed |
| SL-G-034 | Emergency accessibility planning | Leadership (PRE) | 3 | none proposed |
| SL-G-035 | Household continuity planning | Resource Management (INT) | 3 | none proposed |
| SL-P-001 | Hospital continuity operations | Leadership (PRE) | 5 | G-189 Continuity planning fundamentals; G-142 Project management (I/I/II/III/IV by target level) |
| SL-P-002 | Emergency utility restoration coordination | Leadership (PRE) | 5 | G-142 Project management; G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| SL-P-003 | Emergency telecommunications restoration | Communications (INT) | 5 | P-089 Telecommunications infrastructure engineering (I/I/II/III/IV by target level) |
| SL-P-004 | Disaster logistics administration | Resource Management (INT) | 5 | G-181 Supply planning; P-076 Disaster incident management (I/I/II/III/IV by target level) |
| SL-P-005 | Emergency procurement administration | Resource Management (INT) | 5 | none proposed |
| SL-P-006 | Public health emergency coordination | Leadership (PRE) | 5 | P-069 Public health practice (I/I/II/III/IV by target level) |
| SL-P-007 | Temporary clinical facility administration | Leadership (PRE) | 5 | G-106 Infection prevention; G-142 Project management (I/I/II/III/IV by target level) |
| SL-P-008 | Emergency school continuity | Leadership (PRE) | 5 | P-139 Educational administration (I/I/II/III/IV by target level) |
| SL-P-009 | Emergency financial service continuity | Resource Management (INT) | 5 | P-143 Banking operations (I/I/II/III/IV by target level) |
| SL-P-010 | Critical infrastructure continuity management | Leadership (PRE) | 5 | G-189 Continuity planning fundamentals; P-076 Disaster incident management (I/I/II/III/IV by target level) |
| SL-P-011 | Displaced population services administration | Leadership (PRE) | 5 | P-121 Public administration (I/I/II/III/IV by target level) |
| SL-P-012 | Emergency veterinary service coordination | Leadership (PRE) | 5 | G-019 Livestock care; G-142 Project management (I/I/II/III/IV by target level) |
| SL-P-013 | Emergency transport service restoration | Resource Management (INT) | 5 | P-120 Transport infrastructure operations (I/I/II/III/IV by target level) |
| SL-P-014 | Interagency crisis coordination | Leadership (PRE) | 5 | P-076 Disaster incident management (I/I/II/III/IV by target level) |
| SL-P-015 | Emergency public information administration | Communications (INT) | 5 | G-125 Public relations; P-121 Public administration (I/I/II/III/IV by target level) |
| DZ-G-001 | Seed saving and seed banking | Agriculture (INT) | 3 | G-014 Plant propagation (I/I/II/III/IV by target level) |
| DZ-G-002 | Crop rotation and intercropping | Agriculture (INT) | 3 | G-013 Soil management (I/I/II/III/IV by target level) |
| DZ-G-003 | Animal-powered cultivation | Agriculture (INT) | 3 | G-012 Field crop cultivation (I/I/II/III/IV by target level) |
| DZ-G-004 | Dryland agriculture | Agriculture (INT) | 3 | none proposed |
| DZ-G-005 | Small-scale grain milling | Crafting (DEX) | 4 | G-060 Workshop safety (I/I/II/III/IV by target level) |
| DZ-G-006 | Root cellar management | Resource Management (INT) | 3 | none proposed |
| DZ-G-007 | Traditional fermentation | Crafting (DEX) | 3 | G-005 Food preservation (I/I/II/III/IV by target level) |
| DZ-G-008 | Community food reserve management | Resource Management (INT) | 4 | none proposed |
| DZ-G-009 | Livestock breeding management | Animal Husbandry (INT) | 4 | G-019 Livestock care (I/I/II/III/IV by target level) |
| DZ-G-010 | Pasture and forage management | Animal Husbandry (INT) | 4 | none proposed |
| DZ-G-011 | Animal traction | Animal Husbandry (INT) | 3 | G-019 Livestock care (I/I/II/III/IV by target level) |
| DZ-G-012 | Traditional dairying | Crafting (DEX) | 3 | none proposed |
| DZ-G-013 | Small-scale hatchery management | Animal Husbandry (INT) | 4 | none proposed |
| DZ-G-014 | Animal feed production | Animal Husbandry (INT) | 3 | none proposed |
| DZ-G-015 | Herd health observation | Animal Husbandry (INT) | 3 | none proposed |
| DZ-G-016 | Working animal harness maintenance | Crafting (DEX) | 3 | none proposed |
| DZ-G-017 | Gravity-fed water systems | Construction (INT) | 4 | none proposed |
| DZ-G-018 | Rainwater harvesting systems | Construction (INT) | 4 | none proposed |
| DZ-G-019 | Manual well maintenance | Construction (INT) | 3 | G-078 Pump maintenance (I/I/II/III/IV by target level) |
| DZ-G-020 | Small-scale irrigation systems | Construction (INT) | 4 | G-043 Plumbing fundamentals (I/I/II/III/IV by target level) |
| DZ-G-021 | Community wastewater management | Construction (INT) | 4 | none proposed; baseline community sanitation practice is assessed directly, with documented equivalent training accepted |
| DZ-G-022 | Composting sanitation | Construction (INT) | 4 | none proposed |
| DZ-G-023 | Watershed stewardship | Science (INT) | 3 | none proposed |
| DZ-G-024 | Community water allocation | Resource Management (INT) | 4 | none proposed |
| DZ-G-025 | Charcoal production | Crafting (DEX) | 3 | none proposed |
| DZ-G-026 | Traditional lime production | Crafting (DEX) | 4 | none proposed |
| DZ-G-027 | Ceramics and pottery | Crafting (DEX) | 3 | none proposed |
| DZ-G-028 | Brick and tile making | Crafting (DEX) | 4 | none proposed |
| DZ-G-029 | Hand tool manufacturing | Crafting (DEX) | 4 | G-052 Blacksmithing fundamentals (I/I/II/III/IV by target level) |
| DZ-G-030 | Traditional rope making | Crafting (DEX) | 2 | none proposed |
| DZ-G-031 | Basketry | Crafting (DEX) | 2 | none proposed |
| DZ-G-032 | Glassworking fundamentals | Crafting (DEX) | 4 | none proposed |
| DZ-G-033 | Fiber cultivation and processing | Agriculture (INT) | 3 | none proposed |
| DZ-G-034 | Hand spinning | Crafting (DEX) | 2 | none proposed |
| DZ-G-035 | Hand weaving | Crafting (DEX) | 3 | none proposed |
| DZ-G-036 | Natural dyeing | Crafting (DEX) | 3 | none proposed |
| DZ-G-037 | Traditional tanning | Crafting (DEX) | 4 | none proposed |
| DZ-G-038 | Clothing manufacture | Crafting (DEX) | 3 | G-056 Sewing and textile repair (I/I/II/III/IV by target level) |
| DZ-G-039 | Paper making | Crafting (DEX) | 4 | none proposed |
| DZ-G-040 | Material reclamation | Crafting (DEX) | 3 | none proposed |
| DZ-G-041 | Waterwheel systems | Mechanics (INT) | 4 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| DZ-G-042 | Wind-powered mechanical systems | Mechanics (INT) | 4 | none proposed |
| DZ-G-043 | Pedal-powered machinery | Mechanics (INT) | 4 | none proposed |
| DZ-G-044 | Mechanical power transmission | Mechanics (INT) | 4 | none proposed |
| DZ-G-045 | Wood fuel management | Resource Management (INT) | 3 | none proposed |
| DZ-G-046 | Passive solar building design | Construction (INT) | 3 | none proposed |
| DZ-G-047 | Low-power electrical distribution | Electronics (INT) | 4 | G-071 Electrical fundamentals (I/I/II/III/IV by target level) |
| DZ-G-048 | Mechanical workshop organization | Resource Management (INT) | 4 | none proposed |
| DZ-G-049 | Timber framing | Construction (INT) | 4 | G-041 Carpentry (I/I/II/III/IV by target level) |
| DZ-G-050 | Earthen construction | Construction (INT) | 4 | none proposed |
| DZ-G-051 | Dry stone construction | Construction (INT) | 4 | none proposed |
| DZ-G-052 | Traditional joinery | Construction (INT) | 4 | G-055 Woodworking (I/I/II/III/IV by target level) |
| DZ-G-053 | Community road maintenance | Construction (INT) | 4 | none proposed |
| DZ-G-054 | Small bridge maintenance | Construction (INT) | 4 | G-047 Building maintenance (I/I/II/III/IV by target level) |
| DZ-G-055 | Settlement site planning | Construction (INT) | 4 | none proposed |
| DZ-G-056 | Communal building maintenance | Construction (INT) | 4 | none proposed |
| DZ-G-057 | Austere caregiving | Medicine (INT) | 3 | G-107 Caregiving (I/I/II/III/IV by target level) |
| DZ-G-058 | Community hygiene programs | Medicine (INT) | 4 | none proposed |
| DZ-G-059 | Medical supply stewardship | Resource Management (INT) | 3 | none proposed |
| DZ-G-060 | Patient transport organization | Resource Management (INT) | 3 | none proposed |
| DZ-G-061 | Community nutrition monitoring | Medicine (INT) | 3 | none proposed |
| DZ-G-062 | Home nursing support | Medicine (INT) | 3 | G-107 Caregiving (I/I/II/III/IV by target level) |
| DZ-G-063 | Community disability support | Medicine (INT) | 3 | none proposed |
| DZ-G-064 | Bereavement and community support | Persuasion (PRE) | 3 | none proposed |
| DZ-G-065 | Barter market organization | Resource Management (INT) | 3 | none proposed |
| DZ-G-066 | Local exchange accounting | Resource Management (INT) | 3 | G-131 Bookkeeping (I/I/II/III/IV by target level) |
| DZ-G-067 | Cooperative management | Leadership (PRE) | 3 | none proposed |
| DZ-G-068 | Community resource allocation | Resource Management (INT) | 4 | none proposed |
| DZ-G-069 | Community mediation | Persuasion (PRE) | 4 | none proposed |
| DZ-G-070 | Local governance procedures | Research (INT) | 4 | none proposed |
| DZ-G-071 | Apprenticeship organization | Leadership (PRE) | 3 | G-130 Mentoring (I/I/II/III/IV by target level) |
| DZ-G-072 | Community census and records | Research (INT) | 3 | none proposed |
| DZ-G-073 | Print reproduction and bookbinding | Crafting (DEX) | 3 | none proposed |
| DZ-G-074 | Offline knowledge preservation | Research (INT) | 4 | G-200 Library and archive organization (I/I/II/III/IV by target level) |
| DZ-G-075 | Manual cartography | Navigation (PER) | 3 | G-031 Map reading (I/I/II/III/IV by target level) |
| DZ-G-076 | Regional trade logistics | Resource Management (INT) | 4 | none proposed |
| DZ-G-077 | Community workshop planning | Resource Management (INT) | 4 | none proposed |
| DZ-G-078 | Resource prospecting fundamentals | Science (INT) | 4 | none proposed |
| DZ-G-079 | Reclamation project planning | Leadership (PRE) | 4 | none proposed |
| DZ-G-080 | Community education programs | Leadership (PRE) | 3 | none proposed |
| DZ-G-081 | Aquaculture management | Animal Husbandry (INT) | 4 | none proposed |
| DZ-G-082 | Mushroom cultivation | Agriculture (INT) | 4 | none proposed |
| DZ-G-083 | Traditional oilseed processing | Crafting (DEX) | 3 | none proposed |
| DZ-G-084 | Traditional sugar production | Crafting (DEX) | 3 | none proposed |
| DZ-G-085 | Food dehydration systems | Crafting (DEX) | 4 | none proposed |
| DZ-G-086 | Salt curing and smoking | Crafting (DEX) | 3 | none proposed |
| DZ-G-087 | Seed viability testing | Agriculture (INT) | 3 | G-014 Plant propagation (I/I/II/III/IV by target level) |
| DZ-G-088 | Seasonal food production planning | Resource Management (INT) | 3 | none proposed |
| DZ-G-089 | Woodlot management | Agriculture (INT) | 3 | none proposed |
| DZ-G-090 | Timber harvesting | Crafting (DEX) | 4 | none proposed |
| DZ-G-091 | Manual sawmilling | Crafting (DEX) | 4 | G-060 Workshop safety; G-048 Hand tool use (I/I/II/III/IV by target level) |
| DZ-G-092 | Stone quarrying fundamentals | Crafting (DEX) | 4 | none proposed |
| DZ-G-093 | Clay resource assessment | Science (INT) | 3 | none proposed |
| DZ-G-094 | Natural fiber cordage production | Crafting (DEX) | 3 | none proposed |
| DZ-G-095 | Resin and natural adhesive processing | Crafting (DEX) | 3 | none proposed |
| DZ-G-096 | Traditional soap making | Crafting (DEX) | 3 | none proposed |
| DZ-G-097 | Manual grain storage systems | Resource Management (INT) | 3 | none proposed |
| DZ-G-098 | Icehouse management | Resource Management (INT) | 3 | none proposed |
| DZ-G-099 | Mechanical refrigeration fundamentals | Mechanics (INT) | 4 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| DZ-G-100 | Microhydropower maintenance | Mechanics (INT) | 4 | DZ-G-041 Waterwheel systems (I/I/II/III/IV by target level) |
| DZ-G-101 | Biogas system management | Mechanics (INT) | 4 | G-064 Mechanical troubleshooting (I/I/II/III/IV by target level) |
| DZ-G-102 | Independent radio network maintenance | Communications (INT) | 4 | G-092 Radio equipment maintenance (I/I/II/III/IV by target level) |
| DZ-G-103 | Lightning protection fundamentals | Electronics (INT) | 4 | none proposed |
| DZ-G-104 | Community drainage maintenance | Construction (INT) | 3 | none proposed |
| DZ-G-105 | Subsistence hunting | Survival (CON) | 4 | SL-G-008 Hunting (I/I/II/III/IV by target level) |
| DZ-G-106 | Subsistence trapping | Survival (CON) | 4 | SL-G-009 Trapping (I/I/II/III/IV by target level) |
| DZ-G-107 | Wild food resource management | Resource Management (INT) | 3 | none proposed |
| DZ-G-108 | Pack animal transport | Animal Husbandry (INT) | 4 | G-019 Livestock care (I/I/II/III/IV by target level) |
| DZ-G-109 | Overland expedition logistics | Resource Management (INT) | 4 | none proposed |
| DZ-G-110 | Remote camp maintenance | Survival (CON) | 3 | none proposed |
| DZ-G-111 | Seasonal migration planning | Resource Management (INT) | 3 | none proposed |
| DZ-G-112 | Traditional weather forecasting | Science (INT) | 3 | none proposed |
| DZ-G-113 | Firewood reserve planning | Resource Management (INT) | 3 | none proposed |
| DZ-G-114 | Community fire prevention | Leadership (PRE) | 3 | none proposed |
| DZ-G-115 | Orphan and dependent care coordination | Leadership (PRE) | 3 | none proposed |
| DZ-G-116 | Population relocation support | Leadership (PRE) | 3 | none proposed |
| DZ-G-117 | Community dispute arbitration | Persuasion (PRE) | 4 | G-124 Conflict resolution (I/I/II/III/IV by target level) |
| DZ-G-118 | Local weights and measures | Science (INT) | 3 | none proposed |
| DZ-G-119 | Public notice and bulletin systems | Communications (INT) | 3 | none proposed |
| DZ-G-120 | Intergenerational knowledge transfer | Persuasion (PRE) | 3 | none proposed |
| DZ-P-001 | Reconstruction engineering practice | Construction (INT) | 7 | P-081 Civil engineering practice (I/I/II/III/IV by target level) |
| DZ-P-002 | Independent utility system design | Construction (INT) | 7 | P-084 Electrical engineering practice (I/I/II/III/IV by target level) |
| DZ-P-003 | Regional infrastructure restoration | Construction (INT) | 7 | P-081 Civil engineering practice (I/I/II/III/IV by target level) |
| DZ-P-004 | Community sanitation engineering | Construction (INT) | 7 | P-086 Environmental engineering practice (I/I/II/III/IV by target level) |
| DZ-P-005 | Small-scale industrial engineering | Construction (INT) | 6 | P-083 Mechanical engineering practice (I/I/II/III/IV by target level) |
| DZ-P-006 | Austere clinical medicine | Medicine (INT) | 7 | P-054 Internal medicine (I/I/II/III/IV by target level) |
| DZ-P-007 | Austere surgical service management | Medicine (INT) | 7 | P-055 General surgery (I/I/II/III/IV by target level) |
| DZ-P-008 | Community epidemiology practice | Science (INT) | 7 | P-069 Public health practice (I/I/II/III/IV by target level) |
| DZ-P-009 | Medical facility reconstruction | Construction (INT) | 6 | SL-P-001 Hospital continuity operations (I/I/II/III/IV by target level) |
| DZ-P-010 | Regional healthcare coordination | Resource Management (INT) | 6 | P-069 Public health practice (I/I/II/III/IV by target level) |
| DZ-P-011 | Settlement administration | Leadership (PRE) | 6 | P-121 Public administration (I/I/II/III/IV by target level) |
| DZ-P-012 | Community justice administration | Research (INT) | 6 | G-148 Legal research fundamentals; G-124 Conflict resolution (I/I/II/III/IV by target level) |
| DZ-P-013 | Regional intersettlement diplomacy | Persuasion (PRE) | 6 | G-123 Negotiation; G-126 Cross-cultural communication (I/I/II/III/IV by target level) |
| DZ-P-014 | Settlement public works administration | Leadership (PRE) | 6 | G-142 Project management; G-047 Building maintenance (I/I/II/III/IV by target level) |
| DZ-P-015 | Reconstruction finance administration | Resource Management (INT) | 6 | P-125 Public finance administration (I/I/II/III/IV by target level) |
| DZ-P-016 | Industrial restart management | Resource Management (INT) | 6 | P-098 Industrial process control (I/I/II/III/IV by target level) |
| DZ-P-017 | Metallurgical production engineering | Science (INT) | 7 | P-083 Mechanical engineering practice (I/I/II/III/IV by target level) |
| DZ-P-018 | Regional agricultural extension practice | Agriculture (INT) | 6 | P-135 Agricultural science practice (I/I/II/III/IV by target level) |
| DZ-P-019 | Seed bank administration | Resource Management (INT) | 5 | DZ-G-001 Seed saving and seed banking; DZ-G-087 Seed viability testing (I/I/II/III/IV by target level) |
| DZ-P-020 | Reconstruction supply network management | Resource Management (INT) | 6 | P-145 Commercial supply chain management (I/I/II/III/IV by target level) |
| DZ-P-021 | Forestry management practice | Agriculture (INT) | 6 | P-133 Environmental field research (I/I/II/III/IV by target level) |
| DZ-P-022 | Mining engineering practice | Construction (INT) | 7 | G-116 Mathematics; P-134 Geological surveying practice (I/I/II/III/IV by target level) |
| DZ-P-023 | Regional food security administration | Resource Management (INT) | 6 | P-150 Commercial agricultural management (I/I/II/III/IV by target level) |
| DZ-P-024 | Independent power system engineering | Electronics (INT) | 7 | P-084 Electrical engineering practice (I/I/II/III/IV by target level) |
| DZ-P-025 | Industrial materials testing | Science (INT) | 7 | P-099 Industrial quality assurance (I/I/II/III/IV by target level) |
| DZ-P-026 | Regional transport reconstruction | Construction (INT) | 6 | P-120 Transport infrastructure operations (I/I/II/III/IV by target level) |
| DZ-P-027 | Community veterinary service management | Medicine (INT) | 6 | G-019 Livestock care; G-142 Project management (I/I/II/III/IV by target level) |
| DZ-P-028 | Regional disaster recovery administration | Leadership (PRE) | 6 | SL-P-004 Disaster logistics administration (I/I/II/III/IV by target level) |
| DZ-P-029 | Reconstruction workforce development | Leadership (PRE) | 6 | P-146 Human resources administration (I/I/II/III/IV by target level) |
| DZ-P-030 | Intersettlement treaty administration | Leadership (PRE) | 6 | DZ-P-013 Regional intersettlement diplomacy (I/I/II/III/IV by target level) |
~~~~~~
