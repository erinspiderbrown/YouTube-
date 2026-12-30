"""EDL: Bronson Hearn-Smith. One school race, frozen every few steps. Athlete's/family's own clips, GMB, Sky, Untapped, AW podcast.
No NBC/Olympic/Diamond League/NCAA/RunnerSpace/FloSports footage. Other pupils blurred (rc_*), rivals not named and kept out of the crops."""
def vy(y): return f"crop=iw:iw*9/16:0:ih*{y}"          # full-screen window out of a vertical clip
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
OWN="Bronson Hearn-Smith, Instagram"; UT="Untapped podcast, 2026"; GM="Good Morning Britain, December 2026"; SK="Sky Sports, December 2026"
TAGS={"untapped":UT,"awpod":"Athletics Weekly podcast, 2026","gmb":GM,"sky":SK,"hearnint":"Eddie Hearn, 2026","erinshort":"The Erin Brown","school":"Filmed by David Smith","signing":"Matchroom Talent Agency",
 **{f"rc_{k}":"Filmed by David Smith" for k in "pre s0 s10 s20 s21 s30 s35 s38 fin real".split()},**{k:OWN for k in "n_243976f3 n_5e9bbb0f n_4f36499a n_22a73258 n_685d8e41 r103 r2158 nat107 semi200 heat1081 slow100 gold pros".split()}}
CROPS_={"gmb":cr(.77,.12,.0),"signing":cr(.80,.10,.03)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"sky":[(20,64),(108,115.4),(126,192),(300,316)],"gmb":[(38,98),(296,320)],"gold":[(2.2,27)],"hearnint":[(40,52)]}
FIX=[("greats are sprinting","greats of sprinting"),("1068","10.68"),("41 .6","41.6"),("it's just it's kind","It's kind"),("i'm","I'm"),("the Usain Bolt's? Liked","that Usain Bolt liked"),("did I hear","Did I hear"),("done a done a video","done a video"),("influencer He","influencer. He"),("mean, two","I mean, two"),("wasn't looking forward to","I wasn't looking forward to"),("so for me that","So for me,"),("erin brown","Erin Brown"),("look it","look it."),("way to go But","way to go, but"),("Ering Brown","Erin Brown"),("Aaron Brown","Erin Brown"),("Bolt's?","Bolt"),("technique but","technique, but")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],nm[2] if len(nm)>2 else "")
    return (tuple(part[1:].split("|")) if part[0]=="~" else (part,) if part=="END" else ("^",part),src,a,b,TAGS.get(src,""),o)
