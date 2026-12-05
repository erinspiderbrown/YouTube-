"""EDL for the Kalen Walker video (5 Dec 2026). Stance (user): great at the 60, a fraud in the 100.
Identity: tools/photofinish.py (PHOTO FINISH). VO: Erin Brown Real clone, accent-gated, vo_kw.mp3. Score M1-M4.
Footage: his own vlogs and stream recaps, podcasts (Coach Rob, Forward Podcast, Nightcap, The Raw Room), fan phone videos
from the stands. No NCAA/ESPN/B1G+/FloTrack/RunnerSpace/NBC/WA footage: 994, 1028 and ticket carry an NCAA broadcast;
howi994 and recap2026 play broadcasts in screen share, so they are audio only over other B-roll (vsrc)."""

TAGS = {
    "40vlog": "Kalen Walker · YouTube, Oct 2024", "coachrob": "The Finish Line w/ Coach Rob",
    "40fan_stribe": "fan video · Nolan Stribe, Kinnick Stadium", "40fan_travis": "Travis Miller · Kinnick Stadium",
    "40_runnnsphere": "RunnnSphere", "40_closeup": "social clip · Kinnick Stadium", "beatme40": "social clip · Kinnick Stadium",
    "nightcap": "Nightcap · Oct 2024", "rawroom": "The Raw Room · Oct 2024", "tweetreact": "X · Oct 2024",
    "speed": "TikTok · Oct 2024", "what40": "social clip · Iowa indoor track",
    "prencaa": "interview · May 2025", "plans2025": "Kalen Walker · YouTube, 2025", "pressing": "Forward Podcast · 2024",
    "reportcard": "Kalen Walker · YouTube", "howi994": "Kalen Walker · YouTube, 2025", "recap2026": "Kalen Walker · YouTube, Aug 2026",
    "starts": "Kalen Walker · YouTube", "1009": "fan video · Tampa, Mar 2024", "b1g1017": "fan video · Big Ten 2025",
    "drake26": "fan video · Drake Relays 2026", "100loss": "fan video",
}
TOPCAP = "crop=iw:ih*0.76:0:ih*0.24"           # social clips: burned-in captions at the top
CROPS_ = {"40_closeup": TOPCAP, "40_runnnsphere": TOPCAP, "beatme40": "crop=iw:ih*0.66:0:ih*0.32",
          "speed": "crop=iw:ih*0.6:0:ih*0.17", "tweetreact": "crop=iw:ih*0.62:0:ih*0.19"}
WATCH = "crop=iw:ih*0.36:0:0"                   # Travis Miller's clip: the hand-held timer reading 4.15
NC = "crop=iw:ih*0.33:0:ih*0.18"                # Nightcap: the two hosts' panel

PRE_SB = ("40vlog", 190.3, 196.1, TAGS["40vlog"],
          dict(subs=1, name=("Kalen Walker", "sprinter · Iowa", "his vlog, the day of the 40")))

SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("kalen walker ran", 1), "coachrob", 3716.0, 3736.26, TAGS["coachrob"],
     dict(subs=1, name=("Kalen Walker", "asked about an NFL pro day", "The Finish Line w/ Coach Rob"))),
    (("october 26", 3), "howi994", 314.6, 325.3, TAGS["howi994"],
     dict(subs=1, vsrc="starts", vss=505.0, quote="People are saying he's a start merchant. He can only start, he can't finish.", who="Kalen Walker, 2025")),
    (("and i really feel like a big part", 3), "nightcap", 0.0, 21.65, TAGS["nightcap"], dict(raw=1, subs=1, crop=NC)),
    (("and i really feel like a big part", 3), "rawroom", 6.25, 14.73, TAGS["rawroom"], dict(raw=1, subs=1)),
    (("so which one", 5), "plans2025", 187.8, 195.4, TAGS["plans2025"],
     dict(subs=1, name=("Kalen Walker", "before the 9.94", "his YouTube channel, 2025"))),
    (("so which one", 5), "reportcard", 257.1, 279.8, TAGS["reportcard"],
     dict(raw=1, subs=1, vsrc="drake26", vss=1.0, quote="People are catching me... if you're running 10.3, 10.4, you're not catching me at the end.", who="Kalen Walker, grading his own 100 finish")),
    (("then the injuries", 7), "recap2026", 917.4, 947.2, TAGS["recap2026"],
     dict(raw=1, subs=1, vsrc="what40", vss=0.5, quote="It's not that I'm good at the 60 and bad at the 100.", who="Kalen Walker, Aug 2026")),
    (("and honestly i think", 7), "pressing", 446.3, 463.8, TAGS["pressing"],
     dict(raw=1, subs=1, name=("Kalen Walker", "on his injuries", "Forward Podcast, 2024"))),
    (("and honestly i think", 7), "recap2026", 1407.2, 1424.9, TAGS["recap2026"],
     dict(raw=1, subs=1, vsrc="starts", vss=640.0, quote="I was just racing, getting hurt, racing, getting hurt.", who="Kalen Walker, on 2026")),
    (("then he come out indoors", 7), "40vlog", 304.0, 307.8, TAGS["40vlog"], dict(raw=1, subs=1)),
    (("so where he at now", 8), "plans2025", 133.0, 148.6, TAGS["plans2025"], dict(raw=1, subs=1)),
    (("so why everybody", 8), "recap2026", 100.9, 111.6, TAGS["recap2026"],
     dict(raw=1, subs=1, name=("Kalen Walker", "after his last season", "his YouTube channel, Aug 2026"))),
]

