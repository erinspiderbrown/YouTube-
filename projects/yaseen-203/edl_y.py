"""EDL for the Yaseen Abdalla 2:03:30 Valencia video (6 Dec 2026). Angle (user): he went out, competed and ran 2:03 like
the fans expected, on the flattest, fastest course, for Sudan, so he don't need the "American record" talk to sell coaching.
Identity: tools/splits.py (SPLITS: race timing, thermal slips, Sudan green). VO: Erin Brown Real clone, vo_y.mp3.
Footage rules: no NBC / Olympic / Diamond League / Flo / RunnerSpace. Race day = fan phones, ALS Sport Shop reels
(their text cropped off), Valencia Noticias local news, Alaquas TV fan clip (logo cropped). No race broadcast."""

NEWS, ALQ, START, READY, KM13, KM26, FAN4, FAN20, R1, R2 = ("vm26_news_vn", "vm26_alaquas", "vm26_start_men", "vm26_elite_ready",
    "vm26_lead_km13", "vm26_lead_km26", "vm26_lead_4k_fan", "vm26_lead_20k_fan", "ig_reel_1", "ig_reel_2")
AFT, HALF, TRD, X2K, BITR, BRK, CC, QA, RE, HFAN = ("valencia_aftermovie25", "yas_half_vlog", "yas_treadmill_ar", "yas_10x2k", "yas_bitr",
    "yas_broke_ar", "yas_coffeeclub", "yas_howbroke_qa", "yas_running_effect", "valencia_half_fan")
TOK, A204, TXT, BST = "yas_tokyo_broke", "yas_ar_204", "ph_text", "bcn25_street"
TAGS = {TOK: "Yaseen Abdalla · YouTube · family footage, Tokyo 2025", A204: "Yaseen Abdalla · YouTube", TXT: "text to Yaseen · Dec 5, 2026",
        BST: "fan video · Barcelona Marathon 2025", NEWS: "Valencia Noticias · Dec 6, 2026", ALQ: "ATV Alaquàs · fan video, Dec 6, 2026",
        START: "ALS Sport Shop · Dec 6, 2026", READY: "ALS Sport Shop · Dec 6, 2026", KM13: "ALS Sport Shop · km 13",
        KM26: "ALS Sport Shop · km 26", FAN4: "US Expat in Spain · fan video", FAN20: "fan video · Valencia, Dec 6",
        R1: "fan video · Instagram", R2: "fan video · Instagram", AFT: "Maratón Valencia · 2025 film", HFAN: "fan video · Valencia",
        HALF: "Yaseen Abdalla · YouTube, Valencia Half", TRD: "Yaseen Abdalla · YouTube", X2K: "Yaseen Abdalla · YouTube",
        BITR: "Believe in the Run · Nov 2026", BRK: "Yaseen Abdalla · YouTube", CC: "COFFEECLUB · Dec 2026",
        QA: "Yaseen Abdalla · YouTube, Nov 2026", RE: "The Running Effect Podcast · Nov 2026"}
ALSC = "crop=iw:ih*0.40:0:ih*0.22"     # ALS reels: keep the street band between their top label and their captions
CAP = "crop=iw:ih*0.86:0:0"            # his vlogs: burned-in captions at the bottom
CROPS_ = {TOK: "crop=iw*0.70:ih*0.70:0:ih*0.30", START: ALSC, READY: ALSC, KM13: ALSC, KM26: ALSC, ALQ: "crop=iw:ih*0.88:0:ih*0.12",
          HALF: CAP, BRK: CAP, TRD: "crop=iw:ih*0.8:0:0", X2K: "crop=iw:ih*0.78:0:0", AFT: "crop=iw:ih*0.86:0:0"}
LAND = {START, READY, KM13, KM26}      # vertical sources that are landscape after their crop

# cold open: his own words before Valencia, over his treadmill footage
PRE_SB = (QA, 337.95, 354.45, TAGS[QA], dict(vsrc=TRD, vss=130.0, quote="All I really care about is going under the American record... I think I'm probably in around 2:03 flat shape.",
                                           who="Yaseen Abdalla, a month before Valencia"))

