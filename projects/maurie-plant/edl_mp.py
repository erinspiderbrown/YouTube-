"""EDL: They Named A Track Meet After A Cheater. Real articles with the quoted line lifted out (rc_p_*), a stadium sign that changes names (rc_o_s_*),
real meet / news / documentary footage, labelled recreations (rc_a_*, rc_o_*)."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
AA="Australian Athletics"; N730="ABC, 7.30"; REC="Recreation"
TAGS={"hl25":AA,"hl26":AA,"fan25":"Maurie Plant Meet, 2025","mpm25":AA+", 2025","norm26":AA+", 2026","a90":"1990 Commonwealth Games","h93":"Heptathlon, 1993","h94":"Jane Flemming documentary, 1994",
 "proj":"The Project, Network 10, 2023","acc13":"ABC News, 2013","bbc":"BBC News, 2020","diack1":"AP, 2020","reut":"Reuters, 2020","pound":"IAAF press conference, 2015","norm730":N730,"memorial":"9 News",
 "jcarlos":"John Carlos","howie":"The Howie Games","min60":"60 Minutes","statue":"Peter Norman statue, Lakeside Stadium","lab":"File: anti-doping lab (AP)","sample":"File: sample collection (ITIA)"}
for k in "photo asst agent medal find date meet".split(): TAGS["rc_p_"+k]="athletics.org.au"
for k in "quote att let four".split(): TAGS["rc_p_"+k]="Indymedia Australia, quoting the Senate report and ABC Four Corners"
for k in "rtgold rtnamed cathy poster poster2".split(): TAGS["rc_p_"+k]="Runner's Tribe"
TAGS["rc_p_flem"]="The Canberra Times, 2023"; TAGS["rc_p_board"]=AA+", 2026"; TAGS["rc_p_res25"]=AA+", 2025"; TAGS["rc_p_pod"]=N730; TAGS["rc_p_msg"]="Facebook message to me"
for k in "s_plant s_norman s_freeman bib report".split(): TAGS["rc_o_"+k]="Illustration"
for k in "bottle chair room medal hand flush shelf phone javelin locker stall empty letter board hall files kit podium cash spikes".split(): TAGS["rc_o_"+k]=REC
for k in "hand flush shelf phone".split(): TAGS["rc_a_"+k]=REC
A73=cr(.70,.08,.13)
CROPS_={"min60":cr(.70,.15,.06),"a90":cr(.93,.035,.02),"h94":cr(.94,.03,.03),"norm730":A73,"memorial":cr(.80,.02,.02),"proj":cr(.84,.05,0),"diack1":cr(.78,.0,.2),"pound":cr(.62,.02,.19),"lab":cr(.80,.0,.2),
 "sample":cr(.72,.14,.13),"acc13":cr(.86,.0,.0),"statue":"crop=iw:iw*9/16:0:ih*.02"}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"hl26":[(24,26),(94,96),(141,151)]}
def L(part,src,a,b,nm,en,**o):
    o.setdefault("raw",1); o["en"]=en
    if nm: o["name"]=(nm[0],nm[1],nm[2] if len(nm)>2 else "")
    return (("^",part),src,a,b,TAGS[src],o)
PRE_SB=("hl25",96.35,103.9,AA+", 2025",dict(vsrc="norm26",vss=11.0,cuts=[(1.7,5.6,"rc_p_poster",0,"")],fin=.06,fout=.2,en=[(96.5,"Tremendous atmosphere."),(98.1,"Maurie himself, Maurie Plant, this meet's named after,"),(100.9,"would be beside himself."),(102.3,"It's back to the glory days.")]))
SB_LIST=[
 L("02a","hl25",10.0,17.95,None,[(10.1,"The conclusion of the summer series,"),(12.8,"and we've got a sellout crowd for the Maurie Plant"),(15.1,"Continental Tour Gold meeting.")],vsrc="hl26",vss=8.5,cuts=[(0,4.4,"hl25",10.0,"")]),
 L("06d","acc13",82.6,97.6,("Jason Clare","Justice Minister, on drugs in pro sport, 2013"),[(82.8,"The findings indicate that drugs are being facilitated"),(88.3,"by sports scientists, coaches, support staff,"),(93.6,"as well as doctors and pharmacists.")],cuts=[(5.2,8.6,"lab",16.0,cr(.80,.0,.2))]),
 L("06e","bbc",9.8,26.0,None,[(9.9,"Here he is entering court today."),(11.6,"He was found guilty of accepting bribes from Russian athletes"),(14.9,"who were suspected of doping."),(16.9,"He took money to help cover up positive test results,"),(19.6,"allowing these athletes to keep competing."),(21.9,"And remember, this is the guy in charge of the entire sport.")],cuts=[(0,1.3,"reut",24.5,"")]),
 L("07b","memorial",35.2,40.45,None,[(35.3,"He is a white guy that ran 20 flat."),(37.9,"I ain't never seen no white guy run like that.")],crop="crop=iw:ih",eny=895,vmax=4.8),
 L("07b2","norm730",296.0,308.7,None,[(296.1,"Michael Johnson actually came up to Peter,"),(298.6,"and Peter had never met him before, and he said,"),(304.8,"\u201cI didn't even know you knew who I was.\u201d"),(306.8,"And he goes, \u201cOf course I know who you are.\u201d")],crop=cr(.89,.055,.07),eny=880,cuts=[(0,3.2,"rc_p_pod",3,"")]),
 L("07c","jcarlos",73.6,89.35,("John Carlos",""),[(73.7,"To all the Australians: if you don't know about Peter Norman,"),(77.4,"you need to go find out about Peter Norman,"),(80.6,"and as well tell your kids,"),(82.9,"have your kids to grow up with Peter Norman in their history books."),(87.8,"A great Australian.")]),
 L("07d","howie",359.74,375.97,("Cathy Freeman","On the 2000 Olympic final"),[(359.9,"And the crowd's on my side, Howie."),(363.1,"(Host) 113 and a half thousand people on your side."),(365.9,"I felt like, what's that? 30 centimetres?"),(370.6,"30 centimetres. I felt like I was 30 centimetres off the ground, being carried.")],cuts=[(2.6,8.0,"min60",430.6,cr(.70,.15,.06))],lock=(.1,.45)),
 L("09b","mpm25",49.95,60.02,None,[(50.0,"There's Cam Myers. He was the second youngest, behind Ingebrigtsen,"),(53.7,"to break the four-minute mile at 16,"),(56.0,"and he's been spectacular here at the Maurie Plant Meet.")],lock=(.04,.06)),
]
H=dict(hold=1)
B={
 "01a":[("START","a90",380.6,dict(hold=1,slow=.8)),("and ask her","rc_a_hand",.4,H)],
 "01b":[("START","rc_p_photo",.6,{}),("the assistant manager","rc_p_asst",.2,{}),("one of his throwers","lab",17.5,{}),("scared of what they","rc_o_kit",0,{}),("so he went shopping","rc_a_shelf",1.6,H)],
 "01c":[("START","rc_o_s_plant",0,{}),("one of the biggest","norm26",11,H),("got his name on","rc_o_bib",3,{})],
 "02a":[("START","rc_p_msg",0,{}),("one of them told","rc_p_msg",6.2,{}),("said a whole lotta","rc_p_msg",10.3,{})],
 "02b":[("START","rc_p_meet",0,{}),("this one of the","hl26",17.5,H),("world champions flying","mpm25",46,H),("olympic medalists","norm26",2.5,H),("the whole night","rc_p_res25",0,{}),("they saying the name","rc_o_s_plant",4,{}),("asked a girl","rc_o_locker",0,{}),("so somebody else","rc_o_bottle",3,{})],
 "03a":[("START","rc_o_javelin",0,dict(mid=1)),("she get picked","sample",85,H),("now jane fleming","a90",384.2,dict(hold=1,slow=.8)),("and she out by","h93",190.5,dict(hold=1,slow=.7)),("when plant come up","rc_a_hand",0,H)],
 "03b":[("START","rc_o_room",0,{}),("she said he asked","rc_p_quote",0,{}),("and she did it","rc_o_stall",0,{}),("she 21","a90",386.0,dict(hold=1,slow=.6)),("and the man asking","rc_p_asst",1.2,{}),("next year sue","rc_o_javelin",5,{}),("steroids","rc_o_kit",4,{}),("and to her credit","rc_o_room",6,{})],
 "03c":[("START","rc_p_photo",3,{}),("you don't go","rc_a_shelf",0,H)],
 "04a":[("START","rc_o_report",0,{}),("and the senators put","rc_p_quote",3.2,{}),("they called it","rc_p_att",0,{}),("you wanna hear","rc_p_photo",2.6,{}),("he said he took","rc_a_flush",1.0,H)],
 "04b":[("START","rc_a_hand",3.4,H),("and then i flushed","rc_a_flush",4.4,H),("brother why was you","rc_o_empty",0,{})],
 "05a":[("START","rc_o_locker",4,{}),("you'd figure","rc_o_board",0,{}),("jane got an","h94",745.3,dict(hold=1,slow=.7)),("they made an agreement","rc_p_let",0,{}),("letter said he","rc_p_let",4.3,{})],
 "05b":[("START","rc_p_poster2",0,{}),("he was an agent","rc_p_agent",0,{}),("he was in the room","hl25",26,H)],
 "05b2":[("START","rc_o_medal",0,{}),("and in 2006","rc_p_medal",.1,{}),("he tried to get","rc_o_empty",5,{}),("went and made","rc_p_medal",6,{})],
 "05c":[("START","rc_o_chair",2,{}),("he called the whole","rc_p_four",.3,{}),("27 years to come","rc_o_chair",7,{})],
 "06a":[("START","sample",83.6,H),("that's my opinion","lab",27.5,H)],
 "06b":[("START","pound",24,H),("they got the slogans","rc_o_podium",0,{}),("but i believe behind","rc_a_phone",0,H),("and if you control","rc_o_board",5,{}),("you control who get","rc_o_cash",0,{})],
 "06c":[("START","rc_o_hall",0,{}),("they plug they athlete","rc_o_phone",0,{}),("that athlete get protected","rc_o_files",0,{}),("then you got somebody","rc_o_spikes",0,{}),("he the one on","rc_o_chair",5,{}),("he the one they","rc_o_kit",6,{})],
 "06d":[("START","reut",29,H),("lameen diak","pound",4,H),("in 2020","diack1",7,H),("athletes who was","rc_o_cash",5,{}),("they cases got slowed","rc_o_files",5,{}),("the top man","reut",17.5,H)],
 "06e":[("START","rc_p_photo",2,{}),("clean sample for","rc_a_hand",1.2,H),("i don't see one","rc_o_bottle",3,{}),("i see how the","rc_o_s_plant",7,{})],
 "07a":[("START","rc_o_s_norman",0,{}),("1968","memorial",62.4,dict(hold=1,slow=.55)),("you know the picture","memorial",80.4,dict(hold=1,slow=.55)),("and it's a white","rc_p_pod",1.0,{})],
 "07b":[("START","memorial",55.4,dict(hold=1,slow=.65)),("his time stood","norm26",66,dict(hold=1,slow=.8))],
 "07b2":[("START","memorial",76.95,dict(hold=1,slow=.82)),("you know what that","rc_o_s_norman",5.5,{}),("one race","rc_p_board",.1,{})],
 "07c":[("START","rc_o_s_freeman",0,{}),("2000 olympics","howie",331,H),("she lit the flame","min60",617.5,H)],
 "07d":[("START","min60",430,H),("she said it was","rc_p_cathy",0,{}),("she allowed to feel","min60",434,dict(hold=1,slow=.6))],
 "07e":[("START","rc_o_bottle",4,{}),("and you can't tell","rc_p_rtnamed",0,{}),("it was in a","rc_o_report",4,{})],
 "08a":[("START","rc_p_photo",0,{}),("federation wrote a long","rc_p_find",.75,{})],
 "08b":[("START","rc_p_rtnamed",0,{}),("they got a new","rc_p_flem",.2,{}),("the same girl from","a90",384.4,dict(hold=1,slow=.8)),("now i'm not putting","proj",171,H),("he was the grown","rc_p_asst",.9,{}),("and she the one","proj",229,H),("but out of everybody","h94",745.3,dict(hold=1,slow=.6)),("and the fans know","rc_p_msg",5.6,{})],
 "09a":[("START","lab",32.5,H),("some run","rc_o_spikes",5,{}),("some kid take","rc_o_locker",7,{}),("and the man who","rc_a_hand",0,H),("a stadium full","hl26",29.5,H),("every summer","rc_o_s_plant",8,{})],
 "09b":[("START","rc_o_s_plant",3,{}),("he disgraced that team","rc_p_photo",2.5,{}),("he put a young","a90",386.2,dict(hold=1,slow=.7)),("and the sport looked","rc_o_medal",2,{}),("it's gonna be runners","norm26",40.4,H),("clean ones","norm26",63,dict(hold=1,slow=.8)),("somebody oughta tell","rc_o_bib",3,H)],
}
F_=lambda h,s:("fact",h,s)
OVS=[
 ("START","01c",.15,3.0,F_("Maurie Plant","1953\u20132020")),
 ("START","03a",.2,3.2,F_("June 30, 1986","Belfast, Northern Ireland")),
 ("now jane fleming","03a",.1,2.6,F_("Jane Flemming","Heptathlete, 21 at the time")),
 ("next year sue","03b",.3,4.2,F_("Sue Howland, 1987","Positive for steroids, two-year ban")),
 ("START","04a",.2,3.2,F_("Senate inquiry into drugs in sport","Interim report, 1989")),
 ("27 years to come","05c",.05,3.4,("years",27,"1986 to 2013")),
 ("lameen diak","06d",.1,3.4,F_("Lamine Diack","IAAF president, 1999\u20132015")),
 ("a court convicted","06d",.0,2.6,F_("Convicted in Paris, September 2020","Corruption and breach of trust. He appealed.")),
 ("1968","07a",.1,2.6,F_("Peter Norman","Silver, 200m, Mexico City 1968")),
 ("for 56 years","07b",-.3,2.7,("years",56,"20.06, national record, 1968 to 2024")),
 ("2000 olympics","07c",.1,3.0,F_("Cathy Freeman","400m gold, Sydney 2000")),
 ("START","09b",11.2,2.3,F_("February 26\u201327, 2027","Lakeside Stadium, Melbourne")),
]
sf=lambda n,g:("sfx",n,g)
SFX_=[("and ask her","01a",.0,sf("boom",.36)),("START","01c",.0,sf("boom_b",.40)),("one of them told","02a",.75,sf("tick",.45)),("said a whole lotta","02a",.45,sf("tick",.4)),("they saying the name","02b",0,sf("boom",.3)),
 ("she said he asked","03b",.4,sf("pencil",.4)),("next year sue","03b",.1,sf("door",.26)),("START","04a",.05,sf("paper",.42)),("they called it","04a",.35,sf("pencil",.45)),("brother why was you","04b",-.1,sf("freeze",.42)),
 ("letter said he","05a",1.0,sf("pencil",.4)),("and in 2006","05b2",.2,sf("ding",.3)),("he called the whole","05c",.85,sf("tick",.42)),("said he'd walk off","05c",-.2,sf("tick",.42)),("stop the camera","05c",-.1,sf("freeze",.42)),
 ("but i believe behind","06b",.0,sf("phone",.24)),("a court convicted","06d",.0,sf("boom",.4)),("START","07a",3.0,sf("whoosh_b",.34)),("and it's a white","07a",.9,sf("freeze",.4)),("one race","07b2",.45,sf("tick",.42)),("maury plant got the","07b2",-.05,sf("boom_b",.42)),
 ("START","07c",.45,sf("whoosh_c",.3)),("she said it was","07d",.35,sf("pencil",.38)),("federation wrote a long","08a",6.2,sf("typing",.42)),("about the drug test","08a",.35,sf("ding",.3)),("the senate","08a",.6,sf("ding",.3)),("they got a new","08b",.45,sf("paper_b",.36)),("somebody oughta tell","09b",.0,sf("boom",.36))]
AMB_=[("01b","01c","amb_room",.2),("03a","03c","amb_field",.2),("04a","05a","amb_rain",.12),("07a","07c","amb_field",.16),("09a","09b","amb_run",.14)]
MUSIC=[("M1","01a","03a",.34),("M2","03a","05a",.33),("M3","05a","06a",.33),("M4","06a","07a",.35),("M5","07a","08a",.33),("M2","08a","09a",.32),("M1","09a",None,.36)]
OPEN=[]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=26)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0],PART[p1]-PART[p0],("amb",nm,g))
