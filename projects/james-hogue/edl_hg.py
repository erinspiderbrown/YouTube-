"""EDL: James Hogue. The 1991 Princeton police tape runs through the whole film: every answer he gives opens the next chapter."""
def cr(w,x,y,h=None): return f"crop=iw*{w}:ih*{h or w}:iw*{x}:ih*{y}"
CM="Con Man (2003), dir. Jesse Moss"; TAPE="Princeton police tape, 1991. "+CM; NJN="New Jersey Network, 1991. "+CM
TAGS={"dm":CM,"trailer":CM,"princeton":"Campus Mania","aspen":"TAPP Channel","utah":"Hubbard POV","harvard":"Harvard Mineralogical Museum. Earth Talks"}
P=dict(seattle="Knight-Ridder / Seattle Times, March 1, 1991",deseret91="Deseret News, March 1, 1991",verde="Verde Magazine, 2017",paw="Princeton Alumni Weekly",crimson="The Harvard Crimson, 1993",univarch="Princeton University Archives",
 aspen1="The Aspen Times, November 3, 2016",aspen2="The Aspen Times",aspen3="The Aspen Times, January 12, 2021",aspen4="The Aspen Times",denver7="Denver7")
import json as _j,os as _o
for k,(pg,_) in _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"py/quotes.json"))).items(): TAGS["rc_p_"+k]=P[pg]
for k in "jersey trunk shed evid sat letter dorm phone cabin camp oaks suv stash library tape".split(): TAGS["rc_o_"+k]="Recreation"
WG="Photo: WGN News"; HI="Carol M. Highsmith / Library of Congress"; LC="Princeton, c. 1903. Library of Congress"
TAGS.update(rc_i_palo=WG,rc_i_court=WG,rc_i_mug91="Princeton police, 1991",rc_i_yard=WG,rc_i_race91="Princeton track, 1991",rc_i_mug98="Police photo",rc_i_mug06="Colorado police photo",rc_i_paw="Arraignment, 1991. Princeton Alumni Weekly",rc_i_shack="Aspen Police",rc_i_dig="Aspen Police",
 rc_i_guide="Princeton team guide",rc_i_stg="St. George Police, 1988",rc_i_harv=HI,rc_i_alex=HI,rc_i_robert=HI,rc_i_aspski=HI,rc_i_aspski2=HI,rc_i_aspmt=HI,rc_i_aspsnow=HI,rc_i_courth=HI,rc_i_nassau=LC,rc_i_wither=LC,rc_i_blair=LC,rc_i_arch=LC)
