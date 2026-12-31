"""EDL for the Gabby Thomas "fall off" video (6 Dec 2026). Stance (user): it's over for her. Identity: tools/tarnish.py
(TARNISH: gilt that tarnishes; Instrument Serif + Space Grotesk; ivory paper post cards). VO: Erin Brown Real clone, vo_gt.mp3.
Score M1-M6 (fresh). Footage rules: no NBC/Peacock (usatf23, gst_philly, nbcnews dropped; the heckler's own upload re-plays the
Peacock GST broadcast after 1:35, so past that it is audio only over other B-roll), no Olympic broadcast (Paris = photographers'
stills), no Diamond League (TrackZone 140-158), no USATF/NBC (TrackZone 312-335), TrackZone's AI narration never heard."""

TZ, PF, PR, LS, TR, MOC, LR, CA, CU, HK, GMA = ("ult_trackzone", "paris_fan", "paris_reup", "lonestar_fan", "texrel22",
                                                "moc_after_ult", "letsrun_ult", "citius_achilles", "citius_ult", "heckler_own", "gma")
TAGS = {TZ: "TrackZone TV", PF: "Track Sports Ent · Paris 2024 photos", PR: "Track Sports Ent · Paris 2024 photos",
        LS: "Archive Media · fan video, Lone Star GP 2026", TR: "Peter Lloyd World · Texas Relays 2022",
        MOC: "Making Of Champs · Sept 2026", LR: "LetsRun.com · Sept 2026", CU: "CITIUS Mag · Sept 2026",
        CA: "CITIUS Mag · USATF Championships 2025", HK: "Mr. 100K A Day · YouTube, 2025", GMA: "Good Morning America · ABC, 2025"}
TZC = "crop=iw*0.9:ih*0.9:0:ih*0.1"            # TrackZone: their logo top-right
PFC = "crop=iw*0.86:ih*0.86:iw*0.14:ih*0.14"   # Track Sports Ent watermark top-left
CROPS_ = {TZ: TZC, PF: PFC, PR: PFC}

PRE_SB = (MOC, 59.62, 65.14, TAGS[MOC],
          dict(vsrc=TZ, vss=17.0, quote="Obviously, Melissa ran an incredible time, so sometimes you just have to accept that.",
               who="Gabby Thomas, after the Ultimate 200, Sept 2026"))

GT = ("Gabby Thomas", "3x Olympic gold · Paris 2024")
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("and its been going downhill", 7), LR, 31.0, 47.3, TAGS[LR], dict(subs=1, name=GT + ("LetsRun.com, after the Ultimate final",))),
    (("then she pulled out of worlds", 7), CA, 6.4, 12.4, TAGS[CA], dict(subs=1, name=("Gabby Thomas", "3rd at USAs by 0.001", "CITIUS Mag, 2025"))),
    (("the olympic champ already", 7), MOC, 248.5, 263.0, TAGS[MOC], dict(subs=1)),
    (("but gabby had three missed", 8), MOC, 112.4, 131.0, TAGS[MOC],
     dict(subs=1, subfix=[("Instagram story", "Instagram story")], name=("Gabby Thomas", "asked about MJW's coach", "Making Of Champs, Sept 2026"))),
    (("that day he was riding", 12), HK, 63.09, 70.53, TAGS[HK], dict(raw=1, subs=1, subfix=[("Going down Gabby", "You're going down, Gabby")],
     name=("Mr. 100K A Day", "his own video, Grand Slam Track", "start line, women's 100"))),
    (("and the whole internet", 12), GMA, 69.1, 86.6, TAGS[GMA], dict(subs=1)),
    (("he came out and said", 13), HK, 180.4, 193.6, TAGS[HK],
     dict(raw=1, vsrc=HK, vss=20.0, subfix=[("star line", "start line"), ("booth", "boo"), ("I booed", "boo")],
          quote="I talk to all the fans, talk to the athletes... boo the ones that I want to boo.", who="Mr. 100K A Day, his own video")),
    (("and honestly i believe", 13), HK, 113.2, 126.0, TAGS[HK],
     dict(raw=1, vsrc=GMA, vss=40.0, subfix=[("Thomas is lies", "Thomas's lies"), ("Have been", "have been")],
          quote="Saying that I followed her around the stadium... that I harassed her... all lies.", who="Mr. 100K A Day, his own video")),
    (("i really feel like she took", 13), HK, 201.7, 209.6, TAGS[HK],
     dict(raw=1, vsrc=HK, vss=40.0, quote="She said, \"You're just a heckler.\" She laughed, smiled and kept walking.", who="Mr. 100K A Day, his own video")),
]

