"""EDL: Rae Edwards. No NBC/Olympic/Diamond League/RunnerSpace/FloSports footage. Show clips w/b/t/m* have the TV behind him defocused."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
def c43(w,x,y): return f"crop=iw*{w}:iw*{w}*9/16:iw*{x}:ih*{y}"
RT="RaesTake TV"; SY="10.16: The Monzavous Edwards Story"
TAGS={"lievin":"Li\u00e9vin, France, 2010","zagreb":"HRT, Zagreb 2010","linz":"ORF, Linz 2004","istaf":"Fan video, Berlin 2010","daegu":"Fan video, Daegu 2011","val60":"Fan video, Valencia 2009","uber200":"Fan video, Uberl\u00e2ndia","ntx":"Fan video, Texas","semi09int":"Berlin, August 2009","wh09":"Viewer video, Berlin 2009",
 "story":SY,"dyna":"DynaMAXX","mill":"SMU Locomotor Performance Lab","lock":"Rae Edwards speaking to football players","selfrun":RT,"blocks":RT,"promo":"Training video","bromint":RT,"kick":"Rae Edwards, podcast interview",**{k:RT for k in "w1 w2 w3 w4 w5 w6 w7 b1 b2 b3 b4 b5 t1 t2 t3 t4 m1 m2 m5".split()}}
WC=cr(.80,.14,.10); BC=cr(.82,0,.10); TC=cr(.80,0,.18); SC="crop=iw*0.88:ih*0.86:iw*0.06:ih*0.07"
CROPS_={"lievin":cr(.92,.04,.04),"zagreb":c43(.89,.05,.17),"linz":c43(.90,.02,.20),"semi09int":c43(1,0,.05),"story":SC,"dyna":cr(.88,.10,.03),"selfrun":cr(.80,.07,.14),"val60":c43(1,0,.12),"uber200":c43(1,0,.12),"ntx":c43(1,0,.10),"wh09":cr(.80,.10,.04,.76),"lock":cr(.94,.03,.02),"blocks":cr(.92,.04,.04),
 **{k:WC for k in "w1 w2 w3 w4 w6 w7".split()},"w5":cr(.80,0,.10),**{k:BC for k in "b1 b2 b3 b4 b5".split()},**{k:TC for k in "t1 t2 t3 t4".split()},"m1":cr(.84,.08,.08),"m2":cr(.84,.08,.08),"bromint":cr(.80,0,0),"m5":cr(.84,.08,.08)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"zagreb":[(0,106),(124.5,190),(222,262),(300,400)],"linz":[(4.6,14),(38,51)],"istaf":[(0,4.5),(94,101)],"lievin":[(14,78),(105,172),(180,193)],"mill":[(0,6.5)],"story":[(0,8)]}
FIX=[("Ray","Rae"),("Ray's","Rae's"),("10 -72","10.72"),("Championships","Championships"),("tide","time"),("in warehouse","in a warehouse"),("trying to give","tryin' to give")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return (tuple(part[1:].split("|")) if part[0]=="~" else (part,) if part=="END" else ("^",part),src,a,b,TAGS.get(src,""),o)
N="Rae Edwards"
PRE_SB=("t1",2.25,7.29,RT,dict(subs=1,subfix=FIX,crop=TC,name=(N,"RaesTake TV, 2021","")))
SB_LIST=[
 L("02b","story",2181.60,2195.48,(N,"On his first year of track")),
 L("03c","w1",1.42,9.88,(N,"On going into the Army")),
 L("04b","w2",1.60,13.22,(N,"On nationals, 2003")),
 L("04c","w3",1.80,9.90),
 L("04d","w4",1.50,14.85),
 L("05c","story",1308.66,1318.70,(N,"On coming home from Europe")),
 L("06a","semi09int",13.88,23.20,(N,"At the World Championships, Berlin 2009")),
 L("06b","b1",3.15,7.55,(N,"On New York, May 31, 2008")),
 L("06c","b2",3.98,14.05),
 L("07b","story",1986.72,1994.25,(N,"After his 2012 injury")),
 L("07b","story",1872.45,1880.38),
 L("07b","story",1888.15,1895.85),
 L("08c","kick",945.78,956.88,(N,"On running for Nigeria"),vsrc="obj_green",vss=0),
 L("~and his hometown|09d","kick",1803.60,1812.95,(N,"On missing Rio"),vsrc="obj_mail",vss=1),
 L("10a","story",2667.95,2684.95,(N,"On coming home to Opelika")),
 L("10b","t2",2.25,10.98,(N,"April 2021")),
 L("10c","m1",2.36,9.45,(N,"May 2021")),
 L("10d","bromint",882.0,886.95,("Trayvon Bromell","With Rae, August 2021")),
 L("END","w5",7.08,9.42),
]
H=dict(hold=1)
B={
 "01a":[("START","lievin",7.6,{}),("he was 19 years","obj_juco",0,{}),("running times","val60",20,{})],
 "01b":[("START","t3",1,{}),("they know him as","m2",1,{})],
 "01c":[("START","obj_clock",0,H),("he had a nike","zagreb",108,{}),("and he lost every","obj_ware",0,{}),("then at 35","obj_bags",0,{}),("and he still aint","obj_paper",0,{})],
 "02a":[("START","obj_trailer",0,H),("and he wasnt even","obj_helmet",0,H)],
 "02b":[("START","story",2200.5,{}),("and it was this","obj_helmet",7,{}),("and he had to","story",1621,{})],
 "03a":[("START","lock",150,{}),("ray aint take that","obj_juco",3,H),("and that first year","obj_medals",0,{})],
 "03b":[("START","selfrun",250,{}),("and he did something","story",1540,{})],
 "03c":[("START","obj_boots",0,{}),("and he signed up","obj_class",0,{})],
 "04a":[("START","obj_contract",0,{}),("first round they put","linz",16.0,{}),("then in the semis","linz",21.5,{})],
 "04b":[("START","obj_contract",6,{}),("so he called his","obj_flip",0,{})],
 "04c":[("START","linz",28.0,{}),("he got two people","linz",32.5,{}),("and right at the","obj_tape",0,H)],
 "04d":[("START","story",1500,{}),("he aint make the","obj_tape",7,H)],
 "05a":[("START","obj_check",0,{}),("i think that was","dyna",20,{}),("i really feel like","obj_shake",0,{}),("cause its dudes running","ntx",62,{}),("it aint always who","obj_shake",6,{})],
 "05b":[("START","lievin",80,{}),("ran bad and","lievin",193.5,{}),("and he say as","obj_jail",0,H)],
 "05c":[("START","istaf",16,{}),("he got two pan","obj_stick",0,{}),("and in 2009","dyna",334,{}),("and went to the","wh09",163,{})],
 "06a":[("START","obj_lane8",0,{}),("they got the","istaf",30,{}),("and it was this","obj_lane8",7,{})],
 "06b":[("START","obj_clock",5,H)],
 "06c":[("START","dyna",440,{}),("all he wanted to","zagreb",207,{}),("cause nobody was","istaf",57,{})],
 "07a":[("START","daegu",4,{}),("in 2012 he got","dyna",250,{}),("and if you dont","obj_check",7,{})],
 "07b":[("START","obj_beans",0,H),("and then it got","story",1505,{}),("in 2013 he had","obj_hosp",0,H),("them gold teeth","w7",1,{})],
 "07c":[("START","obj_bus",0,H),("just to teach a","blocks",470,{})],
 "08a":[("START","mill",7.2,dict(fit=(1023,690),hold=1)),("they put him on","mill",12,dict(fit=(1023,690),hold=1))],
 "08b":[("START","obj_green",5,{}),("he was 33","story",1510,{})],
 "08c":[("START","story",1515,{}),("but i also think","obj_shake",3,{}),("he aint had no","lock",186,{}),("he aint never said","dyna",120,{})],
 "08d":[("START","obj_medals",5,{}),("he won a bronze","obj_stick",6,{})],
 "09a":[("START","selfrun",330,H),("everybody told him he","lock",200,{}),("he went to a","obj_juco",7,{}),("and then he went","obj_list",0,H)],
 "09b":[("START","obj_bags",5,H),("and a week before","obj_list",6,{})],
 "09c":[("START","obj_paper",3,{}),("the way ray tell","story",1530,{}),("they got it fixed","obj_paper",8,{}),("he got the email","obj_mail",0,H)],
 "09d":[("START","story",1620,{}),("and his hometown","selfrun",300,{})],
 "10a":[("START","blocks",550,{}),("he trained people","blocks",432,{}),("and then in april","obj_cam",0,H)],
 "10b":[("START","t4",1,{}),("three weeks later","bromint",300,dict(crop="crop=iw*0.46:ih*0.46:iw*0.29:ih*0.15")),("ray looked at how","m2",6,{})],
 "10c":[("START","m5",5.6,{}),("and guess who he","bromint",176,{})],
 "10d":[("START","t4",6,{}),("some of them runners","lock",177,{}),("but i look at","lievin",98,{}),("he know what it","zagreb",212.5,{})],
 "11a":[("START","dyna",410,{}),("he got paid early","obj_contract",4,{}),("and then when he","istaf",60,{}),("he lost it cause","obj_list",7,{})],
 "11b":[("START","semi09int",.3,{})],
}
OPEN=[(("06b",0),("06b",5)),(("09b",2),("09b",8))]
F_=lambda h,s:("fact",h,s)
OVS=[("he was 19 years","01a",.2,4.2,F_("Junior college, Alabama","2000")),
 ("START","01c",.2,4.0,F_("9.72","New York, May 31, 2008. The world record")),
 ("START","02a",.3,4.4,F_("Opelika, Alabama","Born May 7, 1981")),
 ("and that first year","03a",.2,4.6,F_("100 and 200 champion","NJCAA nationals and US Juniors, 2000")),
 ("START","03c",.2,4.0,F_("Out of the Army, 2002","")),
 ("START","04a",.2,4.2,F_("US Championships, 2003","Palo Alto, California")),
 ("then in the semis","04a",.2,3.6,F_("One hundredth, twice","As Rae tells it")),
 ("START","04d",.1,4.2,F_("6th place","US Championships final, 2003")),
 ("START","05a",.2,3.6,F_("$75,000","What Rae says Nike offered")),
 ("he got two pan","05c",.1,2.4,F_("2 Pan American Games medals","4x100 bronze, 2007 and 2011")),
 ("and in 2009","05c",.1,4.4,F_("3rd at nationals, 2009","10.00, wind-aided")),
 ("START","06a",.2,4.2,F_("New York, May 31, 2008","Lane 8")),
 ("START","06b",.3,4.2,F_("Usain Bolt, 9.72","World record")),
 ("in 2013 he had","07b",.2,4.2,F_("Mouth wired shut, 3 months","2013")),
 ("START","08a",.3,4.6,F_("25.3 mph","SMU lab, January 30, 2014")),
 ("START","08b",.1,3.6,F_("2014","From the USA to Nigeria")),
 ("he won a bronze","08d",.1,4.2,F_("African Championships, 2014","100m bronze, 4x100 gold")),
 ("he went to a","09a",.1,4.4,F_("10.16","The Olympic standard, on the dot")),
 ("and a week before","09b",.1,4.2,F_("Rio, August 2016","Men's 100m entry list")),
 ("and then in april","10a",.2,4.2,F_("RaesTake, April 2021","")),
 ("he know what it","10d",.1,3.8,F_("10.00","Rae's personal best"))]
SFX_=[("then in the semis","04a",.1,("sfx","beep",.25)),("and then he went","09a",.1,("sfx","paper",.5)),("START","09c",.05,("sfx","paper",.45)),("START","06b",.05,("sfx","boom_b",.4))]
AMB_=[("04c","04d","amb_crowd",.3),("06a","06b","amb_rain",.5),("06b","06c","amb_rain",.5),("07a","08a","amb_ware",.4),("01c","02a","amb_crowd",.25),("08d","09b","amb_crowd",.22)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
