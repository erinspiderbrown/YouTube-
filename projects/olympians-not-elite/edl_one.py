"""EDL for "Most Olympians aren't elite" (Dec 2026). Identity "THE HEAT SHEET" (one_kinds.py): the official record on cream
paper in cobalt, the audit in red pencil. Facts: notes/research.md (Paris 2024, World Athletics qualification doc, Wikipedia
event pages citing official results, Olympedia). The host's stance (shouldn't be paid just for showing up) stays opinion.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_one import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("wall runners", "world runners"), ("5 ,000", "5,000"), ("metre", "meter")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: "Did you get an Olympic tattoo? I did. Right here. I do. I have it on my side right here."
PRE_SB = ("tattoo_usat", 0.0, 5.26, TAGS["tattoo_usat"], dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 1b "rings tattooed on me" -> "I have the Olympic rings and then I have Olympian written in Japanese on my back."
    L("^", "1c", "tattoo_usat", 23.4, 27.7),
    # 2a "Olympics still a amateur meet" -> WUSA9: traditionally no prize money, began as an amateur competition
    L("^", "2b", "wusa", 11.10, 17.64),
    # 2c athlete fund -> WFAA: first Olympic sport with prize money, $50,000
    L("^", "2d", "wfaa", 0.0, 10.82, vsrc="money_count", vss=0.0),
    # 2d "dat's what most of 'em is" -> Insider: an Olympian on DoorDash and Panera
    L("^", "3a", "bi", 18.59, 24.11, **NM("Olympic athletes on money", "Insider", "Insider")),
    # 3c rankings -> the 5k guys: one good race on the ranking would get me to the Olympics
    L("^", "3d", "fivek", 20.61, 33.25, **NM("the 5k guys", "Swiss distance runner", "Road to Paris vlog")),
    # 4c 14.31 -> Firisua: so exciting to run with the world runners
    L("^", "5a", "firisua_abc", 118.6, 123.1, **NM("Sharon Firisua", "Solomon Islands · marathon runner", "ABC International Development")),
    # 5a "walk 'round as a Olympian" -> Azzopardi: remembered for being an Olympian
    L("^", "5b", "azz_pod", 2105.05, 2115.91, **NM("Josh Azzopardi", "Australia · 100m · relay", "No Niche Needed podcast")),
    # 5b Worlds 10.41 -> Azzopardi: "I got absolutely smashed and ran 10-4 or something."
    L("^", "5c", "azz_pod", 1264.37, 1274.15),
    # 6e "rings tattooed" -> USA TODAY: on the flight with Tara Davis-Woodhall, "I'm getting a tattoo tonight"
    L("^", "7a", "tattoo_usat", 55.8, 62.0),
    # 10b "amateurs" -> Allie Ostrander: pro pay is based on performance
    L("^", "10c", "ostrander", 40.92, 47.98, subs=0, **NM("Allie Ostrander", "pro runner · USA", "her own channel")),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="ink": O(t, dur, ("number", v, lab, sub, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    HEAT = lambda t, dur, *x: O(t, dur, ("heat",) + x)
    GAP = lambda t, dur, *x: O(t, dur, ("gap",) + x)
    SPLIT = lambda t, dur, *x: O(t, dur, ("split",) + x)
    TK = lambda t, dur, *x: O(t, dur, ("ticker",) + x)
    CL = lambda t, dur, *x: O(t, dur, ("claim",) + x)
    P = PART
    # ---- open: the host's PRs
    SPLIT(P["1a"] + 0.2, 6.4, "100m", "10.24", "200m · 400m", "20.5 · 45.85", "the host's personal bests · never an Olympian")
    title(P["1c"] + 9.0, 4.6, "Paris 2024 · track and field", "Most Olympians aren't elite.")
    # ---- chapter 1: still amateur
    chapter(P["2a"] - 0.05, 1, "Still amateur")
    N(P["2ab"] + 0.3, 3.4, "$0", "from the IOC to compete", "no appearance fee · no prize money", "red")
    Q(P["2b"] + 3.4, 5.6, "I still believe that athletes shouldn't be paid at the Olympic Games.", "Kirsty Coventry · IOC president · SportNation, May 2026", "shouldn't be paid")
    N(P["2c"] + 1.4, 3.6, "$10,000", "IOC Athlete Fund · flat · apply after you compete", "via national Olympic committees · announced June 2026", "ink")
    Q(P["2c2"] + 2.5, 4.2, "It's not prize money.", "Pau Gasol · IOC member", "not prize money")
    N(P["2d"] + 0.6, 3.4, "$50,000", "per gold · World Athletics, not the IOC", "Paris 2024 · 48 events", "ink")
    # ---- chapter 2: how many are elite
    chapter(P["3a"] - 0.05, 2, "How many are elite?")
    N(P["3a"] + 6.0, 3.6, "336", "final spots · individual events", "about 1,810 athletes · Paris 2024", "ink")
    N(P["3b"] + 0.2, 3.0, "< 1 in 5", "made a final", "", "red")
    N(P["3b"] + 3.4, 3.6, "144", "medals · 1 in 12-13 athletes", "Paris 2024 · track and field", "red")
    TK(P["3c"] + 0.6, 3.8, 0.0, 43.0, "% never hit the standard", "766 of 1,775 individual spots", "{:.0f}%", "claim")
    title(P["3d"] + 2.0, 4.0, "", "Olympian for life.")
    # ---- chapter 3: the hundred
    chapter(P["4a"] - 0.05, 3, "The hundred")
    HEAT(P["4a"] + 3.0, 8.0, "MEN'S 100M  /  PRELIMINARY ROUND  /  3 AUG 2024", "every finisher slower than 10.24",
         [(1, "fastest", "10.26", ""), (2, "Belize", "11.17", ""), (3, "Marshall Islands", "11.29", ""), (4, "Tuvalu", "11.30", ""),
          (5, "Yemen", "11.54", ""), (6, "Montenegro", "11.85", ""), (7, "Libya", "11.89", ""), (8, "Tonga", "12.11", "")],
         (0, 7), "Slower than the host.", ("", "country", "time"))
    N(P["4b"] + 0.3, 3.2, "12", "men slower than 11.00", "men's 100m · Paris 2024", "red")
    GAP(P["4c"] + 1.0, 6.0, "When Julien Alfred crossed the line", [("Julien Alfred · gold", 10.72), ("Sharon Firisua", 14.31)], 100,
        "women's 100m · Paris 2024 · average-speed estimate")
    # ---- chapter 4: Australia
    chapter(P["5a"] - 0.05, 4, "Australia")
    IN(P["5a"] + 2.4, 3.6, "Josh Azzopardi", "Australia", "Olympian · Paris 2024")
    HEAT(P["5a"] + 7.0, 6.4, "PARIS 2024  /  AZZOPARDI", "100m heat + 4x100", [(1, "100m heat", "10.20", "4th · out"), (2, "4x100 heat", "38.12", "6th · out")],
         (0, 1), "Home in the heats.", ("", "race", "time"))
    N(P["5b"] + 1.0, 3.6, "10.41", "Azzopardi · World Champs 100m heat", "6th in heat · 47th overall · Tokyo 2025", "red")
    SPLIT(P["5b"] + 9.6, 4.6, "Azzopardi · Worlds", "10.41", "the host · PR", "10.24", "slower than a guy who never made a team")
    IN(P["5c"] + 0.4, 3.6, "Connor Bond", "Australia", "World Champs relay · not an Olympian")
    N(P["5c"] + 5.2, 3.4, "10.57", "lead-off split · 4x100 final", "Tokyo 2025 · Australia did not finish", "red")
    N(P["5c"] + 10.2, 3.0, "4th · 10.33", "Australian Championships 100m", "2026", "ink")
    N(P["5d"] + 0.6, 3.6, "Gold", "4x100 · Commonwealth Games 2026", "Australia", "ink")
    # ---- chapter 5: the 46-second Olympians
    chapter(P["6a"] - 0.05, 5, "Forty-six seconds")
    IN(P["6a"] + 2.0, 3.6, "Jereem Richards", "Trinidad and Tobago", "4th · Olympic 400m final")
    IN(P["6b"] + 0.3, 3.6, "Jaden Marchan", "Trinidad and Tobago", "switched from USA · 11 June 2024")
    N(P["6b"] + 10.0, 3.0, "46.30", "Marchan · best", "", "red")
    N(P["6c"] + 0.3, 3.0, "46.39", "Shakeem McKay · best", "", "red")
    HEAT(P["6c"] + 4.0, 5.0, "PARIS 2024  /  MEN'S 4X400  /  HEAT", "Trinidad and Tobago", [(8, "Trinidad and Tobago", "3:06.73", "last")], (0,), "Last.", ("pl", "team", "time"))
    SPLIT(P["6d"] + 2.0, 6.0, "Texas 6A state champ · 2025", "46.05", "the host · PR", "45.85", "both faster than 2 Olympians on that relay")
    # ---- chapter 6: Jamaica
    chapter(P["7a"] - 0.05, 6, "Even Jamaica")
    HEAT(P["7a"] + 6.0, 9.0, "JAMAICA TRIALS 2025  /  MEN'S 200M FINAL", "all three made the World Champs team",
         [(1, "Bryan Levell", "20.10", ""), (2, "Christopher Taylor", "20.28", ""), (3, "Adrian Kerr", "20.49", "")],
         (2,), "My time.", ("pl", "athlete", "time"))
    SPLIT(P["7b"] + 0.4, 4.6, "Kerr · Jamaican trials", "20.49", "the host · PR", "20.5", "")
    N(P["7d"] + 1.0, 3.8, "20 / 45", "slower than 20.50 · round 1", "men's 200m · Paris 2024", "red")
    # ---- chapter 7: distance and field
    chapter(P["8a"] - 0.05, 7, "Distance and field")
    SPLIT(P["8a"] + 4.0, 6.0, "Sifan Hassan · gold", "2:22:55", "last finisher", "3:52:59", "women's marathon · Paris 2024 · 1.5 hours apart")
    N(P["8b"] + 1.0, 3.4, "1:54.83", "an Olympian · men's 800m heat", "Paris 2024", "red")
    IN(P["8bb"] + 0.3, 3.4, "Cooper Lutkenhaus", "high schooler · age 16", "NOT an Olympian")
    SPLIT(P["8bb"] + 4.0, 6.0, "Olympian · 800m heat", "1:54.83", "Cooper Lutkenhaus · high schooler, 16", "1:42.27", "12 seconds faster · as a high school kid")
    SPLIT(P["8c"] + 1.0, 6.0, "Olympian · women's 5000m", "16:19.38", "Jane Hedengren · high school", "14:57.93", "over a minute")
    N(P["8d"] + 1.0, 3.6, "8:47.04", "US boys high school record · steeple", "2 Olympians ran slower in Paris · one from Australia", "red")
    title(P["9a0"] + 3.0, 4.2, "Olympic entry standards", "Most never hit the mark.")
    N(P["9a1"] + 5.4, 4.6, "1 of 33", "past the 8.27m standard in qualifying", "men's long jump · Paris 2024", "red")
    HEAT(P["9a2"] + 0.4, 8.8, "PARIS 2024  /  QUALIFYING  /  WHO BEAT THE STANDARD", "the mark you are supposed to hit to get in",
         [(1, "Men's long jump · 8.27m", "1", "of 33"), (2, "Men's triple jump · 17.22m", "2", ""), (3, "Women's triple jump · 14.55m", "1", ""),
          (4, "Women's long jump · 6.86m", "3", "")], (0, 2), "Hardly anybody.", ("", "event · standard", "beat it"))
    N(P["9a3"] + 1.6, 4.2, "8.20m", "US Olympic Trials winner · men's long jump", "standard 8.27m · no American in the Olympic final", "red")
    SPLIT(P["9a"] + 2.0, 6.0, "Olympic qualifying · bottom", "15.63m", "girls high school record", "17.41m", "women's shot put · same 4 kg")
    SPLIT(P["9b"] + 0.6, 5.0, "lowest Olympic clearance", "4.20m", "Hana Moll · high school", "4.65m", "women's pole vault")
    title(P["9d"] + 1.0, 4.6, "Paid on the circuit", "Can't even hit the standard.")
    # ---- verdict
    chapter(P["10a"] - 0.05, 8, "Pay who?")
    N(P["10a"] + 3.6, 3.2, "12.11", "pay this?", "", "red")
    N(P["10a"] + 6.4, 3.0, "46.3", "or this?", "", "red")
    CL(P["10c"] + 0.4, 8.0, "THE BUSINESS", "They already show up for free.", "the host's take", "Amateur meet.", "no appearance fee · no prize money", "circle")
    title(P["10c2"] + 1.0, 5.0, "", "Why pay for what you already get free?")
    title(P["10d"] + 7.0, 5.0, "", "Rings on your arm don't make you elite.")
