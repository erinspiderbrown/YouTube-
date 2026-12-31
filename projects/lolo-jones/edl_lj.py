"""EDL for the Lolo Jones video (Dec 2026). Identity FLASHBULB vs SCOREBOARD (lj_kinds.py).
Host's angle (user, 20 Dec 2026): "I want the video to come from the angle that she is one of the most overrated."
Hype (covers, sponsors, TV) is shown in glossy magazine type; results on the amber scoreboard. One inconvenient fact
(2021 bobsled world title) is stated once, plainly, then the argument continues.
Countries and places are on screen only (the clone script never says them).
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_lj import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Kelly Wells", "Kellie Wells"), ("Don Harper", "Dawn Harper"), ("Don,", "Dawn,"), ("Don.", "Dawn.")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: "if I had a medal, that's all I would need ... I'm not running track to be the most famous person."
PRE_SB = ("lolo_kcci_teammates", 68.23, 75.71, TAGS["lolo_kcci_teammates"], dict(subs=1, subfix=SUBFIX_, vsrc="ph_p27", vss=0.5))
SB_LIST = [
    # 2e fell to seventh -> AP: leading, clipped the second to last hurdle, first to seventh
    L("^", "2f", "lolo_ap_2008", 10.74, 17.32),
    # 2f cameras -> Dawn Harper: never did get the recognition of an Olympic champion
    L("^", "3a", "lolo_letsrun_2012", 144.06, 151.78, **NM("Dawn Harper", "Olympic champion, 2008", "LetsRun.com · 2012")),
    # 3b magazine covers -> Lolo (ESPN, audio over the E! shoot): wouldn't care how many magazine covers
    L("^", "3c", "lolo_amdg_2012", 163.72, 173.54, vsrc="ph_p26", vss=1.0),
    # 3c HBO -> Lolo: I want to wait until I'm married
    L("^", "3d", "lolo_hbo_virgin", 20.88, 25.10, **NM("Lolo Jones", "HBO Real Sports", "2012")),
    # 4d looks + marketing -> Lolo on CNN: he said I made the Olympic team off of my looks
    L("^", "4e", "lolo_cnn_nyt", 0.88, 12.00),
    # 4f teammates not happy -> KCCI reads Wells and Harper
    L("^", "4g", "lolo_kcci_teammates", 27.32, 48.14),
    # 4h "here go what she said" -> will anybody turn down the money?
    L("^", "4i", "lolo_amdg_2012", 213.27, 219.87, vsrc="ph_p23", vss=0.5),
    # 6a mean girl -> ET
    L("^", "6b", "lolo_et_meangirl", 4.06, 13.86),
    # 6b egg freezing -> Nightline (audio over her Nightline interview shot)
    L("^", "6c", "lolo_nightline", 0.0, 13.38, vsrc="lolo_nightline", vss=290.0, raw=1),
    # 7a back at 41 -> CITIUS: first female hurdler to qualify in their 40s
    L("^", "7b", "lolo_citius_2024", 335.58, 343.16, **NM("Lolo Jones", "after her heat, age 41", "CITIUS MAG · 2024")),
    # 7d -> her own words: that time would have got me a medal at any Olympics
    L("^", "7e", "lolo_citius_2024", 284.6, 291.3),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="ink": O(t, dur, ("number", v, lab, sub, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    BD = lambda t, dur, *x: O(t, dur, ("board",) + x)
    CV = lambda t, dur, *x: O(t, dur, ("cover",) + x)
    P = PART
    # ---- hook
    BD(P["1a"] + 1.0, 5.6, "Summer Olympics · 100m hurdles", [("'08", "JONES", "7th"), ("'12", "JONES", "4th")], "", "0 MEDALS")
    CV(P["1c"] + 0.3, 5.4, "The face", "of the team", "Commercials. Magazine covers. Talk shows. A camera crew.")
    title(P["1d"] + 2.6, 4.2, "", "One of the most overrated athletes ever.")
    # ---- 1: the come-up and 2008
    chapter(P["2a"] - 0.05, 1, "The favorite")
    N(P["2a"] + 5.0, 3.6, "8", "schools in 8 years", "raised by her mom", "ink")
    N(P["2b"] + 2.6, 3.4, "3", "NCAA titles · LSU", "", "ink")
    BD(P["2c"] + 0.6, 4.6, "2008 Olympic trials · 100m hurdles", [("1", "JONES", "12.29")], "Went in as the favorite.")
    date(P["2d"] + 0.2, 3.6, "August 19, 2008", "Olympic final")
    BD(P["2e"] + 0.2, 5.4, "2008 Olympic final · 100m hurdles", [("1", "HARPER", "12.54"), ("", "", "", False), ("7", "JONES", "12.72")], "Led the race until hurdle 9.")
    # ---- 2: the shine
    chapter(P["3a"] - 0.05, 2, "Lost, and got paid")
    CV(P["3b"] + 0.2, 6.6, "Sold", "out", "Red Bull. Asics. Oakley. McDonald’s. Procter & Gamble.")
    # ---- 3: London 2012
    chapter(P["4a"] - 0.05, 3, "Bigger than the race")
    BD(P["4a"] + 5.0, 4.6, "2012 Olympic trials · 100m hurdles", [("3", "JONES", "")], "Spine surgery the year before. Barely made it.")
    date(P["4c"] + 0.2, 4.0, "August 4, 2012", "The New York Times")
    Q(P["4d"] + 0.4, 7.0, "Jones has received far more attention for her exotic beauty and her pitch-perfect marketing campaign than for her performance.", "Jeré Longman · The New York Times · August 4, 2012", "marketing campaign")
    BD(P["4e"] + 0.3, 7.0, "2012 Olympic final · 100m hurdles", [("1", "PEARSON", "12.35"), ("2", "HARPER", "12.37"), ("3", "WELLS", "12.48"), ("4", "JONES", "12.58")], "Both teammates on the podium.")
    Q(P["4i"] + 2.6, 5.4, "The money and the hype was always bigger than the results.", "", "bigger than the results")
    # ---- 4: bobsled
    chapter(P["5a"] - 0.05, 4, "New sport, same story")
    IN(P["5b"] + 6.0, 4.0, "Emily Azevedo · Katie Eberling", "US bobsled push athletes", "left off the 2014 team")
    Q(P["5c"] + 1.2, 4.4, "I feel this year there was a certain agenda.", "Katie Eberling, 2014", "certain agenda")
    Q(P["5c"] + 5.8, 5.4, "Should have been working harder on gaining Twitter followers than gaining muscle mass.", "Emily Azevedo, 2014", "Twitter followers")
    BD(P["5e"] + 0.2, 4.6, "2014 Winter Olympics · two-woman bobsled", [("11", "USA-3", "")], "Still one of the most talked-about on the team.")
    # ---- 5: TV more than track
    chapter(P["6a"] - 0.05, 5, "More TV than track")
    IN(P["6d"] + 2.4, 4.6, "2021 world champion", "two-woman bobsled · brakeman", "driver: Kaillie Humphries")
    title(P["6e"] + 5.0, 4.0, "", "Still didn't make the next Winter team.")
    # ---- 6: the comeback at 41
    chapter(P["7a"] - 0.05, 6, "41")
    BD(P["7b"] + 0.3, 5.4, "2024 Olympic trials · heat 4", [("6", "JONES", "14.86")], "Last in her heat. Everyone who finished went through.")
    BD(P["7c"] + 0.2, 5.0, "2024 Olympic trials · semifinal", [("25", "JONES", "14.50")], "25th of 26.")
    # ---- verdict
    chapter(P["8a"] - 0.05, 7, "Overrated")
    BD(P["8a"] + 3.6, 6.0, "Lolo Jones · the record", [("2", "WORLD IND", "GOLD"), ("3", "NCAA", "TITLES"), ("0", "OLYMPIC", "MEDALS")], "")
    BD(P["8c"] + 0.2, 7.0, "Olympic medals · 100m hurdles", [("2", "HARPER", "G S"), ("1", "PEARSON", "G"), ("1", "WELLS", "B"), ("0", "JONES", "")], "")
    title(P["8d"] + 3.6, 4.6, "", "The hype was 10 times bigger than the results.")
    Q(P["8e"] + 1.0, 5.6, "If I had a medal, that's all I would need.", "Lolo Jones, 2012", "a medal")
