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
