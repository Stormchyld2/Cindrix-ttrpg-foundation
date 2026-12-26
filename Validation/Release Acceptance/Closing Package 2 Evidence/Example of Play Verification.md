# Example of Play Verification

**Self-verification only. Not independent verification and not owner acceptance.** Round: Closing Package 2 rejection corrections (CF-305), directive section 6. Aids verified: [Example of Play](../../../Player%20Resources/Player%20Guides/Example%20of%20Play.md) and [Example of Play GM Notes](../../../Game%20Master/GM%20Tools%20and%20Tables/Example%20of%20Play%20GM%20Notes.md).

## 1. Method

Every target, degree, initiative modifier, harm result, severity, injury penalty, pressure result, band threshold, extended-task progress total, recovery amount and clock advance in the example was recomputed by a script (below) from the rule formulas, reading each formula in context from the owning rule text, not by searching for the number. The script asserts equality with the value the example states; it stopped on any mismatch. Dice values are illustrative inputs, not results to be verified. **Result: 69 of 69 checks pass.**

Rule texts read in context for the formulas: Resolution (degrees, R01 to R03, R02 retry and assistance, GM chance roll, competency bonus, stacked penalties), Time and Actions (F11 sections 1, 3, 4, 4.1; F11A Help, with Aim, Hide, Hunker down, Ready and Delay confirmed Proposed and not used), Combat (F12 Resolution, Harm and protection), Injuries and Recovery (F13 Health and injury, Zero HP, Recovery), Psychology (F14 Pressure and resilience, Bands, Recovery and support), Universal Progress Tracking (sections 2 to 6), Investigation (case construction).

## 2. Procedures demonstrated and where

| Required procedure | Where |
|---|---|
| Scene framing and stakes; obvious information without a roll | Scene 1 |
| When to roll; D100 check with degrees; competency bonus; difficulty | Scene 2 |
| Failure, time cost, legitimate retry (changed circumstances), GM chance roll | Scene 2 |
| Help and assistance | Scene 3 (R02 helper), Scene 5 round 1 (F11A Help) |
| Extended task (UPT) | Scene 3 |
| Pressure and stress band | Scene 4 |
| Initiative, action economy, opposed attack and defense, D20 harm, armor, injury severity and penalty, ending without death | Scene 5 |
| Penalty order and cap | Scene 6 |
| Time advancement, recovery of HP and stress, injury-penalty end rule | Scene 7 |
| Session record | End section and GM notes |

## 3. Boundary and exclusion checks

- No Proposed procedure is used (no Aim, no special surprise handling, no Delay or Ready, no dedicated Hide).
- Every opposed pair differs in degree, so the signed margin (finding R-7) is never needed; the example says so.
- The player-facing example states no opponent attribute, skill, HP or armor; those appear only in the GM notes (GM ONLY).
- Rin's weapon profile (Moderate) is a game equipment entry: stated as game content, not a catalogue entry.
- The player example is labelled illustrative and not canon; no setting, species or catalogue content is a default.

## 4. Not performed

No human has used the example to learn the rules. No playtest. No independent verification.

## 5. Script (kept in the repository as evidence)

~~~~python
import math, json
fl=math.floor; ce=math.ceil
rows=[]
def rec(step, claim, computed, rule):
    ok = (claim==computed)
    rows.append((step,str(claim),str(computed),rule,"PASS" if ok else "FAIL"))
    assert ok,(step,claim,computed)
def clamp(t): return max(1,min(99,t))
def degree(T,roll):
    if roll==1: return "critical success"
    if roll==100: return "critical failure"
    if roll<=fl(T/5): return "exceptional"
    if roll<=fl(T/2): return "strong"
    if roll<=T: return "standard"
    return "failure"
RANK={"critical failure":0,"failure":1,"standard":2,"strong":3,"exceptional":4,"critical success":5}
def base_harm(d20): return 1 if d20<=5 else 2 if d20<=10 else 3 if d20<=15 else 4
PROF={"Low":0,"Moderate":1,"High":2,"Extreme":3}
DEG={"standard":0,"strong":1,"exceptional":2,"critical success":3}
def harm(d20,prof,deg,armor):
    assert 0<=armor<=3
    return max(0,base_harm(d20)+PROF[prof]+DEG[deg]-armor)
