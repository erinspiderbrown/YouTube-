"""EDL: Shawn Barber. Real ruling pages + objects from the night + independent/college/news footage.
No NBC/Olympic/Diamond League/NCAA broadcast/World Championships broadcast/RunnerSpace/FloSports footage."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
def c43(w,x,y): return f"crop=iw*{w}:iw*{w}*9/16:iw*{x}:ih*{y}"
RU="SDRCC ruling DT 16-0249, public record"
TAGS={"drake16":"Drake Relays, April 2016","ztv":"ZTV Sports Report","macfeat":"MAC profile","panam1":"CBC, July 2015","panam2":"CBC News, July 2015","cbcqa":"CBC Sports, 2015","akronfeat":"University of Akron","conv15":"Akron pole vault convention, 2015","conv17":"University of Akron, January 2017",
 "canpress":"The Canadian Press, 2015","khou":"KHOU 11, January 2024","six1":"sixmeterhigh.com, January 2016","six2":"Pole Vault Summit, January 2016","schland":"Street vault meet","belton15":"321 Action Video","belton16":"321 Action Video","expo12":"December 2012",
 **{f"obj_d_{k}":RU for k in "cover ad asked money makeup tylenol lab four intent broker risky nofault decl known craig premed stress".split() if k in ("cover","stress","tylenol")}}
CROPS_={"drake16":cr(.84,0,.08),"ztv":cr(.70,.15,.02),"macfeat":cr(.92,.04,.03),"panam1":cr(.62,.19,.02),"panam2":cr(.62,.19,.11),"cbcqa":cr(.52,0,0),"akronfeat":cr(.92,.04,.03),"conv15":cr(.92,.04,.03),"conv17":cr(.74,.13,0),
 "six1":cr(.80,.20,.0),"six2":cr(.74,.22,.0),"belton15":cr(.82,.0,.02),"belton16":c43(.94,0,.12),"expo12":cr(.70,.14,.12),"canpress":cr(.76,.12,.0)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"schland":[(0,8),(93.5,104),(114,131),(151,157.5),(172,178),(277,284),(311,340)],"conv17":[(0,29.5),(37,69),(76,114)],"conv15":[(0,15),(77.5,109)],"six1":[(0,6.6)],"panam1":[(43,55),(77.5,87)],"cbcqa":[(0,101)],"canpress":[(0,5.6),(49.2,56)],"macfeat":[(16.5,25)],"belton15":[(0,8.5)],"belton16":[(0,6),(78,95)]}
FIX=[("Sean Barber","Shawn Barber"),("Pan America","Pan Am"),("545.","5.45.")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return (tuple(part[1:].split("|")) if part[0]=="~" else (part,) if part=="END" else ("^",part),src,a,b,TAGS.get(src,""),o)
N="Shawn Barber"
PRE_SB=("drake16",48.95,52.15,TAGS["drake16"],dict(subs=1,subfix=FIX,name=(N,"April 2016, ten weeks before","")))
SB_LIST=[
 L("~world champion at|02a","ztv",19.45,23.45),
 L("~and that next|02a","canpress",6.75,14.3,(N,"After winning the 2015 world title in Beijing")),
 L("02b","six2",1.0,12.5,None,subs=0),
 L("02c","macfeat",61.95,74.95,(N,"On competing")),
 L("04c","akronfeat",89.5,98.15,("Dennis Mitchell","Barber's college coach, Akron")),
 L("05b","panam2",180.4,203.65,(N,"On the Pan Am Games final, July 2015")),
 L("07c","cbcqa",202.2,212.8,(N,"2015")),
 L("~he jumped|08a","akronfeat",156.7,161.9,(N,"")),
 L("08b","canpress",34.1,48.45,(N,"August 2015")),
 L("09a","conv17",115.15,128.3,(N,"January 2017")),
 L("09d","khou",0.0,14.9,None,subs=0),
]
H=dict(hold=1)
B={
 "01a":[("START","obj_v_city",0,{}),("casual encounters","obj_v_typing",0,{}),("he the world","schland",196,{}),("and the biggest","obj_pit",0,{})],
 "01b":[("START","obj_v_corridor",0,{}),("and the people","obj_d_cover",0,{}),("the public","obj_v_stadium",0,{})],
 "01c":[("START","obj_d_craig",0,{}),("so imma","obj_v_elevator",0,{}),("and imma","obj_v_pages",0,{})],
 "02a":[("START","obj_barn",0,{}),("world champion at","schland",291,{}),("and that next","six1",9,{}),("for a pole","belton16",60,{})],
 "02b":[("START","obj_laptop",0,{}),("he said he","obj_d_ad",0,{}),("and at the","obj_hearing",0,{})],
 "02c":[("START","obj_d_stress",0,{}),("and the reason","obj_laptop",7,{})],
 "02d":[("START","obj_v_typing",0,{}),("a man sending","obj_phone",0,{}),("and shawn figured","schland",105.5,{})],
 "03a":[("START","obj_v_pages",3,{}),("the man is","obj_d_money",0,{}),("she testified","obj_chair",0,{})],
 "03b":[("START","obj_vodka2",0,{})],
 "03c":[("START","obj_clock",0,{}),("a minute or","obj_v_bathdoor",0,{}),("its a tylenol","obj_bathroom",0,{}),("she pinched","obj_d_tylenol",0,{})],
 "03d":[("START","obj_v_bathdoor",3,{}),("so he sit","obj_d_makeup",0,{}),("she come out","obj_drink",0,{})],
 "03e":[("START","obj_d_decl",0,{}),("but he never","obj_d_asked",0,{}),("he said she","obj_vodka2",7,{})],
 "03f":[("START","obj_v_corridor",3,{}),("aint no money","obj_d_money",2,{}),("and he was","obj_v_elevator",1,{})],
 "04a":[("START","belton15",14,{}),("he said he","obj_bottles",0,{})],
 "04b":[("START","schland",204,{})],
 "04c":[("START","obj_v_lab",0,{}),("now if you","obj_truck",0,{}),("but in track","obj_d_lab",0,{})],
 "04d":[("START","obj_letter",0,{}),("the opening","obj_v_stadium",2,{}),("and they was","obj_d_four",0,{})],
 "05a":[("START","panam1",55.5,{}),("and he told","panam1",24,{})],
 "05b":[("START","obj_sunscreen",0,{}),("he just said","schland",140,{})],
 "06a":[("START","obj_hearing",6,{}),("they even","obj_d_intent",0,{}),("problem was","obj_v_corridor",1,{})],
 "06b":[("START","obj_d_premed",0,{}),("off an online","obj_d_broker",0,{}),("they wanted him","obj_chair",7,{})],
 "06c":[("START","conv15",66,{}),("whatever in","obj_bottles",7,{})],
 "06d":[("START","obj_phone",6,{}),("and it was","obj_restaurant",0,{}),("so they already","obj_v_pages",2,{})],
 "06e":[("START","obj_chair",3,{}),("she said it","obj_d_known",0,{}),("take her","obj_bathroom",6,{})],
 "07a":[("START","obj_d_risky",0,{}),("and then he","obj_d_nofault",0,{}),("he aint sit","conv15",45,{})],
 "07b":[("START","obj_d_known",3,{}),("but they still","obj_results2",0,{})],
 "07c":[("START","obj_v_stadium",0,{}),("he finished","obj_pit",3,{})],
 "07d":[("START","obj_livingtv",0,{}),("it aint come","obj_d_cover",3,{}),("now he was","schland",189,{}),("but a dude","obj_v_lab",2,{}),("and people had","obj_livingtv",7,{})],
 "07e":[("START","panam1",71.5,dict(slow=.8,hold=1)),("the federation","obj_hearing",2,{})],
 "08a":[("START","akronfeat",131.5,{}),("he jumped","obj_barn",7,{})],
 "08b":[("START","schland",62,{}),("a memo","obj_memo",0,{})],
 "08c":[("START","obj_hallway",0,{}),("it was reported","obj_prison",0,{})],
 "08d":[("START","obj_memo",7,{}),("sean was a","obj_barn",3,{}),("but non","obj_hallway",7,{})],
 "09a":[("START","conv17",131,{}),("8th at","obj_pit",6,{}),("he won a","schland",160,{}),("but he never","six1",21,{})],
 "09b":[("START","obj_phone",2,{}),("it dont change","obj_v_pages",1,{}),("that woman","obj_chair",5,{})],
 "09c":[("START","belton16",8,{}),("and that was","obj_pit",9,{}),("four years later","obj_house",0,{})],
 "09d":[("START","obj_house",3,H),("the exact","belton16",30,{})],
 "10a":[("START","schland",233,{}),("but i also","obj_drink",6,{}),("he put drug","obj_d_ad",1,{}),("and then he","obj_v_bathdoor",1,{})],
 "10b":[("START","obj_d_nofault",2,{}),("that national","obj_results2",3,{}),("it still","obj_medal",6,H)],
}
OPEN=[(("03c",3.5),("03c",13)),(("07c",.2),("07c",4.5))]
F_=lambda h,s:("fact",h,s)
OVS=[("START","01b",.2,3.6,("note","Objects and rooms in this film are re-created")),
 ("START","01a",.3,3.4,F_("July 8, 2016","Edmonton, the night before the Canadian Championships")),
 ("and that next","02a",.2,4.0,F_("6.00 m","Reno, Nevada, January 15, 2016")),
 ("START","03b",.2,4.2,F_("26 ounces of vodka","From the woman's testimony")),
 ("START","04a",.3,4.0,F_("July 9, 2016","Canadian Championships, Edmonton")),
 ("now if you","04c",.3,5.5,F_("100 ng/mL","US truck driver confirmation cutoff, 49 CFR 40.85. Barber: 96")),
 ("the opening","04d",.2,3.2,F_("August 5, 2016","Rio Olympics opening ceremony")),
 ("START","05a",.3,3.6,F_("Pan Am gold, 5.80 m","Toronto, July 2015")),
 ("and it was","06d",.2,4.2,F_("Richard Gasquet","French tennis player, cleared in 2009")),
 ("START","07c",.3,3.6,F_("August 15, 2016","Olympic final, Rio de Janeiro")),
 ("a memo","08b",.2,4.2,F_("November 5, 2015","Athletics Canada memo on George Barber")),
 ("8th at","09a",.1,2.6,F_("8th, London 2017","World Championships")),
 ("he won a","09a",.1,3.4,F_("Silver, Gold Coast 2018","Commonwealth Games")),
 ("four years later","09c",.2,3.4,F_("January 17, 2024","Shawn Barber was 29")),
 ("that national","10b",.3,4.2,F_("2016 Canadian title","Still disqualified"))]
SFX_=[("casual encounters","01a",.2,("sfx","typing",.5)),("START","03c",.1,("sfx","ding",.4)),("START","03d",.0,("sfx","door",.5)),("and he was","03f",.1,("sfx","ding",.35)),("START","06b",.05,("sfx","paper",.5)),("START","08b",3.4,("sfx","paper",.45)),("START","07a",.05,("sfx","paper",.45))]
AMB_=[("04a","04b","amb_crowd",.5),("07c","07d","amb_crowd",.45),("09a","09b","amb_crowd",.35)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
