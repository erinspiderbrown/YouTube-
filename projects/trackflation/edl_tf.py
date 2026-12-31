"""EDL for Trackflation (Dec 2026). Identity THE INDEX (tf_kinds.py).
Angle (user): faster kids = spikes + earlier specialization + NIL/clout pressure, and some kids on drugs, with every public case shown.
Countries/places/names that would drift the clone accent are on screen only.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part;
any other phrase = split the VO right before those words."""
from broll_tf import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Ryan", "Ryun"), ("Ryan.", "Ryun."), ("Gulliford", "Grelle"), ("Greller", "Grelle"), ("Roeson.", "Wilson."), ("Roeson", "Wilson"),
           ("NIO", "NIL"), ("40, 10, 44, 10.", "44.10, 44.10."), ("whatever. That", "whatever, that"), ("8 .39 .30", "8:30"),
           ("11 o 'clock", "11 o'clock"), ("Andy!", "Andy!")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: the Arcadia announcer, "Never has there been a race in the United States with five high school boys who have run under four minutes"
PRE_SB = ("arcadia_3200_hd", 408.6, 421.7, "Arcadia Invitational stream", dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 1a "...in leather spikes." -> the 1965 TV call of Ryun beating Snell
    L("Dat record stood", "1a", "ryun_hs_mile", 240.8, 251.9, raw=1, bw=1),
    # 2d "...then ran forty-four ten." -> the 44.10 call
    L("Tate Taylor", "2d", "quincy_4410_runnnsphere", 86.4, 98.6, raw=1),
    # 3b "...a whole lotta bounce." -> a runner holding old spikes next to super spikes
    L("And dey ain't cheap", "3b", "old_vs_super_spikes", 25.9, 34.4, raw=1),
    # 5b "...signed wit' New Balance at fifteen." -> Quincy: "my coach calls me and my NIL agent calls me"
    L("Cooper Lutkenhaus", "5b", "quincy_wjla", 96.6, 117.9, raw=1, **NM("Quincy Wilson", "age 16, on making the Olympic team", "ABC7 WJLA, 2024")),
    # 5c "...every kid get compared." -> his mom's post, "so did he not make it?"
    L("You got fourteen-year-olds", "5c", "quincy_wjla", 183.9, 198.3, raw=1),
    # 5c end "...waitin' on 'em to fall off." -> fan in the stands: "ready to get rolled?"
    L("^", "5d", "quincy_heckle_nbno", 0.95, 3.6, raw=1),
    # 5d "Quincy coach said it best" -> Joe Lee
    L("^", "5e", "joelee_pressure", 66.95, 76.85, raw=1, **NM("Joe Lee", "Quincy Wilson's coach", "2024")),
    # 6b fastest high schooler -> "Just know I'm here, and I'm here to stay."
    L("^", "6c", "asinga_2048_citius", 312.6, 321.8, raw=1, **NM("Issam Asinga", "US indoor high school record holder", "CITIUS Mag, 2023")),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", delta="", tone="green": O(t, dur, ("number", v, lab, sub, delta, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    CH = lambda t, dur, *x: O(t, dur, ("chart",) + x)
    BA = lambda t, dur, *x: O(t, dur, ("bars",) + x)
    BO = lambda t, dur, *x: O(t, dur, ("board",) + x)
    LG = lambda t, dur, *x: O(t, dur, ("ledger",) + x)
    VS = lambda t, dur, *x: O(t, dur, ("versus",) + x)
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    P = PART
    # ---- hook
    N(P["1a"] + 2.0, 5.0, "3:55.3", "Jim Ryun · mile · 1965", "dirt track, leather spikes")
    N(P["1a"] + 10.5, 6.0, "10", "high school boys under 4:00 in the mile", "before 2020 · in about 55 years")
    CH(P["1b"] + 0.2, 8.6, "High school boys under 4:00 in the mile, all-time total",
       [(1964, 1), (1966, 2), (1967, 3), (2001, 4), (2011, 5), (2015, 7), (2016, 9), (2017, 10), (2020, 11), (2021, 12), (2022, 17), (2023, 20), (2024, 23), (2025, 30), (2026, 35)],
       "35", "10 before 2020", True, (0, 7, 9))
    title(P["1d"] + 9.0, 4.4, "", "Trackflation.")
    # ---- 1: the proof
    chapter(P["2a"] - 0.05, 1, "The proof")
    N(P["2c"] + 0.4, 5.6, "4:08", "100th-best boy in the 1600m", "was 4:14", "-6 s")
    BA(P["2c"] + 7.6, 8.0, "Boys under 1:55 in the 800m, one season", [("2019", 305), ("2026", 834)], "Almost three times as many.")
    IN(P["2d"] + 0.5, 4.2, "Quincy Wilson", "400m · age 16", "44.10, 2024")
    BO(P["2d"] + 9.0, 9.0, "Fastest high schooler in the country: 2006 vs the record now",
       [("100m", "10.32", "9.92", "0.40 s"), ("400m", "46.17", "44.10", "2.07 s"), ("800m", "1:49.97", "1:42.27", "7.70 s"), ("Mile", "4:03.96", "3:56.66", "7.30 s")], "")
    N(P["2e"] + 0.4, 5.6, "32", "national high school records set in 2020 or later", "", "", "green")
    # ---- 2: the spikes
    chapter(P["3a"] - 0.05, 2, "The spikes")
    N(P["3b"] + 7.0, 5.2, "$150-200", "a pair of super spikes", "", "", "red")
    N(P["3c"] + 0.4, 5.6, "~2%", "faster in the 800m and 1500m", "university study, funded by a shoe company")
    N(P["3d"] + 2.0, 5.0, "~5 s", "what 2% is worth in the mile")
    VS(P["3e"] + 2.0, 7.0, "Usain Bolt · 2009", "9.58", "in today's spikes", "9.42", "his own estimate: probably faster")
    N(P["3g"] + 6.0, 6.0, "0.4 s", "hand time vs electronic clock", "one state's high school meets", "-0.4", "red")
    # ---- 3: the kids
    chapter(P["4a"] - 0.05, 3, "The kids")
    BA(P["4c"] + 0.3, 6.6, "One youth club in Utah", [("2019", 17), ("now", 180)], "")
    N(P["4c2"] + 3.6, 5.0, "4:38", "mile · a 13-year-old girl", "", "", "green")
    N(P["4d"] + 5.6, 5.8, "1 in 20", "high school girl runners with a stress fracture", "one study", "", "red")
    IN(P["4e"] + 6.4, 4.4, "Mary Cain", "fastest girl in America at 16", "The New York Times, 2019")
    TL(P["4e"] + 11.4, 6.2, "Mary Cain, in her own words", [("3 yrs", "without a period"), ("5", "broken bones")], "The New York Times video essay, 2019", "red")
    # ---- 4: the money
    chapter(P["5b"] - 0.05, 4, "The money")
    N(P["5b"] + 1.8, 5.0, "~45", "states that let high schoolers earn off their name", "NIL")
    TL(P["5b"] + 7.4, 10.0, "Paid before graduation", [("15", "Quincy Wilson · New Balance"), ("16", "Cooper Lutkenhaus · Nike pro deal"), ("HS", "Tate Taylor · Nike")], "")
    # ---- 5: the quiet part
    chapter(P["6a"] - 0.05, 5, "The quiet part")
    IN(P["6b"] + 0.4, 4.6, "Issam Asinga", "Gatorade National Player of the Year", "2023")
    N(P["6c"] + 3.0, 5.0, "9.89", "world under-20 record", "July 28, 2023 · erased")
    N(P["6c"] + 9.0, 4.4, "GW1516", "positive · July 18, 2023", "not approved for humans", "", "red")
    N(P["6d"] + 5.6, 4.8, "4 years", "Issam Asinga · banned", "lawsuit tossed, appeal denied", "", "red")
    TL(P["6d2"] + 3.0, 8.8, "One Florida high school program", [("3", "athletes positive"), ("1", "drug: GW1516")], "Same school. Same drug.", "red")
    IN(P["6d3"] + 0.4, 4.4, "Adaejah Hodge", "2 years · GW1516", "disclosed after her NCAA 200m title")
    IN(P["6d4"] + 1.0, 4.4, "Gerald Phiri", "provisionally suspended · AIU-USADA", "case not decided")
    IN(P["6e"] + 0.4, 4.2, "Erriyon Knighton", "pro at 16 · Olympic 4th at 17", "")
    N(P["6f"] + 0.6, 4.8, "Trenbolone", "positive · March 2024", "he blamed contaminated oxtail", "", "red")
    N(P["6f"] + 7.6, 5.4, "4 years", "Erriyon Knighton · CAS", "last appeal thrown out, Dec 2026", "", "red")
    LG(P["6g"] + 0.6, 10.0, "Banned, as teenagers or right after", [("Issam Asinga", "GW1516 positive, July 2023, at 18", "4 years"),
                                                                    ("Erriyon Knighton", "Trenbolone positive, March 2024, at 20", "4 years"),
                                                                    ("Coach dad & son", "Testosterone gel at 16, Dec 2023", "life / 2 yrs")], "")
    LG(P["6h"] + 0.6, 17.0, "College, the same story", [("D-III double champion", "EPO bought online, per the ruling · 3:59 miler", "4 years"),
                                                       ("Oklahoma State All-American", "EPO + roxadustat in college, he told the panel", "4 years"),
                                                       ("South Florida long jumper", "steroid, college meet", "3 years")], "Just the ones who got caught.")
    N(P["6j"] + 3.0, 5.4, "1 in 3", "young users bought muscle drugs after seeing them on social media", "survey", "", "red")
    Q(P["6j"] + 9.0, 5.0, "Just tell your parents they're vitamins.", "a post aimed at under-18s · CCDH report, 2023", "vitamins")
    # ---- 6: nobody's testing
    chapter(P["7a"] - 0.05, 6, "Nobody's testing")
    TL(P["7b"] + 0.4, 12.0, "Who tests high schoolers for steroids", [("7.8M", "US high school athletes"), ("$10M+", "Texas spent, 2007-15"),
                                                                     ("~40", "positives Texas caught"), ("2015", "Texas shut it down")], "", "red")
    N(P["7c2"] + 9.0, 4.0, "2 days", "notice most schools get before testers arrive", "", "", "red")
    IN(P["7e"] + 1.0, 4.6, "Lashinda Demus", "Olympic medalist, now a coach", "")
    Q(P["7e"] + 6.4, 6.4, "We probably need to start testing earlier. Now is the time to put this into action.", "Lashinda Demus · May 2025", "Now is the time")
    # ---- close
    chapter(P["8a"] - 0.05, 7, "The bill")
    title(P["8d"] + 9.8, 4.6, "", "Test them like pros.")
