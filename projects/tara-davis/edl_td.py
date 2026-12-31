"""EDL for the Tara Davis video (Dec 2026). Identity "THE BOARD" (td_kinds.py): foul-flag red, runway sand, measuring tape.
Angle (user): Tara and Hunter act bigger than the sport. Shape: cold open on Hunter "they're gonna have to DQ me on live TV" ->
1 who they are -> 2 the THC test and the vlog -> 3 Michael Johnson / Grand Slam -> 4 Hunter's block DQ -> 5 the foul, "the villain"
-> 6 the pattern. Footage rules: no NBC (Access Hollywood is NBCU: never used), no Olympic/World Champs/Diamond League/RunnerSpace/Flo/
NCAA broadcasts; trackoholic (broadcast replay) never used; shacarri_ie only its press-conference / USOPC card seconds (no NBC);
own_* are the user's own uploads: only the original car video (0-90 s), the tweet and the GST interview stills.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
TAGS = {"addressing": "Tara and Hunter · YouTube, May 1, 2023", "bothdq": "Tara and Hunter · YouTube, July 2026",
        "whathappened": "Hunter Davis · YouTube, July 2026", "citius_usas": "CITIUS Mag · July 2026",
        "rsg_gst": "Ready Set Go · August 2025", "own_mj": "Instagram · November 2024", "meet_vlog23": "Tara and Hunter · YouTube, Feb 2023",
        "olympic_day": "Tara and Hunter · YouTube, Aug 2024", "worldchamp_home": "Tara and Hunter · YouTube", "drugtest_vlog": "Tara and Hunter · YouTube",
        "tyt_news": "TYT Sports · April 2023", "shacarri_ie": "July 2021", "finalleg_gst": "The Final Leg", "road_ep1": "Tara and Hunter · YouTube",
        "birthday_win": "Tara and Hunter · Instagram"}
CROPS_ = {}
VERTCROP = set(); LAND = {"own_mj"}
BANNED_ = {"access": [(0, 9999)], "trackoholic": [(0, 9999)], "shacarri_ie": [(0, 57.5), (72.5, 9999)],
           "own_mj": [(88, 100), (440, 460), (690, 9999)], "own_bothdq": [(0, 9999)], "own_hunterdq": [(0, 9999)]}

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Hunter before the para 400 final, told he'd be DQ'd if he used the block
PRE_SB = ("bothdq", 116.50, 126.70, TAGS["bothdq"], dict(subs=1, raw=1))
SB_LIST = [
    # 3a -> 3b: first thing she says in the "addressing" vlog
    L("^", "3b", "addressing", 558.20, 565.55, raw=1, **NM("Tara Davis", "\"Addressing the situation\"", "May 1, 2023")),
    # 3b -> 3c: then she gets to it
    L("^", "3c", "addressing", 603.24, 625.42, raw=1),
    # 5a -> 5b: the car video
    L("^", "5b", "own_mj", 32.60, 48.60, raw=1, subs=1),
    L("^", "5b", "own_mj", 53.30, 75.00, raw=1, subs=1),
    # 6a -> 6b: "pathetic"
    L("^", "6b", "rsg_gst", 27.40, 39.90, raw=1, **NM("Tara Davis", "Ready Set Go podcast", "August 2025")),
    # 6b -> 7a: Hunter on Athlos
    L("^", "7a", "rsg_gst", 290.30, 297.60, raw=1, **NM("Hunter Davis", "Ready Set Go podcast", "")),
    # 7a -> 7b: the block, in his words
    L("^", "7b", "whathappened", 439.60, 445.50, raw=1, **NM("Hunter Davis", "USATF Championships", "July 2026")),
    # 7b -> 7c: "they told me if I did it..."
    L("^", "7c", "bothdq", 315.20, 329.30, raw=1),
    # 7d -> 7e: on USATF
    L("^", "7e", "bothdq", 341.80, 357.90, raw=1),
    # 7g -> 8a: the next day
    L("^", "8a", "bothdq", 831.90, 839.60, raw=1),
    # 8a2 -> 8b: "I got that dog in me"
    L("^", "8b", "citius_usas", 81.00, 86.30, raw=1, **NM("Tara Davis", "after the long jump final", "July 26, 2026")),
    # 8c -> 8d: "I hate being the villain"
    L("^", "8d2", "bothdq", 1425.90, 1430.25, raw=1),
]

SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); BL = dict(blur=1)
BEATS = {
    "1a": [("+0", "olympic_day", 659.0, SL), ("+4", "olympic_day", 571.0, {}), ("+7", "worldchamp_home", 250.0, {})],
    "1b": [("+0", "addressing", 589.0, {}), ("+4", "drugtest_vlog", 1636.0, {}), ("+7", "whathappened", 865.0, BW)],
    "1c": [("+0", "own_mj", 30.0, {}), ("+3.5", "tyt_news", 37.0, {}), ("+7", "own_mj", 208.0, {}), ("+10.5", "bothdq", 1204.0, BWS)],
    "2a": [("+0", "meet_vlog23", 395.0, {}), ("+3.5", "meet_vlog23", 577.0, {}), ("+6.5", "meet_vlog23", 637.0, {})],
    "2b": [("+0", "tyt_news", 12.0, {}), ("+4", "tyt_news", 62.0, {})],
    "2c": [("+0", "tyt_news", 40.0, {}), ("+5", "meet_vlog23", 698.0, BW), ("+10", "addressing", 341.0, {})],
    "2d": [("+0", "shacarri_ie", 58.5, {}), ("+4.5", "tyt_news", 87.0, {}), ("+8", "shacarri_ie", 60.5, {})],
    "3a": [("+0", "addressing", 31.0, {}), ("+4", "addressing", 155.0, {})],
    "3b": [("+0", "addressing", 527.0, BW)],
    "3c": [("+0", "addressing", 651.0, {}), ("+3", "addressing", 713.0, BW)],
    "4a": [("+0", "olympic_day", 483.0, {}), ("+4", "olympic_day", 834.0, {}), ("+7.5", "olympic_day", 1010.0, {})],
    "4b": [("+0", "own_mj", 208.0, {}), ("+3.5", "own_mj", 149.0, {}), ("+6", "own_mj", 327.0, {})],
    "4c": [("+0", "own_mj", 268.0, {})],
    "4d": [("+0", "finalleg_gst", 113.0, {}), ("+4.5", "own_mj", 506.0, {})],
    "5a": [("+0", "own_mj", 20.0, {}), ("+4", "own_mj", 5.0, {})],
    "5b": [("+0", "own_mj", 268.0, BW), ("+6", "own_mj", 327.0, BW), ("+10", "own_mj", 78.0, {})],
    "5c": [("+0", "own_mj", 62.0, {}), ("+4", "own_mj", 208.0, BW)],
    "6a": [("+0", "finalleg_gst", 264.0, {}), ("+4", "own_mj", 565.0, {}), ("+8", "finalleg_gst", 490.0, {})],
    "6b": [("+0", "rsg_gst", 62.0, {}), ("+4.5", "rsg_gst", 269.0, {})],
    "7a": [("+0", "whathappened", 124.0, {}), ("+3", "whathappened", 206.0, {}), ("+6", "whathappened", 288.0, {})],
    "7b": [("+0", "whathappened", 371.0, {}), ("+4", "bothdq", 190.0, {}), ("+8", "whathappened", 453.0, {})],
    "7c": [("+0", "whathappened", 536.0, {}), ("+3.5", "bothdq", 571.0, SL)],
    "7d": [("+0", "bothdq", 317.0, {})],
    "7e": [("+0", "bothdq", 444.0, BW)],
    "7f": [("+0", "whathappened", 701.0, {})],
    "7g": [("+0", "bothdq", 697.0, BW)],
    "8a": [("+0", "bothdq", 951.0, {}), ("+3.5", "bothdq", 1078.0, {})],
    "8a2": [("+0", "bothdq", 1204.0, {})],
    "8b": [("+0", "bothdq", 1331.0, BW), ("+5", "bothdq", 1206.0, BWS)],
    "8c": [("+0", "bothdq", 1458.0, BW)],
    "8d2": [("+0", "bothdq", 1380.0, BW), ("+3", "whathappened", 948.0, {})],
    "8e": [("+0", "meet_vlog23", 273.0, {}), ("+3", "worldchamp_home", 150.0, {})],
    "9a": [("+0", "worldchamp_home", 350.0, BW), ("+5", "worldchamp_home", 1050.0, {})],
    "9c": [("+0", "road_ep1", 663.0, {}), ("+4", "olympic_day", 571.0, SL), ("+7", "olympic_day", 747.0, {})],
    "9d": [("+0", "addressing", 589.0, {}), ("+3.5", "olympic_day", 922.0, {})],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    POST = lambda t, dur, *x: O(t, dur, ("post",) + x)
    ST = lambda t, dur, *x: O(t, dur, ("statement",) + x)
    # ---- 1 open
    IN(PART["1a"] + 0.6, 4.0, "Tara Davis", "Olympic champion · long jump", "Paris 2024")
    number(PART["1a"] + 4.6, 4.2, "917K", "subscribers", "Tara and Hunter · YouTube")
    IN(PART["1b"] + 6.0, 3.6, "Hunter Davis", "Paralympic champion · 400m", "her husband")
    # ---- 2 the test
    chapter(PART["2a"] - 0.05, 1, "The test")
    date(PART["2a"] + 0.4, 3.8, "February 17, 2023", "USATF Indoor Championships")
    number(PART["2a"] + 4.2, 3.8, "6.99", "long jump · national title", "Albuquerque")
    title(PART["2b"] + 0.4, 4.4, "USADA · April 25, 2023", "Positive: carboxy-THC")
    ST(PART["2c"] + 2.0, 9.0, "USADA", "April 25, 2023",
       ["1-month period of ineligibility…", "began March 21, 2023…", "results from February 17, 2023 disqualified,",
        "including forfeiture of medals, points and prizes."], (0, 2))
    number(PART["2d"] + 0.6, 4.0, "1 month", "Sha'Carri Richardson · July 2021", "missed the Tokyo 100m")
    # ---- 3 Michael
    chapter(PART["4a"] - 0.05, 2, "Michael")
    number(PART["4a"] + 2.0, 3.6, "7.10", "Olympic gold", "Paris · August 8, 2024")
    title(PART["4b"] + 0.3, 4.2, "Grand Slam Track", "Sprints, hurdles, distance. No field events.")
    POST(PART["4c"] + 0.3, 6.6, "Tara Davis · June 18, 2024", "i'll start hurdles again,", "just to be included")
    quote(PART["4d"] + 0.3, 5.2, "I think I can save track. I don't think I can save track and field.", "Michael Johnson · BBC Sport, Nov 27, 2024")
    number(PART["5a"] + 3.0, 3.8, "4", "Olympic golds", "Michael Johnson")
    title(PART["6a"] + 3.0, 4.4, "Grand Slam Track · 2025", "LA meet cancelled · $13M+ owed to athletes")
    # ---- 4 the block
    chapter(PART["7a"] - 0.05, 3, "The block")
    date(PART["7a"] + 0.3, 3.6, "July 24, 2026", "USATF Championships · New York")
    title(PART["7b"] + 4.0, 4.6, "World Para Athletics · Rule 7.3(c)", "No mechanical aids on the field of play")
    number(PART["7c"] + 1.8, 3.6, "46.43", "first across the line", "then disqualified")
    quote(PART["7f"] + 0.2, 5.0, "You don't break a rule on purpose and then act like the victim.", "")
    # ---- 5 the foul
    chapter(PART["8a"] - 0.05, 4, "The foul")
    date(PART["8a"] + 0.3, 3.4, "July 26, 2026", "Women's long jump final")
    number(PART["8a"] + 3.4, 3.8, "7.16", "last round", "would have won")
    title(PART["8b"] + 3.0, 4.6, "Protest upheld · appeal denied", "Jones 6.96 · Nichols 6.92 · Davis 6.90")
    # ---- 6 the pattern
    chapter(PART["9a"] - 0.05, 5, "The pattern")
    date(PART["9a"] + 0.4, 3.6, "Late August 2026", "car accident · concussion")
    quote(PART["9c"] + 4.0, 5.0, "Nobody bigger than the sport.", "")
    SFX(PART["4c"] + 0.3, "phone", 0.28)
    SFX(PART["2b"] + 0.3, "shutter", 0.22)
