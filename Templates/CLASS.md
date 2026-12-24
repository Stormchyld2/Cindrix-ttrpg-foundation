# Class Template

Controlling standard: [Rules Development Standards](../Governance/RULES-DEVELOPMENT-STANDARDS.md) and [Classes and Specializations](../Rules%20and%20Mechanics/Classes%20and%20Specializations.md) (E02-M1). Follow [AGENTS.md](../AGENTS.md). Built on the [Individual Rule](INDIVIDUAL-RULE.md) header. Replace prompts with subject-specific content; mark inapplicable fields with a reason. Add no level table, no ability points and no class currency. Write every granted ability as an [Ability](ABILITY.md) record, not here.

- Record ID:
- Owner / authority:
- Approval classification:
- Applicable revision:
- Related record references:

## The record (twelve fields, section 5 of the rule)

- **1. Record ID:** <!-- Stable identifier (F27). -->
- **2. Name:**
- **3. Kind:** <!-- Class, subclass or specialization. -->
- **4. Parent:** <!-- Required for a subclass or specialization; none for a class. -->
- **5. Concept:** <!-- Narrative only. -->
- **6. Allocation share:** <!-- Primary or a named secondary share of the existing 100 background points; none for a specialization. Never a second share. -->
- **7. Skill and competency grants:** <!-- Existing creation procedure and validation. No competency through a label. -->
- **8. Ability grants and unlock routes:** <!-- For each ability record: identifier, existing training route, competency prerequisite, and learned or membership-dependent. **Required: an unclassified grant is incomplete and unavailable; never assume learned from silence.** -->
- **9. Prerequisites:**
- **10. Obligations:** <!-- Optional. If any: what it is, who judges it, what unmet means, which membership-dependent abilities it suspends. Never removes learned skills; refunds nothing. -->
- **11. Interactions:** <!-- Occupation coexistence, other classes, species, restrictions. -->
- **12. Approval status:**

## Checks

- [ ] No starting package, duplicate benefit or advancement currency beyond the one allocation.
- [ ] Classless, occupation-only and hybrid configurations remain possible.
- [ ] Disabling talents or disadvantages does not disable these abilities.
