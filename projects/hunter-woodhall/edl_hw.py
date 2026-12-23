"""EDL for the Hunter Woodhall video (Dec 2026). Identity THE SPEC SHEET (hw_kinds.py): carbon scrims, bone type, lime for
measured facts, coral for contradictions; signature kinds `tape` (millimetre measuring tape) and `claims` (what he said / what happened).
Angle (user): the dark side of Hunter Woodhall - Olympic talk vs results, missing the big meets, the online fights, the rules,
drama as business. Opinion drawn from the facts on screen; never says he cheated. Places stay on screen only.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_hw import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Woodall", "Woodhall"), ("decued", "DQ'd"), ("dequeue", "DQ"), ("dequed", "DQ'd"), ("phone block", "foam block"),
           ("Taro", "Tara"), ("autumn one out", "odd one out")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: his CBS Mornings letter to his 8-year-old self
PRE_SB = ("cbs", 24.42, 44.75, "CBS Mornings",
          dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 2c "...left college early." -> 2015: prove the doubters wrong
    L("^", "2d", "ksl2015", 137.84, 150.40, **NM("Hunter Woodhall", "age 16", "KSL Sports, 2015")),
    # 3b "...ever broke forty-three." -> Team USA: chasing 42 / faster than the Olympics
    L("^", "3c", "teamusa42", 6.46, 10.45, vsrc="teamusa42", vss=15.0, **NM("Hunter Woodhall", "2026", "Team USA")),
    L("^", "3c", "teamusa42", 25.84, 36.10, vsrc="teamusa42", vss=37.5),
    # 3d "...behind da winner." -> his take after finishing last
    L("^", "3d2", "drake25", 31.14, 42.95, **NM("Hunter Woodhall", "after finishing 8th of 8, Drake Relays 2025", "youthrunnermag")),
    # 4c "...dis what he said after." -> the leg / then the relay: blames the coaches
    L("^", "4d", "responding", 8.97, 23.10, **NM("Hunter Woodhall", "after the 2023 para worlds", "TikTok")),
    L("^", "4d", "heartbreak23", 197.39, 214.20, **NM("Hunter Woodhall", "same trip, after the relay DQ", "Tara and Hunter")),
    L("^", "4d", "heartbreak23", 237.43, 239.20),
    # 6b "...in dey own vlog." -> the foam block, in his words
    L("^", "6c", "bothdq_vlog", 298.89, 306.95, **NM("Hunter Woodhall", "2026 U.S. championships", "Tara and Hunter")),
    L("^", "6c", "bothdq_vlog", 341.03, 346.75),
    L("^", "6c", "bothdq_vlog", 472.59, 475.10),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", delta="", tone="sodium": O(t, dur, ("number", v, lab, sub, delta, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    D = lambda t, dur, text, sub="": O(t, dur, ("date", text, sub))
    TP = lambda t, dur, v, lab="", sub="", tone="lime", unit="": O(t, dur, ("tape", v, lab, sub, tone, unit))
    CM = lambda t, dur, rows, upto=None, foot="": O(t, dur, ("claims", rows, "What he said  /  what happened", upto, foot))
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    VS = lambda t, dur, *x: O(t, dur, ("versus",) + x)
    P = PART
    CLAIMS = [("Let me run in the relay at the Olympics, please.", "Never entered the Trials. Last at Drake, 48.13", "coral"),
              ("World record. (USATF post, pending)", "45.70. Official list still says 46.45", "coral"),
              ("Our first step to winning our second Olympics.", "He has never run in the Olympics", "coral")]
    # ---- hook
    IN(P["1a"] + 0.8, 4.4, "Hunter Woodhall", "Paralympic 400m champion", "T62")
    TL(P["1a"] + 6.0, 6.5, "The résumé", [("3", "Paralympic teams"), ("1", "gold, Paris 2024"), ("918K", "YouTube subscribers")], "", "sodium")
    title(P["1d"] + 2.6, 4.4, "", "The dark side of Hunter Woodhall.")
    # ---- 1 the story
    chapter(P["2a"] - 0.05, 1, "The story")
    D(P["2a"] + 0.5, 4.5, "Syracuse, Utah", "both legs amputated at 11 months")
    N(P["2b"] + 3.5, 5.0, "47.32", "400m, high school senior", "running against able-bodied kids")
    IN(P["2c"] + 0.5, 4.4, "University of Arkansas", "first double amputee on a D1 track scholarship", "2017")
    D(P["2c"] + 7.5, 4.0, "February 2021", "turns pro, skips his senior seasons")
    # ---- 2 the olympian talk
    chapter(P["3a"] - 0.05, 2, "Olympic talk")
    Q(P["3a"] + 6.0, 6.5, "Let me run in the relay at the Olympics, please.", "Hunter Woodhall, after a 44.88 relay split", "Olympics")
    VS(P["3b"] + 4.0, 6.0, "His goal", "42.xx", "World record", "43.03", "nobody has ever run under 43")
    D(P["3c"] + 4.0, 4.0, "April 26, 2025", "Drake Relays  /  open 400m vs the pros")
    N(P["3d"] + 0.3, 5.5, "48.13", "8th of 8", "2.84 s behind the winner (45.29)", "", "steel")
    D(P["3d2"] + 0.5, 4.5, "April 25, 2025", "Nike signs Hunter and Tara  /  next day: last place")
    CM(P["3e"] + 1.0, 6.5, CLAIMS, upto=1)
    TL(P["3f"] + 3.0, 6.5, "Project Unbreakable", [("DELOITTE", "digital twin"), ("McLAREN", "race car team"), ("DISNEY", "the build")],
       "target: 43.03, the able-bodied world record", "sodium")
    # ---- 3 missing when it counts
    chapter(P["4a"] - 0.05, 3, "Missing when it counts")
    D(P["4a"] + 0.5, 4.5, "July 2023", "World Para Championships  /  Paris")
    TP(P["4b"] + 2.5, 6.5, "1", "Too tall for his own sport", "over the prosthetic height limit", "coral", "cm")
    N(P["4c"] + 0.5, 5.0, "7th", "100m T64", "withdrew from the 400  /  first Worlds with no medal", "", "steel")
    Q(P["4d"] + 2.5, 7.5, "Takes full responsibility.", "US Paralympics Track & Field, December 2023", "full responsibility")
    N(P["4e"] + 4.0, 5.0, "45.70", "Manhattan, Kansas  /  July 2025", "called a world record", "", "sodium")
    D(P["4f"] + 0.5, 4.5, "September 2025", "in the stands for Tara's world title")
    D(P["4f"] + 6.5, 4.5, "2 days out", "withdraws from the 2025 World Para Championships")
    D(P["4g"] + 0.3, 3.8, "Weeks later", "the race-car track vlog")
    CM(P["4i"] + 0.5, 7.5, CLAIMS, upto=2)
    IN(P["4j"] + 0.5, 4.2, "Johannes Floors", "T62 400m world champion", "2023  /  2024  /  2025")
    # ---- 4 the arguments
    chapter(P["5a"] - 0.05, 4, "Online")
    D(P["5b"] + 0.5, 4.5, "February 2025", "para nationals merged into the USATF championships")
    Q(P["5c"] + 1.2, 4.0, "I do not do drama on the internet.", "Hunter Woodhall", "drama")
    Q(P["5c"] + 5.4, 4.0, "People make me sick.", "Hunter Woodhall, same post", "sick")
    Q(P["5d"] + 1.0, 5.5, "Running is a privilege, not a right.", "Hunter Woodhall, Threads, May 2025", "privilege")
    Q(P["5e"] + 0.3, 5.0, "Noah only made $87,500 for winning Olympic gold.", "Hunter Woodhall, November 2024", "$87,500")
    Q(P["5f"] + 1.0, 4.5, "To keep an audience you need personalities.", "Hunter Woodhall, March 2024", "personalities")
    Q(P["5f"] + 5.8, 2.8, "Agree.", "Michael Johnson", "Agree")
    # ---- 5 the rules
    chapter(P["6a"] - 0.05, 5, "The rules")
    TP(P["6a"] + 1.5, 4.5, "1", "2023", "too tall", "coral", "cm")
    D(P["6a"] + 6.5, 5.0, "July 24, 2026", "foam block under his start  /  told 30 minutes before the final")
    N(P["6c"] + 6.0, 5.0, "DQ", "46.43, first across the line", "WPA rule 7.3(c)", "", "steel")
    # ---- 6 the business
    chapter(P["7a"] - 0.05, 6, "The business")
    TL(P["7a"] + 6.5, 6.0, "Tara and Hunter, Inc.", [("918K", "subscribers"), ("NIKE", "since April 2025"), ("+", "Össur, Huel, IAMS, Chrome")], "", "sodium")
    VS(P["7b"] + 1.0, 7.0, "2024 vlogs", "130-574K", "2025-26 vlogs", "25-90K", "views per video")
    N(P["7c"] + 3.0, 5.0, "296K", "views", "\"We Both Got Disqualified\"  /  their biggest vlog in 2 years")
    Q(P["7e"] + 3.0, 6.0, "Guess a long jumper and a Paralympian wasn't a compelling enough story.", "Hunter Woodhall, Threads", "compelling")
    CM(P["7e"] + 10.0, 7.0, CLAIMS)
    # ---- close
    chapter(P["8a"] - 0.05, 7, "The verdict")
    N(P["8a"] + 2.5, 5.0, "46.36", "Paralympic 400m T62 gold", "Paris 2024  /  beat Johannes Floors", "", "sodium")
    title(P["8d"] + 1.0, 4.8, "", "Where you at with it?")
