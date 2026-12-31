"""EDL: BU track. No NBC/Olympic/Diamond League/RunnerSpace/FloSports/NCAA-broadcast footage: BU's own film, CITIUS/LetsRun interviews, athletes' own vlogs, labelled animations."""
BV,F5,F3,KE,NW,NB,FI,RU,RP,RT,N1,N2,WO,MA="butv","fleet5k","fleet3k","kensei","nicowork","nbtour","fisher","ruthe348","ruthepod","ruthetalk","nico1257","nico1325","wolfe","maier"
CM="CITIUS MAG"
TAGS={BV:"BU Today",F5:"Athlete vlog, BU",F3:"Athlete vlog, Boston",KE:"Kensei, BU meet vlog",NW:"Nico Young training vlog",NB:"New Balance track tour",FI:"CITIUS MAG, February 2025",RU:"CITIUS MAG, January 2026",
 RP:"CITIUS MAG Podcast",RT:"CITIUS MAG Podcast",N1:"CITIUS MAG, January 26, 2024",N2:"CITIUS MAG, March 8, 2024",WO:"CITIUS MAG, March 8, 2024",MA:"LetsRun, November 2022"}
CROPS_={NW:"crop=1000:562:280:0",NB:"crop=1700:956:0:110",RT:"crop=600:337:1188:236",RP:"crop=676:380:1198:300"}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={BV:[(33,40.5),(88.5,98),(98,105),(113,121),(179,183),(308,330)],F5:[(80,90),(101,113.5),(149,156),(189,199)],F3:[(196,200),(245,257)],NW:[(11,29)],KE:[(-1,26),(75,93),(104.2,111),(119.9,123),(132,134.2),(143,149.6),(160.6,188.9),(198.6,231.6),(238.6,262.5),(321.9,336)]}
FIX=[("but But","but"),("most other bank tracks","most other banked tracks"),("many other bank tracks","many other banked tracks"),("track in the field","track and the field"),("Niko","Nico"),("have haven't been like fantastic","haven't been like fantastic"),("352","3:52"),("348","3:48")]
def L(part,src,a,b,nm=None,**o):
    o.setdefault("subs",1); o.setdefault("subfix",FIX); o.setdefault("raw",1)
    if nm: o["name"]=(nm[0],nm[1],"")
    return (("^",part),src,a,b,TAGS.get(src,""),o)
