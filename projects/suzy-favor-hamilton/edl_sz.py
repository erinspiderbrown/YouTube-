"""EDL: Suzy Favor Hamilton. No Olympic/NCAA/NBC race footage: the 2000 fall is a labelled animation. Her daughter's face is kept off screen."""
A2, W3, HOF, SI, CG, BB, IT, UW, TR, FR, NK, C26, SG = "abc2020", "wisc3000", "hof", "sinow", "cgtn", "babbitt", "itc2012", "uwrefl", "tribune", "french", "nike_60", "cancer26", "abc2020"
RACE, DOWN, ENDM = "anim_race_s", "anim_down_s", "end_mix"
TAGS = {A2: "ABC News 20/20, 2015", W3: "WISC-TV, 2015", HOF: "Collegiate Athlete Hall of Fame, 2022", SI: "SI Now, 2015", CG: "CGTN Full Frame, 2016", BB: "Bob Babbitt, Tri Club San Diego, 2015",
 IT: "Track club interview, January 2012", UW: "Wisconsin Reflections, UW-Madison", TR: "Chicago Tribune", FR: "French TV interview", NK: "Nike commercial, 2000", C26: "Runner's World, November 2026", ENDM: "WISC-TV, 2015", RACE: "", DOWN: ""}
CROPS_ = {A2: "crop=570:321:10:0", SI: "crop=1120:630:70:0", CG: "crop=1700:956:110:0", UW: "crop=400:225:0:36", IT: "crop=480:270:150:30", C26: "crop=560:220:704:500,pad=560:315:0:47:black", BB: "crop=640:360:0:0"}
LAND = set(); VERTCROP = set(); SPLIT_AT = {}
BANNED_ = {A2: [(0.0, 9.0), (13.9, 15.0), (39.0, 45.0), (54.0, 60.0), (271.0, 275.5), (279.0, 291.0), (323.0, 327.5), (600.0, 602.0), (784.0, 830.0), (951.0, 960.5), (964.0, 968.5), (1150.0, 1156.5), (1322.0, 1324.0), (1348.0, 1351.0), (1398.0, 1404.5), (1446.0, 1450.0), (1565.0, 1568.0), (1616.0, 1650.0), (1882.0, 1883.9), (1886.9, 1890.9)],
 HOF: [(10.5, 23.0), (31.0, 42.0), (47.0, 59.5)], CG: [(216.4, 246.0)], FR: [(70.0, 84.0)], SI: [(292.0, 300.5), (311.0, 318.0)], W3: [(68.0, 72.5), (118.2, 121.2), (296.0, 307.0)], NK: [(13.5, 16.0), (19.0, 21.0), (54.5, 61.0)]}
