"""EDL for the Asafa Powell video (Dec 2026). Identity TWO CLOCKS (ap_kinds.py): amber = his summer-circuit times,
steel = championship finals (the finals board fills in one final at a time).
Angle (user): "choke artist" - the most talented sprinter ever who never won an individual global 100m title.
Countries/places that would drift the clone accent are on screen only.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part;
"END" = after the last line."""
from broll_ap import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Asafah", "Asafa"), ("Asafa's", "Asafa's"), ("Gatlin's", "Gatlin's"), ("Usain", "Usain"), ("972", "9.72"), ("9 .72", "9.72"),
           ("9 .6", "9.6"), ("9 .74", "9.74"), ("Rieti", "Rieti"), ("oxylophrine", "oxilofrine")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Asafa himself, "99% of the time at a championship I was never at my best... like somebody had a voodoo doll"
PRE_SB = ("rsg_fail", 11.85, 26.33, "Ready Set Go podcast", dict(subs=1, subfix=SUBFIX_, name=("Asafa Powell", "on his championship finals", "Ready Set Go podcast")))
SB_LIST = [
    # 3c "...split a million" -> Gatlin: Asafa was like a robot
    L("^", "3d", "pow_gatlin", 1287.18, 1313.20, **NM("Justin Gatlin", "2004 Olympic champion", "The Powells podcast")),
    # 4f "Listen to him tell it." -> Rieti 9.74, eased at 70 m / "You would have ran 9.6"
    L("^", "5a", "rsg_974", 93.08, 125.56, **NM("Asafa Powell", "on the 9.74 in a heat, Rieti 2007", "Ready Set Go podcast")),
    L("^", "5a", "rsg_974", 175.74, 187.78),
    # 5a "...Usain Bolt." -> people mistook young Bolt for Asafa
    L("^", "5b", "rsg_bolt", 230.04, 245.06),
    # 5b "...same way everybody else did." -> "He went to New York and he ran 9.72"
    L("^", "5c", "rsg_wr", 0.0, 6.34, raw=1),
    # 6a reporters ask the coach before the 2009 final
    L("^", "6b", "francis09", 25.38, 33.60, **NM("Stephen Francis", "his coach, before the 2009 final", "Chat-Bout.net")),
    L("^", "6b", "francis09", 67.52, 74.30),
    # 7c "Hear it from him." -> London 2012 groin story
    L("^", "8a", "rsg_fail", 59.79, 82.67, **NM("Asafa Powell", "on the 2012 Olympic final", "Ready Set Go podcast")),
    L("^", "8a", "rsg_fail", 94.49, 116.91),
    # 8c "...said dis." -> Francis on radio, July 2013 (kept short: doping case)
    L("^", "8d", "francis_radio", 10.54, 18.6, raw=1, **NM("Stephen Francis", "radio interview, July 2013", "")),
    # 10a "...on Asafa own show." -> Gatlin on the pressure
    L("^", "10b", "pow_gatlin", 792.70, 826.56),
    # 10b -> Asafa: people used to say I wasn't mentally strong
    L("^", "10c", "hotones", 535.04, 552.46, **NM("Asafa Powell", "on what fans back home said", "Hot Ones Caribbean")),
    # 10c -> best shape of your life, then you get injured
    L("^", "11a", "pow_gay", 777.94, 796.16),
    # 11a -> "you're the first one"
    L("^", "11b", "rsg_bolt", 50.20, 74.38),
    # END -> "I would go back to the 2012 Olympic final"
    L("END", "11c", "pow_gay", 757.02, 771.70, **NM("Asafa Powell", "asked what he would change", "The Powells podcast")),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", delta="", tone="sodium": O(t, dur, ("number", v, lab, sub, delta, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    FN = lambda t, dur, upto, foot="": O(t, dur, ("finals", upto, "Every individual 100m final, Worlds and Olympics", None, foot))
    CL = lambda t, dur, v, where, when: O(t, dur, ("clock", v, where, when))
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    P = PART
    # ---- hook
    N(P["1a"] + 1.0, 5.0, "97", "times under 10 seconds", "more than anyone in history")
    N(P["1a"] + 8.0, 4.8, "~3 yrs", "world record holder", "June 2005 - May 2008")
    FN(P["1b"] + 2.0, 10.5, 9, "Best individual finish: 3rd.")
    title(P["1d"] + 5.0, 4.0, "", "The fastest man who never won.")
    # ---- 1
    chapter(P["2a"] - 0.05, 1, "Paris & Athens")
    IN(P["2a"] + 3.6, 4.4, "Stephen Francis", "his coach", "MVP Track Club, Kingston")
    FN(P["2b"] + 1.0, 6.5, 1)
    FN(P["2c"] + 6.0, 6.0, 2)
    # ---- 2
    chapter(P["3a"] - 0.05, 2, "The record")
    CL(P["3a"] + 2.0, 5.0, "9.77", "Athens", "June 14, 2005 · world record")
    FN(P["3b"] + 1.0, 6.0, 3)
    CL(P["3c"] + 1.0, 4.6, "9.77", "Gateshead · Zurich", "2006 · tied his own record twice")
    N(P["3c"] + 8.0, 5.0, "$1M", "split Golden League jackpot", "2006 · unbeaten", "", "sodium")
    # ---- 3
    chapter(P["4a"] - 0.05, 3, "Osaka")
    FN(P["4b"] + 2.0, 6.5, 4)
    Q(P["4c"] + 3.0, 8.0, "When I saw I wasn't in gold medal contention, I gave up. I just stopped running.", "Asafa Powell, the day after the 2007 final", "gave up")
    Q(P["4e"] + 2.0, 8.0, "Great talent, but he's not a great competitor. You can see it in his eyes.", "Michael Johnson, 2007", "not a great competitor")
    CL(P["4f"] + 1.5, 5.0, "9.74", "Rieti", "September 9, 2007 · a heat, eased off at 70 m")
    # ---- 4
    chapter(P["5a"] - 0.05, 4, "Bolt")
    CL(P["5b"] + 0.6, 4.6, "9.72", "New York · Usain Bolt", "May 31, 2008 · record gone")
    FN(P["5c"] + 8.0, 6.0, 5)
    CL(P["5d"] + 0.5, 5.0, "9.72", "Lausanne", "September 2, 2008 · his best ever")
    IN(P["5e"] + 6.0, 4.4, "Nesta Carter", "2008 relay teammate", "retest positive · gold stripped, 2017")
    # ---- 5
    chapter(P["6a"] - 0.05, 5, "Berlin & London")
    TL(P["6b"] + 0.4, 8.0, "Berlin 2009, 100m final", [("9.58", "Usain Bolt"), ("9.71", "Tyson Gay"), ("9.84", "Asafa Powell")], "", "steel")
    FN(P["6b"] + 8.5, 3.4, 6)
    FN(P["7a"] + 5.0, 4.6, 7)
    FN(P["7b"] + 6.0, 4.4, 8)
    # ---- 6
    chapter(P["8a"] - 0.05, 6, "The positive")
    N(P["8a"] + 3.0, 5.0, "Oxilofrine", "positive · national trials, June 2013", "a stimulant", "", "steel")
    N(P["8d"] + 0.4, 5.0, "18 → 6", "months banned", "CAS: he didn't mean to cheat", "", "steel")
    # ---- 7
    chapter(P["9a"] - 0.05, 7, "Beijing 2015")
    FN(P["9a"] + 6.0, 4.0, 9)
    Q(P["9b"] + 1.0, 8.0, "Sorry I let you down at another championship.", "Asafa Powell, after the 2015 final", "let you down")
    FN(P["9c"] + 3.0, 6.0, 9, "Never a 100m gold. Not once.")
    # ---- close
    chapter(P["10a"] - 0.05, 8, "The weight")
    TL(P["11a"] + 1.0, 8.0, "Asafa Powell, career", [("97", "sub-10 races"), ("4", "world record runs"), ("0", "individual global 100m golds")], "", "sodium")
    title(P["11c"] + 9.0, 4.6, "", "Fastest every summer. Never when it counted.")
