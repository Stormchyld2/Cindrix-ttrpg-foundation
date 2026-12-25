# Commercial Enterprises

**Status of this file.** SUP-3 (the enterprise record, RD-031 area 18) is **implemented and self-verified on 2026-12-25, independently verified by Atlas and formally accepted by the owner on 2026-12-25 (CF-290, accepted baseline `e0c5ca6`). Calibration, human playtesting, paper-play usability and final release acceptance remain outstanding.** Approval authority: owner decision SUP3-D01 (Option A, CF-283) and binding clarification 36 (CF-270). Research basis: RD-031 area 18, integrating U17/F22A to F22G, F18, F21, F20A, F23A and F24.

**What this file is.** One optional **paper record** that joins existing property, staff, supply, customer and money records into **one business run end to end**. It is **not a business simulation**. It defines **no profit table, demand number, price, margin, tax rate, valuation, currency or die**, and **no new economic number.** The only numbers in this file are existing rules it cites.

**Classification.** Framework: owner-approved decision. Calibration and human playtesting are **outstanding**. Any expanded economic calibration needs separate owner authority (RD-031 area 18). Fixed principles: D100 and D20; skills core; theater of the mind; minimal bookkeeping; paper only.

---

## 1. Scope and ownership

An enterprise is a workshop, a merchant, a farm, a clinic, a transport operator, a corporation, a guild-run service, a non-profit service or any other business a game names. This file owns **the enterprise record only**. It never owns, replaces or copies:

| Existing owner | Still owns |
|---|---|
| [Property and Facilities](Property%20and%20Facilities.md) (F22A to F22G) | Premises, condition, utilities, staffing needs, review, closure and transfer of property (F22E) |
| [Economics and Trade](Economics%20and%20Trade.md) (F18) | Sales, purchases, costs, debt, financing, wages, market conditions, the optional business demand procedure |
| [Crafting](Crafting.md) (F21), [Agriculture](Agriculture.md) (F20A) | Production |
| [Inventory Rules](Inventory%20Rules.md) | Stock and assets |
| [Factions and Followers](Factions%20and%20Followers.md) (F23, F23A) | Staff and helpers, standing, faction income by comparable recorded earnings |
| [World Simulation](World%20Simulation.md) (F24) | Time, events, intervals |
| [Institutions and Membership](Institutions%20and%20Membership.md) (**optional**, only if SUP1-INST is selected) | Ownership disputes, offices, membership of partners. **Not required**: see section 2A |

## 2. Module status and switching

**Elective, off by default, available in every preset** (Optional Rules row **SUP3-ENTERPRISE**). A game that does not select it has no enterprise record; a business is then just its property (F22) and its transactions (F18), as before. Disabling the module removes **no asset, debt, stock, wage or obligation**; those remain in their owners.

## 2A. Independence from Institutions and Membership (SUP1-INST)

SUP3-ENTERPRISE is usable with SUP1-INST **disabled**. Partners, offices and disputes are then handled by the **existing owning rules and plain descriptions**: a partner's right is a stated term in the ownership field; managers and staff are F23 helper records with F18 wages; a partnership dispute uses F16A and the F22E disputed-ownership rules; a sanction affecting the business is a stated restriction with its enforcement. **No additional institutional record is required, and no other elective module is switched on.** Existing obligations, standing, property, personnel and financial records stay where they are. If SUP1-INST is later selected, its records may point to the enterprise record; nothing is rewritten.

## 3. The enterprise record (SUP3-D01)

| Field | Content | Points to |
|---|---|---|
| **Enterprise, purpose and kind** | What it does and for whom | — |
| **Ownership and rights** | Who owns it, who has what share or right, who may manage it, any partnership terms | F22E title records; F18 obligations; partners written in words (membership records only if SUP1-INST is on) |
| **Premises** | Where it works | F22 property record(s): condition and utilities |
| **Assets** | Equipment, vehicles, tools | Inventory and F22 records |
| **Staff** | Who works there, hours committed, wages | F23 helper records; F18 wage obligations; each staff hour **committed once** (see section 4) |
| **Supply** | What it consumes and what it must keep in stock | F20, Inventory, RDA; consumption charged once |
| **Customers and demand** | Who buys or uses it, in words | F18 market state; the optional business demand procedure **only when the game has configured it** |
| **Revenue and costs** | What it actually earned and spent in the interval | F18 transactions, **recorded earnings only** |
| **Obligations** | Debts, contracts, leases, taxes where the game configures them | F18; F16 obligations; sanctions records where relevant |
| **State** | Operating, limited, suspended, closed, transferred | F22 function states; F24 dates |

**The record holds pointers, not copies** (clarification 36): it references existing assets, inventory, personnel, obligations and financial records and **keeps no duplicate ledger**.

## 4. Running one interval

For each operating interval (the interval the game uses for property review, F22), in this order:

1. **Confirm rights and manager.** Who may act for the enterprise now.
2. **Check premises and utilities** with the existing F22 review: condition, required utilities (Available, Limited or Unavailable), and whether the function runs, at **reduced** capacity or not at all.
3. **Commit staff.** The hours staff work are committed **once** to this enterprise. An hour is not also counted as a character's training, their own household work or another enterprise.
4. **Consume supply and use stock.** Use actual stock and actual consumption (F20, Inventory, F21). **Ordinary covered lifestyle or operational consumption is not charged again** under a separate enterprise ledger.
5. **Produce or serve.** Production uses F21 or F20A; a service uses the skills and function the premises permit. **Actual capacity, not theoretical production, limits the result.**
6. **Sell.** Sales and customers use F18 and, only if configured, the optional business demand procedure. **Cash received is the cash actually received**; **expected income is never money.**
7. **Pay costs and obligations** from actual cash: wages, supply, rent, debt service, taxes where configured. Unpaid items remain **recorded obligations** (accrued debts are preserved).
8. **Record the interval** as a line: what was produced or served, what was sold, what was paid, what remains. Revenue is entered **as comparable recorded earnings, the way F23A records a faction's income**, not as a new number.
9. **Adjust only what changed.** When a constraint changes (a utility fails, a worker leaves, stock runs out), revise only the affected capacity and commitments.

