"""EDL for "Where Did Jordan Hasay Go?" (7 Dec 2026). Structure (new, user asked to switch it up): open on Chicago 2019, her
stepping off at 3 miles; rewind to the 16-year-old phenom; Oregon; Nike Oregon Project; her mama; Boston + Chicago 2017; the heel;
the ban; back to the 3 miles; the 2020 Trials; Jordan Hogan now. Identity: tools/lightbox.py (LIGHTBOX).
Footage rules: no NBC (the 2008 Trials tapes, the NBC seconds inside the USATF awards tribute), no Olympic broadcast, no Diamond
League, no Flo/MileSplit, no RunnerSpace, no NCAA/conference TV. Race B-roll = FSN Foot Locker (not NCAA), fan videos, WBZ/KSBY
local news, Runner's World, Running & Racing, the NYT Op-Doc, Commons/Flickr photos."""

FL8, FL6, VAL, GRAD, AW = "fl08", "fl06", "hasay_yt", "grad09", "usatf08"
POD, MI, PHN, UO, NYT = "hogan_pod", "ncaa12int", "hs_phenoms", "uo5000", "cain_nyt"
WBZ, B19, BPC, HOT, RW19 = "wbz_boston17", "boston17b", "boston17c", "preboston17", "preboston19"
C17, CFAN, C19, MINI, KSBY, T20 = "chi17hl", "chi17fan", "chi19", "nymini19", "prep2021", "trials20fan"
TAGS = {FL8: "FSN · Foot Locker XC Championships 2008", FL6: "FSN · Foot Locker XC Championships 2006", VAL: "fan video · Valley Meet",
        GRAD: "Mission College Prep · graduation 2009", AW: "USATF Jesse Owens Awards · 2008", POD: "podcast interview · 2025",
        MI: "RunMichigan.com · NCAA XC 2012", PHN: "interview · 2016 Olympic Trials", UO: "The Oregonian · 2016 Trials",
        NYT: "The New York Times Op-Docs · 2019", WBZ: "WBZ-TV Boston · April 17, 2017", B19: "WBZ-TV Boston · April 15, 2019",
        BPC: "Boston Marathon press conference · 2017", HOT: "WBZ NewsRadio · April 2017", RW19: "Runner's World · April 2019",
        C17: "Running & Racing · Chicago 2017", CFAN: "fan video · Chicago Marathon 2017", C19: "Runner's World · Sept 2019",
        MINI: "interview · NYRR Mini 10K, June 2019", KSBY: "KSBY News · 2020", T20: "fan video · Olympic Trials, Atlanta 2020"}
for _i in range(0, 6): TAGS[f"ph_{_i:02d}"] = ("photo · Gr5 / Wikimedia Commons, CC BY-SA 4.0" if _i in (2, 3) else
                                                "photo · Dave Atkinson / Wikimedia Commons, CC BY-SA 2.0" if _i in (4, 5) else
                                                "photo · Boston Marathon 2019 / Wikimedia Commons, CC BY-SA 4.0")
for _i in range(6, 14): TAGS[f"ph_{_i:02d}"] = "photo · vidwad / Flickr, CC BY 2.0 · Oregon Twilight 2012"

RWC = "crop=iw*0.84:ih*0.76:iw*0.04:ih*0.08"          # Runner's World: burned subtitles + logo
GREEN = "colorbalance=rm=0.10:gm=-0.14:bm=0.06:rs=0.04:gs=-0.06:bs=0.03,eq=saturation=0.85:contrast=1.06"   # Valley Meet tape: green cast
CROPS_ = {C19: RWC, "chi19r": RWC, RW19: RWC, C17: "crop=iw*0.9:ih*0.82:iw*0.05:0", "chi17hl2": "crop=iw*0.9:ih*0.82:iw*0.05:0",
          WBZ: "crop=iw:ih*0.80:0:0", B19: "crop=iw:ih*0.86:0:0", KSBY: "crop=iw*0.80:ih*0.80:iw*0.05:ih*0.03",
          VAL: GREEN + ",crop=iw*0.9:ih*0.9:iw*0.05:ih*0.05", FL8: "crop=iw*0.9:ih*0.88:iw*0.02:ih*0.08", FL6: "crop=iw*0.92:ih*0.9:iw*0.04:ih*0.06",
          BPC: "crop=iw*0.5:ih*0.55:iw*0.25:ih*0.12", AW: "crop=iw*0.62:ih*0.62:iw*0.19:ih*0.2,colorbalance=rs=0.18:gs=-0.2:bs=-0.06:rm=0.16:gm=-0.22:bm=-0.02:rh=0.08:gh=-0.12:bh=-0.04,eq=saturation=0.75:contrast=1.05", NYT: "crop=iw:ih*0.80:0:ih*0.10"}