YA = ("Yaseen Abdalla", "Sudan · 59:12 half")
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("the calculator off his", 1), X2K, 25.6, 32.3, TAGS[X2K], dict(subs=1, crop=CROPS_[X2K], name=("Yaseen Abdalla", "his own channel", "marathon workout"))),
    (("nineteen seconds behind the", "2b2"), NEWS, 38.2, 47.6, TAGS[NEWS], dict(raw=1, lb=1)),   # natural sound: him crossing the line
    (("from 35 to 40k", "D3"), NEWS, 21.5, 28.5, TAGS[NEWS], dict(raw=1, lb=1)),                                # natural sound: Deriba crossing, 2:03:11
    (("now lets be real", 3), HALF, 746.1, 751.2, TAGS[HALF], dict(subs=1, crop=CAP)),
    (("and got better every", "Y1"), A204, 362.96, 370.38, TAGS[A204], dict(subs=1, name=("Yaseen Abdalla", "his own channel", "July 2026"))),
    (("he said himself them", "Y2"), TOK, 669.06, 679.44, TAGS[TOK], dict(subs=1, subfix=[("DNF'd", "DNF'd")])),
    (("so in october he", "Y3"), A204, 34.84, 49.86, TAGS[A204], dict(subs=1)),
    (("he coached himself", "Y3"), CC, 551.5, 559.3, TAGS[CC], dict(subs=1, name=("Yaseen Abdalla", "on racing the half with no agent", "COFFEECLUB podcast, Dec 2026"))),
    (("and who he did it", 4), BITR, 821.4, 825.4, TAGS[BITR], dict(subs=1)),
    (("so why he keep reaching", 5), HALF, 725.0, 729.1, TAGS[HALF], dict(subs=1, crop=CAP)),
    (("thats the hustle", 5), BRK, 21.0, 27.8, TAGS[BRK], dict(subs=1, crop=CAP, subfix=[("59 12", "59:12")])),
    (("he said it himself", 6), CC, 1957.1, 1989.5, TAGS[CC],
     dict(subs=1, name=("Yaseen Abdalla", "on his coaching business", "COFFEECLUB podcast, Dec 2026"))),
    (("and his whole pitch", 6), A204, 451.84, 469.26, TAGS[A204], dict(subs=1)),
    (("his website even", "6b"), CC, 3276.5, 3291.0, TAGS[CC], dict(subs=1, subfix=[("20440", "2:04:40"), ("flack", "flak")])),
    (("and he wasnt", "T1"), TOK, 98.1, 105.82, TAGS[TOK], dict(subs=1, name=("Yaseen Abdalla", "before his 2nd marathon", "Tokyo Worlds 2025"))),
    (("faster than counterman", 7), BITR, 772.7, 777.0, TAGS[BITR], dict(subs=1, name=("Yaseen Abdalla", "Believe in the Run", "Nov 2026"))),
    (("but the rules say", 7), RE, 2040.0, 2050.6, TAGS[RE], dict(subs=1, subfix=[("USATF Bylaws", "USATF bylaws")])),
    (("he picked that flag", 7), BITR, 710.5, 720.6, TAGS[BITR], dict(subs=1, subfix=[("1445K", "14:45 5K"), ("U .S.", "U.S.")])),
]

