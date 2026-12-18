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
# cold open: Firisua in her own words: "I ran in the 5,000 metre in the Rio Olympics. It is the highest level of competition..."
PRE_SB = ("firisua_abc", 96.9, 108.4, TAGS["firisua_abc"], dict(subs=1, subfix=SUBFIX_, name=("Sharon Firisua", "Solomon Islands · marathon runner", "ABC International Development")))
SB_LIST = [
    # 1b "first one ever was at da Olympics" -> "so exciting when you run with the world runners"
    L("^", "1c", "firisua_abc", 118.6, 123.1),
    # 2a "three ways in" -> Nielsen twins: run the standard, top two at trials
    L("^", "2b", "nielsen", 123.18, 132.56, subs=0, **NM("The Nielsen Twins", "Great Britain · 400m", "Road to Paris vlog")),
    # 2c rankings -> the 5k guys: one good race on the ranking would get me to the Olympics
    L("^", "2d", "fivek", 20.61, 33.25, **NM("the 5k guys", "Swiss distance runner", "Road to Paris vlog")),
    # 5a/5b -> WION: every athlete's dream... lovable underdogs (audio over Firisua training)
    L("^", "5b", "wion", 0.14, 9.3, vsrc="firisua_abc", vss=60.0, quote="Olympics have a habit of giving a moment in the spotlight to lovable underdogs.", who="WION"),
    # 5b -> Firisua: started running in primary school
    L("^", "5c", "firisua_abc", 5.3, 8.7),
    # 6b -> the 5k guys: I would not compete at the Olympics
    L("^", "6c", "fivek", 373.06, 377.66),
    # 6d "makin' da standards harder" -> Reuters: under 10 seconds for the first time ever
    L("^", "7a", "reuters", 23.14, 39.82),
    # 8a "pay da Olympians" -> WUSA9: traditionally no prize money, the Games began as an amateur competition
    L("^", "8b1", "wusa", 11.10, 17.64),
    # 8b -> WFAA: first Olympic sport with prize money, $50,000 to gold medalists
    L("^", "8c", "wfaa", 0.0, 10.82, vsrc="money_count", vss=0.0),
    # 8d "workin' regular jobs" -> Insider: an Olympian on DoorDash and Panera
    L("^", "8e", "bi", 18.59, 24.11, **NM("Olympic athletes on money", "Insider", "Insider")),
    # 8e "pay da people who perform" -> Allie Ostrander: pro pay is based on performance
    L("^", "9a", "ostrander", 40.92, 47.98, subs=0, **NM("Allie Ostrander", "pro runner · USA", "her own channel")),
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
    # ---- open: the 14.31
    N(P["1a"] + 0.1, 3.6, "14.31", "women's 100m · Paris 2024", "the slowest time in the event", "red")
    GAP(P["1a"] + 8.0, 6.0, "When Julien Alfred crossed the line", [("Julien Alfred · gold", 10.72), ("Sharon Firisua", 14.31)], 100,
        "women's 100m · Paris 2024 · average-speed estimate")
    IN(P["1b"] + 0.4, 4.0, "Sharon Firisua", "Solomon Islands", "marathon runner · first 100m ever")
    title(P["1c"] + 6.0, 5.0, "Paris 2024 · track and field", "Most Olympians aren't elite.")
    # ---- chapter 1: how you get in
    chapter(P["2a"] - 0.05, 1, "Three ways in")
    SPLIT(P["2b"] + 1.4, 5.0, "Men's 100m standard", "10.00", "Women's 100m standard", "11.07", "Paris 2024 entry standards")
    CL(P["2c"] + 0.5, 6.5, "WORLD ATHLETICS  /  RANKINGS", "No standard? Stack enough points and get in off the list.", "Paris 2024 qualification system",
       "Spot turned down? It rolls down.", "reallocation of rejected quotas", "circle")
    Q(P["2d"] + 1.2, 5.0, "Unqualified athletes", "World Athletics qualification system · Paris 2024 · its own heading", "Unqualified")
    N(P["2e"] + 3.2, 3.4, "1,775", "individual spots · Paris 2024", "every track and field event", "ink")
    N(P["2e"] + 7.4, 3.6, "766", "never hit the standard", "Wikipedia qualification pages, per event", "red")
    TK(P["2e"] + 11.4, 3.6, 0.0, 43.0, "% of the field", "4 out of every 10 athletes", "{:.0f}%", "claim")
    # ---- chapter 2: the men's 100
    chapter(P["3a"] - 0.05, 2, "The men's hundred")
    N(P["3a"] + 3.0, 3.2, "9.78", "Noah Lyles · gold", "men's 100m final · Paris 2024", "ink")
    N(P["3b"] + 4.0, 3.6, "27 / 104", "ran 10.00 to get there", "men's 100m · Paris 2024", "red")
    HEAT(P["3c"] + 2.2, 7.2, "MEN'S 100M  /  PRELIMINARY ROUND  /  3 AUG 2024", "the extra round · the slowest times",
         [(1, "Belize", "11.17", ""), (2, "Marshall Islands", "11.29", ""), (3, "Tuvalu", "11.30", ""), (4, "Yemen", "11.54", ""),
          (5, "Micronesia", "11.61", ""), (6, "Montenegro", "11.85", ""), (7, "Libya", "11.89", ""), (8, "Tonga", "12.11", "")],
         (7,), "19 meters back.", ("", "country", "time"))
    GAP(P["3c"] + 10.0, 4.6, "When Noah Lyles crossed the line", [("Noah Lyles · gold", 9.78), ("slowest prelim", 12.11)], 100, "average-speed estimate")
    N(P["3d"] + 0.3, 3.6, "0 / 46", "made the semi-finals", "men's 100m preliminary round", "red")
    # ---- the women
    N(P["4a"] + 1.0, 3.4, "20", "women slower than 12.00", "women's 100m · Paris 2024", "red")
    N(P["4a"] + 4.6, 3.0, "7", "slower than 13.00", "", "red")
    SPLIT(P["4b"] + 3.4, 5.2, "Fastest US junior-high girl, 2024", "11.53", "Slowest Olympic 100m, 2024", "14.31", "Dave Seminara · The Spectator, Aug 2024")
    Q(P["4b"] + 9.0, 4.6, "You are faster than someone who just competed in the Olympics.", "Dave Seminara · The Spectator, August 2024", "faster")
    # ---- chapter 3: fair is fair
    chapter(P["5a"] - 0.05, 3, "Fair is fair")
    N(P["5a"] + 5.0, 3.4, "10.00", "the real deal", "men's 100m Olympic standard", "ink")
    Q(P["5b"] + 7.0, 4.8, "Education. Sport. Our rights.", "Kimia Yousofi's bib · Afghanistan · women's 100m, Paris 2024", "Our rights")
    title(P["5c"] + 7.0, 4.4, "", "Brave isn't the same as world class.")
    # ---- chapter 4: everywhere
    chapter(P["6a"] - 0.05, 4, "It ain't just the hundred")
    N(P["6a"] + 6.2, 3.4, "9 / 32", "hit the standard · men's high jump", "Paris 2024", "red")
    N(P["6a"] + 10.0, 3.2, "8 / 32", "hit the standard · women's javelin", "Paris 2024", "red")
    N(P["6b"] + 5.0, 3.6, "64", "Team GB athletes · smallest squad in 20 years", "UK Athletics used its own tougher standards", "ink")
    IN(P["6b"] + 11.0, 3.4, "Sweden", "only sends athletes it judges", "can make the top 12")
    SPLIT(P["6d"] + 1.0, 5.0, "Paris 2024 standard", "10.00", "LA 2028 standard", "9.93", "men's 100m · World Athletics, Nov 2026")
    # ---- chapter 5: who actually wins
    chapter(P["7a"] - 0.05, 5, "Who actually wins")
    N(P["7a"] + 2.2, 3.4, "1,869", "athletes in the track meet", "Olympedia · Paris 2024", "ink")
    N(P["7a"] + 6.0, 3.4, "1 in 13", "left with a medal", "145 medals", "red")
    N(P["7b"] + 0.6, 3.4, "34", "medals · USA alone", "about 23% of all track medals", "ink")
    N(P["7b"] + 5.0, 3.0, "6", "countries took over half", "74 of 145 medals", "ink")
    N(P["7c1"] + 0.4, 3.2, "199", "countries competed", "", "ink")
    N(P["7c1"] + 3.6, 3.4, "156", "won nothing", "derived from Olympedia", "red")
    title(P["7d"] + 2.0, 4.4, "", "Did you make a final?")
    # ---- chapter 6: the money
    chapter(P["8a"] - 0.05, 6, "Pay who?")
    N(P["8b1"] + 3.7, 3.4, "$50,000", "for each gold medal", "World Athletics · Paris 2024", "ink")
    N(P["8b1"] + 6.6, 3.6, "48 / 1,869", "athletes paid", "the gold medalists", "red")
    SPLIT(P["8c"] + 5.4, 5.4, "Gold · women's 100m", "10.72", "Slowest · women's 100m", "14.31", "Same check?")
    N(P["8d"] + 0.5, 3.4, "1986", "the IOC lets pros in", "amateurism out of the Charter by the early '90s", "ink")
    CL(P["8e"] + 0.4, 8.0, "THE FIX", "Pay finalists. Pay medalists. Pay the standard.", "the host's take", "Not a uniform.", "how every other pro sport works", "circle")
    # ---- verdict
    chapter(P["9a"] - 0.05, 7, "The word Olympian")
    N(P["9b"] + 0.3, 3.2, "4 in 10", "never hit the standard", "", "red")
    N(P["9b"] + 3.6, 3.0, "12", "men slower than 11.00", "", "red")
    title(P["9c"] + 4.0, 5.0, "", "If everybody's elite, nobody is.")