WBOX = "crop=iw*0.49:ih*0.53:0:ih*0.05"                # WBZ 2017: her interview box, not the race picture or the ticker
AWSL = "crop=iw*0.72:ih*0.8:iw*0.12:ih*0.1"          # USATF 2008 youth athlete slide
LAND = set()

# cold open: her own words a few weeks before Chicago 2019, chasing Deena Kastor's American record
PRE_SB = (C19, 31.27, 45.97, TAGS[C19], dict(name=("Jordan Hasay", "Sept 2019", "3 weeks before Chicago")))

JH = ("Jordan Hasay",)
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("before high school", "2b"), FL8, 133.0, 147.5, TAGS[FL8], dict(raw=1, lb=1)),   # race call: 2008 Foot Locker champion
    (("can you imagine", "4a"), POD, 967.2, 984.38, TAGS[POD], dict(vsrc="ph_11", vss=0.0, subs=1, name=("Jordan Hasay", "on the Hayward crowd, 2008", "podcast, 2025"))),
    (("she just wasnt running away", "4b"), MI, 47.78, 60.06, TAGS[MI], dict(subs=1, name=("Jordan Hasay", "Oregon senior", "NCAA cross country, Nov 2012"))),
    (("at the 2016 trials", "5y"), PHN, 174.25, 182.67, TAGS[PHN], dict(subs=1, name=("Jordan Hasay", "Nike Oregon Project", "June 2016"))),
    (("and rio come and", "5y"), UO, 26.85, 35.37, TAGS[UO], dict(subs=1)),
    (("so whatd jordan do", "6b"), POD, 2661.8, 2673.5, TAGS[POD], dict(raw=1, vsrc="ph_03", vss=0.0, subs=1, bw=1)),
    (("six months later chicago", "7a"), WBZ, 65.82, 97.0, TAGS[WBZ], dict(subs=1, crop=WBOX, name=("Jordan Hasay", "3rd · Boston Marathon", "her debut · 2:23:00"))),
    (("only dina", "7b"), C17, 103.26, 115.38, TAGS[C17], dict(raw=1, lb=1)),
    (("and everybody was like", "8"), B19, 8.12, 24.16, TAGS[B19], dict(subs=1, subfix=[("Dez with the American wind", "Des win, the American win,")])),
    (("september 30th", "9"), MINI, 21.3, 29.95, TAGS[MINI], dict(raw=1, subs=1, name=("Jordan Hasay", "Central Park", "June 2019"))),
    (("so now you know", "10a"), C19, 124.12, 147.86, TAGS[C19], dict(raw=1, subs=1)),
    (("jordan aint never said", "10b"), NYT, 41.96, 56.87, TAGS[NYT], dict(subs=1, name=("Mary Cain", "Nike Oregon Project, 2016-19", "NYT Op-Doc, Nov 2019"))),
    (("and thats the last time", "11b"), KSBY, 32.85, 42.5, TAGS[KSBY], dict(raw=1, subs=1, subfix=[("2020", "20/20")])),
    (("and im happy for her", "13a"), POD, 2735.05, 2747.9, TAGS[POD], dict(raw=1, vsrc=POD, vss=2735.05, subs=1, name=("Jordan Hogan", "formerly Hasay", "podcast, 2025"))),
    (("END", "13b"), AW, 173.71, 197.05, TAGS[AW], dict(subs=1, subfix=[("schemes", "teams")], name=("Jordan Hasay", "age 17", "video message, USATF awards 2008"))),
]

