# Printable Forms

```
Aid: Printable character sheet forms | Kind: printable forms (derived)
Audience: Player
Aid revision: CP2-2 (2026-12-25)
This aid is derived. It is not rules authority. The Character Sheet Guide explains every field.
```

These are the player-ready, genre-neutral, monochrome-friendly forms. They carry labels and point-of-use formulas only. Explanations, worked examples and rule references are in the Character Sheet Guide, not here.

## What to print

| Need | Print | Pages (US Letter) |
|---|---|---|
| Every character | `pdf/character-sheet-complete-5-pages.pdf` (or the five `pdf/page-N-*.pdf` files separately) | 5, portrait, one sheet each |
| Only if the campaign uses the module | `Module Sheets/module-*.pdf` (12 forms, choose any) | 1 each, landscape |
| As needed | `Supporting Records/*.pdf` | condition records 4, development ledger and credential record 3, party record 2, fictional dependence record 1, continuation sheets 3 |

The five core pages: 1 Primary Character Sheet, 2 Competencies and Advancement, 3 Equipment and Combat, 4 Finances and Resources, 5 Character Dossier. No module sheet is required for the core character. The fictional dependence record is its own optional form.

Print at 100 percent ("actual size"), not "fit to page". Letter paper, margins off or "none".

## Files

- `*.html`: editable layout masters (one per page or form). Edit the HTML and `sheet.css` / `module.css`, then print to PDF from a Chromium-based browser with "Background graphics" off and the page size taken from the CSS.
- `*.pdf`: print-ready renderings of those masters.
- `character-sheet-complete-5-pages.html`: all five core pages in one document.

## Development masters

The Markdown files in `Characters/Character Sheets/` (Core Sheet Page 1..5, module sheets, Field Map) are development and verification resources. They are not for play. They hold explanatory columns and rule references that are deliberately absent from these forms.

## Verification status

Digital checks only (page count, minimum font, overflow, clipping, field comparison). See `Validation/Release Acceptance/Closing Package 2 Evidence/Character Sheet Print Verification.md`. No physical printing, human usability test or playtest has been performed.
