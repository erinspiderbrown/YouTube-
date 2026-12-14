"""EDL for "The Craziest Excuses For Failing A Drug Test" (Dec 2026). Identity "THE PRINTOUT" (dte_kinds.py).
Shape: cold open on the Newsy anchor (Gil Roberts "might just take the cake") -> 1 Baumann toothpaste -> 2 Mitchell beers/wife
-> 3 Merritt ExtenZe (his own words: WaPo, TV4, WAVY presser, Rader) -> 4 Lawson beef bowl (Pig Trail, Power Hour, LetsRun)
-> 5 Gil Roberts kiss -> 8-year twist -> close on the anchor's "previously spotless record".
Footage rules: no NBC (WAVY / Rader race seconds banned), no Olympic broadcasts, no Diamond League, no NCAA/ESPN (Power Hour
opens on an ESPN Birmingham clip: audio only), no RunnerSpace/Flo. Commons photos credited in TAGS.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part;
any other phrase = split the VO at that phrase (soundbite plays there)."""
WC = "Wikimedia Commons"
TAGS = {"scripps_roberts": "Newsy · July 2017 · photos: Getty Images", "si_roberts": "SI Wire · Sports Illustrated · July 2017",
        "gil_trials2016_fan": "RunBlogRun · 2016", "ap_baumann": "AP Archive · 2000",
        "mitchell_milan96": "Milan Grand Prix · 1996", "mitchell_10ys": "10th Year Seniors · 2015",
        "wapo_merritt": "The Washington Post · 2012", "tv4_merritt": "TV4 Sport · 2011", "wavy_merritt_cas": "WAVY-TV 10 · October 2011",
        "rader_merritt": "Sports Wrap Live · Bruce Rader · 2013", "letsrun_merritt_2009worlds": "LetsRun.com · 2009",
        "letsrun_merritt_2013usa": "LetsRun.com · 2013", "letsrun_merritt_2013worlds": "LetsRun.com · 2013",
        "ibil_lawson": "IBIL · Jarrion Lawson interview", "lawson_ark_fan": "fan video · Arkansas", "letsrun_lawson_worlds": "LetsRun.com · 2017",
        "pigtrail_lawson": "Pig Trail Nation · 2020", "powerhour_lawson": "The Power Hour podcast",
        "ph_baumann": f"Dieter Baumann · photo: Sastognuti · {WC} · CC BY-SA 4.0", "ph_baumann2": f"photo: Matthias Reiß · {WC} · CC BY-SA 3.0",
        "ph_toothpaste": f"photo: Thomas Angermann · {WC} · CC BY-SA 2.0", "ph_cas": f"Court of Arbitration for Sport · photo: Fanny Schertzer · {WC} · CC BY 3.0",
        "ph_cas_door": f"photo: Fanny Schertzer · {WC} · CC BY 3.0", "ph_gyudon": f"photo: Calgary Reviews · {WC} · CC BY 2.0",
        "ph_lawson_2018": f"photo: jenaragon94 · {WC} · CC BY 2.0", "ph_lawson_2018b": f"photo: jenaragon94 · {WC} · CC BY 2.0",
        "ph_merritt_2012": f"photo: David Shankbone · {WC} · CC BY 3.0", "ph_merritt_osaka": f"photo: Eckhard Pecher · {WC} · CC BY 2.5",
        "ph_merritt_rio": f"photo: Citizen59 · {WC} · CC BY 3.0", "ph_wapo_cu": "The Washington Post · 2012", "ph_tv4_cu": "TV4 Sport · 2011",
        "ph_gil_cu": "Newsy · photo: Getty Images"}
CROPS_ = {"tv4_merritt": "crop=iw*0.82:ih*0.82:0:ih*0.18", "wavy_merritt_cas": "crop=iw*0.8:ih*0.8:0:0",
          "rader_merritt": "crop=iw*0.8:ih*0.8:iw*0.1:0", "ap_baumann": "crop=iw*0.78:ih*0.78:0:ih*0.22",
          "scripps_roberts": "crop=iw*0.88:ih*0.88:iw*0.12:ih*0.12", "si_roberts": "crop=iw*0.9:ih*0.9:iw*0.05:0",
          "mitchell_milan96": "crop=iw:ih*0.8:0:0"}