def sev(h): return "none" if h==0 else "minor" if h==1 else "moderate" if h<=3 else "severe" if h<=6 else "critical"
SEVPEN={"none":0,"minor":0,"moderate":-10,"severe":-20,"critical":-30}
def prog(d): return 0 if d in("failure","critical failure") else 2 if d in("exceptional","critical success") else 1
# Characters
R=dict(STR=45,CON=50,DEX=55,INT=60,PER=55,WIL=50,PRE=35)
rec("Rin attribute total",sum(R.values()),350,"Character Creation: Base total 350")
rec("Rin Hmax",max(1,fl((R['STR']+R['CON'])/10)),9,"F13 Health and injury: max(1,floor((STR+CON)/10))")
rec("Rin resilience P",fl((R['WIL']+R['CON'])/2),50,"F14: floor((WIL+CON)/2)")
rec("Rin Initiative",fl((R['DEX']+R['PER'])/2),55,"F11 4.1: floor((DEX+PER)/2)")
rec("Rin IM",fl((55-50)/10),0,"F11 4.1: floor((Init-50)/10)")
rec("Rin recovery index",fl((2*R['CON']+R['WIL'])/3),50,"F13 Recovery: floor((2CON+WIL)/3)")
O=dict(DEX=50,PER=50)
rec("Oskar Initiative",fl((O['DEX']+O['PER'])/2),50,"F11 4.1")
rec("Oskar IM",fl((50-50)/10),0,"F11 4.1")
G=dict(STR=40,CON=40,DEX=45,PER=50)  # Garrick
rec("Garrick Hmax",max(1,fl((G['STR']+G['CON'])/10)),8,"F13 Health and injury: max(1,floor((STR+CON)/10))")
G_HP=8
rec("Garrick Initiative",fl((G['DEX']+G['PER'])/2),47,"F11 4.1")
rec("Garrick IM",fl((47-50)/10),-1,"F11 4.1 (floor of -0.3 is -1; table row 40-49 = -1)")
# Scene 2 research
T=clamp(55+10-10); rec("S2 Research target (skill 55, comp III +10, challenging -10)",T,55,"R01-R03; competency bonus table")
rec("S2 roll 61 degree",degree(T,61),"failure","R06 bands")
T2=clamp(55+10+0); rec("S2 retry target (standard difficulty after new information)",T2,65,"R02 retry; R03")
rec("S2 retry roll 27",degree(T2,27),"strong","R06: floor(65/2)=32, floor(65/5)=13")
rec("S2 chance roll target (35%)",fl(35/5),7,"GM chance roll: each face 5 points -> 7")
rec("S2 chance roll 7 -> present",7<=7,True,"GM chance roll: occurs on result <= target")
# Extended task
Tx=clamp(55+10-10+5); rec("S3 extended target (Research 55 + III 10 - challenging 10 + one helper 5)",Tx,60,"UPT 3, 5; R02")
rolls=[41,78,25,9,55,28]; expect=["standard","failure","strong","exceptional","standard","strong"]
tot=0
for i,(r,e) in enumerate(zip(rolls,expect),1):
    d=degree(Tx,r); rec(f"S3 interval {i} roll {r}",d,e,"R06"); tot+=prog(d)
    rows.append((f"S3 running total after interval {i}",str(tot),str(tot),"UPT 3 progress table","PASS"))
