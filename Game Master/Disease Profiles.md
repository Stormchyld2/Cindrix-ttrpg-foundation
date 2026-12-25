# Disease Profiles — F20A GM reference

**(P) marker (CF-301).** A (P) on an owner-approved working value or judgment call means **Provisional**, with playtesting or calibration outstanding. A genuinely unapproved mechanic marked (P) is **Proposed** and deferred outside v1.0. The marker alone establishes neither approval nor classification; the controlling owner decision determines the status. See the [glossary ruling](../Rules%20and%20Mechanics/Game%20Foundations.md#block-3-glossary-supplement-p).

**GM ONLY — BEGIN**

OD-31: owner-approved fictional working defaults, provisional pending F36; no clinical guidance or real-world timing implied. Source and player-facing procedure: [Disease](../Rules%20and%20Mechanics/Disease.md). Apply case effects only to the fictional characters and use the agreed scenario boundaries. The settlement clocks remain optional, off unless expressly elected.

## 3. The catalogue

| ID | Illness | Potency | Route | Contagion | Incubation | Interval × count | Effect | Treatment | Prevention |
|---|---|---|---|---|---|---|---|---|---|
| D-01 | **Gut illness** | Low | Contaminated food or water (H-07, H-20) | Challenging (−10) | 6 to 48 hours | 1 day × 3 | Harm; Unwell | Fluids (2 water rations a day) and rest; Medicine standard shortens by 1 interval | Treat and filter water, preserve food |
| D-02 | **Common respiratory infection** | Low | Air; close contact | Standard (0) | 1 to 3 days | 1 day × 4 | Unwell; Weakened | Rest and fluids; Medicine standard | Distance, ventilation, masks |
| D-03 | **Severe respiratory illness** | High | Air; close contact; crowded quarters | Challenging (−10) | 2 to 5 days | 1 day × 8 | Harm; Ill | Medicine difficult (−20) with supplies and rest; success halves harm for the remaining intervals | Isolation, ventilation, masks, hygiene |
| D-04 | **Wound infection** | Moderate | An untreated or dirty wound | Standard (0) if untreated for a day; routine if cleaned within hours | 1 to 3 days | 1 day until treated, then 2 more | Harm; Unwell | Medicine standard with supplies, one try a day; success starts 2 final daily intervals (section 5) | First aid within hours; clean dressings |
| D-05 | **Wound-borne spasm illness** | Extreme | A deep wound with soil or rust | Difficult (−20) if not vaccinated; routine if vaccinated | 3 days to 3 weeks | 1 day × 6 | Harm; Ill | Medicine difficult (−20) with specialist supplies; unstable at zero HP is possible | Vaccination (F18 prices), wound care |
| D-06 | **Vector-borne fever** | Moderate | Biting insects or ticks | Standard (0) in infested areas | 3 to 10 days | 2 days × 4 | Harm (half); Unwell; Weakened | Medicine standard with supplies | Repellent, covering, nets, avoiding standing water |
| D-07 | **Waterborne parasite** | Low | Untreated water | Challenging (−10) | 3 to 14 days | 3 days × 5 | Weakened; Unwell | Medicine standard with supplies | Filter and treat water (H-07) |
| D-08 | **Skin infestation** | none | Shared bedding or close contact | Standard (0) | 2 to 7 days | 1 day × 7 | Sleepless; −5 to PRE tasks where appearance matters | Medicine routine with hygiene supplies; or clean bedding and a wash | Hygiene, clean bedding |
| D-09 | **Bite-borne neural illness** | Extreme | A bite or scratch from an infected animal | Difficult (−20) if untreated | 1 to 8 weeks | 1 day × 5 | Harm; Ill | Medicine standard with specialist supplies **within 3 days of exposure**; after onset, Medicine difficult | Vaccination, avoiding wild animals, care for bites; use sparingly and by table agreement |
| D-10 | **Foodborne toxin illness** | Moderate | Spoiled or mishandled food (H-20) | Challenging (−10) | 1 to 6 hours | 6 hours × 3 | Harm; Ill briefly | Fluids and rest; Medicine standard shortens by 1 interval | Preserve and inspect food |
| D-11 | **Pest-borne illness** | Moderate | Pest-contaminated food, water or surfaces (AN-11) | Standard (0) | 2 to 6 days | 1 day × 4 | Harm; Unwell | Medicine standard with supplies | Pest control, clean storage |
| D-12 | **Epidemic illness** (settlement scale) | Moderate to High | Any community route; spreads person to person | See 4 | per case | per case | Per case (any of the above) | See 4 | See 4 |

## 4. Epidemic clock (settlement scale) *(P)*

Where ordinary services are disrupted or absent, or in a local emergency anywhere, an outbreak in a community is tracked with F23 clocks, not case by case:

- **Outbreak clock** (6 segments): advances by 1 for each **week** (seven mechanical days, [F11](../Rules%20and%20Mechanics/Time%20and%20Actions.md#universal-calendar-standard-u19)) the outbreak runs unchecked. At 6 the settlement has a crisis: a large share of members are sick and services fail (F22, F24).
- **Containment clock** (6 segments): advances by 1 for each week of meaningful effort: **isolation**, **sanitation** (F22), **supplies** (F20) and **care** (Medicine checks by providers). When it fills first, the outbreak ends.
- **Cases.** Characters directly exposed use the case procedure in section 1 with the entry that matches the outbreak.
- **Standing.** How the community treats the characters during the outbreak is F16 and F23 standing; leaders who isolate the sick may be resented or thanked.

### Completing the clock (D6, 2026-12-13; optional, provisional; OD-31 working approval)

- Each week is either **unchecked** or **contested**. A week with no meaningful effort advances the outbreak clock. A week with meaningful effort (at least one of isolation, sanitation, supplies or care, judged by the GM and recorded) advances the containment clock instead. Only one clock moves each week.
- **Crisis.** When the outbreak clock fills, the GM names the services that are suspended and records them. Containment can continue. When the containment clock fills, the outbreak ends and suspended services resume as staff and supplies allow.
- D-12 takes potency, effects and treatment from the D-01 to D-11 entry the GM selects when the outbreak starts.

## Profile-specific treatment and ending exceptions

- **D-08** uses a Standard (0) infection check, in crowded quarters as elsewhere. Crowding can establish the exposure; it does not infect.
- A disease-specific treatment (D-01, D-03, D-04, D-09, D-10) takes precedence over the default.
- D-03 success halves harm for the remaining intervals and removes none. After D-09 onset the default applies.
- **D-04.** While untreated, resolve one interval each day with no fixed count; recovery progress gained then does not end it. One Medicine check may be tried each day. On the first success, two further daily intervals are resolved and the illness ends; one recovery progress from either of them ends it at once. Success never stops the illness immediately, and no later Medicine check adds or removes an interval.
- **D-09.** Success within 3 days of exposure prevents onset, and the illness is over.

For D-06, halve the harm remaining after resistance once, rounded down. For D-03, a successful fictional treatment halves the harm remaining after resistance once per interval, rounded down; do not stack repeated treatment. Other profile-specific interval reductions are once per illness unless explicitly stated. No treatment restores HP automatically; use F13 for later recovery. These profile rules are fictional scenario calibration only.

**GM ONLY — END**
