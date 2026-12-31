"""EDL: Lance Brauman. No NBC/Olympic/Diamond League/NCAA broadcast/RunnerSpace/FloSports footage."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
def c43(w,x,y): return f"crop=iw*{w}:iw*{w}*9/16:iw*{x}:ih*{y}"
CG="Can't Guard Nation"; TF="Book Richardson, 2021 interview"; TW="Noah Lyles, training week"; OB="adidas, Out of the Box"
TAGS={"rework":"Project Rework podcast","citius26":"CITIUS MAG","citius23":"CITIUS MAG","lr2023":"LetsRun.com, 2023","sx2013":"SprintXtreme, 2013","ta2011":"Trackalerts, 2011","tahoe":"Lance Brauman and Noah Lyles, 2017","chipotle":"Podcast interview","diaries":TW,"ootb":OB,
 "gay09":"WorldSport.TV, 2009","bartontrack":"Barton Community College track","barton40":"Barton Community College","bookcourt":"KGUN 9, New York","booksusp":"KGUN 9, September 2017","n4t":"FBI video via KVOA","doj":"US Attorney, New York, September 2017","dmaward":"USATF awards","dm2015":"VidooU, 2015",
 "bookcgn":CG,**{k:CG for k in "bka bkb bkc bkg bkh".split()},**{k:TF for k in "bkd bke bkf".split()}}
BK=cr(.80,.02,0); RW="crop=iw*.5:ih*.5:0:ih*.25,eq=gamma=1.35:contrast=1.08"; OR="crop=iw*.208:ih*.5:iw*.146:ih*.25"; BKF=(518,690)
CROPS_={"rework":RW,"tahoe":cr(.94,.03,0),"sx2013":cr(.88,0,0),"ta2011":c43(.78,.08,.10),"diaries":cr(.88,.08,.05),"gay09":c43(.96,.01,.04),"bartontrack":cr(.94,.03,.03),"bookcourt":cr(.82,.10,0),"n4t":"crop=iw*.75:ih*.75:iw*.125:ih*.22","dm2015":cr(.86,0,.02),"dmaward":cr(.70,.30,.15),"chipotle":cr(.86,.07,.06),
 "booksusp":cr(.82,.09,0),"bookcgn":BK,**{k:BK for k in "bka bkb bkc bkg bkh".split()},**{k:OR for k in "bkd bke bkf".split()}}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"bookcourt":[(10,54.4),(64.6,87)],"n4t":[(0,22.8),(26.4,30),(60,90),(120,145)],"ootb":[(90,120),(150,171)],"dm2015":[(0,20)],"bartontrack":[(0,75),(78.9,90)]}
FIX=[("oh seven","'07"),("on a phone","on the phone"),("thought to him","told him"),("felt shot","coach"),("life We have","life would have"),("Brimann","Brauman"),("John Drummond","Jon Drummond"),("the gold with","the goal with"),("black assistance","Black assistants"),("while you're hiring","why you're hiring"),("husband and eventually","husband, and eventually a father."),("a stork double","a historic double")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return (tuple(part[1:].split("|")) if part[0]=="~" else (part,) if part=="END" else ("^",part),src,a,b,TAGS.get(src,""),o)
N="Lance Brauman"; B_="Book Richardson"
PRE_SB=("rework",811.80,821.45,TAGS["rework"],dict(subs=1,subfix=FIX,crop=RW,name=(N,"On sprinter Tyson Gay, summer 2007","")))
SB_LIST=[
 L("02b","rework",277.25,293.15,(N,"On his first coaching job")),
 L("02c","rework",382.62,387.15),
 L("03a","rework",513.08,516.36,(N,"On what athletes need from a coach")),
 L("04c","gay09",55.00,64.55,("Tyson Gay","2007 double world champion")),
 L("04d","lr2023",10.00,20.60,(N,"World Championships, 2023")),
 L("05a","ootb",225.35,236.75,("Noah Lyles","Olympic 100m champion")),
 L("~he pled guilty|05a","booksusp",14.15,24.05,None,vsrc="bookcourt",vss=54.6,slow=.9),
 L("05b","bke",4.60,15.25,(B_,"On prison"),fit=BKF),
 L("05c","bkh",1.40,4.15,(B_,"On the NCAA penalty")),
 L("05d","bkd",2.80,7.85,(B_,"On giving a recruit money"),fit=BKF),
 L("06a","bkb",13.15,23.80,(B_,"On what the FBI wanted")),
 L("06d","dmaward",1.25,8.75,("The coach is Dennis Mitchell","USATF awards")),
 L("07b","ootb",195.35,201.75,("Coach Brauman's voice note to Noah","")),
 L("07d","bkc",0.0,15.55,(B_,"Now a head coach at a Virginia academy")),
]
H=dict(hold=1)
B={
 "01a":[("START","diaries",22,{}),("and what he did","diaries",1118,{})],
 "01b":[("START","lr2023",36,{}),("but i also think","obj_phone",0,{})],
 "02a":[("START","diaries",148,{}),("brauman was","px_road",1,{}),("barton county","bartontrack",75.2,{}),("thats where you went","obj_dorm",0,{})],
 "02b":[("START","obj_desk",0,{}),("so you got kids","px_plains",1,{}),("and the coach aint","obj_dorm",7,{})],
 "02c":[("START","obj_timesheet",0,{}),("and a whole lot","diaries",1696,{})],
 "02d":[("START","obj_boxes",0,{}),("one of his runners","obj_desk",9,{}),("and she says she","obj_timesheet",7,{})],
 "02e":[("START","px_court",1,{}),("but everything i read","diaries",432,{}),("i aint see nobody","sx2013",160,{})],
 "03a":[("START","px_plains",30,{}),("the judge said","obj_jury",0,{}),("the president got","obj_door",0,{})],
 "03b":[("START","sx2013",170,{}),("the jury was out","obj_jury",5,{}),("they cleared him","obj_boxes",6,{})],
 "03c":[("START","obj_transcript",0,{}),("so i aint","ta2011",92,{})],
 "03d":[("START","px_wire",1,{}),("arkansas had to","obj_trophies",0,{}),("and tyson never","gay09",16,{})],
 "04a":[("START","px_wire2",1,{}),("and it was reported","obj_workout",0,{}),("he aint have to","px_blocks",1,{}),("and them athletes aint","diaries",1300,{})],
 "04b":[("START","gay09",25,{}),("and when brauman","obj_property",0,{}),("thats what you do","gay09",20.5,{})],
 "04c":[("START","tahoe",262,{}),("and that same year","diaries",1165,{}),("tori bowie","diaries",470,{}),("and then this skinny","tahoe",372,{})],
 "04d":[("START","citius26",112,{}),("and he turned it","ootb",300,{})],
 "05a":[("START","bookcgn",300,{}),("the fbi got him","n4t",22.95,dict(slow=.58,hold=1)),("he pled guilty","obj_cash",0,{}),("he did 90 days","px_wire2",9,{})],
 "05b":[("START","citius26",130,{}),("but when the ncaa","obj_calendars",0,H)],
 "05c":[("START","obj_gym",0,{}),("and he said he","obj_twojobs",0,{})],
 "05d":[("START","doj",.5,{}),("and book said","doj",144,{}),("one of them four","obj_gym",7,{}),("but he got probation","obj_resumes",0,{})],
 "06a":[("START","px_blocks",3,{}),("name me the black","obj_lane",0,H),("i went looking","obj_resumes",4,{}),("if you know one","diaries",1995,{})],
 "06b":[("START","obj_phone",3,{}),("dont matter how many","obj_lane",7,{}),("they gonna see","obj_resumes",9,{})],
 "06c":[("START","obj_samples",0,{}),("dennis mitchell","dm2015",22.5,{}),("and he coached some","dm2015",44,{})],
 "06d":[("START","obj_samples",6,{}),("i think the companies","dm2015",126,{}),("trevor graham did","px_court",4,{}),("but he had the feds","obj_door",6,{})],
 "06e":[("START","dm2015",60,{}),("but federal corruption","px_wire",5,{})],
 "07a":[("START","lr2023",84,{}),("he did wrong","obj_property",6,{}),("and he went back","diaries",160,{})],
 "07b":[("START","obj_nil",0,{}),("you still cant fake","obj_timesheet",9,{}),("but these kids","obj_nil",6,{}),("he went to prison","px_wire2",4,{}),("and 20 years later","diaries",1395,{})],
 "07c":[("START","diaries",1130,{}),("if you can look","citius26",150,{}),("then you gotta be","bookcgn",900,{})],
 "07d":[("START","diaries",1905,{}),("and he might be","obj_lane",9,{}),("and we aint never","obj_phone",0,H)],
}
OPEN=[(("04b",.2),("04b",5.2)),(("06a",3.2),("06a",11))]
F_=lambda h,s:("fact",h,s)
OVS=[("barton county","02a",.2,4.2,F_("Barton County Community College","Great Bend, Kansas")),
 ("START","02d",.3,5.0,F_("$16,809 federal, $109,477 campus","What prosecutors said it cost, October 2006")),
 ("the judge said","03a",.2,4.6,F_("\u201cNobody put a stop to it.\u201d","US District Judge Monti Belot, at sentencing")),
 ("they cleared him","03b",.2,5.2,F_("Guilty on 5 counts, cleared on 3","Federal jury, July 2006")),
 ("START","03d",.2,3.2,F_("A year and a day","Sentenced October 2006")),
 ("arkansas had to","03d",.3,4.2,F_("2004 and 2005","Arkansas national titles, vacated")),
 ("and it was reported","04a",.2,3.4,F_("Workouts from prison","")),
 ("START","04b",.3,4.2,F_("Tyson Gay, summer 2007","World champion, 100m and 200m")),
 ("tori bowie","04c",.1,3.4,F_("Tori Bowie, Shaunae Miller-Uibo","Trained in Brauman's group")),
 ("the fbi got him","05a",.2,4.0,F_("Book Richardson on FBI video","Arrested September 26, 2017")),
 ("START","05b",.3,3.8,F_("About 10 months","Brauman's time in federal prison")),
 ("but when the ncaa","05b",.2,6.2,F_("2 years, or 10 years","The NCAA penalty on each man")),
 ("START","05d",.2,4.2,F_("4 coaches charged","September 2017")),
 ("one of them four","05d",.2,4.0,F_("Tony Bland","2 years probation, later hired at Washington")),
 ("dennis mitchell","06c",.2,4.0,F_("Dennis Mitchell","Banned 2 years after a 1998 test")),
 ("trevor graham did","06d",.2,4.4,F_("Trevor Graham","Banned for life, convicted of lying to investigators")),
 ("START","07b",.3,4.0,F_("July 1, 2021","College athletes can get paid"))]
SFX_=[("START","02c",.05,("sfx","punch",.45)),("START","03d",.05,("sfx","door",.45)),("and we aint never","07d",.6,("sfx","phone",.35)),("but federal corruption","06e",.05,("sfx","door",.4))]
AMB_=[("02a","02c","amb_wind",1.4),("03d","04b","amb_wind",1.2),("05c","05d","amb_gym",1.6)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
