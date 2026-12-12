"""EDL for "What Happened to Noah Lyles' Brother?" (Josephus Lyles, Dec 2026). Identity "The Next Lane Over" (jl_kinds.py).
Shape: cold open on 17-year-old Josephus ("we gonna be in the 2016 Olympics") -> 7 chapters -> closes on Josephus in his own words.
Footage rules: no NBC / Olympic / Diamond League / RunnerSpace / FloTrack / MileSplit / NCAA / ESPN broadcasts. Monaco 2020 (DL) is text only.
dcnn22 26-34 s is a championship broadcast insert: banned. Skipped as unsafe: ls_2035 (TV ticker), tro_hill (Canal+), scs26 (unknown origin),
rr_100 (animation), omat_a/omat_b (Mary Omatiga's March 2023 NBC Sports interview: NBC, banned), ls_1014 (race clip of unknown broadcast origin), br_hill.
rbr20 (Zoom call with sponsor banner) plays as audio over B-roll with the words on screen."""

DJ, DN, TCW, PEN, D15, WJ = "doc_jo", "doc_noah", "tcw_inv", "penn16", "diane15", "wjla15"
PUR, TAH, VUE, TEE = "pure21", "tah_rec", "vue25", "tee24"
TSE, TSC, DC, FND, WED, TMH = "ts_emo", "ts_char", "dcnn22", "foundation", "wed26", "tm_hill"
R23, R20, CHP, P18 = "rbr23", "rbr20", "chap24", "ph_usatf18"
TT = "TC Titan Documentaries · 2016"
TAGS = {DJ: "Race To Gold · " + TT, DN: "Race To Gold · " + TT, TCW: "T.C. Williams Invitational · " + TT, PEN: "Penn Relays · " + TT,
        D15: "WUSA9 · Alexandria, Virginia · 2015", WJ: "ABC 7 WJLA · 2015", PUR: "fan video · Pure Athletics Spring Invitational · 2021",
        TAH: "TRACK: All-Access · 2024", VUE: "VueMotion · 2025", TEE: "Real Talk with Tee · 2024",
        TSE: "TrueSport · 2022", TSC: "TrueSport · 2022", DC: "DC News Now · October 2022", FND: "Noah Lyles · YouTube · 2023",
        WED: "Lyfe wise · 2026", TMH: "fan video · Austin, Texas · June 2025", R23: "RunBlogRun · Las Vegas · 2023", R20: "RunBlogRun · 2020",
        CHP: "Andre Chapman Jr. · 2024", P18: "Photo: jenaragon94 · CC BY 2.0 · Wikimedia Commons · USATF Championships 2018"}
CROPS_ = {TMH: "crop=iw:ih*0.78:0:ih*0.22", DC: "crop=iw*0.9:ih*0.9:iw*0.05:0"}
VERTCROP = set()
LAND = set()
ALL = [(0, 99999)]
BANNED_ = {DC: [(25.5, 34.5)], R20: ALL, "ls_2035": ALL, "tro_hill": ALL, "scs26": ALL, "rr_100": ALL, "ls_1014": ALL, "br_hill": ALL, "omat_a": ALL, "omat_b": ALL,
           DJ: [(26.8, 99)], DN: [(31.0, 99)], PEN: [(0, 3.5)]}

PRE_SB = (DJ, 3.38, 8.06, TAGS[DJ], dict(subs=1, name=("Josephus Lyles", "age 17", "Race To Gold · 2016")))