BW = dict(bw=1)
V, FS = "40vlog", "40fan_stribe"
BEATS = {  # part: [(phrase, src, ss, opts)]; each shot runs until the next beat
    1: [("kalen walker ran", FS, 18.0, {}), ("and the internet lost", "tweetreact", 0.0, {}),
        ("4 15", "40fan_travis", 0.5, dict(crop=WATCH)), ("faster than anybody", "40_runnnsphere", 2.0, {}),
        ("then 7 months later", "b1g1017", 2.0, {}), ("this little dude", V, 300.0, {}),
        ("the next big thing", V, 655.0, {}), ("i aint gonna hold you", "prencaa", 10.0, {}),
        ("most overhyped", "40_closeup", 6.0, BW), ("he good at the 60", "starts", 518.0, {}),
        ("but the 100", "drake26", 3.0, {}), ("that 9 94 was one night", "b1g1017", 7.0, BW),
        ("so im gonna break down", V, 600.0, {}), ("and why i think", "prencaa", 40.0, BW)],
    2: [("kalen grew up", V, 20.0, {}), ("his senior season", "prencaa", 30.0, BW),
        ("went to junior college", V, 120.0, {}), ("his own words", "prencaa", 50.0, {}),
        ("but indoors", "what40", 0.0, {}), ("6 51 in the 60", "starts", 525.0, {}),
        ("second at ncaa indoors", V, 178.0, {}), ("that part real", "prencaa", 70.0, {}),
        ("the first 30 meters", "starts", 532.0, dict(slow=0.5)), ("problem is", "1009", 2.0, {})],
    3: [("october 26", FS, 0.0, {}), ("iowa against northwestern", V, 600.0, {}),
        ("almost 70", FS, 40.0, {}), ("kalen lined up", V, 560.0, {}),
        ("and the clock", "40fan_travis", 0.5, dict(crop=WATCH)), ("the combine record", "40_closeup", 8.0, {}),
        ("so now the whole internet", "tweetreact", 6.0, {}), ("but peep", FS, 50.0, BW),
        ("it was timed on gates", "beatme40", 0.0, {}), ("on their own field", FS, 24.0, {}),
        ("you cant put that", "40_runnnsphere", 6.0, BW), ("nobody cared though", "speed", 14.0, {}),
        ("next thing you know", "nightcap", 22.0, dict(crop=NC)), ("he got videos", "beatme40", 3.0, {}),
        ("and folks telling", "40_runnnsphere", 11.0, {}),
        ("and i really feel like a big part", "tweetreact", 14.0, {}), ("the times aint never", "100loss", 21.0, BW)],
    4: [("now the 994", "prencaa", 0.0, BW), ("may 30", "100loss", 0.0, {}),
        ("and look his win", "starts", 120.0, {}), ("but look at that whole night", "100loss", 6.0, {}),
        ("somebody ran 975", "1009", 3.0, {}), ("every mens sprint", "100loss", 12.0, BW),
        ("and in his heat", "prencaa", 30.0, dict(blur=1)), ("when the whole heat", "100loss", 18.0, {}),
        ("and kalen walked in", "prencaa", 60.0, {}), ("more than a tenth", "prencaa", 80.0, dict(slow=0.5))],
    5: [("weeks later", "prencaa", 90.0, BW), ("and he aint been close", "drake26", 5.0, {}),
        ("1013", "drake26", 7.0, dict(blur=1)), ("every 100 he ran", "drake26", 9.0, {}),
        ("his ass aint touched", "1009", 6.0, BW), ("so which one", V, 655.0, {}),
        ("the dude that ran 994", "b1g1017", 8.0, dict(slow=0.5)), ("or the dude that been", "drake26", 10.0, BW)],
    6: [("here go the part", V, 640.0, BW), ("he was at iowa", V, 500.0, {}),
        ("ncaa outdoors in the 100", "prencaa", 20.0, dict(blur=1)), ("never made an ncaa final", "100loss", 18.0, BW),
        ("never ran a 200", "1009", 4.0, {}), ("he did win the big", "b1g1017", 0.0, {}),
        ("thats all he got", "b1g1017", 9.0, BW), ("everything else he known", "starts", 518.0, {}),
        ("second indoors", "what40", 6.0, {}), ("thats a 60 meter runner", "starts", 528.0, dict(slow=0.5)),
        ("just dont sell", "40_closeup", 12.0, {})],
    7: [("then the injuries", V, 302.0, BW), ("2022", "prencaa", 100.0, dict(blur=1)),
        ("five years", V, 640.0, BW), ("and honestly i think", "prencaa", 45.0, {}),
        ("from what ive seen", "what40", 0.0, {}), ("october halftime", FS, 30.0, {}),
        ("he out there running", "beatme40", 2.0, dict(slow=0.5)),
        ("then he come out indoors", "starts", 520.0, {}), ("and by the time outdoors", "100loss", 6.0, BW),
        ("he dont do no speed", "drake26", 4.0, {}), ("his last 200", "1009", 0.0, dict(blur=1)),
        ("back in 2024", V, 192.0, {}), ("thats the problem", "1009", 5.0, dict(slow=0.5)),
        ("them last 40 meters", "b1g1017", 6.0, dict(slow=0.5)), ("same plan every", V, 640.0, BW)],
    8: [("so where he at now", V, 655.0, BW), ("his college day", "prencaa", 95.0, {}),
        ("the last time he ran", "drake26", 0.0, {}), ("then he went to usas", "100loss", 0.0, {}),
        ("no pro contract", V, 660.0, BW), ("so why everybody", "tweetreact", 10.0, {}),
        ("cause a 415", "40_runnnsphere", 10.0, {}), ("on paper", "what40", 14.0, {}),
        ("the rest was hype", FS, 55.0, BW), ("and if you think", V, 670.0, {})],
}

HEAT = [("Kalen Walker · Iowa", "9.94", "PB · was 10.06", 1), ("Max Thomas", "10.03", "PB · was 10.13", 0),
        ("Malachi Snow", "10.04", "PB · was 10.13", 0), ("Tristyn Flores", "10.05", "PB · was 10.37", 0),
        ("Jerome Campbell", "10.12", "PB · was 10.31", 0), ("Rodrick Pleasant", "10.16", "PB · was 10.38", 0),
        ("Tevijon Williams", "10.24", "", 0), ("Demetrius Rolle", "10.26", "", 0)]
