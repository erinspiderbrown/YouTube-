"""EDL for the Sha'Carri Richardson doc (2 Dec 2026): soundbites, B-roll pools, graphics (tools/forge.py look).
Footage rules: no NBC/Peacock, Olympic channel/broadcasts, World Athletics/World Champs TV, Diamond League feeds,
FloTrack/MileSplit, RunnerSpace, ESPN/NCAA. Interviews filmed in front of Olympic Trials / World Athletics backdrops
(trials21, budapest23, mjw_ultimate) play audio-only over other pictures with the quote on screen."""

TAGS = {
    "vlog26": "Sha'Carri Richardson · YouTube, 2026", "trackday": "Sha'Carri Richardson · YouTube",
    "star_lila": "LILA × Star Athletics", "uil17": "UIL State 2017 · fan video, Ron Jones",
    "signing": "Carter HS signing day · 2017", "dmn17": "The Dallas Morning News · 2017", "ncaa1075": "LetsRun · NCAA 2019",
    "fox4track": "FOX 4 Dallas", "miramar23": "Miramar 2023 · fan video, Trackside Content", "usatf23": "USATF 2023 · fan video",
    "stawell": "Stawell Gift 2026 · fan video, RevBois", "trials21": "LetsRun · 2021 Trials press conference",
    "better23": "CITIUS MAG · 2023", "citius22a": "CITIUS MAG · 2022", "budapest23": "LetsRun · Budapest 2023",
    "bodycam": "FHP bodycam · via FOX 4 Dallas", "coleman": "CITIUS MAG · 2025", "mjw_pre26": "LetsRun · 2026",
    "mjw_ultimate": "LetsRun · 2026", "boogie": "Track & Field Black History",
}
CROPS_ = {}
SHA = ("Sha'Carri Richardson", "", "")

# cold open: her own vlog, on training with the Star Athletics group
PRE_SB = ("vlog26", 162.13, 184.57, "Sha'Carri Richardson · YouTube, 2026", dict(subs=1))

SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("and right after that she skipped", 2), "ncaa1075", 23.2, 35.9, "LetsRun · NCAA 2019",
     dict(subs=1, name=("Sha'Carri Richardson", "after running 10.75 · age 19", "LetsRun, Austin 2019"))),
    (("then her test came back", 3), "trials21", 406.9, 426.5, "LetsRun · 2021 Trials press conference",
     dict(raw=1, vsrc="dmn17", vss=3.0, quote="I am grateful for her giving me life... I love her and I know she loved me.", who="Sha'Carri Richardson, June 2021")),
    (("on paper she was the fastest", 3), "citius22a", 4.3, 35.9, "CITIUS MAG · 2022",
     dict(subs=1, name=("Sha'Carri Richardson", "after missing the 2022 world team", "CITIUS MAG, Eugene"))),
    (("and in budapest", 4), "better23", 53.5, 64.5, "CITIUS MAG · 2023", dict(subs=1, name=("Sha'Carri Richardson", "\"I'm not back, I'm better\"", "CITIUS MAG, 2023"))),
    (("now here go where the story turn", 5), "fox4track", 220.7, 236.6, "FOX 4 Dallas", dict(subs=1, name=("Sha'Carri Richardson", "a Dallas track named after her", "FOX 4 Dallas"))),
    (("at the prefontaine classic she finished last again", 6), "coleman", 319.5, 335.3, "CITIUS MAG · 2025",
     dict(subs=1, name=("Christian Coleman", "her boyfriend · training partner", "CITIUS MAG, 2025"))),
    (("she did win nationals", 7), "bodycam", 187.31, 195.6, "FHP bodycam · via FOX 4 Dallas", dict(raw=1, subs=1)),
    (("and at the ultimate championship", 7), "mjw_pre26", 122.1, 132.4, "LetsRun · 2026",
     dict(vsrc="vlog26", vss=271.0, quote="Y'all don't understand the type of mental warfare I be going through on a regular day basis.", who="Melissa Jefferson-Wooden, July 2026")),
    (("one race she looked like", 7), "mjw_ultimate", 191.0, 214.52, "LetsRun · 2026",
     dict(raw=1, vsrc="vlog26", vss=390.0, quote="Everybody's fast. If I take out time to just focus on one specific person, then I'm not focused on what I need to do.", who="Melissa Jefferson-Wooden, Sept 2026")),
    (("END", 10), "vlog26", 196.0, 199.75, "Sha'Carri Richardson · YouTube, 2026", dict(raw=1, subs=1)),
]

