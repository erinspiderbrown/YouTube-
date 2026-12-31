"""EDL for "Usain Bolt Got Robbed" (Dec 2026). Shape "The Account Statement": cold open on Bolt (The Cut, 2025),
six statements (the fastest man -> the statement -> "my clients trust me" -> the regulator -> one lady? -> where the money at),
every claim backed by Jamaican news reports and Bolt's / his lawyer's own words. Accusations stay allegations.
Footage rules: no NBC / Olympic / Diamond League broadcasts; race footage is fan-shot (Berlin 2009 / Beijing 2008 from the stands).
fan_berlin_958_sidecam looks like a broadcast rail camera: never used. fan_beijing_upclose ends in a travel ad (>= 80 s): banned.
Norman Peart (ex business manager) is never named: sportsmax_bolt_sacked_manager / breaks_silence 66-90 not used."""

ULT, BIL, CLO, FSC, OBS = "tvj_ultimatum_end", "tvj_billion_robbed", "tvj_ssl_closed", "tvj_pressure_fsc", "observer_fsc_boss_resigns"
COE, F19, EXE, ARR, JBN = "tvj_panton_coerced", "tvj_fsc_2019_report", "tvj_bail_ssl_execs_2026", "new_arrests_dec2025", "jbn_my_clients_trust_me"
BRK, AMG, CUT, LAW = "tvj_bolt_breaks_silence", "tvj_bolt_among_defrauded", "thecut_cvm_bolt_2025", "bolt_lawyer_interview_2025"
SJ1, STD, C200, BEI = "fan_berlin_958_sj1", "fan_berlin_958_stadium", "fan_berlin_200_crowd", "fan_beijing_upclose"

TAGS = {ULT: "TVJ News · January 2023", BIL: "TVJ News · January 2023", CLO: "TVJ News · January 2023", FSC: "TVJ News · January 2023",
        OBS: "Jamaica Observer · January 19, 2023", COE: "TVJ News · June 2023", F19: "TVJ News · January 2023",
        EXE: "TVJ News · 2026", ARR: "Jamaica News Page Tonight · December 2025", JBN: "JBN News · January 2023",
        BRK: "TVJ Sports · January 27, 2023", AMG: "TVJ News · January 2023", CUT: "The Cut · CVM Television · 2025",
        LAW: "CVM News · 2025", SJ1: "fan video · Berlin 2009", STD: "fan video · Berlin 2009", C200: "fan video · Berlin 2009",
        BEI: "TopMiles · fan video · Beijing 2008"}
TV = "crop=iw*0.72:ih*0.72:iw*0.14:0"   # everything above the TVJ lower third and bug
CROPS_ = {ULT: TV, BIL: TV, CLO: TV, FSC: TV, COE: TV, F19: TV, EXE: TV, BRK: TV, AMG: TV,
          ARR: "crop=iw*0.74:ih*0.74:iw*0.13:0", JBN: "crop=iw*0.8:ih*0.8:iw*0.05:ih*0.02",
          CUT: "crop=iw*0.86:ih*0.86:0:ih*0.14", LAW: "crop=iw*0.6:ih*0.6:iw*0.27:ih*0.03",
          OBS: "crop=iw*0.8:ih*0.8:iw*0.04:ih*0.12"}
VERTCROP = set()
LAND = set()
BANNED_ = {BEI: [(78, 99999)], "fan_berlin_958_sidecam": [(0, 99999)], BRK: [(66, 91)], ULT: [(0, 13.3), (24.1, 31)], BIL: [(0, 34), (62, 90), (98, 130)],
           CLO: [(0, 27)], FSC: [(0, 34)], COE: [(0, 19), (134, 99999)], F19: [(0, 12.7), (30.5, 31)], EXE: [(0, 9.5), (22.4, 38)], ARR: [(0, 104), (200, 99999)],
           JBN: [(0, 5), (214, 99999)], AMG: [(0, 99999)]}

PRE_SB = (CUT, 2113.40, 2117.40, TAGS[CUT], dict(raw=1, subs=1, subfix=[("somebody", "Somebody")]))