VERTCROP = set(); LAND = set()
BANNED_ = {"tv4_merritt": [(0, 82.0), (238.0, 270.0)],          # IOC officials + Olympic rings, World Champs race broadcast
           "wavy_merritt_cas": [(40.0, 51.0), (68.0, 79.0), (88.0, 101.0), (128.0, 165.0)],   # NBC-affiliate race inserts
           "rader_merritt": [(0, 11.0), (44.0, 69.0), (92.0, 131.0), (176.0, 999)],           # NBC-bugged race footage
           "powerhour_lawson": [(0, 135.0)], "si_roberts": [(26.0, 37.0), (48.0, 999)], "scripps_roberts": [(70.0, 999)],
           "wapo_merritt": [(162.0, 999)], "gil_trials2016_fan": [(0, 3.0), (54.5, 999)], "mitchell_10ys": [(105.0, 999)]}

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
PRE_SB = ("scripps_roberts", 1.22, 21.36, TAGS["scripps_roberts"], dict(subs=1))
SB_LIST = [
    L("^", "4c", "wapo_merritt", 26.03, 42.61, **NM("LaShawn Merritt", "2008 Olympic 400m champion", "The Washington Post · 2012")),
    L("^", "4d", "tv4_merritt", 37.64, 43.48, vsrc="tv4_merritt", vss=100.0),
    L("and da panel kinda", "4d", "wapo_merritt", 79.77, 89.23),
    L("his side took", "4e", "wavy_merritt_cas", 80.56, 106.92, vsrc="wavy_merritt_cas", vss=0.0),
    L("^", "4f", "wavy_merritt_cas", 59.10, 76.16, vsrc="wavy_merritt_cas", vss=101.0, **NM("LaShawn Merritt", "the day the rule was thrown out", "October 6, 2011")),
    L("^", "5a", "rader_merritt", 69.72, 91.56, vsrc="rader_merritt", vss=69.0),
    L("^", "5b", "letsrun_lawson_worlds", 3.12, 12.46, **NM("Jarrion Lawson", "world silver · long jump", "LetsRun.com · 2017")),
    L("^", "5c", "pigtrail_lawson", 198.58, 223.06, vsrc="ph_lawson_2018", vss=0.0, **NM("Jarrion Lawson", "on the phone · cleared", "Pig Trail Nation · 2020")),
    L("^", "5d", "powerhour_lawson", 244.56, 254.98, vsrc="ph_lawson_2018b", vss=0.0),
    L("then march", "5e", "powerhour_lawson", 295.54, 314.28, vsrc="ibil_lawson", vss=477.0, bw=1),
    L("^", "5f", "pigtrail_lawson", 365.94, 376.76, vsrc="ibil_lawson", vss=418.0),
    L("and i'm on", "5f", "powerhour_lawson", 1371.76, 1386.94, vsrc="ph_lawson_2018", vss=3.0, **NM("Jarrion Lawson", "The Power Hour podcast", "")),
    L("march 2017", "6a", "gil_trials2016_fan", 5.01, 16.61, **NM("Gil Roberts", "before Rio", "U.S. Olympic Trials · 2016")),
    L("^", "6c", "scripps_roberts", 38.20, 58.08),
    L("END", "6ff", "scripps_roberts", 58.44, 67.94),
]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1)
BEATS = {
    "1a": [("+0", "scripps_roberts", 14.3, {}), ("failed a drug test", "si_roberts", 11.6, {}), ("kissin", "ph_gil_cu", 0.0, {})],
    "1b": [("+0", "letsrun_merritt_2013usa", 30.0, BW), ("every one of", "ibil_lawson", 418.0, BWS), ("i really believe", "wapo_merritt", 65.0, {}),
           ("ain't buyin", "mitchell_milan96", 6.0, BWS), ("kissin one", "si_roberts", 45.0, SLB)],
    "2a": [("+0", "ph_baumann", 0.0, {}), ("distance runner", "ph_baumann2", 0.0, {}), ("late", "ap_baumann", 20.5, BW),
           ("his story", "ph_toothpaste", 0.0, {}), ("police actually", "ph_toothpaste", 4.0, dict(punch=0.2))],
    "2b": [("+0", "ap_baumann", 46.0, BW), ("world federation", "ap_baumann", 0.5, BWS), ("two years", "ph_baumann", 3.0, BW),
           ("police never", "ph_toothpaste", 6.0, BW), ("either somebody", "ph_baumann2", 4.0, BW)],
    "3a": [("+0", "mitchell_milan96", 0.0, SLB), ("bronze", "mitchell_milan96", 5.5, SL), ("1998", "mitchell_10ys", 5.0, BW),
           ("five beers", "mitchell_10ys", 30.0, {}), ("story go", "mitchell_10ys", 50.0, {})],
    "3b": [("+0", "mitchell_milan96", 2.0, BWS), ("america's own", "mitchell_10ys", 60.0, {}), ("world federation", "mitchell_milan96", 8.0, BWS),
           ("years later", "mitchell_10ys", 80.0, BW), ("let you figure", "mitchell_10ys", 95.0, BWS)],
    "4a": [("+0", "ph_merritt_osaka", 0.0, {}), ("2008", "wapo_merritt", 76.0, SL), ("full second", "wapo_merritt", 0.5, {}),
           ("next year", "letsrun_merritt_2009worlds", 5.0, {}), ("23 years", "letsrun_merritt_2009worlds", 30.0, {}),
           ("best quarter", "wapo_merritt", 130.0, SL)],
    "4b": [("+0", "wapo_merritt", 11.0, BW), ("dhea", "wapo_merritt", 54.0, BWS)],
    "4bb": [("+0", "ph_wapo_cu", 0.0, {}), ("when folks", "wapo_merritt", 32.6, SL), ("male enhancement", "wapo_merritt", 43.5, {})],
    "4c": [("+0", "wapo_merritt", 65.0, {}), ("fine print", "wapo_merritt", 141.0, SL)],
    "4d": [("+0", "tv4_merritt", 135.0, {}), ("ain't nobody", "tv4_merritt", 290.0, {}), ("olympic champ", "wapo_merritt", 98.0, {}),
           ("21 months", "tv4_merritt", 310.0, {})],
    "4e": [("+0", "wavy_merritt_cas", 20.0, {}), ("anybody banned", "ph_cas_door", 0.0, {}), ("even after", "tv4_merritt", 178.0, BWS),
           ("his side took", "ph_cas", 0.0, {}), ("october", "wavy_merritt_cas", 53.0, {}), ("opened da door", "wavy_merritt_cas", 112.0, {})],
    "4f": [("+0", "wapo_merritt", 108.0, {}), ("pulled up", "wapo_merritt", 125.0, BWS), ("fought a whole year", "tv4_merritt", 340.0, BW),
           ("next year", "letsrun_merritt_2013worlds", 2.0, {}), ("4374", "letsrun_merritt_2013worlds", 50.0, {})],
    "5a": [("+0", "ibil_lawson", 62.0, {}), ("jesse owens", "ph_lawson_2018b", 0.0, {}), ("won da 100", "ibil_lawson", 200.0, {})],
    "5aa": [("+0", "lawson_ark_fan", 0.0, SL), ("hand drag", "ibil_lawson", 418.0, SL), ("fourth place", "ibil_lawson", 300.0, BW),
            ("next year", "letsrun_lawson_worlds", 20.0, {})],
    "5b": [("+0", "ibil_lawson", 150.0, BW), ("a steroid", "ibil_lawson", 478.0, {}), ("beef bowl", "ph_gyudon", 0.0, {}), ("receipt", "ph_gyudon", 4.0, dict(punch=0.2))],
    "5c": [("+0", "ibil_lawson", 240.0, {})],
    "5d": [("+0", "ibil_lawson", 260.0, BW), ("his agent", "ph_gyudon", 2.0, BW)],
    "5e": [("+0", "ibil_lawson", 485.0, {}), ("every day", "ibil_lawson", 520.0, SL), ("then march", "ph_cas", 2.0, {}),
           ("19 months", "ibil_lawson", 330.0, BW), ("first thing", "ibil_lawson", 360.0, {})],
    "5f": [("+0", "letsrun_lawson_worlds", 60.0, {}), ("and i'm on", "ibil_lawson", 380.0, {}), ("same kinda", "ibil_lawson", 200.0, BWS),
           ("same steroid", "ph_gyudon", 5.0, BW), ("how much luck", "ibil_lawson", 418.0, BWS)],
    "6a": [("+0", "scripps_roberts", 9.5, {}), ("ran da relay", "scripps_roberts", 4.8, {}), ("march 2017", "si_roberts", 11.6, {}),
           ("masking agent", "scripps_roberts", 38.3, {})],
    "6b": [("+0", "si_roberts", 15.5, {}), ("sinus", "scripps_roberts", 42.9, SL), ("pour it", "si_roberts", 37.3, {}), ("kissin", "ph_gil_cu", 0.0, {})],
    "6c": [("+0", "si_roberts", 15.0, {}), ("days after", "scripps_roberts", 62.0, {}), ("44-22", "scripps_roberts", 66.5, SL)],
    "6d": [("+0", "gil_trials2016_fan", 40.0, {}), ("nah", "ph_gil_cu", 2.0, BW), ("test positive again", "si_roberts", 38.0, BW),
           ("protein powder", "scripps_roberts", 42.9, BW)],
    "6e": [("+0", "scripps_roberts", 57.3, BW), ("four different", "si_roberts", 7.8, BWS), ("he even argued", "gil_trials2016_fan", 20.0, BW),
           ("arbitrator said no", "ph_cas", 4.0, BW)],
    "6f": [("+0", "si_roberts", 38.0, SL), ("lookin back", "ph_gil_cu", 3.0, SL)],
    "6ff": [("+0", "letsrun_merritt_2013worlds", 30.0, {}), ("jarrion", "letsrun_lawson_worlds", 100.0, {}), ("but gil", "ph_gil_cu", 0.0, BWS)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    at = lambda ph, p: T(ph, p)
    CH = lambda p, num, nm, sub, claim, v="", dur=4.6: O(PART[p] + 0.02, dur, ("chapter", num, nm, sub, claim, v))
    ROWS = lambda t, dur, ttl, rws, side="right", foot="": O(t, dur, ("rows", ttl, rws, side, foot))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    VD = lambda t, dur, txt, sub="", c="coral": O(t, dur, ("verdict", txt, sub, c))
    # ---- open
    title(PART["1b"] + 0.1, 4.6, "five samples · five stories", "The Craziest Excuses For Failing A Drug Test")
    # ---- 1 Baumann
    CH("2a", 1, "Dieter Baumann", "nandrolone", "his toothpaste")
    O(at("late", "2a") + 0.1, 3.2, ("date", "Late 1999", "positive for nandrolone"))
    ROWS(at("+0", "2b"), 9.5, "Baumann · the ruling", [("GERMAN FEDERATION", "+CLEARED"), ("WORLD FEDERATION", "!2 YEARS"), ("SYDNEY 2000", "!MISSED"),
                                                       ("SUSPECT", "never found")], "right")
    # ---- 2 Mitchell
    CH("3a", 2, "Dennis Mitchell", "testosterone · T/E ratio", "beer and his wife")
    IN(at("bronze", "3a") + 0.1, 3.2, "Dennis Mitchell", "100m bronze · 4x100 gold", "Barcelona 1992")
    ROWS(at("five beers", "3a") - 0.1, 7.2, "the defense · 1998", [("BEERS", "about 5"), ("WITH HIS WIFE", "4 times"), ("OCCASION", "her birthday")],
         "right", "the story go")
    ROWS(at("america's own", "3b") - 0.1, 6.2, "Mitchell · the ruling", [("USA TRACK & FIELD", "+CLEARED"), ("WORLD FEDERATION", "!2 YEARS")], "right")
    title(at("years later", "3b") + 0.1, 5.0, "federal court · 2008", "Mitchell testified his old coach connected him with a drug supplier")
    # ---- 3 Merritt
    IN(at("+0.2", "4a"), 3.4, "LaShawn Merritt", "Portsmouth, Virginia", "")
    NUM(at("4375", "4a"), 3.4, "43.75", "Olympic 400m gold · 2008", "beat Jeremy Wariner by 0.99")
    CH("4b", 3, "LaShawn Merritt", "DHEA · pregnenolone", "a male enhancement pill", "21 MONTHS")
    O(at("+0.1", "4bb"), 3.2, ("date", "April 22, 2010", "the statement"))
    O(at("+0.2", "4c"), 5.4, ("quote", "A foolish, immature and egotistical mistake.", "LaShawn Merritt · April 22, 2010"))
    VD(at("21 months", "4d"), 3.6, "21 MONTHS", "instead of 2 years")
    ROWS(at("+0.1", "4e"), 6.4, "the IOC rule", [("BANNED 6+ MONTHS", "!MISS NEXT GAMES"), ("MERRITT", "!LOCKED OUT")], "right")
    VD(at("october", "4e"), 3.6, "RULE THROWN OUT", "Court of Arbitration for Sport · October 6, 2011", "mint")
    NUM(at("4374", "4f"), 3.6, "43.74", "world champion again · 2013", "his fastest ever")
    # ---- 4 Lawson
    IN(at("+0.2", "5a"), 3.4, "Jarrion Lawson", "University of Arkansas", "")
    ROWS(at("won da 100", "5a") - 0.1, 6.6, "NCAA championships · 2016", [("100M", "1st"), ("200M", "1st"), ("LONG JUMP", "1st")], "right",
         "first since Jesse Owens, 1936")
    NUM(at("next year", "5aa") + 0.3, 4.0, "8.44", "world silver · 2017", "on his last jump")
    CH("5b", 4, "Jarrion Lawson", "trenbolone", "a beef bowl", "", 4.4)
    O(at("now look", "5c") + 0.1, 15.2, ("peaks", "Lawson sample · trenbolone", "0.65 ng/mL · Jarrion", 0.65, "~37 · a typical positive", 37.0,
                                          "more than 50 times less"))
    VD(at("four years", "5d"), 3.4, "4 YEARS", "World Athletics panel · May 2019")
    VD(at("no fault", "5e") - 0.1, 2.6, "NO FAULT", "Court of Arbitration for Sport · March 2020", "mint")
    NUM(at("19 months", "5e"), 3.4, "19", "months of his prime", "gone over a beef bowl")
    # ---- 5 Gil Roberts
    CH("6a", 5, "Gil Roberts", "probenecid", "kissing his girlfriend")
    O(at("i'm quotin", "6b"), 4.4, ("quote", "Frequently and passionately.", "Gil Roberts' defense · 2017"))
    ROWS(at("+0.2", "6c"), 8.6, "USADA v. Roberts · 2017", [("SUBSTANCE", "probenecid"), ("CLAIMED", "kissing"), ("ARBITRATOR", "+NO FAULT"),
                                                          ("WADA APPEAL", "+DISMISSED")], "right")
    NUM(at("44-22", "6c"), 3.4, "44.22", "personal best", "USA Championships · June 2017")
    VD(at("16 months", "6d"), 3.2, "16 MONTHS", "2022 · blamed protein powder")
    ROWS(at("four different", "6e") - 0.2, 5.0, "Roberts · September 20, 2023", [("OSTARINE", "!FOUND"), ("RAD-140", "!FOUND"), ("LGD-4033", "!FOUND"), ("SR9009", "!FOUND")], "right")
    VD(at("eight years", "6e"), 3.6, "8 YEARS", "second strike · award June 18, 2024")
    for p in ("3b", "6d"): SFX(PART[p] - 0.1, "heartbeat", 0.24)