FIX = [("Susie", "Suzy"), ("Susie's", "Suzy's"), ("Faver", "Favor"), ("anti-depressant", "antidepressant"), ("all the way", "all the way")]
SF = "Suzy Favor Hamilton"
def L(ph, part, src, a, b, nm=None, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", FIX); o.setdefault("raw", 1)
    if nm: o["name"] = (SF if nm[0] != "~" else nm[1:].split("|")[0], nm if nm[0] != "~" else nm.split("|")[1], "")
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
PRE_SB = (SI, 15.8, 29.45, TAGS[SI], dict(subs=1, subfix=FIX, name=(SF, "Three-time Olympian", "")))
SB_LIST = [
 L("^", "1b", IT, 643.3, 666.35, "January 2012"),
 L("so here goes", "2b", BB, 139.6, 157.8, "On her brother Dan"),
 L("^", "2b", UW, 103.4, 129.4, "On that fifth-grade race"),
 L("^", "2c", BB, 320.6, 343.35, "On why she had to win"),
 L("^", "2d", BB, 547.8, 574.3, "On her classes at Wisconsin"),
 L("^", "3e", CG, 196.0, 215.3, "On the last 200 meters"),
 L("^", "3f", UW, 1228.85, 1244.2, "Wisconsin Reflections"),
 L("^", "4a", UW, 192.3, 195.5),
 L("^", "4b", CG, 313.45, 321.45),
 L("^", "4d", SI, 29.6, 34.2),
 L("^", "4e", A2, 1426.75, 1435.75),
 L("^", "4f", CG, 590.0, 606.95, "On her husband, Mark"),
 L("^", "4g", CG, 673.4, 678.6),
 L("^", "4i", BB, 1003.9, 1017.45, "On the commissioner's reply"),
 L("^", "5b", SI, 138.5, 155.33, "On the reporter who found her"),
 L("^", "5c", HOF, 57.0, 63.55, vsrc=HOF, vss=60.6),
 L("^", "5d", HOF, 169.9, 196.6),
 L("^", "5f", W3, 280.2, 306.25, vsrc=ENDM, vss=.3),
]
BW = dict(bw=1); SL = dict(slow=.6); BWS = dict(bw=1, slow=.6)
B = {
 "1a": [("START", IT, 24.0, {}), ("talking to a", IT, 52.0, dict(crop="crop=640:360:60:20")), ("dude asked", IT, 634.0, {}), ("she bring up", A2, 9.6, SL)],
 "1b": [("START", IT, 667.0, {}), ("she had a whole", A2, 45.2, dict(slow=.7)), ("and you know that", TR, 33.0, {}), ("and them clients", A2, 1371.0, {}), ("her parents", A2, 254.6, SL), ("her sponsors", TR, 95.0, {}), ("her husband", A2, 1028.0, SL)],
 "1c": [("START", W3, 101.5, {}), ("she going through", SI, 119.8, SL), ("but people only", A2, 1884.1, dict(slow=.6)), ("and the headline", A2, 1873.0, dict(slow=.45)), ("tell it by", A2, 357.6, SL)],
 "2a": [("START", "obj_favor", 0, {}), ("little girl from", A2, 215.6, SL), ("running through the woods", A2, 174.2, SL), ("they put all", A2, 191.6, SL), ("and beat", A2, 195.0, SL)],
 "2b": [("START", A2, 344.0, SL), ("her brother dan", A2, 1954.5, SL), ("the best thing", A2, 335.5, SL), ("so here goes", A2, 339.6, SL), ("trying to fix it", A2, 215.8, BWS)],
 "2c": [("START", A2, 223.6, SL), ("200 colleges", A2, 310.6, SL), ("9 ncaa", HOF, 43.4, dict(slow=.7)), ("she ran 56", A2, 362.0, dict(slow=.5)), ("and the big", HOF, 2.6, dict(slow=.7))],
 "2d": [("START", A2, 370.8, SL), ("and aint nobody", A2, 332.0, SL), ("she had an eating", A2, 382.6, dict(slow=.7)), ("and she hit it", A2, 387.0, SL)],
 "3a": [("START", A2, 294.2, dict(slow=.6)), ("so now she got", "obj_hamilton", 0, {}), ("reebok", A2, 50.6, SL), ("magazine covers", HOF, 43.4, SL)],
 "3a2": [("START", NK, 4.0, {}), ("running from", NK, 37.0, {}), ("and people got", NK, 45.0, {})],
 "3b": [("START", A2, 426.4, SL), ("92", FR, 165.6, SL), ("96", SI, 180.6, SL), ("now its 2000", SI, 107.6, SL), ("and she just ran", SI, 240.6, SL)],
 "3c": [("START", A2, 1954.2, BWS), ("susie went to the funeral", A2, 349.0, BWS), ("got on", A2, 1431.0, SL), ("aint", A2, 407.0, SL), ("back in her name", TR, 9.0, {}), ("and she told herself", SI, 249.6 - 3, SL)],
 "3d": [("START", RACE, 0, {}), ("and then her legs", RACE, 5.0, {}), ("and she went down", DOWN, 0, {})],
 "3e": [("START", DOWN, 6.0, {}), ("and for years", SI, 65.8, SL), ("now watch this", UW, 1156.0, {}), ("telling", UW, 996.0, {})],
 "3f": [("START", UW, 956.0, {}), ("and it went right", UW, 1162.0, SL)],
 "4a": [("START", A2, 939.0, SL), ("she got real low", A2, 915.6, SL), ("so she go see", A2, 1946.5, SL), ("told her it was", A2, 2017.4, SL), ("wrote her a", A2, 995.8, SL), ("family", A2, 1989.6, SL), ("asked about dan", A2, 1955.0, BWS)],
 "4b": [("START", A2, 1961.0, {}), ("and her own", A2, 2017.0, SL), ("it can shoot", A2, 2003.0, {}), ("now i aint", A2, 1199.0, SL), ("but thats what", A2, 1187.8, SL)],
 "4c": [("START", A2, 1690.0, {}), ("20 year anniversary", A2, 991.4, SL), ("they jumped", A2, 1059.0, SL), ("she said that trip", A2, 1031.0, {}), ("she went back home", A2, 1184.2, {}), ("back to selling", A2, 930.6, SL), ("and all she could", A2, 1143.6, dict(slow=.7)), ("she had a new name", "obj_kelly", 0, {})],
 "4d": [("START", A2, 1217.0 - 2, SL), ("they had a website", A2, 1761.1, dict(slow=.35)), ("she had to be", A2, 2059.0, SL), ("she got all the way", A2, 1759.9, dict(slow=.3)), ("thats the same", A2, 192.0, BWS), ("she aint never", HOF, 60.0, SL)],
 "4e": [("START", A2, 1087.0, SL), ("he said he told", A2, 1380.6, {}), ("he kept hoping", A2, 1096.2, SL)],
 "4f": [("START", A2, 1702.6, {}), ("on stage", A2, 1717.0, {}), ("waiting on the elevator", A2, 1769.6, {}), ("he was a", A2, 1784.0, {})],
 "4g": [("START", A2, 1873.1, dict(slow=.55)), ("and it went everywhere", A2, 1875.0, dict(slow=.8)), ("disney", TR, 95.0, {}), ("mark got 600", A2, 1926.0, SL), ("some of them", A2, 2136.0, SL), ("because of all that", A2, 1947.0, SL), ("somebody finally", A2, 1188.0, SL)],
 "4h": [("START", HOF, 3.6, SL), ("mark wrote", A2, 1927.6, SL), ("he told him", A2, 1941.0, SL)],
 "4i": [("START", A2, 358.0, dict(slow=.4, bw=1)), ("and i get why", A2, 187.4, SL), ("but i done seen", A2, 165.0, SL), ("she was sick", A2, 2114.0, SL)],
 "5a": [("START", W3, 27.0, {}), ("she moved out", W3, 73.0, SL), ("she wrote the book", CG, 38.0, {}), ("she admitted", SI, 66.6, BWS), ("and that reporter", A2, 1784.6, SL)],
 "5b": [("START", A2, 1696.0, dict(slow=.5)), ("and the next year", A2, 1200.0, SL), ("somebody called", HOF, 63.6, SL)],
 "5c": [("START", HOF, 71.4, {}), ("one of them took", A2, 361.0, dict(slow=.4, bw=1)), ("and another one", HOF, 100.0, {})],
 "5d": [("START", C26, 182.0, {}), ("she already", SI, 174.6, SL), ("doctors expect", FR, 224.0, SL), ("and she told people", FR, 100.0 - 4, SL), ("keep asking", FR, 296.0, SL)],
 "5e": [("START", A2, 216.0, SL), ("something was off", A2, 330.0, SL), ("because she was", A2, 366.6, SL)],
 "5f": [("START", A2, 1215.4, SL), ("i think shes", W3, 113.0, SL), ("and she fought", A2, 164.6, SL), ("with everybody", A2, 184.0, SL), ("we pulling", "obj_suzy", 1.0, {})],
}
OPEN = [(("3d", 10.4), ("3e", 0.4))]
OVS = [
 ("she ran 56", "2c", .1, 4.4, ("fact", "54 of 56", "College finals she won at Wisconsin")),
 ("9 ncaa", "2c", .1, 4.0, ("fact", "9 NCAA titles", "University of Wisconsin, 1987 to 1990")),
 ("back in 1", "0", 0, 0, None),
 ("and she just ran", "3b", .2, 4.2, ("fact", "3:57.40", "Her best 1,500 meters, 2000")),
 ("92", "3b", .1, 2.9, ("fact", "Barcelona 1992", "Out in the first round")),
 ("96", "3b", .1, 2.9, ("fact", "Atlanta 1996", "800 meters, missed the final")),
 ("START", "3c", .4, 7.5, ("help988",)),
 ("START", "3d", .1, 14.2, ("note", "Animation")),
 ("START", "3d", .4, 4.6, ("fact", "Sydney 2000", "Olympic final, women's 1,500 meters")),
 ("START", "3e", .0, 2.35, ("fact", "4:23.05", "Twelfth and last")),
 ("START", "4c", .4, 3.4, ("fact", "Las Vegas, 2011", "")),
 ("she got all the way", "4d", .1, 2.2, ("fact", "No. 2", "On the Las Vegas ranking")),
 ("START", "4f", .3, 3.6, ("fact", "December 2012", "Las Vegas marathon weekend")),
 ("some of them", "4g", .0, 6.0, ("help988",)),
 ("START", "4i", .3, 3.4, ("fact", "July 2, 2013", "Big Ten takes her name off the award")),
 ("START", "5a", .3, 3.6, ("fact", "Fast Girl, 2015", "Her book")),
 ("somebody called", "5b", .1, 2.6, ("fact", "2022", "Ten years later")),
 ("START", "5d", .3, 4.0, ("fact", "November 10, 2026", "Suzy shares her diagnosis")),
 ("we pulling", "5f", 1.6, 9.0, ("last", "Suzy Favor Hamilton", "If something in your body feels off, keep asking.")),
]
OVS = [o for o in OVS if o[4]]
SFX_ = [("and she went down", "3d", .3, ("sfx", "fall", .34)), ("she had a new name", "4c", -.1, ("sfx", "neon", .22))]
AMB_ = [("2a", "2b", "amb_forest", .10), ("3a2", "3b", "amb_forest_b", .10), ("3d", "3e", "amb_stadium", .20), ("4c", "4e", "amb_city", .09), ("4f", "4g", "amb_city_b", .09), ("5a", "5b", "amb_beach", .10), ("5e", "END", "amb_beach_b", .12)]
def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in B.items():
        for ph, src, ss, o in beats: S(max(0., PART[p] if ph == "START" else a(ph, PART[p] - .3, win=30) - .08), src, ss, **dict(o))
    for ph, p, dl, dur, spec in OVS: O((PART[p] if ph == "START" else a(ph, PART[p] - .3, win=30)) + dl, dur, spec)
    for ph, p, dl, spec in SFX_: O(a(ph, PART[p] - .3, win=30) + dl, 2.0, spec)
    for p0, p1, nm, g in AMB_: O(PART[p0] - .3, (PART[p1] if p1 != "END" else max(PART.values()) + 30) - PART[p0], ("amb", nm, g))
