"""EDL: The Slowest 100m Ever. One clip, then the blame is handed on like a baton: runner, federation, universities, minister, and it ends up on the track."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
import json as _j,os as _o
FI="FISU World University Games, August 1, 2023"; KR="Set the Pace, New York Road Runners"; SY="Samia Yusuf Omar"
TAGS={"sun":FI,"tele":FI,"almost":"Airport interview, July 2023","odn":"ODN","first":"Firstpost","nyrr":KR,"chair":"Astaan Sports","minister":"Hiiraan Online","tribute":SY,"rc_x_chair":"Astaan Sports","rc_x_fp":"Firstpost","rc_x_krug":KR,"rc_i_door":SY,"rc_i_fifa":SY,"rc_i_walk":SY,"rc_i_tower":"Mogadishu, Somalia"}
PG=dict(voa="Voice of America, August 2, 2023",aj="Al Jazeera, August 3, 2023",trt="TRT Afrika, August 2023",ajsamia="Al Jazeera",philstar="The Philippine Star, 2008")
for k,(pg,_) in _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"py/quotes.json"))).items(): TAGS["rc_p_"+k]=PG[pg]
TAGS["rc_q_laugh"]=PG["trt"]
for k in "start win empty fin wide2 fin2 end".split(): TAGS["rc_r_"+k]=FI
for k in "aer1 aer2 aer3 air1 air2 blk1 blk2 blk3 crowd1 crowd2 hij1 hij2 hij3 ph1 ph2 ph3 run1 run2 sea1 sea2 seats1 seats2 stamp write ovat".split(): TAGS["px_"+k]="Stock footage: Pexels"
AP="crop=1080:608:0:540"; FACE="crop=1080:608:0:430"; SELF="crop=1080:608:0:545"; LET="crop=1080:608:0:960"; MIN=cr(.74,.14,.0); FP=cr(.72,0,.1); TR="crop=918:516:20:100"; KC=cr(.84,.0,.12); BLK=cr(.6,.2,.01)
CROPS_={"almost":AP,"odn":FACE,"first":FP,"nyrr":KC,"chair":"crop=720:405:0:110","minister":MIN,"tribute":TR,"tele":BLK,"sun":cr(.84,.02,.15),"px_ph1":cr(.8,.1,.15)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"tribute":[(36,180)],"minister":[(128,158)]}
PRE_SB=None
def L(part,src,a,b,tag,**o): o.setdefault("raw",1); o.setdefault("subs",1); return ((part if isinstance(part,tuple) else ("^",part)),src,a,b,tag,o)
KN=("Teresa Krug","Journalist who interviewed Samia")
SB_LIST=[
 L("01d","first",79.45,85.3,"Firstpost",subfix=[("was she representing","Why was she representing")],vsrc="rc_x_fp",vss=.15),
 L("03b","almost",8.63,22.8,TAGS["almost"],lock=(.06,.12),subs=0,name=("Nasra Abukar Ali","Somalia",),en=[(8.7,"My name is Nasra Abukar Ali"),(10.6,"and I'm very happy to represent Somalia."),(14.2,"I will be running 10 meters in the country China."),(20.2,"I am hoping to bring home a win.")]),
 L("05a","first",99.5,119.73,"Firstpost",lock=(.12,.08),subfix=[("elite athletics Her","elite athletics. Her"),("nepotism apparently Reports","Nepotism, apparently. Reports"),("Abuqar","Abukar"),("official This","official. This"),("far But","far."),("so far","so far."),("gave no evidence","She gave no evidence"),("world athletics","World Athletics")],cuts=[(5.2,9.3,"rc_r_wide2",0.5,""),(14.3,17.4,"odn",26.0,FACE)]),
 L("06b","odn",2.2,12.35,"ODN",subfix=[("has suspended","Somalia has suspended")],vsrc="rc_x_chair",vss=14,cuts=[(3.2,6.6,"odn",5.0,"crop=1080:608:0:640"),(6.6,9.3,"rc_r_fin2",2,"")]),
 L("07b","rc_q_laugh",0.0,7.2,PG["trt"],subs=0,lock=(.05,.05)),
 L("08b","nyrr",1394.05,1404.10,KR,lock=(.05,.08),subfix=[("see the way that she is","You see the way that she is"),("and and and just","and just"),("That she has","that she has"),("for this specifically","for this specifically.")],vsrc="rc_x_krug",vss=.4,name=KN,cuts=[(4.2,7.4,"px_blk3",1,""),(7.4,9.4,"px_blk1",1,"")]),
 L(("years later a","08b"),"nyrr",1300.12,1322.15,KR,lock=(.05,.2),subfix=[("saw herself as a Middle","She saw herself as a middle"),("runner and so","runner, and so"),("distance right a 200 is very very fast","distance, right? A 200 is very, very fast,"),("seconds and So","seconds. And so"),("the wrong race","the wrong race.")],cuts=[(3.5,7.6,"tribute",195.3,TR),(10.5,14.6,"rc_i_fifa",0,"")]),
 L("08c","nyrr",1429.84,1448.11,KR,lock=(.05,.07),subfix=[("have since","I have since"),("with Members of","with members of"),("she Was on","she was on"),("track Because","track because"),("well regardless But","well regardless. But"),("the time So","the time."),("the time","the time.")],cuts=[(4.4,8.2,"px_seats1",1,""),(8.2,11.2,"px_write",1,"")]),
 L("09a","nyrr",1538.08,1559.85,KR,lock=(.1,.2),subfix=[("together And","together. And"),("because she she finished","because she finished"),("embarrassed But she actually she took","embarrassed. But actually she took"),("times And","times. And"),("watch her Enjoy","watch her enjoy"),("running but I think but it just shows I mean again","running. It just shows, I mean, again,"),("loved running","loved running.")],cuts=[(4.3,7.4,"rc_i_fifa",0,""),(10.8,14.2,"rc_i_door",0,""),(14.2,17.2,"tribute",195.4,TR),(19.4,22.4,"rc_i_walk",0,"")]),
]
H=dict(hold=1)
def sl(v): return dict(hold=1,slow=v)
B={
 "01a":[("START","rc_r_start",0,H)],
 "01b":[("START","rc_r_win",0,H),("she slowed down","sun",22.25,dict(hold=1,slow=.84,name=("Gabriela Silva Mourão","Brazil. 1st, 11.58"))),("the girl in","rc_r_empty",0,H),("to run here","rc_r_fin",0,H)],
 "01d":[("START","px_ph3",1,H),("and most people","px_ph2",1,H),("but somebody had","px_write",1,H),("somebody bought the","px_air1",1,H),("somebody handed her","tele",6.6,H),("and every person","rc_a_hand",0,H)],
 "02a":[("START","rc_a_two",0,dict(hold=1,mid=1)),("when the winner","rc_a_half",0,H)],
 "02c":[("START","rc_a_quad1",0,H),("the fastest woman","rc_a_quad2",0,H)],
 "02d":[("START","rc_a_kathy",0,H)],
 "02e":[("START","rc_r_wide2",0,H),("so this aint","px_blk2",1,H),("and they called","rc_p_slow",0,{}),("aint nobody really","px_aer3",1,H),("i just aint","rc_r_fin2",0,H)],
 "03a":[("START","tele",8.6,H),("airport less than","almost",20.5,H),("name nasra and","almost",13.3,H)],
 "03b":[("START","almost",14.9,dict(hold=1,crop="crop=1080:608:0:985")),("could be the","almost",18.3,H),("but look at","almost",16.2,sl(.6)),("she thinks she","almost",20.3,sl(.8))],
 "03c":[("START","odn",26.1,sl(.85)),("she said a","rc_p_scared",0,{}),("they needed a","px_seats1",4,H),("so she raised","rc_p_vol",0,{})],
 "03d":[("START","odn",36.5,dict(hold=1,crop=SELF)),("one month to","rc_p_month",0,{}),("she said she pulled","rc_r_fin2",3.5,H),("so she aint","px_air2",6,H),("she volunteered and","almost",9.2,H)],
 "04a":[("START","rc_a_leg1",0,H),("she told the","rc_x_chair",2,dict(hold=1,name=("Khadijo Aden Dahir","Somali Athletics Federation"))),("nasra said one","odn",40,dict(hold=1,crop=SELF))],
 "04b":[("START","minister",3,dict(hold=1,name=("Mohamed Barre Mohamud","Minister of Youth and Sports"))),("now im being","rc_p_rel",0,{}),("and the paper","minister",40,H),("a reporter called","rc_p_calls",0,{}),("and she aint","rc_x_chair",28,H)],
 "05a":[("START","rc_a_leg2",0,H),("group over all","rc_p_sent",0,{}),("and the college","rc_p_reg",0,{}),("so she flew","tele",.3,dict(hold=1,crop=cr(.6,.1,.02))),("for a team","rc_r_fin2",5,H)],
 "06a":[("START","rc_a_leg3",0,H),("then he said","rc_p_aware",0,{}),("and he suspended","odn",19.9,dict(hold=1,crop=LET)),("corruption he called","rc_p_corr",0,{})],
 "06b":[("START","almost",9.5,H),("that was a","rc_p_seen",0,{}),("nasra said it","rc_p_saw",0,{})],
 "06c":[("START","almost",20.2,H),("then the clip","px_ph1",2,H),("cant nobody remember","rc_a_drop",0,H),],
 "07b":[("START","rc_r_fin2",1.5,H),("everybody at that","px_crowd2",1,H),("she just a","almost",13.4,sl(.7)),("all them people","px_stamp",1,H),("and the only","rc_r_start",0,H)],
 "08a":[("START","px_aer2",1,H),("15 years before","rc_i_door",0,{}),("17 years old","rc_i_walk",0,{}),("her shoes was","rc_p_shoes",0,{}),("the track she","rc_p_holes",0,{})],
 "08b":[("START","rc_p_ps32",0,{}),("the whole stadium","px_ovat",1,H),("but samia wasnt","tribute",193.8,H),("she liked the","px_hij3",1,dict(hold=1,crop=cr(.86,.07,.0))),("and she never","rc_i_fifa",0,{}),("years later a","px_write",4,H)],
 "08c":[("START","px_blk2",4,H),("and aint nobody","rc_i_fifa",4,{}),("she wanted another","px_run1",1,H),("she picked she","rc_i_tower",0,{}),("in 2012 she","px_sea1",1,H),("she was 21","rc_i_door",4,{})],
 "08e":[("START","px_ph2",5,H),("samia had never","rc_p_none",0,{})],
 "09a":[("START","rc_r_wide2",2,H),("they promised the","rc_p_just",0,{}),("i looked and","px_stamp",7,H),("and nasra said","odn",42.5,dict(hold=1,crop=SELF))],
 "09b":[("START","rc_r_end",0,H),("the grown folks","rc_a_end",0,H)],
}
F_=lambda h,s="":("fact",h,s)
OVS=[
 ("START","02e",3.0,2.0,F_("13.64","Next slowest in the whole round")),
 ("airport less than","03a",.1,3.0,F_("Mogadishu, Somalia","July 2023")),
 ("years nasra said","04a",-.9,2.0,F_("2 years","Federation chair, to the BBC")),
 ("month somebody math","04a",-.2,3.3,F_("1 month","Nasra, to reporters")),
 ("15 years before","08a",.3,2.6,F_("2008")),
 ("in 2012 she","08c",.3,2.4,F_("2012")),
]
SFX_=[("START","01a",2.35,("sfx","gun",.5)),("START","01a",8.5,("sfx","shutter",.3)),("START","01b",1.5,("sfx","shutter",.28)),("START","01b",12.55,("sfx","boom",.45)),("and every person","01d",1.0,("sfx","swish",.35)),
 ("START","02a",8.4,("sfx","boom_b",.4)),("one month to","03d",.2,("sfx","tick",.25)),("START","04a",2.2,("sfx","swish",.35)),("START","05a",2.2,("sfx","swish",.33)),("and he suspended","06a",.1,("sfx","stamp",.4)),("cant nobody remember","06c",2.0,("sfx","pop",.35)),
 ("and she aint","04b",-1.2,("sfx","phone",.16)),("START","09b",2.1,("sfx","boom",.4))]
AMB_=[("01a","01d","amb_st",.3),("02a","02e","amb_st2",.28),("08b","08c","amb_st2",.14)]
MUSIC=[("N1","01a","02a",.30),("N2","02a","04a",.24),("N3","04a","07b",.28),("N4","07b","09a",.30),("N5","09a",None,.38)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0],PART[p1]-PART[p0],("amb",nm,g))
