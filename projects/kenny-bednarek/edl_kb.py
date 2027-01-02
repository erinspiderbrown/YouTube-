"""EDL: Kenny Bednarek, four words on four headbands. Recreated objects (rc_o_*), real article pages with the quoted line lifted (rc_p_*),
the one real stands angle of the push (rc_s_*), his own channel's films and post-race interviews."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
KC="Kenny Bednarek's channel"; NLY="Noah Lyles' channel"; REC="Recreation"; STA="Filmed from the stands: Bodega Track"
NC="Nightcap with Shannon Sharpe, September 2025"; PU="Pulse Sports, May 16, 2025"; PU2="Pulse Sports, October 2025"; FX="Fox News, August 3, 2025"; WT="World-Track.org, December 29, 2026"
TAGS={"rise":KC,"lastprac":KC,"gold":KC,"pursuit4":KC,"mom":KC,"citius":"CITIUS MAG, August 3, 2025","citm5":"CITIUS MAG, September 2025","letsrun":"LetsRun.com, September 2026","wqow":"WQOW News 18, August 2021",
 "speakeasy":"Speakeasy, 2025","nca":NC,"ncb":NC,"ncc":NC,"tsexp":"My video, May 16, 2025","erinbeef":"Noah Williams, July 2025","noahwarm":NLY,"noahblk":NLY,"gabtrain":"TRACK: All-Access","gabint":"Bodega Track, September 2026","knot":"The Knot",
 "semi25":"Fan video, 2025 nationals","budfan2":"Fan video, September 2026","rc_p_fox":FX,"rc_p_foxshove":FX,"rc_p_apology":FX,"rc_p_call":FX,"rc_p_bwst":"The Black Wall Street Times, August 6, 2025","rc_p_two":"The Black Wall Street Times, August 6, 2025"}
for k in "gabby osint wink gone jun".split(): TAGS["rc_p_"+k]=PU
for k in "woman assault".split(): TAGS["rc_p_"+k]=PU2
for k in "985 1952".split(): TAGS["rc_p_"+k]=WT
for k in "race push replay walk".split(): TAGS["rc_s_"+k]=STA
for k in "anon b_dedi b_disc b_humb b_resp bands bands2 bands3 bands4 dedi floor hand humb medals phone room".split(): TAGS["rc_o_"+k]=REC
ME=cr(.86,.01,.10); XP=cr(.40,.275,.125); NW="crop=1080:608:0:700"; NW2="crop=1080:608:0:610"
CROPS_={"speakeasy":cr(.72,.277,.24),"semi25":"crop=1080:608:0:620","budfan2":"crop=900:506:160:272","gabtrain":cr(.8,.2,.02)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"gold":[(249,289),(685,697)],"pursuit4":[(659,862),(996,1000),(1031,1099)],"rise":[(274,275),(303,316),(324,326),(335,338),(356,362)],"mom":[(3,7),(244,246),(255,257),(338,340)],"wqow":[(82,90),(96,101)],"noahwarm":[(216,228)],"knot":[(284,292)]}
KB=("Kenny Bednarek","Minutes after the race","R")
def L(part,src,a,b,nm=None,**o):
    o.setdefault("raw",1); o.setdefault("subs",1)
    if nm: o["name"]=nm
    return ((("END",) if part=="END" else ("^",part)),src,a,b,TAGS[src],o)
PRE_SB=("rise",19.02,24.0,KC,dict(fin=.05,fout=.15,name=("Kenny Bednarek","2023, on his own channel","R")))
JU=[("Janelle","Junelle")]
SB_LIST=[   # the clip plays right BEFORE the named part
 L("05a","citius",51.51,57.56,KB,subfix=[("There's not unsportsmanlike","It's unsportsmanlike"),("shit","[beep]"),("with that And","with that.")],lock=(.08,.16)),
 L("06a","citius",36.80,41.2,mid=1,subfix=[("you wanna stare","If you wanna stare")]),
 L("07a","citius",47.20,49.6),
 L("08a","ncb",1.70,4.60,("Kenny Bednarek","On Nightcap, 7 weeks later","R"),lock=(.04,.2)),
 L("08a","ncb",12.80,14.36,lock=(.05,.06),subfix=[("So","")]),
 L("09a","speakeasy",92.98,102.5,("Noah Lyles","3-time Olympic medalist","R"),subfix=[("track me we","track meet, we"),("we we","we")],cuts=[(2.9,6.3,"rc_o_room",1,"")]),
 L("11a","wqow",72.64,82.42,("Mary Ann Bednarek","Kenny's mom, 2021","R"),lock=(.05,.2),subs=3,crop=cr(.62,.36,.04),vmax=5.9,cuts=[(5.9,9.3,"mom",200.3,"")]),
 L("12a","citius",64.80,69.2,KB),
 L("17a","tsexp",527.9,531.75,("Me","May 16, 2025","R"),crop=ME,lock=(.05,.15)),
 L("17a","tsexp",535.4,538.75,crop=ME,lock=(.05,.3),subfix=[("Benerik","Bednarek"),("don't think","I don't think"),("Kenny man","Kenny, man.")]),
 L("18a","erinbeef",99.04,104.7,("Noah Williams","Sprinter, July 2025","R"),crop=NW,subs=0),
 L("19a","ncc",6.55,13.2,("Shannon Sharpe","Nightcap, September 2025","R"),cuts=[(2.7,5.3,"rc_o_anon",3,"")],subfix=[("burner count track spice that that","burner account, Track Spice, that")]),
 L("20a","ncc",13.66,15.36,("Kenny Bednarek","Nightcap, September 2025","R"),lock=(.05,.3)),
 L("20a","ncc",18.00,21.50,lock=(.1,.1)),
 L("21a","speakeasy",149.90,154.9,("Noah Lyles","On the push","R"),subfix=JU),
 L("22a","citius",106.73,111.44,KB,lock=(.06,.14),subfix=[("got my number","He got my number")]),
 L("24a","nca",3.34,8.40,("Kenny Bednarek","Nightcap, September 2025","R"),lock=(.04,.06),subfix=[("Right",""),("there","")]),
 L("25a","letsrun",239.5,243.8,("Kenny Bednarek","September 2026","R"),subfix=[("bad with","bag with")]),
 L("26a","letsrun",350.33,359.50,lock=(.12,.3),subfix=[("to be able to get a gold","To be able to get a gold")],cuts=[(4.3,6.9,"rc_o_medals",2,"")]),
]
H=dict(hold=1); Z=lambda s:dict(hold=1,slow=s)
p=lambda n,t=0:("rc_p_"+n,t,{}); o_=lambda n,t=0:("rc_o_"+n,t,{}); s_=lambda n,t=0:("rc_s_"+n,t,{}); k_=lambda t:("lastprac",t,H); u=lambda t:("pursuit4",t,H)
c=lambda src,t,crop:(src,t,dict(hold=1,crop=crop)); v=lambda src,t:(src,t,H)
Q=lambda ph,x:(ph,)+x
B={
 "01a":[Q("START",o_("bands")),Q("so i wrote",o_("hand")),Q("and we gonna",o_("b_resp"))],
 "02a":[Q("START",s_("replay",.2)),Q("and he the same dude",o_("anon")),Q("he say that",u(939.3)),Q("but it's some",k_(640))],
 "03a":[Q("START",o_("b_resp",4)),Q("august 3rd",v("semi25",.6)),Q("noah run him down",s_("race")),Q("and he turn",v("noahblk",541))],
 "04a":[Q("START",s_("race",3.0)),Q("and kenny walk up",s_("push",2.2))],
 "05a":[Q("START",s_("replay")),Q("and yeah",v("noahblk",207)),Q("but he beat you",p("fox")),Q("and then he looked",s_("race",3.4)),Q("you can't put hands",p("two"))],
 "06a":[Q("START",k_(560)),Q("he ran 5",k_(320)),Q("noah was fresh",v("noahwarm",194)),Q("then he let",k_(340))],
 "07a":[Q("START",o_("b_resp",6)),Q("so it was never",p("foxshove")),Q("7 weeks later",v("nca",.1))],
 "08a":[Q("START",k_(570)),Q("so he walked",s_("walk")),Q("and noah told",v("noahwarm",33)),Q("and he used",v("noahwarm",87))],
 "09a":[Q("START",o_("room",4)),Q("nobody need",p("assault")),Q("they both say",s_("walk",4)),Q("the headband still",o_("bands2"))],
 "10a":[Q("START",o_("b_humb")),Q("him and his twin",v("gold",607)),Q("and a single mama",v("mom",210)),Q("small town",v("gold",90)),Q("his grades",v("gold",527)),Q("so he went",v("rise",224.4)),Q("then he brought",o_("medals")),Q("and the local",v("wqow",4))],
 "11a":[Q("START",v("mom",120)),Q("now this him",v("citius",20))],
 "12a":[Q("START",v("citius",180)),Q("and then at worlds",v("citm5",20)),Q("noah beat him",v("noahblk",11))],
 "12b":[Q("START",v("noahblk",296)),Q("he did give noah",v("citius",170)),Q("so i ain't",o_("bands3"))],
 "13a":[Q("START",o_("b_disc")),Q("cause discipline",k_(468)),Q("it's knowing",u(896))],
 "13b":[Q("START",o_("anon",2)),Q("most of it was",c("tsexp",822.6,XP)),Q("but they'd slide",o_("anon",7)),Q("one post asked",v("gabtrain",808)),Q("stuff like that",v("gabtrain",1060))],
 "14a":[Q("START",v("gabint",100)),Q("she said she did",p("gabby")),Q("and she was pretty",c("tsexp",97,XP)),Q("then she said",p("wink")),Q("philly had",k_(541)),Q("kenny was in it",k_(101)),Q("so was a whole",v("semi25",1.0))],
 "15a":[Q("START",v("knot",68)),Q("trying to be",p("jun")),Q("so whoever",v("knot",260))],
 "15b":[Q("START",p("gone")),Q("nobody put",o_("anon",5)),Q("so all of",c("tsexp",140,XP)),Q("and one name",c("tsexp",300,ME))],
 "16a":[Q("START",c("tsexp",310,ME)),Q("and the other",k_(9)),Q("cause somebody",o_("anon",2)),Q("and look what",c("tsexp",600,ME))],
 "17a":[Q("START",c("tsexp",640,ME)),Q("then it's the week",v("noahwarm",47)),Q("and noah williams",c("erinbeef",82.6,NW2)),Q("he talking like",v("noahwarm",114))],
 "18a":[Q("START",v("knot",132)),Q("and they said it",p("jun",2)),Q("3 days after",s_("push",1.2)),Q("so when shannon",v("ncc",.4))],
 "19a":[Q("START",u(945.1))],
 "20a":[Q("START",k_(420)),Q("and nobody ever",k_(400)),Q("he been accused",k_(570)),Q("but somebody asked",v("noahwarm",422))],
 "21a":[Q("START",v("knot",4.6)),Q("so junelle say",p("jun",3)),Q("williams say",c("erinbeef",86.6,NW2)),Q("kenny say it",k_(720)),Q("and noah say",p("woman")),Q("i think they all",o_("anon",6)),Q("that's just my",c("tsexp",700,ME))],
 "21b":[Q("START",o_("b_disc",3)),Q("i can take",k_(762))],
 "22a":[Q("START",o_("phone")),Q("if you got a problem",p("call")),Q("and he right",u(540)),Q("but he had",o_("phone",5)),Q("he showed out",s_("replay",.6))],
 "22b":[Q("START",c("tsexp",740,ME)),Q("i ain't trippin",o_("anon",8)),Q("but he told",v("ncc",2)),Q("you don't block",u(896)),Q("discipline coming",o_("bands4"))],
 "23a":[Q("START",o_("b_dedi"))],
 "23b":[Q("START",o_("medals")),Q("2024 silver",o_("medals",5)),Q("i been calling",c("tsexp",500,ME)),Q("and he know",k_(505))],
 "24a":[Q("START",k_(541)),Q("that same summer",v("semi25",2.6)),Q("and then worlds",v("citm5",60))],
 "25a":[Q("START",u(254)),Q("and this past",u(1108.2)),Q("9 85",p("985")),Q("and the next",p("1952")),Q("three hundred",v("letsrun",30))],
 "26a":[Q("START",o_("medals",3)),Q("and noah wasn't",v("noahwarm",422)),Q("but kenny beat",v("budfan2",38)),Q("so i'm not",u(1138.9)),Q("that headband",o_("dedi"))],
 "27a":[Q("START",o_("bands4",3)),Q("and kenny picked",o_("hand",5)),Q("he a hell",k_(504.4)),Q("i just don't",k_(680)),Q("his mama said",v("mom",203)),Q("it might be",o_("humb"))],
}
F_=lambda h,x="":("fact",h,x)
OVS=[("august 3rd","03a",.1,2.8,F_("2025 US Championships, 200m final","August 3, 2025")),("noah run him down","03a",.5,3.2,F_("Lyles 19.63   Bednarek 19.67","")),
 ("noah beat him","12a",.2,3.0,F_("Lyles 19.52   Bednarek 19.58","2025 World Championships, 200m final")),
 ("so junelle say","21a",0,.01,F_("","")),("2021 silver","23b",.1,2.2,F_("2021  silver","Olympics, 200m")),("2022 silver","23b",.1,2.4,F_("2022  silver","Worlds, 200m, with a fractured toe")),("2024 silver","23b",.1,1.7,F_("2024  silver","Olympics, 200m")),("2025 silver","23b",.1,1.9,F_("2025  silver","Worlds, 200m")),
 ("that same summer","24a",.2,2.6,F_("2025 US 100m champion, 9.79","")),("three hundred","25a",.1,2.4,F_("$300,000","two wins, two nights"))]
OVS=[x for x in OVS if x[4][1]]
sf=lambda n,gn:("sfx",n,gn)
SFX_=[("so i wrote","01a",.3,sf("marker",.4)),("START","03a",.1,sf("cloth",.3)),("and kenny walk up","04a",1.5,sf("boom",.34)),("the headband still","09a",.5,sf("cloth",.5)),("START","10a",.3,sf("cloth",.3)),("so i ain't","12b",.5,sf("cloth",.42)),("START","13a",.3,sf("cloth",.3)),
 ("START","13b",.3,sf("buzz",.16)),("START","22a",.1,sf("buzz",.24)),("discipline coming","22b",.5,sf("cloth",.5)),("START","23a",.3,sf("cloth",.3)),("and kenny picked","27a",.2,sf("marker",.32)),("miss mary ann","27a",1.2,sf("boom",.2))]
AMB_=[("03a","06a","amb_crowd",.16),("24a","27a","amb_crowd",.12)]
MUSIC=[("M1","01a","03a",.33),("M2","03a","10a",.34),("M3","10a","13a",.33),("M4","13a","23a",.34),("M5","23a",None,.35)]
OPEN=[]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,q:PART[q] if ph=="START" else a(ph,PART[q]-.3,win=26)
    for q,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,q)-.08),src,ss,**dict(o))
    for ph,q,dl,dur,spec in OVS: O(max(0,at(ph,q)+dl),dur,spec)
    for ph,q,dl,spec in SFX_: O(max(0,at(ph,q)+dl),2.0,spec)
    for p0,p1,nm,gn in AMB_: O(PART[p0],(PART[p1] if p1 else 386)-PART[p0],("amb",nm,gn))