BW = dict(bw=1); BL = dict(blur=1); SL = dict(slow=0.6)
BEATS = {
    1: [("START", NEWS, 40.6, {}), ("on his chest", R2, 1.5, SL), ("and i aint gonna hold", FAN4, 47.0, {}),
        ("this man been on", TRD, 120.0, {}), ("putting all of it", TRD, 290.0, {}), ("and the fans was", TRD, 482.0, BW),
        ("the calculator off his", HALF, 553.0, BL), ("he ran 20330", R1, 0.4, SL)],
    2: [("and he aint sneak", START, 1.0, {}), ("he went out with", START, 5.0, {}), ("came through halfway", KM13, 7.5, BL),
        ("30k still at", KM26, 8.5, {}), ("in the rain in", FAN20, 11.5, {}), ("where it aint rain", READY, 2.0, {})],
    "2b2": [("then at 35k", KM26, 2.0, {}), ("broke away and put", FAN20, 4.0, BL), ("eight seconds at 35k", R2, 0.5, SL),
            ("he aint fold", R2, 6.0, dict(slow=0.5)), ("the last 22k he", KM26, 12.0, {}), ("and yassine went right", R1, 0.2, SL),
            ("for second", NEWS, 37.0, SL), ("thats a grown man", R2, 5.5, SL), ("he competed", R2, 9.5, SL)],
    "D1": [("now lets talk about", NEWS, 0.0, SL), ("tesfay dureba 28", NEWS, 9.0, {}), ("he came up as", NEWS, 12.0, dict(slow=0.6, bw=1)),
           ("march 2025 he won", BST, 1500.0, {}), ("a course record", BST, 1530.0, BL)],
    "D2": [("then it went left", TOK, 245.0, BW), ("at worlds that september", TOK, 285.0, BW), ("the same race yassine", TOK, 565.0, BW),
           ("and last december he", AFT, 150.0, BW), ("this course beat him", AFT, 300.0, dict(bw=1, slow=0.6)), ("came back in april", BST, 1560.0, BL)],
    "D3": [("and today he came", NEWS, 15.0, {}), ("took a whole minute", NEWS, 24.0, BL), ("faster than course record", KM26, 4.0, {}),
           ("he even asked", KM13, 3.0, {}), ("melak aint help him", NEWS, 56.0, {}), ("thats how you get", NEWS, 33.0, SL)],
    "Y1": [("and you gotta understand", A204, 60.0, {}), ("he ran 2442 for", A204, 300.0, {}), ("walked on at texas", A204, 535.0, {}),
           ("went to three different", A204, 560.0, {}), ("and got better every", A204, 640.0, {}), ("all the way to", A204, 790.0, SL)],
    "Y2": [("then his first marathon", R2, 0.5, dict(bw=1, slow=0.5)), ("next year at worlds", TOK, 280.0, {}), ("he said himself them", TOK, 362.0, {}),
           ("one of the big", TRD, 300.0, BL)],
    "Y3": [("so in october he", HFAN, 2.0, {}), ("in his first half", HALF, 553.0, {}), ("with like 600 miles", HALF, 300.0, BL),
           ("cause his race shoes", HALF, 420.0, {}), ("he coached himself", TRD, 200.0, {}), ("he trained on a", TRD, 600.0, {})],
    "T1": [("and im gonna keep", R2, 0.0, SL), ("the day before the", TXT, 0.0, {}), ("and he wasnt", R2, 5.0, SL),
           ("he was in that", START, 5.0, {}), ("and when it got", KM26, 9.0, {}), ("he went and got", NEWS, 40.0, SL)],
    "T2": [("and look what this", NEWS, 44.0, SL), ("the olympic standard for", A204, 840.0, BL), ("he in the conversation", R2, 7.0, SL),
           ("and he got there", R1, 1.0, SL), ("thats what i want", A204, 520.0, {})],
    3: [("now lets be real", AFT, 84.0, {}), ("that course flat", AFT, 302.0, {}), ("the whole thing barely", AFT, 324.0, BL),
        ("and the race literally", AFT, 122.0, {}), ("the course record", AFT, 245.0, BL), ("thats where you go", AFT, 205.0, {}),
        ("that aint a knock", AFT, 266.0, {})],
    4: [("and who he did it", R2, 0.0, dict(slow=0.5)), ("the old record was", R1, 1.5, dict(slow=0.6, bw=1)),
        ("he took eight minutes", NEWS, 40.0, BL), ("second place in one", FAN4, 52.0, BL), ("thats a real story", R2, 9.0, SL),
        ("thats a story he could", NEWS, 45.5, SL)],
    5: [("so why he keep", HALF, 1.0, {}), ("cuz go look at", HALF, 600.0, BL), ("thats the hustle", HALF, 850.0, BW),
        ("the record in the bio", HALF, 1000.0, {})],
    6: [("he said it himself", CC, 1930.0, {}), ("and his whole pitch", TRD, 700.0, BL), ("now who you think", HFAN, 4.0, {}),
        ("high school kids and", AFT, 200.0, {}), ("his website even", TRD, 760.0, BL), ("so now you selling", HALF, 1050.0, BW)],
    7: [("and here go the part", NEWS, 41.0, {}), ("on the clock", NEWS, 44.0, BL), ("faster than counterman", KM26, 11.0, BL),
        ("i aint gonna lie", KM13, 9.0, {}), ("but the rules say", HALF, 1080.0, BL), ("and he chose sudan", R2, 3.5, SL),
        ("he picked that flag", R2, 0.0, dict(slow=0.5)), ("and that flag just", NEWS, 44.0, dict(slow=0.5))],
    8: [("so here go what", FAN4, 30.0, BW), ("he dont need it", HALF, 1.0, BW), ("himself the american", TRD, 400.0, BW),
        ("20330 for sudan", NEWS, 43.5, dict(slow=0.5)), ("a national record by", R2, 7.5, SL), ("put that in the bio", R1, 2.0, BL),
        ("cause today the clock", NEWS, 44.5, dict(slow=0.4))],
}

