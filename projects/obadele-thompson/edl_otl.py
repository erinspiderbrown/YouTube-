"""EDL for the Obadele Thompson video (Dec 2026). Identity TAILWIND & PLAQUE (otl_kinds.py).
Host's angle (user, 21 Dec 2026): he's a LEGEND, not forgotten. The 9.69 twelve years before Bolt, and Barbados' first and only
Olympic medal as a nation (bronze, Sydney 2000). Countries and places are on screen only (the clone script never says them).
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_otl import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B
from otl_look import GOLD, BRONZE

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Obedel", "Obadele"), ("Obedeli", "Obadele"), ("Bejans", "Bajans"), ("Burrow.", "Burrell."), ("Lee Roy", "Leroy"),
           ("Morris Green", "Maurice Greene"), ("hearts and college", "Harrison College"), ("Ditchee.", "the 90s."), ("far athletes", "our athletes"),
           ("1300s", "1/100th"), ("Barney Well,", "Well,")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: the 1996 news piece over the actual race: "...to run 100 meters in 9.69 seconds."
PRE_SB = ("o969", 0.0, 11.35, "CBS local news · 1996", dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 1b legend at home -> "the Rolls-Royce of track and field in this country"
    L("^", "1c", "odoc", 457.4, 461.15, raw=1),
    # 2a beat grown men at seventeen -> the CARIFTA race call, the Bajans go wild
    L("^", "2b", "odoc", 1136.3, 1158.6, raw=1),
    # 2b scholarship, All-American -> beat Carl Lewis at the 1995 Drake Relays
    L("^", "2c", "ohof", 33.7, 44.95, raw=1, vsrc="ohof", vss=9.0),
    # into the race: "by 50 meters he's usually in control of the race and out in front"
    L("^", "3a", "odoc", 713.95, 722.6, raw=1),
    # 4d four NCAA titles -> "so what are you going to do?" pro track wasn't a thing at home
    L("^", "5a", "osmax", 584.8, 609.75, raw=1, **NM("Obadele Thompson", "Olympic bronze medallist, 100m", "SportsMax, 2021")),
    # 5b2 fourth in both -> "a lot of bumpy roads ... learn to be resilient"
    L("^", "5c", "on19", 256.2, 271.5, raw=1, **NM("Obadele Thompson", "speaking in 2019", "Nation News")),
    # 6b the bronze -> "never seen our flag raised at a global championship of that magnitude"
    L("^", "6c", "osmax", 379.6, 394.55, raw=1),
    # 6c the only one -> "I'm the first and sadly, the only Olympic medalist so far"
    L("^", "6d", "osmax", 351.15, 358.15, raw=1),
    # 6d hero's welcome -> "what Barbados was, who we were, make them curious about us" (audio over the homecoming footage)
    L("^", "7a", "ocbc", 12.6, 23.4, raw=1, vsrc="odoc", vss=2806.0, **NM("Obadele Thompson", "25 years after Sydney", "CBC Barbados, 2025")),
    # 8b BOA board -> "I like to win and I like our athletes to perform well and to win"
    L("^", "8c", "on23", 78.7, 85.2, raw=1, **NM("Obadele Thompson", "Barbados Olympic Association board", "Nation News, 2023")),
    # 8c the complex named after him -> "a huge honor ... naming it after me. I feel very honored."
    L("^", "8d", "on19", 442.1, 459.6, raw=1),
    # close: "I want to hear our anthem. I want to see our flag go up ... It will never leave me."
    L("END", "8d", "ocbc", 33.2, 46.95, raw=1, vsrc="odoc", vss=2826.0),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="gold": O(t, dur, ("number", v, lab, sub, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    AT = lambda t, dur, *x: O(t, dur, ("alltime",) + x)
    SP = lambda t, dur, *x: O(t, dur, ("span",) + x)
    VS = lambda t, dur, *x: O(t, dur, ("versus",) + x)
    PO = lambda t, dur, *x: O(t, dur, ("podium",) + x)
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    P = PART
    # ---- hook: the legend
    N(P["1a"] + 1.0, 4.6, "9.69", "seconds · wind +5.7", "El Paso · April 13, 1996")
    VS(P["1a"] + 6.0, 5.2, "Obadele Thompson · 1996", "9.69", "Usain Bolt · 2008", "9.69", "Twelve years apart.")
    TL(P["1b"] + 3.4, 9.6, "Back home in Barbados", [("Sports complex", "named after him at Harrison College"), ("Schools zone", "the Obadele Thompson Zone, primary-school champs"),
                                                     ("\"Obadele\"", "the song won the 1995 Party Monarch")], "")
    IN(P["1c"] + 0.4, 4.4, "Obadele Thompson", "Barbados · 100m bronze", "Sydney 2000")
    N(P["1c"] + 5.2, 5.0, "1", "Olympic medal for Barbados as a nation", "Twenty-six years later, still the only one")
    title(P["1d"] + 4.0, 4.6, "", "The man who ran 9.69 first.")
    # ---- 1: the prodigy
    chapter(P["2a"] - 0.05, 1, "The kid from Harrison College")
    date(P["2a"] + 6.0, 3.6, "Age 17", "senior national 100m title")
    TL(P["2b"] + 7.0, 6.4, "In the classroom too", [("Summa", "cum laude · economics"), ("3x", "Academic All-American")], "")
    N(P["2c"] + 0.4, 4.6, "10.08", "world junior record, equalled", "El Paso · 1994")
    N(P["2c"] + 5.6, 4.4, "8 of 11", "fastest junior 100s in the world", "1995")
    # ---- 2: the 9.69
    chapter(P["3a"] - 0.05, 2, "Nine six-nine")
    date(P["3a"] + 1.5, 4.0, "April 13, 1996", "First outdoor race of the year · El Paso, 1,140 m up")
    N(P["3b2"] + 2.2, 3.2, "9.69", "on the clock", "")
    AT(P["3c"] + 7.3, 6.8, "The fastest 100m ever run, before April 1996", [("9.85", "+1.2", "Leroy Burrell · world record", "1994"),
                                                                            ("9.78", "+5.2", "Carl Lewis · any conditions", "1988"),
                                                                            ("9.69", "+5.7", "Obadele Thompson", "1996")], "Obadele", "Past both of them.")
    N(P["3d"] + 2.0, 5.2, "+5.7", "metres per second of tailwind", "legal limit +2.0 · so it's marked 9.69w", "bronze")
    N(P["3e"] + 4.0, 5.4, "~9.93", "worth in still air at sea level", "physicist J.R. Mureika, 1997")
    SP(P["3f"] + 0.4, 9.6, "Fastest 100m ever run, any conditions", 1996, 2008, "12 years", [(1996.3, "Thompson 9.69"), (2008.5, "Gay 9.68")], "Nobody ran faster, wind or no wind.")
    VS(P["3g"] + 0.6, 7.6, "Obadele Thompson · April 1996", "9.69", "Usain Bolt · August 2008", "9.69", "Same number. Twelve years apart.")
    AT(P["3h"] + 0.4, 10.4, "Fastest 100m ever run, any conditions", [("9.58", "+0.9", "Usain Bolt", "2009"), ("9.63", "+1.5", "Usain Bolt", "2012"),
                                                                      ("9.67", "+4.1", "Marcell Jacobs", "2026"), ("9.68", "+4.1", "Tyson Gay", "2008"),
                                                                      ("9.69", "+5.7", "Obadele Thompson", "1996"), ("9.69", "0.0", "Usain Bolt", "2008")], "Obadele", "Still tied for 5th. Thirty years later.")
    # ---- 3: the price
    chapter(P["4a"] - 0.05, 3, "The price")
    date(P["4b"] + 0.6, 3.8, "June 1996", "Torn hamstring · two months before Atlanta")
    IN(P["4b"] + 7.0, 4.4, "Obadele Thompson", "Barbados flagbearer", "Atlanta 1996")
    N(P["4c"] + 4.2, 5.2, "20.14", "4th in the Olympic 200m final", "Barbados record · on a torn hamstring")
    TL(P["4d"] + 2.6, 9.0, "UTEP, 1993-97", [("4", "NCAA titles"), ("5.99", "55m indoors · 1997 · only man ever under 6")], "")
    # ---- 4: the world stage
    chapter(P["5a"] - 0.05, 4, "The world stage")
    N(P["5a"] + 4.0, 5.6, "9.87", "World Cup winner · Johannesburg, 1998", "still the Barbados record")
    TL(P["5b"] + 0.6, 9.4, "1998-1999", [("10.00", "Commonwealth bronze · 1998"), ("4th", "Worlds 100m · 1999"), ("4th", "Worlds 200m · 1999")], "")
    N(P["5c"] + 0.6, 5.2, "19.97", "200m · Yokohama, 2000", "still the Barbados record")
    # ---- 5: Sydney
    chapter(P["6a"] - 0.05, 5, "Sydney")
    date(P["6a"] + 0.8, 3.6, "September 23, 2000", "Olympic 100m final")
    PO(P["6b"] + 0.4, 9.2, "Olympic final · 100m · 2000", [("1st", "Maurice Greene", "9.87"), ("2nd", "Ato Boldon", "9.99"), ("3rd", "Obadele Thompson", "10.04", "bronze")], "")
    N(P["6c"] + 0.6, 6.6, "1", "Olympic medal for Barbados as a nation", "26 years · still the only one")
    date(P["6d"] + 5.0, 4.0, "Ambassador and Special Envoy for Youth", "named by the Prime Minister, 2000")
    # ---- 6: Humpty Dumpty
    chapter(P["7a"] - 0.05, 6, "Humpty Dumpty")
    Q(P["7a"] + 6.0, 7.0, "I ran at every single Olympic Games injured. I don't think the world's ever seen me run properly, but they saw enough.",
      "Obadele Thompson · Dr. Greg Haughton interview", "they saw enough")
    N(P["7b"] + 0.6, 4.6, "7th", "Olympic 100m final", "Athens 2004")
    date(P["7c"] + 6.0, 3.6, "April 2009", "Retires after winning one last 200m")
    # ---- 7: the legend
    chapter(P["8a"] - 0.05, 7, "The legend")
    IN(P["8a"] + 6.0, 4.6, "Obadele Thompson, J.D.", "University of Texas School of Law", "2015")
    date(P["8b"] + 0.6, 3.8, "Secrets of a Champion Student-Athlete", "2010 · endorsed by Mike Krzyzewski")
    date(P["8b"] + 6.6, 3.6, "September 2023", "Elected to the Barbados Olympic Association board")
    N(P["8d"] + 8.0, 5.2, "9.69", "1996 · twelve years before Bolt", "and Barbados' only Olympic medal", "gold")
    title(P["8d"] + 13.8, 4.0, "", "A legend. Period.")
