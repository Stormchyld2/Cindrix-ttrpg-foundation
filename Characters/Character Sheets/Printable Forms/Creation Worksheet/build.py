import os
here=os.path.dirname(os.path.abspath(__file__))
H='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s</title><link rel="stylesheet" href="worksheet.css"></head><body class="ws">'
def page(n,m,title,body,extra=""):
    return f'<section class="page"><div class="pbody"><div class="titlebar"><h1>{title}</h1><span class="pg">Page {n} of {m}</span></div>{body}<div class="foot"><span>Character Creation Worksheet · creation resource, not a session page · Rules revision date: ____-__-__</span><span>Page {n} of {m}</span></div></div></section>'
def cells(n,cls=""): return "".join(f'<td></td>' for _ in range(n))
def rows(n,c,h="r15"): return "".join(f'<tr class="{h}">{cells(c)}</tr>' for _ in range(n))
BX='<span class="box"></span>'
ATT=["STR","CON","DEX","INT","PER","WIL","PRE"]
def attr_table():
    th="".join(f"<th>{a}</th>" for a in ATT)
    def r(label,tot,cl="r17"): return f'<tr class="{cl}"><td class="l">{label}</td>{cells(7)}<td>{tot}</td></tr>'
    return (f'<table><colgroup><col style="width:30%">'+"<col style='width:8%'>"*7+f'<col style="width:14%"></colgroup><tr><th>Step</th>{th}<th>Total</th></tr>'
      + r("Point allocation only: start","210")
      + r("Point allocation only: reclaimed (up to 15 each)","")
      + r("Point allocation only: spent","135 + reclaimed")
      + r("Generated score (every method)","345")
      + r("Primary occupation award (stage 03 primary row)","5")
      + r("Species change (species module only; sums to 0)","0 net")
      + r("Age trade (0 to 5 points)","0 net")
      + r("<b>Final Base</b> (copy to sheet page 1)","350")
      + '</table>')
