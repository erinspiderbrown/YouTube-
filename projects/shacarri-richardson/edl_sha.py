"""EDL v2 for the Sha'Carri Richardson doc (2 Dec 2026, dialect VO v2): shots matched line by line to the script.
User (2 Dec): B-roll was repetitive and not about what was being said; show the actual races, Melissa, and the two of
them in the Star Athletics group. Race moments with no clean video use real photos from Wikimedia Commons (ph_s*).
Footage rules: no NBC/Peacock, Olympic broadcasts, World Athletics/World Champs TV, Diamond League feeds or logos,
FloTrack/MileSplit, RunnerSpace, ESPN/NCAA. trials21, budapest23, mjw_ultimate, mjw_pre26 play audio-only."""

TAGS = {
    "vlog26": "Sha'Carri Richardson · YouTube, 2026", "trackday": "Sha'Carri Richardson · YouTube",
    "star_lila": "LILA × Star Athletics", "uil17": "UIL State 2017 · fan video, Ron Jones",
    "signing": "Carter HS signing day · 2017", "dmn17": "The Dallas Morning News · 2017", "ncaa1075": "LetsRun · NCAA 2019",
    "fox4track": "FOX 4 Dallas", "miramar23": "Miramar 2023 · fan video, Trackside Content", "usatf23": "USATF 2023 · fan video",
    "trials21": "LetsRun · 2021 Trials press conference", "better23": "CITIUS MAG · 2023", "citius22a": "CITIUS MAG · 2022",
    "bodycam": "FHP bodycam · via FOX 4 Dallas", "coleman": "CITIUS MAG · 2025", "mjw_pre26": "LetsRun · 2026",
    "mjw_ultimate": "LetsRun · 2026", "boogie_down1": "World's Greatest · Boogie Down, 2021",
    "star_behind": "Star Athletics · Behind the Stars, 2026", "star_mindset": "Star Athletics · Behind the Stars, 2026",
    "star_blocks": "Star Athletics · 2026", "mjw_vlog_repeat100": "Melissa Jefferson-Wooden · YouTube, 2026",
    "mjw_blocks_dmiller": "fan video · Dashawn Miller", "tokyo25_fan": "Tokyo 2025 · fan video",
    "ult26_guracha": "Budapest 2026 · fan video, Guracha Show", "budapest23_atmo1": "Budapest 2023 · fan video",
    "trials24_family": "2024 Trials · fan video, Asante Madrigal", "wfaa_seatac": "WFAA", "wfaa_apology": "WFAA · her Instagram",
    "jeter_smith11": "WomenTalkSports · 2011",
    "ph_s01": "Photo: jenaragon94 · CC BY 2.0", "ph_s05": "Photo: jenaragon94 · CC BY 2.0", "ph_s08": "Photo: jenaragon94 · CC BY 2.0",
    "ph_s09": "Photo: jenaragon94 · CC BY 2.0", "ph_s06": "Photo: jenaragon94 · CC BY 2.0", "ph_s07": "Photo: jenaragon94 · CC BY 2.0",
    "ph_s10": "Photo: jenaragon94 · CC BY 2.0", "ph_s11": "Photo: jenaragon94 · CC BY 2.0", "ph_s12": "Photo: jenaragon94 · CC BY 2.0",
    "ph_s13": "Photo: jenaragon94 · CC BY 2.0", "ph_s04": "Photo: Filip Bossuyt · CC BY 2.0", "ph_s19": "Photo: Filip Bossuyt · CC BY 2.0",
    "ph_s14": "Photo: Habst · CC BY-SA 4.0", "ph_s16": "Photo: Eric Salard · CC BY-SA 2.0", "ph_s17": "Photo: Eric Salard · CC BY-SA 2.0",
    "ph_s18": "Photo: Erik van Leeuwen · GFDL",
}
STAR = "crop=iw*0.9:ih*0.9:0:0"   # trims the MVP.TV logo bottom-right
CROPS_ = {"star_behind": STAR, "star_mindset": STAR, "star_blocks": STAR, "tokyo25_fan": "crop=iw:ih*0.6:0:ih*0.22",
          "trials24_family": "crop=iw:ih*0.68:0:ih*0.3", "budapest23_atmo1": "crop=iw:ih*0.5:0:ih*0.45",
          "jeter_smith11": "crop=iw*0.86:ih*0.86:iw*0.07:0"}