BW = dict(bw=1); BL = dict(blur=1); SL = dict(slow=0.55)
BEATS = {  # part: [(phrase, src, ss, opts)]; each shot runs until the next beat
    1: [("gabby thomas went", PF, 0.5, {}), ("getting ran down", TZ, 14.0, {}), ("like she was standing", TZ, 18.0, SL),
        ("that race told", TZ, 136.0, {}), ("21 47", TZ, 160.0, SL), ("and gabby 3 tenths", TZ, 168.0, SL),
        ("the olympic champ", PF, 41.0, BW), ("i aint gonna hold", MOC, 20.0, {}), ("a hater for it", PF, 63.6, BW),
        ("but the clock", TZ, 23.0, {}), ("best times all came", LS, 48.0, {}), ("gold came in a race", PF, 27.0, {}),
        ("and every time somebody real", TZ, 164.0, SL), ("she getting exposed", TZ, 40.0, BW),
        ("so imma break down", PF, 100.0, BW), ("from the gold", PR, 52.2, {})],
    2: [("start with the gold", PR, 47.0, {}), ("she won the 200", PF, 22.7, SL), ("goals", PR, 10.4, {}),
        ("everybody calling her", PR, 26.1, {}), ("but look at who", PF, 45.4, BW), ("sharika jackson", PF, 27.0, BW),
        ("elaine thompson", PF, 31.8, BW), ("shellyann only", PF, 36.4, BW), ("melissa jefferson aint", TZ, 1.5, BW),
        ("and christina boma", PF, 50.0, BW), ("thats five of the baddest", PF, 54.5, SL)],
    3: [("now imma be fair", PR, 41.7, {}), ("and she wasnt hurt", PF, 100.0, {}), ("gabby beat her", PF, 104.0, {}), ("thats a real win", PF, 54.5, {}),
        ("look at the time", PF, 45.4, SL), ("ran faster than that", PF, 9.0, BW), ("so the biggest race", PF, 13.6, SL),
        ("with the field cleared", PF, 27.2, BW), ("that aint no legend", PR, 36.5, BW), ("in the right place", PR, 31.3, {})],
    4: [("and thats the part nobody", PF, 0.0, BW), ("her fastest 200 ever", TZ, 301.0, BL), ("second fastest", PF, 59.0, BL), ("her olympic trials", TZ, 40.0, BL), ("now take her anywhere", TZ, 130.0, {}),
        ("world champs", TZ, 76.0, {}), ("olympics 2183", PF, 50.0, BW), ("even this summer", TZ, 124.0, {}),
        ("julien alfred beat her", PR, 44.0, {})],
    5: [("now people gonna say", LS, 0.0, {}), ("june 2026", LS, 6.6, {}), ("brand new meet", LS, 13.3, {}),
        ("and to be fair", LS, 46.4, {}), ("but usa track", LS, 62.0, {}), ("thats day words", LS, 26.5, BW),
        ("and this aint the first", LS, 36.5, BW),
        ("back in 2022", TR, 425.0, {}), ("illegal dont count", TR, 440.0, BW), ("so her big world", LS, 50.0, {}),
        ("and im sorry", LS, 23.2, BW), ("aint nothing she ran", LS, 40.0, BW)],
    6: [("cuz look what happened", TZ, 215.0, {}), ("the ultimate championship", TZ, 23.0, {}), ("the big money", TZ, 27.0, {}),
        ("gabby actually beat", TZ, 118.0, {}), ("then the final", TZ, 70.0, SL), ("melissa run 2147", TZ, 14.0, {}),
        ("fourth fastest", TZ, 18.0, SL), ("and gabby 2177", TZ, 40.0, {}), ("second three tenths", TZ, 168.0, dict(slow=0.45, bw=1)),
        ("and the only reason", TZ, 76.0, SL), ("that wasnt a comeback", TZ, 136.0, {}), ("that was a beat", TZ, 100.0, {})],
    7: [("and its been going downhill", PF, 0.0, BW), ("2025 her achilles", CA, 30.0, {}), ("she ran grand slam", HK, 2.0, {}),
        ("and now that league", GMA, 40.0, BW), ("at nationals", CA, 80.0, {}), ("then she pulled out", CA, 120.0, BW),
        ("this year she skipped", CU, 20.0, BW), ("and now she out here", MOC, 230.0, {}), ("getting married", CU, 60.0, {})],
    8: [("and online man", MOC, 100.0, BW), ("last year she posted", MOC, 140.0, {}), ("and everybody felt like", TZ, 1.5, {}),
        ("but gabby had", CU, 150.0, BW), ("got provisionally", PF, 9.0, BL), ("then she get on tiktok", LR, 180.0, {}),
        ("so you can ignore", LR, 190.0, BW), ("come on", MOC, 160.0, {})],
    9: [("and since everybody", PF, 0.0, BL), ("before the olympics", PR, 10.4, BL), ("i said what i said", PF, 50.0, BL), ("she won three", PF, 4.5, BL),
        ("but then that same", PR, 52.2, BL), ("i aint never cussed", PF, 36.4, BW), ("blocked", PF, 63.6, BL)],
    10: [("january 2025", MOC, 30.0, BL), ("and she came in my", MOC, 50.0, BL), ("so i wished her", PR, 36.5, BL),
         ("and then in may", CU, 120.0, BL), ("so she say im obsessed", MOC, 90.0, BW)],
    11: [("and it keep going", CU, 200.0, BL), ("so even when", MOC, 180.0, BW), ("then in august", CU, 240.0, BL),
         ("i wasnt even in the", LR, 250.0, BW), ("anything i got to say", MOC, 200.0, BW), ("and when that didnt", LR, 280.0, BL),
         ("the olympic champ quit", PF, 50.0, BW)],
    12: [("and this the one", HK, 10.0, BW), ("grand slam track may", GMA, 36.9, {}), ("theres a dude online", HK, 20.0, {}),
         ("he had to start line", HK, 40.0, {}), ("that day he was riding", HK, 50.0, {}), ("now he said some foul", HK, 30.0, BW),
         ("but people gabby did", GMA, 64.6, {}), ("made it sound like", GMA, 46.0, BW), ("the league opened", GMA, 9.3, {}),
         ("fanduel banned him", GMA, 0.5, {})],
    13: [("the man was heckling", HK, 76.0, {}), ("that's what he do", HK, 5.0, {}), ("he came out and said", HK, 30.0, BW),
         ("and honestly i believe", HK, 55.0, {}), ("he heckled her at", HK, 60.0, BW), ("she lost the race", GMA, 50.0, BW),
         ("i really feel like she took", HK, 85.0, BW), ("and made herself", GMA, 27.7, BW)],
    14: [("thats how it always", MOC, 150.0, BW), ("a fan yells", HK, 70.0, BW), ("somebody talk about her times", LS, 50.0, BW),
         ("i talk about her races", PF, 41.0, BW), ("every time somebody bring", CU, 100.0, BW), ("something dont go", MOC, 120.0, BW)],
    15: [("so heres the truth", PF, 63.6, BW), ("olympics with the best", PF, 27.0, BW), ("her best times live", LS, 50.0, BW),
         ("time a real sprinter", TZ, 168.0, SL), ("melissa the best", TZ, 27.0, {}), ("julian alfred running", PR, 44.0, {}),
         ("and gabby out here", TZ, 40.0, BW), ("the fall off already", PF, 41.0, dict(slow=0.5, bw=1))],
}

