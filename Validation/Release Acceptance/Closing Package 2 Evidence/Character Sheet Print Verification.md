# Character Sheet Print Verification

```
Aid: Character sheet print verification | Kind: evidence record (derived)
Audience: Development and verification
Aid revision: CP2-2 (2026-12-25)
Scope: Characters/Character Sheets/Printable Forms/
Not independent closure. Digital checks only.
```

## 1. Method

HTML masters plus shared CSS were rendered to PDF with Chromium (playwright, `preferCSSPageSize`). Per form: PDF page count and page size (`pdfinfo`), minimum computed font size and bottom gap to the footer (DOM metrics), clipped-cell count (scrollWidth/scrollHeight against client box), and text positions (`pdftotext -bbox`; smallest word box 10.05 pt on all five core pages, consistent with 9 pt Liberation Sans). PNG renders of the core pages and most module forms were inspected by eye during build. Generator scripts were kept outside the repository.

## 2. Per-form results

| Form | Pages | Page size (pt) | Min font (pt) | Gap to footer (px, all must be ≥ 0) | Clipped cells |
|---|---|---|---|---|---|
| Core, combined PDF | 5 | 612x792 | 9 | see below | 0 |
| Page 1 Primary Character Sheet | 1 | 612x792 | 9 | 6 | 0 |
| Page 2 Competencies and Advancement | 1 | 612x792 | 9 | 12 | 0 |
| Page 3 Equipment and Combat | 1 | 612x792 | 9 | 4 | 0 |
| Page 4 Finances and Resources | 1 | 612x792 | 9 | 10 | 0 |
| Page 5 Character Dossier | 1 | 612x792 | 9 | 4 | 0 |
| 12 module forms (each) | 1 | 792x612 | 9 | 8 | 0 |
| Supplementary condition records | 4 | 792x612 | 9 | 8, 9, 9, 8 | 0 |
| Development ledger and credential record | 3 | 792x612 | 9 | 9, 8, 8 | 0 |
| Party record | 2 | 792x612 | 9 | 8, 8 | 0 |
| Optional fictional dependence record | 1 | 792x612 | 9 | 8 | 0 |
| Continuation sheets | 3 | 792x612 | 9 | 8, 8, 8 | 0 |

The universal sheet is exactly five physical US Letter pages (combined PDF 5 pages; five per-page PDFs of 1 page each). Module forms: abilities/talents/classes, magic and spellcasting, rituals and enchantment, divine and supernatural, psychic abilities, summoning and transformation, alchemy/curses/corruption, technology and augmentation, companions and mounts, species profile, belief/membership/obligations, followers and helpers.

## 3. Field comparison with the development masters (core pages)

Automated pass: the first-column label of every table row in each `Core Sheet Page N` master was compared with the text of the matching printed page (at least 60 percent of significant words present). Unmatched rows were then checked by hand against the page text.

| Page | Master rows | Matched automatically | Unmatched | Resolved by hand (present, different wording or layout) | Deliberate omission or change |
|---|---|---|---|---|---|
| 1 | 63 | 52 | 11 | 8 | 3 |
| 2 | 15 | 13 | 2 | 2 | 0 |
| 3 | 29 | 25 | 4 | 3 | 1 |
| 4 | 16 | 16 | 0 | 0 | 0 |
| 5 | 33 | 24 | 9 | 5 (table headers and scale numerals, not fields; "Treasured possessions" is present) | 4 (see below) |
| Total | 156 | 130 | 26 | 18 | 8 |

Hand-resolved examples: starting/current age is "AGE start ___ now ___"; species is "SPECIES (if used)"; health, stamina and Strained/Pressured thresholds sit in the three-column state box; the stress band note is the Band line; CDR, training slots and career retraining slots are in the CDR block; load, capacity, band and standing combat conditions are in the page 3 capacity block.