PRE_SB = ("vlog26", 162.13, 184.57, "Sha'Carri Richardson · YouTube, 2026", dict(subs=1))

SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("and right after that she leave", 2), "ncaa1075", 23.2, 35.9, "LetsRun · NCAA 2019",
     dict(subs=1, name=("Sha'Carri Richardson", "after running 10.75 · age 19", "LetsRun, Austin 2019"))),
    (("then her tests come back", 3), "trials21", 406.9, 426.5, "LetsRun · 2021 Trials press conference",
     dict(raw=1, vsrc="ph_s09", vss=0.0, quote="I am grateful for her giving me life... I love her and I know she loved me.", who="Sha'Carri Richardson, June 2021")),
    (("on paper she the fastest", 3), "citius22a", 4.3, 35.9, "CITIUS MAG · 2022",
     dict(subs=1, name=("Sha'Carri Richardson", "after missing the 2022 world team", "CITIUS MAG, Eugene"))),
    (("then in budapest", 4), "better23", 53.5, 64.5, "CITIUS MAG · 2023", dict(subs=1, name=("Sha'Carri Richardson", "\"I'm not back, I'm better\"", "CITIUS MAG, 2023"))),
    (("now here go where it turn", 5), "fox4track", 220.7, 236.6, "FOX 4 Dallas", dict(subs=1, name=("Sha'Carri Richardson", "a Dallas track named after her", "FOX 4 Dallas"))),
    (("2024 sha carri still on top", 5), "star_mindset", 104.8, 114.8, "Star Athletics · Behind the Stars, 2026",
     dict(subs=1, crop=STAR, name=("Melissa Jefferson-Wooden", "Star Athletics", "Behind the Stars, 2026"))),
    (("at pre she finished last again", 6), "coleman", 319.5, 335.3, "CITIUS MAG · 2025",
     dict(subs=1, name=("Christian Coleman", "her boyfriend · training partner", "CITIUS MAG, 2025"))),
    (("she did win nationals", 7), "bodycam", 187.31, 195.6, "FHP bodycam · via FOX 4 Dallas", dict(raw=1, subs=1)),
    (("and at the ultimate championship", 7), "mjw_pre26", 122.1, 132.4, "LetsRun · 2026",
     dict(vsrc="mjw_vlog_repeat100", vss=67.0, quote="Y'all don't understand the type of mental warfare I be going through on a regular day basis.", who="Melissa Jefferson-Wooden, July 2026")),
    (("one race she look like", 7), "mjw_ultimate", 191.0, 214.52, "LetsRun · 2026",
     dict(raw=1, vsrc="ult26_guracha", vss=31.0, quote="Everybody's fast. If I take out time to just focus on one specific person, then I'm not focused on what I need to do.", who="Melissa Jefferson-Wooden, Sept 2026")),
    (("now she going to boogie johnson", 8), "star_behind", 534.0, 545.9, "Star Athletics · Behind the Stars, 2026",
     dict(subs=1, crop=STAR, name=("Sha'Carri Richardson", "at Star Athletics, Feb 2026", "Behind the Stars"))),
    (("END", 10), "vlog26", 196.0, 199.75, "Sha'Carri Richardson · YouTube, 2026", dict(raw=1, subs=1)),
]

