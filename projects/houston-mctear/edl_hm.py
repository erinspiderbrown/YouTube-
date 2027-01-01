"""EDL: Houston McTear, told backwards. A railroad track with a painted milepost for every jump in time (rc_j_*), real photos and film of him (rc_h_*, rep76, comeback),
the July 1975 Track & Field News interview with his own lines lifted out (rc_p_*), a stopwatch that runs the real nine seconds (rc_o_watch_*), labelled recreations."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
REC="Recreation"; NS="\u201c9 Seconds\u201d film project"; TF="Track & Field News, July 1975"; SM="Santa Monica, 1984"
TAGS={"rep76":"Sprint report, 1976","comeback":"Historic Films, 1974","brussels":"INA, 1979","crockett":"Ivory Crockett, 9.0, 1974","party":NS,"roy":NS,"devers":NS,"devers_g":NS,"nine1":NS,"marques":NS,
 "will74":"Indoor sprint, 1974","sm84":SM,"sm81":"Santa Monica, 1981","bakerdrive":"Baker, Florida","pier92":"Santa Monica Pier","storm83":"KCBS, 1983"}
for k in "melrose runbw whoosh clip75 finish75 headline plaque aliair harold1 harold2 taping face card baker haglund crouch relay award alitc side shoe coach tapebreak close".split(): TAGS["rc_h_"+k]=NS
TAGS["rc_h_sicover"]="Sports Illustrated, March 6, 1978"
for k in "tfn size foot sprints still tape".split(): TAGS["rc_p_"+k]=TF
for k in "park_night underpier sandwich payphone window81 teller shoes shack brickhouse van sawmill contracts jail tv straight75 indoor91 police desk79 check check0 pride watch0 watch_run watch_fast watch_hold".split(): TAGS["rc_o_"+k]=REC
for k in "track back window pier".split(): TAGS["rc_a_"+k]=REC
P43="crop=950:534:165:80"
CROPS_={"rep76":P43,"comeback":"crop=928:522:0:52","brussels":"crop=940:529:150:110","crockett":"crop=900:506:170:120","sm84":"crop=1290:726:315:150","sm81":"crop=1410:793:255:170","pier92":"crop=636:358:2:70","will74":"crop=680:382:6:50","storm83":"crop=920:518:170:60"}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"rep76":[(10,13),(22,23),(168,169.4),(197.5,201)]}
def L(part,src,a,b,nm,en,**o):
    o.setdefault("raw",1); o["en"]=en
    if nm: o["name"]=(nm[0],nm[1],nm[2] if len(nm)>2 else "")
    return (("^",part),src,a,b,TAGS[src],o)
PRE_SB=("party",64.5,78.35,NS,dict(cuts=[(11.0,13.0,"rep76",179.3,P43)],fin=.05,fout=.25,en=[(64.7,"Houston McTear was Carl Lewis before Carl Lewis."),(67.5,"And my friends and I, we were all about, Carl who?"),(70.4,"It's this guy down in Florida, Houston McTear,"),(72.6,"who races locomotives."),(73.9,"He races locomotives! Like, who races locomotives?"),(76.2,"In cut-off pants and basketball shoes.")]))
SB_LIST=[   # the clip plays right BEFORE the named part
 L("02a","roy",7.95,12.25,("Roy Hamilton","First-round pick, Detroit Pistons","R"),[(8.1,"This is one of the most"),(9.4,"extraordinary stories in sports.")],cuts=[(0,1.2,"rc_h_close",1,"")]),
 L("03a","roy",25.1,33.6,None,[(25.2,"He hit a place. He didn't have a lot of people in his life"),(27.7,"that were guiding him,"),(28.8,"and it took his life in a totally different direction."),(31.6,"When you hit rock bottom, where do you go?")],cuts=[(0,1.2,"rc_h_plaque",3,""),(3.0,5.6,"rc_h_baker",1,"")]),
 L("04a","marques",49.86,61.45,("Marques Johnson","Five-time NBA All-Star","R"),[(50.0,"For me, Muhammad Ali was a hero of mine, growing up in the '60s and '70s,"),(53.9,"and to see how Harold Smith was able to pull"),(56.8,"the wool over everybody's eyes,"),(58.9,"it's just an intriguing part of this story.")],vmax=4.1,lock=(.05,.3),cuts=[(3.9,7.0,"rc_h_harold2",1,""),(7.0,99,"rc_h_aliair",2,"")]),
 L("05b","party",54.1,64.56,None,[(54.8,"Houston McTear came out of nowhere to run the times that he did"),(58.4,"and to capture the imagination, not only of track and field,"),(61.0,"but just everybody. As a basketball player,"),(62.7,"I was just amazed at some of the stuff he was doing.")],cuts=[(0,2.0,"rc_h_whoosh",1,"")],lock=(.45,.32),vmax=9.9),
 L("08a","comeback",95.88,107.47,("The same kid, one year earlier","Announcer, US vs. USSR juniors, 1974"),[(96.1,"Let's watch again, especially that lane three,"),(99.9,"where Houston McTear comes out of the blocks"),(101.9,"like he was shot out of a cannon."),(103.6,"Tremendous. He used those blocks well."),(105.7,"There's the arms, powerful drive.")],lock=(.16,.07)),
 L("09b","devers_g",15.86,35.28,("Gail Devers","Two-time Olympic 100m champion","R"),[(16.1,"Being homeless, coming from Baker, Florida,"),(17.9,"and for me to actually have walked with him to where his house was,"),(21.1,"and knowing how he used to race a train."),(25.4,"And his goal was, you know, he's going to beat this thing one day."),(28.9,"And going out there, setting that as a goal,"),(31.3,"and seeing himself slowly, but seeing him getting"),(33.9,"closer and closer and closer.")],
   cuts=[(0,2.3,"devers",17.05,cr(.9,.05,.05)),(2.3,5.2,"rep76",173.6,P43),(5.2,9.75,"rep76",178.5,P43),(14.0,99,"rep76",181.6,P43)],lock=(.09,.06),vmax=17.3),
 L("11a","nine1",31.68,47.0,None,[(31.8,"Most sports stories we've talked about, all the movies you've seen over the years,"),(37.6,"generally the formula is, you know,"),(39.9,"underdog overcomes great odds to become a success."),(44.1,"Houston actually did that in his life twice.")],cuts=[(0,1.5,"rc_h_tapebreak",3,"")],eny=1046),
 L("11c","marques",20.95,27.0,("Marques Johnson","","R"),[(21.1,"The way he runs, I mean, just kind of eating up the track"),(23.5,"with each and every step."),(24.6,"Running with a purpose, running with a desperation.")],vmax=5.6),
]
H=dict(hold=1); Z=lambda s:dict(hold=1,slow=s)
B={
 "01a":[("START","rc_o_police",0,{}),("homeless man","rc_o_park_night",0,{}),("he'd been sleeping","sm84",300,H),("free sandwiches","rc_o_sandwich",0,{}),("he got a stray","rc_a_pier",0,H)],
 "01b":[("START","rc_h_tapebreak",0,{}),("100 yards in","rc_o_watch_fast",0,{}),("in high school","rc_h_baker",0,{}),("the fastest man in","rc_h_plaque",0,{}),("to this day","comeback",63,H),("ima tell","rc_a_track",0,H),("cause if i","rc_a_back",0,H)],
 "02a":[("START","rc_j_1988",0,{}),("he slept by","sm84",216,H),("under the pier","rc_o_underpier",0,{}),("little strip of","sm84",232,H),("said the cocaine","rc_h_face",0,{})],
 "02b":[("START","rc_o_payphone",0,{}),("seven brothers","bakerdrive",560,H),("all he had to","rc_o_payphone",4.5,{}),("years later he","rc_h_side",0,{}),("in capital letters","rc_o_pride",0,{})],
 "02c":[("START","sm84",66,H),("after that arrest","rc_o_police",4,{}),("they was making","rc_h_shoe",0,{}),("he pled guilty","rc_h_crouch",0,{})],
 "03a":[("START","rc_j_1981",0,dict(mid=1)),("houston go out","rc_a_window",.1,H),("one of the agents","rc_o_window81",0,{}),("but he can move","rep76",178.9,H)],
 "03b":[("START","rc_h_alitc",0,{}),("they wanted the man","rc_h_harold1",0,{}),("his real name","rc_h_harold2",0,{}),("he put on track","rc_h_melrose",0,{}),("he had muhammad","rc_h_aliair",0,{}),("and the money","rc_o_check0",0,{})],
 "04a":[("START","rc_o_teller",0,{}),("so he walked houston","rc_h_whoosh",2,{}),("fastest human alive","rc_h_card",0,{}),("and they cashed it","rc_o_teller",5,{}),("that's what houston","rc_h_face",2,{})],
 "04b":[("START","rc_h_harold1",3,{}),("houston ain't never","rc_h_runbw",3,{}),("but when that club","will74",59.5,H),("everything houston had","sm84",100,H),("he ain't finished","rc_h_relay",3,{}),("the only thing","rc_o_shoes",0,{})],
 "05a":[("START","rc_j_1978",0,{}),("on the cover","rc_h_sicover",0,{}),("he the best","rc_h_melrose",3,{}),("and that time he","will74",54.3,H),("8 years and","rc_h_award",0,{})],
 "05b":[("START","brussels",66,H),("he ran 6","rep76",202.5,H),("you know when","rc_o_watch_fast",.2,{}),("but they said","rc_o_watch0",0,{})],
 "05c":[("START","rc_h_crouch",2,{}),("and the president","rc_o_desk79",0,{})],
 "06a":[("START","rc_h_award",2,{}),("go back to","rc_j_1976",0,{}),("the boy 19","rc_h_clip75",0,{}),("he go into the","rc_h_close",2,{}),("and then his leg","rc_h_taping",0,{}),("watching it on","rc_o_tv",0,{})],
 "06b":[("START","rc_h_relay",0,{}),("a businessman named","sm84",3.4,H),("houston said that","rc_h_face",4,{}),("just another racehorse","rep76",183.1,H)],
 "06c":[("START","rc_h_aliair",2,{}),("the way harold","rc_h_harold1",1,{}),("he read ali","rc_o_shack",0,{}),("wrote a check","rc_o_check",.35,{}),("four bedroom","rc_o_brickhouse",0,{})],
 "06d":[("START","rc_o_shack",5,{}),("also walked him","rc_o_teller",2,{}),("both of them","rc_h_harold2",2,{})],
 "07a":[("START","rc_j_1975",0,{}),("winter park","rc_o_straight75",0,{}),("it's a heat","rc_h_taping",2,{}),("in the stands","rc_o_straight75",5,{})],
 "07b":[("START","rc_o_watch_run",0,{}),("and don't nobody","rc_h_finish75",0,{}),("one of them said he couldn't","rc_o_watch_run",6.0,{}),("the head judge","rc_h_finish75",3,{})],
 "07c":[("START","rc_o_watch_hold",1,{}),("world record was","rc_h_plaque",1,{}),("ivory crockett","crockett",2.5,H),("now a kid had","rc_h_headline",0,{})],
 "08a":[("START","rc_p_size",0,{}),("that fall he","rc_p_foot",0,{}),("a magazine asked","rc_p_tfn",0,{}),("he said just","rc_p_sprints",.3,{})],
 "08b":[("START","rc_h_clip75",2,{}),("he said nah","rc_p_still",.5,{}),("he 18 when","rc_h_close",3,{})],
 "09a":[("START","bakerdrive",66,H),("two rooms by","rc_o_shack",3,{}),("eight kids","rep76",169.6,H),("daddy worked the","rc_o_sawmill",0,{}),("his sneakers","rc_h_shoe",1,{}),("and it's a railroad","rc_h_runbw",0,{}),("raced the train","rc_a_track",1,H)],
 "09b":[("START","rc_o_van",0,{}),("eight runners","rc_h_relay",1,{}),("it was the coach's","rc_h_coach",0,{}),("then houston couldn't","rc_h_baker",4,{})],
 "09c":[("START","rc_a_back",.2,H),("every grown man","rc_h_harold2",4,{}),("every check","rc_o_check",3.4,{}),("every piece","rc_o_contracts",0,{}),("who was reading","rc_h_tapebreak",1,{}),("that's why he","rc_o_payphone",3,{}),("them folks was","rc_o_brickhouse",3,{})],
 "10a":[("START","rc_j_1989",0,{}),("put a warrant","rc_o_jail",0,{}),("a nurse named","sm84",150,H),("her son had","rep76",190,H)],
 "10b":[("START","sm84",30,H),("she was an olympic","rc_h_haglund",0,{}),("she had sat","rc_o_contracts",5,{}),("she took him home","sm84",264,H)],
 "10c":[("START","rep76",183.05,H),("shelter sandwiches","rc_o_sandwich",4,{}),("he 32","rc_h_card",2,{})],
 "10d":[("START","rc_j_1991",0,{}),("they told him","rc_o_indoor91",0,{}),("he 34","rep76",207,H),("houston beat him","rc_h_melrose",0,{})],
 "11a":[("START","rc_h_haglund",2,{}),("he worked at","rc_o_shoes",4,{}),("he coached kids","rc_o_indoor91",5,{})],
 "11a2":[("START","rc_h_close",0,{}),("linda was the","sm84",318,H),("3 weeks later","rc_h_haglund",5,{})],
 "11b":[("START","rc_h_award",1,{}),("he said who knows","rc_h_side",1,{}),("but i don't","rep76",174.5,H),("a kid from the","rep76",187,H),("everybody who showed","rc_h_whoosh",0,{})],
 "11c":[("START","rc_p_tfn",1,{}),("how would you","rc_p_tape",0,{}),("he said he never","rc_p_tape",4.15,{}),("go out there","rep76",178.6,Z(.72))],
}
F_=lambda h,s="":("fact",h,s)
OVS=[
 ("START","02a",2.0,2.4,F_("Houston McTear","Santa Monica, California")),
 ("they wanted the man","03b",1.2,2.6,F_("Harold Smith","Muhammad Ali Amateur Sports")),("his real name","03b",.1,2.2,F_("Ross Fields","His real name")),
 ("21 million dollars","03b",-.5,2.2,F_("$21 million+","Wells Fargo Bank, 1981")),
 ("10 years","04b",-.1,2.2,F_("10 years","Federal prison, Harold Smith")),
 ("and that time he","05a",.1,3.2,F_("6.54","60 meters, January 1978")),
 ("he ran 6","05b",.2,2.0,F_("6.38","60 meters, January 5, 1980")),("2018","05b",-.1,2.6,F_("6.34","Christian Coleman, 2018")),
 ("gets second in","06a",.0,2.0,F_("2nd, 10.16","Olympic Trials 100m, 1976")),
 ("winter park","07a",.1,2.6,F_("May 9, 1975","Showalter Field, Winter Park, Florida")),
 ("ivory crockett","07c",.1,2.2,F_("Ivory Crockett, 9.0","May 11, 1974")),
 ("she was an olympic","10b",.1,2.6,F_("Linda Haglund","Olympic sprinter, 1972 to 1980")),("she had sat","10b",.1,2.4,F_("18-month ban","1981")),
 ("he ran 1052","10c",.1,2.2,F_("10.52","100 meters, 1989")),
 ("houston beat him","10d",.05,2.2,F_("6.65","60 meters, age 34")),
 ("he died of","11a2",-.3,3.0,F_("Houston McTear","1957 to 2015")),
]
sf=lambda n,g:("sfx",n,g)
SFX_=[("START","02a",-.1,sf("rewind",.30)),("START","03a",-.1,sf("rewind",.28)),("START","05a",-.1,sf("rewind",.28)),("go back to","06a",-.2,sf("rewind",.26)),("START","07a",-.1,sf("rewind",.28)),("START","10a",-.1,sf("train",.26)),("START","10d",-.1,sf("train",.24)),
 ("ima tell","01b",.0,sf("train",.24)),("100 yards in","01b",.1,sf("stopwatch",.32)),("in capital letters","02b",.15,sf("tick",.4)),("houston go out","03a",.0,sf("window",.42)),("21 million dollars","03b",-.4,sf("counter",.3)),("and they cashed it","04a",.0,sf("counter",.3)),
 ("on the cover","05a",.0,sf("boom",.32)),("but they said","05b",.1,sf("freeze",.34)),("wrote a check","06c",.2,sf("checkpen",.5)),("START","07b",.35,sf("gun",.20)),("START","07b",2.1,sf("stopwatch",.34)),("one of them said he couldn't","07b",.2,sf("stopwatch",.34)),("START","07c",.0,sf("boom_b",.42)),
 ("he said just","08a",.5,sf("paper_b",.34)),("raced the train","09a",-.2,sf("train",.34)),("every piece","09c",.1,sf("paper",.36)),("put a warrant","10a",.2,sf("jaildoor",.36)),("houston beat him","10d",.0,sf("boom",.3)),("go out there","11c",.3,sf("train",.16))]
AMB_=[("01a","01b","amb_pier",.16),("02a","03a","amb_pier",.15),("07a","08a","amb_meet",.16),("09a","09b","amb_woods",.18),("10b","10c","amb_pier",.12),("11b","11c","amb_woods",.15)]
MUSIC=[("M1","01a","03a",.34),("M2","03a","05a",.33),("M3","05a","07a",.33),("M4","07a","09a",.34),("M1","09a","10a",.33),("M5","10a",None,.35)]
OPEN=[]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=26)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0],PART[p1]-PART[p0],("amb",nm,g))
