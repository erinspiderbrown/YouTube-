"""EDL for "Tyrese Cooper: America's Fastest Teenager... Until the Feds Came" (Dec 2026). Identity "Photo Finish" (cooper_kinds.py).
Shape: cold open on Local 10 ("wrong place, wrong time") -> the prosecutor's "so fast" -> 01 The Next Bolt (2015-2017, fan race video,
his own interviews) -> 02 The Chase (2018 arrests, Local 10) -> Oregon / Hinds / last race -> 03 Mobile One (robbery, from the court
papers) -> 04 The Feds (detention hearing, judgment) -> 05 The Comeback? -> closes on 17-year-old Cooper: "Yeah, one day."
Footage rules: no NBC / Olympic / Diamond League (incl. Pre Classic) / RunnerSpace / FloTrack / MileSplit. Race video is fan-shot.
Coach Darius Lawshea (convicted 2026) is never shown or credited: his channel's uploads (4594_fresh, dq_celebrate, fresh_state200)
are banned, and so is local10_2018 84-107 s (him on camera + the team photo). The black-cap coach at 110.9-124.6 is a different man.
AI clips (ai_*) are illustrations with no people, tagged as AI-generated."""

O45, T45, T100, S100 = "4523_outler", "4523_thy", "thy_100", "2016_100"
F400, F200, E98, E200, J400 = "2015_400", "2015_200", "8th_2098", "2018_200", "2018_JO400"
N400, BH, T63 = "2019_400", "2019_bobhayes", "2063_2017"
L10, VLG, I16, I17 = "local10_2018", "news_arrest_a", "int_2016", "int_2017"
STO, GLS, BLD, DNA, HEL, PRI = "ai_store", "ai_glass", "ai_blood", "ai_dna", "ai_heli", "ai_prison"
AI = "Illustration · AI-generated"

TAGS = {O45: "Jaylen Outler · fan video · Houston 2016", T45: "Track Houston Youth · Houston 2016", T100: "Track Houston Youth · Houston 2016",
        S100: "fan video · 2016", F400: "Mysprintclub · AAU Junior Olympics 2015", F200: "fan video · 2015", E98: "fan video · summer 2015",
        E200: "fan video · 2018", J400: "fan video · AAU Junior Olympics 2018", N400: "tracblocstars · Louie Bing Classic · Feb 2019",
        BH: "fan video · 2019", T63: "fan video · 2017", L10: "WPLG Local 10 News · May 2018", VLG: "track vlog · May 2018",
        I16: "Interview · New Balance Nationals 2016", I17: "Interview · New Balance Nationals 2017",
        STO: AI, GLS: AI, BLD: AI, DNA: AI, HEL: AI, PRI: AI}
CROPS_ = {L10: "crop=iw*0.70:ih*0.70:iw*0.25:ih*0.02",   # Local 10 lower third + bug
          STO: "crop=iw*0.55:ih*0.55:iw*0.45:ih*0.42"}   # the AI store's garbled sign text stays out of frame
VERTCROP = set()
LAND = set()
ALL = [(0, 99999)]
BANNED_ = {L10: [(84, 107.5)], "4594_fresh": ALL, "dq_celebrate": ALL, "fresh_state200": ALL, "news_arrest_b": ALL}

PRE_SB = (L10, 5.82, 13.02, TAGS[L10], dict(subs=1))

