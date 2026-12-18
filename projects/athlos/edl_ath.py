"""EDL for "Is Athlos Exploiting Women's Track?" (Dec 2026). Identity "THE PITCH DECK" (ath_kinds.py): Ohanian's claims as cobalt
investor-deck slides, the audit in vermilion on top. Facts: notes/research.md. Host's stance (grift, bought views) stays opinion.
No NBC/Olympic/DL/Worlds/NCAA/RunnerSpace/Flo footage. Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite
in the silence just before the part."""
from broll_ath import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
TAGS.update({"ohanian_letsrun": "LetsRun.com · 2024", "sprintculture23": "Sprint Culture", "mondo_sc39": "Sprint Culture · Mondo Duplantis",
             "finalleg_cancel": "The Final Leg", "cbc_cancel": "CBC Sports · podcast"})
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Athlose", "Athlos"), ("Athos", "Athlos"), ("Atlas", "Athlos"), ("Shaqari", "Sha'Carri"), ("Shakeri", "Sha'Carri"),
           ("Grant's time", "Grand Slam Track"), ("Grant Slim", "Grand Slam"), ("Lowe's", "Athlos"), ("a lead", "a league"),
           ("Leighton", "late"), ("Meat", "meet"), ("Woodhall", "Woodhall")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Ohanian, Athlos NYC 2025: "I want to see Team Nike versus Team Adidas ... that's what we hope to bring to life next year for our league."
