"""EDL for "The Olympics Make Billions. Who Gets the Money?" (Dec 2026). Identity THE VAULT LEDGER (ob_kinds.py).
Host's angle (user, 19 Dec 2026): follow the money, but athletes are NOT owed a cut: amateur meet, entered on purpose,
the IOC gets the best in the world for free, so why pay. Pay complaints appear only as soundbites the host rejects.
Facts: notes/angle.md + research sheet (IOC Annual Report 2024 / 2021-24 distribution, NBC 2014 + Mar 2025 deals,
Flyvbjerg et al. 2024 (Oxford Olympics Study), IOC retests (101 adverse findings, AP), LA28 games agreement, USATF 990s).
Countries and places are on screen only (the clone script never says them).
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_ob import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("I.O.C.", "IOC"), ("Olympic games", "Olympic Games")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: "The athletes, the whole reason people are tuning in, they get nothing."
PRE_SB = ("athletes_pay_newsau", 17.75, 22.2, TAGS["athletes_pay_newsau"], dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 1c "Not one dollar" -> "All those people generating insane amounts of wealth ... should get a giant piece of that." (1d: I ain't mad)
    L("^", "1d", "athletes_pay_newsau", 30.2, 35.0),
    # 3f exec pay -> Pells: "billion dollar industry ... the people that weren't making the money ... the athletes." (3g: Nah.)
    L("^", "3g", "ap_pells", 81.6, 100.0, **NM("Ron Pells", "Associated Press · sports writer", "AP")),
    # 4a 172% -> Zimbalist: always massive cost overruns, London 4 -> 15-20, Athens 1.6 -> 16
    L("^", "4b", "zimbalist_boston", 64.9, 80.2, **NM("Andrew Zimbalist", "economist · Smith College", "author, Circus Maximus")),
    # 4b 30 years -> CBC: "This thing is an absolute money trap ..."
    L("^", "4c", "montreal_cbc", 113.8, 124.1, **NM("Moshe Lander", "economist · Concordia University", "CBC News")),
    # 4c rotting venues -> CNN: Maracana left in a state of extreme disrepair
    L("^", "4d", "rio_cnn", 72.5, 78.4),
    # 4e LA28 guarantee -> Zimbalist: public bodies are required by the IOC to back up
    L("^", "4f", "zimbalist_boston", 423.3, 442.1),
    # 5a "why would I pay 'em?" -> swimmer: "you don't need money to be doing this"
    L("^", "5b", "cnbc_athletes_money", 548.5, 557.5, **NM("Team GB swimmer", "on UK Sport funding", "CNBC")),
    # 8a drugs -> Sanya Richards, 2008: huge injustice ... I don't want to hear about cheaters
    L("^", "8b", "doping_ap_2008", 57.7, 77.1, **NM("Sanya Richards", "USA · 400m", "Beijing 2008 · AP")),
    # 8b retests -> IOC medical director Budgett: total number to 101, many more to come
    L("^", "8c1", "retests_ap_budgett", 28.4, 39.4, **NM("Dr. Richard Budgett", "IOC medical director", "AP")),
    # 8c2 your choice -> Budgett: they could still be caught, watch out
    L("^", "8d", "retests_ap_budgett", 91.8, 110.8),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="ink": O(t, dur, ("number", v, lab, sub, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    FLOW = lambda t, dur, *x: O(t, dur, ("flow",) + x)
    SPLIT = lambda t, dur, *x: O(t, dur, ("split",) + x)
    TK = lambda t, dur, *x: O(t, dur, ("ticker",) + x)
    CL = lambda t, dur, *x: O(t, dur, ("claim",) + x)
    RC = lambda t, dur, *x: O(t, dur, ("receipt",) + x)
    ST = lambda t, dur, *x: O(t, dur, ("statement",) + x)
    P = PART
    # ---- hook
    N(P["1a"] + 0.3, 4.4, "$7.75B", "one network · US TV rights · 6 Games", "NBCUniversal · 2014 deal · 2021-2032", "red")
    TK(P["1b"] + 3.0, 4.0, 0.0, 12.0, "billion · IOC revenue, 4 years", "2021-2024 · TV + TOP sponsors", "${:.1f}B", "real")
    SPLIT(P["1c"] + 0.2, 4.4, "IOC revenue · 2021-24", "~$12B", "paid by the IOC to athletes to compete", "$0", "no appearance fee · no prize money")
    title(P["1d"] + 6.0, 4.6, "Follow the money", "Who gets the Olympic billions?")
    # ---- chapter 1: where it comes from
    chapter(P["2a"] - 0.05, 1, "Where it comes from")
    N(P["2a"] + 4.0, 3.6, "2032", "NBC's US rights run through", "", "ink")
    N(P["2a"] + 8.0, 3.8, "+$3B", "extension to 2036", "announced March 2025", "red")
    RC(P["2b"] + 2.0, 8.0, "TOP PARTNERS  /  WORLDWIDE", [("Toyota · 8 years", "~$835M", ""), ("Coca-Cola", "since 1928", ""), ("Visa", "since 1986", ""), ("+ 12 more", "", "")], "", "", "IOC Olympic Partner programme")
    ST(P["2c"] + 1.0, 6.4, "HOST CITY CONTRACT", "what goes to the organizing committee, not the IOC",
       ["Ticket sales", "Local sponsors", "Merchandise · licensing"], (0, 1, 2))
    title(P["2d"] + 2.4, 4.2, "", "Who's paying? You are.")
    # ---- chapter 2: where it goes
    chapter(P["3a"] - 0.05, 2, "Where it goes")
    CL(P["3a"] + 0.6, 6.0, "IOC · ABOUT US", "We distribute 90% of our revenue.", "IOC website", "≈ 74% in 2021-24", "IOC annual report", "strike")
    N(P["3b"] + 7.0, 3.8, "$4.9B", "IOC reserves", "end of 2024 · IOC annual report", "red")
    FLOW(P["3c"] + 0.4, 11.0, "STATEMENT  /  IOC  /  2021-2024", "Handed out", "$3.8B",
         [("Cities throwing the Games", "$1.7B", 0.45), ("National Olympic committees", "$1.5B", 0.40),
          ("Sport federations (track, swim...)", "$590M", 0.16), ("Athletes, from the IOC, to compete", "$0", 0.0)], "Amateur. On purpose.")
    N(P["3d"] + 0.4, 3.6, "~$320M", "to the US Olympic & Paralympic Committee", "IOC share · 2021-24", "red")
    RC(P["3e"] + 1.0, 10.0, "WHO RUNS THE MONEY", [("IOC president · 'indemnity'", "~$350K/yr", ""), ("IOC members · per day on duty", "$450", ""), ("IOC president · salary", "$0 on paper", "-")],
       "", "", "IOC annual report · ethics commission")
    SPLIT(P["3f"] + 0.4, 6.4, "USOPC chief executive", "$1.2M+", "USATF chief executive · 1 year", "$3.76M", "11% of USATF revenue that year · IRS 990")
    title(P["3g"] + 4.4, 4.2, "", "They have jobs. Athletes have a competition.")
    # ---- chapter 3: host cities
    chapter(P["4a"] - 0.05, 3, "The cities eat the bill")
    SPLIT(P["4a"] + 3.8, 5.6, "Summer & Winter Games since 1960", "every one", "average cost overrun", "172%", "over budget · Flyvbjerg et al., Oxford, 2024")
    N(P["4b"] + 0.3, 4.2, "30 years", "Montreal 1976 · paid off in 2006", "partly with a tobacco tax", "ink")
    N(P["4c"] + 1.6, 4.2, "'state of calamity'", "Rio de Janeiro state · June 2016", "declared 49 days before the Games", "ink")
    N(P["4d"] + 0.3, 4.6, "$6.5B+", "public money · Paris 2024", "French audit court: economic impact 'modest'", "red")
    RC(P["4e"] + 2.0, 9.0, "LA28  /  IF IT LOSES MONEY", [("Budget", "$7.1B", ""), ("State of California pays first", "$270M", ""), ("City of Los Angeles", "the rest", ""), ("IOC", "$0 risk", "-")],
       "", "", "LA28 Games guarantee")
    title(P["4f"] + 5.0, 4.4, "THE BUSINESS", "No stadium. No risk. Still paid.")
    # ---- chapter 4: the business
    chapter(P["5a"] - 0.05, 4, "The business")
    title(P["5a"] + 6.0, 4.6, "", "Why pay what you already get free?")
    N(P["5b"] + 2.0, 3.6, "~10,500", "athletes · Paris 2024", "showed up unpaid by the IOC", "ink")
    SPLIT(P["5c"] + 0.4, 6.0, "NBA players · leverage", "other leagues", "Olympians · leverage", "none", "there is no other Olympics")
    RC(P["5c"] + 6.4, 6.4, "WHAT THEY GET  /  FREE", [("Athletes' village", "", ""), ("Venues", "", ""), ("Food", "", ""), ("Doctors · medical", "", "")], "", "", "every Games")
    Q(P["5d2"] + 0.4, 6.0, "Beautiful venues, beautiful villages, a beautiful experience.", "Kirsty Coventry · IOC president · on athlete pay", "beautiful experience")
    # ---- chapter 5: amateur from the jump
    chapter(P["6a"] - 0.05, 5, "Amateur from the jump")
    N(P["6a"] + 4.0, 4.2, "1913", "Jim Thorpe stripped of 2 golds", "minor-league baseball pay · restored 2022", "ink")
    N(P["6b"] + 0.4, 3.8, "1972", "Karl Schranz sent home from Sapporo", "paid ads · Austria · alpine skiing", "ink")
    N(P["6c1"] + 1.4, 3.6, "1992", "the Dream Team · pros allowed", "allowed in ≠ paid · medal or nothing", "ink")
    title(P["6d"] + 3.0, 4.4, "", "Everybody knows before they lace up.")
    # ---- chapter 6: the complaints
    chapter(P["7a"] - 0.05, 6, "The complaints")
    SPLIT(P["7a"] + 3.0, 5.4, "athletes' share (their claim)", "~4%", "pro leagues", "40-60%", "Global Athlete / FairSquare report, 2023")
    RC(P["7a"] + 8.8, 5.8, "THEIR ASK", [("of IOC revenue, off the top", "5%", ""), ("per athlete, every Games", "$25,000", "")], "", "", "Global Athlete")
    Q(P["7b1"] + 0.6, 6.0, "I still believe that athletes shouldn't be paid at the Olympic Games.", "Kirsty Coventry · IOC president · 2026", "shouldn't be paid")
    IN(P["7b2"] + 3.2, 3.6, "Hunter Woodhall", "Paralympic champion", "called it 'embarrassing'")
    CL(P["7c"] + 0.8, 7.0, "THE COMPARISON", "Olympics = NBA", "", "job ≠ competition", "the host's take", "strike")
    title(P["7d"] + 4.4, 4.4, "", "The stage is the pay.")
    # ---- chapter 7: doping
    chapter(P["8a"] - 0.05, 7, "The cheaters")
    N(P["8b"] + 4.0, 4.0, "100+", "positive retests · Beijing 2008 + London 2012", "IOC reanalysis programme", "red")
    N(P["8b"] + 9.0, 4.0, "2008 4x100 gold", "stripped from Jamaica · Bolt included", "Nesta Carter positive on retest · 2017", "ink")
    title(P["8c1"] + 4.0, 4.4, "", "Nobody made them. Their choice.")
    title(P["8d"] + 3.6, 4.6, "", "Be here for the pride.")
    # ---- verdict
    chapter(P["9a"] - 0.05, 8, "Who gets the money?")
    FLOW(P["9a"] + 3.0, 9.0, "STATEMENT  /  WHO GETS IT", "The Olympic money", "",
         [("TV + sponsors", "pay it", 0.95), ("IOC", "keeps some", 0.26), ("Committees + federations", "split it", 0.6),
          ("Host cities", "eat the bill", 0.0), ("Athletes", "a shot at history", 0.0)], "")
    title(P["9c"] + 4.6, 5.0, "", "Somebody else will take your spot. For free.")