for k in "tapebtn tapemic tapereel desert1 desert2 desert3 ski1 ski2 lockers mineral crystals diamonds feet cuffs cuffs2 cells jogger beachrun snowwalk snowtrail books reader".split(): TAGS["px_"+k]="Stock footage: Pexels"
DM=cr(.88,.02,.0); TR=cr(.88,.06,.0); GUIDE=cr(.62,.36,.12)
CROPS_={"dm":DM,"trailer":TR,"princeton":cr(.86,.02,.13),"aspen":cr(.92,.04,.02),"utah":"","harvard":cr(.94,.03,.03)}
LAND=set(); VERTCROP=set(); SPLIT_AT={}
BANNED_={"princeton":[(0,7),(30,37),(130,138),(249,256),(300,306),(367,373),(468,474),(636,642)],"aspen":[(0,11),(15,22),(277,285)],"trailer":[(0,1),(89,95),(112.2,123)],"dm":[(0,1),(88.8,95)]}
TP="Princeton police tape, 1991"
PRE_SB=("dm",26.10,30.22,TP,dict(fin=.05,fout=.25,subs=1,vsrc="px_tapemic",vss=4.5))
def L(part,src,a,b,tag,**o): o.setdefault("raw",1); o.setdefault("subs",1); return (("^",part),src,a,b,tag,o)
# copyright pass (31 Dec 2026): only the police tape's own voices are left, each under 5 s, never over the film's pictures
SB_LIST=[
 L("02a","dm",40.35,44.30,TP,vsrc="px_tapebtn",vss=5),
 L("04a","dm",46.60,51.50,TP,vsrc="px_tapereel",vss=9),
 L("06a","dm",53.05,57.00,TP,vsrc="px_tapemic",vss=6.5),
 L("11a","hg_g",0.0,6.95,TP,vsrc="px_tapebtn",vss=7),
]
H=dict(hold=1)
def sl(v): return dict(hold=1,slow=v)
B={
 "01a":[("START","px_tapereel",1,H),("right before dis","rc_i_court",0,{}),("one of da hardest","rc_i_arch",0,{}),("he ran track","rc_i_race91",0,{}),("den three plainclothes","rc_p_geo",0,{})],
 "01b":[("START","rc_o_tape",0,{})],
 "02a":[("START","rc_i_mug91",0,{}),("everybody on dat","px_feet",0,H),("james grew up","rc_p_wash",0,{}),("a dude he","rc_o_trunk",0,{})],
 "02b":[("START","rc_p_wyo",0,{}),("den he went","px_cuffs2",.5,H)],
 "02c":[("START","px_lockers",0,dict(hold=1,mid=1)),("say he sixteen","rc_i_palo",0,{}),("and his name","px_lockers",24,H)],
 "03a":[("START","rc_p_beard",0,{}),("and da school hadnt","rc_o_jersey",0,{}),("long as he","rc_p_inside",0,{})],
 "03b":[("START","rc_o_oaks",0,{}),("well now da","rc_o_phone",0,{}),("one reporter went","px_books",3,H)],
 "03c":[("START","rc_p_baby",0,{}),("dat part aint","rc_o_phone",5,{})],
 "03d":[("START","rc_i_aspmt",0,{}),("callin hisself","rc_p_doc",0,{}),("dat lasted til","px_ski2",2,H)],
 "04a":[("START","px_desert1",0,H),("he was a cowboy","rc_o_camp",0,{}),("and his horse","rc_p_good",0,{})],
 "04b":[("START","rc_i_blair",0,{}),("dey made him","rc_o_sat",0,{}),("and he got","rc_p_sat",.4,{}),("dey asked da","rc_p_clip",0,{}),("it was just","px_feet",5,H)],
 "04c":[("START","rc_p_best",0,{})],
 "04d":[("START","rc_o_shed",0,{}),("one of his","rc_p_five",0,{}),("dey was stolen","rc_o_shed",5,{})],
 "04e":[("START","rc_o_evid",0,{}),("dey find da","rc_p_rolex",0,{}),("da name alexi","rc_o_evid",6,{}),("and aint nobody","rc_p_never",0,{}),("he got arrested","rc_i_stg",0,{}),("princeton said yes","rc_i_nassau",0,{}),("in may he","px_cells",0,H)],
 "05a":[("START","rc_o_letter",0,{}),("he said his","rc_p_leuk",0,{}),("and princeton said","rc_i_wither",0,{}),("he got paroled","rc_i_alex",0,{})],
 "06a":[("START","rc_i_guide",0,{}),("1451 into 5000","px_beachrun",0,H),("and say he should","px_jogger",0,sl(.7)),("he was past","rc_i_mug91",4,{})],
 "06b":[("START","rc_o_dorm",0,{}),("he took a","px_reader",1,H),("he got in","rc_i_robert",0,{}),("one day he","rc_p_wife",0,{})],
 "06c":[("START","px_feet",2,H),("da mascots da","px_lockers",10,H),("he told em","rc_i_arch",4,{}),("dey thought he","rc_i_race91",3,{})],
 "07a":[("START","rc_p_yale",0,{}),("six years before","px_lockers",18,H)],
 "07b":[("START","rc_p_bowl",0,{}),("she walked right","rc_i_mug91",1.5,{}),("she wanted to","rc_i_paw",0,{}),("she went and","rc_p_called",0,{}),("da reporter called","rc_o_phone",2,{}),("ten days later","rc_p_geo",2.5,{})],
 "08a":[("START","rc_p_head",0,{}),("a poor kid","rc_i_nassau",3,{}),("and i get","rc_i_palo",3,{}),("if hed have","px_beachrun",4,H)],
 "08b":[("START","rc_p_nine",0,{}),("den he got","rc_i_harv",0,{}),("in da room","px_mineral",0,H),("den gems went","px_diamonds",7,H),("and da police","rc_p_gems",0,{})],
 "08c":[("START","rc_i_blair",4,{}),("he wasnt enrolled","rc_p_mac",0,{}),("dey banned him","rc_i_wither",4,{})],
 "09a":[("START","rc_i_aspsnow",0,{}),("he doin repair","px_ski1",0,H),("when dey searched","rc_o_stash",0,{}),("dey counted about","rc_p_seven",0,{}),("he took off","rc_i_mug06",0,{})],
 "09b":[("START","rc_i_aspski",0,{}),("an officer hike","px_snowtrail",4,H),("dis it right","rc_i_shack",0,{}),("insulation a bed","rc_p_cops",0,{})],
 "09c":[("START","rc_p_minute",0,{}),("den he went","rc_i_shack",3,{}),("old and gone","px_snowwalk",2,H),("next mornin dey","rc_o_cabin",0,{}),("and he had","rc_p_swept",0,{})],
 "09d":[("START","rc_i_dig",0,{}),("dey put his","rc_i_mug98",0,{}),("and dat same","rc_o_library",0,{}),("officer ask is","rc_p_bee",0,{})],
 "10a":[("START","rc_p_thief",0,{}),("he gave him","rc_i_courth",0,{}),("and after all","rc_p_famed",0,{}),("and it look","rc_o_suv",0,{}),("dats da last","rc_p_plug",0,{})],
 "10b":[("START","rc_o_tape",2,{}),("and dis da","px_tapereel",16,H)],
 "11a":[("START","rc_o_jersey",4,{}),("den i made","rc_i_mug91",3,{}),("a state title","rc_p_wash",.6,{}),("two years of","rc_p_wyo",.6,{}),("a brain dat","rc_o_sat",3,{}),("aint none of","rc_i_guide",4,{})],
 "11b":[("START","rc_i_palo",5,{}),("he kept throwin","rc_i_race91",5,{}),("and he kept","rc_i_yard",0,{})],
}
F_=lambda h,s="":("fact",h,s)
OVS=[
 ("say he sixteen","02c",.2,2.7,F_("Palo Alto, California","1985")),
 ("START","03d",.3,3.4,F_("Colorado, 1986")),
 ("START","04d",.4,3.4,F_("St. George, Utah","Early 1988")),
 ("START","05a",.4,3.2,F_("Utah State Prison","1988")),
 ("he got in","06b",.3,3.4,F_("Princeton, 1989 to 1991")),
 ("den he got","08b",.3,3.2,F_("Harvard","Cambridge, Massachusetts")),
 ("START","08c",.4,3.2,F_("Princeton again","1996")),
 ("START","09b",.4,3.2,F_("Aspen Mountain","Colorado, 2016")),
 ("and it look","10a",.3,3.2,F_("Aspen, January 2021")),
]
SFX_=[("START","01b",.1,("sfx","tape",.4)),("den he went","02b",.0,("sfx","paper_b",.3)),("START","05a",-.3,("sfx","boom_b",.42)),("START","09c",.05,("sfx","knock",.5)),("START","10b",.1,("sfx","tape",.42)),("dey was stolen","04d",0,("sfx","boom",.3))]
AMB_=[("04a","04b","amb_night",.2),("03b","03c","amb_wind",.18),("09b","10a","amb_wind",.2)]
MUSIC=[("M1","01a","02c",.32),("M2","02c","04a",.22),("M3","04a","05a",.36),("M4","05a","07a",.28),("M2","07a","08a",.23),("M1","08a","09a",.32),("M4","09a","10b",.28),("M5","10b",None,.4)]
def edl(a,S,O,number,title,name,quote,date,chapter,PART):
    at=lambda ph,p:PART[p] if ph=="START" else a(ph,PART[p]-.3,win=40)
    for p,beats in B.items():
        for ph,src,ss,o in beats: S(max(0.,at(ph,p)-.08),src,ss,**dict(o))
    S(PART['11b']+7.1,'px_snowwalk',5,hold=1)   # last picture under the closing music
    for ph,p,dl,dur,spec in OVS: O(max(0,at(ph,p)+dl),dur,spec)
    for ph,p,dl,spec in SFX_: O(max(0,at(ph,p)+dl),2.0,spec)
    for p0,p1,nm,g in AMB_: O(PART[p0],PART[p1]-PART[p0],("amb",nm,g))