**Deliberate omissions and changes (reported, not silent):**
1. Source-reference and "Rule" columns are removed from all pages (owner direction: no source-reference columns). Their content lives in the Field Map and the Guide.
2. Page 1 "Working" column and explanatory notes removed (to the Guide).
3. Page 1 "Carry load class (Advanced and Simulation only)": not repeated on page 1; the ticked band on page 3 is the single record (no redundant state).
4. Page 1 "Luck" row in the master is a non-field (a statement that there is none); not printed.
5. Page 3 row counts are fewer than the master: 6 equipment rows (master 8), 3 weapons, 3 armor, 5 summary rows. The Continuation sheets add rows for the overflow. This is a layout conflict at the 9 pt minimum, not a field removal.
6. Page 3 rule note "Exactly 50, 75 and 100 percent stay in the lower band" is not printed. The Guide must carry it (open item for the Guide).
7. Page 5 history table replaced by the "History" prompt box and a history-or-evidence reference line in the languages block. The Guide must say how to log history.
8. Page 5 prompt-space guidance text removed (writing space instead).

Skill table: 2 columns by 15 rows plus one game-added row per column; all 30 base skill names present.

## 4. Optional forms

Module and supporting forms were built from the corresponding development masters (12 module masters, Supplementary Condition Records, Development Ledger and Credential Record, Party Record). The same table-label comparison was NOT repeated row by row for these forms; only page count, font, fit and clipping were verified (section 2) and the layouts were viewed for most forms (magic, species, belief, condition records, party record). Technology and some other forms were rendered but not individually inspected by eye. Field comparison for optional forms remains open.

## 5. Limits and open items

- No physical print was made. Printer margins, paper feed, toner, writing and erasing space, and real handwriting fit are untested.
- No human usability or playtest session was run. Whether the forms are "clean and uncluttered" is a judgment not yet made by a person.
- Fonts are Liberation Sans (fallback for Helvetica/Arial). A different renderer or font may change fit; gaps are 4 to 12 px on core pages, so page 3 and page 5 (4 px) have little tolerance.
- Module and supporting forms are US Letter landscape; the owner directive named only the portrait five-page sheet. This is a layout choice to confirm.
- Monochrome: forms use black ink on white by design. No ink-coverage or grayscale measurement was run.
- Row-count reductions on page 3 and the omitted notes need owner awareness; the Guide must cover them.
- Verification here is by the building session and is not independent closure.

## 6. Review and finishing pass (fork S1b, same day)

Every page of the five core pages, the 12 module sheets and the supporting records was rendered (pdftoppm, 90 dpi) and looked at. No clipping, overlap or missing writing space was found; the core page 3 and page 5 footer tolerance noted in section 5 improved after prose was removed.

**Removed to meet the owner directive (no lengthy mechanical explanations, no explanation prose on working forms).** All substance is in the Character Sheet Guide (checked by search in the guide files):
- Page 1: "Effective = Base + Modifier" note (no Effective field is printed or implied); "Minimum eligible rest" line (guide 10).
- Page 3: "Over 200% of C'" movement rule line (guide 03); the load-class table with checkboxes stays as a point-of-use field.
- Page 5: "Ceiling on uncertain feasible checks" table line (guide 05); the personality-trait lines shortened to fit one line.
- Supplementary condition records: minimum eligible rest, stress outcome, recovery and group-days-of-supply notes, and the B = max(0, D - 0.25 x R) conversion formula text (guide 10); the fields for method change and conversion stay.
- Development ledger: ledger and language-modality notes (guide 11). Belief sheet and Followers sheet explanatory lines (guide 09).
No field was removed: the field comparison in section 3 is unchanged (156 master rows; 130 automatic matches, 18 by hand, 8 deliberate changes as listed).

**Skills rows.** Pages 1 print the 30 skills of the Foundation general skill library (Skills section 2, owner-recommended retention; "each game selects the applicable skills") plus one blank write-in row per column. The names come from the Foundation library, not game content. Because a game selects its own subset, a derived game may need to strike or replace rows; this is a layout dependency to confirm (finding below).