TC = "Tyrese Cooper"
FIX = [("Tyreese", "Tyrese"), ("A grader", "8th grader"), ("Fred Curly", "Fred Kerley"), ("Miami, Northern", "Miami Norland"),
       ("21 .09", "21.09"), ("the dash", "the"), ("said July", "set July")]
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts]); subtitles checked against medium.en (Dec 11, 2026)
    (("summer of 2015", "2a"), E98, 15.0, 28.45, TAGS[E98], dict(raw=1, subs=1)),
    (("then august 2016", "2d"), I16, 94.7, 96.62, TAGS[I16], dict(raw=1, subs=1, name=(TC, "age 15 · freshman", "New Balance Nationals · 2016"),
                                                           subfix=[("In one day", "And one day")])),
    (("his sophomore", "3a"), I16, 63.72, 71.06, TAGS[I16], dict(subs=1, subfix=[("Yeah, because the last time", "Yeah, yeah, 'cause my last year"),
                                                                                 ("as an A grader, I got third", "as an 8th grader and got 3rd"),
                                                                                 ("And I was like", "So I was like")])),
    (("he had idols", "3d"), I17, 128.86, 146.36, TAGS[I17], dict(subs=1, name=(TC, "age 17", "New Balance Nationals · 2017"),
        subfix=[("At the 200th start", "At the 200 start"), ("because it was like", "because it's like"),
                ("energy came in. Me at like the 100th.", "energy came in me at like the 100."), ("oh, it's not", "oh snap"),
                ("And I got them", "And I got him")])),
    (("thats how close", "3e"), I17, 194.58, 205.84, TAGS[I17], dict(subs=1)),
    (("now to be fair", "4d"), L10, 41.06, 50.78, TAGS[L10], dict(raw=1, subs=1, name=(TC, "age 18 · out on bail", "Local 10 News · May 2018"),
                                                             subfix=[("How you feeling", "How are you feeling"), ("Upset and I'm disappointed", "Upset. Disappointed")])),
    (("now to be fair", "4d"), VLG, 26.09, 38.05, TAGS[VLG], dict(subs=1)),
    (("he had oregon", "8c"), L10, 110.88, 122.06, TAGS[L10], dict(raw=1, subs=1, name=("His coach", "to Cooper, on Local 10", "May 2018"))),
    (("the fastest teenager in america outran", "9e"), VLG, 104.51, 112.67, TAGS[VLG], dict(subs=1, subfix=[("because either way", "Because either way")])),
    (("END", "9e"), I17, 206.85, 210.35, TAGS[I17], dict(raw=1, subs=1, bw=1)),
]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = sb[5].get("subfix", []) + FIX
PRE_SB[4]["subfix"] = FIX

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1); AMB = dict(amb=1)
BEATS = {
    "1a": [("START", O45, 30.0, SLB), ("told a judge", T45, 22.0, BWS), ("she said the cops", O45, 44.0, BWS)],
    "1b": [("the man she was", I17, 20.0, dict(slow=0.8)), ("five years before", O45, 38.0, {}), ("people was calling", T45, 50.0, SL)],
    "1c": [("went from the fastest", T100, 33.0, SL), ("to a federal prison", PRI, 0.0, dict(slow=0.7)), ("imma break down", L10, 1.0, BW),
           ("and whether he still", J400, 20.0, SLB)],
    "2a": [("tyreese came up", F400, 5.0, AMB), ("running for a little", F200, 2.0, {}), ("and he was fast before", F200, 12.0, SL),
           ("summer of 2015", E98, 18.0, SL), ("he run 20", E98, 18.5, dict(slow=0.5)), ("he 14 then", F400, 30.0, {})],
    "2b": [("he gets to high school", S100, 3.0, AMB), ("as a freshman", T100, 5.0, {}), ("and he beat a british", T100, 34.0, {}),
           ("by two thousandths", T100, 36.0, dict(slow=0.4))],
    "2c": [("most kids his age", T45, 4.0, AMB), ("tyreese was out there", BH, 2.0, {}), ("race after race", F400, 40.0, {})],
    "2d": [("then august 2016", T45, 0.0, AMB), ("16 years old", O45, 20.0, {}), ("wasnt no high schooler", O45, 44.0, SLB),
           ("he won the 100", T100, 36.0, {}), ("and the 400", T45, 56.0, {})],
    "3a": [("his sophomore", T63, 10.0, AMB), ("and keep going", T63, 40.0, {}), ("he became the first", E200, 38.0, SL)],
    "3b": [("in eugene oregon", T63, 38.0, SL), ("number one in the", E200, 44.0, {}), ("and that summer", J400, 8.0, {}),
           ("came home with", J400, 44.0, SL)],
    "3c": [("listen to how he", I17, 14.0, {}), ("this wasnt no kid", I17, 150.0, BW)],
    "3d": [("he had idols", I17, 186.0, {}), ("and he really believed", O45, 46.0, SLB)],
    "3e": [("thats how close", J400, 30.0, SL), ("17 years old", O45, 60.0, SLB)],
    "4a": [("then 2018 came", L10, 0.5, BW), ("miami gardens police", HEL, 0.0, dict(slow=0.45)), ("the driver hop out", HEL, 2.6, dict(slow=0.5))],
    "4b": [("a phone left on", L10, 72.0, {}), ("led him to", L10, 81.0, {}), ("may 10th", L10, 45.5, {}), ("grand theft of", L10, 63.0, BW)],
    "4c": [("and between that", L10, 117.0, BW), ("april 30th", L10, 128.0, {}), ("with five other", L10, 9.0, {})],
    "4d": [("now to be fair", L10, 3.0, {}), ("on paper he walked", S100, 10.0, SL)],
    "4e": [("but it cost him", N400, 44.0, BW), ("he got hurt", N400, 52.0, {}), ("and in 2019", N400, 60.0, SL), ("thats the same kid", O45, 46.0, BWS)],
    "5a": [("every big college", E200, 40.0, {}), ("texas ohio state", J400, 40.0, {}), ("and in february", T63, 20.0, {}),
           ("one of the best", O45, 64.0, SL)],
    "5b": [("never ran one race", J400, 58.0, BW), ("then he ended up", BH, 10.0, BW), ("march 2020", E200, 54.0, {}), ("he finished 4th", E200, 46.0, SL)],
    "5c": [("4th at junior", F400, 60.0, BWS), ("three years after", O45, 48.0, BWS), ("and far as anybody", T45, 58.0, dict(bw=1, slow=0.5, lb=1))],
    "6a": [("june 30th", STO, 0.0, dict(slow=0.5)), ("three young men", STO, 3.0, dict(slow=0.6))],
    "6b": [("according to the papers", GLS, 0.0, BWS), ("and the owner ran", STO, 4.0, BWS)],
    "6c": [("then he broke the glass", GLS, 0.0, SL), ("thats where it all", GLS, 3.2, SL), ("because he cut his", BLD, 0.0, dict(slow=0.6))],
    "6cc": [("his blood got on", BLD, 2.0, SL), ("the other two grabbed", STO, 1.0, BWS)],
    "6d": [("for a while nothing", STO, 0.0, dict(bw=1, slow=0.5)), ("then in august", DNA, 0.0, SL), ("police ran that blood", DNA, 3.0, SL)],
    "6e": [("now thats the part", STO, 2.0, SL), ("the prosecutor said he paid", GLS, 1.0, BWS), ("february 2021", STO, 0.5, dict(bw=1, slow=0.5)),
           ("holding his arms", GLS, 4.0, BWS)],
    "7a": [("not long after", L10, 117.0, BW), ("first he said", GLS, 5.0, BWS), ("the gun aint never", STO, 5.0, BWS), ("and the other two", STO, 2.0, BWS)],
    "7b": [("and this where the feds", DNA, 3.0, SL), ("march 2021", PRI, 0.0, BWS)],
    "7c": [("the judge asked", PRI, 2.0, BWS)],
    "7d": [("the prosecutor called", PRI, 3.0, BWS), ("she brought up how", O45, 40.0, dict(bw=1, slow=0.5)), ("the judge held him", PRI, 4.0, BWS)],
    "7e": [("federal grand jury", PRI, 1.0, BW), ("december 2021", DNA, 1.0, BWS)],
    "7f": [("january 6", PRI, 0.0, BWS), ("seven years in federal", PRI, 2.0, BWS), ("thats the mandatory", PRI, 4.0, BW)],
    "8a": [("now im gonna keep", I17, 180.0, BW), ("aint no excuse", STO, 4.0, BWS), ("that man could have", GLS, 2.0, BWS)],
    "8b": [("this kid got warned", L10, 117.0, BW), ("at 18 he in", L10, 63.0, BW), ("and the coach told", L10, 126.0, {})],
    "8c": [("he had oregon", J400, 40.0, {}), ("he had a full", T63, 44.0, {}), ("he had the whole", O45, 50.0, SLB), ("and he still ended", GLS, 1.0, BWS)],
    "9a": [("right now tyreese", PRI, 0.0, SL), ("his release date", PRI, 3.0, SL), ("hell be 27", I17, 60.0, BWS)],
    "9b": [("so can he come", T45, 4.0, BW), ("on paper its", BH, 4.0, {}), ("he aint raised", E200, 40.0, BW), ("and seven years locked", PRI, 3.0, BWS)],
    "9c": [("but speed like", O45, 36.0, SL), ("justin gatlin", T100, 34.0, SL), ("spreaders come back", F400, 30.0, {})],
    "9d": [("feel like if he", I16, 20.0, SL), ("and find the right", S100, 10.0, {}), ("maybe not the olympics", T45, 30.0, {}),
           ("but fast enough", O45, 48.0, SLB)],
    "9e": [("the fastest teenager in america outran", O45, 30.0, SLB), ("a canine and", HEL, 3.0, SL), ("the one thing he", GLS, 3.0, BWS),
           ("can he make a comeback", I17, 200.0, {}), ("i want to see it", T45, 50.0, SL), ("but its on him", J400, 30.0, BWS)],
}

