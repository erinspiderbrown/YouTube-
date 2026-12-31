"""EDL: Clarence Munyai tribute. Facts from research.md; no cause or place of death, no banned footage (no Olympic/DL/NBC/World Champs races)."""
BT, GR, TB, INT, SB16, S18, U18, U20, S22, H22, T04, T22, N3, RIO, SIAS, DOH, EGF, EGH, EGN, EGS, KN, NEWS, ANIM, E1, E2, BH = (
 "1969_backtrack", "1969_grigora", "1969_tamba", "jt_int", "jt_felt", "senior2016", "u18_2016", "afu20_2017", "afr2022semi", "afr2022heat", "1004", "1022", "newton300", "roadrio",
 "sias", "doha_g", "eg_final", "eg_heat", "eg_news", "eg_stopwatch", "kerley_notice", "sabc_death", "sprint_anim", "ph_erin1", "ph_erin2", "bh_1969")
JD = "jt_dream"
TAGS = {BT: "Backtrack", GR: "SABC broadcast via Grigora", BH: "SABC broadcast via Grigora", TB: "Fan video, Pretoria, March 2018", INT: "Trackside interview, Pretoria, March 2018",
 SB16: "SABC Sport, April 2016", JD: "SABC Sport, April 2016", S18: "SA Championships 2016, via Grigora", U18: "SA Championships 2016, via Grigora", U20: "African U20 Championships 2017, via Grigora",
 S22: "African Championships, Mauritius 2022", H22: "African Championships, Mauritius 2022", T04: "Backtrack, 2022", T22: "Backtrack", N3: "Newton Classic Shoot-Out, Backtrack", RIO: "Road to Rio interview, 2016",
 SIAS: "The Sias du Plessis Show, March 2026", DOH: "Doha, 2019, trackside interview", EGF: "Enhanced Games, May 2026", EGH: "Enhanced Games, May 2026", EGN: "7NEWS Australia, 2026", EGS: "Enhanced Games, 2026", KN: "Enhanced Games, 2026",
 NEWS: "SABC News, December 25, 2026", E1: "Enhanced Games week, May 2026", E2: "Enhanced Games week, May 2026", ANIM: ""}
CROPS_ = {U20: "crop=816:459:232:200", GR: "crop=1000:562:140:100", SIAS: "crop=1110:548:20:0,pad=1110:624:0:76", S18: "crop=1080:607:20:60", U18: "crop=1080:607:20:60", H22: "crop=1700:956:60:124", S22: "crop=1700:956:60:124",
 NEWS: "crop=1500:844:40:90", EGN: "crop=1560:878:0:0", RIO: "crop=1240:697:20:0"}
LAND = set(); VERTCROP = set(); SPLIT_AT = {}
BANNED_ = {EGN: [(81.0, 88.5)], RIO: [(6.5, 13.5), (61.5, 73.0)], NEWS: [(37.0, 60.0)], GR: [(0.0, 6.0)], S18: [(0.0, 6.0), (38.0, 47.0)], U18: [(0.0, 5.0), (38.0, 44.0)], U20: [(0.0, 3.0), (60.0, 71.0)], T04: [(58.0, 66.0)], T22: [(0.0, 2.0), (17.5, 26.0)],
           EGS: [(0.0, 38.1), (42.5, 48.0)], EGF: [(47.0, 54.0)], N3: [(0.0, 26.0), (130.0, 172.0), (172.0, 212.0)], BT: [(0.0, 5.0), (73.0, 80.0)], TB: [(46.0, 50.0)]}