PRE_SB = ("ohanian_scripps", 85.25, 94.95, TAGS["ohanian_scripps"], dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 1d "wit his own words" -> LetsRun 2024: never about charity, it's capitalism
    L("^", "2a", "ohanian_letsrun", 251.3, 258.5, **NM("Alexis Ohanian", "Founder · Athlos", "LetsRun, 2024")),
    # 2c "he pay fast" -> Kipyegon: that 60,000 was just amazing
    L("^", "2d", "kipyegon_60k", 68.0, 72.0, **NM("Faith Kipyegon", "Athlos NYC winner · 2024", "")),
    # 2e "highly profitable league" -> Ohanian: worth a billion dollars one day, most obvious investment
    L("^", "2f", "ohanian_billion", 128.5, 136.6),
    # 3b "ain't even think 'bout it 'til she hit him up" -> CBS: Tara reminded me field exists
    L("^", "3c1", "ohanian_cbs_tara", 58.6, 73.6),
    # 3e "the women just easier to sell" -> Sprint Culture
    L("^", "3f", "sprintculture23", 283.7, 292.0),
    # 3f -> Mondo on the double standard (podcast)
    L("^", "4a", "mondo_sc39", 594.8, 619.9, raw=1, **NM("Mondo Duplantis", "Pole vault world record holder", "Sprint Culture")),
    # 4a "different cities" -> the league promo
    L("^", "4b", "athlos_league_promo", 11.9, 23.0, raw=1),
    # 4c -> CITIUS: expanding to two meets... equity
    L("^", "4d", "citius_expands", 5.0, 25.5),
    # 4d "it was just gone" -> Coach Rob: they told us a league was coming
    L("^", "5a", "coachrob_cancel", 208.6, 234.9, **NM("Coach Rob", "Track and field YouTuber", "")),
    # 5a "five weeks out" -> CBC: Friday afternoon news dump
    L("^", "5b", "cbc_cancel", 1135.9, 1149.98),
    # 5b -> The Final Leg: skeptical the date is the real issue
    L("^", "5c", "finalleg_cancel", 393.0, 402.6, raw=1, **NM("Anderson Emerole", "The Final Leg", "")),
    # 5e (predatory) -> CBC: you knew that weeks ago... it all leads to money
    L("^", "6a", "cbc_cancel", 1382.2, 1391.0),
    # 6c -> Sha'Carri: wish it was the beginning of my season
    L("^", "6d", "ldn_trp_100", 377.5, 391.96, **NM("Sha'Carri Richardson", "Athlos London 100m winner · 10.80", "")),
    # 6d -> Ohanian, London: millions tuned in, sellout crowd
    L("^", "7a", "ohanian_ldn", 13.3, 28.1),
    # 8c (the plan) -> Ohanian: in 10 years... the most obvious thing you ever could have built
    L("^", "8d", "ohanian_scripps", 217.3, 223.9),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="ink": O(t, dur, ("number", v, lab, sub, tone))
    CL = lambda t, dur, *x: O(t, dur, ("claim",) + x)
    TK = lambda t, dur, *x: O(t, dur, ("ticker",) + x)
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    P = PART
    # ---- open
    IN(P["1a"] + 0.3, 3.4, "Alexis Ohanian", "Founder · Athlos", "Reddit co-founder")
    CL(P["1a"] + 7.0, 5.0, "ATHLOS  /  MAY 2025", "The Athlos League. Coming 2026. Teams, owners, a season.", "Athlos announcement", "Never happened.", "2026: one meet", "strike")
    date(P["1b1"] + 1.6, 4.4, "August 28, 2026", "Athlos New York canceled · 5 weeks out")
    title(P["1c"] + 3.5, 5.0, "No men · one field event", "Is Athlos exploiting women's track?")
    # ---- Part 1: the pitch
    chapter(P["2a"] - 0.05, 1, "The pitch")
    N(P["2a"] + 10.5, 4.2, "$250M", "Angel City's value when he sold control", "Fast Company · 2024", "ink")
    N(P["2b"] + 6.0, 4.0, "0", "field events · 0 men", "Athlos NYC · September 2024", "red")
    N(P["2b"] + 9.4, 2.6, "$60,000", "to the winner", "Athlos NYC · 2024", "ink")
    CL(P["2e"] + 0.3, 7.8, "ATHLOS  /  OWNERSHIP", "Ohanian and Seven Seven Six own 100% of Athlos.", "Front Office Sports · October 2025",
       "Athlete owners' share: undisclosed", "Gabby Thomas · Sha'Carri Richardson · Tara Davis-Woodhall", "circle")
    Q(P["2e"] + 8.3, 4.0, "The goal here obviously is to build a highly profitable league.", "Alexis Ohanian · Front Office Sports, Oct 2025", "highly profitable")
    # ---- Part 2: the double standard
    chapter(P["3a"] - 0.05, 2, "The double standard")
    Q(P["3a"] + 6.4, 5.4, "Michael, you're ruining the sport... it's track and field for a reason.", "Tara Davis-Woodhall · January 2025", "track and field")
    N(P["3d"] + 0.3, 3.6, "1", "field event · the long jump", "Athlos 2025 and 2026", "red")
    N(P["3d"] + 5.0, 3.6, "0", "men's races in 3 years", "Athlos 2024 · 2025 · 2026", "red")
    CL(P["3f"] + 0.1, 7.4, "THE DOUBLE STANDARD", "Grand Slam Track leaves out events: ruining the sport.", "the reaction, 2025", "Athlos does it: the future.", "", "strike")
    # ---- Part 3: the league
    chapter(P["4a"] - 0.05, 3, "The league")
    CL(P["4a"] + 0.3, 10.6, "ATHLOS  /  THE LEAGUE", "Teams. Owners. A full season. Different cities. Equity for the athletes.", "Athlos, May 2025",
       "2026: two meets announced.", "No teams · no season · no owners", "strike")
    N(P["4c"] + 7.6, 4.6, "$2.1M", "prize money promised for 2026", "Athlos · May 2026", "ink")
    # ---- Part 4: canceled
    chapter(P["5a"] - 0.05, 4, "Canceled")
    date(P["5a"] + 0.2, 4.4, "Friday, August 28, 2026", "Athlos New York (October 2) canceled")
    Q(P["5b"] + 2.4, 6.6, "Based on feedback from y'all, we now understand it's the hardest possible place to be asking you all to show up at your best.",
      "Alexis Ohanian · Instagram, August 28, 2026", "hardest possible place")
    Q(P["5c"] + 4.6, 4.6, "For many of them, the issue was never the money.", "Laurent Meuwly · coach · Instagram, September 2026", "never the money")
    N(P["5e"] + 0.4, 4.4, "$75,000", "deposit on a stadium they never used", "Front Office Sports · September 2026", "red")
    Q(P["5e"] + 6.0, 4.6, "Almost feels predatory tbh.", "Alexis Ohanian to Michael Johnson · October 2024", "predatory")
    # ---- Part 5: overseas
    chapter(P["6a"] - 0.05, 5, "Sold out")
    CL(P["6a"] + 0.2, 4.6, "ATHLOS LONDON  /  SEPT 2026", "Sold out.", "Athlos", "1 stand open", "", "circle")
    N(P["6b"] + 0.3, 3.4, "10,500", "seats in the stadium", "StoneX Stadium, London", "ink")
    N(P["6b"] + 4.4, 3.8, "<3,000", "seats actually opened", "EssentiallySports · Sept 2026", "red")
    N(P["6d"] + 4.6, 3.6, "6.63m", "won the long jump", "Athlos London · 2026", "ink")
    # ---- Part 6: the numbers
    chapter(P["7a"] - 0.05, 6, "The numbers")
    TK(P["7a"] + 3.2, 5.6, 0.0, 3.0, "million viewers, claimed", "Ohanian · 2024 · \"more than Caitlin Clark's WNBA debut\"", "{:.1f}M", "claim")
    TK(P["7a"] + 9.0, 3.0, 3.0, 3.25, "million · same meet, later", "Ohanian to The Guardian · 2026", "{:.2f}M", "claim")
    TK(P["7b"] + 0.3, 3.4, 0.0, 4.5, "million, claimed · 2025", "Athlos", "{:.1f}M", "claim")
    N(P["7b"] + 4.0, 3.6, "~400K", "watched on US TV", "JohnWallStreet · November 2025", "red")
    TK(P["7b"] + 8.0, 4.4, 0.0, 7.3, "million viewers, claimed · London", "no per-platform breakdown", "{:.1f}M", "claim")
    N(P["7c"] + 4.0, 3.6, "10,700", "subscribers · Athlos YouTube", "", "ink")
    N(P["7c"] + 9.4, 3.0, "296,000", "views on one race clip", "", "ink")
    N(P["7c"] + 12.6, 3.0, "1,274", "likes", "under 0.5%", "red")
    N(P["7d"] + 0.4, 4.0, "2 sec", "in your feed = 1 'view' on X", "LetsRun · September 2026", "red")
    # ---- Part 7: the verdict
    chapter(P["8a"] - 0.05, 7, "The verdict")
    Q(P["8c"] + 1.6, 4.8, "By 2036 I want us to have at least half a dozen races.", "Alexis Ohanian · The Guardian, September 2026", "half a dozen")
    title(P["8d"] + 9.0, 5.0, "", "Women's track deserves more than a stock pitch.")
