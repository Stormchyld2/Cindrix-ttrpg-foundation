# IS-006 round 3: NPC archetype adaptation entries and seed tables (CF-043)

Self-verification by the implementing session; not independent verification. Base revision: Cindrix `6c18d61d6eb806102b92ab39e2faa620885e3c08`.

## Results

- 12 profile adaptation entries of the 12 NPC archetypes relocated intact to [NPCs - Setting Content](https://github.com/Stormchyld2/cindrix-ttrpg-foundation/blob/405ca00746ccfc2aab7404e0c45537e39bf2e0fa/Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md), each with SHA-256 (recomputed: 12 of 12 match). Undoing the stubs and the two wording edits reproduces `Game Master/NPCs.md` at the base revision exactly (407 of 407 lines).
- Archetype structures, attributes, derived values, skill targets, tiers, generation procedure and the universal deficit rule (Section 5.3) are untouched. The deficit rule now applies where a campaign records a deficit for an archetype; the source game's per-archetype values are archived.
- Seed tables: the Blackbox adventure seeds S-01 to S-06 were already relocated intact under CF-036 (archive entry with SHA-256); rows S-01 to S-06 are present in the archive; the active table keeps its structure and a stub. No further seed content remained in Campaign Management, so no change was needed. The earlier reconstruction check (verify at `35b0c5f`) covered this relocation; it was not re-run against current main because later edits changed those files.
- No replacement archetypes, seeds or mechanics were created. Active links: 0 broken outside Archive.

## Wording edits

Before:

~~~~
- **Profile adaptation.** Archetypes appear in every campaign profile with different roles and gear. A native NPC of the profile has no deficit. An NPC trained in an earlier profile and placed in a later one uses the existing deficit table (Section 5.3): the deficits are listed per archetype below as later-profile points (the source game's SL and DZ values) subtracted from that skill for unfamiliar applications. Only the largest relevant penalty applies to one check.
~~~~

After:

~~~~
- **Profile adaptation.** Archetypes appear in every campaign profile with different roles and gear. A native NPC of the profile has no deficit. An NPC trained in an earlier profile and placed in a later one uses the existing deficit table (Section 5.3): where the campaign records a contextual deficit for an archetype, it is the later-profile points subtracted from that skill for unfamiliar applications. The source game's per-archetype adaptation entries and deficit values (its SL and DZ values) are archived in the [Blackbox reference configuration] (../Archive/Blackbox%20Reference/Configuration/Game%20Master%20Setting%20Content/NPCs%20-%20Setting%20Content.md). Only the largest relevant penalty applies to one check.
~~~~

Before:

~~~~
5. If an NPC trained in a prior profile uses unfamiliar methods of a later profile (reference configuration: BP-trained NPC, SL/DZ methods), apply the **archetype's existing contextual deficit**, never a blanket penalty to native NPCs of the later profile.
~~~~

After:

~~~~
5. If an NPC trained in a prior profile uses unfamiliar methods of a later profile (reference configuration: BP-trained NPC, SL/DZ methods), apply the **archetype's recorded contextual deficit** (none where the campaign records none), never a blanket penalty to native NPCs of the later profile.
~~~~

## Relocated entries

- NPC-01 Civilian: profile adaptation entry: base line 30, SHA-256 `475193b18678447a2be83d94e30273f99df8d66f076c4ef31d370127161c3acd`

- NPC-02 Emergency volunteer: profile adaptation entry: base line 45, SHA-256 `0b6cb4c4c821a16f0a2e6441e78c78aa394b13985d6fb8b89b81a8a7e03f49c5`

- NPC-03 Security guard: profile adaptation entry: base line 60, SHA-256 `a4ada8362f0b9cb62eba0f9d0b6c6c5f84e07de65e00911254d748b900575372`

- NPC-04 Law enforcement officer: profile adaptation entry: base line 75, SHA-256 `58880282ced66e1c030f88bac7548c4c3f1f5a957c33561359a74ca01b3d63c9`

- NPC-05 Technician: profile adaptation entry: base line 90, SHA-256 `d4c9a508d1d1c74fedde8558a96a2e6658521a182cc8f512267f8f5b5818d5cb`

- NPC-06 Tradesperson: profile adaptation entry: base line 105, SHA-256 `7d0ff6707fdcdfd18cb4a9c2aecdb4e0e8acf21f01532fe1e0f016c2d1cf9f2d`

- NPC-07 Medic: profile adaptation entry: base line 120, SHA-256 `25cfa1e230e334f3bcd8a10e1f0fc41be0e7298f68d483c9625cea5ae855e940`

- NPC-08 Community leader: profile adaptation entry: base line 135, SHA-256 `50cb463810bc761e1f4f5e72607e5c57296992c1eb864606955e200e8694ca1d`

- NPC-09 Informant or fixer: profile adaptation entry: base line 150, SHA-256 `5be8323421a965d9501e986dbbd6a51cf10a082a300132ba22accf003e4af617`

- NPC-10 Scavenger: profile adaptation entry: base line 165, SHA-256 `5764da72efc7966b9e3d0c28994dddaf1221f11089c522f278ef99bde11459ad`

- NPC-11 Raider: profile adaptation entry: base line 180, SHA-256 `113cf73d77a683d54984718bd55b15a4f66f29082fa7510853388c3527d955d4`

- NPC-12 Researcher: profile adaptation entry: base line 195, SHA-256 `102f39d5928ad38fc0ed789cf5cf9dab953285e2455241e5904716279364bd53`