JL, NL = "Josephus Lyles", "Noah Lyles"
FIX = [("Liles", "Lyles"), ("Lyle", "Lyles"), ("Las Vegas Sports Foundation", "Lyles Brothers Sports Foundation"), ("Pemba", "Penn")]
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("josephus most folks", "1c"), DN, 3.18, 8.96, TAGS[DN], dict(subs=1, name=(NL, "age 18", "Race To Gold · 2016"))),
    (("they both went to", "3a"), D15, 11.65, 32.01, TAGS[D15], dict(subs=1, name=("Noah & Josephus", "high school juniors", "Alexandria · 2015"))),
    (("he won the national high school", "3e"), D15, 52.91, 56.33, TAGS[D15], dict(raw=1, subs=1, name=(JL, "age 16", "T.C. Williams High School"))),
    (("so the plan for 2016", "4a"), D15, 89.37, 106.39, TAGS[D15], dict(raw=1, subs=1)),
    (("2020 the world shut down", "6a"), R20, 142.32, 150.50, TAGS[R20], dict(raw=1, vsrc=TAH, vss=0.0, subs=1, name=(JL, "on 2020", "RunBlogRun · 2020"))),
    (("so in 2021 he made", "6b"), R20, 308.76, 319.55, TAGS[R20], dict(raw=1, vsrc=PUR, vss=2.0, subs=1)),
    (("but he got fifth", "7b"), R23, 39.38, 53.88, TAGS[R23], dict(raw=1, subs=1, name=(JL, "on 2022", "RunBlogRun · Las Vegas · 2023"))),
    (("he got put in the relay", "7c"), R23, 574.95, 581.05, TAGS[R23], dict(raw=1, subs=1)),
    (("later on he ran", "7d"), R23, 670.72, 677.00, TAGS[R23], dict(raw=1, subs=1)),
    (("then it started slipping", "8a"), DC, 39.97, 49.17, TAGS[DC], dict(subs=1, name=(NL, "key to the city", "Alexandria · October 2022"))),
    (("2024 olympic trials again", "8b"), TEE, 1.36, 12.32, TAGS[TEE], dict(raw=1, subs=1, name=(JL, "2024 season opener", "Real Talk with Tee"))),
    (("and then came 2025", "9a"), TSE, 14.58, 30.48, TAGS[TSE], dict(raw=1, name=(JL, "on fear before a race", "TrueSport · 2022"))),
    (("tyreke ran 1010", "9c"), TMH, 5.0, 14.0, TAGS[TMH], dict(raw=1, rec=1)),
    (("2026 he came back", "10a"), VUE, 16.35, 21.75, TAGS[VUE], dict(raw=1, subs=1, name=("VueMotion analyst", "biomechanics assessment", "2025"))),
    (("so what happened to noah", "11a1"), FND, 14.96, 26.24, TAGS[FND], dict(subs=1, name=(JL, "Lyles Brothers Sports Foundation", "2023"))),
    (("1993 is faster than", "11b"), TSC, 9.78, 19.70, TAGS[TSC], dict(raw=1, name=(JL, "on character", "TrueSport · 2022"))),
    (("END", "11d"), R23, 1515.70, 1523.22, TAGS[R23], dict(raw=1, subs=1, name=(JL, "on what he can still run", "RunBlogRun · 2023"))),
]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = sb[5].get("subfix", []) + FIX
PRE_SB[4]["subfix"] = FIX

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1)
def o(*ds, **kw):
    r = {}
    for d in ds: r.update(d)
    r.update(kw); return r
