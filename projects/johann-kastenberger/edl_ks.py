"""EDL: Johann Kastenberger. 67 hours on the run after confessing, told on the escape clock. Real 1988 newsprint (py/paper.py), PULS 4 interviews
with English captions, Kainach race footage from other years (labelled), The Robber (2010) clips (labelled), recreations (labelled)."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
P4="PULS 4, \u00d6sterreichs schockierendste Verbrechen"; P4R="Re-enactment: PULS 4"; FILM="The Robber (2010), feature film"
TAGS={"p4a":P4R,"p4b":P4R,"tr2":FILM,"tr3":FILM,"tr1":FILM,"kain16":"Kainach mountain marathon, 2016","kain22":"Kainach mountain marathon, 2022 (ORF)"}
AZ="AZ / Tagblatt, 1988 (arbeiterzeitung.at)"; SHEET="Result list, Bergmarathon Kainach, 1988"
for k in "win nosec f14 cam cam2 acc f22 f24 mug kof bauer schr call cops lad kit dogs f15 map end keys".split(): TAGS["rc_"+k]=AZ
for k in "r1 r2 r3 r23".split(): TAGS["rc_"+k]=SHEET
for k in "hood jam door cell phone garden vwkey box clock keys".split(): TAGS["rc_o_"+k]="Recreation"
for k in "tea window leap field ridge audi trunk dog jamroad ashtray prints burnt stopped".split(): TAGS["rc_a_"+k]="Recreation"
BR=cr(.69,.17,.13); IV=cr(.67,.187,.03); BIG=cr(.69,.17,.02)
CROPS_={"p4a":BR,"p4b":BR,"tr1":cr(.8,.1,.1),"tr2":"crop=iw*.98:ih*.735:iw*.01:ih*.1325","tr3":"crop=iw*.98:ih*.735:iw*.01:ih*.1325","kain16":cr(.70,.14,.13),"kain22":cr(.78,.11,.13)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"p4a":[(246,264),(348,354),(540,550),(852,853.5)],"p4b":[(198,199),(294,295),(438,456),(1122,1123),(1332,1333)],"tr2":[(54,56.5),(63.6,65)],"tr3":[(106,108)]}
def L(part,src,a,b,nm,en,**o):
    o.setdefault("raw",1); o["en"]=en; o.setdefault("crop",IV); o.setdefault("lock",(.06,.12))
    if nm: o["name"]=(nm[0],nm[1],nm[2] if len(nm)>2 else "")
    return (("^",part),src,a,b,"Magdalena Punz, journalist. PULS 4" if part=="07c" else P4,o)
PRE_SB=("p4b",1392.70,1395.33,P4,dict(crop=IV,fin=.04,fout=.04,en=[(1392.8,"He's so fast, he can escape anybody.")],name=("Konrad Gutlederer","Childhood friend","L")))
SISKA=("Josef Siska","Former Vienna police","R"); GEIGER=("Ernst Geiger","Former head of Vienna's security office","L")
SB_LIST=[
 L("01c","p4b",862.68,884.98,SISKA,[(862.8,"He used that moment to dive out the window like a desperado,"),(867.2,"with no idea what was waiting for him down on the street."),(872.0,"It was only the first floor up. He landed on a parked car and dented it in,"),(878.6,"jumped off the car onto the street, and he was gone.")],lock=(.05,.1),cuts=[(9.4,13.6,"rc_a_leap",1.2,""),(16.0,19.2,"rc_o_hood",0.0,"")]),
 L("02b","p4a",643.02,647.86,GEIGER,[(643.1,"The mask and the pump gun, those two together, that was one of a kind.")]),
 L("04a","p4b",1005.05,1017.95,SISKA,[(1005.1,"What followed was a giant hunt for a man who had confessed to murder"),(1010.4,"and robbed bank after bank."),(1015.3,"The police sent everybody they had.")],lock=(.03,.18),cuts=[(0,2.0,"rc_lad",1.0,""),(6.2,9.8,"rc_dogs",0.0,"")]),
 L("04b","p4b",463.15,476.75,("Konrad Gutlederer","Childhood friend","L"),[(463.5,"He was always the best. None of us could touch him."),(468.3,"When it came to sports, he had genius ability."),(473.3,"And he chased one record after another.")],lock=(.24,.12)),
 L("06a","p4b",839.15,850.4,GEIGER,[(839.3,"There was only one single secured interview room."),(843.2,"But burglars being questioned in it the day before had wrecked it.")]),
 L("07a","p4b",1188.05,1207.62,("Konrad Gutlederer","Childhood friend","L"),[(1188.2,"Back then, and I remember this now, if Johann had rung my doorbell at home,"),(1196.0,"I most likely would have let him in, and maybe hid him for a little while,"),(1203.0,"because he was like a hunted animal.")],lock=(.06,.05),cuts=[(8.6,12.4,"rc_a_prints",0.5,"")]),
 L("07b","p4a",1139.42,1157.42,SISKA,[(1139.9,"Some people even liked him."),(1143.9,"We call that the Robin Hood syndrome."),(1148.2,"Meaning he never held up regular people, only the rich banks.")],lock=(.06,.1),cuts=[(10.6,14.4,"rc_cam2",0.4,"")]),
 L("07c","p4b",76.36,79.92,("Magdalena Punz","Journalist","L"),[(76.5,"So he figured: that man has to go.")],lock=(.1,.1)),
 L("09a","p4b",687.0,705.5,GEIGER,[(687.1,"The money he stole, he didn't show it off."),(691.6,"Other bank robbers go to the Dominican Republic, lay in the sun"),(696.6,"and get served cocktails all day. He never did that."),(702.3,"He really lived very cheap.")],vmax=17.3,cuts=[(5.6,9.4,"p4b",722.0,BR)]),
 L("09c","p4b",1306.90,1314.86,SISKA,[(1307.4,"He knows he has no chance anymore."),(1310.4,"There's nowhere else to go. The helicopter is right over him, and it stays over him.")]),
 L("10a","p4b",1355.75,1366.22,("Konrad Gutlederer","Childhood friend","L"),[(1355.9,"Personally I still believe it was a police bullet that killed him."),(1362.7,"I think he just wasn't the type to take his own life.")],lock=(.06,.04),cuts=[(0,2.0,"rc_a_stopped",4.0,"")]),
]
H=dict(hold=1)
B={
 "01a":[("START","rc_mug",0,{}),("its dinner time","tr2",11.05,dict(hold=1,slow=.48)),("put some tea","rc_a_tea",0,H)],
 "01b":[("START","p4b",805.2,dict(hold=1,slow=.33)),("and da man","rc_a_ridge",0,{}),("he jump up","rc_a_window",0,{}),("and he gone","rc_a_leap",0,{}),("hit da ground","p4a",819.5,{})],
 "01c":[("START","rc_win",0,{}),("its gon take","rc_dogs",0,{}),("three helicopters","p4b",1284.2,{}),("da clock startin","rc_o_clock",0,{})],
 "02a":[("START","rc_f14",0,{}),("he out dere","p4b",1112.0,{}),("his name","rc_mug",2.5,{}),("dats cause of","p4a",604.0,{}),("somebody had been","p4a",1180.0,{}),("and dis right","rc_cam",0,{})],
 "02b":[("START","rc_cam2",0,{}),("half a hour","rc_acc",0,{})],
 "02c":[("START","rc_f22",0,{}),("three days","rc_f24",0,{}),("and hed stand","p4a",883.6,H)],
 "03a":[("START","rc_a_field",0,dict(mid=1)),("he done broke","rc_o_door",0,{}),("and found hisself","rc_kit",0,{}),("den he stood","rc_o_jam",0,{})],
 "03b":[("START","rc_a_burnt",0,{}),("two officers","p4b",1082.9,H),("he polite","rc_cops",0,{}),("he let em","rc_lad",0,{})],
 "03c":[("START","p4b",1130.0,H),("da dog tracked","rc_a_dog",0,{}),("den back around","p4b",1134.3,H),("nothin to follow","rc_a_prints",0,{})],
 "04a":[("START","kain22",17.6,dict(hold=1,slow=.65)),("dis da real","rc_r1",0,{}),("dat race got","kain22",30.4,dict(hold=1,slow=.65))],
 "04a2":[("START","rc_r2",0,{}),("slide over","rc_r3",0,{}),("he ran down","kain16",120.5,H)],
 "04b":[("START","rc_r23",0,{}),("so da police","rc_a_ridge",5,{}),("dey still run","kain22",116.3,dict(hold=1,slow=.8)),("da winner came","kain22",39.6,dict(hold=1,slow=.7)),("every place i","rc_r1",7,{})],
 "05a":[("START","p4a",1094.5,H),("he got seven","rc_o_cell",0,{}),("dat same summer","tr2",85.35,dict(hold=1,slow=.45)),("den dey found","rc_o_cell",6,{}),("da prison director","rc_schr",0,{}),("da newspaper said","rc_call",0,{})],
 "06a":[("START","rc_a_jamroad",0,{}),("dis lady run","rc_bauer",0,{}),("and here he","p4b",1087,H)],
 "06b":[("START","rc_kof",0,{}),("nah you gettin","rc_a_trunk",0,{}),("den he ask","rc_f15",0,{})],
 "06c":[("START","rc_bauer",5,{}),("he askin is","rc_a_trunk",4,{}),("den some police","tr2",88.35,dict(hold=1,slow=.42)),("dey put a","rc_a_dog",4,{}),("den da sky","rc_a_prints",3,{})],
 "07a":[("START","rc_cam",5,{}),("fast dude","p4a",827.5,H)],
 "07b":[("START","p4b",50,H),("ewald smoked","rc_a_ashtray",0,{})],
 "07c":[("START","p4a",99.9,H),("and killed him","rc_o_door",3,{}),("that boy","rc_a_ashtray",4,{})],
 "07d":[("START","p4a",1192.4,dict(hold=1,slow=.75)),("and when da","rc_o_phone",0,{}),("it was other","p4a",937.5,H)],
 "08a":[("START","rc_o_keys",0,{}),("da police went","p4a",1031,H),("so dey go","p4b",330.5,H),("two lil keys","rc_keys",0,{})],
 "08b":[("START","rc_o_box",0,{}),("he drove a","rc_o_keys",4,{}),("and he was still","p4b",722,H)],
 "09a":[("START","rc_map",0,{}),("dey send everybody","p4b",1266.0,{}),("da paper wondered","rc_o_phone",4,{}),("he in some","rc_o_garden",0,{}),("den he drive","rc_a_audi",0,{})],
 "09b":[("START","rc_cops",6,{}),("da helicopter find","p4b",1034.95,H),("so he jump","p4b",967.1,H),("and its a","rc_o_vwkey",0,{}),("back on da","p4b",1242.3,H),("he bust through","rc_a_jamroad",2,{})],
 "09c":[("START","rc_a_stopped",0,{}),("he had just","rc_end",0,{})],
 "10a":[("START","p4b",1246.7,dict(hold=1,slow=.72)),("its a book","tr2",48.75,H),("but me i","rc_r1",0,{})],
 "10a2":[("START","rc_r3",3,{}),("and from da","rc_win",4,{}),("til he sat","rc_map",7,{})],
 "10b":[("START","rc_a_ashtray",3,{}),("put dat on","rc_r1",9,{})],
}
F_=lambda h,s:("fact",h,s)
OVS=[
 ("START","01c",.1,8.6,("clock",0,0,1)),
 ("START","02a",.15,5.6,("clock",0,1,0)),
 ("START","03a",.15,5.4,("clock",1,10,0)),
 ("START","03b",.15,5.4,("clock",10,24,0)),
 ("START","06a",.15,5.4,("clock",24,46,0)),
 ("START","09a",.15,5.4,("clock",46,64,0)),
 ("he had just","09c",-1.6,4.4,("clock",64,67,12)),
 ("he out dere","02a",.15,2.3,F_("Johann Kastenberger","Lower Austria, November 12, 1988")),
 ("in today money","02c",.75,2.6,F_("About \u20ac900,000 today","Seven robberies, 5.9 million schillings")),
 ("START","04a",.4,3.4,F_("Kainach, Austria","1,800 meters of climbing")),
 ("dey still run","04b",.2,3.4,F_("2022 winner: 3:26","Kastenberger, 1988: 3:16:07")),
 ("START","05a",.2,3.2,F_("Pressbaum, Austria","January 25, 1977")),
 ("dat same summer","05a",.2,3.0,F_("August 1977","")),
 ("START","07b",.3,3.6,F_("1985","Ewald Pollhammer, 28")),
 ("START","07c",.3,3.4,F_("Mautern, Austria","Night of August 12, 1985")),
 ("START","07d",.3,3.0,F_("Hafnerbach, Austria","The robbery failed")),
 ("it was other","07d",.2,3.4,F_("Three other killings","Suspected, never proven")),
 ("back on da","09b",.1,2.8,F_("Westautobahn, near St. P\u00f6lten","November 15, 1988")),
]
SFX_=[("and he gone","01b",-.35,("sfx","leap",.62)),("START","01c",6.2,("sfx","boom",.4)),("slide over","04a2",.9,("sfx","pen",.45)),("START","04a2",1.0,("sfx","pen",.4)),("START","04b",1.1,("sfx","pen",.4)),("START","07c",.0,("sfx","boom_b",.35)),
 ("two lil keys","08a",.7,("sfx","pen",.4)),("da newspaper said","05a",1.0,("sfx","pen",.4)),("START","09c",.1,("sfx","boom",.45)),("back on da","09b",-.6,("sfx","riser",.35)),("put dat on","10b",.5,("sfx","pen",.4))]
AMB_=[("03b","04a","amb_run",.16),("06a","07a","amb_rain",.2),("09b","09c","amb_heli",.2),("04a","05a","amb_wind",.16)]
MUSIC=[("M1","01a","02a",.34),("M2","02a","03a",.33),("M3","03a","04a",.33),("M5","04a","05a",.34),("M2","05a","06a",.32),("M1","06a","07a",.33),("M4","07a","08a",.33),("M2","08a","09a",.32),("M3","09a","10a",.35),("M4","10a",None,.36)]
OPEN=[]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0],PART[p1]-PART[p0],("amb",nm,g))
