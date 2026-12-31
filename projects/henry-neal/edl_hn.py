"""EDL: Henry Neal. ESPN 1990 Olympic Festival clip approved by the user for this video. No NBC/Olympic/DL/RunnerSpace/FloSports footage."""
F,LW,CB,N8,KH,TM,BR,BB,P4,PH,T0,T1,DR="fest","lewis","cbc","news88","khou","tim_tws","bol_roof","bol_brown","paris4x1","paris110","tx90a","tx91","drone"
_h="Home video, "
TAGS={F:"ESPN, U.S. Olympic Festival, July 1990",LW:"In Depth with Graham Bensinger",CB:"CBC News, 2013",N8:"TSN / CBC, September 1988",KH:"KHOU 11, May 2019",TM:"Trans World Sport",BR:_h+"Texas state meet, 2019",BB:_h+"Texas state meet, 2019",
 P4:_h+"Paris, Texas, 1990",PH:_h+"Paris, Texas, 1990",T0:_h+"Texas state meet, 1990",T1:_h+"Texas state meet, 1991",DR:"Greenville, Texas"}
V="crop=632:356:111:%d"; TOP,MID,LOW=V%20,V%62,V%118
LWE="crop=1240:698:20:10,eq=gamma=1.75:contrast=1.08:saturation=1.1"
PAPER="crop=560:315:360:%d,eq=gamma=1.7:contrast=1.1"
CROPS_={F:MID,LW:LWE,N8:"crop=616:347:12:14",P4:"crop=616:347:12:70",PH:"crop=616:347:12:70",T1:"crop=616:347:12:60",T0:"crop=1700:956:110:30",TM:""}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={LW:[(68,97),(103,127),(146,162)],CB:[(0,42),(84,98),(113,125),(130,136),(204,212),(257,276),(445,482),(580,611)],N8:[(0,9.8),(118,125)],BB:[(12,35)],BR:[(32,40)],DR:[(0,5.5)],PH:[(0,7),(90,106),(230,240)],P4:[(0,6),(94,106)],T1:[(0,4)],TM:[(148,158)]}
FIX=[("soul lineup","Seoul lineup"),("Performances of Health and Drugs","performance-enhancing drugs"),("Victor Word as","Victor's word"),("if you were right","Dwight, you were right"),("beat him out","keep him out"),("Neil","Neal"),("Bob Williams","Bob Hayes"),("McNeil","McNeill")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return (("^",part),src,a,b,TAGS.get(src,""),o)
HN="Henry Neal"
PRE_SB=(F,157.25,160.78,TAGS[F],dict(subs=1,subfix=FIX,crop=TOP))
SB_LIST=[
 L("1b",F,172.6,189.35),
 L("2b",N8,21.75,32.6),
 L("2c",LW,260.1,267.05,("Carl Lewis","On what 1988 did to the sport")),
 L("3c",KH,32.4,45.6,("KHOU 11 News","State meet, Austin, May 2019")),
 L("4b",F,126.0,144.5),
 L("4c",F,166.3,172.2),
 L("4e",F,242.9,272.7,(HN,"July 15, 1990, age 19"),crop=LOW),
 L("5a",F,200.7,204.4,crop=MID),
 L("6b",TM,267.2,288.4,("Tim Montgomery","Admitted doping, banned two years")),
 L("6e",CB,129.85,137.6,vsrc="obj_samples",vss=5),
]
SL=dict(slow=.6); H=dict(slow=.5); T_=dict(slow=.6,crop=TOP); LO=dict(slow=.5,crop=LOW)
B={
 "1a":[("START",F,199.4,dict(slow=.4,crop=MID,hold=1))],
 "1b":[("START",F,161.0,T_),("not the time",F,37.3,T_),("cause this 1990",N8,49,SL),("so you some kid",DR,8,{}),("built like that",F,164.6,T_),("and its a whole lot","obj_crt",0,{}),("they wanna know",F,253.4,LO)],
 "1c":[("START","obj_crt",5,{}),("they was saying aint",F,212.3,T_),("they say he got tested","obj_samples",0,{}),("and they say it got",F,247.5,LO),("so i went and looked","obj_archive",0,{}),("and what i aint","obj_folder",0,{})],
 "2a":[("START",LW,8.2,dict(crop=PAPER%30,slow=.7,hold=1)),("and ben johnson",CB,173.2,dict(slow=.6,hold=1)),("muscles on top",CB,220.2,dict(slow=.5)),("and 3 days later",N8,40.5,{})],
 "2b":[("START",N8,96,{}),("now anybody who",LW,208.4,dict(crop="crop=640:360:320:120,eq=gamma=1.7:contrast=1.1")),("and carl lewis",LW,232,SL)],
 "2c":[("START","obj_crt",9,{}),("and right in the middle",F,244.4,LO)],
 "3a":[("START",DR,9,{}),("he like 5 foot",F,37.4,dict(slow=.5,crop=TOP,hold=1)),("which is a real",F,211.9,T_),("but here what people",P4,34,{}),("he was a triple jumper","obj_sandpit",0,{}),("and he was the first","obj_board",0,{}),("you know what that",PH,58,{}),("so when people ask",F,164.7,dict(slow=.5,crop=TOP,hold=1))],
 "3b":[("START",T0,2,{}),("its about 32000",T0,26,{}),("and henry run","obj_board100",0,{}),("he went 15",T1,30,{}),("and carl lewis won",LW,190,SL),("and that 1015","obj_board100",7,{}),("you wanna know",T1,52,{})],
 "3c":[("START",KH,52.2,{}),("and i remember when",BR,6,{}),("and they should have",KH,64,SL),("but i aint hear",KH,75.6,SL),("same race same",T0,36,{}),("you tell me",F,253.4,LO)],
 "4a":[("START",F,106.6,{}),("lee mcneill in there",F,96.8,T_),("and henry coach",F,37.2,dict(slow=.5,crop=TOP)),("so watch what he",F,114,SL)],
 "4b":[("START",F,160.6,dict(slow=.4,crop=TOP,hold=1))],
 "4c":[("START",F,161.3,dict(slow=.45,crop=TOP,hold=1)),("thats an olympic",F,126.3,SL),("thats one of",F,182.5,SL),("then the other",CB,172.1,dict(slow=.6)),("he aint change",F,164.8,dict(slow=.5,crop=TOP)),("its the same body",F,200,dict(slow=.4,crop=MID)),("and this the part",F,236.5,dict(slow=.5,crop=MID))],
 "4e":[("START",F,255.6,dict(slow=.4,crop=MID)),("thats it","obj_jacket",0,{}),("thats the big bad",F,258.2,dict(slow=.35,crop=LOW))],
 "5a":[("START","obj_samples",0,{}),("i aint gonna hold","obj_folder",3,{}),("but ill tell you","obj_archive",2,{}),("1 suspension","obj_folder",9,{}),("and i aint find",F,244.6,LO)],
 "5b":[("START",T1,18,{}),("and won 7","obj_lockers",0,{}),("he ran 10",T1,38,{}),("then he go pro","obj_indoor",0,{}),("come back the next",F,213,T_),("he beat jon",F,186.5,dict(slow=.6,crop=MID))],
 "5c":[("START","obj_indoor",7,{}),("and the man calling","obj_archive",10,{}),("the other announcer",F,184.5,SL),("he the fastest man",F,200.2,dict(slow=.35,crop=MID))],
 "5d":[("START",F,131.2,dict(slow=.7,crop=MID)),("you wanna know what","obj_thirtyfive",0,{}),("so if this man",DR,226,{})],
 "6a":[("START",TM,8,SL),("this tim montgomery",TM,63,SL),("listen to how",TM,117,SL)],
 "6b":[("START","obj_lockers",3,{}),("and tim was skinny",TM,144,SL),("they had him listed","obj_scale",0,{}),("same school","obj_lockers",12,{}),("1 of them got",F,247.5,LO),("and the other",TM,118,SL)],
 "6c":[("START",TM,180.5,SL),("so no passing","obj_samples",3,{}),("but with tim it",TM,245.6,{}),("and then he told",TM,396,SL),("with henry it",F,211.8,T_)],
 "6d":[("START",CB,163,SL)],
 "6e":[("START",PH,40,{}),("so you cant look",P4,44,{})],
 "7a":[("START","obj_watches",0,{}),("6 years later",T1,64,{}),("his best ever",T1,24,{}),("so in his whole","obj_watches",11,{}),("if he was on",F,256.2,dict(slow=.4,crop=MID))],
 "7b":[("START",PH,150,{}),("the last dude",T1,44,{}),("henry missed",PH,176,SL)],
 "7c":[("START","obj_archive",5,{}),("his hip went",F,213,T_),("and the 2nd time","obj_fieldday",0,{}),("his coach said",F,162.4,dict(slow=.4,crop=TOP))],
 "7d":[("START",DR,60,{}),("when you hurt",F,271.0,dict(slow=.4,crop=MID)),("and if half of them","obj_crt",11,{}),("i feel like that",F,246,dict(slow=.35,crop=TOP))],
 "8a":[("START",DR,18,{}),("greenville put him","obj_jacket",3,{}),("and every year","obj_board",5,{}),("a reporter asked","obj_phone",0,{})],
 "8c":[("START",F,37.3,dict(slow=.5,crop=TOP)),("if somebody got","obj_folder",5,{}),("but i looked","obj_archive",8,{}),("a kid who was strong",F,200.1,dict(slow=.35,crop=MID)),("so be honest",KH,26,SL),("would you let",F,257.4,dict(slow=.25,crop=MID,hold=1))],
}
OPEN=[(("1a",-8),("1a",-1.4)),(("4b",-.6),("4b",-.2)),(("8c",9.0),("8c",13.4))]
OVS=[("START","1a",.3,4.6,("fact","Henry Neal","Greenville, Texas. Age 19")),
 ("cause this 1990","1b",.2,3.4,("fact","1990","Two years after Ben Johnson's positive test")),
 ("START","3a",.2,3.6,("fact","Greenville, Texas","About an hour from Dallas")),
 ("START","3b",.2,3.8,("fact","May 12, 1990","Texas state meet, Austin")),
 ("lee mcneill in there","4a",.1,3.4,("fact","Lee McNeill","1988 U.S. Olympic team")),
 ("START","5b",.2,3.6,("fact","Blinn College","7 national junior college titles")),
 ("he ran 10","5b",.1,3.2,("fact","10.09","Junior college record, 1992")),
 ("then he go pro","5b",.6,3.8,("fact","Millrose Games, 60 meters","Won in 1994 and 1995")),
 ("START","5d",.3,3.6,("fact","5.63 for 50 meters","World leader, February 1995")),
 ("but with tim it","6c",.2,4.0,("fact","Two-year ban, 2005","World record erased, no positive test")),
 ("START","7b",.2,4.0,("fact","1996 Olympic Trials semifinal","6th in 10.14. The 4th spot went in 10.09")),
 ("would you let","8c",.3,30,("last","Henry Neal","National record: 1990 to 2019"))]
SFX_=[("START","1c",.05,("sfx","vhs",.22)),("and what i aint","1c",.0,("sfx","drawer",.7)),("START","7a",.1,("sfx","click",.3)),("a reporter asked","8a",.1,("sfx","phone",.6)),("i aint gonna hold","5a",.0,("sfx","drawer",.6))]
AMB_=[("3a","3b","amb_night",.5),("3b","4a","amb_stadium",.45),("4a","4b","amb_stadium",.45),("8a","8c","amb_night",.5)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