PRE_SB=(RU,52.5,56.1,TAGS[RU],dict(subs=1,subfix=FIX))
GS=("Gabe Sanders","Boston University head coach")
SB_LIST=[
 L("01b",N1,46.2,57.1,("Nico Young","Minutes after the 12:57 at BU")),
 L("02a",BV,58.2,67.85,GS),
 L("03a",BV,79.8,87.2,GS),
 L("03b",BV,188.95,203.85,GS),
 L("04a",BV,168.2,178.1,("TJ McKenna","Science educator, on the banked turns")),
 L("06a",BV,20.75,24.9,GS),
 L("08a",RT,56.88,70.95,("Kyle Merber","Former pro miler, CITIUS MAG")),
 L("08b",N2,230.3,237.85,("Nico Young","After the 13:25 championship win")),
]
SL=dict(slow=.6); H=dict(slow=.5,hold=1)
B={
 "01a":[("START",N1,8,dict(slow=.6,hold=1)),("6 weeks later",N2,5,SL),("running for a national",N2,60,SL),("thats 28 seconds","obj_clock_b",2,{}),("and he aint even","obj_clock_a",3,{})],
 "01b":[("START",N2,165,SL),("but when i seen",KE,311,{}),("i went and pulled",BV,216,{}),("cause i been saying",BV,234,{}),("and i wanted to see",BV,109,{})],
 "02a":[("START","obj_notebook",7,{}),("the mile the",F5,92,{}),("and i aint compare",F3,160,{}),("i compared each","anim_two",.3,{})],
 "02b":[("START",KE,283,{}),("and what you average",F3,232,{}),("in the 5k the men","obj_notebook",3,{}),("the women was",BV,24.5,SL),("same legs","anim_two",3.5,{}),("and the only thing",BV,2.15,{"slow":0.68})],
 "03a":[("START",BV,3,{}),("and if you just walked",BV,6,{}),("its 200 meters",BV,195,{}),("but look at what",BV,192,SL),("its rubber on top","obj_layers",0,{}),("so when you put","anim_floor",0,dict(slow=.75,hold=1))],
 "03b":[("START",BV,157,{}),("so you dont gotta",BV,105.5,{}),("think about how","obj_lapcounter",0,{}),("so you hitting 50",F5,114.5,{}),("and every 1",F5,121,{})],
 "04a":[("START","obj_lab",0,{}),("figured out you could","anim_floor",4,dict(slow=.7,hold=1)),("if the floor too hard","obj_flatgym",0,{}),("and if its too soft","obj_layers",7,{}),("but its a spot","anim_floor",2.4,dict(slow=.7,hold=1))],
 "04b":[("START","obj_layers",9,{}),("and the harvard runners","anim_two",1.5,{}),("and the teams that","anim_two",3,dict(slow=.7,hold=1)),("2 percent dont",F5,95,{}),("and now you talking","obj_lapcounter",7,{})],
 "05a":[("START","obj_lab",12,{}),("so i aint gonna",BV,138,{}),("a running scientist","obj_napkin",0,{}),("stretch that out",F5,128,{})],
 "05b":[("START",KE,135,{}),("and bu own coach",BV,72,dict(slow=.7)),("they been accused",BV,204.4,{}),("he pulled out the",BV,210,dict(slow=.6)),("and i believe him",BV,284,{}),("im saying the rule",F5,135,{}),("and then everybody","obj_asterisk",0,{})],
 "06a":[("START",BV,290,{}),("in 2023","obj_bibs",0,{}),("and all 16","obj_bibs",7,{}),("every last 1",F3,162,{})],
 "06b":[("START",F5,66,{}),("and in the mens",KE,150,{}),("so if you a kid","obj_flatgym",4,{}),("you at home running",NW,2,{}),("and you looking at","obj_flatgym",12,{})],
 "06c":[("START",NW,6,{}),("its about who got","obj_boarding",0,{})],
 "07a":[("START",F5,76,{}),("parker wolfe",WO,4,dict(slow=.6,hold=1)),("then he got in",WO,60,SL),("and he ran",WO,100,SL)],
 "07a2":[("START",MA,40,dict(slow=.6,crop="crop=900:506:330:210",hold=1)),("and 10 months later",F3,222,{}),("patrick",BV,222,{}),("and anywhere else",F3,212,{})],
 "07b":[("START",KE,270,{}),("sam ruth ran",RU,3,dict(slow=.6,hold=1)),("and thats the 1",RU,40,SL),("2 weeks later",RU,22,SL),("i aint got nothing",RU,72,SL),("but which 1",RU,90,dict(slow=.5,hold=1))],
 "08a":[("START",KE,112,{}),("people go to bu",KE,190,{}),("they got a rabbit","anim_pack",.2,{}),("and a championship",N2,120,SL),("the real big names",FI,20,SL)],
 "08b":[("START",FI,60,SL),("and nico done",NW,168,{}),("so no the track",F5,145,dict(slow=.8)),("but if it was only","anim_pack",2.5,{}),("then any fast",F3,120,{}),("and that aint",BV,252,{})],
 "09a":[("START","obj_flipcards",0,{}),("i took the best",F3,260,{}),("at new balance",NB,24,{}),("a newer track",NB,162,{}),("they was 10",F3,130,{})],
 "09b":[("START","obj_flipcards",6,{}),("the armory","obj_flipcards",11,{}),("bu the 1 that",BV,12,{}),("and when you put",F5,140,{}),("bu win",KE,315,{})],
 "09c":[("START",NW,288,{}),("its way bigger",NW,300,{}),("so everybody already","obj_lapcounter",11,{}),("so name me another",NB,180,{}),("i looked",BV,16.5,dict(slow=.5,hold=1))],
 "10a":[("START",BV,258,{}),("for the next world","obj_boarding",6,{}),("if you run 200",F5,142,dict(slow=.7)),("it still help","obj_ticketpunch",0,{})],
 "10b":[("START",F5,70,{}),("but citius",BV,246,{}),("and i agree",KE,140,{}),("nobody was out","obj_flatgym",13,{}),("they was flying to 1",BV,42.5,dict(hold=1))],
 "11a":[("START","obj_bibs",10,{}),("matter fact this",BV,264,{}),("so now the raw",BV,282,{}),("and you know what",KE,275,{}),("and 18 men",KE,290,{}),("so the people running","obj_ticketpunch",7,{}),("and the people running college",KE,234,{})],
 "12a":[("START",BV,270,{}),("keep the track",F5,117.5,{}),("just put a mark","obj_asterisk",3,{}),("the same way we","obj_windgauge",0,{}),("we just know",F3,268,{})],
 "12b":[("START","obj_bibs",3,{}),("to me thats",BV,238,{}),("it aint the runners",N1,120,SL),("and it aint even",BV,3,SL),("its everybody looking","obj_asterisk",8,{}),("so if you ran",KE,308,{}),("what you run","anim_two",4.5,dict(slow=.4,hold=1))],
}
OPEN=[(("01a",-4.8),("01a",-1.0)),(("03a",18),("03a",25)),(("12b",18),("12b",40))]
F_=lambda h,s:("fact",h,s)
OVS=[("START","01a",.3,4.6,F_("12:57.14","Boston University, January 26, 2024")),
 ("6 weeks later","01a",.4,4.2,F_("13:25.29","NCAA indoor final, New Balance track, Boston")),
 ("the mile the","02a",.1,4.4,F_("2023 to 2026","World Athletics results. Mile, 3,000, 5,000")),
 ("and what you average","02b",.2,4.2,F_("Same runner, same season","BU average vs average at other indoor tracks")),
 ("START","03a",.2,3.6,F_("Opened in 2002","Boston University Track and Tennis Center")),
 ("START","03b",.2,3.6,F_("Banked up to 18 degrees","Many other tracks: 10 to 11")),
 ("START","04a",.2,4.2,F_("Harvard, 1970s","Thomas McMahon and Peter Greene")),
 ("and the teams that","04b",.1,4,F_("About 3% home, 2% visitors","McMahon and Greene, tuned track")),
 ("a running scientist","05a",.1,4.4,F_("Geoff Burns","His own words: napkin math")),
 ("in 2023","06a",.1,4.2,F_("16 of 16","Men's 5,000 qualifiers, 2023. BU meet notes")),
 ("START","06b",.2,4.4,F_("53 of 96 qualifiers","Mile, 3,000 and 5,000, 2026 NCAA indoor. Golobos")),
 ("parker wolfe","07a",.2,3.6,F_("Parker Wolfe","13:13 at BU, December 2023")),
 ("then he got in","07a",.2,3.6,F_("13:27","Same championship race, New Balance track")),
 ("START","07a2",.2,3.6,F_("Alex Maier","13:25 in Seattle, 13:11 at BU")),
 ("patrick","07a2",.2,4.2,F_("Patrick Dever","13:04 at BU, 13:19 best anywhere else")),
 ("sam ruth ran","07b",.2,3.6,F_("Sam Ruthe, age 16","3:48.88 at BU")),
 ("2 weeks later","07b",.2,3.4,F_("3:52","Two weeks later, another indoor track")),
 ("START","08b",.2,4.2,F_("Grant Fisher","12:44.09 at BU, 12:46.96 outdoors")),
 ("START","09a",.2,3.6,F_("Best there vs. best anywhere else","Men's 5,000, same season")),
 ("and when you put","09b",.2,4.4,F_("BU wins 80% of the time","Best at BU vs. best at other indoor tracks")),
 ("START","09c",.2,4,F_("Oversized track","The Dempsey in Seattle is about 307 meters around")),
 ("for the next world","10a",.3,4.4,F_("World Athletics, 2027 Worlds","200 m and up on short tracks: no entry standard")),
 ("but citius","10b",.1,4,F_("CITIUS MAG","\u201cClearly aimed at\u201d BU\u2019s \u201cmagic track\u201d")),
 ("matter fact this","11a",.1,4.2,F_("NCAA Division I, 2026-27","Track-size and altitude conversions removed")),
 ("and 18 men","11a",.1,4,F_("18 men under 13:30","BU season opener, December 5, 2026")),
 ("what you run","12b",.4,30,("last","What you run everywhere else?","Data: World Athletics season lists, 2023 to 2026"))]
SFX_=[("thats 28 seconds","01a",.0,("sfx","flip",.5)),("think about how","03b",.05,("sfx","bell",.45)),("START","09a",.1,("sfx","flip",.55)),("it still help","10a",.3,("sfx","flip",.4)),("just put a mark","12a",.5,("sfx","marker",.6)),("i went and pulled","01b",.1,("sfx","marker",.4))]
AMB_=[("01a","02a","amb_meet",.4),("03a","04a","amb_meet",.35),("06a","07a","amb_meet",.4),("08a","09a","amb_meet",.4),("11a","12a","amb_meet",.45)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    for ph,p,dl,dur,spec in OVS: O(at(ph,p)+dl,dur,spec)
    for ph,p,dl,spec in SFX_: O(at(ph,p)+dl,2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0]-.3,PART[p1]-PART[p0],("amb",nm,g))
