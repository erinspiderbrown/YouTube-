"""EDL for "The Greatest Teenage Track Athlete Ever... What Happened?" (Sasha Zhoya, Dec 2026). Identity "Ten Barriers" (zhoya_kinds.py).
Shape: cold open on Sasha in 2024 ("I want a legacy") -> 8 chapters from the prompt -> closes on 16-year-old Sasha in Perth: "how far I can go".
Footage rules: no NBC / Olympic / Diamond League / RunnerSpace / FloTrack / MileSplit. The Zurich 2024 interview (insidelane) was filmed in front of
a Diamond League wall: audio only, over other B-roll, with the quote on screen. abc_2024 68-74.5 s is Budapest 2023 broadcast footage: banned.
World Athletics U20 broadcast (wa_1272, brown_1272): user OK'd 3-4 s each (11 Dec 2026, option B), Content ID claim risk accepted.
French soundbites carry English subtitles (en=[(clip_t, text)]): the translations are mine, from the French audio."""

GST, PVF, P492, P556, AFR, ABC = "gst", "pv556_fan", "pv_492", "pv_556", "african_aus", "abc_2024"
CHX, ANG, SLIP, MIR, M6, MNF, MHO = "choix_2019", "angers_1287", "angers_slip", "miramas_734", "moc_6c9", "moc_nairobi_final", "moc_holloway"
AW, TAL, WA, BRN, U18, STA, STB, H16 = "aw_2021", "tallinn", "wa_1272", "brown_1272", "u18_1305", "stazer_a", "stazer_b", "h100_2016"
OWN, STR, RB, SLA, LAD, LAN, LEQ = "own_hurdles", "stairs", "redbull", "slash_2024", "ftv_ladji", "langue_2026", "lequipe_t"
CWA, CWB, CP, AWD, IL = "citius_worlds_a", "citius_worlds_b", "citius_p26", "awards", "insidelane"
F87, F95, F00, F99 = "ph_wkbo3187", "ph_wkbo3195", "ph_wkbo3200", "ph_ekw10199"
PH = "Photo: Filip Bossuyt · CC BY 2.0 · Wikimedia Commons"
TAGS = {GST: "Grand Slam Track · Kingston · April 2025", PVF: "fan video · Australian Championships · Sydney 2019", P492: "fan video · Sydney",
        P556: "fan video · Sydney 2019", AFR: "ABC 7.30 (Australia) · 2019", ABC: "ABC News (Australia) · 2024",
        CHX: "France 3 · Le choix de Sasha Zhoya · 2019", ANG: "Athlé TV · French U18 Championships · Angers 2019",
        SLIP: "Athlé TV · French Championships · 2024", MIR: "Athlé TV · Miramas · February 2020",
        M6: "Making Of Champs · Nairobi 2021", MNF: "Making Of Champs · Nairobi · August 2021", MHO: "Making Of Champs · Budapest 2023",
        AW: "Athletics Weekly · 2021", TAL: "European Athletics · Tallinn 2021", WA: "World Athletics · Nairobi 2021",
        BRN: "World Athletics · Eugene · August 2026", U18: "fan video · Australian Junior Championships 2019", STA: "StazerRacing · Sydney",
        STB: "StazerRacing · Sydney", H16: "fan video · Australia", OWN: "Sasha Zhoya · YouTube · 2025", STR: "Red Bull", RB: "Red Bull",
        SLA: "france.tv slash · 2024", LAD: "France TV Sport · 7 questions", LAN: "Média Langue de Butte · 2026", LEQ: "L'Équipe · 2026",
        CWA: "CITIUS Mag · Tokyo · September 2025", CWB: "CITIUS Mag · Tokyo · September 2025", CP: "CITIUS Mag · May 2025",
        AWD: "World Athletics Awards 2026", IL: "Inside Lane · Zürich · August 2024",
        F87: PH + " · Budapest 2023", F95: PH + " · Budapest 2023", F00: PH + " · Budapest 2023", F99: PH + " · Munich 2022"}
