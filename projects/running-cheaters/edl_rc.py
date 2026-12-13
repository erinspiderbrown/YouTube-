"""EDL for "Rosie Ruiz and Kip Litton" (Dec 2026). Identity "NO READ" (rc_kinds.py).
Shape: cold open on Rosie ("I'm not sure what intervals are") -> Rosie (Boston, subway, never admitted) -> Kip (late starts,
missed mats, Missoula, the race that never happened) -> close on Jacqueline Gareau.
Footage rules: no NBC / Olympic / Diamond League / RunnerSpace / Flo / NCAA broadcasts. The 1980 race footage is WBZ archive
(now CBS-owned) and HBO "Not So Great Moments in Sports" (1985); fan film and fan videos for everything else.
Litton: never his dental office, ads or address. The red ring is only drawn on the verified 8 s frame of the Missoula finish cam
(the clip's own title identifies him as the black-shirt runner); everywhere else he is not singled out.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
import json
DOCCRED = json.load(open("/tmp/claude-0/s/851109951036/scratchpad/rc/all/doc_credits.json"))
TAGS = {"ruiz_notsogreat_1985": "HBO · Not So Great Moments in Sports · 1985", "ruiz_postrace_1980": "WBZ archive · Boston · April 21, 1980",
        "ruiz_fan_1980": "fan film · Boston Marathon · April 1980", "ruiz_death_wbz": "WBZ-TV · CBS Boston · 2019",
        "ruiz_rodgers": "The Eileen Prose Show · 1980", "gareau_torsun": "Toronto Sun · QMI Agency",
        "gareau_2010": "Boston Athletic Association · 2010", "gareau_victoria_2010": "GoodLife Fitness Victoria Marathon · 2010",
        "litton_missoula": "Missoula Marathon finish cam · July 2010 · via kiplittonblog", "ph_missoula": "Missoula Marathon finish cam · July 11, 2010",
        "litton_stlouis": "kiplittonblog · Go! St. Louis Marathon 2010 · photos Runphotos.com",
        "heller_a": "Marathon Investigation podcast · 2019", "heller_b": "Marathon Investigation podcast · 2019",
        "boston2010_a": "fan video · Boston Marathon · April 19, 2010", "boston2010_b": "fan video · Boston Marathon · April 19, 2010",
        "deadwood2010": "Black Hills & Badlands · Deadwood Mickelson Trail Marathon · June 2010",
        "missoula2010_win": "fan video · Missoula Marathon · July 11, 2010", "missoula2010_b": "fan video · Missoula Marathon · July 11, 2010",
        "missoula_course": "Missoula Marathon course tour · 2009"}
TAGS.update(DOCCRED)
CROPS_ = {}
VERTCROP = set(); LAND = set()
# fan film: the uploader's yellow text overlays (96-117 s); WBZ: the 2019 "ROSIE RUIZ DIES" chyron shot (0-9.5) and studio anchors;
# deadwood: sit-down interviews with other runners; missoula_win: title cards
BANNED_ = {"ruiz_fan_1980": [(95.5, 117.5), (0, 9.5)], "ruiz_death_wbz": [(0, 9.6), (9.6, 18.0), (118.0, 999)],
           "deadwood2010": [(0, 9.0), (26.5, 37.0), (55.0, 64.0), (73.5, 83.0), (110.0, 999)], "missoula2010_win": [(0, 3.3), (46.0, 999)],
           "ruiz_notsogreat_1985": [(22.0, 80.0)], "gareau_torsun": [(0, 5.0), (86.0, 999)]}

RR, JG, BR, KL = "Rosie Ruiz", "Jacqueline Gareau", "Bill Rodgers", "Kip Litton"
PRE_SB = ("ruiz_postrace_1980", 43.20, 51.30, TAGS["ruiz_postrace_1980"], dict(raw=1, subs=1, name=(RR, "minutes after the finish", "Boston · April 21, 1980")))
SB_LIST = [  # ((insert phrase or "^" for part start, part), src, a, b, credit[, opts])
    (("^", "3a"), "gareau_torsun", 46.30, 58.28, TAGS["gareau_torsun"], dict(subs=1, name=(JG, "the real winner", "Boston 1980"))),
    (("^", "3b"), "ruiz_postrace_1980", 69.10, 80.70, TAGS["ruiz_postrace_1980"], dict(raw=1, subs=1)),
    (("^", "4a"), "ruiz_death_wbz", 82.80, 97.62, TAGS["ruiz_death_wbz"], dict(raw=1, subs=1, name=(BR, "won the men's race, 1980", "WBZ · 2019"),
                                                                              subfix=[("Rogers", "Rodgers"), ("to hear", "to here")])),
    (("^", "4b"), "ruiz_death_wbz", 102.80, 109.95, TAGS["ruiz_death_wbz"], dict(raw=1, subs=1, name=("Toni Reavis", "race announcer, 1980", "WBZ · 2019"),
                                                                                subfix=[("hey she", "she"), ("runner be", "runner,")])),
    (("^", "5a"), "ruiz_postrace_1980", 24.40, 41.30, TAGS["ruiz_postrace_1980"], dict(raw=1, subs=1, subfix=[("2.31", "2:31")])),
    (("^", "5a"), "ruiz_postrace_1980", 60.40, 64.40, TAGS["ruiz_postrace_1980"], dict(raw=1, subs=1)),
    (("^", "5b"), "ruiz_rodgers", 17.00, 41.80, TAGS["ruiz_rodgers"], dict(subs=1, name=(BR, "4-time Boston winner", "a few days later"),
                                                                           subfix=[("219", "2:19"), ("209", "2:09"), ("256", "2:56"), ("231", "2:31")])),
    (("^", "6a"), "ruiz_postrace_1980", 0.60, 17.60, TAGS["ruiz_postrace_1980"], dict(raw=1, subs=1, name=("Witness", "on Commonwealth Avenue", "WBZ · April 21, 1980"))),
    (("^", "8a"), "gareau_2010", 29.80, 36.80, TAGS["gareau_2010"], dict(vsrc="gareau_victoria_2010", vss=40.0, subs=1,
                                                                         quote="I feel like I missed the euphoria of winning right away.", who=JG + " · 2010")),
    (("^", "8b"), "ruiz_death_wbz", 52.95, 65.05, TAGS["ruiz_death_wbz"], dict(raw=1, subs=1, name=(RR, "days after the race", "WBZ · April 1980"))),
    (("^", "9a"), "ruiz_death_wbz", 69.95, 79.68, TAGS["ruiz_death_wbz"], dict(raw=1, subs=1, name=("Bob Lobel", "WBZ sports anchor", "interviewed her in 1980"))),
    (("^", "10b"), "litton_stlouis", 30.00, 46.06, TAGS["litton_stlouis"], dict(subs=1, name=("kiplittonblog", "Go! St. Louis Marathon", "April 2010"))),
    (("^", "11c"), "heller_a", 12.86, 36.86, TAGS["heller_a"], dict(vsrc="litton_stlouis", vss=36.0, subs=1, name=("Rich Heller", "wrote the Kip Litton blog", "Marathon Investigation · 2019"))),
    (("^", "11c2"), "heller_b", 23.90, 34.90, TAGS["heller_b"], dict(vsrc="doc_newyorker", vss=0.0, subs=1, subfix=[("Linton", "Litton")])),
    (("END", "13b"), "gareau_2010", 0.00, 9.12, TAGS["gareau_2010"], dict(raw=1, vsrc="gareau_victoria_2010", vss=12.0, subs=1,
                                                                         quote="I have the advantage of really being remembered because of that controversy.", who=JG + " · 2010")),
]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1)
NSG, FAN, WBZ, POST, TS, VIC = "ruiz_notsogreat_1985", "ruiz_fan_1980", "ruiz_death_wbz", "ruiz_postrace_1980", "gareau_torsun", "gareau_victoria_2010"
STL, MIS, MW, MC, DW, BA, BB = "litton_stlouis", "litton_missoula", "missoula2010_win", "missoula_course", "deadwood2010", "boston2010_a", "boston2010_b"
BEATS = {
    "1a": [("+0", NSG, 103.0, SL), ("fastest time a woman", NSG, 82.0, {}), ("her name", POST, 34.0, SL), ("twenty-six miles", FAN, 86.0, {}),
           ("hopped in", FAN, 120.0, SL), ("walked off", NSG, 172.0, SLB)],
    "1b": [("+0", BA, 20.0, {}), ("a dentist", STL, 0.5, {}), ("late starts", STL, 31.0, {}), ("missin' timing mats", STL, 62.0, {}),
           ("a whole marathon", "doc_wwm", 0.0, {}), ("break down both", NSG, 126.0, BWS), ("regular people", BB, 60.0, SL)],
    "2a": [("+0", FAN, 12.0, {}), ("ain't no chip", FAN, 22.0, {}), ("checkpoints", FAN, 56.0, {}), ("first hundred", FAN, 86.0, SL), ("wide open", FAN, 128.0, SL)],
    "2b": [("+0", TS, 8.0, {}), ("took da lead early", FAN, 64.0, {}), ("press truck", FAN, 66.0, SL), ("nobody passed her", FAN, 76.0, {}),
           ("last stretch", FAN, 132.0, SLB)],
    "3a": [("+0", POST, 1.0, SLB), ("number w fifty", NSG, 172.0, {}), ("laurel wreath", NSG, 104.0, {}), ("da clock said", NSG, 82.0, SL),
           ("course record", POST, 34.0, {}), ("ain't never seen her", NSG, 112.0, BWS)],
    "3b": [("+0", WBZ, 45.0, {}), ("runners standin'", POST, 22.0, {}), ("bill rodgers", WBZ, 82.0, {}), ("couldn't stop lookin'", POST, 26.0, SL)],
    "4a": [("+0", WBZ, 108.0, SL), ("heavy cotton top", NSG, 106.0, SLB), ("callin' da race", POST, 4.0, {})],
    "4b": [("+0", NSG, 150.0, {}), ("fell apart", NSG, 156.0, SL)],
    "5a": [("+0", POST, 36.0, SLB), ("twenty-five minutes faster", NSG, 82.0, {}), ("no coach", NSG, 160.0, BW), ("rodgers sat", WBZ, 36.0, {}),
           ("wasn't buyin'", NSG, 128.0, BWS)],
    "5b": [("+0", FAN, 120.0, {}), ("two harvard students", FAN, 132.0, SL), ("half a mile", BB, 200.0, {}), ("come out da crowd", FAN, 88.0, SLB)],
    "6a": [("+0", FAN, 22.0, BW), ("ten thousand photos", FAN, 30.0, BWS), ("not one picture", NSG, 92.0, BW), ("race director", POST, 24.0, BW),
           ("did dis before", NSG, 128.0, BWS)],
    "7a": [("+0", FAN, 88.0, {}), ("two fifty-six", NSG, 158.0, SL), ("her qualifier", NSG, 82.0, BW), ("susan morrow", WBZ, 27.0, BW),
           ("on da subway", FAN, 56.0, BWS)],
    "7b": [("+0", FAN, 62.0, BW), ("walked over", POST, 24.0, BWS), ("wrote her down", NSG, 172.0, BW), ("rode da train", NSG, 104.0, BWS)],
    "7c": [("+0", FAN, 161.0, {}), ("four days later", FAN, 163.0, SL), ("every single one", FAN, 150.0, {}), ("actually earned it", TS, 12.0, {})],
    "7d": [("+0", FAN, 151.0, SL), ("never got to break", TS, 20.0, {}), ("a whole week later", TS, 30.0, {}), ("missed most", TS, 46.0, SL)],
    "8a": [("+0", NSG, 126.0, BWS), ("not once", WBZ, 36.0, BW), ("cried at a press conference", NSG, 130.0, BWS), ("one minute", NSG, 140.0, SL),
           ("local news", WBZ, 40.0, {})],
    "8b": [("+0", WBZ, 45.0, BWS), ("never ran boston again", BA, 100.0, BW), ("two years later", "doc_rosie", 0.0, {}), ("a year after dat", "doc_rosie", 3.0, {}),
           ("her own lawyer", NSG, 115.0, BWS)],
    "8c": [("+0", WBZ, 30.0, {}), ("lived real quiet", WBZ, 33.0, SL), ("she died", "doc_rosie", 6.0, BW), ("da sports guy", WBZ, 66.0, {})],
    "9a": [("+0", NSG, 104.0, SL), ("act surprised", NSG, 130.0, {}), ("marathons been fightin'", BA, 140.0, {}), ("kip litton", STL, 50.0, {})],
    "9b": [("+0", STL, 1.0, {}), ("family man", BB, 30.0, SL), ("three nineteen", BA, 60.0, {}), ("regular dude", BB, 120.0, SL)],
    "9c": [("+0", BA, 80.0, {}), ("world record run", STL, 13.0, {}), ("all fifty states", STL, 2.0, {}), ("quarter million", BB, 180.0, SL),
           ("all of a sudden", STL, 49.0, SL)],
    "9d": [("+0", STL, 13.0, {}), ("boston", BB, 240.0, {}), ("forty-eight-year-old dentist", STL, 25.0, {}), ("top five overall", STL, 30.0, {}),
           ("payin' attention", STL, 37.0, SL)],
    "10a": [("+0", BB, 300.0, {}), ("five minutes after", STL, 32.0, {}), ("chip time", STL, 62.0, SL), ("on paper", STL, 30.0, {})],
    "10a2": [("+0", BA, 160.0, {}), ("pass hundreds", BB, 360.0, {}), ("nobody ever remember", BA, 200.0, SL)],
    "10b": [("+0", STL, 72.0, {}), ("missed da timing mats", STL, 64.0, {}), ("photographers got him", STL, 50.0, SL), ("different clothes", MW, 12.0, SL)],
    "10c": [("+0", BB, 420.0, {}), ("black sweatpants", BA, 240.0, BWS), ("walkin' on da side", BB, 440.0, BW), ("credited wit'", STL, 30.0, {})],
    "10d": [("+0", MC, 30.0, {}), ("finished sixth overall", "ph_missoula", 0.0, {}), ("kyle strode", MW, 6.0, {}), ("ever passed him", MW, 20.0, SL)],
    "10e": [("+0", MW, 24.0, {}), ("only in da ones at da end", MIS, 2.0, SL), ("showed his picture", "ph_missoula", 3.0, {}), ("not one of 'em", MW, 30.0, SL),
            ("disqualified him", MIS, 10.0, BW), ("think 'bout how hard", MC, 200.0, SL)],
    "11a": [("+0", DW, 10.0, {}), ("deadwood", DW, 38.0, {}), ("six feet wide", DW, 65.0, SL), ("nobody seen him pass", DW, 84.0, SL),
            ("delaware", BA, 260.0, {}), ("titled it", "doc_blog", 0.0, {})],
    "11b": [("+0", BB, 480.0, BW), ("message board", STL, 36.0, {}), ("hundred pages", STL, 40.0, SL), ("regular runners", STL, 72.0, {})],
    "11c": [("+0", NSG, 104.0, BW), ("kip made one up", "doc_wwm", 0.0, {})],
    "11c2": [("+0", "doc_wwm", 2.0, {}), ("one week before missoula", MC, 120.0, {}), ("overall winner", "doc_wwm", 5.0, SL)],
    "11d": [("+0", "doc_wwm", 7.0, {}), ("race director", "doc_wwm", 9.0, SL)],
    "11d2": [("+0", MC, 300.0, BW), ("da names was generic", "doc_wwm", 10.0, SL)],
    "11e": [("+0", "doc_server", 0.0, {}), ("rich rodriguez", "doc_server", 5.0, SL)],
    "11f": [("+0", MW, 30.0, BW), ("ran it by himself", MC, 400.0, BWS), ("fake names", "doc_wwm", 4.0, BW)],
    "11f2": [("+0", "doc_wwm", 8.0, BW), ("make up twenty-eight", "doc_wwm", 11.0, BWS)],
    "12a": [("+0", STL, 50.0, BW), ("witch hunt", MW, 14.0, BWS), ("parkin' ticket", BB, 500.0, BW), ("marketing thing", STL, 13.0, BW)],
    "12b": [("+0", BA, 280.0, BWS), ("twenty dollars", STL, 2.0, BW), ("worst part", BB, 540.0, BWS)],
    "12c": [("+0", "doc_newyorker", 0.0, {}), ("charlotte", STL, 30.0, BW), ("picked up his bib", BA, 300.0, {}), ("ain't even start", BB, 100.0, BWS),
            ("at work", BB, 130.0, BW), ("since then", MC, 480.0, BWS)],
    "13a": [("+0", FAN, 150.0, SL), ("rosie had nobody watchin'", NSG, 104.0, BWS), ("two college kids", POST, 1.0, SL), ("kip had chips", STL, 64.0, {}),
            ("smarter than all", MW, 34.0, SL)],
    "13b": [("+0", BB, 160.0, SL), ("jacqueline", TS, 60.0, {}), ("twenty-five years after", VIC, 30.0, {}), ("break dat tape", VIC, 120.0, SL),
            ("rosie kept", NSG, 140.0, BWS), ("jacqueline kept", TS, 70.0, SL)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMBQ = lambda t0, t1, nm, g: O(t0, t1 - t0, ("amb", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            o_ = dict(o_); S(max(0.0, T(ph, p)), src, ss, **o_)
    at = lambda ph, p: T(ph, p)
    CH = lambda p, num, ttl, sub: O(PART[p] + 0.02, 3.4, ("chapter", num, ttl, sub))
    SPL = lambda t, dur, ttl, rows, side="right", bibno="": O(t, dur, ("splits", ttl, rows, side, bibno))
    # ---- cold open
    O(at("her name", "1a") + 0.2, 3.8, ("iname", RR, "winner?", "Boston Marathon · April 21, 1980"))
    O(at("a dentist", "1b") + 0.1, 3.4, ("iname", KL, "dentist · Michigan", "2009 – 2010"))
    # ---- PART 1
    CH("2a", "1", "The Mystery Woman", "Boston · April 21, 1980")
    SPL(at("checkpoints", "2a"), 4.6, "Boston 1980 · checkpoints", [("WHO", "volunteers"), ("HOW", "clipboards"), ("WROTE DOWN", "first 100 runners"),
                                                                    ("CHIPS", "!NONE"), ("MATS", "!NONE")], "right")
    O(at("+0.2", "2b"), 3.8, ("iname", JG, "Montreal · age 27", "leading the women's race"))
    NUM(at("da clock said", "3a") + 0.2, 3.8, "2:31:56", "Boston course record", "by more than 3 minutes", "FINISH")
    O(at("number w fifty", "3a") + 0.1, 3.4, ("bibcard", "W50", "ROSIE RUIZ", "registered from New York", "right"))
    SPL(at("+0.1", "3b"), 5.0, "Boston 1980 · women", [("5K", None), ("10K", None), ("HALF", None), ("30K", None), ("40K", None), ("FINISH", "2:31:56")], "right", "W50")
    O(at("+0.1", "4a") + 0.2, 3.2, ("date", "April 21, 1980", "a hot day in Boston"))
    NUM(at("+0.1", "5a") + 0.4, 3.8, "-25:00", "minutes faster in 6 months", "New York 2:56:29 → Boston 2:31:56", "")
    O(at("two harvard students", "5b") + 0.2, 4.0, ("title", "Sports Illustrated · 1980", "Two Harvard students saw a woman jump in about half a mile from the finish"))
    NUM(at("ten thousand photos", "6a") + 0.1, 3.6, "10,000", "photos from the first 25 miles", "she is in none of them", "")
    O(at("race director", "6a") + 0.2, 4.0, ("quote", "She doesn't appear, except at the finish line.", "Will Cloney · race director · 1980"))
    # ---- PART 2
    CH("7a", "2", "The Subway", "New York · October 21, 1979")
    NUM(at("two fifty-six", "7a"), 3.4, "2:56:29", "New York City Marathon", "her Boston qualifier", "")
    O(at("susan morrow", "7a") + 0.1, 3.6, ("iname", "Susan Morrow", "photographer", "rode the subway with her"))
    SPL(at("+0.1", "7b"), 5.0, "New York 1979", [("START", "Staten Island"), ("ON THE COURSE", "!SUBWAY ~16 MI"), ("FINISH AREA", "\"hurt runner\""),
                                               ("RESULT", "2:56:29")], "right")
    O(at("+0.1", "7c"), 3.4, ("date", "April 25, 1980", "New York voids her time"))
    O(at("four days later", "7c") + 0.2, 3.6, ("date", "April 29, 1980", "B.A.A. vote · unanimous · title to Gareau"))
    NUM(at("+0.1", "7d"), 3.6, "2:34:28", JG, "fastest woman ever at Boston, at the time", "WINNER")
    # ---- PART 3
    CH("8a", "3", "Never Admitted", "1980 – 2019")
    O(at("her own lawyer", "8b") + 0.3, 4.2, ("quote", "Your Honor, she's not a runner.", "Ruiz's own lawyer · in court"))
    O(at("she died", "8c") + 0.1, 3.6, ("date", "July 8, 2019", "Rosie M. Vivas · age 66"))
    # ---- PART 4
    CH("9b", "4", "The Dentist", "Michigan · 2009")
    O(at("+0.2", "9b") + 2.2, 3.6, ("iname", KL, "born 1961 · dentist", "marathons in 3:19, 3:25"))
    SPL(at("world record run", "9c") + 0.2, 4.6, "worldrecordrun · the goal", [("STATES", "50"), ("EACH", "under 3:00"), ("RAISE", "$250,000"), ("FOR", "cystic fibrosis")], "right")
    SPL(at("+0.1", "9d"), 5.2, "claimed · 2009 – 2010", [("NEW MEXICO", "sub-3"), ("IDAHO", "sub-3"), ("ARIZONA", "sub-3"), ("FLORIDA", "sub-3"),
                                                          ("BOSTON", "2:52:12"), ("DELAWARE", "sub-3"), ("SOUTH DAKOTA", "sub-3")], "right")
    NUM(at("five minutes after", "10a") + 0.1, 3.6, "5:06", "to cross the start line", "St. Louis 2010 · top 50 runners: 43 s max", "LATE START")
    SPL(at("+0.1", "10b"), 5.2, "Go! St. Louis 2010", [("START", "+5:06"), ("6 MI MAT", None), ("HALF", "1:22:45"), ("20.6 MI MAT", None), ("FINISH", "19th")], "right", "")
    NUM(at("credited wit'", "10c") + 0.1, 3.6, "2:52:12", "Boston 2010 · credited", "same day as the sweatpants photo", "")
    O(at("+0.1", "10d"), 3.4, ("date", "July 11, 2010", "Missoula, Montana"))
    O(at("finished sixth overall", "10d") + 0.6, 3.8, ("ring", 860, 230, 1120, 950, "6TH OVERALL"))
    O(at("kyle strode", "10d") + 0.1, 3.6, ("iname", "Kyle Strode", "local runner", "finished behind him"))
    SPL(at("so kyle went", "10e") + 0.2, 5.0, "Missoula 2010", [("START", "2 MIN AFTER GUN"), ("COURSE PHOTOS", "!NONE"), ("SEEN PASSING", "!NOBODY"),
                                                              ("FINISH", "6TH OVERALL"), ("RESULT", "!DISQUALIFIED")], "right")
    O(at("think 'bout how hard", "10e") + 0.2, 4.4, ("quote", "Think about how hard you have to work to not run a race.", "Jennifer Straughan · race director · Missoula"))
    NUM(at("eleven minutes faster", "11a"), 3.6, "-11:00", "second half faster than the first", "Deadwood 2010 · on a trail 6 feet wide", "DISQUALIFIED")
    NUM(at("hundred pages", "11b") + 0.2, 3.4, "100+", "pages on one message-board thread", "LetsRun · regular runners", "")
    # ---- PART 5
    CH("11c", "5", "The Race That Never Was", "July 3, 2010")
    NUM(at("two fifty-six twelve", "11c2") - 0.4, 3.6, "2:56:12", "West Wyoming Marathon · 1st", "July 3, 2010", "WINNER")
    O(at("richard rodriguez", "11d") + 0.1, 3.8, ("iname", "\"Richard Rodriguez\"", "race director", "the name answering the emails"))
    NUM(at("twenty-eight", "11d") + 0.1, 3.4, "28", "other finishers listed", "nobody found one who ran", "")
    O(at("so yes", "11f2") - 0.2, 4.6, ("quote", "So yes, I am absolutely responsible for that.", "Kip Litton · on the West Wyoming Marathon"))
    O(at("witch hunt", "12a") + 0.1, 3.6, ("quote", "A witch hunt.", "Kip Litton"))
    NUM(at("twenty dollars", "12b") - 0.3, 3.6, "$20", "his household's donations", "per the Cystic Fibrosis Foundation", "")
    O(at("mark singer", "12c") + 0.1, 3.6, ("iname", "Mark Singer", "The New Yorker", "\"Marathon Man\" · August 2012"))
    O(at("his last official result", "12c") + 0.2, 3.4, ("date", "December 2010", "Charlotte · his last official result"))
    # ---- close
    O(at("twenty-five years after", "13b") + 0.2, 3.6, ("date", "April 18, 2005", "Boston · 25 years later · she breaks the tape"))
    for p in ("3a", "6a", "11c2"): SFX(PART[p] - 0.1, "heartbeat", 0.26)
    SFX(at("disqualified him", "10e") + 0.2, "stamp", 0.30)
    AMBQ(PART["2a"], PART["3b"], "crowd", 0.14)
    AMBQ(PART["10d"], PART["10e"] + 4.0, "crowd", 0.10)