POOL = {
    1: [("vlog26", 20.0, {}), ("vlog26", 126.0, {}), ("star_lila", 10.0, {}), ("vlog26", 231.0, {}), ("vlog26", 284.0, {}),
        ("vlog26", 403.0, {}), ("star_lila", 30.0, {}), ("vlog26", 258.0, {}), ("trackday", 600.0, {}), ("vlog26", 178.0, {})],
    2: [("uil17", 4.0, {}), ("dmn17", 1.0, {}), ("uil17", 30.0, {}), ("signing", 175.0, {}), ("dmn17", 20.0, {}),
        ("signing", 190.0, {}), ("ncaa1075", 60.0, {}), ("uil17", 55.0, {}), ("ncaa1075", 230.0, {}), ("dmn17", 55.0, {})],
    3: [("citius22a", 40.0, dict(bw=1)), ("dmn17", 30.0, dict(bw=1)), ("signing", 120.0, dict(bw=1)), ("citius22a", 60.0, dict(bw=1)),
        ("star_lila", 20.0, dict(bw=1)), ("vlog26", 85.0, dict(bw=1)), ("citius22a", 25.0, dict(bw=1)), ("vlog26", 245.0, dict(bw=1))],
    4: [("usatf23", 0.5, {}), ("miramar23", 10.0, {}), ("usatf23", 12.0, {}), ("better23", 150.0, {}), ("miramar23", 24.0, dict(slow=0.6)),
        ("better23", 200.0, {}), ("usatf23", 20.0, {})],
    5: [("vlog26", 112.0, {}), ("vlog26", 205.0, {}), ("vlog26", 140.0, {}), ("vlog26", 271.0, {}), ("vlog26", 390.0, {}),
        ("vlog26", 296.0, {}), ("vlog26", 33.0, {}), ("star_lila", 40.0, {})],
    6: [("vlog26", 59.0, dict(bw=1)), ("coleman", 380.0, {}), ("vlog26", 152.0, dict(bw=1)), ("vlog26", 324.0, dict(bw=1)), ("vlog26", 245.0, dict(bw=1)),
        ("vlog26", 165.0, dict(bw=1)), ("coleman", 420.0, {}), ("vlog26", 416.0, dict(bw=1))],
    7: [("bodycam", 100.0, {}), ("bodycam", 30.0, {}), ("vlog26", 66.0, {}), ("vlog26", 360.0, {}), ("vlog26", 337.0, {}),
        ("trackday", 150.0, {}), ("trackday", 250.0, {}), ("vlog26", 350.0, {})],
    8: [("vlog26", 218.0, {}), ("boogie", 60.0, {}), ("vlog26", 377.0, {}), ("boogie", 300.0, {}), ("vlog26", 430.0, {}),
        ("boogie", 560.0, {}), ("star_lila", 50.0, {})],
    9: [("boogie", 420.0, dict(bw=1)), ("vlog26", 99.0, {}), ("trackday", 200.0, {}), ("boogie", 640.0, {}), ("vlog26", 192.0, {})],
    10: [("fox4track", 20.0, {}), ("trackday", 300.0, {}), ("vlog26", 311.0, {}), ("fox4track", 120.0, {}), ("trackday", 520.0, {}),
         ("vlog26", 438.0, dict(bw=1)), ("trackday", 420.0, {}), ("vlog26", 443.0, dict(bw=1))],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, v=0.2: O(t0, t1 - t0, ("amb", nm, v))
    END = {p: PART.get(p + 1, PART[p] + 70) for p in PART}

    def roll(p, step=3.6):
        pool = POOL[p]; t = PART[p] - 0.05; i = 0
        while t < END[p] - 1.0:
            src, ss, o = pool[i % len(pool)]; o = dict(o); jump = (i // len(pool)) * 6.0
            if i == 0: o.setdefault("tr", "leak")
            S(t, src, ss + jump, crop=CROPS_.get(src), **o); i += 1; t += step

    for p in PART: roll(p)
    for p, nm in ((2, "The Rise"), (5, "The Rival"), (8, "The Move")):
        chapter(PART[p] + 0.2, f"{p:02d}", nm)
    # 1
    O(a("melissa jefferson", PART[1]) - 0.2, 3.4, ("title", "The fastest woman in America", "Melissa Jefferson-Wooden"))
    O(a("boogie johnson", PART[1] + 15) - 0.3, 3.2, ("title", "Her new coach · Dallas", "Boogie Johnson"))
    # 2
    O(a("carter high school", PART[2]) + 1.0, 2.8, ("title", "Dallas, Texas", "Carter High School"))
    O(a("ran 10 75", PART[2] + 10) - 0.2, 3.6, ("number", "10.75", "fastest woman in college history", "NCAA · Austin · June 2019 · age 19"))
    O(a("signed with nike", PART[2] + 20) - 0.3, 2.8, ("stamp", "June 2019", "Turns pro with Nike"))
    # 3
    O(a("olympic trials", PART[3]) - 0.2, 3.2, ("title", "U.S. Olympic Trials · June 2021", "10.86"))
    O(a("30 day ban", PART[3] + 10) - 0.2, 3.2, ("stamp", "Positive test · THC", "30-day ban · misses Tokyo"))
    O(a("finished dead last", PART[3] + 20) - 0.6, 3.2, ("wipe", ["Pre Classic, 2021.", "Dead last."], "11.14 · 9th of 9"))
    O(a("no world team", PART[3] + 25) - 0.3, 2.8, ("stamp", "USATF 2022", "Out in round 1 · no world team"))
    # 4
    O(a("ran 10 65", PART[4]) - 0.2, 3.8, ("number", "10.65", "world champion · championship record", "Budapest · Aug 21, 2023 · lane 9"))
    # 5
    O(a("star athletics in florida", PART[5]) - 0.3, 3.2, ("title", "Coach Dennis Mitchell · Florida", "Star Athletics"))
    O(a("silver behind", PART[5] + 15) - 1.0, 5.0, ("board", "Paris 2024 · women's 100m final", [("1  Julien Alfred", "10.72", "St Lucia", 0), ("2  Sha'Carri Richardson", "10.87", "", 1), ("3  Melissa Jefferson", "10.92", "stress fracture that year", 0)], ""))
    # 6
    O(a("seattle airport", PART[6]) - 0.4, 3.2, ("stamp", "July 27, 2025 · Seattle", "Arrested · she later apologized"))
    O(a("meanwhile melissa", PART[6] + 15) - 0.2, 6.0, ("h2h", "2025 · same camp", "Sha'Carri", "Melissa", [("Prefontaine Classic 100m", "11.19", "10.75", "b"), ("World Champs 100m · Tokyo", "10.94", "10.61", "b"), ("World Champs 200m · Tokyo", "—", "21.68", "b")], "Melissa unbeaten over 100m in 2025"))
    O(a("now it had a new queen", PART[6] + 25) - 0.4, 3.4, ("wipe", ["Same camp.", "New queen."], "2025"))
    # 7
    O(a("104 miles an hour", PART[7]) - 0.3, 3.0, ("title", "January 2026 · Florida", "104 mph"))
    O(a("every time they lined up", PART[7] + 5) - 0.2, 6.2, ("h2h", "2026 · 100m head to head", "Sha'Carri", "Melissa", [("Prefontaine Classic", "10.79", "10.78", "b"), ("Silesia", "10.96", "10.78", "b"), ("Ultimate Championship", "10.76", "10.62", "b")], "Melissa 3, Sha'Carri 0"))
    # 8
    O(a("now she going to boogie johnson", PART[8]) - 0.2, 3.0, ("title", "Hurdles coach · Hurdle Mechanic", "Boogie Johnson"))
    O(a("delilah muhammad", PART[8] + 10) - 0.4, 6.0, ("board", "Boogie Johnson · his biggest names", [("Dalilah Muhammad", "400mH", "2 world records · Olympic gold", 0), ("Brianna Rollins-McNeal", "100mH", "Olympic gold 2016", 0), ("Kristi Castlin", "100mH", "Olympic bronze 2016", 0), ("World-class 100m sprinter", "—", "none", 1)], ""))
    # 9
    O(a("carmelita jeter", PART[9]) - 0.4, 3.2, ("title", "John Smith's last 100m world champion", "Carmelita Jeter · 2011"))
    O(a("15 years ago", PART[9] + 10) + 0.4, 3.0, ("number", "15 YEARS", "since his last 100m world champion", "Daegu 2011"))
    # 10
    O(a("world championships in beijing", PART[10]) - 0.3, 6.0, ("board", "The window", [("World Championships", "2027", "Beijing · September", 0), ("Olympic Games", "2028", "Los Angeles · July · at home", 0), ("Sha'Carri's age in LA", "28", "", 1)], ""))
    O(a("iron sharpened iron", PART[10] + 15) - 0.3, 3.4, ("wipe", ["Iron sharpens iron."], ""))