TR = "crop=iw*0.86:ih*0.86:0:ih*0.14"    # top-right channel bug
CROPS_ = {ABC: "crop=iw*0.86:ih*0.86:0:0", AFR: TR, M6: TR, MNF: TR, MHO: TR, LAD: TR, SLA: TR, LAN: TR,
          CHX: "crop=iw*0.78:ih*0.80:iw*0.06:ih*0.06", ANG: "crop=iw*0.84:ih*0.84:iw*0.12:ih*0.04", MIR: "crop=iw*0.84:ih*0.84:iw*0.08:ih*0.08",
          WA: "crop=iw*0.80:ih*0.80:iw*0.10:ih*0.08", OWN: "crop=iw*0.85:ih*0.85:iw*0.075:0", STR: "crop=iw*0.88:ih*0.88:iw*0.06:0",
          PVF: "crop=iw*0.88:ih*0.88:iw*0.06:0", TAL: "crop=iw*0.90:ih*0.90:iw*0.10:0"}
VERTCROP = set()
LAND = set()
ALL = [(0, 99999)]
BANNED_ = {IL: ALL, "afp": ALL, ABC: [(68.0, 74.5)], SLA: [(804.0, 831.0)], LAN: [(362.0, 364.6)], WA: [(40.0, 48.0)]}

PRE_SB = (ABC, 82.79, 89.25, TAGS[ABC], dict(subs=1, name=("Sasha Zhoya", "age 21", "ABC News · early 2024")))