N="Bronson Hearn-Smith"; TV=dict(tv=1); PH=dict(ph=1); H=dict(hold=1)
PRE_SB=("gmb",26.54,33.24,"",dict(vsrc="rc_pre",vss=0.0,subs=1,subfix=FIX,name=("Tiptree, England","School race, July 2025","")))
rc,ow="rc_s35",lambda y:vy(y)
SB_LIST=[
 L("02b","untapped",31.95,43.85,(N,"On the day of the race"),cuts=[(5.2,9.0,"school",2.0,"ph")],**TV),
 L("02c","untapped",58.42,69.9,None,lock=(.04,.25),**TV),
 L("03b","gmb",257.42,265.25,("Natalie Hearn-Smith","Bronson's mom","R"),lock=(.05,.18)),
 L("04a","sky",115.48,128.5,None,vsrc="skyfix",vss=0.0,lock=(.08,.22)),
 L("04c","gmb",183.06,199.35,(N,"","R"),crop="crop=iw*0.64:ih*0.64:iw*0.34:ih*0.06",lock=(.04,.3),cuts=[(5.3,8.6,"r103",3.6,ow(.07))]),
 L("04d","untapped",227.18,237.05,None,lock=(.08,.12),**TV),
 L("05c","untapped",1361.5,1385.2,None,cuts=[(4.0,8.0,"rc_rest",0.0,""),(15.2,18.8,"n_243976f3",6.0,ow(.22))],**TV),
 L("06a","untapped",1386.88,1397.52,None,cuts=[(5.6,9.0,"r2158",20.0,ow(.35))],**TV),
 L("06b","erinshort",29.72,42.6,None,vsrc="erinfix",vss=0.0,subs=0,lock=(.08,.3),**PH),
 L("06c","untapped",2386.3,2405.1,None,cuts=[(6.9,12.0,"erinshort",12.0,"ph")],**TV),
 L("08a","untapped",2190.15,2199.98,None,lock=(.06,.3),**TV),
 L("08c","awpod",2701.4,2710.85,(N,"On his first flight"),crop=cr(.48,.017,.27),lock=(.05,.3),**TV),
 L("08d","untapped",2265.9,2272.6,None,**TV),
 L("09a","untapped",1419.0,1429.75,None,**TV),
 L("09b","sky",85.55,96.5,None),
 L("09c","hearnint",148.74,156.42,("Eddie Hearn",""),lock=(.05,.14),**PH),
 L("09d","sky",210.1,222.55,None,cuts=[(5.4,8.8,"gold",32.7,ow(.32))]),
 L("10a","gmb",374.65,384.66,(N,"On his coach, Stephen Garnham"),lock=(.06,.09),cuts=[(4.4,7.6,"n_4f36499a",8.4,ow(.13))]),
 L("10b","school",0.0,14.5,None,lock=(.15,1.6),vsrc="rc_count",vss=0.0,subs=0),
]
C=lambda y,**o:dict(crop=vy(y),**o)
B={
 "01a":[("START","rc_s21",0,H),("this a school","rc_s0",.2,{}),("he got his","rc_mglass",0,{}),("a school polo","rc_mbib",0,{})],
 "01b":[("START","rc_rest",0,{}),("and somethin","obj_phone",0,{}),("do it including","school",5.2,PH),("dat last one","erinshort",4,PH)],
 "01c":[("START","obj_track",0,{}),("he da one","n_243976f3",1.5,C(.22,slow=.75,hold=1)),("so we gonna","obj_c10",1,{}),("a few steps","obj_c20",1,{}),("cause just about","n_4f36499a",0,PH),("happens somewhere","obj_track",8,{})],
 "02a":[("START","obj_c0",0,{}),("he almost","rc_s0",0,{}),("wit a way","obj_baton",0,{}),("skip da school","school",.4,PH)],
 "02b":[("START","school",3,PH)],
 "02c":[("START","obj_watch",0,{}),("and thats wit","obj_track",7,{})],
 "03a":[("START","obj_c10",0,{}),("and look at","rc_s10",.2,{})],
 "03b":[("START","n_243976f3",13.7,C(.2)),("and by fourteen","obj_watch",6,{}),("now he six","r103",3.6,C(.07,slow=.6)),("and he cant","rc_mglass",0,{}),("so he race","obj_glasses",0,{}),("line up ten","obj_track",9,{}),("he goin last","gold",0,C(.03,slow=.5,hold=1))],
 "04a":[("START","obj_c20",0,{}),("watch everybody","rc_s20",0,{}),("he runnin like","obj_dinner",0,{})],
 "04b":[("START","slow100",28,PH),("so they asked","obj_tv",0,{})],
 "04c":[("START","rc_rest",.6,{}),("and at da","nat107",9.1,C(.23,slow=.5,hold=1)),("and you cant","semi200",19.6,C(.28,slow=.5,hold=1)),("when most","r103",6,C(.07,slow=.55,hold=1)),("he aint got","rc_mglass",1,{}),("hed take everybody","obj_poker",0,{})],
 "04d":[("START","n_5e9bbb0f",.4,PH),("when you tighten","n_4f36499a",8.2,PH),("coaches been","n_243976f3",4,C(.22,slow=.6,hold=1))],
 "05b":[("START","obj_c30",0,{}),("and i had","obj_mathb",0,{}),("in a school","rc_s30",0,{})],
 "05c":[("START","obj_mathc",0,{})],
 "05d":[("START","obj_mathd",0,{}),("now dats notebook","rc_split",0,{})],
 "06a":[("START","obj_c35",0,{}),("where i come","rc_s35",0,{}),("im erin","erinshort",0,PH),("da time aint","rc_mbib",0,{})],
 "06b":[("START","obj_phone",6,{}),("so i sent","erinshort",12,PH)],
 "06c":[("START","rc_s35",2.2,{}),("outta everything","school",8,PH)],
 "07a":[("START","obj_c38",0,{}),("he almost home","rc_s38",0,{}),("it aint historic","obj_watch",3,{}),("he done ran","r103",12.6,C(.33,slow=.7))],
 "07b":[("START","heat1081",9.95,C(.36,slow=.6)),("in da hundred","semi200",20.2,C(.28,slow=.45,hold=1))],
 "07c":[("START","obj_board",0,{}),("and dats a","obj_track",3,{})],
 "07d":[("START","school",7.5,PH),("it was da","rc_mglass",0,{}),("and hell tell","rc_s38",5,{})],
 "08a":[("START","rc_fin",0,H)],
 "08b":[("START","obj_exam",0,{}),("then they picked","obj_medal",0,{}),("and dat meant","obj_plane",0,{})],
 "08c":[("START","obj_track",4,{}),("he run da","gold",.1,C(.03,slow=.3,hold=1))],
 "08d":[("START","obj_lane8",0,{}),("gold medal","gold",32.7,C(.32,slow=.6,hold=1)),("sick as a","n_22a73258",.2,C(.0,slow=.6,hold=1))],
 "09a":[("START","obj_contract",0,{}),("and he aint never","signing",51.2,dict(slow=.8)),("and when he","obj_phone",3,{})],
 "09b":[("START","sky",200.3,dict(hold=1,slow=.8))],
 "09c":[("START","n_243976f3",6,C(.22,slow=.5,hold=1)),("i done made","obj_tv",4,{})],
 "09d":[("START","n_4f36499a",8.4,PH),("and a mama","obj_dinner",6,{}),("dat might be","obj_contract",7,{})],
 "10a":[("START","rc_gun",0,H)],
 "10b":[("START","n_243976f3",13.7,C(.2,slow=.6,hold=1)),("but i aint","rc_fin",2.4,{}),("a walk to","obj_bus",0,{}),("and he was","obj_baton",5,{})],
}
F_=lambda h,s:("fact",h,s)
OVS=[("START","01c",.2,3.4,("note","Classroom objects in this film are re-created")),
 ("win it in","01b",.2,2.4,F_("10.68","He was 15")),
 ("and somethin","01b",.2,3.4,F_("50 million views","ITV's estimate")),
 ("and by fourteen","03b",.2,3.0,F_("10.99 at 14","")),
 ("start","07b",.2,3.6,F_("England U17 Championships","August 2025: silver in the 100 and the 200")),
 ("he done ran","07a",.1,3.4,F_("10.42","His best legal 100, 2026")),
 ("then they picked","08b",.2,3.6,F_("European U18 Championships","Rieti, Italy, July 2026")),
 ("START","08c",.3,2.8,F_("40\u00b0C","")),
 ("gold medal","08d",.1,1.8,F_("20.70","Championship record, July 18, 2026")),
 ("START","09a",.3,3.4,F_("October 2026","Signs with Matchroom")),
 ("he seventeen","09c",.1,2.6,F_("Born December 9, 2009",""))]
OVS=[(("START" if p=="start" else p),)+tuple(r) for p,*r in OVS]
SFX_=[("and i had","05b",2.6,("sfx","pencil",.4)),("START","05c",2.5,("sfx","pencil",.4)),("START","05d",1.1,("sfx","pencil",.35)),("now dats notebook","05d",.1,("sfx","tick",.22)),
 ("START","07c",1.2,("sfx","pencil",.3)),("START","08b",.05,("sfx","paper",.45)),("START","09a",.05,("sfx","paper",.45)),("START","10b",-5.35,("sfx","riser",.5))]
AMB_=[("02a","02b","amb_field",.35),("03a","03b","amb_field",.35),("04a","04b","amb_field",.35),("06c","07a","amb_field",.3),("08a","08b","amb_field",.45),("08d","09a","amb_field",.4),("10a","10b","amb_field",.4)]
MUSIC=[("M1","01a","02a",.34),("M2","02a","04a",.33),("M3","04a","05b",.33),("M4","05b","07a",.33),("M2","07a","08a",.32),("M3","08a","09a",.34),("M5","09a","RUN",.35),("M1","10b",None,.36)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.0,PART[p1]-PART[p0],("amb",nm,g))
