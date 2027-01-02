"""EDL: Alysha Newman, three stories and four dates. A lit game-show board (rc_b_*) fills square by square; the real ruling (rc_p_*) has its lines lifted out;
her own interviews and training film; labelled recreations (rc_o_*). Podcast clips stay around five seconds each. Nothing from her subscription page."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
REC="Recreation"; RUL="Athletics Integrity Unit ruling, April 29, 2026"; AAH="Athletes After Hours podcast"; CBC="CBC Sports"
TAGS={"gracie":AAH,"swap1":"Sport Swap","swap2":"Sport Swap","sit":CBC,"cbcof":"CBC","poles":CBC,"paris":"Canada Olympic House, 2024","nacac":"T&FTV, 2018","cfpl":"CFPL London, 2018","vmag":"2021 interview",
 "emu":"College interview, 2013","feud":"Family Feud Canada","resp":"Alysha Newman","bitbuy":"Bitbuy","hidden":"Hidden Talents","rc_h_kerley":"Photo: jenaragon94, CC BY 2.0","rc_h_coleman":"Photo: jenaragon94, CC BY 2.0","rc_h_kerley2":"Photo: filip bossuyt, CC BY 2.0"}
for k in "title dates fn2 early key phone none studio post fn6 call mail hist rev1 rev2 rev3 offer end end2 cut fn14 evade kc ban".split(): TAGS["rc_p_"+k]=RUL
for k in "knock glass phone hosp key sign kit stage laptop letter".split(): TAGS["rc_o_"+k]=REC
CROPS_={"gracie":cr(.86,.13,.0),"vmag":cr(.62,.36,.08)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"cbcof":[(44,58),(64,65),(80,98),(104,111),(116,117),(124,138),(144,150),(155.5,157)],"nacac":[(0,3),(16,17),(41,63),(80,87),(168,169)],"paris":[(60,61),(90,100.5),(126,142),(198,199),(252,253),(264,265),(306,307)],
 "sit":[(0,2),(59,61),(79,81),(179,181),(739,765)],"poles":[(36,41.5),(84,95),(125,140)],"bitbuy":[(19,22)],"hidden":[(0,4),(30,31),(55,56),(130,131),(150,158),(190,198)]}
NM=("Alysha Newman","Olympic pole vaulter","R")
def L(part,src,a,b,nm=None,**o):
    o.setdefault("raw",1)
    if src not in("feud","resp"): o.setdefault("subs",1)
    if nm: o["name"]=nm
    return ((("END",) if part=="END" else ("^",part)),src,a,b,TAGS[src],o)
PRE_SB=("gracie",1452.56,1457.0,AAH,dict(fin=.05,fout=.18,subs=1,subfix=[("8 30","8:30")],name=("Alysha Newman","Olympic bronze medalist, pole vault","R")))
SB_LIST=[   # the clip plays right BEFORE the named part
 L("03a","feud",26.82,32.11,lock=(0.05,0.3),vmax=5.2),
 L("04a","cbcof",106.53,112.5,lock=(0.1,0.3),vsrc="poles",vss=12.2,),
 L("05a","resp",71.90,78.72,lock=(0.09,0.05)),
 L("06a","gracie",1265.04,1270.36,("Alysha Newman",AAH,"R"),lock=(0.03,0.05),vmax=3.4,cuts=[(3.3,4.45,"rc_o_knock",7,"")]),
 L("08b","gracie",1463.31,1466.22,lock=(0.05,0.06),cuts=[(0,1.2,"rc_o_glass",6,"")]),
 L("09a","gracie",1487.56,1493.02,lock=(0.06,0.3)),
 L("10a","resp",79.72,86.96,lock=(0.14,0.06)),
 L("11a","gracie",1564.59,1570.15,lock=(0.08,0.2),vmax=3.7),
 L("12a","gracie",1062.205,1067.75,lock=(0.03,0.3),vmax=4.2),
 L("14a","gracie",1011.32,1016.19,lock=(0.05,0.2)),
 L("15a","gracie",690.60,694.55,lock=(0.03,0.2),vmax=3.3),
 L("16a","paris",125.30,131.31,lock=(0.09,0.2),vsrc="poles",vss=3.0),
 L("17a","gracie",1703.53,1706.5,lock=(0.03,0.08)),
 L("17b","gracie",1695.78,1697.78,lock=(0.03,0.12),cuts=[(0,1.05,"poles",102,"")]),
 L("END","resp",100.21,102.84,lock=(0.09,0.06)),
]
H=dict(hold=1); Z=lambda s:dict(hold=1,slow=s)
b=lambda n,t=0:("rc_b_"+n,t,{}); p=lambda n,t=0:("rc_p_"+n,t,{}); o_=lambda n,t=0:("rc_o_"+n,t,{}); g=lambda t:("gracie",t,H); s=lambda t,**k:("sit",t,dict(hold=1,**k))
Q=lambda ph,x:(ph,)+x
B={
 "01a":[Q("START",("feud",0,H)),Q("she told the drug",o_("kit")),Q("and if you only",("feud",16,H)),Q("olympic medalist",("nacac",164,H)),Q("stuck between",o_("stage")),Q("but i sat",p("title")),Q("and it don't match",s(121))],
 "01b":[Q("START",("sit",1041,H)),Q("about how she got",s(300)),Q("the paper got",p("dates")),Q("so i put",b("dates"))],
 "02a":[Q("START",("poles",114.3,H)),Q("bronze medal at",("cbcof",195.2,H)),Q("the first woman",("poles",47,H)),Q("and when she cleared",("poles",102,Z(.6))),Q("she grabbed",("poles",120,H))],
 "03a":[Q("START",("cfpl",6,H)),Q("and she was already",("nacac",196.5,H)),Q("cause in 2021",("vmag",20,H))],
 "04a":[Q("START",("poles",15,H)),Q("a grown woman",("poles",97.6,H)),Q("her body",s(361)),Q("this about a",o_("glass"))],
 "04b":[Q("START",s(501)),Q("write down where",o_("laptop")),Q("test to show",o_("knock")),Q("that's a strike",o_("letter")),Q("and it ain't got",o_("kit",4)),Q("she been on that",("emu",20,H))],
 "05a":[("START","rc_b_r1",0,dict(mid=1)),Q("she put down 8",o_("laptop",5)),Q("the tester get",o_("knock",3)),Q("and he stay out",p("early")),Q("nobody come",o_("glass",3))],
 "06a":[Q("START",b("r1pod"))],
 "06b":[Q("START",o_("laptop",3)),Q("the way the ruling",s(441)),Q("she said she lost",p("key")),Q("she emailed him",p("key",3.5)),Q("and 2 minutes",p("key",6))],
 "06c":[Q("START",b("r1key"))],
 "07a":[Q("START",b("r2")),Q("testa knock",o_("glass",1)),Q("testa called",o_("phone")),Q("they wrote her",o_("letter")),Q("the rulings say",p("none"))],
 "07b":[Q("START",b("r2b")),Q("to me that's",s(601)),Q("but if that story",b("move")),Q("and it's the car",o_("key")),Q("and she ain't bring",g(1300))],
 "08a":[Q("START",b("r3")),Q("the letter about",o_("letter",4)),Q("it's 8",o_("glass",5)),Q("and this time",s(861))],
 "08b":[Q("START",o_("stage",3)),Q("ain't no telling",("feud",48.6,H))],
 "09a":[Q("START",s(881)),Q("the testicide",p("studio")),Q("she agreed to",p("post")),Q("and the ruling admit",p("fn6")),Q("in the little",p("fn6",6.3))],
 "09b":[Q("START",("swap1",811,H)),Q("but her lawyer",b("r3b")),Q("and her assistant",p("call")),Q("so they checked",o_("laptop",6)),Q("the email with",p("mail")),Q("and her call",p("hist")),Q("anyway she",o_("phone",4))],
 "09c":[Q("START",o_("laptop",1)),Q("she already did",p("key",4))],
 "10a":[Q("START",b("r4"))],
 "11a":[Q("START",o_("hosp")),Q("i don't care",("poles",60,H)),Q("and that's the only",b("r4b"))],
 "11b":[Q("START",s(1001)),Q("the rulings say",p("fn2"))],
 "11c":[Q("START",b("r4c")),Q("and she say the",("feud",5,H))],
 "12a":[Q("START",("poles",63,H)),Q("what the ruling",o_("letter",1)),Q("the first 2",p("rev1")),Q("and the deadline",p("rev2")),Q("the 3rd one",p("rev3")),Q("they offered her",p("offer")),Q("she signed it",o_("sign"))],
 "13a":[Q("START",p("cut")),Q("the normal band",p("cut",3.5)),Q("she said she already",p("end")),Q("before any of",p("end2")),Q("cuz she barely",("poles",99,H)),Q("now hear her",("poles",21,H))],
 "14a":[Q("START",p("end2",3)),Q("on the mic",("paris",271,H)),Q("and this is what",s(901))],
 "15a":[Q("START",p("fn14")),Q("she's been going",("paris",145,H))],
 "16a":[Q("START",("cfpl",10,H)),Q("folks quit",("nacac",136,H)),Q("but most folks",p("cut",5))],
 "16b":[Q("START",("rc_h_kerley",0,{})),Q("and they gave him",p("kc")),Q("christian coleman",("rc_h_coleman",0,{})),Q("and he still had",("rc_h_coleman",6,{})),Q("newman band",p("ban")),Q("the next olympics",("poles",114.5,H)),Q("she ain't gonna",("sit",1001,H))],
 "17a":[Q("START",("cbcof",4.5,H)),Q("i've been said",("poles",66,H)),Q("nobody in this",o_("kit",2)),Q("the ruling say it",p("evade")),Q("they told her she",p("post",1)),Q("and they still",p("ban",2))],
 "17b":[Q("START",o_("laptop",5)),Q("and the podcast",g(1010))],
 "18a":[Q("START",("feud",0.2,H)),Q("and your answer",b("end"))],
}
F_=lambda h,x="":("fact",h,x)
OVS=[("bronze medal at","02a",.1,1.75,F_("Olympic bronze","Paris, August 2024")),("the first woman","02a",.2,2.6,F_("First Canadian woman","to win an Olympic pole vault medal")),
 ("3 strikes","04b",0,2.6,F_("3 misses in 12 months","counts as an anti-doping violation")),
 ("they told her she could ask","12a",0,0.01,F_("","")),
 ("START","16b",.2,2.4,F_("Fred Kerley","2 years")),("christian coleman","16b",.15,2.6,F_("Christian Coleman","18 months, missed the Tokyo Olympics")),
 ("the next olympics","16b",.2,2.4,F_("Los Angeles 2028","Her ban ends August 2, 2027"))]
OVS=[x for x in OVS if x[4][1]]
sf=lambda n,gn:("sfx",n,gn)
SFX_=[("she told the drug","01a",.1,sf("doorbell",.22)),("four of","01b",-.1,sf("flip",.4)),("START","05a",.3,sf("ding",.22)),("the tester get","05a",.2,sf("knock",.42)),("START","06a",.3,sf("flip",.4)),("START","06c",.4,sf("flip",.4)),
 ("august","07a",-.1,sf("flip",.38)),("testa knock","07a",.15,sf("knock",.38)),("testa called","07a",.1,sf("phone",.24)),("START","07b",.45,sf("flip",.38)),("go here","07b",-.25,sf("flip",.42)),("august","08a",-.1,sf("flip",.38)),("moved up","09b",-.1,sf("flip",.38)),
 ("november","10a",-.1,sf("flip",.4)),("where i got","11a",-.1,sf("flip",.38)),("START","11c",.4,sf("flip",.36)),("the hospital","11c",0,sf("buzz",.16)),("she gave one","18a",0,sf("boom",.24))]
AMB_=[("01a","01b","amb_studio",.14),("02a","03a","amb_street",.12),("18a",None,"amb_studio",.14)]
MUSIC=[("M1","01a","03a",.33),("M3","03a","05a",.32),("M2","05a","08a",.34),("M1","08a","10a",.32),("M4","10a","14a",.34),("M3","14a","17a",.31),("M5","17a",None,.35)]
OPEN=[]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,q:PART[q] if ph=="START" else a(ph,PART[q]-.3,win=26)
    for q,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,q)-.08),src,ss,**dict(o))
    for ph,q,dl,dur,spec in OVS: O(max(0,at(ph,q)+dl),dur,spec)
    for ph,q,dl,spec in SFX_: O(max(0,at(ph,q)+dl),2.0,spec)
    for p0,p1,nm,gn in AMB_: O(PART[p0],(PART[p1] if p1 else 386)-PART[p0],("amb",nm,gn))