SZ = "Sasha Zhoya"
FIX = [("Zoya", "Zhoya"), ("Sasha's joy", "Sasha Zhoya"), ("Chilly hands", "Shelly-Ann"), ("It suffers", "Asafa"), ("bolts", "Bolt"),
       ("heel is tendon", "Achilles tendon"), ("I've got the hands,", "I've got the hamstring,"), ("braid one", "grade one"), ("106 height", "1.06 height"),
       ("underrated athlete", "under-18 athlete"), ("under -18 at best", "under-18 best"), ("under -18's", "under-18"), ("wasn't wasn't", "wasn't"),
       ("haven't sprinting", "haven't been sprinting"), ("well -documented", "well-documented"), ("sub -13", "sub-13"), ("warm -up", "warm-up")]
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("but a few years later", "1c"), AFR, 364.71, 377.23, TAGS[AFR], dict(subs=1, bw=1)),
    (("and you can see it", "2c"), AW, 534.56, 546.54, TAGS[AW], dict(vsrc=AFR, vss=238.0, subs=1, name=(SZ, "age 19", "Athletics Weekly · 2021"))),
    (("at the time that was", "3b2"), AFR, 64.22, 83.04, TAGS[AFR], dict(subs=1, subfix=[("under-18s", "under-18"), ("Oh, he's done it!", "Oh, he's done it!")])),
    (("then that summer", "3d"), AFR, 49.94, 57.76, TAGS[AFR], dict(subs=1, name=("Paul Burgess", "WA Institute of Sport", "ABC 7.30 · 2019"))),
    (("so now you got two", "4a"), CHX, 0.0, 8.32, TAGS[CHX], dict(raw=1, en=[(0.0, "Thank you so much. I love you all."),
                                                                             (5.86, "Really, Angers, you're amazing. Thank you so much.")])),
    (("and they aint play fair", "4b"), AFR, 343.69, 350.47, TAGS[AFR], dict(subs=1, name=(SZ, "age 16", "Perth · 2019"))),
    (("years later he", "4e"), AW, 607.42, 617.76, TAGS[AW], dict(vsrc=CHX, vss=196.0, subs=1)),
    (("first you got to understand", "5b"), M6, 29.95, 36.08, TAGS[M6], dict(raw=1, subs=1, name=(SZ, "age 19", "World U20 Championships · Nairobi 2021"))),
    (("and in that final", "5e0"), AW, 872.85, 884.75, TAGS[AW], dict(raw=1, vsrc=TAL, vss=144.0, subs=1)),
    (("and in that final", "5e0"), AW, 921.12, 932.65, TAGS[AW], dict(raw=1, vsrc=TAL, vss=248.0, subs=1)),
    (("here go the part", "5f"), MNF, 9.12, 20.52, TAGS[MNF], dict(subs=1, name=(SZ, "World U20 champion", "Nairobi · August 21, 2021"))),
    (("and thats where the story", "6a"), MNF, 27.66, 38.84, TAGS[MNF], dict(subs=1)),
    (("thats good", "6d"), MHO, 11.34, 29.70, TAGS[MHO], dict(subs=1, name=(SZ, "age 21 · 6th in the world", "Budapest · August 2023"))),
    (("he said it himself", "6e"), LAD, 196.35, 202.59, TAGS[LAD], dict(raw=1, en=[(196.35, "I wanted to keep living my youth, except it was my job."),
                                                                                   (199.57, "And once I understood that, it rolled. But it took time.")],
                                                                    name=("Ladji Doucouré", "2005 world champion · 110m hurdles", "on going from junior to senior"))),
    (("now its 2024", "7a"), AW, 1042.66, 1057.22, TAGS[AW], dict(vsrc=STR, vss=36.0, subs=1)),
    (("the pressure was real", "7a"), ABC, 63.45, 66.81, TAGS[ABC], dict(subs=1)),
    (("months later his own coach", "7f"), IL, 69.05, 73.95, TAGS[IL], dict(raw=1, vsrc=SLA, vss=744.0,
        quote="Paris, I was injured two weeks out, so I didn't get to do the Olympic experience that I wanted to do.", who="Sasha Zhoya · Zürich · August 2024")),
    (("a month later he", "9b"), GST, 145.47, 159.62, TAGS[GST], dict(raw=1, subs=1, name=(SZ, "short hurdles group winner", "Kingston · April 2025"))),
    (("a month later he", "9b"), CP, 29.13, 39.25, TAGS[CP], dict(raw=1, subs=1)),
    (("he went to warm up", "9e"), CWA, 14.80, 24.95, TAGS[CWA], dict(raw=1, subs=1, name=(SZ, "after his heat", "World Championships · Tokyo 2025"))),
    (("so where did he go", "10a"), CWB, 7.35, 16.45, TAGS[CWB], dict(raw=1, subs=1)),
    (("and while he was gone", "10c"), LAN, 694.6, 702.3, TAGS[LAN], dict(raw=1, en=[(694.79, "I've had a lot of small injuries, little setbacks."),
                                                                                  (698.75, "I often get Achilles tendinopathy that I'm trying to fix.")],
                                                                     name=(SZ, "age 23", "Média Langue de Butte · winter 2026"))),
    (("so is it over", "11a"), LEQ, 9.3, 25.8, TAGS[LEQ], dict(raw=1, en=[(9.48, "I was way too lazy when I was 18."), (11.92, "I thought I was him."),
                                                                       (13.66, "I'm not him, and I wasn't him."), (15.40, "So do what you need to do to become him."),
                                                                       (17.86, "There are a lot of people ahead of you."), (20.30, "And if you want to be ahead of them,"),
                                                                       (21.84, "you've got to put your head down and work.")],
                                                           name=(SZ, "the advice he'd give himself at 18", "L'Équipe"))),
    (("still running on that", "11d"), LAN, 905.0, 915.3, TAGS[LAN], dict(raw=1, en=[(905.21, "I want my medal. I want my gold medal."),
                                                                                  (908.03, "If I'm really honest, I want my Olympic gold with a world record,"),
                                                                                  (913.0, "all at the same time. That's the ultimate dream.")])),
    (("END", "11e"), AFR, 389.97, 399.59, TAGS[AFR], dict(subs=1)),
]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = sb[5].get("subfix", []) + FIX
PRE_SB[4]["subfix"] = FIX

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1); AMB = dict(amb=1); NC = dict(crop="null")
def o(*ds, **kw):
    r = {}
    for d in ds: r.update(d)
    r.update(kw); return r