SINCE = [("May 30 '25", 9.94, 1), ("NCAA semi", 10.23, 1), ("", 10.13, 1), ("", 10.12, 0), ("", 10.30, 1), ("", 10.19, 1),
         ("", 10.27, 1), ("", 10.25, 1), ("USAs", 10.15, 0)]


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if (p == 1 and i == 0) else a(ph, PART[p] - 0.5) - 0.12
            o = dict(o)
            if i == 0 and p > 1: o.setdefault("tr", "leak")
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    for n, (p, nm) in enumerate(((3, "4.15"), (4, "One Windy Night"), (5, "Every Race Since"), (6, "Five Seasons"),
                                 (7, "Hurt Every Year"), (8, "Where He At Now"))):
        chapter(PART[p] + 0.2, f"{n + 1:02d}", nm)
    # 1
    O(a("4 15", PART[1]) - 0.1, 2.6, ("number", "4.15", "40-yard dash · halftime", "Kinnick Stadium · Oct 26, 2024"))
    O(a("then 7 months later", PART[1]) + 1.2, 3.0, ("number", "9.94", "100 m · NCAA West First Round", "May 30, 2025", (9.80, 10.40)))
    O(a("small town in iowa", PART[1]) - 0.2, 2.6, ("title", "Eddyville, Iowa", "Kalen Walker", "bl", "IOWA · SPRINTS"))
    O(a("that 9 94 was one night", PART[1]) - 0.1, 3.4, ("wipe", ["One good night.", "Every race since."], ""))
    # 2
    O(a("ran 10 65", PART[2]) - 0.1, 2.6, ("number", "10.65", "his 100 in junior college", "Indian Hills CC · 2021"))
    O(a("his own words", PART[2]) - 0.1, 3.0, ("quote", "It was just walk-on standards.", "Kalen Walker, Daily Iowan, 2024"))
    O(a("6 51 in the 60", PART[2]) - 0.1, 3.0, ("number", "6.51", "60 m · school record", "indoors"))
    O(a("second at ncaa indoors", PART[2]) - 0.1, 4.6, ("board", "60 m · his medals", [("NCAA indoors 2024", "2nd", "", 0), ("Big Ten indoors 2026", "1st", "", 0), ("NCAA indoors 2026", "3rd", "", 0)], "all of them in the 60"))
    O(a("the 100 got 70", PART[2]) - 0.1, 2.8, ("wipe", ["30 meters: elite.", "70 more to go."], ""))
    # 3
    O(a("october 26", PART[3]) + 0.4, 2.8, ("date", "October 26, 2024", "Iowa vs. Northwestern · halftime"))
    O(a("and the clock", PART[3]) + 0.2, 3.6, ("board", "40-yard dash", [("Kalen Walker · halftime", "4.15", "gates · Iowa strength staff", 1), ("NFL Combine record", "4.21", "Xavier Worthy · 2024", 0)], "not the same test"))
    O(a("it was timed on gates", PART[3]) - 0.1, 3.2, ("stamp", "Unofficial", "timed at halftime, on their own field"))
    O(a("and i really feel like a big part", PART[3]) + 1.2, 4.0, ("quote", "Iowa just churns out the most athletic white people ever.", "a reply under the viral clip, X, Oct 2024"))
    # 4
    O(a("may 30", PART[4]) - 0.1, 3.4, ("title", "NCAA West First Round · Texas A&M", "May 30, 2025", "bl", "QF · HEAT 2"))
    O(a("and look his win", PART[4]) + 0.8, 3.2, ("number", "+1.1", "his wind · legal", "quarterfinal heat 2"))
    O(a("the other two heats", PART[4]) - 0.1, 5.2, ("board", "Men's 100 m quarterfinals · wind", [("Heat 1", "+2.1", "illegal · 9.75 winner", 0), ("Heat 2 · Walker", "+1.1", "legal", 1), ("Heat 3", "+2.4", "illegal", 0)], "every sprint heat that night: tailwind"))
    O(a("and in his heat", PART[4]) - 0.1, 12.4, ("board", "Men's 100 m · quarterfinal heat 2 · wind +1.1", HEAT, "6 of 8 ran lifetime bests", ("Athlete", "Time", "")))
    O(a("and kalen walked in", PART[4]) + 0.8, 3.0, ("number", "-0.12", "10.06 to 9.94 in one race"))
    # 5
    O(a("1023", PART[5]) - 0.1, 2.8, ("stamp", "18th", "NCAA semis · 10.23"))
    O(a("1013", PART[5]) - 0.3, 7.4, ("scale", "Every 100 since the 9.94", SINCE, 9.90, 10.40, 9.94, "hollow = wind-aided"))
    # 6
    O(a("ncaa outdoors in the 100", PART[6]) - 0.1, 11.6, ("board", "NCAA outdoors · the 100", [("2023", "32nd", "out in the first round · 10.48", 0), ("2024", "—", "hurt, did not run", 0), ("2025", "18th", "semis · 10.23", 1), ("2026", "—", "not entered", 0)], "never in an NCAA 100 final", ("Year", "Place", "")))
    O(a("never ran a 200", PART[6]) - 0.1, 2.8, ("stamp", "0", "200s at an NCAA meet"))
    O(a("he did win the big", PART[6]) + 0.4, 3.0, ("number", "10.17", "Big Ten 100 title", "May 18, 2025"))
    # 7
    O(a("2022", PART[7]) - 0.1, 22.0, ("board", "Hurt every year", [("2022", "early season", "missed nationals", 0), ("2023", "surgery", "", 0), ("2024", "~6 weeks out", "before Olympic Trials", 0), ("2025", "hurt fall + winter", "no indoor races", 0), ("2026", "hamstring", "missed training + meets", 1)], "5 seasons · 5 with an injury", ("Year", "", "")))
    O(a("11 60 meter races", PART[7]) - 0.1, 3.0, ("number", "11", "60 m races · Jan 24 – Mar 14, 2026"))
    O(a("his last 200", PART[7]) - 0.1, 3.6, ("number", "21.37", "his last 200", "April 6, 2024 · none since"))
    O(a("no 200s", PART[7]) + 0.1, 2.6, ("stamp", "No 200s · 300s · 400s", "since April 2024"))
    O(a("back in 2024", PART[7]) - 0.1, 5.4, ("headline", "The Daily Iowan · May 7, 2024", "Walker says he's learned how to limit injuries and \"get faster without running.\"", ""))
    O(a("the 100 aint a 60", PART[7]) - 0.1, 3.0, ("wipe", ["The 100", "ain't a 60."], ""))
    # 8
    O(a("the last time he ran", PART[8]) + 1.6, 3.0, ("stamp", "DNF", "4x100 · NCAA final · bad exchange"))
    O(a("then he went to usas", PART[8]) - 0.1, 3.2, ("number", "19th", "USA Championships · 10.15w", "July 24, 2026"))
    O(a("no pro contract", PART[8]) - 0.1, 3.6, ("wipe", ["No contract.", "No shoe deal.", "No tryout."], ""))
    O(a("on paper", PART[8]) - 0.1, 4.0, ("board", "On paper", [("60 m", "6.51", "elite", 1), ("100 m", "9.94", "one night · then 10.1–10.3", 0)], ""))
    # sound design
    AMB(a("kalen walker ran", PART[1]) + 0.1, a("4 15", PART[1]) + 3.0, "amb_stadium", 0.16)
    AMB(a("october 26", PART[3]) - 0.2, a("so now the whole internet", PART[3]), "amb_stadium", 0.18)
    AMB(a("may 30", PART[4]) - 0.2, PART[5] - 0.3, "amb_meet", 0.13)
    AMB(a("but look at that whole night", PART[4]), a("and in his heat", PART[4]) + 3.0, "amb_wind", 0.16)
    AMB(a("the last time he ran", PART[8]) - 0.2, a("no pro contract", PART[8]), "amb_meet", 0.10)
    SFX(a("4 15", PART[1]) - 0.55, "gun", 0.30)
    SFX(a("and look his win", PART[4]) - 0.3, "gun", 0.26)
    SFX(a("so which one", PART[5]) - 2.2, "heart", 0.28)
    SFX(a("and honestly i think", PART[7]) - 2.4, "riser", 0.20)
    SFX(a("on paper", PART[8]) - 1.8, "heart", 0.26)
