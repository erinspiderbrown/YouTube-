"""EDL: Allyson Felix comeback. No NBC/Olympic/Diamond League/RunnerSpace/FloTrack footage. Relay handoff and tunnel are labelled animation."""
TG,JW,AM,MK,TB,FL,CR,BU,AL,OT,IM="tog_mix","jws","andmom","mackz","tbr","finalleg","coachrob","butler","alive","ottey","nFSz"
SAC,FS,SI,S12,VE,SY,RR,PN,F2,J2,AH,AT="sac22","fansac","si16","sac12","velo2","sydney","roadrio","penn15","fan200","jon22","anim_handoff","anim_tunnel"
TAGS={TG:"TOGETHXR / Sports & Ish, September 2026","togethxr":"TOGETHXR / Sports & Ish, September 2026",JW:"Just Women's Sports, August 2026",AM:"ANDMOM, October 2026",MK:"Post Run High, March 2026",TB:"2 Black Runners, July 2022",FL:"The Final Leg, April 2026",
 CR:"Coach Rob Track and Field, April 2026",BU:"Freddie Crittenden III, September 2026",AL:"11Alive, July 2024","alive_mix":"11Alive, July 2024",OT:"Black Diaspora Cinema","ott_mix":"Black Diaspora Cinema",IM:"IMO podcast, 2026",
 SAC:"Times of San Diego, April 2022",FS:"Fan video, Mt. SAC 2022",SI:"Sports Illustrated, 2016",S12:"Mt. SAC Relays, 2012",VE:"Velocity Sports Performance, 2010",SY:"LazSprint, January 2013",RR:"Robert Forster PT, 2016",PN:"Fan video, Penn Relays 2015",F2:"Fan video, April 2022",J2:"CITIUS MAG, June 2022",
 "ph_relay":"Photo: Wikimedia Commons, 2012","ph_flag":"Photo: Wikimedia Commons, 2012","ph_2017":"Photo: Wikimedia Commons, 2017","ph_2008":"Photo: Wikimedia Commons, 2008","ph_walk":"Photo: Wikimedia Commons, 2015"}
SOLO="crop=572:322:33:17"; BOX="crop=280:321:32:17"; WIN=(602,690); BUT="crop=202:360:218:0"; TWO="crop=1100:619:90:18"; BLUE="crop=728:410:277:210"; COUCH="crop=700:394:540:75"
CROPS_={TB:"crop=500:281:90:72",OT:"crop=372:209:10:14",RR:"crop=1100:619:90:0",J2:"crop=560:315:290:60",SY:"crop=960:540:220:420",BU:BUT,JW:TWO,"togethxr":"crop=870:490:57:55"}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={SAC:[(0,35.0),(50.0,194.0),(200.4,213)],RR:[(0,310.5),(329,345.5),(354,367.5),(384.5,403),(408,415.5),(425,454)],AL:[(0,49),(63,141),(156,174.8),(180.8,198.4),(209.8,373)],
 OT:[(0,14),(25,74.2),(88,115),(117.5,217)],VE:[(36,41)],SI:[(15,17.6),(52.8,59)]}