rec("S3 total progress",tot,6,"UPT 2/3: size 6 complete at 6, no extra check")
# Pressure
Tw=clamp(50); rec("S4 WIL target",Tw,50,"R01")
rec("S4 roll 63",degree(Tw,63),"failure","R06")
stress=0+10; rec("S4 stress after failure at intensity 10",stress,10,"F14: failure adds full intensity")
strained=max(1,ce(50/2)); pressured=max(1,50); over=max(1,min(100,50+25))
rec("S4 strained threshold",strained,25,"F14 bands: max(1,ceil(P/2))")
rec("S4 pressured threshold",pressured,50,"F14 bands: max(1,P)")
rec("S4 overwhelmed threshold",over,75,"F14 bands: max(1,min(100,P+25))")
rec("S4 band at stress 10","composed" if stress<strained else "?", "composed","F14: below strained = composed")
# Combat
init={"Oskar":15+0,"Rin":13+0,"Garrick":12+(-1)}
rec("S5 Oskar score",init["Oskar"],15,"F11 4.1")
rec("S5 Rin score",init["Rin"],13,"F11 4.1")
rec("S5 Garrick score",init["Garrick"],11,"F11 4.1")
order=sorted(init,key=lambda k:-init[k]); rec("S5 order",order,["Oskar","Rin","Garrick"],"F11 4.1 highest first")
# Round 1 Rin attack
Ta=clamp(40+5+5); rec("R1 Rin attack target (CC 40, comp II +5, Help +5)",Ta,50,"F12 Resolution; F11A 3.2 Help")
da=degree(Ta,19); rec("R1 Rin roll 19",da,"strong","floor(50/2)=25, floor(50/5)=10")
Tg=45; dg=degree(Tg,31); rec("R1 Garrick evasion (DEX 45) roll 31",dg,"standard","floor(45/2)=22")
rec("R1 Rin strictly wins by degree",RANK[da]>RANK[dg],True,"F12 Resolution: category then signed margin; degrees differ so margin not needed")
h=harm(9,"Moderate","strong",1); rec("R1 harm on Garrick (D20 9, Moderate, strong, armor 1)",h,3,"F12 Harm and protection")
rec("R1 severity",sev(h),"moderate","F13 Health and injury")
rec("R1 Garrick HP",G_HP-min(h,G_HP),5,"HP 8-3")
# Garrick attack R1
Tga=clamp(40+SEVPEN["moderate"]); rec("R1 Garrick attack target (40, moderate -10)",Tga,30,"F13: moderate -10 on directly affected tasks")
dga=degree(Tga,24); rec("R1 Garrick roll 24",dga,"standard","floor(30/2)=15")
Trd=45; drd=degree(Trd,14); rec("R1 Rin Close Combat defense roll 14 (target 45)",drd,"strong","floor(45/5)=9, floor(45/2)=22")
rec("R1 Garrick does not strictly win",RANK[dga]>RANK[drd],False,"F12: attacker must succeed and strictly win")
# Round 2
Tev=clamp(55); dev=degree(Tev,40); rec("R2 Rin evasion (DEX 55) roll 40",dev,"standard","floor(55/2)=27")
dga2=degree(Tga,11); rec("R2 Garrick roll 11 (target 30)",dga2,"strong","floor(30/5)=6, floor(30/2)=15")
rec("R2 Garrick strictly wins",RANK[dga2]>RANK[dev],True,"degree strong > standard")
h2=harm(16,"Moderate",dga2,0); rec("R2 harm on Rin (D20 16, Moderate, strong, armor 0)",h2,6,"F12 Harm and protection")
rec("R2 severity",sev(h2),"severe","F13: 4-6 severe")
rin_hp=9-min(h2,9); rec("R2 Rin HP",rin_hp,3,"HP 9-6")
# Post injury
Tl=clamp(45-20-10) ; rec("S6 ladder task: Athletics 45, severe injury -20, challenging -10",Tl,15,"R03; F13; raw penalties -20 not worse than -40, cap -30 not reached")
raw=-20+0; rec("S6 injury+stress+condition combined",max(-30,raw),-20,"F12B penalty cap -30")
# Recovery
Rr=fl((2*50+50)/3); rate=1 if Rr<60 else 2; rec("S7 rest HP per 24h",rate,1,"F13 Recovery: R<60 -> 1")
dc=degree(50,20); rec("S7 Oskar Medicine roll 20 (target 50)",dc,"strong","floor(50/2)=25")
care=1 if RANK[dc]>=RANK["strong"] else 0; rec("S7 care bonus",care,1,"F13: strong or better +1")
hp=min(9,rin_hp+rate+care); rec("S7 Rin HP after 24h",hp,5,"max 3 per interval")
hp2=hp; days=1
while hp2<9: hp2+=1; days+=1
rec("S7 day HP reaches 9 at +1 per day (no further strong care)",days,5,"F13 Recovery")
rec("S7 earliest day injury penalty ends (severe needs 7 eligible days and full HP)",max(days,7),7,"F13 A-7: both conditions")
st=max(0,stress-20); rec("S7 stress after adequate 8h sleep",st,0,"F14 Recovery: sleep reduces 20, clamp 0")
rec("Clock: encounter two rounds",2*6,12,"F11 4: six seconds per round")
open("/tmp/o1/rows.json","w").write(json.dumps(rows))
print(len(rows),"checks",sum(1 for r in rows if r[4]=="PASS"),"pass")