FAST = [("Eugene · USAs 2023", "21.60", "Eugene", 1), ("Eugene · Trials 2021", "21.61", "Eugene", 1),
        ("Eugene · Trials 2024", "21.78", "Eugene", 1)]
AWAY = [("Worlds · Budapest 2023", "21.81", "", -1), ("Olympic final · Paris", "21.83", "", -1),
        ("London · July 2026", "21.81", "2nd to Alfred", -1)]


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if (p == 1 and i == 0) else a(ph, PART[p] - 0.5) - 0.12
            o = dict(o)
            if i == 0 and p > 1 and p not in (2, 3): o.setdefault("tr", "leak")
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    for n, (p, nm) in enumerate(((2, "The Gold"), (4, "Home Track"), (5, "Texas Wind"), (6, "The Ultimate"), (7, "Downhill"),
                                 (8, "The Hypocrite"), (9, "Me and Gabby"), (12, "The Heckler"), (15, "The Verdict"))):
        chapter(PART[p] + 0.2, ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")[n], nm)
    # 1
    O(a("gabby thomas went", 0) + 0.3, 3.6, ("iname", "Gabby Thomas", "3x Olympic gold · Paris 2024", "Harvard · Texas"))
    O(a("21 47", PART[1]) - 0.1, 2.8, ("number", "21.47", "Melissa Jefferson-Wooden", "4th fastest 200 ever · Sept 2026"))
    O(a("and gabby 3 tenths", PART[1]) + 0.3, 2.8, ("number", "21.77", "Gabby Thomas", "0.30 back", None, "fall"))
    O(a("but the clock", PART[1]) - 0.1, 2.4, ("wipe", ["The clock ain't no hater."], ""))
    # 2
    t0 = a("sharika jackson", PART[2]) - 0.2; t1 = a("thats five of the baddest", PART[2]) - 0.1
    rows = [("Shericka Jackson", "21.41 PB · hurt, DNS", 0.3), ("Elaine Thompson-Herah", "Achilles · no team", a("elaine", t0) - t0),
            ("Shelly-Ann Fraser-Pryce", "100 only", a("shellyann", t0) - t0),
            ("Melissa Jefferson", "didn't run the 200", a("melissa jefferson", t0) - t0),
            ("Christine Mboma", "not allowed to run", a("christina boma", t0) - t0)]
    O(t0, t1 - t0 + 0.3, ("tally", "Not in the Paris 200 final", rows, ""))
    O(t1 + 0.1, 3.2, ("wipe", ["Five of the best.", "Zero in the race."], "", "c", 110, "tarnish"))
    # 3
    O(a("gabby beat her", PART[3]) + 0.2, 3.4, ("board", "Paris 200 final", [("Gabby Thomas", "21.83", "gold", 1), ("Julien Alfred", "22.08", "silver", 0)], "wind -0.6"))
    O(a("2183", PART[3]) - 0.1, 2.6, ("number", "21.83", "Olympic final", "slower than her own trials. twice.", None, "fall"))
    O(a("ran faster than that", PART[3]) + 0.4, 4.2, ("board", "Faster at home", [("Trials 2021 · Eugene", "21.61", "", 1), ("Trials 2024 · Eugene", "21.78", "", 1), ("Olympic final · Paris", "21.83", "", -1)], ""))
    O(a("that aint no legend", PART[3]) - 0.1, 3.0, ("wipe", ["Right place.", "Right time."], "", "c", 120, "tarnish"))
    # 4
    O(a("her fastest 200 ever", PART[4]) - 0.1, a("now take her", PART[4]) - a("her fastest 200 ever", PART[4]) - 0.2,
      ("board", "Her fastest 200s", FAST, "one track"))
    O(a("and she cant get under", PART[4]) - 0.1, a("julien alfred beat", PART[4]) - a("and she cant get under", PART[4]) + 2.0,
      ("board", "Everywhere else", AWAY, "never under 21.8"))
    # 5
    O(a("june 2026", PART[5]) + 0.2, 3.0, ("date", "June 6, 2026", "Lone Star Grand Prix · Texas A&M · year one"))
    O(a("plus 0 7", PART[5]) - 0.1, 2.6, ("number", "+0.7", "wind · legal", "21.70 world lead"))
    O(a("but usa track", PART[5]) + 0.3, 4.4, ("quote", "Hot and humid conditions and a friendly tailwind.", "USATF's own recap, June 2026"))
    O(a("2169", PART[5]) - 0.1, 3.4, ("number", "21.69w", "Texas Relays · March 2022", "wind +3.1 · doesn't count", None, "tarnish"))
    O(a("illegal dont count", PART[5]) - 0.1, 2.4, ("stamp", "Wind-aided", "+3.1 · not legal"))
    O(a("i dont trust that", PART[5]) - 0.1, 3.0, ("wipe", ["I don't trust that time."], "", "c", 110, "tarnish"))
    # 6
    O(a("the ultimate championship", PART[6]) + 0.2, 3.2, ("date", "September 2026", "Ultimate Championship · women's 200"))
    O(a("melissa run 2147", PART[6]) + 0.4, 3.0, ("number", "21.47", "Melissa Jefferson-Wooden", "0.13 off the world record"))
    O(a("and gabby 2177", PART[6]) + 0.2, 4.6, ("board", "Ultimate Championship · 200 final", [("Melissa Jefferson-Wooden", "21.47", "1st", 1), ("Gabby Thomas", "21.77", "2nd", -1)], "three tenths"))
    O(a("that was a beat", PART[6]) - 0.1, 3.4, ("wipe", ["Not a comeback.", "A beatdown."], "", "c", 120, "tarnish"))
    # 7
    O(a("2025 her achilles", PART[7]) - 0.1, 2.8, ("date", "May 2025", "Achilles"))
    O(a("and now that league", PART[7]) - 0.1, 3.0, ("stamp", "Bankrupt", "Grand Slam Track · owes athletes millions"))
    O(a("by 1000th", PART[7]) - 0.1, 2.8, ("number", "0.001", "3rd at USAs · 2025", "", None, "tarnish"))
    O(a("the statement said", PART[7]) - 0.1, 2.9, ("quote", "It's OK to be human and take care of myself.", "Gabby Thomas, pulling out of Worlds, Sept 2025"))
    O(a("this year she skipped", PART[7]) + 0.3, 2.6, ("stamp", "Skipped", "US nationals · 2026"))
    O(a("one foot out", PART[7]) - 0.4, 2.8, ("wipe", ["One foot out the door."], "", "c", 110, "tarnish"))
    # 8
    O(a("last year she posted", PART[8]) + 0.2, 4.6, ("quote", "Coaches known for doping should be banned for life. Athletes who train under them are complicit.", "Gabby Thomas, Instagram, Aug 2025 (paraphrased)"))
    O(a("but gabby had", PART[8]) + 0.3, 4.0, ("board", "Her whereabouts record", [("2018-19", "3", "missed tests", -1), ("May 2020", "Suspended", "provisional", -1), ("Cleared", "1 miss", "couldn't be established", 0)], ""))
    O(a("then she get on tiktok", PART[8]) + 0.3, 3.6, ("quote", "I was never banned.", "Gabby Thomas, TikTok, Aug 2025 · admitted ignoring the emails"))
    # 9: the receipts
    O(a("she won three", PART[9]) + 1.0, 5.0, ("post", "Gabby Thomas", "@itsgabbyt", "I meant to come back to this I almost forgot 😂 🥇🥇🥇", "Aug 2024", "come back to this", "under my pre-Paris post"))
    O(a("but then that same", PART[9]) + 0.4, 4.6, ("post", "The Erin Brown", "@TheErinBrown", "Damn what Gabby Thomas block me on Instagram for", "Aug 2024", "block me", ""))
    O(a("blocked", PART[9] + 28) - 0.1, 2.0, ("stamp", "Blocked", "Instagram · Aug 2024"))
    # 10
    O(a("and she came in my", PART[10]) + 0.3, 5.4, ("post", "Gabby Thomas", "@itsgabbyt", "Atp you seem a little too obsessed with me …weirdo.", "Jan 2025", "too obsessed with me", ""))
    O(a("and then in may", PART[10]) + 0.3, 3.4, ("quote", "Hating is just confused admiration.", "Vernon Norwood, May 2025"))
    O(a("talking about i must love", PART[10]) - 0.2, 4.4, ("post", "Gabby Thomas", "@itsgabbyt", "awww @TheErinBrown must love me", "May 2025", "must love me", "under Vernon Norwood's post"))
    # 11
    O(a("she said the person", PART[11]) - 0.2, 5.2, ("post", "Gabby Thomas", "@itsgabbyt", "Unfortunately you are exhibit B. At least Erin uses his real name when he comes under my posts.", "July 2026", "At least Erin uses his real name", ""))
    O(a("screenshot saying", PART[11]) - 0.2, 3.4, ("post", "Gabby Thomas", "@itsgabbyt", "Erin made a burner acct", "Aug 2026", "burner acct", ""))
    O(a("retiring her phone", PART[11]) - 0.4, 4.4, ("post", "Gabby Thomas", "@itsgabbyt", "Y'all I'm sorry sometimes I just can't help myself but I'm officially retiring my phone now (on this app) 😂", "Aug 2026", "retiring my phone", ""))
    O(a("and the news wrote", PART[11]) - 0.1, 3.0, ("headline", "EssentiallySports · Yahoo Sports", "Gabby Thomas has had enough of the X drama.", "Aug 6, 2026"))
    # 12
    O(a("grand slam track may", PART[12]) + 0.3, 3.0, ("date", "Grand Slam Track", "Philadelphia · May 31, 2025 · women's 100"))
    O(a("theres a dude online", PART[12]) + 0.6, 3.2, ("iname", "Mr. 100K A Day", "sports bettor · heckler", "posts every meet"))
    O(a("calling her a choke artist", PART[12]) - 0.1, 2.4, ("stamp", "Choke artist", "his words at the start line"))
    O(a("but people gabby did", PART[12]) + 0.6, 6.0, ("post", "Gabby Thomas", "@itsgabbyt", "This grown man followed me around the track as I took pictures and signed autographs for fans (mostly children) shouting personal insults - anybody who enables him online is gross", "June 2025", "followed me around the track", ""))
    O(a("fanduel banned him", PART[12]) - 0.1, 2.6, ("stamp", "Banned", "FanDuel"))
    # 13
    O(a("that's what he do", PART[13]) - 0.1, 3.2, ("board", "His start-line videos", [("Women's 100", "Gabby", "booed", 0), ("Men's 100", "Kenny Bednarek", "same treatment", 0)], "he heckles everybody"))
    O(a("took a heckler", PART[13]) - 0.1, 4.2, ("wipe", ["A heckler.", "A stalker.", "A victim."], "", "c", 110, "tarnish"))
    O(a("thats the gabby thomas playbook", PART[13]) - 0.1, 2.6, ("stamp", "The playbook", ""))
    # 14
    O(a("a fan yells", PART[14]) - 0.1, 15.0, ("board", "The pattern", [("A fan yells", "weirdo", "", -1), ("Talk about her times", "harassment", "", -1), ("Talk about her races", "obsessed", "", -1), ("Bring up facts", "bullying", "", -1)], "always somebody else's fault"))
    # 15
    O(a("julian alfred running", PART[15]) - 0.1, 3.4, ("board", "2026", [("Melissa Jefferson-Wooden", "21.47", "", 1), ("Julien Alfred", "21.51", "", 1), ("Gabby Thomas", "21.77", "", -1)], ""))
    O(a("its over", PART[15] + 20) - 0.2, 4.0, ("wipe", ["It's over."], "", "c", 140, "tarnish"))
    # sound design
    AMB(a("getting ran down", PART[1]), a("the olympic champ", PART[1]), "amb_stadium", 0.15)
    AMB(a("now people gonna say", PART[5]) - 0.2, PART[6] - 0.3, "amb_meet", 0.13)
    AMB(a("cuz look what happened", PART[6]), PART[7] - 0.4, "amb_stadium", 0.14)
    AMB(a("and this the one", PART[12]) - 0.2, PART[14] - 0.4, "amb_meet", 0.10)
    SFX(a("melissa run 2147", PART[6]) - 0.5, "gun", 0.28)
    SFX(a("and gabby 2177", PART[6]) - 1.2, "piano", 0.26)
    SFX(a("this year she skipped", PART[7]) - 1.0, "sub_a", 0.30)
    SFX(a("she won three", PART[9]) + 0.6, "shimmer", 0.24)
    SFX(a("took a heckler", PART[13]) - 1.8, "riser", 0.20)
    SFX(a("its over", PART[15] + 20) - 0.4, "sub_a", 0.34)
