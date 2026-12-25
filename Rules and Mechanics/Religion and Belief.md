# Religion and Belief

**Status of this file.** The religion module (FEX-41 layers 1 and 2) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decision SUP1-D07 (Option A, CF-277) with binding clarifications 34 and 35 (CF-270); research basis RD-030 (FEX-41) in [Approved Research Decisions](../Research/External%20References/Cindrix%20Foundation%20-%20Approved%20Research%20Decisions.md). Layer 3 (divine power, miracles, vows that grant power) **stays with E06-M1** ([Divine and Supernatural Abilities](Divine%20and%20Supernatural%20Abilities.md)) and is **not** written here.

**What this file is.** One **optional module, off by default, with its own module row** (Optional Rules **SUP1-RELIG**). It records belief, doctrine, practice and religious institutions as **paper records on existing owners**. It defines **no Faith attribute, no morality score, no belief check, no piety rating and no number.**

**Classification.** Framework: owner-approved decisions. Calibration and human playtesting are **outstanding**. Nothing here approves a religion, a doctrine or a power. A nonmagical game can use layers 1 and 2 alone. Religious authority and divine power **never imply each other**.

**Fixed principles.** D100 and D20 remain primary. Skills remain the core. Theater of the mind. Minimal bookkeeping. Paper only. The module adds **no die, pool, tracker, action, currency or software.**

---

## 1. Scope and switching

Layer 1 (section 3) and layer 2 (sections 4 to 6) may each be used alone; layer 2 **may use** the membership record of [Institutions and Membership](Institutions%20and%20Membership.md) section 3 **only when the module SUP1-INST is also selected**. **This module is fully usable when SUP1-INST is disabled** (section 1A); nothing here requires an institutional record or switches another elective module on. A game that does not select the module has **no belief record, no religious institution record and no obligation recorded from an oath or vow** under this file; F16, F23 and E06-M1 work as before. Disabling the module never removes a power, a skill or an obligation held in an owner.

## 1A. Independence from Institutions and Membership (SUP1-INST)

SUP1-RELIG and SUP1-INST are **separate elective modules**. With SUP1-INST **disabled** (and the religion module enabled), use the **existing owning rules and descriptive references** instead of any institutional record:

| Where this file mentions | Fallback when SUP1-INST is off |
|---|---|
| The membership record, rank labels, admission terms, offices | A **descriptive note** on the institution's F23 faction record (or the organization template [ORGANIZATION-OR-FACTION](../Templates/ORGANIZATION-OR-FACTION.md)) and on the person's own character notes: who belongs, the institution's rank words, what it requires, what the office decides. Membership of a person is an existing F23/F23A relationship and the person's **scoped standing** (F16, F23); no separate record is required |
| Admission, expulsion and discipline | Existing F16A stages and the F23 standing change for the evidenced event, applied once |
| A dispute record | The existing **F16A legal stages and adjudication clocks** and, for property, the F22E disputed-ownership rules |
| An education record | An F10 training project and an F10A credential |
| Treaties, sanctions | The existing F23 faction relationships, F16A and F18 obligations |

Standing, obligations, property, personnel and financial records **already held stay where they are** in their owners. Turning SUP1-INST on later **adds** the optional records; it never rewrites what the fallback recorded, and turning it off removes none of it.

## 2. Principles

1. **No check for belief.** Belief, doctrine and doubt are **descriptive**; a player decides what a character believes. No roll, attribute or score determines faith. A character's belief is never changed by a rule.
2. **No morality score.** Standing with a religious body is **scoped standing** on the existing scale (−10 to +10, ±1/2/3 on evidenced events), not a measure of goodness, piety or holiness.
3. **Authority is not power and power is not authority.** A high priest may work no miracle; a miracle worker may hold no office. Divine power is E06-M1 only.
4. **Respect and consent.** Religion is treated as fictional game content. Real-world faiths are not mechanised, ranked or mocked; a table's boundaries (Psychology safeguards) apply to anything touching a player's convictions. A character's belief **never dictates a player's actions or emotions** (clarification 35), and a player is never required to adopt a belief.
5. **One authoritative record per fact.** A sacred place is a F22 property record, a ceremony date is on the F24 clock, a vow is an F16 obligation.

## 3. Layer 1: belief, doctrine, affiliation and religious knowledge

| Record | Fields | Notes |
|---|---|---|
| **Belief record** | The tradition (a game-defined name); what its adherents hold (in words); who is known to hold it; whether it is public | Descriptive. Use the template [RELIGION-OR-DIVINE-TRADITION](../Templates/RELIGION-OR-DIVINE-TRADITION.md) for lore |
| **Doctrine and observance** | What the tradition requires, forbids, permits and encourages; the stated exceptions | **Consequences** of keeping or breaking observance come only through the **existing scoped standing** (one standing event per evidenced occasion), F16A where the setting treats a matter as law, or F18 where a payment is owed |
| **Affiliation** | A person's stated or reputed adherence; whether open or private | **Affiliation is not membership** (section 4): a person may follow a tradition without belonging to its institution, and the reverse |
| **Religious knowledge** | What a character knows of a tradition (texts, rites, history, languages) | A skill or competency (F10, F07B for liturgical languages) where the game provides one; otherwise information under F15. **Knowing is not believing** |

**Worship, ceremonies, sacred places and calendars** use existing owners: ceremonies and observances are **dated events on the F24 clock** ([World Simulation](World%20Simulation.md)), their duration is F11 time ([Time and Actions](Time%20and%20Actions.md)), sacred places and buildings are **F22 property** records ([Property and Facilities](Property%20and%20Facilities.md)), and offerings or fees are **F18** obligations. No ceremony grants a bonus, and **no attendance is required**; where a ceremony matters for a quest, the GM states the circumstance and the player chooses whether to take part.

