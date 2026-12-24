# Source Recovery

## Purpose

Hold, unaltered, the source files recovered from the pinned Blackbox revisions to resolve the missing-source findings IS-001 to IS-004 and IS-005 (owner decisions R1 and R3, 2026-12-22).

## Intended contents

Each file below was read from the pinned revision with Git (read-only) and stored byte-for-byte; the blob identifier is the Git object id at that revision and can be compared with the source. Files:

| Recovered file | Archive path | Source revision | Blob | Bytes |
|---|---|---|---|---|
| `Worldbuilding/Hazards and Animals.md` | [Worldbuilding/Hazards and Animals.md](Worldbuilding/Hazards%20and%20Animals.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `540fc759d3aaf56c6e819c1a85fd0f8384ec76a7` | 7223 |
| `Inventory/Core Inventory.md` | [Inventory/Core Inventory.md](Inventory/Core%20Inventory.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `bddf21a71c3b410dddcedd79aa5be76103209504` | 708617 |
| `Inventory/Signal Lost Inventory.md` | [Inventory/Signal Lost Inventory.md](Inventory/Signal%20Lost%20Inventory.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `60bf3ddd9141f555c3a69938d0d2c05e34728053` | 73316 |
| `Inventory/Dead Zone Inventory.md` | [Inventory/Dead Zone Inventory.md](Inventory/Dead%20Zone%20Inventory.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `ee3037bbeee44c02a3b4a19bfb0824cb89dba9a1` | 289509 |
| `Characters/Character Creation Worksheet.md` | [Characters/Character Creation Worksheet.md](Characters/Character%20Creation%20Worksheet.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `a7cd62aadc4c9daf76c8e7e34c613250fa8dbf5c` | 4658 |
| `Characters/Character Sheets.md` | [Characters/Character Sheets.md](Characters/Character%20Sheets.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `3a799728aaa12e5c78cafc3d2041d2fd29c40443` | 21029 |
| `Archive/Migration History/Migration Register.md` | [Archive/Migration History/Migration Register.md](Archive/Migration%20History/Migration%20Register.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `c2c92587fcfbb848de0c967e5b917c7a76896910` | 418087 |
| `Archive/Migration History/F28 Reconciliation Record.md` | [Archive/Migration History/F28 Reconciliation Record.md](Archive/Migration%20History/F28%20Reconciliation%20Record.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `17016feb5dbf25dbbec0623edd474d7d457a1219` | 104837 |
| `Adventures/Zero Day.md` | [Adventures/Zero Day.md](Adventures/Zero%20Day.md) | 83ab535 (Blackbox-Protocol-Tabletop) | `408643ce94634f96539a18f2d4723f25beb51ccf` | 30023 |
| `Characters/Printable/Blackbox_Character_Sheet_Rev5_Template.docx` | [Characters/Printable/Blackbox_Character_Sheet_Rev5_Template.docx](Characters/Printable/Blackbox_Character_Sheet_Rev5_Template.docx) | 83ab535 (Blackbox-Protocol-Tabletop) | `e5d024e2589de5b121d120e52a6798f67510493c` | 883966 |
| `Characters/Printable/trackers.pdf` | [Characters/Printable/trackers.pdf](Characters/Printable/trackers.pdf) | 83ab535 (Blackbox-Protocol-Tabletop) | `22ef7ba1dba7287648e8a8710994be4384529863` | 72580 |
| `Archive/Superseded Materials/Blackbox_Character_Sheet_Rev4_Template.docx` | [Archive/Superseded Materials/Blackbox_Character_Sheet_Rev4_Template.docx](Archive/Superseded%20Materials/Blackbox_Character_Sheet_Rev4_Template.docx) | 83ab535 (Blackbox-Protocol-Tabletop) | `85c7c7656c45e2b4e76728843d9637b0bd9982f5` | 686143 |
| `Archive/Superseded Materials/blank-character-sheet.pdf` | [Archive/Superseded Materials/blank-character-sheet.pdf](Archive/Superseded%20Materials/blank-character-sheet.pdf) | 83ab535 (Blackbox-Protocol-Tabletop) | `0f216f05797b4756cdd90010a1698a60d27a155a` | 178688 |
| `Archive/Superseded Materials/character-sheet.pdf` | [Archive/Superseded Materials/character-sheet.pdf](Archive/Superseded%20Materials/character-sheet.pdf) | 83ab535 (Blackbox-Protocol-Tabletop) | `6c0391cf91daee7072024918de9e19ae52c71bb4` | 101369 |
| `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` | [upstream c7802a9/World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md](upstream%20c7802a9/World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md) | c7802a9 (upstream Blackbox-Protocol) | `a982d808e5309dbde882d01ee005f515bc5726ae` | 135631 |

Later GM-02 and GM-15, from revisions `3d8adcd` and `c7802a9`, are in [Game Master](Game%20Master/README.md) (U20-D08, CF-075, 2026-12-24), with their own provenance table. Two of those four are verbatim extracts of a larger file.

The upstream Blackbox-Protocol revision `c7802a998b21f92d883dadb69f96e56fb7d1db89` is the revision cited by the rule files; the Tabletop revision `83ab535bed0596561356a465d32ea745d43029d5` is the 2026-12-16 baseline copy (EX-001). The baseline's authorization is separately unresolved (OQ-5); the owner's present authorization (2026-12-22) covers recovery and reconciliation and does not backdate any earlier approval.

## Subject ownership

Archive owns recovered source copies. The active Foundation files that reproduce or adapt them (Game Master/Hazards and Animals.md, Characters/Character Creation Worksheet.md, Characters/Character Sheets.md, Inventory Rules restored rows) own the active versions.

## Authoritative source boundaries

Unaltered copies; do not edit. Where an active file adapts a recovered source, the active file states exactly what changed. Recovery of a record does not approve its content.

## Applicable governance

- [Canon Management](../../../Governance/CANON-MANAGEMENT.md)
- [Controlled Extraction Protocols](../../../Controlled%20Extraction%20Protocols.md)
- [Repository Standards](../../../Governance/REPOSITORY-STANDARDS.md)
- [AGENTS.md](../../../AGENTS.md)

## Relationships with other directories

- [Equipment Identifier Resolution](../../../Development/EQUIPMENT-IDENTIFIER-RESOLUTION.md) and [Source Decision Index](../../../Development/SOURCE-DECISION-INDEX.md) use these copies.

## Development scope

Foundation master only.