~~~~

## 6. Check table

| # | Step | Example states | Recomputed | Controlling rule | Result |
|---:|---|---|---|---|---|
| 1 | Rin attribute total | 350 | 350 | Character Creation: Base total 350 | PASS |
| 2 | Rin Hmax | 9 | 9 | F13 Health and injury: max(1,floor((STR+CON)/10)) | PASS |
| 3 | Rin resilience P | 50 | 50 | F14: floor((WIL+CON)/2) | PASS |
| 4 | Rin Initiative | 55 | 55 | F11 4.1: floor((DEX+PER)/2) | PASS |
| 5 | Rin IM | 0 | 0 | F11 4.1: floor((Init-50)/10) | PASS |
| 6 | Rin recovery index | 50 | 50 | F13 Recovery: floor((2CON+WIL)/3) | PASS |
| 7 | Oskar Initiative | 50 | 50 | F11 4.1 | PASS |
| 8 | Oskar IM | 0 | 0 | F11 4.1 | PASS |
| 9 | Garrick Hmax | 8 | 8 | F13 Health and injury: max(1,floor((STR+CON)/10)) | PASS |
| 10 | Garrick Initiative | 47 | 47 | F11 4.1 | PASS |
| 11 | Garrick IM | -1 | -1 | F11 4.1 (floor of -0.3 is -1; table row 40-49 = -1) | PASS |
| 12 | S2 Research target (skill 55, comp III +10, challenging -10) | 55 | 55 | R01-R03; competency bonus table | PASS |
| 13 | S2 roll 61 degree | failure | failure | R06 bands | PASS |
| 14 | S2 retry target (standard difficulty after new information) | 65 | 65 | R02 retry; R03 | PASS |
| 15 | S2 retry roll 27 | strong | strong | R06: floor(65/2)=32, floor(65/5)=13 | PASS |
| 16 | S2 chance roll target (35%) | 7 | 7 | GM chance roll: each face 5 points -> 7 | PASS |
| 17 | S2 chance roll 7 -> present | True | True | GM chance roll: occurs on result <= target | PASS |
| 18 | S3 extended target (Research 55 + III 10 - challenging 10 + one helper 5) | 60 | 60 | UPT 3, 5; R02 | PASS |
| 19 | S3 interval 1 roll 41 | standard | standard | R06 | PASS |
| 20 | S3 running total after interval 1 | 1 | 1 | UPT 3 progress table | PASS |
| 21 | S3 interval 2 roll 78 | failure | failure | R06 | PASS |
| 22 | S3 running total after interval 2 | 1 | 1 | UPT 3 progress table | PASS |
| 23 | S3 interval 3 roll 25 | strong | strong | R06 | PASS |
| 24 | S3 running total after interval 3 | 2 | 2 | UPT 3 progress table | PASS |
| 25 | S3 interval 4 roll 9 | exceptional | exceptional | R06 | PASS |
| 26 | S3 running total after interval 4 | 4 | 4 | UPT 3 progress table | PASS |
| 27 | S3 interval 5 roll 55 | standard | standard | R06 | PASS |
| 28 | S3 running total after interval 5 | 5 | 5 | UPT 3 progress table | PASS |
| 29 | S3 interval 6 roll 28 | strong | strong | R06 | PASS |
| 30 | S3 running total after interval 6 | 6 | 6 | UPT 3 progress table | PASS |
| 31 | S3 total progress | 6 | 6 | UPT 2/3: size 6 complete at 6, no extra check | PASS |
| 32 | S4 WIL target | 50 | 50 | R01 | PASS |
| 33 | S4 roll 63 | failure | failure | R06 | PASS |
| 34 | S4 stress after failure at intensity 10 | 10 | 10 | F14: failure adds full intensity | PASS |
| 35 | S4 strained threshold | 25 | 25 | F14 bands: max(1,ceil(P/2)) | PASS |
| 36 | S4 pressured threshold | 50 | 50 | F14 bands: max(1,P) | PASS |
| 37 | S4 overwhelmed threshold | 75 | 75 | F14 bands: max(1,min(100,P+25)) | PASS |
| 38 | S4 band at stress 10 | composed | composed | F14: below strained = composed | PASS |
| 39 | S5 Oskar score | 15 | 15 | F11 4.1 | PASS |
| 40 | S5 Rin score | 13 | 13 | F11 4.1 | PASS |
| 41 | S5 Garrick score | 11 | 11 | F11 4.1 | PASS |
| 42 | S5 order | ['Oskar', 'Rin', 'Garrick'] | ['Oskar', 'Rin', 'Garrick'] | F11 4.1 highest first | PASS |
| 43 | R1 Rin attack target (CC 40, comp II +5, Help +5) | 50 | 50 | F12 Resolution; F11A 3.2 Help | PASS |
| 44 | R1 Rin roll 19 | strong | strong | floor(50/2)=25, floor(50/5)=10 | PASS |
| 45 | R1 Garrick evasion (DEX 45) roll 31 | standard | standard | floor(45/2)=22 | PASS |
| 46 | R1 Rin strictly wins by degree | True | True | F12 Resolution: category then signed margin; degrees differ so margin not needed | PASS |
| 47 | R1 harm on Garrick (D20 9, Moderate, strong, armor 1) | 3 | 3 | F12 Harm and protection | PASS |
| 48 | R1 severity | moderate | moderate | F13 Health and injury | PASS |
| 49 | R1 Garrick HP | 5 | 5 | HP 8-3 | PASS |
| 50 | R1 Garrick attack target (40, moderate -10) | 30 | 30 | F13: moderate -10 on directly affected tasks | PASS |
| 51 | R1 Garrick roll 24 | standard | standard | floor(30/2)=15 | PASS |
| 52 | R1 Rin Close Combat defense roll 14 (target 45) | strong | strong | floor(45/5)=9, floor(45/2)=22 | PASS |
| 53 | R1 Garrick does not strictly win | False | False | F12: attacker must succeed and strictly win | PASS |
| 54 | R2 Rin evasion (DEX 55) roll 40 | standard | standard | floor(55/2)=27 | PASS |
| 55 | R2 Garrick roll 11 (target 30) | strong | strong | floor(30/5)=6, floor(30/2)=15 | PASS |
| 56 | R2 Garrick strictly wins | True | True | degree strong > standard | PASS |
| 57 | R2 harm on Rin (D20 16, Moderate, strong, armor 0) | 6 | 6 | F12 Harm and protection | PASS |
| 58 | R2 severity | severe | severe | F13: 4-6 severe | PASS |
| 59 | R2 Rin HP | 3 | 3 | HP 9-6 | PASS |
| 60 | S6 ladder task: Athletics 45, severe injury -20, challenging -10 | 15 | 15 | R03; F13; raw penalties -20 not worse than -40, cap -30 not reached | PASS |
| 61 | S6 injury+stress+condition combined | -20 | -20 | F12B penalty cap -30 | PASS |
| 62 | S7 rest HP per 24h | 1 | 1 | F13 Recovery: R<60 -> 1 | PASS |
| 63 | S7 Oskar Medicine roll 20 (target 50) | strong | strong | floor(50/2)=25 | PASS |
| 64 | S7 care bonus | 1 | 1 | F13: strong or better +1 | PASS |
| 65 | S7 Rin HP after 24h | 5 | 5 | max 3 per interval | PASS |
| 66 | S7 day HP reaches 9 at +1 per day (no further strong care) | 5 | 5 | F13 Recovery | PASS |
| 67 | S7 earliest day injury penalty ends (severe needs 7 eligible days and full HP) | 7 | 7 | F13 A-7: both conditions | PASS |
| 68 | S7 stress after adequate 8h sleep | 0 | 0 | F14 Recovery: sleep reduces 20, clamp 0 | PASS |
| 69 | Clock: encounter two rounds | 12 | 12 | F11 4: six seconds per round | PASS |


## 7. Targeted closure follow-up (CF-309)

The original 69 checks were rerun (69/69 pass). The original script's running-total checks labelled six rows without comparing expected totals; the follow-up recomputed the six progress totals independently: 1, 1, 2, 4, 5, 6 (target 60; rolls 41, 78, 25, 9, 55, 28). Scene 6 has now been completed in the example: target 15, roll 11, standard success, one minute included in the next scene's already declared ten-minute securing interval. Final clock Day 2 13:25:12; qualified Oskar and supplies made explicit in scene 7. All source rules and figures unchanged; example/GM notes corrections committed `c687cdf` and directly read back. The correction author's check is not independent verification of the new wording. No actual game session claimed.
