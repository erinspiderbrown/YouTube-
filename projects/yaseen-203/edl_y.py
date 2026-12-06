"""EDL for the Yaseen Abdalla 2:03:30 Valencia video (6 Dec 2026). Angle (user): he went out, competed and ran 2:03 like
the fans expected, on the flattest, fastest course, for Sudan, so he don't need the "American record" talk to sell coaching.
Identity: tools/splits.py (SPLITS: race timing, thermal slips, Sudan green). VO: Erin Brown Real clone, vo_y.mp3.
Footage rules: no NBC / Olympic / Diamond League / Flo / RunnerSpace. Race day = fan phones, ALS Sport Shop reels
(their text cropped off), Valencia Noticias local news, Alaquas TV fan clip (logo cropped). No race broadcast."""

NEWS, ALQ, START, READY, KM13, KM26, FAN4, FAN20, R1, R2 = ("vm26_news_vn", "vm26_alaquas", "vm26_start_men", "vm26_elite_ready",
    "vm26_lead_km13", "vm26_lead_km26", "vm26_lead_4k_fan", "vm26_lead_20k_fan", "ig_reel_1", "ig_reel_2")
AFT, HALF, TRD, X2K, BITR, BRK, CC, QA, RE, HFAN = ("valencia_aftermovie25", "yas_half_vlog", "yas_treadmill_ar", "yas_10x2k", "yas_bitr",
    "yas_broke_ar", "yas_coffeeclub", "yas_howbroke_qa", "yas_running_effect", "valencia_half_fan")
TAGS = {NEWS: "Valencia Noticias · Dec 6, 2026", ALQ: "ATV Alaquàs · fan video, Dec 6, 2026",
        START: "ALS Sport Shop · Dec 6, 2026", READY: "ALS Sport Shop · Dec 6, 2026", KM13: "ALS Sport Shop · km 13",
        KM26: "ALS Sport Shop · km 26", FAN4: "US Expat in Spain · fan video", FAN20: "fan video · Valencia, Dec 6",
        R1: "fan video · Instagram", R2: "fan video · Instagram", AFT: "Maratón Valencia · 2025 film", HFAN: "fan video · Valencia",
        HALF: "Yaseen Abdalla · YouTube, Valencia Half", TRD: "Yaseen Abdalla · YouTube", X2K: "Yaseen Abdalla · YouTube",
        BITR: "Believe in the Run · Nov 2026", BRK: "Yaseen Abdalla · YouTube", CC: "COFFEECLUB · Dec 2026",
        QA: "Yaseen Abdalla · YouTube, Nov 2026", RE: "The Running Effect Podcast · Nov 2026"}
ALSC = "crop=iw:ih*0.40:0:ih*0.22"     # ALS reels: keep the street band between their top label and their captions
CAP = "crop=iw:ih*0.86:0:0"            # his vlogs: burned-in captions at the bottom
CROPS_ = {START: ALSC, READY: ALSC, KM13: ALSC, KM26: ALSC, ALQ: "crop=iw:ih*0.88:0:ih*0.12",
          HALF: CAP, BRK: CAP, TRD: "crop=iw:ih*0.8:0:0", X2K: "crop=iw:ih*0.78:0:0", AFT: "crop=iw:ih*0.86:0:0"}
LAND = {START, READY, KM13, KM26}      # vertical sources that are landscape after their crop

# cold open: his own words before Valencia, over his treadmill footage
PRE_SB = (QA, 337.95, 354.45, TAGS[QA], dict(vsrc=TRD, vss=130.0, quote="All I really care about is going under the American record... I think I'm probably in around 2:03 flat shape.",
                                           who="Yaseen Abdalla, a month before Valencia"))

YA = ("Yaseen Abdalla", "Sudan · 59:12 half")
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("the calculator off his", 1), X2K, 25.6, 32.3, TAGS[X2K], dict(subs=1, crop=CROPS_[X2K], name=("Yaseen Abdalla", "his own channel", "marathon workout"))),
    (("now lets be real", 3), HALF, 746.1, 751.2, TAGS[HALF], dict(subs=1, crop=CAP)),
    (("so why he keep reaching", 5), HALF, 725.0, 729.1, TAGS[HALF], dict(subs=1, crop=CAP)),
    (("thats the hustle", 5), BRK, 21.0, 27.8, TAGS[BRK], dict(subs=1, crop=CAP, subfix=[("59 12", "59:12")])),
    (("he said it himself", 6), CC, 1957.1, 1989.5, TAGS[CC],
     dict(subs=1, name=("Yaseen Abdalla", "on his coaching business", "COFFEECLUB podcast, Dec 2026"))),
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
        ("30k still at", KM26, 8.5, {}), ("in the rain in", FAN20, 11.5, {}), ("where it aint rain", READY, 2.0, {}),
        ("tesfederiba ended up", ALQ, 0.0, {}), ("but yaseen held", NEWS, 37.5, {}), ("thats a grown man", R2, 5.5, SL),
        ("he competed", R2, 9.5, SL)],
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
    for n, (p, km, nm) in enumerate(((3, "0", "The Course"), (4, "21", "For Sudan"), (5, "30", "The Bio"), (7, "40", "The Record"), (8, "42.2", "The Clock"))):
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
    O(a("but yaseen held", PART[2]) + 0.2, 4.6, ("board", "Valencia Marathon · Dec 6, 2026", [("1  Tesfaye Deriba  ETH", "2:03:11", "", 0),
                                                ("2  Yaseen Abdalla  SUD", "2:03:30", "", 1), ("3  Nibret Melak  ETH", "2:03:40", "", 0)], "in the rain"))
    O(a("he competed", PART[2]) - 0.1, 2.6, ("wipe", ["He competed."], "", "c", 120))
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
    SFX(a("but yaseen held", PART[2]) - 0.6, "riser", 0.18)
    SFX(a("put that in the bio", PART[8]) + 2.6, "strike", 0.30)