D31 = "d31-1"
L22, BRAND, GLASS, BLED, DOOR = (75, 490, 550, 502), (75, 544, 549, 554), (75, 572, 548, 582), (75, 627, 548, 637), (75, 682, 408, 692)
H31 = "Doc 31 · Factual proffer · Dec 10, 2021"; H14 = "Doc 14 · Detention hearing · Mar 9, 2021"; H36 = "Doc 36 · Judgment · Jan 6, 2022"

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMBQ = lambda t0, t1, nm, g: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for ph, src, ss, o in beats:
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    at = lambda ph, p: a(ph, PART[p] - 0.6)
    CH = lambda ph, p, num, ttl, sub, fall, strip: O(at(ph, p) + 0.02, 3.2, ("chapter", num, ttl, sub, fall, strip, "05"))
    DOC = lambda t, dur, page, hl, hdr, focus=None, zoom=1.35: O(t, dur, ("docket", page, list(hl), hdr, True, focus, zoom))
    # ---- cold open: the prosecutor's words, on the hearing transcript
    DOC(at("she said the cops", "1a") - 0.1, 5.6, "d14-09", [(108, 536, 504, 545), (108, 562, 540, 572), (108, 588, 266, 598)], H14, (300, 565), 1.6)
    O(at("the man she was", "1b") + 0.3, 3.6, ("iname", TC, "sprinter", "Miami Gardens, Florida"))
    NUM(at("five years before", "1b") + 0.6, 3.6, "45.23", "400 meters · age 16", "faster than Kirani James at the same age")
    # ---- 01 The Next Bolt
    CH("tyreese came up", "2a", "01", "The Next Bolt", "Miami Gardens · 2015 – 2017", False, "s2098")
    NUM(at("he run 20", "2a"), 3.4, "20.98", "200 meters · 8th grade", "official time · 15 – 16 national record · Jacksonville · July 2015")
    NUM(at("by two thousandths", "2b"), 3.6, "0.002", "seconds ahead of Olympian James Ellington", "20.452 to 20.454 · FSU Invitational · April 2016")
    O(at("then august 2016", "2d"), 3.0, ("date", "August 6, 2016", "AAU Junior Olympics · Humble, Texas"))
    SFX(at("16 years old", "2d") - 0.3, "pistol", 0.30)
    NUM(at("16 years old", "2d") + 0.2, 3.6, "45.23", "400 meters · age 16", "No. 1 in America in 2016 · as a freshman")
    NUM(at("he became the first", "3a") + 0.4, 3.6, "32.87", "indoor 300 meters", "first high schooler under 33 · The Armory, New York · 2017")
    NUM(at("in eugene oregon", "3b") + 0.3, 3.2, "20.51", "200 meters", "No. 1 in the country · Eugene, Oregon · 2017")
    O(at("and that summer", "3b") + 0.4, 3.6, ("title", "Pan American U20 Championships · Trujillo, Peru · July 2017", "200m silver for Team USA."))
    AMBQ(at("tyreese came up", "2a"), at("listen to how he", "3c"), "crowd", 0.10)
    # ---- 02 The Chase
    CH("then 2018 came", "4a", "02", "The Chase", "Miami Gardens · April – May 2018", True, "s100")
    O(at("april 20th", "4a") + 2.2, 3.0, ("date", "April 20, 2018", "Miami Gardens · a stolen Dodge Charger", True, ""))
    AMBQ(at("miami gardens police", "4a") - 0.4, at("a phone left on", "4b"), "heli", 0.22)
    O(at("may 10th", "4b"), 3.2, ("date", "May 10, 2018", "arrested at Miami Norland Senior High", True, ""))
    O(at("april 30th", "4c"), 3.4, ("date", "April 30, 2018", "rental car garage · Miami International Airport", True, ""))
    O(at("now to be fair", "4d") + 0.3, 4.4, ("title", "Every charge from both arrests · dropped by June 2018", "On paper: clean.", False))
    O(at("thats the same kid", "4e") - 0.4, 5.0, ("splits", [("45.94", 45.94, "freshman · 2016", False), ("45.23", 45.23, "age 16 · 2016", False),
                                                          ("47.19", 47.19, "state final · 2019", True)], 45.0, 47.5, "His 400 meters", False))
    O(at("and in february", "5a") + 0.2, 3.2, ("date", "February 2019", "signs with the University of Oregon"))
    NUM(at("he finished 4th", "5b") + 0.1, 3.4, "4th", "60 meters · NJCAA Indoor Championships", "March 2020 · Hinds Community College", "l", True)
    # ---- 03 Mobile One (from the papers he signed)
    CH("june 30th", "6a", "03", "Mobile One", "Miami Gardens · June 30, 2020", True, "s4523")
    O(at("june 30th", "6a") + 3.3, 4.6, ("date", "06/30/2020  13:37:00", "Mobile One · 798 NW 183rd St · Miami Gardens", True, "CAM 01"))
    DOC(at("according to the papers", "6b"), 7.6, D31, [L22, BRAND], H31, (300, 520), 1.45)
    SFX(at("then he broke the glass", "6c") + 0.9, "glass", 0.34)
    DOC(at("his blood got on", "6cc") - 0.1, 4.6, D31, [GLASS, BLED, DOOR], H31, (300, 640), 1.5)
    O(at("police ran that blood", "6d") + 1.6, 3.4, ("date", "October 2020", "the blood comes back a DNA match", True, ""))
    DOC(at("the prosecutor said he paid", "6e") - 0.1, 3.0, "d14-08", [(245, 694, 518, 704)], H14, (380, 690), 1.6)
    O(at("february 2021", "6e"), 4.0, ("date", "02/2021", "same store · no mask", True, "CAM 01"))
    # ---- 04 The Feds
    CH("and this where the feds", "7b", "04", "The Feds", "United States v. Tyrese Cooper · S.D. Fla.", True, "s100")
    O(at("march 2021", "7b"), 3.6, ("date", "March 9, 2021", "detention hearing · by Zoom · U.S. District Court, Miami", True, ""))
    DOC(at("the judge asked", "7c") - 0.1, 5.6, "d14-03", [(295, 668, 382, 677)], H14, (340, 672), 1.8)
    DOC(at("the prosecutor called", "7d") - 0.1, 3.8, "d14-09", [(108, 86, 533, 96)], H14, (320, 90), 1.6)
    O(at("she brought up how", "7d") + 0.1, 4.2, ("quote", "He was able to actually run away because he's unfortunately so fast.",
                                                "Prosecutor · detention hearing · March 9, 2021", "unfortunately so fast."))
    O(at("federal grand jury", "7e"), 3.6, ("title", "Federal indictment · March 18, 2021", "2 counts.", True))
    O(at("december 2021", "7e"), 3.6, ("date", "December 10, 2021", "pleads guilty to Count 2 · robbery count dropped", True, ""))
    DOC(at("january 6", "7f") - 0.1, 4.4, "d36-2", [(36, 132, 538, 143), (36, 155, 195, 166)], H36, (200, 150), 1.7)
    NUM(at("seven years in federal", "7f"), 3.6, "84", "months in federal prison", "Judge Robert N. Scola Jr. · January 6, 2022", "l", True)
    SFX(at("seven years in federal", "7f") + 0.1, "door", 0.36)
    # ---- 05 The Comeback?
    CH("right now tyreese", "9a", "05", "The Comeback?", "FCI Coleman Low · release August 15, 2027", False, "s4523")
    O(at("his release date", "9a") + 0.2, 4.0, ("title", "Federal Bureau of Prisons · FCI Coleman Low", "Release: August 15, 2027.", True))
    NUM(at("justin gatlin", "9c") + 0.6, 3.6, "35", "Justin Gatlin's age at his world title", "2017 · after a four-year ban")