UB = "Usain Bolt"
BOLTFIX = [("Eberta McFarlin.", "Everton McFarlane."), ("ball's", "Bolt's"), ("Ball's", "Bolt's"), ("Crossgary", "Croskery"), ("Welgen", "Welljen"), ("Jean-Anne", "Jean-Ann"), ("dump", "damper")]
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("you same boat got", "1c"), ULT, 13.64, 23.14, TAGS[ULT], dict(subs=1)),
    (("now this the part", "4a"), ULT, 111.30, 120.90, TAGS[ULT], dict(raw=1, subs=1, name=(UB, "in his first interview after the fraud", "January 27, 2023"))),
    (("according to the reports", "4b"), JBN, 129.43, 143.03, TAGS[JBN], dict(subs=1)),
    (("so the whole time", "4c"), BIL, 48.70, 58.30, TAGS[BIL], dict(raw=1, subs=1)),
    (("usain aint hired", "6a"), COE, 89.36, 113.08, TAGS[COE], dict(subs=1)),
    (("think about that", "6b"), BRK, 92.51, 105.59, TAGS[BRK], dict(subs=1, name=(UB, "Gibson McCook Relays launch", "January 27, 2023"))),
    (("then a 2019", "7c"), FSC, 183.77, 200.49, TAGS[FSC], dict(subs=1, name=("Everton McFarlane", "executive director, Financial Services Commission", "January 2023"))),
    (("when all this blew", "7c"), F19, 12.99, 29.41, TAGS[F19], dict(subs=1)),
    (("here what i really", "8a"), OBS, 0.0, 11.12, TAGS[OBS], dict(subs=1, name=("Dr. Nigel Clarke", "Minister of Finance", "January 19, 2023"))),
    (("here what i really", "8a"), LAW, 170.25, 206.95, TAGS[LAW], dict(raw=1, subs=1, name=("Linton Gordon", "Usain Bolt's lawyer", "CVM News · 2025"))),
    (("and at the end", "8c"), CUT, 2104.85, 2117.40, TAGS[CUT], dict(raw=1, subs=1, name=(UB, "on The Cut", "CVM Television · 2025"),
                                                                     subfix=[("especially", "Especially")])),
    (("and at the end", "8c"), LAW, 321.10, 341.20, TAGS[LAW], dict(raw=1, subs=1)),
    (("so where the money", "9a"), EXE, 9.82, 20.76, TAGS[EXE], dict(subs=1)),
    (("this man gave his", "10a"), CUT, 2162.20, 2171.80, TAGS[CUT], dict(raw=1, subs=1)),
    (("gina and pantin been", "10b"), BRK, 115.99, 133.15, TAGS[BRK], dict(subs=1)),
    (("END", "10c"), BRK, 47.25, 65.11, TAGS[BRK], dict(subs=1, bw=1)),
]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = sb[5].get("subfix", []) + BOLTFIX
PRE_SB[4]["subfix"] = PRE_SB[4]["subfix"] + BOLTFIX

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
CARD = dict(crop="crop=iw*0.5:ih*0.74:iw*0.25:ih*0.06", fit=1)   # Panton's "My clients trust me" ad card (JBN)
BEATS = {
    "1a": [("START", ULT, 52.0, dict(slow=0.7)), ("trusted the people", CLO, 148.0, {}), ("and when he finally", ULT, 96.0, dict(punch=0.6, bw=1))],
    "1b": [("not some of it", BIL, 36.0, SL), ("out of 12", CLO, 124.0, {}), ("they left him", ULT, 104.0, BW)],
    "1c": [("you same boat got", ULT, 76.0, BWS), ("and almost 4", COE, 32.0, {}), ("and he still aint", EXE, 100.0, {}),
           ("imma break down", FSC, 44.0, {}), ("who they say", JBN, 162.0, BW), ("and why i really", EXE, 60.0, dict(slow=0.8))],
    "2a": [("you gotta understand", BEI, 12.0, {}), ("8 olympic", BEI, 36.0, {}), ("and world records", STD, 0.0, {}),
           ("958", STD, 4.0, SL), ("1919", C200, 18.0, {})],
    "2b": [("at his peak", BEI, 60.0, LB), ("a big chunk", SJ1, 20.0, {}), ("so in 2012", C200, 34.0, SL),
           ("his company opened", BIL, 44.0, {}), ("called stocks and", BIL, 52.0, {}), ("ssl", CLO, 156.0, {})],
    "2c": [("this wasnt play", STD, 28.0, LB), ("this was the retirement", C200, 44.0, BWS), ("he put in 6", CLO, 124.0, {}),
           ("and every statement", JBN, 6.0, {}), ("by october 2022", JBN, 48.0, {}), ("everything looking good", BIL, 140.0, SL)],
    "3a": [("then january 2023", CLO, 28.0, {}), ("ssl went to the", FSC, 36.0, {}), ("a wealth advisor", BIL, 92.0, {}),
           ("a lady named", JBN, 138.0, CARD)],
    "3b": [("and when you same", ULT, 84.0, BW), ("it was sitting at", CLO, 100.0, {}), ("that aint even", CLO, 120.0, {})],
    "3c": [("his lawyer linton", ULT, 44.0, {}), ("give the money", ULT, 124.0, {}), ("10 days came", ULT, 128.0, SL), ("money aint come", ULT, 72.0, BW)],
    "4a": [("now this the part", JBN, 36.0, {}), ("had a slogan", JBN, 140.0, CARD)],
    "4b": [("according to the reports", COE, 36.0, {}), ("and covered it up", JBN, 60.0, {}), ("fake statements fake", JBN, 114.0, BW)],
    "4c": [("so the whole time", BRK, 40.0, BW), ("investigators say", JBN, 198.0, {}), ("most of it pulled", JBN, 150.0, {}),
           ("and they think", COE, 48.0, {})],
    "4d": [("but get this", COE, 100.0, BW), ("so if she aint", JBN, 168.0, BWS)],
    "5a": [("she got charged", COE, 76.0, {}), ("forgery larceny", COE, 32.0, {}), ("belle denied", COE, 120.0, BW)],
    "5bc": [("then a few months", COE, 20.0, {}), ("her lawyer say", COE, 56.0, {}), ("that the man who ran", EXE, 64.0, {}),
            ("kroskory denied", ARR, 108.0, {}), ("and her lawyer said", COE, 84.0, BW)],
    "6a": [("usain aint hired", ULT, 32.0, {}), ("he stood up", ULT, 48.0, {})],
    "6b": [("think about that", BEI, 68.0, SL), ("and the first thing", BRK, 54.0, BWS)],
    "7a": [("this the part that really", FSC, 160.0, {}), ("this wasnt no secret", FSC, 80.0, {}), ("back in 2016", FSC, 204.0, {}),
           ("their report said", FSC, 84.0, {})],
    "7b": [("then in 2017", F19, 88.0, BW), ("same year as the money", CLO, 124.0, SL)],
    "7c": [("then a 2019", F19, 32.0, {}), ("and from what the reports", F19, 216.0, {}), ("it just sat there", F19, 236.0, BW),
           ("when all this blew", FSC, 96.0, {}), ("the head of the fsc", FSC, 140.0, SL)],
    "8a": [("here what i really", EXE, 40.0, BW), ("aint no way one", JBN, 162.0, BW), ("over 200 clients", ARR, 160.0, {}),
           ("money walking out", JBN, 12.0, {}), ("and the regulators", FSC, 36.0, SL)],
    "8b": [("one person did all", COE, 64.0, BW), ("and usain feel", ULT, 108.0, {})],
    "8c": [("and at the end", ARR, 168.0, {}), ("december 27th", ARR, 196.0, {}), ("they arrested", ARR, 128.0, {})],
    "8d": [("now to be fair", EXE, 44.0, {}), ("its stuff like", EXE, 96.0, {}), ("harding say", EXE, 72.0, {})],
    "8e": [("but usain lawyer", ULT, 152.0, {}), ("that whole trial", COE, 64.0, BW)],
    "9a": [("so where the money", CLO, 88.0, {}), ("ssl got shut", CLO, 132.0, BW), ("they set up a fund", JBN, 150.0, {}),
           ("in august 2025", JBN, 6.0, {})],
    "9b": [("four and a half", CLO, 124.0, SL), ("not 45", JBN, 48.0, {}), ("usain company was on", ULT, 112.0, {}),
           ("and even his lawyer", ULT, 124.0, BW)],
    "9c": [("two years after", CUT, 2040.0, {}), ("and you could tell", CUT, 2090.0, {})],
    "10a": [("this man gave", BEI, 48.0, SL), ("every time he ran", C200, 20.0, {}), ("the whole island", SJ1, 4.0, LB),
            ("and when somebody", ULT, 88.0, BW), ("the people who was supposed", FSC, 164.0, {}), ("and aint do nothing", F19, 228.0, BWS)],
    "10b": [("been sitting in", COE, 120.0, BW), ("right now its set", COE, 32.0, {}), ("the people who ran", EXE, 124.0, {}),
            ("out on bail", EXE, 104.0, BW), ("still waiting on", ULT, 92.0, BWS)],
    "10c": [("if this can happen", STD, 24.0, SL), ("imagine whats happening", ULT, 36.0, {}), ("who aint got no", ULT, 40.0, BW),
            ("usain bolt got robbed", BEI, 70.0, BWS), ("the whole system", F19, 160.0, BWS)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    for p, beats in BEATS.items():
        for ph, src, ss, o in beats:
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    CH = lambda ph, p, num, ttl, sub: O(a(ph, PART[p] - 0.6) + 0.02, 3.2, ("chapter", num, ttl, sub))
    CH("you gotta understand", "2a", "01", "The Fastest Man", "Beijing 2008 · Berlin 2009 · eight Olympic golds")
    CH("then january 2023", "3a", "02", "The Statement", "Welljen Ltd · Stocks & Securities Ltd · January 2023")
    CH("now this the part", "4a", "03", "My Clients Trust Me", "Jean-Ann Panton · wealth adviser · about 25 years at SSL")
    CH("this the part that really", "7a", "04", "The Regulator", "Financial Services Commission · 2016 – 2023")
    CH("here what i really", "8a", "05", "One Lady?", "200+ clients · about US$30 million")
    CH("so where the money", "9a", "06", "Where The Money At", "SSL victims' compensation fund · 2025")
    t = a("12 7 million dollars", PART["1a"] - 0.5); number(t, 3.0, "$12,700,000", "Welljen Ltd · SSL statement", "October 31, 2022")
    t = a("about 12", PART["1b"] - 0.5); O(t, 2.8, ("number", "$12,000", "what was left", "January 11, 2023", "l", True))
    t = a("8 olympic", PART["2a"] - 0.5); number(t, 2.4, "8", "Olympic gold medals")
    t = a("958", PART["2a"] - 0.5); number(t, 1.8, "9.58", "100m world record", "Berlin, 2009")
    t = a("1919", PART["2a"] - 0.5); number(t, 2.4, "19.19", "200m world record", "Berlin, 2009")
    t = a("making over 30", PART["2b"] - 0.5); number(t, 3.0, "$30M+", "a year at his peak", "Forbes")
    t = a("so in 2012", PART["2b"] - 0.5); date(t, 3.4, "March 2012", "Welljen Ltd opens an account at SSL")
    t = a("and when you same", PART["3b"] - 0.5)
    O(t - 0.3, 9.0, ("ledger", [("MAR 2012", "INITIAL DEPOSIT", 6200000, 0), ("OCT 31, 2022", "STATEMENT BALANCE", 12700000, 0),
                                ("JAN 11, 2023", "ACTUAL BALANCE", 12000, 1)], "US$12,688,000"))
    t = a("his lawyer linton", PART["3c"] - 0.5); name(t, 3.2, "Linton Gordon", "Usain Bolt's lawyer · 10-day ultimatum, January 17, 2023")
    t = a("had a slogan", PART["4a"] - 0.5)
    O(t + 0.3, 5.2, ("quote", "My clients trust me. I earned it.", "Jean-Ann Panton's slogan · as reported by JBN News", "I earned it.", "HER SLOGAN"))
    t = a("basically empty since", PART["4c"] - 0.5); number(t, 3.0, "2017", "account basically empty, investigators say", "withdrawals 2014 – 2017")
    t = a("she got charged", PART["5a"] - 0.5); title(t, 4.4, "Jean-Ann Panton · charged February 17, 2023", "22 counts. Not convicted.")
    t = a("he said ssl was", PART["5bc"] - 0.5)
    O(t + 0.2, 4.6, ("quote", "An institution that had no legs.", "Jean-Ann Panton's lawyer, on SSL", "had no legs.", "HER LAWYER"))
    t = a("back in 2016", PART["7a"] - 0.5); O(t, 3.6, ("strike", "2016", "FSC moves to suspend SSL's licence", "withdrawn August 2017"))
    t = a("culture of non", PART["7a"] - 0.5)
    O(t - 0.2, 4.4, ("quote", "A culture of non-compliance.", "Financial Services Commission report on SSL", "non-compliance.", "THE REGULATOR'S OWN WORDS"))
    t = a("then a 2019", PART["7c"] - 0.5); date(t, 3.4, "April 2020", "the FSC's 2019 report reaches the finance ministry")
    t = a("the head of the fsc", PART["7c"] - 0.5); date(t, 3.0, "January 19, 2023", "FSC executive director Everton McFarlane resigns")
    t = a("over 200 clients", PART["8a"] - 0.5); number(t, 3.2, "200+", "clients", "about US$30 million")
    t = a("december 27th", PART["8c"] - 0.5); date(t, 4.2, "December 27, 2025", "Hugh Croskery · Sarah Meany · Zachary Harding arrested")
    t = a("now to be fair", PART["8d"] - 0.5); title(t, 4.6, "Charged December 2025 · fraudulent inducement · licensing breaches", "Not theft. None convicted.")
    t = a("in august 2025", PART["9a"] - 0.5); date(t, 3.0, "August 25, 2025", "first payout from the victims' compensation fund")
    t = a("four and a half", PART["9b"] - 0.5); O(t, 3.6, ("number", "4.5%", "of what victims lost", "first payout · August 2025", "l", True))
    t = a("right now its set", PART["10b"] - 0.5); title(t, 4.0, "Jean-Ann Panton · in custody since February 2023", "Trial set for February 10, 2027")
    SFX(a("money aint come", PART["3c"] - 0.5) - 0.1, "boom", 0.30)