BEATS = {
    "1a": [("START", GST, 88.0, SLB), ("you fly over hurdles", U18, 92.0, SL), ("you sprint", GST, 62.0, {}), ("and you pole vault", PVF, 19.0, SL)],
    "1b": [("by", MNF, 1.0, SL), ("two countries wanted him", CHX, 12.0, {}), ("people was calling him", TAL, 248.0, SL)],
    "1c": [("but a few years later", F95, 0.0, BW), ("two achilles", OWN, 14.0, o(BW, NC)), ("and a whole season", LAN, 24.0, BW),
           ("so what happened to", AFR, 33.0, SLB)],
    "2a": [("he was born in june", AFR, 112.0, {}), ("his mama from one", CHX, 96.0, {}), ("three passports", LAN, 56.0, {})],
    "2b": [("he started track at", AFR, 120.0, {}), ("cause his big sister", CHX, 288.0, {}), ("in school he was in", AFR, 236.0, {}),
           ("the boy was a dancer", AFR, 250.0, SL)],
    "2c": [("he said the dance", AFR, 244.0, {}), ("watch how loose", ANG, 4.0, SL), ("thats rhythm", CHX, 348.0, dict(slow=0.5))],
    "2d": [("at 14 he cleared", P492, 18.0, {}), ("at 15 he ran", STB, 100.0, {}), ("and vaulted", AFR, 58.0, {})],
    "2e": [("at 16 he did a whole", AFR, 330.0, {}), ("most kids got one", AFR, 388.0, {}), ("he had damn near", AFR, 396.0, SLB)],
    "3a": [("now here go the weekend", PVF, 2.0, AMB), ("april 1st", PVF, 10.0, {}), ("going against", P556, 0.0, {})],
    "3b1": [("then he went and cleared", PVF, 19.0, dict(slow=0.5)), ("he was only", PVF, 28.0, {})],
    "3b2": [("at the time that was", PVF, 76.0, {}), ("and he took the under", PVF, 140.0, SL)],
    "3c": [("and the same week", U18, 16.0, AMB), ("win the under", U18, 91.0, SL), ("one of his old vault", AFR, 52.0, {})],
    "3d": [("then that summer", ANG, 0.0, AMB), ("and raced their youth", ANG, 16.0, {}), ("in the 110 hurdles", ANG, 8.0, SL),
           ("best ever in the world", ANG, 70.0, {})],
    "3e": [("and these aint", ANG, 22.0, SL), ("youth hurdles is", H16, 12.0, {}), ("the crowd stood up", CHX, 8.0, {}),
           ("like he was already", ANG, 37.5, SL)],
    "4a": [("so now you got two", CHX, 84.0, {}), ("he grew up in one", AFR, 16.0, {}), ("he trained with the", AFR, 172.0, {}),
           ("but his mamas side", CHX, 104.0, {})],
    "4b": [("and they aint play", CHX, 236.0, {}), ("they brought him and his mama", CHX, 245.0, {}), ("showed them the gyms", CHX, 272.0, {})],
    "4c": [("they set up a session", CHX, 336.0, {}), ("one of them a world", CHX, 372.0, {}), ("and they had something", CHX, 384.0, {}),
           ("a home olympics", CHX, 432.0, SLB)],
    "4d": [("in january", CHX, 480.0, {}), ("the folks back home", AFR, 16.0, BW), ("wasnt no beef", CHX, 484.0, SLB)],
    "4e": [("years later", LAN, 503.0, {}), ("a big part of him", CHX, 210.0, {}), ("and honestly", CHX, 216.0, SL)],
    "4f": [("and he aint waste", MIR, 1.0, {}), ("he ran", MIR, 6.0, SL), ("under 20 world", MIR, 19.0, {})],
    "5a": [("but the race that", TAL, 288.0, SL), ("world under 20", M6, 2.0, {}), ("sasha 19 and he already", TAL, 304.0, {}),
           ("from the month before", TAL, 384.0, SL)],
    "5b": [("first you got to", H16, 14.0, SL), ("the men hurdles", F99, 0.0, {}), ("same spacing", F87, 0.0, {})],
    "5c": [("so in the semi", M6, 60.0, {}), ("and break the junior", M6, 90.0, {}), ("everybody thinking", M6, 120.0, BW)],
    "5d": [("next day is the final", TAL, 248.0, BWS), ("he couldnt even get", CHX, 348.0, dict(bw=1, slow=0.5))],
    "5e0": [("and in that final", M6, 10.0, BW), ("he went out there", WA, 10.6, dict(slow=0.5, amb=1)), ("and ran the fastest", MNF, 0.0, SL)],
    "5e": [("he go out and run", WA, 14.4, dict(slow=0.6)), ("he took two tenths", MNF, 3.0, {}), ("on a hip", MNF, 7.0, SL)],
    "5f": [("here go the part", F00, 0.0, {}), ("you cant line them up", F99, 4.0, {}), ("still it told you", MNF, 2.0, SL)],
    "5g": [("and he knew it", MNF, 5.0, {})],
    "6a": [("and thats where", F99, 0.0, {}), ("his first year on the big", STR, 16.0, {}), ("he still won his national", F87, 0.0, {}),
           ("but the hurdles was higher", STR, 36.0, {}), ("and every mistake", STR, 52.0, BW)],
    "6b": [("at the continental", F99, 2.0, {}), ("coming to the last hurdle", SLIP, 33.0, o(BWS)), ("and finished last", F99, 6.0, BW)],
    "6c": [("2023 was better", MHO, 2.0, {}), ("ran a pb", F95, 0.0, {}), ("and made the final", F87, 2.0, {})],
    "6d": [("thats good", MHO, 156.0, {}), ("but when you ran", MNF, 8.0, BW), ("and thats the trap", AFR, 34.0, BWS)],
    "6e": [("he said it himself", AFR, 389.0, BW), ("a lot of kids", H16, 12.0, BWS), ("he aint want", AFR, 397.0, SL)],
    "7a": [("now its 2024", ABC, 0.0, {}), ("the olympics at home", ABC, 10.0, {}), ("he on billboards", RB, 3.0, {}),
           ("sponsors lined up", ABC, 14.0, {}), ("they calling him", ABC, 16.0, {}), ("the pressure was real", SLA, 656.0, SL)],
    "7b1": [("and his body already", SLA, 744.0, {}), ("and he skipped", SLA, 672.0, BW)],
    "7b2": [("then at nationals", SLIP, 17.0, SL), ("and he still came back", SLIP, 22.0, {})],
    "7c": [("a week later", STR, 52.0, {}), ("and won by a photo", F00, 0.0, {}), ("that was his first ever", STR, 42.0, SL)],
    "7d": [("then the olympics came", SLA, 776.0, BW), ("in the first round", SLA, 700.0, BW), ("he was out", SLA, 792.0, BWS)],
    "7e": [("home olympics", F95, 0.0, BW), ("grant holloway won it", F87, 0.0, BW)],
    "7f": [("months later", SLA, 720.0, {}), ("it was mental", SLA, 656.0, BW), ("he said sasha was supposed", SLA, 690.0, BW)],
    "7g": [("now thats his coachs", LAD, 136.0, {}), ("but he also passed", SLA, 680.0, BWS)],
    "8a": [("and here go what", F00, 0.0, {}), ("sasha won at the golden", RB, 4.0, {}), ("then he ran", STR, 16.0, {}), ("second to holloway", F87, 3.0, {})],
    "8b": [("days later at a smaller", STR, 20.0, {}), ("he beat grant holloway", RB, 10.0, {})],
    "8c": [("and then the season final", ABC, 22.0, SL), ("sasha won it in", ABC, 76.0, {}), ("a month after the worst", ABC, 92.0, SL)],
    "8d": [("so dont let nobody", ABC, 28.0, {}), ("he just aint do it on", ABC, 30.0, BWS)],
    "9a": [("started like the comeback", GST, 4.0, {}), ("he signed with", GST, 8.0, {}), ("in april he won", GST, 58.0, AMB),
           ("a hundred thousand dollars", GST, 176.0, {})],
    "9b": [("a month later he", CP, 4.0, {}), ("his best time ever", CP, 120.0, {}), ("at 22 he finally", CP, 184.0, SL)],
    "9c": [("then it stopped", OWN, 13.0, o(BW, NC)), ("reports said both", OWN, 17.0, o(BW, NC)), ("he was out most", OWN, 128.0, BW)],
    "9d": [("he came back in august", OWN, 240.0, {}), ("made the world team", OWN, 376.0, {}), ("but in september", CWA, 18.0, {}),
           ("and pulled up with", CWA, 0.0, BW)],
    "9e": [("he went to warm up", CWB, 0.0, BW), ("he said if he ran", CWB, 70.0, BW), ("that heat was the last", CWB, 96.0, BWS)],
    "10a": [("so where did he go", LAN, 8.0, {}), ("and he aint line up", LAN, 120.0, {}), ("the world rankings", LAN, 300.0, BW)],
    "10b": [("back in november", LAN, 600.0, {}), ("starting over from zero", LAN, 620.0, {}), ("that season aint come", LAN, 740.0, BW)],
    "10c": [("and while he was gone", OWN, 128.0, BW), ("ran 12", BRN, 18.0, dict(slow=0.6)), ("same number", MNF, 1.0, SL)],
    "10d": [("record fell too", STA, 46.0, BW), ("the whole event moved on", GST, 36.0, {}), ("while sasha was on the", OWN, 128.0, BWS)],
    "10e": [("now let me be straight", LAN, 132.0, {}), ("some websites", LAN, 420.0, {}), ("so i aint gonna", LAN, 480.0, BW)],
    "10f": [("what we do know", AWD, 20.0, {}), ("the world athletics awards", AWD, 42.0, {}), ("he aint hiding", AWD, 68.0, {}),
            ("he just aint racing", AWD, 56.0, {})],
    "11a": [("so is it over", LAN, 840.0, {}), ("aries merritt set", F00, 0.0, {}), ("hurdlers can get better", OWN, 300.0, SL)],
    "11b": [("and sasha already proved", GST, 74.0, {}), ("beat the olympic champ", GST, 82.0, {}), ("that aint a kid who", GST, 86.0, SL)],
    "11c": [("but talent dont heal", OWN, 84.0, BW), ("to me thats the real", AFR, 34.0, BW), ("being the greatest teenager", MNF, 1.0, BW),
            ("and the second one", CWB, 0.0, BW)],
    "11d": [("he told everybody", ABC, 84.0, {}), ("he wanted a legacy", ABC, 80.0, SL)],
    "11e": [("so have we already seen", AFR, 388.0, SLB), ("or is the greatest chapter", GST, 88.0, SLB)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMBQ = lambda t0, t1, nm, g: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o_ = dict(o_)
            S(t, src, ss, crop=o_.pop("crop", CROPS_.get(src)), **o_)
    at = lambda ph, p: a(ph, PART[p] - 0.6)
    CH = lambda ph, p, num, l1, l2, sub, lit: O(at(ph, p) + 0.02, 3.4, ("chapter", num, l1, l2, sub, lit))
    BOARD = lambda t, dur, rows, head: O(t, dur, ("board", rows, head))
    # ---- cold open
    O(at("by", "1b") + 0.4, 3.4, ("date", "Sasha Zhoya", "hurdler · sprinter · pole vaulter"))
    # ---- 01 the kid who could do everything
    CH("he was born in june", "2a", "01", "the kid who", "could do everything", "Perth, Western Australia · 2002 – 2018", 0)
    O(at("his mama from one", "2a"), 4.0, ("iname", SZ, "born June 2002", "French mother · Zimbabwean father · raised in Perth"))
    O(at("at 14 he cleared", "2d") + 0.3, 3.6, ("label", "4.92", "pole vault · age 14", "Australian U16 record", 820, 640))
    NUM(at("at 15 he ran", "2d") + 0.4, 3.4, "21.09", "200 meters · age 15", "and 5.10 in the pole vault", "AGE 15")
    NUM(at("at 16 he did a whole", "2e") + 1.2, 3.6, "7271", "points · decathlon · age 16", "10 events in 2 days", "AGE 16")
    # ---- 02 a once-in-a-generation prodigy
    CH("now here go the weekend", "3a", "02", "a once-in-a-", "generation prodigy", "Sydney · Angers · 2019", 1)
    O(at("april 1st", "3a"), 3.4, ("date", "April 1, 2019", "Australian U20 Championships · Sydney"))
    O(at("then he went and cleared", "3b1") + 0.6, 4.2, ("label", "5.56", "pole vault · age 16", "world U18 best at the time", 980, 620))
    AMBQ(at("now here go the weekend", "3a"), at("so now you got two", "4a"), "stadium", 0.14)
    NUM(at("win the under", "3c") + 0.2, 3.4, "13.05", "110m hurdles · age 16", "U18 title · Australian Championships · Sydney · April 2019", "U18 TITLE")
    NUM(at("in the 110 hurdles", "3d"), 3.8, "12.87", "110m hurdles · youth height 91.4 cm", "world U18 best · Angers, France · July 2019", "AGE 17")
    # ---- 03 australia vs. france
    CH("so now you got two", "4a", "03", "australia", "vs. france", "Perth → Paris · 2019 – 2020", 2)
    O(at("in january", "4d"), 3.4, ("date", "January 2020", "Sasha Zhoya chooses France"))
    NUM(at("he ran", "4f") + 0.2, 3.6, "7.34", "60m hurdles · indoors", "world U20 record · Miramas · February 2020", "3 WEEKS LATER")
    # ---- 04 the race that changed everything
    CH("but the race that", "5a", "04", "the race that", "changed everything", "World U20 Championships · Nairobi · August 2021", 3)
    O(at("first you got to", "5b") + 0.3, 7.6, ("heights",))
    NUM(at("so in the semi", "5c") + 0.3, 3.6, "12.93", "110m hurdles · U20 semi-final", "world U20 record · August 20, 2021", "U20 SEMI")
    SFX(at("next day is the final", "5d"), "heartbeat", 0.30)
    SFX(at("he went out there", "5e0") - 0.25, "pistol", 0.28)
    AMBQ(at("he went out there", "5e0"), at("he took two tenths", "5e"), "crowd_rise", 0.22)
    NUM(at("he go out and run", "5e") + 0.1, 4.2, "12.72", "110m hurdles · age 19", "world U20 record · Nairobi · August 21, 2021", "U20 FINAL")
    NUM(at("the men world record", "5f") + 0.3, 3.6, "12.80", "men's world record · 106.7 cm hurdles", "Aries Merritt · 2012", "SENIOR HURDLES")
    # ---- 05 the brutal reality of professional athletics
    CH("and thats where", "6a", "05", "the brutal reality of", "professional athletics", "Senior hurdles · 106.7 cm · 2022 – 2023", 4)
    SFX(at("he hit it", "6b") - 0.05, "hurdle_hit", 0.36)
    O(at("at the continental", "6b") + 0.2, 3.4, ("date", "August 2022", "European Championships final · Munich"))
    NUM(at("ran a pb", "6c") + 0.2, 3.6, "13.15", "110m hurdles · personal best", "World Championships semi-final · Budapest · August 2023", "AGE 21")
    NUM(at("6th in the world", "6c"), 3.0, "6th", "World Championships final", "Budapest · August 2023", "AGE 21")
    # ---- 06 the olympics were supposed to be his moment
    CH("now its 2024", "7a", "06", "the olympics were", "supposed to be his moment", "Paris · 2024", 5)
    NUM(at("he ran", "7c") + 0.2, 3.6, "13.15", "from lane 8 · won by a photo finish", "Paris · July 2024", "FIRST CIRCUIT WIN")
    BOARD(at("in the first round", "7d") + 0.1, 6.0, [("R1", "round 1 · 3rd in heat", "13.43", 0), ("SF", "semi-final · 4th", "13.34", 1)], "Paris 2024 · 110m hurdles")
    NUM(at("grant holloway won it", "7e") + 0.4, 3.0, "12.99", "Grant Holloway · Olympic champion", "Paris 2024 final", "THE FINAL")
    O(at("months later", "7f") + 0.4, 4.6, ("title", "His coach Ladji Doucouré · Eurosport · December 2024", "“The failure in Paris isn't physical, it's mental.”"))
    O(at("you asking me", "7g") - 0.1, 5.2, ("quote", "You're asking me to be a prodigy, but I never promised you a medal.",
                                              "Sasha, as relayed by Ladji Doucouré · Eurosport · 2024"))
    NUM(at("then he ran", "8a") + 0.2, 3.4, "13.10", "110m hurdles · new personal best", "2nd to Grant Holloway · 2024", "AFTER PARIS")
    BOARD(at("he beat grant holloway", "8b") + 0.3, 4.4, [("1", "Sasha Zhoya", "13.22", 1), ("2", "Grant Holloway", "13.23", 0)], "3 days later · 2024")
    NUM(at("sasha won it in", "8c") + 0.2, 3.6, "13.16", "season final · 1st", "Brussels · September 2024", "SEASON CHAMPION")
    O(at("in april he won", "9a"), 3.4, ("date", "April 2025", "Grand Slam Track · Kingston, Jamaica"))
    NUM(at("his best time ever", "9b") - 0.8, 3.6, "13.06", "110m hurdles · personal best", "Grand Slam Track Miami · May 2025 · plus 10.36 in the 100m", "AGE 22")
    O(at("late may", "9c"), 3.4, ("date", "Late May 2025", "withdraws · both Achilles inflamed (reports)"))
    O(at("but in september", "9d"), 3.4, ("date", "September 2025", "World Championships · Tokyo · heat: 13.43"))
    # ---- 07 where did sasha zhoya go?
    CH("so where did he go", "10a", "07", "where did", "sasha zhoya go?", "2025 – 2026", 6)
    AMBQ(at("so where did he go", "10a"), at("and while he was gone", "10c"), "wind", 0.12)
    O(at("the world rankings", "10a") + 0.2, 3.6, ("title", "World Athletics results · 2026", "0 races."))
    NUM(at("ran 12", "10c") + 0.3, 3.4, "12.72", "Le'Ezra Brown · USA", "World U20 Championships · Eugene · August 2026", "SHARED RECORD")
    NUM(at("record fell too", "10d") + 0.3, 3.4, "12.75", "men's world record", "Ja'Kobe Tharp · June 2026", "NEW RECORD")
    O(at("some websites", "10e"), 4.0, ("title", "Reason for the 2026 absence", "No official word."))
    O(at("the world athletics awards", "10f") + 0.4, 3.6, ("title", "World Athletics Awards · late November 2026", "On stage. Not on the track."))
    # ---- 08 is the story really over?
    CH("so is it over", "11a", "08", "is the story", "really over?", "December 2026 · age 24", 7)
    NUM(at("aries merritt set", "11a") + 0.3, 3.4, "27", "Aries Merritt's age at his 12.80", "world record · Brussels · 2012", "LATE BLOOMER")