## 4. Layer 2: institutions and hierarchy

A **religious institution** (a temple, an order, a church, a pilgrim body, a monastery, a cult, a council of elders) is an **organization**. Where it acts as a body it has an F23 faction record. **When SUP1-INST is selected**, a person's belonging to it may also be written as a [membership record](Institutions%20and%20Membership.md); **when it is not**, section 1A applies.

1. **Hierarchy** is the organization's own rank labels and offices (descriptive; no standing link). The **office** record states authority as the institution's terms state it.
2. **Religious standing is scoped standing**: standing with that institution (or with a community of its adherents), on the existing scale, moved only by evidenced events, **applied once**. It is not a holiness meter and it does not grant rank.
3. **Admission, vows of membership and expulsion** are the institution's stated terms and discipline (membership-record terms where SUP1-INST is used; section 1A otherwise). An expulsion is a stated outcome of a dispute record where contested (the existing F16A stages otherwise).
4. **Resources, property and staff** of the institution stay in F23, F22 and F18; the module adds no tithe, offering or donation number. A game's tithe is a stated F18 obligation approved as game content.
5. **Authority claims** (who may judge, bless, bind or excommunicate) are **claims**: their effect follows enforcement and the profile's precedence rules (Institutions and Membership section 5 where SUP1-INST is used; the profile's stated precedence otherwise), not a universal religious hierarchy.
6. **Schooling in a tradition** is an F10 training project and F10A credential (the education record of Institutions and Membership section 8.1 where SUP1-INST is used).

## 5. Oaths and vows as obligations

An **oath or vow** is a **recorded F16 obligation** with:

| Field | Content |
|---|---|
| **Taker and witnesses** | Who, before whom (a body, a person, a place) |
| **Terms** | Exactly what is promised or forbidden, in words |
| **Duration and end** | When it ends (a date on F24, an event, release by a stated authority) |
| **Breach** | What counts as breach as the terms state, who decides (a dispute record) and the **one** consequence: a standing event under F16 or F23, or an F18 obligation |
| **Voluntariness** | A vow is **voluntary**. A character who did not freely take it is under an imposed obligation, recorded as such and open to dispute |

**A vow does not grant power** here. A vow that grants a power is an E06-M1 matter and is recorded there; this section only records the obligation. **A breach never takes a player's decision**: a character may break a vow, and the consequence follows. A vow that conflicts with another duty is a story and an F16 matter.

## 6. Interfaces and exceptions

- **Layer 3 (E06-M1).** A miracle, a blessing with a mechanical effect or a vow that grants power is written and resolved only under E06-M1; its record may **point** to the belief or institution record here; the two are never merged.
- **Nonmagical and technological settings.** A tradition with no divine power uses layers 1 and 2 alone; a technological setting may treat an ideology or philosophy the same way (the label "religion" is the game's).
- **Several traditions in one game** each have their own belief records; a character may know several, affiliate with one, belong to several institutions, or none.
- **Conversion and doubt** are changes of the affiliation record the player decides; membership terms govern institutional consequences.
- **Syncretism and conflict between traditions** are a dispute (Institutions and Membership section 5 where SUP1-INST is used; F16A otherwise) or a faction relationship (F23), not a belief contest.
- **Death, afterlife and identity** after death follow the existing mortality rules ([Injuries and Recovery](Injuries%20and%20Recovery.md)) and the entity contract (E08); this module states no afterlife mechanic.

## 7. Worked examples

**A nonmagical riverside shrine.** A shrine keeper (the village's note says "keeper", with authority to hold the shrine's calendar; a membership record only if SUP1-INST is on) tends a shrine (an F22 property record owned by the village). The tradition's observance forbids fishing on a named day (doctrine record). A traveller fishes on that day: the GM states that the village notices (standing −1 for that audience, **once**). The traveller may apologise (F16), pay an offering the villagers suggest (F18, once), or leave. Nothing rolls for belief. The keeper asks for help repairing the shrine roof: a UPT project on the shrine's F22 record.

**A vow in a fantasy order.** Tomas swears before the order's chapter to protect pilgrims on a named road until the next autumn festival (F24 date). Recorded as an F16 obligation: terms, witnesses (the chapter), end date, breach (abandoning pilgrims in danger: decided by the chapter as a dispute). He is later tempted to leave the road: the player chooses. If he leaves, one standing event with the chapter applies, once. The vow grants him no power; his order's blessing (a miracle) is E06-M1 and separate.

**A technological ideology.** A station's founders' creed (belief record) has a council (an F23 faction record); the council issues a ruling (an F16A case, or a dispute record if SUP1-INST is on) that a member violated the creed's rule on shared water. The consequence is a stated sanction scoped to council privileges. No attribute or score is involved.

## 8. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | Affiliation and membership are separate records | Section 3 and 4 |
| J2 | Oaths and vows recorded as F16 obligations without power | Section 5 |
| J3 | Ceremony requires no attendance and grants no bonus | Section 3 |

## 9. Acceptance (RD-031 conditions, desk check)

(a) Complete route: sections 3 to 5, three examples. (b) Disabled: no record, no burden (section 1). (c) One profile and several; module independence (section 1A); nonmagical, fantasy and technological contrast (section 7). (d) One authoritative state: sections 2 rule 5 and 4. (e) References resolve: link check in the evidence file. (f) Desk checks recorded apart from independent verification and playtesting in the evidence file. (g) Paper only: records are text; no grid.

**Outstanding:** independent verification, human playtesting, calibration. Nothing is accepted.