BIO = 'Half Marathon American Record (59:12) · @runtokairos · @suunto · DM "READY" for 1:1 Coaching'


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.5) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    for n, (p, km, nm) in enumerate((("D1", "5", "The Winner"), (3, "10", "The Course"), ("Y1", "15", "The Walk-On"), (4, "21.1", "For Sudan"),
                                     (5, "30", "The Bio"), (7, "35", "The Record"), ("T1", "40", "The Text"), (8, "42.2", "The Clock"))):
        chapter(PART[p] + 0.2 if p not in (5,) else a("cuz go look at", PART[5]) - 3.0, km, nm)
    # 1
    O(1.6, 3.6, ("iname", "Yaseen Abdalla", "Sudan · 2nd · Valencia Marathon", "Dec 6, 2026"))
    O(a("the calculator off his", PART[1]) - 0.1, a("he ran 20330", PART[1]) - a("the calculator off his", PART[1]) + 3.4,
      ("board", "The math before the race", [("Riegel, off his 59:12 half", "2:03:26", "", 0), ("LetsRun forum guess", "2:03:31", "", 0),
                                              ("Valencia · Dec 6", "2:03:30", "the clock", 1)], ""))
    # 2
    t0 = a("came through halfway", PART[2]) - 0.1
    O(t0, a("in the rain in", PART[2]) - t0 + 0.4, ("splitline", "His race · Valencia 2026", [(10, "10K", "29:12", 0), (21.1, "Half", "1:01:36", 1),
                                                    (25, "25K · leading", "1:13:05", 1), (30, "30K · front 4", "1:27:51", 1)], ""))
    O(a("eight seconds at 35k", PART["2b2"]) - 0.1, 3.2, ("number", "+8 s", "the gap at 35 km", "Deriba and Melak break away", None, "red"))
    O(a("the last 22k he", PART["2b2"]) - 0.1, 5.6, ("board", "The last 2.2 km", [("Yaseen Abdalla", "6:14", "", 1), ("Nibret Melak", "6:35", "", 0)], ""))
    O(a("nineteen seconds behind the", PART["2b2"]) + 0.1, 4.6, ("board", "Valencia Marathon · Dec 6, 2026", [("1  Tesfaye Deriba  ETH", "2:03:11", "", 0),
                                                ("2  Yaseen Abdalla  SUD", "2:03:30", "+19 s", 1), ("3  Nibret Melak  ETH", "2:03:40", "", 0)], "in the rain"))
    O(a("he competed", PART["2b2"]) - 0.1, 2.6, ("wipe", ["He competed."], "", "c", 120))
    # Deriba
    O(a("tesfay dureba 28", PART["D1"]) + 0.1, 4.2, ("iname", "Tesfaye Deriba", "Ethiopia · 28", "winner · 2:03:11"))
    O(a("he came up as", PART["D1"]) + 0.4, 3.6, ("number", "8:13", "3000 m steeplechase", "before he moved to the roads", None, "led"))
    O(a("march 2025 he won", PART["D1"]) - 0.1, 4.6, ("number", "2:04:13", "Barcelona Marathon · March 2025", "course record", None, "green"))
    O(a("at worlds that september", PART["D2"]) + 0.2, 3.0, ("number", "DNF", "World Championships · Tokyo, Sept 2025", "", None, "red"))
    O(a("and last december he", PART["D2"]) + 0.2, 3.4, ("number", "DNF", "Valencia Marathon · Dec 2025", "same course", None, "red"))
    t0 = a("came back in april", PART["D2"]) - 0.1
    O(t0, PART["D3"] - t0 + 0.9, ("board", "Tesfaye Deriba · marathons", [("Barcelona · Mar 2025", "2:04:13", "1st · CR", 0), ("Tokyo Worlds · Sep 2025", "DNF", "", 0),
                                   ("Valencia · Dec 2025", "DNF", "", 0), ("Rotterdam · Apr 2026", "2:04:15", "2nd", 0), ("Valencia · Dec 2026", "2:03:11", "1st", 1)], ""))
    O(a("took a whole minute", PART["D3"]) - 0.5, 3.6, ("number", "2:03:11", "a new best", "1:02 off his 2:04:13", None, "green"))
    O(a("faster than course record", PART["D3"]) - 0.3, 3.8, ("number", "14:23", "35 → 40 km", "in the rain", None, "led"))
    # Yaseen backstory
    O(a("he ran 2442 for", PART["Y1"]) + 0.2, 3.6, ("number", "24:42", "his first 5K", "high school · JV", None, "led"))
    O(a("walked on at texas", PART["Y1"]) - 0.1, 3.2, ("wipe", ["Walk-on.", "Three schools. Six years."], "", "c", 104))
    O(a("all the way to", PART["Y1"]) + 0.3, 3.4, ("number", "4th", "NCAA cross country", "", None, "green"))
    O(a("then his first marathon", PART["Y2"]) + 0.6, 3.6, ("number", "2:11:41", "his first marathon · 33rd", "Paris 2024", None, "led"))
    O(a("next year at worlds", PART["Y2"]) + 0.2, 3.0, ("number", "21st", "World Championships", "Tokyo 2025", None, "led"))
    O(a("in his first half", PART["Y3"]) - 0.1, 3.6, ("number", "59:12", "his first half marathon", "Valencia · Oct 2026", None, "green"))
    O(a("with like 600 miles", PART["Y3"]) + 0.1, 3.4, ("number", "600 mi", "on his shoes", "his race shoes never showed up", None, "led"))
    # 2028
    O(a("the olympic standard for", PART["T2"]) - 0.1, 5.4, ("board", "LA 2028 · marathon entry standard", [("Standard", "2:05:00", "", 0),
                                   ("Yaseen Abdalla · Sudan", "2:03:30", "−1:30", 1)], ""))
    # 3
    O(a("the whole thing barely", PART[3]) - 0.1, 3.4, ("number", "73 m", "total climb · 42.2 km", "start and finish near sea level", None, "led"))
    O(a("the course record", PART[3]) - 0.1, 5.0, ("board", "Valencia winners", [("2022 · Kiptum", "2:01:53", "", 0), ("2023 · Lemma", "2:01:48", "course record", 0),
                                              ("2024 · Sawe", "2:02:05", "", 0), ("2025 · Korir", "2:02:24", "", 0)], ""))
    # 4
    O(a("the old record was", PART[4]) + 0.2, 3.4, ("number", "2:11:41", "the old Sudan record", "his own · 33rd, Paris 2024", None, "led"))
    O(a("he took eight minutes", PART[4]) - 0.1, 3.4, ("number", "2:03:30", "new Sudan record", "8:11 faster", None, "green"))
    O(a("second place in one", PART[4]) - 0.1, a("thats a real story", PART[4]) - a("second place in one", PART[4]) + 0.4,
      ("board", "What 2:03:30 got him", [("2nd · Valencia Marathon", "2:03:30", "", 1), ("Sudan record", "-8:11", "", 1), ("Prize money", "€48,000", "", 0)], ""))
    # 5
    t0 = a("cuz go look at", PART[5]) + 0.2
    O(t0, a("the record in the bio", PART[5]) - t0 + 3.5, ("post", "Yaseen Abdalla", "@yaseenaabdalla", BIO, "Instagram bio · Dec 2026", 'DM "READY" for 1:1 Coaching', ""))
    # 6
    O(a("the american record talk", PART[6]) - 0.1, 3.0, ("wipe", ["American record talk", "= top of the funnel."], ""))
    O(a("and his whole pitch", PART[6]) + 0.2, 6.4, ("quote", "Programs trusted by athletes who rose from JV to the world stage.", "Run Plus Coaching homepage"))
    t0 = a("his website even", PART[6]) + 0.2
    O(t0, a("so now you selling", PART[6]) - t0 + 0.2, ("post", "Run Plus Coaching", "runpluscoaching.com/about", "2024 Paris Olympic Finalist — Marathon",
                                                        "his coaching site", None, "", "Olympic Finalist", "no heats · finished 33rd"))
    O(a("so now you selling", PART[6]) + 0.2, 3.6, ("wipe", ["A record he don't hold.", "A final he ain't make."], "", "c", 104, "red"))
    # 7
    O(a("on the clock", PART[7]) - 0.1, 3.4, ("number", "2:03:30", "fastest marathon ever by a US citizen", "on the clock", None, "green"))
    O(a("faster than counterman", PART[7]) - 0.1, 3.4, ("board", "Marathon", [("Yaseen Abdalla · runs for Sudan", "2:03:30", "Valencia", 1),
                                                   ("Conner Mantz · American record", "2:04:43", "Chicago 2025", 0)], ""))
    t0 = a("but the rules say", PART[7]) + 0.2
    O(t0, a("his words", PART[7]) - t0 + 0.6, ("tally", "What it is · What it ain't", [("American record", "Rule 261: must be eligible to run for the US", 0.4),
                                                  ("Fastest American ever", "2:03:30 · Sudanese record", 2.6)], ""))
    # 8
    O(a("he dont need it", PART[8]) - 0.1, 2.4, ("wipe", ["He don't need it."], "", "c", 130))
    O(a("20330 for sudan", PART[8]) - 0.1, 4.0, ("number", "2:03:30", "Sudan", "2nd · Valencia · national record by 8 minutes", None, "green"))
    t0 = a("put that in the bio", PART[8]) + 0.1
    O(t0, 8.0, ("post", "Yaseen Abdalla", "@yaseenaabdalla", BIO, "Instagram bio · edited", None, "", "Half Marathon American Record (59:12)", "2:03:30 · Sudanese record"))
    # sound design: rain and street under race day
    AMB(0.0, a("this man been on", PART[1]), "amb_rain", 0.20)
    AMB(PART[2] - 0.3, PART[3] - 0.3, "amb_rain", 0.18)
    AMB(PART[2] - 0.3, PART[3] - 0.3, "amb_street", 0.10)
    AMB(PART[4] - 0.2, a("so why he keep", PART[5]) - 0.3, "amb_rain", 0.14)
    AMB(a("20330 for sudan", PART[8]) - 0.3, PART[8] + 40, "amb_rain", 0.16)
    SFX(a("he ran 20330", PART[1]) - 0.2, "sub_a", 0.30)
    SFX(a("nineteen seconds behind the", PART["2b2"]) - 0.6, "riser", 0.18)
    AMB(PART["2b2"] - 0.3, PART["D1"] - 0.3, "amb_rain", 0.18)
    AMB(PART["D3"] - 0.3, PART[3] - 0.3, "amb_rain", 0.16)
    AMB(PART["T1"] + 9.0, PART["T2"] - 0.3, "amb_rain", 0.14)
    SFX(a("put that in the bio", PART[8]) + 2.6, "strike", 0.30)