FIX=[("Allison","Allyson"),("Alison","Allyson"),("work worker was","world record was"),("constantly. like","constantly, like"),("four by four","4x4"),("like my the","like the")]
AF="Allyson Felix"
def L(ph,part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return ((ph,part),src,a,b,TAGS.get(src,""),o)
PRE_SB=(TG,.55,13.72,TAGS[TG],dict(subs=1,subfix=FIX,name=(AF,"11-time Olympic medalist")+("",)))
SB_LIST=[
 L("^","1b",JW,1886.95,1907.05,(AF,"August 2026"),crop=COUCH),
 L("^","1c",AM,1568.35,1576.6,crop=BOX,fit=WIN),
 L("^","3a",MK,126.75,144.3,(AF,"On retiring in 2022")),
 L("^","3e",TB,1171.2,1196.4,("2 Black Runners","At the 2022 meet, in Eugene")),
 L("^","4b",FL,703.95,718.85,("The Final Leg","Track and field channel")),
 L("^","5a",CR,600.4,628.1,("Coach Rob","Track coach and analyst")),
 L("^","5b",BU,1635.25,1644.75,("Aaliyah Butler","U.S. 400-meter champion"),fit=(388,690)),
 L("^","5c","alive_mix",.6,17.1,("Aaliyah Butler","July 2024, before her first Olympics")),
 L("^","5d",MK,2601.75,2625.95,(AF,"On fourth place at the Trials")),
 L("^","6c","ott_mix",.15,13.72,("Merlene Ottey","On racing at 40")),
 L("^","7b",AM,1077.65,1085.6,crop=BOX,fit=WIN),
 L("^","7c",IM,3219.45,3231.75,(AF,"IMO with Michelle Obama")),
]
SL=dict(slow=.6); H=dict(slow=.5); SOL=dict(slow=.6,crop=SOLO)
B={
 "1a":[("START",SAC,195.0,H),("more olympic medals","ph_flag",0,{}),("she got the businesses",IM,3000,SL),("she aint got nothing",SI,48.0,SL),("and she coming back",RR,321.0,dict(crop=BLUE))],
 "1b":[("START",JW,1960,dict(slow=.6,crop="crop=640:360:120:30")),("she know she aint",AL,150,SL),("so how you make",SI,36.0,{}),("well she got that",MK,600,SL)],
 "1c":[("START","obj_pool",0,{}),("she aint even say",VE,.2,dict(slow=.8)),("and the pool aint",AT,0,{}),("the pool is somebody","obj_pool",7,{}),("and im gonna be real",SAC,37.0,H),("but i feel like",MK,2590,SL),("if allyson in that","obj_chairs",0,{}),("and the crazy part",FS,28.6,SL)],
 "2a":[("START",SI,.6,SL),("she went to her first",SI,9.0,SL),("she went to five","ph_2008",0,{}),("seven of them","ph_relay",0,{}),("she had a little girl",RR,347.5,{}),("folks were saying",RR,370,{}),("and she got second",SI,38,SL),("and went over there",VE,21.6,dict(slow=.7)),("then she got a gold","obj_baton",0,{}),("if you wrote that",S12,16.0,SL),("that was the perfect","ph_walk",0,{})],
 "2b":[("START","obj_spikes",0,{}),("one more season",SAC,40.0,H),("and i believe",MK,900,SL)],
 "3a":[("START",FS,1.0,{}),("she go to nationals",SY,77.0,dict(slow=.7)),("and i aint mad",RR,405,H),("they still took her","ph_2017",0,{})],
 "3b":[("START",PN,3.0,{}),("two dudes",AH,3.2,{}),("and the girl on your",J2,98,{}),("they ran the fastest",J2,36,{}),("then the final",AT,3.5,{}),("allyson is",SAC,45.5,dict(slow=.4)),("and the team that","obj_baton",3,{})],
 "3c":[("START",S12,5.0,SL),("but somebody had to",J2,66,SL),("and that was supposed",FS,32.0,SL),("she went home","obj_wings",0,{})],
 "3d":[("START",SY,9.0,dict(crop="crop=960:540:260:300")),("and even back then",TB,1138,SL)],
 "3e":[("START",SAC,46.4,dict(slow=.4)),("she got a gold medal",SI,43.0,SL),("so this right here",IM,3233,SL),("she already came",RR,417,dict(slow=.8))],
 "4a":[("START",MK,904.3,SL),("go look at the rule","obj_rule",0,{})],
 "4a2":[("now who you know","ph_relay",2,{}),("i aint saying they",AM,743,SOL)],
 "4b":[("START",F2,8.4,{}),("they got tickets",PN,43,{}),("you really think",IM,3240,SL),("so some girl",AT,2.5,{})],
 "5a":[("START",PN,24,{}),("because they the ones",FS,34.8,{}),("this iulia",AL,50,{}),("she still trained",AL,175,dict(slow=.7)),("she ran 48",AL,142,{}),("its only three",AL,200,{}),("allysons best",SI,12.0,H),("and she was 29",RR,375,{}),("this girl done",AL,56,SL)],
 "5b":[("START",AL,203,SL)],
 "5c":[("START",AL,148,SL),("she grew up",IM,3010,SL),("its the ones",AT,1.0,{}),("look at the final","obj_results",0,{}),("them the girls","obj_chairs",4,{}),("cause aint none",PN,66,{}),("and dont take it",IM,3228,SL)],
 "5d":[("START",MK,2590.5,dict(slow=.45,hold=1)),("so she know exactly",RR,349,dict(slow=.5)),("she done watched",SI,20.0,dict(slow=.4)),("and she still wanna",SY,81,H)],
 "6a":[("START",OT,20.0,H),("2000 olympics","obj_y2000",0,{}),("then right before",OT,75,SL),("and they put",OT,82,SL),("they said the girl","obj_y2000",13,{})],
 "6b":[("START",PN,8,{}),("and you want to know",OT,84,SL)],
 "6c":[("START",IM,3224-215,SL),("be fair",OT,78,dict(slow=.55,hold=1)),("it worked out",OT,115.2,dict(slow=.4)),("but that other girl","obj_y2000",2,{}),("you dont get that back","obj_baton",5,{})],
 "7a":[("START",AM,747,SOL),("she tell you",MK,132,SL)],
 "7b":[("START",JW,1975,SL),("and i get it",RR,312,dict(slow=.6,crop=BLUE)),("but listen",S12,22,SL)],
 "7c":[("START",IM,3236,SL),("you know who","obj_chairs",9,{}),("thats her contract",PN,68,{}),("you cant be",SY,78.5,dict(slow=.6))],
 "8a":[("START",MK,140,SL),("if allyson show up",VE,1.0,dict(slow=.8)),("and finish top",SI,28.5,H),("ill make the","ph_2008",2,{}),("but if she get","obj_pool",8,{}),("that aint inspiring",SAC,44.0,dict(slow=.3)),("and as far as",RR,417.5,dict(slow=.9))],
 "8b":[("START",FS,4,{}),("she from the city","ph_walk",1,{}),("she could light","ph_flag",1,{}),("she could sit up",PN,44,{}),("let the young girls",AH,3.0,{}),("cause one of them","obj_chairs",7,{}),("so i wanna know",SAC,195.2,dict(slow=.28,hold=1))],
}
OPEN=[(("8b",11.0),("8b",15.2))]
N=("note","Animation")
OVS=[("START","1a",.3,4.2,("fact","41 years old","42 when the 2028 Olympics start")),
 ("she went to her first","2a",.1,3.6,("fact","Athens, 2004","Silver in the 200 meters, age 18")),
 ("and went over there","2a",.2,3.8,("fact","49.46","Bronze in the 400 meters, 2021")),
 ("they finished 6","0",0,0,None),
 ("she go to nationals","3a",.6,4.4,("fact","6th in the 400","2022 national championships")),
 ("START","3b",.2,3.8,("fact","July 15, 2022","World Championships, Eugene, Oregon")),
 ("and the girl on your","3b",.2,4.2,("fact","Wadeline Jonathas","Ran the mixed relay heat")),
 ("and the team that","3b",.3,4.6,("fact","Bronze, 0.34 from gold","Mixed 4x400 final")),
 ("START","3d",.2,3.2,("fact","July 23, 2022","Women's 4x400 heat")),
 ("this iulia","5a",.2,3.4,("fact","Aaliyah Butler","22 years old, trains at Georgia")),
 ("she ran 48","5a",.1,3.6,("fact","48.84","July 2026")),
 ("allysons best","5a",.1,3.8,("fact","49.26","Allyson Felix, August 2015")),
 ("START","6a",.1,3.0,("fact","Merlene Ottey","Jamaica, Sydney 2000, age 40")),
 ("be fair","6c",.1,4.2,("fact","Merlene Ottey","Relay silver and 100-meter bronze, Sydney 2000")),
 ("so i wanna know","8b",.6,30,("last","Allyson Felix","Should she take the spot?")),
 ("and the pool aint","1c",.1,2.2,N),("two dudes","3b",.1,2.2,N),("then the final","3b",.1,3.2,N),("so some girl","4b",.1,2.4,N),("its the ones","5c",.1,2.2,N),("let the young girls","8b",.1,2.4,N)]
OVS=[o for o in OVS if o[4]]
SFX_=[("and the phone rang","3c",.35,("sfx","phone",.30)),("the pool is somebody","1c",.1,("sfx","paper",.28)),("go look at the rule","4a",.0,("sfx","paper",.28))]
AMB_=[("3a","3c","amb_stadium",.12),("3c","3d","amb_night",.12),("4a","4b","amb_office",.10),("4b","5a","amb_stadium",.10),("6b","6c","amb_stadium",.10),("8b","END","amb_stadium",.12)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,PART[p] if ph=="START" else a(ph,PART[p]-.3,win=34)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O((PART[p] if ph=="START" else a(ph,PART[p]-.3,win=34))+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(a(ph,PART[p]-.3,win=34)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,(PART[p1] if p1!="END" else max(PART.values())+34)-PART[p0],("amb",nm,g))