BW = dict(bw=1); BL = dict(blur=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6)
BEATS = {
    "1a": [("START", CFAN, 160.0, BWS), ("thats all she made", CFAN, 300.0, BW), ("october 2019 chicago", C17, 21.0, BW),
           ("just step off the", CFAN, 330.0, dict(bw=1, slow=0.5)), ("two years before on", C17, 100.5, dict(slow=0.6, crop="crop=iw*0.9:ih*0.74:iw*0.05:0")),
           ("and folks was talking", "ph_04", 0.0, {})],
    "1b": [("now she cant even", CFAN, 420.0, BWS), ("and the crazy part", NYT, 92.0, BW), ("to get why this", FL8, 98.0, SL),
           ("was at 16", AW, 89.0, dict(crop=AWSL, slow=0.5))],
    "2a": [("jordan hussein was what", VAL, 64.0, {}), ("that word a lot", VAL, 86.0, SL), ("little girl went to", FL6, 324.0, {}),
           ("a freshman beating seniors", FL6, 455.0, {}), ("and then come back", FL8, 100.0, SL), ("her senior year", FL8, 120.0, {})],
    "2b": [("before high school she", VAL, 108.0, {}), ("twice", VAL, 128.0, SL), ("wherever she raced folks", VAL, 150.0, {}),
           ("she was a celebrity", FL8, 274.0, {}), ("and she wasnt even", GRAD, 153.0, SL)],
    "3a": [("then 2008 olympic trials", AW, 89.6, dict(crop=AWSL, slow=0.5)), ("shes 16 and she", AW, 152.0, {}), ("who run for a", VAL, 140.0, BL),
           ("semi final she run", VAL, 170.0, BL)],
    "3c": [("broke the old record", VAL, 200.0, BL), ("only high schooler who", AW, 165.0, {}), ("and when she come", "ph_11", 0.0, {}),
           ("stadium start chanting", "ph_12", 0.0, {}), ("recruiting the kid", "ph_06", 0.0, {})],
    "4a": [("can you imagine", "ph_11", 4.0, {}), ("so of course she", "ph_06", 4.0, {}), ("and she was good", "ph_07", 0.0, {}),
           ("she won a national", "ph_08", 0.0, {}), ("she helped the ducks", MI, 8.0, {}), ("four time all american", "ph_10", 0.0, {}),
           ("first woman to ever", "ph_12", 4.0, {})],
    "4b": [("she in their hall", "ph_10", 4.0, {}), ("but low key she", "ph_09", 0.0, BW), ("3rd 2nd 3rd", "ph_13", 0.0, {}),
           ("she just wasnt running", MI, 95.0, {}), ("and before 14", "ph_09", 5.0, BW), ("she barely got faster", "ph_08", 5.0, BW)],
    "5a": [("the same day she", PHN, 8.0, {}), ("straight to the nike", NYT, 84.5, {}), ("mo farah and", NYT, 96.0, {}),
           ("in the world", NYT, 104.0, BL)],
    "5x": [("first year she make", PHN, 60.0, {}), ("then the injury starts", NYT, 147.0, dict(bw=1, slow=0.6)),
           ("plantar fasciitis", RW19, 38.0, BW), ("she pull out of", PHN, 200.0, BW)],
    "5y": [("at the 2016 trials", UO, 14.0, {}), ("and rio come and", UO, 60.0, BWS), ("she was 24", UO, 74.0, BW)],
    "6a": [("and that november her", GRAD, 153.0, BWS), ("56 years old", GRAD, 265.0, BW), ("her mama was a", VAL, 70.0, BWS),
           ("and she was the", FL6, 1500.0, BWS), ("her first training partner", GRAD, 284.0, BW)],
    "6b": [("she go run a", "ph_00", 0.0, {}), ("her first one ever", WBZ, 115.0, {}), ("and she come in", "ph_04", 4.0, {}),
           ("fastest debut by an", "ph_05", 0.0, {}), ("by almost three minutes", "ph_02", 0.0, {})],
    "7a": [("six months later chicago", C17, 3.0, {}), ("she got her mama", C17, 7.5, BL), ("and she go out", C17, 21.5, {})],
    "7b": [("only dina", C17, 28.5, {}), ("she took joan benoit", C17, 36.0, {}), ("26 years old and", RW19, 101.0, {}),
           ("so everybody had her", C19, 54.0, SL)],
    "8":  [("night before boston 2018", RW19, 100.0, BW), ("few months later she", C17, 50.0, BW), ("and now its a", RW19, 104.0, BWS),
           ("she came back to", B19, 1.0, {}), ("american", "ph_01", 0.0, {}), ("she back", B19, 140.0, {}),
           ("she wasnt back", B19, 60.0, dict(bw=1, slow=0.5))],
    "9":  [("september 30th", NYT, 357.0, BW), ("not even two weeks", NYT, 98.0, BW), ("so her coach and", NYT, 106.0, dict(bw=1, blur=1)),
           ("and chicago was two", C17, 14.0, BW)],
    "10a": [("so now you know", CFAN, 600.0, BW), ("thats her stepping off", CFAN, 200.0, dict(bw=1, slow=0.5)),
            ("she tore two of", KSBY, 18.5, {}), ("two out of three", KSBY, 25.0, SL), ("and the olympic trials", T20, 1.0, {}),
            ("that fall mary kane", NYT, 45.0, {}), ("about her own time", NYT, 170.0, BW)],
    "10b": [("jordan aint never said", PHN, 100.0, {}), ("and i want to", PHN, 250.0, {}), ("but you got a", "ph_09", 3.0, {}),
            ("and a few years", RW19, 100.0, BWS), ("and i really feel", NYT, 357.0, BW), ("thats me talking", NYT, 100.0, BL)],
    "11a": [("she still showed up", T20, 15.0, {}), ("february 2020 hamstring messed", T20, 27.0, {}), ("and she out there", T20, 40.0, SL),
            ("and she finished 26th", T20, 50.0, BL)],
    "11b": [("and thats the last", T20, 55.0, BWS), ("aint no retirement aint", "ph_05", 4.0, BW), ("nobody gave her flowers", "ph_02", 4.0, BW),
            ("every year somebody on", MINI, 120.0, BW), ("and nobody know", MINI, 170.0, BWS)],
    "12": [("she jordan hogan now", POD, 900.0, {}), ("got married in 2023", POD, 1700.0, {}), ("and in 2025 she", POD, 2300.0, {}),
           ("when she talk on", POD, 3000.0, {}), ("and she still say", POD, 3150.0, {})],
    "13a": [("and im happy for", POD, 1300.0, {}), ("but i cant stop", AW, 160.0, {}), ("stadium chant at her", "ph_11", 2.0, SL),
            ("and how the one", C17, 100.5, dict(slow=0.5, crop="crop=iw*0.9:ih*0.74:iw*0.05:0")), ("ran two 2057", "ph_03", 2.0, {})],
    "13b": [("she never made one", VAL, 64.0, BW), ("not one", FL8, 100.0, BWS), ("somebody with that kind", "ph_12", 2.0, BW),
            ("and she got like", C17, 101.0, dict(bw=1, slow=0.5, crop="crop=iw*0.9:ih*0.74:iw*0.05:0")), ("if she ever do", T20, 20.0, BWS)],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    for p, num, nm in (("2a", "01", "The Phenom"), ("4a", "02", "Hayward"), ("5a", "03", "The Project"), ("6a", "04", "Shining Star"),
                       ("8", "05", "The Heel"), ("10a", "06", "Three Miles"), ("12", "07", "Jordan Hogan")):
        chapter(PART[p] + 0.15, num, nm)
    # 1 · Chicago 2019
    O(a("october 2019 chicago", PART["1a"]) - 0.1, 3.4, ("iname", "Jordan Hasay", "Chicago Marathon", "Oct 13, 2019"))
    O(a("just step off the", PART["1a"]) + 0.3, 2.6, ("wipe", ["3 miles."], "", "c", 140, "pencil"))
    O(a("two years before on", PART["1a"]) + 0.6, 3.4, ("number", "2:20:57", "this same course · 2017", "", None, "gold"))
    # 2 · the phenom
    O(a("little girl went to", PART["2a"]) + 0.2, 3.6, ("title", "Foot Locker XC Nationals", "A freshman."))
    O(a("twice", PART["2b"]) - 0.2, 2.4, ("wipe", ["Twice."], "", "c", 130, "pencil"))
    O(a("semi final she run", PART["3a"]) + 0.6, 4.4, ("number", "4:14.50", "1500 m · national high school record", "age 16 · 2008 Olympic Trials semi"))
    O(a("broke the old record", PART["3c"]) + 0.1, 3.4, ("board", "1500 m · the only high schooler in the final", [("Jordan Hasay · age 16", "4:14.50", 1)], "old HS record broken by ~2 s"))
    O(a("four time all american", PART["4a"]) - 0.1, 3.6, ("number", "4×", "All-American · cross country", "first woman ever"))
    O(a("3rd 2nd 3rd", PART["4b"]) - 0.1, 2.8, ("wipe", ["3rd. 2nd. 3rd."], "NCAA cross country", "c", 120, "pencil"))
    # 3 · Nike Oregon Project
    O(a("straight to the nike", PART["5a"]) + 0.2, 3.4, ("title", "2013 · signed", "Nike Oregon Project"))
    O(a("plantar fasciitis", PART["5x"]) - 0.1, 3.4, ("stamp", "plantar fasciitis", "tendinitis · out of nationals, 2015", None))
    O(a("at the 2016 trials", PART["5y"]) - 0.1, 3.8, ("board", "2016 Olympic Trials", [("5000 m", "13th", 0), ("10,000 m", "9th", 0)], "no Rio"))
    # 4 · her mama
    O(a("56 years old", PART["6a"]) - 0.1, 3.2, ("number", "56", "Teresa Hasay · her mama", "Nov 2016", None, "gold"))
    O(a("and she come in", PART["6b"]) + 0.3, 4.0, ("number", "2:23:00", "Boston Marathon · debut", "3rd · April 2017", None, "gold"))
    O(a("fastest debut by an", PART["6b"]) - 0.1, 3.6, ("wipe", ["Fastest American debut.", "By almost 3 minutes."], "", "c", 96, "gold"))
    t0 = a("she got her mama", PART["7a"]) - 0.1
    O(t0, a("and she go out", PART["7a"]) - t0 + 0.3, ("insole", "To Be A Shining Star", "inside her shoe"))
    O(a("and she go out", PART["7a"]) + 1.0, 3.2, ("number", "2:20:57", "Chicago Marathon · Oct 2017", "3rd", None, "gold"))
    O(a("only dina", PART["7b"]) - 0.1, 4.4, ("board", "Fastest American women ever · Oct 2017", [("1  Deena Kastor", "2:19:36", 0), ("2  Jordan Hasay", "2:20:57", 1, "gold")],
                                              "Chicago: broke Joan Benoit Samuelson's US course record"))
    # 5 · the heel
    O(a("night before boston 2018", PART["8"]) + 0.4, 3.6, ("stamp", "stress reaction", "heel · scratched Boston 2018", None))
    O(a("and now its a", PART["8"]) + 0.2, 3.6, ("stamp", "fracture", "heel bone · out of Chicago 2018", None))
    O(a("she wasnt back", PART["8"]) + 0.1, 2.0, ("wipe", ["She wasn't back."], "", "c", 120, "pencil"))
    O(a("september 30th", PART["9"]) - 0.1, 3.8, ("number", "4 yrs", "USADA ban · Alberto Salazar", "Sept 30, 2019", None, "pencil"))
    O(a("not even two weeks", PART["9"]) + 0.2, 3.2, ("title", "Oct 2019", "Nike shuts the Oregon Project"))
    # 6 · three miles
    O(a("two out of three", PART["10a"]) - 0.2, 2.6, ("wipe", ["2 of 3 tendons."], "", "c", 120, "pencil"))
    O(a("thats me talking", PART["10b"]) - 0.1, 3.0, ("wipe", ["That's me talking.", "That ain't a fact."], "", "c", 96, "pencil"))
    t0 = a("and she finished 26th", PART["11a"]) - 0.1
    O(t0, 5.4, ("board", "Olympic Trials · Atlanta · Feb 29, 2020", [("1  Aliphine Tuliamuk", "2:27:23", 0), ("2  Molly Seidel", "2:27:31", 0),
                                                ("3  Sally Kipyego", "2:28:52", 0), ("26  Jordan Hasay", "2:37:57", 1, "pencil")], "17 min off her best"))
    # 7 · Jordan Hogan
    O(a("she jordan hogan now", PART["12"]) + 0.2, 3.6, ("iname", "Jordan Hogan", "coach · mom", "2025"))
    O(a("she never made one", PART["13b"]) + 0.2, 3.0, ("wipe", ["0 Olympic teams."], "", "c", 120, "pencil"))
    # sound design: city crowd under Chicago, stadium under Hayward, heartbeats on the two worst moments
    AMB(0.0, a("to get why this", PART["1b"]), "amb_city", 0.16)
    AMB(a("whole stadium start", PART["3c"]) - 0.6, PART["4a"] + 6.0, "amb_stadium", 0.20)
    AMB(PART["7a"] - 0.2, a("in pen and then", PART["7b"]) - 0.2, "amb_city", 0.14)
    AMB(PART["10a"] - 0.2, a("she tore two of", PART["10a"]), "amb_city", 0.14)
    AMB(PART["11a"] - 0.2, PART["11b"] + 4.0, "amb_city", 0.12)
    SFX(a("she wasnt back", PART["8"]) - 0.3, "heart", 0.30)
    SFX(a("she tore two of", PART["10a"]) - 0.3, "heart", 0.30)
