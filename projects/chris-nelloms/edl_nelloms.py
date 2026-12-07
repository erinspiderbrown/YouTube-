"""EDL for "What Happened To Chris Nelloms?" (7 Dec 2026). Structure "Two Clocks": cold open on the 1990 ESPN call
("Chris Nellum, remember that name?"), answered by the Ohio prison record (inmate A372261, 2039); then the rise, the shooting,
the comeback (NCAA, WUG, Zurich 20.23), the arrest and verdict, the other clock. Identity: nl_kinds.py.
Footage: user approved all the 1990s archive (ESPN Keebler 1990 / Sunkist 1991, WUG 1993, CBS Penn Relays 1996) as short clips;
fan videos of the Ohio state meets. ncaa92 (NCAA broadcast) never used; sunkist91 125-158 s is an NBA ticker (banned in build).
No footage exists of the shooting, the hospital, the court or the prison: four AI-generated atmosphere clips (no people), tagged as such.
Victim never named; conviction stated plainly, no graphic detail."""

KEE, KEE4, SUN, WUG, PENN = "k90_200", "k90_400", "sunkist91", "wug93", "penn96"
O87, O88, O89, HOLD = "oh87", "oh88", "oh89", "hold"
PARK, ER, COURT, PRISON = "ai_park", "ai_er", "ai_court", "ai_prison"
TAGS = {KEE: "ESPN · Keebler International, 1990", KEE4: "ESPN · Keebler International, 1990", SUN: "ESPN · Sunkist Invitational, Jan 1991",
        WUG: "World University Games, Buffalo · July 1993", PENN: "CBS Sports · Penn Relays, April 1996",
        O87: "fan video · Ohio state meet", O88: "fan video · Ohio state meet", O89: "fan video · Ohio state meet", HOLD: "",
        PARK: "illustration · AI-generated", ER: "illustration · AI-generated", COURT: "illustration · AI-generated", PRISON: "illustration · AI-generated"}
CROPS_ = {}
LAND = set()

# cold open: ESPN 1990 Keebler 200 m call, ending on "Chris Nellum, remember that name?"
PRE_SB = (KEE, 38.6, 60.3, TAGS[KEE], dict(subs=1))

CN = "Chris Nelloms"
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("senior year", "3a"), O88, 40.0, 47.5, TAGS[O88], dict(raw=1, lb=1)),                      # crowd + PA as the field comes round
    (("that same summer", "5a"), KEE4, 36.95, 65.35, TAGS[KEE4], dict(raw=1, subs=1)),          # "so much fun to watch ... total control"
    (("that same summer", "5a"), KEE4, 73.2, 78.35, TAGS[KEE4], dict(raw=1, subs=1)),           # "by about 10 yards"
    (("that same summer", "5a"), KEE4, 144.85, 149.6, TAGS[KEE4], dict(raw=1, subs=1, name=(CN, "Dunbar High School", "ESPN · June 1990"))),
    (("so everybody already", "5b"), SUN, 99.6, 109.6, TAGS[SUN], dict(raw=1, subs=1)),        # "most decorated junior athlete ever"
    (("went to ohio state", "6a"), KEE, 95.75, 106.3, TAGS[KEE], dict(raw=1, subs=1, name=(CN, "age 18", "ESPN · June 1990"))),
    (("and by 1992", "6a"), SUN, 25.35, 35.1, TAGS[SUN], dict(raw=1, subs=1, name=(CN, "Ohio State freshman", "ESPN · January 1991"))),
    (("and by 1992", "6a"), SUN, 184.95, 192.2, TAGS[SUN], dict(raw=1, subs=1)),               # "Antonio McKay beating the upstart"
    (("that summer he wore", "10"), WUG, 73.55, 78.85, TAGS[WUG], dict(raw=1, subs=1)),       # "feels lucky to be alive"
    (("less than 3 weeks", "11a"), WUG, 137.1, 149.85, TAGS[WUG], dict(raw=1, subs=1)),       # "runs with such inspiration after all he's been through"
    (("and at the olympic", "12b"), PENN, 27.2, 31.3, TAGS[PENN], dict(raw=1, subs=1)),       # PA: "Chris Nellums and Alvin's brother Calvin on the anchor"
    (("his daddy stood", "15a"), HOLD, 0.0, 7.0, "", dict(raw=1, vsrc=COURT, vss=0.0, bw=1, quote="It's a bitter pill to swallow when one of the chosen such as you falls so low.", who="Judge John W. Kessler · sentencing, Feb 12, 1999", qtone="red")),
    (("prison wouldnt even", "15b"), HOLD, 0.0, 6.5, "", dict(raw=1, vsrc=WUG, vss=44.0, bw=1, slow=0.6, quote="I hate that my career was taken away from me in my prime. I was 27 years old.", who="Chris Nelloms · Dayton Daily News, 2006", qtone="red")),
    (("END", "17b"), KEE, 58.3, 60.3, TAGS[KEE], dict(raw=1, subs=1, bw=1)),                  # bookend: "remember that name?"
]
SUBFIX_N = [("Nellum's", "Nelloms"), ("Nellums", "Nelloms"), ("Nellum", "Nelloms"), ("Nillins", "Nelloms"), ("piling away", "pulling away"),
            ("current runner", "curve runner"), ("Larry,", "Larry,")]