Distinguish **stock** (goods held), **asset value** (what an owned thing is), **liabilities** (what is owed), **cash**, **demand** (who wants it) and **realized revenue** (what was actually received). The record never treats one as another.

## 5. Special cases

- **Shared ownership and partners.** Each partner's right is a stated term in the ownership field (a share, a role, a duty). **Disputes among partners** use the existing F16A stages and F22E disputed-ownership rules (dispute records of Institutions and Membership section 5 if SUP1-INST is on). A partner leaving follows the partnership terms stated in the ownership field (membership departure if SUP1-INST is on); **what the partner is owed** is an F18 obligation.
- **Market and no-market profiles.** In a market profile the enterprise sells through F18. In a **no-market** profile, goods and services move by **claims, trade and obligation** (the existing F22 no-market claim ladder and F18 procedures). The record is the same; only the sale procedure differs.
- **Outage and shortage.** An enterprise with a required utility Unavailable **cannot perform that function** (F22F). Nothing is "lost profit": there is simply no revenue for the interval, and fixed obligations continue.
- **Stock constraints.** An enterprise cannot sell stock it does not hold; unsold stock remains stock.
- **Debt.** Debt remains an F18 obligation of its owner. Closing an enterprise **does not erase** its debt.
- **Suspension.** Suspension (by choice, order or sanction) is a stated state with a date; obligations continue as their terms say; **no wages are owed beyond contract**, and staff may leave.
- **Closure and transfer.** Closure and transfer use F22E and F18 and, where an office, ward or sanction applies, the corresponding records. **Assets are conserved**: they pass to an owner record, are sold, or are lost by recorded events, **counted once**. Staff and members are not "transferred" without their own terms.
- **Player characters as owners or staff.** A character who runs an enterprise commits **real time** (F11) and real hours; that time is **not** also available for training or other work. A character who is staff earns by existing employment rules (F18), not a second wage.
- **Enterprise under sanction.** A sanction record may restrict what an enterprise can buy, sell or ship; actual enforcement decides the effect.
- **A faction's enterprise.** A faction-run business is the same record; its income follows F23A and is **not** also counted as a second income stream.
- **Nonprofit and public services.** Their "revenue" is whatever funds actually arrive (grants, gifts, tax revenue as the game configures); the record is the same.

## 6. Prohibitions

No profit figure, margin, demand formula, valuation formula, tax rate or price is supplied here; any such value is a **game profile value approved by the owner** or an **existing approved rule** cited from its owner. **No theoretical production or expected income is money.** No automatic profit exists, and **no player is forced** to run a business.

## 7. Worked examples

**A workshop (nonmagical, one profile).** Marta and Joss own a repair workshop (ownership: two partners with equal stated rights; premises: an F22 record, condition normal, utilities: water Available, power Limited because the grid is rationed; assets: tools, a lathe). Staff: Joss, one apprentice (F23 helper, wage obligation). An interval opens. Power is Limited: the powered work runs at half capacity (F22 Limited rule); hand-work runs normally. Supply: metal stock used (Inventory, once). Customers: four repair jobs (F18 market). The jobs completed bring cash actually received; the lathe job is delayed and its price **is not received yet**: it is not counted. Costs paid: apprentice wage (F18), supply. A shortfall in rent stays a **recorded obligation**. The record line for the interval is one entry of produced, sold, paid and remaining. Nothing is counted twice: the apprentice's hours are committed to the workshop **only**.

**A transport operator in a technological setting.** A hauler operates one ship (asset record, condition) under a contract with a colony (F18 obligation, terms stated). The crew are staff (F23 helper records and F18 wage obligations). A fuel stock is **supply** (Inventory; consumption charged once, not again as a "business fuel cost"). A depot outage (a network record) stops loading; the interval's revenue is **whatever the delivered cargo actually paid**; no revenue is "lost" on paper, and the ship's fixed obligations remain.

**Closure (market vs no-market).** The same workshop closes. In a market profile its tools are sold (F18, cash received once) and its lease ends. In a no-market profile the tools pass to a guild's claim ladder (F22 no-market claim). Debt remains with Marta and Joss. The apprentice leaves with what was learned (membership rule), and nothing about the enterprise record erases a debt or restores a stock.

## 8. Judgment-call register

| # | Judgment | Where |
|---|---|---|
| J1 | Revenue uses comparable recorded earnings as F23A, with no new number | Section 4 step 8 |
| J2 | A sale not yet paid is not revenue | Section 4 step 6 |
| J3 | Unavailable required utility means no function and no "lost profit" | Section 5 |

## 9. Acceptance (RD-031 conditions, desk check)

(a) Complete route: sections 3 to 7; template ENTERPRISE-RECORD. (b) Disabled: no burden (section 2). (c) One profile and several; module independence (section 2A); market and no-market; workshop (nonmagical), transport (technological), and the nonprofit case; a fantasy guild enterprise works the same. (d) One authoritative state: pointers not copies; each hour, stock item and sale counted once. (e) References resolve. (f) Desk checks apart from independent verification and playtesting. (g) Paper only.

**Outstanding:** independent verification, human playtesting, calibration. Nothing is accepted.