BW = dict(bw=1)
BEATS = {  # part: [(phrase, src, ss, opts)] — each shot runs until the next beat
    1: [("sha carri richardson done left", "star_behind", 240.0, {}), ("from what im hearing", "star_behind", 268.0, {}),
        ("the group with the fastest woman", "star_mindset", 116.0, {}), ("the girl she been lining up", "ph_s11", 0, {}),
        ("and she going to boogie johnson", "boogie_down1", 52.0, {}), ("a dude known for coaching", "boogie_down1", 245.0, {}),
        ("moving back home to dallas", "trackday", 600.0, {}), ("i aint gonna hold you", "ph_s07", 0, {}),
        ("start of the fall", "vlog26", 416.0, BW), ("but to see why", "uil17", 4.0, {})],
    2: [("from dallas", "dmn17", 1.0, {}), ("went to carter high", "uil17", 30.0, {}), ("grandmother betty", "dmn17", 20.0, {}),
        ("then she go to lsu", "signing", 190.0, {}), ("ncaa championships", "ncaa1075", 60.0, {}), ("run 10 75", "ncaa1075", 120.0, {}),
        ("aint no woman never ran", "ncaa1075", 230.0, {}), ("turn around in the 200", "ncaa1075", 250.0, {}),
        ("allison felix", "ncaa1075", 300.0, {}), ("19 years old", "dmn17", 55.0, {}), ("sign with nike", "signing", 120.0, {}),
        ("everybody saying the same thing", "ph_s05", 0, {})],
    3: [("but the pro years", "ph_s01", 0, {}), ("she win the olympic trials", "ph_s08", 0, {}), ("a week before that race", "ph_s09", 0, BW),
        ("then her tests come back", "citius22a", 40.0, BW), ("no tokyo", "vlog26", 59.0, BW),
        ("a month later at the prefontaine", "star_lila", 20.0, BW), ("then finish dead last", "vlog26", 245.0, BW),
        ("2022 she aint even", "citius22a", 60.0, {}), ("on paper", "citius22a", 25.0, BW)],
    4: [("then 2023 hit", "usatf23", 0.5, {}), ("she win nationals", "usatf23", 12.0, {}), ("then in budapest", "budapest23_atmo1", 5.0, {}),
        ("lane nine", "ph_s04", 0, {}), ("championship record", "ph_s19", 0, {}), ("world champion", "better23", 150.0, {}),
        ("everybody who counted her out", "miramar23", 10.0, {}), ("top of the mountain", "ph_s07", 0, {})],
    5: [("now here go where it turn", "star_blocks", 255.0, {}), ("melissa jefferson come join", "mjw_vlog_repeat100", 67.0, {}),
        ("star athletics in florida", "star_behind", 316.0, {}), ("same track", "star_behind", 240.0, {}),
        ("same workouts", "star_blocks", 184.0, {}), ("same coach", "star_mindset", 304.0, {}),
        ("2024 sha carri still on top", "ph_s12", 0, {}), ("she win the olympic trials", "ph_s13", 0, {}),
        ("then in paris", "ph_s16", 0, {}), ("melissa get bronze", "ph_s10", 0, {}),
        ("running on a stress fracture", "mjw_blocks_dmiller", 2.0, dict(slow=0.6))],
    6: [("2025 everything flip", "vlog26", 152.0, BW), ("get hurt early", "vlog26", 85.0, BW), ("in july she get arrested", "wfaa_seatac", 0.0, {}),
        ("christian coleman", "coleman", 380.0, {}), ("she apologized later", "wfaa_apology", 19.5, {}),
        ("at pre she finished last", "vlog26", 245.0, BW), ("missed the 200 team", "vlog26", 324.0, BW),
        ("worlds in tokyo", "tokyo25_fan", 0.0, {}), ("meanwhile melissa healthy", "mjw_vlog_repeat100", 100.0, {}),
        ("win the world title in 1061", "ph_s18", 0, {}), ("then go win the 200", "mjw_vlog_repeat100", 450.0, {}),
        ("same camp new queen", "star_mindset", 104.8, {})],
    7: [("2026 supposed to be", "vlog26", 20.0, {}), ("she get pulled over", "bodycam", 100.0, {}),
        ("she did win nationals", "ph_s14", 0, {}), ("every time they line up", "star_blocks", 255.0, {}),
        ("at pre by 100", "mjw_vlog_repeat100", 140.0, {}), ("and at the ultimate championship", "ult26_guracha", 0.0, {}),
        ("melissa win the 100 and the 200", "ult26_guracha", 13.0, {}), ("take bronze", "ult26_guracha", 34.0, {}),
        ("one race she look like", "ph_s06", 0, {}), ("next race she nowhere", "vlog26", 416.0, BW),
        ("story ever since", "ph_s04", 0, BW)],
    8: [("so now she leaving", "star_behind", 364.0, BW), ("pulling up to practice", "star_behind", 380.0, {}),
        ("melissa the one pushing her", "mjw_vlog_repeat100", 120.0, {}), ("now she going to boogie johnson", "boogie_down1", 52.0, {}),
        ("boogie a great coach", "boogie_down1", 150.0, {}), ("delilah muhammad", "boogie_down1", 476.0, {}),
        ("olympic champions in the 100 hurdles", "boogie_down1", 260.0, {}), ("aint never had a world class", "boogie_down1", 620.0, {})],
    9: [("they say john smith", "jeter_smith11", 20.0, {}), ("maurice green", "jeter_smith11", 39.0, {}),
        ("carmelita jeter", "jeter_smith11", 25.0, {}), ("15 years ago", "jeter_smith11", 16.0, BW),
        ("even jeter aint had", "jeter_smith11", 30.0, {}), ("olympics in 2012", "jeter_smith11", 42.0, BW),
        ("never did get", "vlog26", 192.0, BW)],
    10: [("here go my take", "star_behind", 268.0, {}), ("world championships in beijing", "vlog26", 112.0, {}),
         ("olympics in la", "trackday", 300.0, {}), ("last real window", "ph_s07", 0, {}),
         ("she just left the best group", "star_behind", 240.0, {}), ("the fastest woman in america", "star_mindset", 116.0, {}),
         ("the coach who got her", "star_behind", 316.0, {}), ("with a hurdle coach", "boogie_down1", 245.0, {}),
         ("iron sharpened iron", "star_behind", 270.0, BW), ("walked away from the iron", "trackday", 520.0, {}),
         ("come through like 2023", "ph_s04", 0, {}), ("start of the fall", "vlog26", 443.0, BW)],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if (p == 1 and i == 0) else a(ph, PART[p] - 0.5) - 0.12
            o = dict(o)
            if i == 0 and p > 1: o.setdefault("tr", "leak")
            S(t, src, ss, crop=CROPS_.get(src), **o)
    for p, nm in ((2, "The Rise"), (5, "The Rival"), (8, "The Move")):
        chapter(PART[p] + 0.2, f"{p:02d}", nm)
    # 1
    O(a("melissa jefferson", PART[1]) - 0.2, 3.4, ("title", "The fastest woman in America", "Melissa Jefferson-Wooden"))
    O(a("boogie johnson", PART[1] + 12) - 0.3, 3.2, ("title", "Her new coach · Dallas", "Boogie Johnson"))
    # 2
    O(a("went to carter high", PART[2]) + 0.6, 2.8, ("title", "Dallas, Texas", "Carter High School"))
    O(a("run 10 75", PART[2] + 5) - 0.2, 3.6, ("number", "10.75", "fastest woman in college history", "NCAA · Austin · June 2019 · age 19"))
    O(a("sign with nike", PART[2] + 20) - 0.3, 2.8, ("stamp", "June 2019", "Turns pro with Nike"))
    # 3
    O(a("she win the olympic trials", PART[3]) - 0.2, 3.2, ("title", "U.S. Olympic Trials · June 2021", "10.86"))
    O(a("she get 30 days", PART[3] + 8) - 0.2, 3.0, ("stamp", "Positive test · THC", "30-day ban · misses Tokyo"))
    O(a("then finish dead last", PART[3] + 15) - 0.4, 3.0, ("wipe", ["Pre Classic, 2021.", "Dead last."], "11.14 · 9th of 9"))
    O(a("no world team", PART[3] + 22) - 0.3, 2.8, ("stamp", "USATF 2022", "Out in round 1 · no world team"))
    # 4
    O(a("run 10 65", PART[4]) - 0.2, 3.8, ("number", "10.65", "world champion · championship record", "Budapest · Aug 21, 2023 · lane 9"))
    # 5
    O(a("star athletics in florida", PART[5]) - 0.3, 3.2, ("title", "Coach Dennis Mitchell · Florida", "Star Athletics"))
    O(a("silver behind", PART[5] + 12) - 0.8, 5.0, ("board", "Paris 2024 · women's 100m final", [("1  Julien Alfred", "10.72", "St Lucia", 0), ("2  Sha'Carri Richardson", "10.87", "", 1), ("3  Melissa Jefferson", "10.92", "stress fracture that year", 0)], ""))
    # 6
    O(a("seattle airport", PART[6]) - 0.4, 3.2, ("stamp", "July 27, 2025 · Seattle", "Arrested · she later apologized"))
    O(a("meanwhile melissa", PART[6] + 15) - 0.2, 6.0, ("h2h", "2025 · same camp", "Sha'Carri", "Melissa", [("Prefontaine Classic 100m", "11.19", "10.75", "b"), ("World Champs 100m · Tokyo", "10.94", "10.61", "b"), ("World Champs 200m · Tokyo", "—", "21.68", "b")], "Melissa unbeaten over 100m in 2025"))
    O(a("same camp new queen", PART[6] + 25) - 0.3, 3.2, ("wipe", ["Same camp.", "New queen."], "2025"))
    # 7
    O(a("she get pulled over", PART[7]) - 0.2, 3.0, ("title", "January 2026 · Florida", "104 mph"))
    O(a("every time they line up", PART[7] + 5) - 0.2, 6.2, ("h2h", "2026 · 100m head to head", "Sha'Carri", "Melissa", [("Prefontaine Classic", "10.79", "10.78", "b"), ("Silesia", "10.96", "10.78", "b"), ("Ultimate Championship", "10.76", "10.62", "b")], "Melissa 3, Sha'Carri 0"))
    # 8
    O(a("now she going to boogie johnson", PART[8]) - 0.2, 3.0, ("title", "Hurdles coach · Hurdle Mechanic", "Boogie Johnson"))
    O(a("delilah muhammad", PART[8] + 10) - 0.4, 6.0, ("board", "Boogie Johnson · his biggest names", [("Dalilah Muhammad", "400mH", "2 world records · Olympic gold", 0), ("Brianna Rollins-McNeal", "100mH", "Olympic gold 2016", 0), ("Kristi Castlin", "100mH", "Olympic bronze 2016", 0), ("World-class 100m sprinter", "—", "none", 1)], ""))
    # 9
    O(a("carmelita jeter", PART[9]) - 0.4, 3.0, ("title", "John Smith's last 100m world champion", "Carmelita Jeter · 2011"))
    O(a("15 years ago", PART[9] + 8) + 0.3, 3.0, ("number", "15 YEARS", "since his last 100m world champion", "Daegu 2011"))
    # 10
    O(a("world championships in beijing", PART[10]) - 0.3, 6.0, ("board", "The window", [("World Championships", "2027", "Beijing · September", 0), ("Olympic Games", "2028", "Los Angeles · July · at home", 0), ("Sha'Carri's age in LA", "28", "", 1)], ""))
    O(a("iron sharpened iron", PART[10] + 15) - 0.3, 3.2, ("wipe", ["Iron sharpens iron."], ""))