for i, sb in enumerate(SB_LIST):
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = SUBFIX_N
PRE_SB[4]["subfix"] = SUBFIX_N

BW = dict(bw=1); BL = dict(blur=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); FULL = dict(full=1)
BEATS = {
    "1a": [("START", KEE, 60.5, BWS), ("the man on the mic", KEE, 47.0, {}), ("cause somebody did", KEE, 62.0, dict(slow=0.6, full=1)),
           ("the state of ohio", PRISON, 0.0, BW)],
    "1b": [("inmate", PRISON, 2.0, BWS), ("first time he can", WUG, 40.0, BWS), ("and 36 years later", O89, 30.0, {}),
           ("the ohio record book", O89, 45.0, SL)],
    "2a": [("chris nellums from dayton", KEE4, 16.4, {}), ("he ran for dunbar", KEE, 4.0, {}), ("in the 400 as", O87, 2.0, {}),
           ("and then he won", O87, 46.0, {}), ("and again and", O88, 60.0, {})],
    "2b": [("4 years straight", O88, 10.0, {}), ("he had 11 state", O88, 64.0, {}), ("and dunbar won the", O89, 22.0, {})],
    "3a": [("senior year", O89, 0.5, {}), ("he did stuff high", O89, 41.0, {}), ("2047 in the", KEE, 46.0, {}),
           ("4559 in the", KEE4, 40.0, {}), ("same day at the", O89, 56.0, {})],
    "3b": [("and then he turned", O87, 20.0, {}), ("sprinter quarter miler", KEE, 8.0, {}), ("track and field news", KEE4, 125.5, {}),
           ("athlete in the country", KEE4, 133.0, {})],
    "4":  [("when the tv camera", KEE4, 26.0, {}), ("made it look easy", KEE4, 30.5, {})],
    "5a": [("that same summer", KEE4, 96.0, SL), ("in the 400 45", KEE4, 100.0, {}), ("and he won both", KEE, 128.0, {}),
           ("count the relay", KEE, 64.0, SL), ("world junior gold medals", KEE, 75.0, {})],
    "5b": [("at 18", KEE, 80.0, {}), ("so everybody already", SUN, 0.5, {}), ("and when espn asked", KEE, 72.0, {})],
    "6a": [("went to ohio state", SUN, 10.0, {}), ("freshman year", SUN, 42.0, {}), ("and by 1992", SUN, 104.0, {}),
           ("in the 200", SUN, 112.0, {})],
    "6b": [("didnt make it out", SUN, 193.0, BW), ("20 years old", SUN, 105.0, BW), ("come back stronger", KEE, 66.0, SL),
           ("five weeks later", PARK, 0.0, {}), ("make sure he never", PARK, 2.0, SL)],
    "7a": [("august 2 1992", PARK, 0.5, dict(slow=0.5)), ("he just finished", O89, 30.0, BWS), ("in the park in", PARK, 2.5, SL),
           ("somebody jumped out", PARK, 4.0, dict(slow=0.5, bw=1))],
    "7b": [("the bullet broke", WUG, 40.0, BWS), ("punctured his lung", ER, 0.0, {}), ("he lost about 10", ER, 2.5, SL),
           ("he still crawled", PARK, 1.0, BWS), ("and his mama called", ER, 4.0, BW)],
    "8a": [("sports illustrated wrote", WUG, 66.0, BW), ("he said it was 3", PARK, 0.0, BW), ("aint nobody ever got", PARK, 3.0, dict(bw=1, slow=0.5))],
    "8b": [("they took a vein", ER, 1.0, SL), ("took part of his collar", WUG, 75.0, BWS), ("sometimes he couldnt", WUG, 80.0, dict(slow=0.5)),
           ("even his coach at", KEE4, 120.0, BW)],
    "9a": [("he ran again", WUG, 96.0, {}), ("spring 1993", WUG, 33.0, {}), ("he collapsed with", WUG, 46.0, BWS),
           ("doctors cleared him", WUG, 52.0, {}), ("and won the big", WUG, 103.0, {})],
    "9b": [("then at nationals", WUG, 24.0, {}), ("anchored ohio state", WUG, 110.0, {}), ("10 months after a", WUG, 66.0, SL)],
    "10": [("that summer he wore", WUG, 33.0, {}), ("world university games", WUG, 100.0, {}), ("silver in the 200", WUG, 120.0, {}),
           ("2017", WUG, 128.0, SL), ("from gold", WUG, 160.0, {})],
    "11a": [("less than 3 weeks", WUG, 36.0, BL), ("against the best", WUG, 104.0, SL), ("with mike marsh", WUG, 112.0, BL),
            ("the summer before", WUG, 118.0, BL)],
    "11b": [("chris ran 2023", WUG, 125.0, SL), ("he finished ahead", WUG, 135.0, {}), ("one year after getting", WUG, 66.0, {}),
            ("i really feel like", WUG, 141.0, {}), ("in track history", WUG, 48.0, SL)],
    "12a": [("next winner he won", SUN, 160.0, BL), ("his first usa national", SUN, 4.0, {}), ("and that was kinda", SUN, 106.0, BW),
            ("the numbness never", WUG, 75.0, BWS)],
    "12b": [("by 1996", PENN, 2.0, {}), ("a nike team at", PENN, 24.0, {}), ("and at the olympic", PENN, 150.0, {}),
            ("quarter final", PENN, 200.0, SL), ("24 years old and", PENN, 230.0, BWS), ("he took a job as", KEE, 112.0, BW)],
    "13": [("then may 1998", KEE, 100.0, BWS), ("police came to his", KEE4, 140.0, BWS), ("the charge was", COURT, 0.0, BW),
           ("prosecutors said it started", COURT, 2.0, BL), ("the college suspended", KEE, 108.0, BWS), ("he paid his bond", COURT, 4.0, BW)],
    "14a": [("january 1999", COURT, 0.5, {}), ("seven counts", COURT, 3.0, BL)],
    "14b": [("a month later the", COURT, 1.0, SL), ("40 years to life", PRISON, 0.0, {}), ("before he can even", PRISON, 3.0, SL),
            ("and then the judge", COURT, 2.0, BL)],
    "15a": [("his daddy stood", WUG, 50.0, BWS), ("chris himself still", KEE4, 145.0, BW), ("in 2006 he told", PRISON, 1.0, BW),
            ("his career got took", WUG, 36.0, dict(bw=1, slow=0.5))],
    "15b": [("prison wouldnt even", PRISON, 0.0, BW), ("he appealed", COURT, 3.0, BW), ("but they just sentenced", PRISON, 2.0, BWS)],
    "16": [("that same year the", COURT, 0.0, BL), ("she was 19 by", KEE, 66.0, dict(bw=1, blur=1)), ("she told the world", COURT, 1.5, BL),
           ("imma leave her name", PRISON, 4.0, BL)],
    "17a": [("so thats what happened", KEE, 47.0, BWS), ("a bullet couldnt stop", WUG, 125.0, SL), ("what stopped him was", PRISON, 0.0, BWS),
            ("and a jury and", COURT, 0.0, BW)],
    "17b": [("he 55 years old", PRISON, 2.0, BWS), ("the espn man said", KEE, 50.0, SL), ("and people do", KEE, 58.0, dict(bw=1, slow=0.5))],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    CH = lambda t, clk, label, sub, col: O(t, 3.0, ("chapter", clk, label, sub, col))
    CH(PART["2a"] - 0.5, "1987", "Dunbar High School · Dayton, Ohio", "The Kid From Dunbar", "amber")
    CH(PART["7a"] - 0.5, "2:00", "August 2, 1992 · about 2 a.m.", "The Park", "red")
    CH(PART["9a"] - 0.5, "1993", "Ohio State · spring 1993", "The Comeback", "amber")
    CH(PART["13"] - 0.5, "1998", "May 1998 · Dayton, Ohio", "The Arrest", "red")
    CH(PART["17a"] - 0.5, "2039", "First parole hearing · February 2039", "The Other Clock", "red")
    RN = lambda t, d, v, l, s="": O(t, d, ("number", v, l, s, "red"))
    t = a("inmate", PART["1b"] - 0.5); RN(t, 3.6, "A372261", "Ohio inmate number", "London Correctional Institution")
    t = a("for parole is", PART["1b"] - 0.5); RN(t + 0.6, 3.0, "2039", "First parole hearing")
    t = a("2047 in the", PART["3a"] - 0.5); number(t, 2.8, "20.47", "200 m · Ohio record", "June 2, 1990")
    t = a("4559 in the", PART["3a"] - 0.5); number(t, 3.0, "45.59", "400 m · Ohio record", "same day")
    t = a("1330 in the", PART["3b"] - 0.5); number(t, 3.2, "13.30", "110 m hurdles", "national high school record")
    t = a("track and field news", PART["3b"] - 0.5); O(t, 3.4, ("title", "Track & Field News · 1990", "Best high school athlete in America"))
    t = a("in the 400 45", PART["5a"] - 0.5); number(t + 0.5, 3.0, "45.43", "World junior champion · 400 m", "Plovdiv, Bulgaria · 1990")
    t = a("august 2 1992", PART["7a"] - 0.5); O(t + 2.6, 3.6, ("date", "August 2, 1992", "Dayton, Ohio · about 2 a.m.", "red"))
    SFX(a("shot him in the", PART["7a"] - 0.5) + 0.25, "shot", 0.5)
    SFX(a("the bullet broke", PART["7b"] - 0.5), "heartbeat", 0.35)
    t = a("sports illustrated wrote", PART["8a"] - 0.5)
    O(t + 0.4, 7.4, ("quote", "If he had received help five minutes later, or if the bullet had been one centimeter to the right, he would have died.", "Sports Illustrated · July 1993 (paraphrased)"))
    t = a("then at nationals", PART["9b"] - 0.5); O(t + 1.0, 3.4, ("title", "NCAA Championships · June 1993", "200 m champion · 4x400 anchor"))
    t = a("2017", PART["10"] - 0.5); number(t, 3.0, "20.17", "200 m · silver, wind-aided", "World University Games · 0.03 from gold")
    t = a("with mike marsh", PART["11a"] - 0.5); O(t, 3.6, ("title", "Mike Marsh", "1992 Olympic champion · 200 m"))
    t = a("chris ran 2023", PART["11b"] - 0.5); number(t + 0.4, 3.6, "20.23", "200 m · lifetime best", "Zurich · Aug 4, 1993 · 3rd, ahead of Marsh")
    t = a("national indoor title", PART["12a"] - 0.5); O(t, 3.2, ("title", "USA Indoor Championships · 1994", "200 m national champion"))
    t = a("he took a job as", PART["12b"] - 0.5); O(t, 3.2, ("title", "Wilberforce University · Ohio", "Assistant track coach"))
    t = a("then may 1998", PART["13"] - 0.5); O(t + 0.6, 3.2, ("date", "May 1998", "Arrested · Dayton, Ohio", "red"))
    t = a("january 1999", PART["14a"] - 0.5); O(t, 3.6, ("date", "January 8, 1999", "Montgomery County Common Pleas Court", "red"))
    t = a("seven counts", PART["14a"] - 0.5); O(t, 4.6, ("title", "Verdict · guilty", "7 counts rape of a child under 13, 1 count felonious sexual penetration", "red"))
    SFX(a("the jury came back", PART["14a"] - 0.5) + 1.2, "door", 0.38)
    t = a("40 years to life", PART["14b"] - 0.5); RN(t, 3.4, "40", "years to life", "sentenced Feb 12, 1999")
    t = a("in 2006 he told", PART["15a"] - 0.5); O(t + 0.5, 3.2, ("title", "Dayton Daily News · 2006", "Interview from prison"))
    t = a("he appealed", PART["15b"] - 0.5); O(t + 0.5, 4.0, ("title", "Ohio Court of Appeals", "Kentucky counts reversed · resentenced, 40 to life"))
    t = a("and she said he", PART["16"] - 0.5)
    O(t, 6.4, ("quote", "He's not being incarcerated for something he didn't do; he's being incarcerated for something he did do.", "His daughter · 2006", "red"))
    t = a("he 55 years old", PART["17b"] - 0.5); RN(t + 1.2, 3.6, "2039", "Eligible for parole", "he will be 67")
    SFX(a("what stopped him was", PART["17a"] - 0.5), "door", 0.32)
    AMB(PART["7a"] - 0.5, PART["8a"], "tick", 0.10)
    AMB(PART["14a"] - 0.5, PART["15a"], "tick", 0.08)