**Re-run checks (Chromium, computed style over every text node).** All 23 HTML masters: minimum font 9.0 pt; 0 clipped cells; 0 pages with overflow. Core combined PDF 5 pages 612 x 792 pt; per-page PDFs 1 page each; 12 module sheets 1 page each at 792 x 612 pt; supplementary condition records 4 pages; development ledger 3; party record 2; optional fictional dependence record 1; continuation sheets 3. PDFs regenerated from the edited masters.

**Remaining compromises and items for an owner decision.**
1. Page 3 has fewer equipment, weapon and armor rows than the master (see section 3, item 5): a layout conflict at the 9 pt minimum, not a field removal; continuation sheets add rows.
2. Module sheets and supporting records are US Letter landscape; the directive specified portrait only for the five-page sheet. Confirm orientation.
3. The Character Creation Worksheet has no printable form (development master only).
4. Skills library rows (above): confirm that the full 30-skill library printed by default is acceptable or whether blank write-in rows only are preferred.
5. Physical printing, handwriting space, readability and human usability remain untested.

## 7. Owner decisions on the open layout questions (2026-12-25, CF-307)

| Question raised above or by verification | Owner decision |
|---|---|
| 9 pt working minimum versus the 10 pt of the Production Standard (a 10 pt test copy clips cells on pages 1, 2, 3 and 5) | **9 pt is the provisional working minimum for character sheets**, subject to physical readability and usability testing; the conflict is resolved as a provisional decision, not as a validated size. The Production Standard section 6 and section 8 are updated |
| Fewer equipment, weapon and armor rows on page 3 than the master | Retained: no approved field removed, no additional mandatory core page; continuation sheets add rows |
| Orientation: core pages portrait; module sheets; supporting records | Core five pages portrait retained; module sheets landscape retained; supporting records either orientation as practical |
| Default skill rows on page 1 | All 30 Foundation general skills print by default; derived games may customize applicable skill lists without redesigning the sheet |
| Character Creation Worksheet | Printable form built (3 working pages plus an instructions page): [Character Creation Worksheet Verification](Character%20Creation%20Worksheet%20Verification.md) |

Digital checks above remain digital only. Physical readability and usability testing of the 9 pt minimum is still outstanding.

## CF-308 — targeted primary-sheet revision

Forensics and Animal Husbandry now print PER; Leadership prints WIL. Both affected HTML masters were updated. The original PDF vector text streams were revised using their embedded glyphs, preserving all other layout and content; a 2× raster difference confirmed changes only within those three cells, with combined pages 2–5 pixel-identical. Both PDFs remained US Letter, one and five pages respectively; text extraction and page-1 visual review confirmed the three labels. SHA-256: standalone `08a3a6b04ed7d5fd8eb7b9258a0c0a9ca38b385c8a278dc35ef20aa2fbe61a54`; combined `f658d6e49edadb968dfba7db93281697e79e784f28d499a6aeae69ac9252051d`. Physical validation remains outstanding.

## CF-316 — paper-first maintenance (2026-12-31)

Page 1 single-source derived values/current state and page 3 final-only carrying-capacity rounding/exact optional weight boundaries synchronized in the Markdown, HTML and PDF artifacts. The installed Chromium launcher lacked its browser binary, so the affected PDF pages were edited directly using PyMuPDF, not regenerated from HTML. Digital visual review of affected areas; standalone PDF pages remain 1 page each and combined PDF 5 pages; unchanged combined pages 2, 4 and 5 are pixel-identical to the parent, and pages 1 and 3 match their revised standalone versions. SHA-256: Page 1 `00ff018d614855e5731b21cdcb0ecc38707e7979e5e50c3a44ef79a324ad3dd9`; Page 3 `73a813dceba04b678df7afcd9cc5d272e35be8b7a9da36a876194cfd218ee981`; combined `a57260195df17f768476b28f146285e609b26ece2b3b6751c20185d6b82343e2`. No new mandatory page or independent field removed. Fresh HTML print rendering, independent verification and physical readability/usability are outstanding.
