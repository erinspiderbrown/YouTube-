"""EDL for the Patrick Henner / UGA video (Dec 2026). Identity "THE INBOX" (ph_kinds.py): paper sheets, red marker, redaction bars.
Angle (user): Georgia covered it up and let him quietly retire, so he can still coach young boys; no crime alleged, he's into some very
strange things; the Running Effect podcast was nearly the only platform. Every fact is The Athletic's (Dec 16, 2026).
Rules: Running Effect clips (re1/re2) are never longer than ~5 s on screen (user, 16 Dec 2026), soundbites included.
No faces of minors: hsmeet (fan video) only in its wide shots. ugafac: never the Raycon ad, the Instagram screenshots or the credits.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
TAGS = {"re1": "The Running Effect Podcast · Dec 2024", "re2": "The Running Effect Podcast · Feb 2026",
        "ugafac": "Sports Dissected · UGA track facility", "specnew": "@reggiechatman · UGA track facility",
        "brookscsg": "Bulldawg Illustrated · 2021", "csgbhm": "Georgia Bulldogs · YouTube",
        "athens": "Infinite Destinations · Athens, GA", "uga2020": "UGA campus aerials · 2020",
        "georgetown": "Georgetown University campus", "coffee": "COFFEECLUB podcast · May 2024",
        "kform": "TRACK: All-Access", "hsmeet": "fan video · 2021"}
CROPS_ = {}
VERTCROP = set(); LAND = set()
BANNED_ = {"ugafac": [(33, 37), (74, 80), (91, 97), (106, 112), (134, 148), (164, 171), (223, 240), (316, 323), (380, 575), (690, 699), (725, 9999)],
           "hsmeet": [(0, 104), (116, 159), (171, 194), (211, 394), (411, 9999)],
           "coffee": [(0, 800)], "athens": [(0, 14), (155, 162)], "uga2020": [(0, 4)]}
SUBFIX_ = [("Hannah", "Henner")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: the host welcoming him back (2.95 s)
PRE_SB = ("re1", 0.00, 2.95, TAGS["re1"], dict(subs=1, raw=1, subfix=SUBFIX_))
SB_LIST = [
    # 9a -> 9b: how he met Hobbs (4.9 s)
    L("^", "9b", "re1", 2536.50, 2541.45, raw=1, **NM("Patrick Henner", "The Running Effect Podcast", "Dec 2024")),
    # 9b -> 9c: "Hobbs is plenty fast..." (4.3 s)
    L("^", "9c", "re1", 2798.25, 2802.60, raw=1),
    # 9d -> 9e: the Feb 2026 intro (4.8 s)
    L("^", "9e", "re2", 4.45, 9.28, raw=1, **NM("The Running Effect Podcast", "episode intro", "Feb 2026")),
]

SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); BL = dict(blur=1); BLW = dict(blur=1, bw=1)
BEATS = {
    "1a": [("+0", "athens", 21.0, LB), ("+3.5", "ugafac", 704.0, {}), ("+7", "re1", 224.0, {}), ("+11", "re2", 452.0, {})],
    "1b": [("+0", "uga2020", 50.0, {}), ("+3.5", "ugafac", 40.0, {}), ("+7", "ugafac", 300.0, BW), ("+10.5", "athens", 120.0, BW)],
    "1c": [("+0", "athens", 190.0, BL), ("+4", "uga2020", 100.0, {}), ("+8", "ugafac", 352.0, {}), ("+12", "re1", 1120.0, BW),
           ("+16", "uga2020", 140.0, BW), ("+19", "athens", 140.0, SL)],
    "2a": [("+0", "hsmeet", 200.0, {}), ("+4", "georgetown", 57.0, {}), ("+8", "georgetown", 190.0, {}), ("+12", "georgetown", 76.0, {}),
           ("+16", "georgetown", 400.0, {})],
    "2b": [("+0", "georgetown", 520.0, BW), ("+4", "georgetown", 600.0, BW), ("+8", "georgetown", 870.0, BW), ("+12", "georgetown", 500.0, BW)],
    "2c": [("+0", "georgetown", 300.0, BW), ("+4.5", "georgetown", 760.0, BWS)],
    "2d": [("+0", "re2", 565.0, {}), ("+4", "uga2020", 155.0, {}), ("+8", "ugafac", 98.0, {}), ("+12", "csgbhm", 157.0, SL)],
    "3a": [("+0", "ugafac", 22.0, BW), ("+3.5", "specnew", 42.0, {}), ("+7", "ugafac", 325.0, {})],
    "3b": [("+0", "ugafac", 352.0, BLW), ("+5", "athens", 100.0, BLW), ("+10", "ugafac", 300.0, BLW)],
    "3c": [("+0", "specnew", 47.0, {}), ("+4", "ugafac", 280.0, BW)],
    "3d": [("+0", "brookscsg", 20.0, {}), ("+4", "ugafac", 185.0, BL), ("+9", "uga2020", 60.0, BL), ("+13", "ugafac", 40.0, BL)],
    "3e": [("+0", "athens", 35.0, {}), ("+4", "uga2020", 70.0, {}), ("+8", "athens", 70.0, {}), ("+11", "uga2020", 85.0, BL)],
    "4a": [("+0", "csgbhm", 26.0, {}), ("+4", "csgbhm", 61.0, {}), ("+8", "ugafac", 340.0, BL)],
    "4b": [("+0", "ugafac", 704.0, {}), ("+4.5", "uga2020", 120.0, BW), ("+9", "ugafac", 310.0, {})],
    "4c": [("+0", "athens", 60.0, BL), ("+5", "uga2020", 90.0, BL), ("+10", "athens", 100.0, BL), ("+15", "uga2020", 110.0, {})],
    "4d": [("+0", "ugafac", 600.0, BW), ("+5", "athens", 165.0, BWS)],
    "5a": [("+0", "uga2020", 130.0, {}), ("+4", "athens", 145.0, {}), ("+8", "uga2020", 60.0, BL), ("+12", "athens", 175.0, {})],
    "6a": [("+0", "ugafac", 190.0, {}), ("+4", "ugafac", 180.0, BL), ("+8", "specnew", 56.0, {}), ("+12", "re2", 791.0, BW), ("+15.5", "uga2020", 145.0, {})],
    "6b": [("+0", "ugafac", 352.0, BW), ("+5", "athens", 120.0, BW)],
    "6b2": [("+0", "re1", 1344.0, BW), ("+3.6", "uga2020", 100.0, BW)],
    "7a": [("+0", "csgbhm", 87.0, BW), ("+4", "csgbhm", 105.0, {}), ("+8.5", "csgbhm", 200.0, BW)],
    "8a": [("+0", "uga2020", 146.0, BL), ("+4", "ugafac", 704.0, {}), ("+8", "athens", 35.0, {})],
    "8b": [("+0", "uga2020", 138.0, {}), ("+3.5", "athens", 55.0, {})],
    "8c": [("+0", "ugafac", 22.0, BWS), ("+5", "athens", 190.0, BWS), ("+10", "uga2020", 100.0, BW), ("+13.5", "ugafac", 365.0, BW)],
    "9a": [("+0", "re2", 1017.0, {}), ("+3.5", "hsmeet", 401.0, {}), ("+6.5", "kform", 5.0, {})],
    "9b": [("+0", "kform", 12.0, {}), ("+4", "coffee", 1745.0, {}), ("+8", "kform", 20.0, {}), ("+12", "coffee", 1900.0, {}), ("+15", "kform", 0.0, SL)],
    "9c": [("+0", "kform", 24.0, {}), ("+3.5", "coffee", 2100.0, {}), ("+7", "re1", 2810.0, {}), ("+10.5", "kform", 16.0, SL)],
    "9d": [("+0", "re1", 112.0, {}), ("+3.5", "re2", 113.0, {}), ("+7", "re1", 560.0, {}), ("+10.5", "re2", 339.0, {}), ("+14", "re2", 678.0, {})],
    "9e": [("+0", "re2", 1130.0, BL), ("+4.5", "re1", 1456.0, BL), ("+9", "uga2020", 120.0, BL)],
    "9e2": [("+0", "re2", 1243.0, {}), ("+4", "ugafac", 704.0, BW), ("+7.5", "athens", 21.0, SL)],
    "10a": [("+0", "specnew", 47.0, BL), ("+5", "ugafac", 352.0, BL)],
    "10b": [("+0", "re1", 1680.0, BW), ("+4", "re2", 1695.0, BW), ("+7.5", "specnew", 52.0, BLW)],
    "11a": [("+0", "ugafac", 22.0, BL), ("+5", "uga2020", 110.0, BL)],
    "11b": [("+0", "athens", 140.0, BW)],
    "11b2": [("+0", "hsmeet", 109.0, {}), ("+4", "re2", 1921.0, BW)],
    "11c": [("+0", "uga2020", 20.0, BWS), ("+4.5", "athens", 200.0, BW), ("+8.5", "georgetown", 500.0, BW), ("+12.5", "re1", 2016.0, BW)],
    "11d": [("+0", "hsmeet", 401.0, SL), ("+4", "athens", 21.0, BWS)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    ST = lambda t, dur, *x: O(t, dur, ("statement",) + x)
    DOC = lambda t, dur, *x: O(t, dur, ("doc",) + x)
    Q = lambda t, dur, text, who, mark=None: O(t, dur, ("quote", text, who, mark))
    P = PART
    # ---- open
    IN(P["1a"] + 7.3, 3.6, "Patrick Henner", "Distance coach since 1984", "")
    title(P["1c"] + 0.5, 6.0, "The Athletic · December 16, 2026", "No charges. No crime alleged.")
    # ---- File 01: forty years
    chapter(P["2a"] - 0.05, 1, "Forty years")
    date(P["2a"] + 3.0, 3.6, "1984 · 1985 · 1986", "Blacksburg High · state titles")
    number(P["2a"] + 13.5, 4.0, "2011", "NCAA cross country title", "Georgetown women")
    title(P["2b"] + 1.5, 5.0, "Georgetown · 2015", "2 investigations into the track program")
    date(P["2d"] + 4.4, 3.6, "June 2022", "Georgia hires Patrick Henner")
    # ---- File 02: the screenshots
    chapter(P["3a"] - 0.05, 2, "The screenshots")
    date(P["3a"] + 3.0, 3.4, "June 2023", "the men's team group chat")
    DOC(P["3b"] + 0.4, 15.6, "The Athletic · what the screenshots showed",
        ["Followed pages posting shirtless young boys", "in swim briefs.", "Liked and commented on photos of teenage dancers.",
         "An ad for a paid adult site promoting", "a video of a young male."], (0, 2, 3))
    IN(P["3d"] + 0.4, 3.4, "Josh Brooks", "Athletic director, Georgia", "")
    O(P["3d"] + 4.2, 12.4, ("email", "anonymous", "Josh Brooks; UGA Equal Opportunity Office",
                            "Sexual misconduct, UGA distance and track head coach", "June 23, 2023",
                            ("[screenshots attached]", "████████████████████", "████████████"), (1, 2)))
    number(P["3e"] + 6.0, 4.2, "9", "images forwarded", "by a UGA deputy police chief")
    Q(P["3e"] + 11.6, 5.4, "I am sorry you have to share this.", "Darrice Griffin, Title IX coordinator · via The Athletic", "sorry")
    # ---- File 03: the quiet exit
    chapter(P["4a"] - 0.05, 3, "The quiet exit")
    IN(P["4a"] + 3.0, 3.4, "Caryl Smith Gilbert", "Head coach, Georgia track & field", "")
    title(P["4a"] + 7.0, 5.6, "Text to the team · about 4 days later", "Coach Henner is retiring from collegiate coaching.")
    number(P["4b"] + 3.0, 4.6, "6", "head coaches retired since 2021", "Henner: the only one with no press release")
    DOC(P["4c"] + 3.5, 14.5, "UGA Police · records request, Jan to Jul 2023",
        ["Incident reports: none", "Dispatch logs: none", "Referrals: none", "Reports to SafeSport: none"], (0, 1, 2, 3))
    title(P["5a"] + 7.0, 7.0, "Roy Taylor · police procedure expert", "Even with no crime, write down the process.")
    # ---- File 04: the exit interview
    chapter(P["6a"] - 0.05, 4, "The exit interview")
    date(P["6a"] + 3.0, 3.6, "November 2023", "exit interview · director Tom Chorny")
    title(P["6b"] + 4.0, 5.0, "Case reopened", "No findings. Nothing made public.")
    # ---- File 05: never go public
    chapter(P["8a"] - 0.05, 5, "Never go public")
    date(P["8a"] + 3.0, 3.2, "2025", "a runner goes to associate AD Tanner Stines")
    title(P["8b"] + 0.3, 5.6, "Forwarded to Josh Brooks and President Jere Morehead", "Morehead never wrote back.")
    Q(P["8c"] + 0.2, 6.2, "This will never go public.", "Tanner Stines, as the runner recalls it · via The Athletic", "never go public")
    # ---- File 06: the podcast
    chapter(P["9a"] - 0.05, 6, "The podcast")
    IN(P["9a"] + 6.9, 3.0, "Hobbs Kessler", "Olympian · 800m and 1500m", "")
    number(P["9b"] + 13.0, 4.6, "4:48.79", "2000m indoor world record", "Hobbs Kessler · January 2026")
    number(P["9d"] + 3.0, 4.2, "3", "appearances", "The Running Effect podcast")
    Q(P["9e"] + 2.0, 5.6, "…left Georgia in June 2024.", "The Running Effect · episode description", "June 2024")
    title(P["9e"] + 8.2, 4.6, "The Athletic", "Retired June 2023.")
    # ---- File 07: the account
    chapter(P["10a"] - 0.05, 7, "The account")
    DOC(P["10a"] + 3.0, 8.0, "The Athletic · the new Instagram account",
        ["Kept following minors.", "Tried to message a 13-year-old boy."], (0, 1))
    Q(P["10b"] + 1.0, 4.6, "I did retire.", "Patrick Henner to The Athletic", "retire")
    title(P["10b"] + 7.0, 4.0, "Hours after the call", "The account was deleted.")
    ST(P["11a"] + 0.4, 10.0, "UGA Athletics", "statement to The Athletic",
       ["We reject any suggestion that the University", "of Georgia did not respond appropriately…",
        "Once Mr. Henner resigned, UGA Athletics had no basis", "to publicly disclose unsubstantiated allegations."], (2, 3))
    title(P["11c"] + 0.4, 5.0, "Patrick Henner has not been charged with any crime.", "This is my opinion of the facts above.")
    SFX(P["3d"] + 4.2, "ticks", 0.22)
    SFX(P["3e"] + 6.0, "shutter", 0.2)
    SFX(P["4c"] + 3.5, "ticks", 0.2)
    SFX(P["10b"] + 7.0, "glitch1", 0.25)
