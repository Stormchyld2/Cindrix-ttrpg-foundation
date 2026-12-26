# Configuration Note: A4

| Field | Value |
|---|---|
| Paper size | A4 landscape, 297 x 210 mm (11.69 x 8.27 in) |
| Margins | 0.5 in (proposed) |
| Resulting content box | about 10.69 x 7.27 in |
| Status | NOT PRODUCED, NOT TESTED |

The inserts are authored for a 10 x 7.5 in content box (US Letter landscape, 0.5 in margins). An A4 landscape page with 0.5 in margins is wider (10.69 in) but shorter (7.27 in) than that box. Printing the Letter files on A4 at 100% may therefore push content to a second page. The files record this as a limitation: no A4 version exists, and the content is not changed by a paper-size change. An A4 build requires re-flowing each sheet to the 7.27 in height and re-running the overflow checks; that was not done in Closing Package 2. Do not scale to fit: shrinking below the 9 pt minimum is not allowed (see [Print Instructions](../PRINT-INSTRUCTIONS.md)).