p1=(
 '<p class="lead">Stage headers follow Character Creation 7.1.2. Fuller instructions: separate Instructions page and the Character Sheet Guide. Entries marked <span class="tag">CAMPAIGN</span> are set by the campaign configuration: leave blank until the GM states them.</p>'
 '<div class="sec">Stage 01 · Campaign and rules <small>(7.1.3)</small></div>'
 '<table class="r17"><colgroup><col style="width:45%"><col></colgroup>'
 '<tr><td class="l">Character / player</td><td></td></tr>'
 '<tr><td class="l">Campaign and profile; origin profile if different</td><td></td></tr>'
 '<tr><td class="l">Rules revision date (copy from Character Creation 7.1.16), YYYY-MM-DD</td><td></td></tr>'
 '<tr><td class="l">Optional modules enabled; tracking mode</td><td></td></tr>'
 '<tr><td class="l">Campaign limits and starting-resource entry <span class="tag">CAMPAIGN</span></td><td></td></tr>'
 '<tr><td class="l">Exceptions to creation the GM has approved for this campaign</td><td></td></tr></table>'
 '<div class="sec">Stage 02 · Character concept <small>(7.1.4; narrative grants no mechanical benefit)</small></div>'
 '<table class="r21"><colgroup><col style="width:30%"><col></colgroup>'
 '<tr><td class="l">Identity, age, education</td><td></td></tr>'
 '<tr><td class="l">Previous occupation and experience</td><td></td></tr>'
 '<tr><td class="l">Interests, motivations, relationships</td><td></td></tr>'
 '<tr><td class="l">Intended role; limitations</td><td></td></tr></table>'
 '<div class="sec">Stage 03 · Primary and secondary backgrounds <small>(7.1.6; chosen before attributes)</small></div>'
 '<table class="r17"><colgroup><col style="width:45%"><col></colgroup>'
 '<tr><td class="l">Primary occupation and O-ID (custom primary: GM-approved reference O-ID and rationale)</td><td></td></tr>'
 '<tr><td class="l">Secondary background 1 (history; permitted ones only)</td><td></td></tr>'
 '<tr><td class="l">Secondary background 2</td><td></td></tr>'
 '<tr><td class="l">Species (species module only) and profile ID</td><td></td></tr></table>'
 '<div class="sec">Stage 04 · Attributes <small>(7.1.5; one method only: do not combine)</small></div>'
 f'<div class="note">Method: {BX} Point allocation &nbsp; {BX} Standard Array &nbsp; {BX} Random generation &nbsp;·&nbsp; Starting age ______ &nbsp; {BX} Primary award applied once</div>'
 + attr_table() +
 '<div class="note">Standard Array, each value once: '+" ".join(f'{BX} {v}' for v in (65,60,55,50,45,40,30))+' &nbsp; Leave point rows blank for Array and Random; enter assigned values as the generated score.</div>'
 '<table class="r15"><colgroup><col style="width:12%"><col style="width:10%"><col style="width:10%"><col style="width:22%"><col style="width:12%"><col style="width:22%"><col style="width:12%"></colgroup>'
 '<tr><th>Random</th><th>D20 A</th><th>D20 B</th><th>First (A + B + 30)</th><th>Attribute</th><th>Partner (100 − first)</th><th>Attribute</th></tr>'
 '<tr><td>Pair 1</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Pair 2</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Pair 3</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Fixed</td><td>—</td><td>—</td><td>45</td><td></td><td>—</td><td>—</td></tr></table>'
 f'<div class="note"><b>Age trade</b> (one, only for the starting-age band): from ______ to ______, ____ points. &nbsp; <b>Species</b> (only if on): profile limits {BX} change sums to zero {BX} limits rechecked after the trade.</div>'
)
p2=(
 '<div class="sec">Stage 05 · Derived statistics <small>(7.1.12; record inputs and results on sheet page 1)</small></div>'
 f'<div class="note">{BX} Derived statistics calculated from final Base and recorded on sheet page 1 with their inputs &nbsp; {BX} Rechecked after any attribute change</div>'
 '<div class="sec">Stage 06 · Skill bases and occupational skill points <small>(7.1.7)</small></div>'
 '<div class="note">Skill base = floor(governing Base ÷ 2). Occupational points total ______ (100 across primary and secondaries; at most 30 per skill combined). Per-skill points go in the Occ. column on sheet page 1.</div>'
 '<table class="r15"><colgroup><col style="width:24%"><col style="width:12%"><col style="width:12%"><col style="width:12%"><col style="width:12%"><col></colgroup>'
 '<tr><th>Source</th><th>Skill 1</th><th>Skill 2</th><th>Skill 3</th><th>Points</th><th>Notes (grants and O-ID)</th></tr>'
 '<tr><td>Primary occupation</td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Secondary 1 (+10 / +5 / +5)</td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Secondary 2 (+10 / +5 / +5)</td><td></td><td></td><td></td><td></td><td></td></tr>'
 '<tr><td>Redistributed for the +30 cap</td><td></td><td></td><td></td><td></td><td></td></tr></table>'
 '<table class="r15"><colgroup><col style="width:36%"><col></colgroup>'
 '<tr><td class="l">Alternative skill, if any (one at most): slot replaced</td><td></td></tr>'
 '<tr><td class="l">Listed alternative; points; occupational relevance; GM approval</td><td></td></tr></table>'
 '<div class="sec">Stage 07 · Personal skill points <small>(7.1.8)</small></div>'
 '<div class="note">Personal points <span class="tag">CAMPAIGN</span> ______ (profile-supplied; the authoritative worksheet records 100). At most 20 per skill; one skill to 25 at age 50 or over. Skill ceiling at creation 85.</div>'
 '<table class="r19"><colgroup><col style="width:19%"><col style="width:6%"><col style="width:6%"><col style="width:6%"><col style="width:7%"><col style="width:19%"><col style="width:6%"><col style="width:6%"><col style="width:6%"><col style="width:7%"></colgroup>'
 '<tr><th>Skill</th><th>Base</th><th>Occ.</th><th>Pers.</th><th>Final</th><th>Skill</th><th>Base</th><th>Occ.</th><th>Pers.</th><th>Final</th></tr>'
 + rows(8,10,"r19") + '</table>'
 '<div class="note">Personal points spent ______ · every Final is 85 or less · none of your Occ. + Pers. exceeds the stated limits.</div>'
 '<div class="sec">Stage 08 · Competencies <small>(7.1.9; granted and purchased)</small></div>'
 '<div class="note">Personal competency budget <span class="tag">CAMPAIGN</span> ______ · spent ______ · CDR total ______</div>'
 '<table class="r17"><colgroup><col style="width:24%"><col style="width:16%"><col style="width:8%"><col><col style="width:10%"></colgroup>'
 '<tr><th>ID or label</th><th>Source (grant or purchase)</th><th>Level</th><th>Prerequisite or qualification evidence</th><th>Pts</th></tr>'
 + rows(6,5,"r19") + '</table>'
 '<div class="sec">Stage 09 · Specializations and qualifications <small>(7.1.10)</small></div>'
 '<table class="r17"><colgroup><col style="width:30%"><col style="width:22%"><col></colgroup>'
 '<tr><th>Specialization or qualification</th><th>Parent skill or competency</th><th>Eligibility and limit checked</th></tr>' + rows(3,3,"r17") + '</table>'
)
p3=(
 '<div class="sec">Stages 10 and 11 · Personal history and occupational advantage <small>(7.1.11)</small></div>'
 '<table class="r19"><colgroup><col style="width:30%"><col></colgroup>'
 '<tr><td class="l">Education, experience, relationships (as written on sheet page 5)</td><td></td></tr>'
 '<tr><td class="l">Contacts, references, institutional associations and their actual availability</td><td></td></tr>'
 '<tr><td class="l">Primary advantage (one only) and its verification</td><td></td></tr></table>'
 '<div class="sec">Stage 12 · Starting resources <small>(7.1.13; kits are never deducted; no free assets)</small></div>'
 '<table class="r17"><colgroup><col style="width:40%"><col></colgroup>'
 '<tr><td class="l">Starting funds for the origin profile <span class="tag">CAMPAIGN</span> (enter once; cash and bank split where the profile has both)</td><td></td></tr>'
 '<tr><td class="l">Kit received; anything not personally owned, with access terms (borrowed, institutional, shared)</td><td></td></tr>'
 '<tr><td class="l">Starting assets and how each was acquired (funds, F18B financing, or configuration entry)</td><td></td></tr>'
 '<tr><td class="l">Debts and obligations; documented active employment if financing is used</td><td></td></tr></table>'
 '<div class="sec">Transition history <small>(only for a character who starts after their origin profile)</small></div>'
 '<table class="r23"><colgroup><col style="width:22%"><col style="width:30%"><col style="width:30%"><col></colgroup>'
 '<tr><th>Transition and dates</th><th>Development plan and resources</th><th>Credited milestones, levels, checks</th><th>GM acceptance</th></tr>' + rows(2,4,"r23") + '</table>'
 '<div class="sec">Stage 13 · Validation <small>(7.1.14 and F07.10; check in this order)</small></div>'
 '<table class="r15"><colgroup><col style="width:40%"><col style="width:7%"><col style="width:9%"><col></colgroup>'
 '<tr><th>Check</th><th>Pass</th><th>Class</th><th>Finding and correction</th></tr>'
 + "".join(f'<tr><td class="l">{c}</td><td>{BX}</td><td></td><td></td></tr>' for c in [
  "Ruleset and campaign","Identifiers (occupation, competency, equipment)","Primary and secondary backgrounds",
  "Attribute ledger and limits (15 plus award through 80; 350)","Derived statistics","Skill bases (half the Base, rounded down)",
  "Occupational and personal allocations (ceiling 85)","Competency grants and purchases","Specializations and qualifications",
  "Resources","Background claims","Exceptions"]) + '</table>'
 '<div class="note">Class: E error (blocks finalization) · W warning (resolve or authorized exception) · I informational.</div>'
 '<table class="r15"><colgroup><col style="width:45%"><col style="width:30%"><col></colgroup><tr><th>Authorized exception</th><th>Rule affected</th><th>GM and date</th></tr>'+rows(2,3)+'</table>'
 '<div class="sec">Stage 14 · Finalization <small>(7.1.16)</small></div>'
 f'<div class="note">Outcome: {BX} Finalized (no unresolved errors) &nbsp; {BX} Draft &nbsp;·&nbsp; Date ________ &nbsp; Player ____________ &nbsp; GM ____________</div>'
)
ins=(
 '<p class="lead">This page explains the worksheet. It is not rules authority: the rules named below govern. The worksheet is a creation resource kept with the character; the five-page sheet remains the record of current values. Nothing here is a session page.</p>'
 '<div class="sec">Order of work <small>(Character Creation 7.1.2; cite as stage NN)</small></div>'
 '<table class="wrap"><colgroup><col style="width:6%"><col style="width:20%"><col style="width:10%"><col></colgroup><tr><th>Stage</th><th>What</th><th>Rule</th><th>Do this</th></tr>'
 '<tr><td>01</td><td class="l">Campaign configuration</td><td>7.1.3</td><td class="l">Get the campaign limits and any starting-resource entry from the GM before allocating anything. Copy the rules revision date from 7.1.16.</td></tr>'
 '<tr><td>02</td><td class="l">Concept</td><td>7.1.4</td><td class="l">Describe who the character is. History grants nothing mechanical unless a creation rule says so.</td></tr>'
 '<tr><td>03</td><td class="l">Backgrounds</td><td>7.1.6</td><td class="l">Choose primary and permitted secondary backgrounds before attributes. A custom primary needs one GM-approved closest O-ID, used only for the attribute row.</td></tr>'
 '<tr><td>04</td><td class="l">Attributes</td><td>7.1.5, F07.2</td><td class="l">One method. Scores must total 345; add the primary row (+5) for 350. Limits: 15 plus the award through 80. Species change (if on) comes after the award and before any age trade; both sum to zero. Recheck limits after each.</td></tr>'
 '<tr><td>05</td><td class="l">Derived statistics</td><td>7.1.12</td><td class="l">Calculate from Base with the formulas printed on sheet page 1; never assign them. Recalculate after any attribute change.</td></tr>'
 '<tr><td>06</td><td class="l">Occupational skills</td><td>7.1.7</td><td class="l">Skill base = floor(governing Base ÷ 2). Apply mandatory occupational points (100 total, at most 30 per skill combined) before personal points. One listed alternative at most, with relevance and GM approval.</td></tr>'
 '<tr><td>07</td><td class="l">Personal skills</td><td>7.1.8</td><td class="l">Spend the campaign-configured pool; at most 20 per skill (25 in one skill at age 50 or over); no skill above 85 at creation.</td></tr>'
 '<tr><td>08–09</td><td class="l">Competencies, specializations</td><td>7.1.9, 7.1.10</td><td class="l">Check prerequisites and evidence for each grant and purchase; a title alone is not competence. Specializations only within eligibility and scope.</td></tr>'
 '<tr><td>10–11</td><td class="l">History and advantage</td><td>7.1.11</td><td class="l">One primary advantage; secondaries add none; no advantage gives guaranteed success, rerolls, combat bonuses or free resources.</td></tr>'
 '<tr><td>12</td><td class="l">Starting resources</td><td>7.1.13</td><td class="l">Funds come from the campaign profile. A starting asset is paid from funds, financed under F18B, or listed in a configuration entry. Kits are not deducted. Experience does not imply owning equipment.</td></tr>'
 '<tr><td>13</td><td class="l">Validation</td><td>7.1.14, F07.10</td><td class="l">Check in the printed order. Errors block finalization; warnings need resolution or an authorized exception; informational notes do not block. Keep invalid choices as draft, do not delete them.</td></tr>'
 '<tr><td>14</td><td class="l">Finalization</td><td>7.1.16</td><td class="l">Only with no unresolved errors. Ruleset version, validation results and exceptions are recorded on this worksheet, not the primary sheet.</td></tr></table>'
 '<div class="sec">Revising an earlier choice <small>(7.1.15)</small></div>'
 '<p class="lead">Campaign configuration: recheck everything. Attributes: prerequisites and derived statistics. Occupation: grants, alternatives, advantages. Skills: dependent competencies and specializations. Competencies: dependent applications. History: qualifications. Resources: limits and availability. Mark invalidated choices explicitly; refunds follow the established rules.</p>'
 '<div class="sec">Where things go</div>'
 '<p class="lead">Final Base, derived statistics, skills and competencies go on the character sheet (pages 1 and 2); equipment and funds on pages 3 and 4; personal dossier on page 5; languages and starting age and trade on the sheet as its fields direct. Optional, module-specific and campaign-configured elements are only filled in when the campaign uses them. Full explanations: the Character Sheet Guide (guide 11, Character Creation Worksheet).</p>'
 '<div class="sec">Rules <small>(controlling)</small></div>'
 '<p class="lead">Character Creation 7.1.2 to 7.1.16, F07.10 and F07A section 2.4 (starting age bands); Attributes (F07.2 methods and limits); Occupational Attribute Development (primary award); Species and Physiology section 5 (species module).</p>'
)
pages=[("Creation Worksheet · Part 1",p1),("Creation Worksheet · Part 2",p2),("Creation Worksheet · Part 3",p3)]
names=["creation-worksheet-1-stages-01-to-04","creation-worksheet-2-stages-05-to-09","creation-worksheet-3-stages-10-to-14"]
allh=H%"Character Creation Worksheet"
for i,(t,b) in enumerate(pages):
    s=page(i+1,3,t,b)
    open(f"{here}/{names[i]}.html","w").write(H%t+s+"</body></html>")
    allh+=s
open(f"{here}/creation-worksheet-complete.html","w").write(allh+"</body></html>")
s=page(1,1,"Creation Worksheet · Instructions",ins)
open(f"{here}/creation-worksheet-instructions.html","w").write(H%"Creation Worksheet Instructions"+s+"</body></html>")
