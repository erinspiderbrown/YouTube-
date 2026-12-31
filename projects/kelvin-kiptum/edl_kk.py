"""EDL: Kelvin Kiptum. No NBC/Olympic/Diamond League/RunnerSpace/FloSports/World Championships footage. il_* = labelled illustrations; kids kept off screen."""
C1="crop=iw*0.74:ih*0.74:iw*0.15:ih*0.03"; K1="crop=iw*0.84:ih*0.84:iw*0.08:0"; CC="crop=iw*0.72:ih*0.70:0:ih*0.07"
KW="crop=iw*0.84:ih*0.78:iw*0.08:0"
TAGS={"cbs":"CBS interview, via KTN News","wa":"World Athletics","ladbible":"LADbible","rw":"Runner's World","coach":"Burban Media","cgtn":"CGTN Africa","afp":"AFP","widow":"AFP","lonint":"Interview, London 2023","citius":"Citius Mag live show, October 8, 2023",
 "kapta":"NN Running Team documentary","welcome":"Mutembei TV","award":"Mutembei TV","cctv":"KTN News","car":"News footage, February 2024","iten":"Iten, February 2024","bodyhome":"Kenya Digital News","house":"The family's new house, February 2024","sawedad":"Associated Press","sawehome":"Eastleigh Voice","skyline":"Fan video, Chicago 2023",
 "lonfan":"Fan video, London 2023","chifan":"Fan video, Chicago 2023","lon26":"Fan video, London 2026","lrval":"LetsRun, Valencia 2022","train":"Training video","berlin":"Berlin Marathon","ph_coach":"NN Running Team","ph_bib":"NN Running Team","ph_rott":"NN Running Team","ph_table":"Rotterdam press conference","ph_val":"Valencia, December 4, 2022","ph_hug":"Chicago, October 8, 2023","ph_tape":"Chicago, October 8, 2023","ph_happy":"Chicago, October 8, 2023"}
CROPS_={"cbs":C1,"kapta":K1,"cctv":CC,"cgtn":KW,"bodyhome":"crop=iw*0.70:ih*0.70:0:ih*0.12","iten":"crop=iw*0.68:ih*0.66:iw*0.05:ih*0.13","house":"crop=iw*0.70:ih*0.56:iw*0.15:ih*0.23","widow":"crop=iw*0.78:ih*0.78:iw*0.18:ih*0.02","coach":"crop=iw*0.80:ih*0.80:0:ih*0.0",
 "lonfan":"crop=iw:iw*9/16:0:ih*0.35","chifan":"crop=iw:iw*9/16:0:ih*0.33","lon26":"crop=iw:iw*9/16:0:ih*0.35","skyline":"crop=iw:iw*9/16:0:ih*0.30","train":"crop=iw:iw*9/16:0:ih*0.17","lrval":"crop=iw*0.55:ih*0.55:iw*0.15:ih*0.15","sawedad":"crop=iw*0.9:ih*0.9:0:ih*0.1","ladbible":"crop=iw*0.9:ih*0.9:0:ih*0.1"}
LAND={"lonfan","chifan","lon26","skyline","train"}; VERTCROP=set(); SPLIT_AT={}
BANNED_={"cbs":[(0,41.5),(113.6,125.5),(130,137.5),(138,148.5),(298.9,305.5),(341.5,400)],"wa":[(8.3,69.5),(78,201.5),(213.5,380),(462,470)],"ladbible":[(0,4.2),(7.8,13.3),(27.6,33.3),(200.9,210)],"kapta":[(14.5,20),(752,760)],"award":[(9,161)],"welcome":[(4.5,11.5)],
 "cctv":[(137.5,144.5)],"bodyhome":[(372,390)],"afp":[(100.5,102)],"rw":[(129,133)],"widow":[(9,16),(43.5,85),(174,400)],"cgtn":[(0,11.5)]}