BEATS = {
    "1a": [("START", DJ, 3.38, {}), ("talking about him", DJ, 10.5, SL), ("while they still", DN, 12.5, SL)],
    "1b": [("his big brother is", DN, 4.0, {}), ("got olympic gold now", DC, 18.0, {}), ("and his face on", DC, 40.0, {})],
    "1c": [("josephus most folks", DJ, 4.5, BW), ("and i aint gonna hold", DJ, 18.0, SL), ("he was the one", TCW, 44.5, SLB)],
    "1d": [("so what happened to", DJ, 6.5, BWS)],
    "2a": [("they grew up in", D15, 58.0, {}), ("they daddy kevin", D15, 79.0, {}), ("they momma keisha", D15, 84.0, {})],
    "2b": [("their parents let them", D15, 60.0, {}), ("basketball soccer", D15, 0.5, {}), ("track came later", D15, 4.0, SL)],
    "2c": [("and here go the part", WJ, 15.0, {}), ("back in 2012", D15, 18.0, {}), ("he watched", D15, 44.0, SL)],
    "2d": [("noah said it himself", DN, 4.5, {}), ("his brother had the dream", DJ, 4.0, SL)],
    "2e": [("and josephus said one", DJ, 12.0, {}), ("so they was pushing", D15, 29.0, SL)],
    "3a": [("they both went to", TCW, 5.5, {}), ("josephus only a year", TCW, 9.0, {}), ("so they basically", D15, 35.0, SL)],
    "3b": [("summer of 2014", DJ, 14.0, {}), ("on the first day of", TCW, 13.9, {}), ("youngest dude on", DJ, 22.0, SL)],
    "3c": [("they put him on", DJ, 11.0, SL), ("the fastest opening", TCW, 44.5, SL), ("years old with a world", DJ, 15.0, {})],
    "3d": [("next summer at the", DJ, 16.5, {}), ("and bronze in the", TCW, 47.0, SL)],
    "3e": [("he won the national", TCW, 50.0, {}), ("honestly if you look", D15, 74.0, SL), ("better prospect", DJ, 5.0, BW)],
    "4a": [("so the plan for", DJ, 20.0, {}), ("both of them go to", DN, 20.0, SL)],
    "4b": [("josephus qualified", DJ, 19.5, BW), ("then he tore his quad", DJ, 22.0, o(BW, slow=0.4)), ("said the muscle came", DJ, 23.0, BWS)],
    "4c": [("trials no world", DJ, 13.5, BW), ("went to the trials", DN, 14.0, {}), ("won world under 20", DN, 22.0, SL)],
    "4d": [("on josephus", PEN, 6.0, {}), ("both brothers turned pro", DC, 8.0, {}), ("college completely", PEN, 20.0, {})],
    "4e": [("had already committed", DN, 6.0, {}), ("still had his senior", TCW, 61.0, {}), ("coming off a torn", DJ, 20.5, BWS)],
    "4f1": [("honestly i really feel", R23, 120.0, BW)],
    "4f2": [("go pro youre getting", TAH, 0.5, {}), ("but your body", TAH, 7.0, BWS)],
    "5a": [("first few years as", R23, 200.0, {}), ("he got silver at the", P18, 0.0, {})],
    "5b": [("he ran 4509", P18, 3.0, SL), ("made the final at", R23, 300.0, {})],
    "5c": [("same year noah won", PEN, 34.0, {}), ("already a grown man", DC, 36.0, {}), ("still finding his way", R23, 400.0, BW)],
    "5d": [("2019 josephus aint even", R23, 1150.0, BW), ("that fall noah won", DC, 40.0, {})],
    "5e": [("think about that", DJ, 4.5, BWS), ("you sitting at home", R23, 1200.0, BW)],
    "6a": [("that summer had a", PUR, 10.0, {}), ("brothers ran 1-2", PUR, 20.0, SL), ("noah first josephus", PUR, 38.0, {})],
    "6b": [("left the 400", PUR, 4.0, SL), ("started training in", TAH, 2.0, {})],
    "6c": [("at the olympic trials", PUR, 28.0, {}), ("and missed the final", PUR, 44.0, BW)],
    "6d": [("and thats the part", DC, 42.0, {}), ("noah got bronze", DC, 14.0, {}), ("about his brother not", DJ, 6.0, BWS), ("said its been", DC, 46.0, {})],
    "7a": [("was his best year", PUR, 12.0, SL), ("he ran 1993", PUR, 22.0, SLB), ("under 20 seconds", PUR, 50.0, {}), ("on't care what", R23, 500.0, {})],
    "7b": [("but he got fifth", R23, 545.0, BW), ("in america fifth", R23, 556.0, BW)],
    "7c": [("got put in the relay", R23, 600.0, {}), ("home soil", R23, 620.0, {}), ("they aint never put", R23, 630.0, BW)],
    "7d": [("later on he ran", VUE, 104.0, SL), ("bronze in the 200", PUR, 6.0, {}), ("medal he ever got", R23, 700.0, {})],
    "7e": [("and that october", DC, 8.0, {}), ("key to the city", DC, 16.0, {})],
    "8a": [("he went out in the first", TAH, 4.0, BW), ("same summer noah won", DC, 52.0, {})],
    "8b": [("he made the semis", TEE, 14.0, {}), ("both finals", TEE, 27.0, BW), ("noah won the trials", DC, 44.0, {})],
    "8c": [("started working with", TSE, 40.0, {}), ("he was having a real", TSC, 9.0, {}), ("doing it on the track", TSE, 60.0, BW)],
    "9a": [("was supposed to race", TMH, 0.0, {}), ("noah pulled out", DN, 6.0, {})],
    "9b": [("lined up against", TMH, 2.0, SL), ("same heat", TMH, 0.0, {}), ("everybody got their phones", TMH, 3.5, {})],
    "9c": [("josephus ran 1025", TMH, 9.0, BWS), ("a football player beat", TMH, 12.0, BW), ("the internet ran", TMH, 16.0, BW)],
    "9d": [("now hold up", TMH, 4.0, SLB), ("been one of the fastest", TMH, 6.0, SL), ("had only raced the 100", VUE, 120.0, {}),
           ("dont nobody remember", TMH, 10.0, BWS)],
    "10a": [("2026 he came back", VUE, 34.0, {}), ("first race back", VUE, 60.0, {}), ("before he went out", VUE, 47.0, BW)],
    "10b": [("first round of the 200", VUE, 118.0, BW), ("noah won the 100", DC, 38.0, {})],
    "10c": [("he said its been", TAH, 0.0, {}), ("taking it day by day", TAH, 8.0, SL)],
    "10d": [("aint raced since july", VUE, 25.0, BW), ("still with adidas", PEN, 9.0, {}), ("ranked round 200", VUE, 103.0, BWS)],
    "10e": [("the track he good", WED, 0.0, {}), ("got engaged to", WED, 4.0, {}), ("college titles", WED, 9.0, {}), ("him and noah got", FND, 0.0, {})],
    "11a1": [("so what happened to", DJ, 6.0, BWS), ("aint fall off", R23, 900.0, {})],
    "11a2": [("got hurt at the worst", DJ, 21.0, BWS), ("ned pro at 18", PEN, 12.0, {}), ("in the shadow", DC, 40.0, SL)],
    "11b": [("1993 is faster", PUR, 22.0, SLB), ("where else he a star", R23, 1000.0, {}), ("last name with", DC, 44.0, {})],
    "11c": [("going pro that early", DJ, 4.0, BWS), ("healthy and winning", DC, 38.0, {}), ("was still hurt", DJ, 23.5, BWS)],
    "11d": [("28 and hes still", TAH, 3.0, {}), ("dont sound like a dude", R23, 1460.0, {})],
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
    O(at("talking about him", "1a") + 0.3, 4.0, ("iname", JL, "the little brother", "born July 22, 1998"))
    O(at("his big brother is", "1b") + 0.3, 4.0, ("iname", NL, "Olympic 100m champion · Paris 2024", "born July 18, 1997"))
    # ---- 01 a track family
    CH("they grew up in", "2a", "01", "a track", "family", "Alexandria, Virginia · 1997 – 2013", 0)
    O(at("they daddy kevin", "2a") + 0.2, 3.6, ("iname", "Kevin Lyles", "world 4x400 gold · 1995", "the father"))
    O(at("back in 2012", "2c"), 3.4, ("date", "Summer 2012", "Kirani James wins the Olympic 400m"))
    # ---- 02 the better prospect?
    CH("summer of 2014", "3b", "02", "the better", "prospect?", "Eugene · Cali · 2014 – 2015", 1)
    O(at("on the first day", "3b"), 3.4, ("date", "July 22, 2014", "turns 16 · World U20 Championships · Eugene"))
    NUM(at("he let it off in", "3c") + 0.2, 3.6, "46.6", "4x400 leadoff split · age 16", "World U20 gold · Eugene · 2014", "FASTEST LEG")
    NUM(at("he got silver in the 400", "3d") + 0.2, 3.6, "45.46", "400m · silver", "World Youth Championships · Cali · 2015", "AGE 16")
    NUM(at("and bronze in the 200", "3d") + 0.3, 3.0, "20.74", "200m · bronze", "World Youth Championships · Cali · 2015", "AGE 16")
    # ---- 03 the plan
    CH("so the plan for", "4a", "03", "the", "plan", "2016 · the Olympic Trials as high schoolers", 2)
    SFX(at("then he tore his quad", "4b") - 0.05, "heartbeat", 0.30)
    NUM(at("said the muscle came", "4b") + 0.4, 3.8, "3–4 cm", "quadriceps · torn off the bone", "spring 2016 · age 17", "THE INJURY")
    BOARD(at("went to the trials", "4c") + 0.2, 5.0, [("4th", "Noah · Olympic Trials 200m", "20.09", 1), ("1st", "Noah · World U20 100m", "10.17", 1),
                                                    ("—", "Josephus · injured", "DNS", 2)], "Summer 2016")
    O(at("both brothers turned pro", "4d"), 3.4, ("date", "July 22, 2016", "both brothers sign with adidas"))
    # ---- 04 the next lane over
    CH("first few years as", "5a", "04", "the next", "lane over", "2017 – 2021", 3)
    NUM(at("he ran 4509", "5b") + 0.2, 3.6, "45.09", "400m · personal best", "2018 · still his best ever", "AGE 19")
    O(at("that fall noah won", "5d") + 0.2, 3.4, ("date", "October 2019", "Noah · world 200m champion · Doha"))
    NUM(at("noah first josephus", "6a") + 0.2, 3.4, "20.30", "200m · 2nd behind Noah", "Monaco · August 2020", "1 – 2")
    NUM(at("2028 and missed", "6c") - 0.4, 3.4, "20.28", "200m · semi-final", "Olympic Trials · Eugene · June 2021", "OUT")
    # ---- 05 the best year
    CH("was his best year", "7a", "05", "the best", "year", "2022", 4)
    NUM(at("he ran 1993", "7a") + 0.2, 4.0, "19.93", "200m · personal best", "USATF Championships · Eugene · June 2022", "5TH")
    O(at("got put in the relay", "7c") + 0.3, 4.2, ("title", "World Championships · Eugene · July 2022", "Relay pool. 0 races."))
    NUM(at("he ran 1003", "7d") + 0.2, 3.2, "10.03", "100m · personal best", "2022", "")
    NUM(at("bronze in the 200", "7d") + 0.3, 3.4, "20.18", "200m · bronze", "NACAC Championships · Freeport · August 2022", "ONLY MEDAL")
    O(at("and that october", "7e") + 0.2, 3.4, ("date", "October 10, 2022", "key to the city · Alexandria, Virginia"))
    O(at("and in america fifth", "7b"), 4.0, ("compare", [("USATF 200m · 2022", "1st · 19.67", "5th · 19.93")], "Same race, next lane over"))
    # ---- 06 the headline
    O(at("he went out in the first", "8a"), 3.4, ("date", "July 2023", "USATF Championships · out in round 1"))
    BOARD(at("he made the semis", "8b") + 0.2, 4.6, [("100m", "Josephus · semi-final", "out", 2), ("200m", "Josephus · semi-final", "out", 2),
                                                   ("100m", "Noah · Olympic Trials", "1st", 1)], "Olympic Trials · June 2024")
    CH("and then came 2025", "9a", "06", "the", "headline", "Austin, Texas · June 2025", 5)
    AMBQ(at("lined up against", "9b"), at("now hold up", "9d"), "crowd_rise", 0.18)
    BOARD(at("josephus ran 1025", "9c") - 0.2, 5.2, [("", "Tyreek Hill", "10.10w", 0), ("", "Josephus Lyles", "10.25w", 2)], "100m heat · June 2025 · wind +2.7")
    NUM(at("win was way over", "9d") + 0.3, 3.8, "+2.7", "wind · meters per second", "legal limit for records: +2.0", "WIND-AIDED")
    # ---- 07 what happened?
    O(at("2026 he came back", "10a") + 0.3, 3.4, ("date", "2026", "back from Achilles problems"))
    BOARD(at("first round of the 200", "10b") + 0.1, 4.4, [("100m", "semi-final", "10.16w", 2), ("200m", "round 1", "21.14", 2)], "USATF Championships · 2026")
    NUM(at("ranked round 200", "10d") + 0.3, 3.6, "#214", "world ranking · 200m", "December 2026 · no race since July", "")
    O(at("got engaged to", "10e") + 0.3, 3.8, ("iname", "Anglerne Annelus", "sprinter · engaged September 2025", "Josephus's fiancée"))
    CH("so what happened to", "11a1", "07", "what", "happened?", "December 2026 · age 28", 6)
    O(at("in the shadow", "11a2") - 0.6, 8.6, ("compare", [("2016", "World U20 gold", "torn quad"), ("2018", "national 100m champ", "6th · 400m"),
                                                         ("2019", "world 200m champ", "no final"), ("2022", "world 200m champ", "5th · 19.93"),
                                                         ("2024", "Olympic 100m champ", "semi-finals")]))
    NUM(at("1993 is faster", "11b") + 0.2, 3.4, "19.93", "200m · his best", "faster than most men who ever ran it", "")