FIX = [("freaking", "streaking"), ("Lord Law and Engel", "..."), ("I was really good kids", "I was rooming with Akani"), ("20.04-", "20.04"), ("I think of it better", "I think are better"), ("I love the clock", "I looked at the clock"), ("looked the clock", "looked at the clock"), ("it mall", "it my all"), ("what a coach", "what did coach"), ("19 6 at each 20", "19.6 at age 20"), ("1 000", "$1,000"), ("20 0 4", "20.04"), ("a stay", "it stays"), ("I stay", "I say"), ("19 6", "19.6"), ("goin", "going"), ("cuz", "'cause"), ("Munnay", "Munyai"), ("Munier", "Munyai"), ("Monyai", "Munyai"), ("Connor", "Conor"), ("league meets", "league meets"), ("tux.", "Tuks."), ("Asian", "area"), ("19 1970", "19.70"), ("breaked", "break")]
NM = lambda n, r="", w="": dict(name=(n, r, w))
CM = "Clarence Munyai"
def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", FIX); return ((ph, part), src, a, b, TAGS.get(src, ""), o)
# cold open: the call of the race, the clock, the record
PRE_SB = (GR, 59.95, 80.75, TAGS[GR], dict(subs=1, subfix=FIX))
SB_LIST = [
 L("^", "2b", SIAS, 507.65, 526.45, raw=1, **NM(CM, "On his first track meet, straight from rugby", "The Sias du Plessis Show")),
 L("^", "3a", RIO, 31.18, 46.3, **NM(CM, "18 years old, 2016", "Road to Rio")),
 L("^", "3c", SB16, 1.55, 11.3, raw=1, **NM(CM, "On being left at home in 2015", "SABC Sport, 2016")),
 L("^", "3d", JD, 2.2, 8.02, raw=1),
 L("^", "3e", SIAS, 1063.5, 1078.8, raw=1),
 L("^", "4c", SIAS, 1420.05, 1459.5, raw=1, vsrc=BT, vss=5.05, slow=.75, **NM(CM, "On the last 10 metres of the 19.69", "The Sias du Plessis Show, 2026")),
 L("^", "4d", INT, 2.5, 12.75, raw=1, **NM(CM, "Minutes after the record", "Pretoria, March 16, 2018")),
 L("^", "5a", SIAS, 1460.35, 1479.5, raw=1),
 L("^", "5c", DOH, 53.1, 64.6, raw=1, **NM(CM, "After his semi-final", "Doha, October 2019")),
 L("^", "6b", SIAS, 2027.9, 2056.4, raw=1, **NM(CM, "On what a race really pays", "The Sias du Plessis Show, March 2026")),
 L("^", "6d", SIAS, 3338.7, 3352.4, raw=1),
 L("^", "6e", SIAS, 3481.7, 3495.1, raw=1),
 L("come may", "6e", KN, 21.1, 28.38, raw=1, **NM("Fred Kerley", "", "Enhanced Games promo, 2026")),
 L("^", "7c", SIAS, 3257.6, 3288.3, raw=1),
]
BW = dict(bw=1); SL = dict(slow=.6); BWS = dict(bw=1, slow=.6)
VNK = dict(crop="crop=720:405:0:200"); MUN = dict(crop="crop=800:450:460:70"); 
B = {
 "1a": [("START", E1, .2, {}), ("he told me he", E2, .2, {}), ("then christmas eve", H22, 31.0, BWS)],
 "1a2": [("START", "st_title", 0, {}), ("when he ran", BH, 0.0, {}), ("and aint nobody", BT, 47.0, SL)],
 "1b": [("START", NEWS, 1.0, {}), ("they said they in", S18, 31.0, BWS), ("they aint say what", BT, 58.0, BWS), ("dis about who he was", SIAS, 3356.0, {})],
 "1c": [("START", TB, 3.0, {}), ("dey dont know he was", U20, 51.6, dict(crop="crop=740:416:200:20")), ("dey dont know he made", RIO, 17.0, {}), ("or dat by", SIAS, 2064.5, BW), ("so ima tell", SIAS, 3406.5, {})],
 "2a": [("START", "st_c2", 0, {}), ("he wasnt no track", SIAS, 441.5, {}), ("puttin up", SIAS, 595.5, {}), ("but his coach told", U18, 20.0, {}), ("go try", N3, 72.0, {})],
 "2b": [("START", SIAS, 662.0, {}), ("one of dem coaches", SIAS, 911.5 + .8, {}), ("so he switched", S18, 8.0, {}), ("and his teachers", RIO, 20.0, {})],
 "3a": [("START", "st_c3", 0, {}), ("and he go win", S18, 21.0, {}), ("he was hittin", S18, 31.0, SL), ("but da year before", RIO, 48.0, BWS)],
 "3b": [("START", U20, 27.0, {}), ("aint no other kid", U20, 40.0, BW), ("he said dey told", SIAS, 1215.0, BW)],
 "3c": [("START", S18, 32.0, {}), ("a schoolboy", RIO, 37.0, {}), ("and he told a", SB16, 5.2, {})],
 "3d": [("START", RIO, 31.5, {}), ("and da night before", RIO, 57.0, BWS)],
 "3e": [("START", U20, 28.0, {}), ("and dat wasnt enough", U20, 52.0, dict(crop="crop=740:416:200:20", bw=1, slow=.6)), ("most of dem dudes", RIO, 54.0, {})],
 "4a": [("START", U20, 29.0, {}), ("in da 300", N3, 84.0, {}), ("and people back home", U20, 52.0, dict(crop="crop=740:416:200:20", slow=.6))],
 "4b": [("START", "st_c4", 0, {}), ("its nationals", GR, 7.0, {}), ("he already told his", GR, 22.0, {}), ("but dat mornin", SIAS, 1382.8, BW), ("then it start", GR, 36.0, {})],
 "4c": [("START", GR, 76.0, {}), ("his best before", BT, 47.5, SL), ("da national record", ANIM, 0.2, VNK), ("he was one", ANIM, 3.2, {}), ("fastest man ever", ANIM, 7.6, MUN), ("and he just fell", BT, 51.0, SL)],
 "4d": [("START", TB, 42.3, {})],
 "5a": [("START", "st_c5", 0, {}), ("once you run", BT, 34.0, {}), ("clarence said it", TB, 21.0, {}), ("and his body", BT, 61.0, BWS)],
 "5b": [("START", N3, 117.0, BWS), ("he said dey messed", N3, 110.0, BW), ("in 2019 he", DOH, 20.0, {})],
 "5c": [("START", T22, 3.0, {}), ("two years later", T04, 6.0, {}), ("then dey took it", "st_screen", 1, {}), ("clarence aint do", H22, 32.0, BWS), ("he said it was somethin", SIAS, 1506.0, BW)],
 "5d": [("START", S22, 1.0, {}), ("he ran", T04, 3.0, {}), ("and got bronze", H22, 28.0, {}), ("most people would", H22, 33.0, SL)],
 "6a": [("START", "st_c6", 0, {}), ("he lost his puma", H22, 31.5, BW), ("and he told a", SIAS, 2095.0, BW), ("he got on a podcast", SIAS, 2168.0, {})],
 "6b": [("START", EGS, 38.2, dict(slow=.75)), ("dats da one where", EGN, 65.0, {}), ("aint nothin a track", EGN, 18.0, {}), ("but he said", EGS, 39.0, {}), ("dey ran tests", EGN, 47.0, {}), ("he said dats what", SIAS, 3298.5, {})],
 "6c": [("START", EGF, 1.0, {}), ("but clarence wasnt", EGS, 38.3, dict(slow=.75)), ("right next to", EGH, 0.5, {}), ("and he was proud", SIAS, 3324.5, {})],
 "6d": [("START", EGN, 22.0, {}), ("he grew up watchin", EGN, 29.0, {})],
 "6e": [("START", KN, 13.5, {}), ("come may", EGH, 1.5, {}), ("kerley won", EGF, 11.0, {}), ("it aint go", EGH, 13.0, BWS), ("but he got to run", EGF, 5.0, SL)],
 "6f": [("START", E2, 1.0, {}), ("we partied", E1, 1.0, {}), ("and da money", EGN, 24.0, {}), ("money he could use", SIAS, 3360.0, {}), ("so when people", E1, 6.0, {})],
 "7a": [("START", "st_c7", 0, {}), ("da people over track", NEWS, 12.0, {}), ("and da man who", S18, 29.5, SL)],
 "7b": [("START", H22, 30.5, SL), ("a rugby player", U20, 51.6, dict(crop="crop=740:416:200:20")), ("a kid dey left", RIO, 44.0, {}), ("20 years old", BT, 46.5, SL), ("and a daddy", SIAS, 3366.0, {})],
 "7c": [("START", BH, 0.2, {}), ("almost nine", BT, 56.0, BWS), ("im glad i got", E1, 2.0, {}), ("rest easy", "st_end", 4.6, {})],
}
OPEN = [(("4b", 19.0), ("4c", 23.2)), (("7c", 6.0), ("END", 0))]
OVS = [
 ("when he ran", "1a2", -0.15, 2.9, ("knock", "19.69")),
 ("puttin up", "2a", .1, 3.4, ("big", "5, 6, 7", "Tries a game", "")),
 ("and he go win", "3a", .3, 4.0, ("big", "18", "National 200m champion", "South African Championships, Stellenbosch 2016")),
 ("START", "3b", .3, 4.6, ("wall", ["SIX TIMES", "HE HAD THE TIME", "LEFT AT HOME"], 2)),
 ("he see bolt", "3d", .0, 3.6, ("wall", ["BOLT", "PHELPS"], -1)),
 ("START", "3e", .3, 4.6, ("big", "20.66", "Lane 8, 3rd in his heat", "Rio, August 2016. Footage: African U20 final, 2017")),
 ("START", "4a", 1.0, 4.2, ("big", "20.10", "African junior record, 200 metres", "Pretoria, 2017")),
 ("in da 300", "4a", .0, 4.4, ("big", "31.61", "World junior best, 300 metres", "Ostrava, June 2017. Footage: Newton Classic")),
 ("he already told his", "4b", .2, 3.6, ("iname", "Clarence Munyai", "Lane 6, semi-final", "SA Championships, Tuks Stadium, Pretoria")),
 ("he took four tenths", "4c", .1, 2.6, ("big", "-0.41", "In one race", "20.10 to 19.69")),
 ("da national record", "4c", .2, 4.8, ("runner", "Wayde van Niekerk", "19.84", "South African record, 2017", "l")),
 ("he was one", "4c", .1, 3.45, ("pair", [[860, "Clarence Munyai", "19.69", 1], [1480, "Frankie Fredericks, African record", "19.68", 0]])),
 ("fastest man ever", "4c", .1, 1.75, ("big", "10th", "Fastest man ever, at 20", "")),
 ("da national record", "4c", 0, 10.55, ("note", "Animation")),
 ("once you run", "5a", .1, 3.8, ("wall", ["NOW DO IT", "EVERY WEEK"], -1)),
 ("START", "5c", 1.6, 4.4, ("wall", ["37.65", "AFRICAN RECORD"], 0)),
 ("won gold", "5c", .0, 2.0, ("wall", ["RELAY GOLD", "MAY 2021"], 0)),
 ("then dey took it", "5c", .1, 3.8, ("wall", ["TAKEN BACK", "MARCH 2022"], -1)),
 ("he ran", "5d", .2, 2.95, ("big", "10.04", "100 metres, personal best", "Pretoria, March 2022")),
 ("and got bronze", "5d", .1, 3.6, ("iname", "Bronze, 200 metres", "African Championships, June 2022", "")),
 ("he lost his puma", "6a", .1, 3.6, ("wall", ["2024", "NO SPONSOR"], 1)),
 ("START", "6b", .3, 3.8, ("big", "Jan. 2026", "Signs with the Enhanced Games", "")),
 ("but clarence wasnt", "6c", .1, 3.6, ("wall", ["NOT ENHANCED", "RAN CLEAN"], 1)),
 ("clarence ran his", "6e", .1, 3.7, ("big", "10.85", "Clarence, 100m heat", "Las Vegas, May 24, 2026")),
 ("kerley won", "6e", .1, 3.2, ("big", "9.97", "Fred Kerley, final", "")),
 ("rest easy", "7c", .9, 6.0, ("life", "Clarence Munyai", "February 20, 1998 - December 24, 2026")),
]
SFX_ = []
AMB_ = [("1a", "2a", "amb_stadium", .06), ("4a", "5a", "amb_stadium", .12), ("7a", "END", "amb_stadium_b", .10)]
def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in B.items():
        for ph, src, ss, o in beats: S(max(0., PART[p] if ph == "START" else a(ph, PART[p] - .3) - .08), src, ss, **dict(o))
    for ph, p, dl, dur, spec in OVS: O((PART[p] if ph == "START" else a(ph, PART[p] - .3)) + dl, dur, spec)
    for p0, p1, nm, g in AMB_: O(PART[p0] - .3, (PART[p1] if p1 != "END" else max(PART.values()) + 25) - PART[p0], ("amb", nm, g))