FIX=[("Kipton","Kiptum"),("Kelvin Kipton","Kelvin Kiptum"),("20109","2:01:09"),("Calvin","Kelvin"),("I want to run","I want to run"),("But started to continue","But I started to continue"),("When the time comes","When the time comes")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return ((part,) if part=="END" else ("^",part),src,a,b,TAGS.get(src,""),o)
PRE_SB=("cbs",287.0,292.45,TAGS["cbs"],dict(subs=1,subfix=FIX,crop=C1,name=("Kelvin Kiptum","Marathon world record holder","")))
SB_LIST=[
 L("01c","ladbible",24.0,29.35,vsrc="ladbible",vss=57.8),
 L("01c","ladbible",118.6,122.85),
 L("03a","coach",0.4,24.2,("Gervais Hakizimana","Kelvin's coach"),subs=0,crop="crop=iw*0.92:ih*0.92:0:0"),
 L("03b","cbs",182.6,203.25,("Kelvin Kiptum","")),
 L("04c","cbs",87.0,95.9),
 L("05a","lonint",68.0,77.85,("Kelvin Kiptum","London, April 2023"),subs=0),
 L("06a","cgtn",43.35,58.6,("Asenath Rotich","Kelvin's wife"),crop=KW),
 L("06b","coach",247.6,274.3,("Gervais Hakizimana","On the week before Chicago"),subs=0,crop="crop=iw*0.92:ih*0.92:0:0"),
 L("06d","wa",202.85,212.5,("Kelvin Kiptum","On mile 22 in Chicago"),crop="crop=iw*0.34:ih*0.34:iw*0.626:ih*0.09",vsrc="wa",vss=202.7),
 L("06d","citius",8235.6,8244.2),
 L("06d","citius",8278.4,8286.85,crop="crop=iw*0.46:ih*0.46:0:ih*0.54"),
 L("07a","cbs",124.1,128.05,vsrc="ph_armup",vss=0,subs=3),
 L("08a","wa",402.55,415.1,("Kelvin Kiptum","On his next race, Rotterdam"),subs=0),
 L("09a","cgtn",76.1,93.3,("Samson Cheruiyot","Kelvin's father"),crop="crop=iw*0.84:ih*0.78:iw*0.16:0"),
 L("09b","afp",24.4,39.5,("Asenath Rotich","At his funeral"),crop="crop=iw*0.62:ih*0.62:iw*0.37:0"),
 L("10b","afp",91.6,99.0,None,subs=0),
 L("10c","sawedad",138,147,None,subs=0),
 L("END","cbs",289.35,299.0,("Kelvin Kiptum","1999\u20132024"),crop=C1,vmax=9.45),
]
SL=dict(slow=.6); H=dict(hold=1)
B={
 "01a":[("START","cbs",318,{}),("he was 24","ph_close",0,{}),("kelvin kiptum ran three",  "lonfan",9.5,dict(slow=.6)),("and in the last one","ph_road",0,{}),("four months later","il_nroad",0,H)],
 "01b":[("START","ph_happy",0,{}),("cause two hours dont","rw",100,{}),("this treadmill is set","ladbible",34,{}),("its going about","rw",110,{}),("and these just some","ladbible",62,{})],
 "01c":[("START","ph_armup",0,{}),("for two hours and","ph_tape",0,H)],
 "02a":[("START","kapta",.9,{}),("the only child his","kapta",134,{}),("he was out there barefoot","il_goats",0,H),("and grown pro runners","kapta",206.5,{}),("so hed just take","il_feet",0,H),("and it was this","coach",120,{})],
 "03a":[("START","ph_coach",0,H),("now kelvin daddy","cgtn",13,dict(crop="crop=iw*0.8:ih*0.74:iw*0.1:ih*0.02",hold=1,slow=.4)),("he wanted him to learn","obj_tools",0,{}),("cause most people who","kapta",186.8,{})],
 "03b":[("START","kapta",54.4,{}),("and it wasnt no","kapta",471.9,{}),("he ran it in some","obj_shoes",0,{}),("and the only reason","kapta",465.3,{}),("he aint have the","kapta",794.1,{})],
 "04a":[("START","cbs",236,{}),("and when yo speed","cbs",262,{}),("his coach told him","coach",202,{}),("and kelvin was scared","ph_hood",0,{}),("two years in a row","kapta",776.4,{})],
 "04b":[("START","cbs",61.5,{}),("and nobody there was","cbs",66,{})],
 "04c":[("START","ph_val",0,{}),("thats the fastest anybody","lrval",128,{}),("and the part that","cbs",67.5,{}),("everybody else body","kapta",736,{}),("and thats when he","cbs",101.3,dict(slow=.7))],
 "04d":[("START","lonfan",11,dict(slow=.5)),("and he came 16","lonfan",12.0,dict(slow=.5)),("so now everybody wanna","ph_mic",0,{})],
 "05a":[("START","train",.4,{}),("he was running a","obj_log",0,{}),("thats close to a","train",5.5,{}),("and it was scaring","coach",60,{})],
 "05b":[("START","coach",90,{}),("he said he told","kapta",10.8,{}),("so he told him","il_lone",3.4,dict(slow=.35,hold=1)),("that was the worst","ph_dark",0,H)],
 "06a":[("START","ph_jog",0,{}),("he was sick the","skyline",20,{}),("and he had already","skyline",32,{}),("and the same man","coach",130,{}),("when he was a lil","il_feet",2.5,H),("he the one who",  "ph_coach",3,{})],
 "06b":[("START","berlin",50,{}),("most people gon tell","berlin",66,{}),("he had ran 2","berlin",84,{})],
 "06ba":[("START","berlin",30,{}),("he did but they","il_laser",0,H),("and fresh runners","il_laser",2.6,dict(slow=.5,hold=1)),("so it dont count","berlin",100,{})],
 "06c":[("START","chifan",9,{}),("around mile 19","chifan",12.6,dict(slow=.6)),("and then he took","il_blue",0,H)],
 "06d":[("START","ph_tape",0,{}),("he was 23","ph_happy",0,{}),("and he beat the","ph_hug",0,dict(crop="crop=iw*0.8:ih*0.8:iw*0.1:ih*0.1")),("thats like finishing","skyline",42,{}),("and then here come","chifan",15.5,{})],
 "07a":[("START","afp",102.9,dict(slow=.6,crop="crop=iw*0.36:ih*0.36:iw*0.33:ih*0.165")),("up on the same","welcome",57.2,{}),("and a year before","lrval",160,{}),("thats how fast all","cbs",215.5,{})],
 "07b":[("START","ph_rott",0,{}),("and the talk was","ph_table",0,{}),("no lasers no car","il_blue",1,H),("he only needed 36","obj_watch",0,{}),("and on february","ph_flag",0,H)],
 "08a":[("START","welcome",12,{}),("this the same man","cgtn",13.4,dict(crop="crop=iw*0.8:ih*0.74:iw*0.1:ih*0.02",hold=1,slow=.4)),("he told him his","cbs",232,{}),("and he told him somebody","obj_phone",0,{})],
 "08b":[("START","il_nroad",0,H),("and his coach was","ph_coach",0,{}),("the police said he","cctv",30.5,{}),("went off the road","cctv",151,{}),("nobody else hit him","cctv",194.5,{}),("the passenger lived","cctv",225,{}),("kelvin and his coach","obj_road",0,H)],
 "08c":[("START","ph_bw",0,H)],
 "08d":[("START","obj_phone",6,{}),("the police did question","cctv",82,{}),("but i went looking","cctv",214,{}),("anything but a bad","obj_road",4,H)],
 "08e":[("START","coach",150,{}),("he knew kelvin since","il_goats",0,H),("he wrote all his","obj_log",7,{}),("he the one who","ph_coach",0,H)],
 "09a":[("START","house",44.8,dict(slow=.5,crop="crop=iw*0.56:ih*0.56:iw*0.22:ih*0.22")),("it got built","house",88.2,dict(slow=.4,crop="crop=iw*0.58:ih*0.58:iw*0.21:ih*0.02")),("the president of the","house",0,{}),("so his family would","house",35,{}),("so his daddy did","house",51,{}),("it just cost him","afp",44.5,dict(crop="crop=iw*0.72:ih*0.60:iw*0.28:0",hold=1))],
 "09b":[("START","bodyhome",302,{}),("people online decided","obj_phone",8,{}),("wasnt no proof of","kapta",560,{}),("they was saying they","kapta",672,{}),("he said he lost","kapta",224,{}),("and all he did","berlin",110,{})],
 "10a":[("START","il_blue",0,H),("they had his number","ph_bib",0,{}),("and nobody wore it","obj_bib",0,{}),("his wife was standing","widow",31,{}),("and the man who won","kapta",830,{})],
 "10b":[("START","lon26",17.5,{}),("sebastian sawe","lon26",19.5,dict(slow=.5,hold=1)),("in a real race",  "lon26",44,{}),("first man to ever","sawehome",5,{}),("this his mama and","sawedad",5,{})],
 "10c":[("START","sawedad",259,{}),("he said kelvin inspired","sawehome",12,{}),("and he sure he","ph_smile",0,{})],
 "11a":[("START","ph_port1",0,{}),("i cant prove it","cbs",275,{}),("the whole thing from","kapta",442.3,{}),("was 14 months","obj_calendar",6,{}),("some people train longer","il_lone",3.4,dict(slow=.4,hold=1))],
 "11b":[("START","cbs",306.5,{}),("if he thought anybody","cbs",335.6,{})],
}
OPEN=[(("06d",0),("06d",9)),(("08c",0),("08c",12)),(("11b",0),("11b",60))]
F_=lambda h,s:("fact",h,s)
OVS=[("four months later","01a",.3,4.2,F_("February 11, 2024","Near Kaptagat, Kenya")),
 ("its going about","01b",.1,4,F_("13 miles per hour","Kelvin's average speed for 26.2 miles")),
 ("START","02a",.3,4.4,F_("Chepkorio, Kenya","Elgeyo-Marakwet County")),
 ("he ran it in some","03b",.1,4.2,F_("Eldoret Half Marathon, 2018","His first big win, in borrowed shoes")),
 ("START","04b",.2,4.4,F_("Valencia, December 4, 2022","His first marathon")),
 ("START","04c",.1,4.2,F_("2:01:53","The fastest marathon debut ever")),
 ("START","04d",.2,4.4,F_("2:01:25","London, April 23, 2023")),
 ("he was running a","05a",.2,4.6,F_("Up to 170 miles a week","His coach's own numbers")),
 ("so he told him","05b",.1,5,F_("\u201cIn five years he'll be done\u201d","Gervais Hakizimana to AFP, 2023")),
 ("he had ran 2","06b",.1,4.2,F_("2:01:09","Eliud Kipchoge, Berlin 2022")),
 ("he did but they","06ba",.1,4.6,F_("1:59:40","Vienna, 2019. An exhibition, not a record")),
 ("around mile 19","06c",.1,4.2,F_("Chicago, October 8, 2023","His third marathon")),
 ("START","06d",.1,4.6,F_("2:00:35","World record, by 34 seconds")),
 ("START","07a",.2,2.4,F_("World Athlete of the Year","Out of stadia, December 11, 2023")),
 ("START","07b",.2,4.4,F_("Rotterdam, April 14, 2024","His next race")),
 ("he told him his","08a",.1,5,F_("\u201cHe can now run for 1:59\u201d","Samson Cheruiyot, on their last talk")),
 ("START","08b",.4,4.4,F_("February 11, 2024","About 11 p.m.")),
 ("the police did question","08d",.1,4.2,F_("Four men questioned","No charges reported")),
 ("the president of the","09a",.1,4.2,F_("Built in about a week","For the family, before the February 23 funeral")),
 ("they was saying they","09b",.1,5,F_("\u201cThey will burn my house, they will burn my family\u201d","Eliud Kipchoge to the BBC, May 2024")),
 ("and nobody wore it","10a",.1,4.4,F_("Bib No. 1, retired","Rotterdam Marathon, April 14, 2024")),
 ("and the man who won","10a",.1,4.2,F_("Abdi Nageeye","Won in 2:04:45, for Kelvin")),
 ("sebastian sawe","10b",.1,4.6,F_("1:59:30","Sabastian Sawe, London, April 26, 2026")),
 ("he said kelvin inspired","10c",.1,4.8,F_("\u201cI am sure he is proud of what I have done\u201d","Sabastian Sawe, 2026")),
 ("was 14 months","11a",.1,4.2,F_("December 2022 to February 2024","3 marathons, 3 wins"))]
SFX_=[("he was running a","05a",.5,("sfx","pen",.5)),("START","08c",.05,("sfx","boom_b",.4)),("he only needed 36","07b",.2,("sfx","beep",.3))]
AMB_=[("01b","02a","amb_feet",.35),("02a","03a","amb_feet",.4),("04b","05a","amb_crowd",.3),("06c","07a","amb_crowd",.4),("08b","08d","amb_night",.6),("10a","11a","amb_crowd",.3)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
