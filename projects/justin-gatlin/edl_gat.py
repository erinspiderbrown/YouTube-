"""EDL for the Justin Gatlin doc (1 Dec 2026): soundbites, B-roll pools, graphics (tools/backpage.py look).
Footage rules: no NBC/Peacock, Olympic channel, World Athletics/World Champs TV, Diamond League, FloTrack/MileSplit,
RunnerSpace, ESPN/NCAA. Race moments = fan video from the stands (London 2017) + Creative Commons photos (ph_g*).
BBC 2015 World Champs studio audio is used audio-only over other pictures with the quote on screen."""

TAGS = {
    "london_goodall": "London 2017 · fan video, Jon Goodall", "london_danp": "London 2017 · fan video, Dan P",
    "fannery_react": "London 2017 · fan video, Sport Fannery", "fannery_bolt": "London 2017 · fan video, Sport Fannery",
    "presser17": "London 2017 medallists' press conference · RunBlogRun", "itv": "ITV News · Aug 2017",
    "voice_mixed": "The Voice · London 2017", "jayhill": "Mr Jay Hill Network · 2023",
    "rsg_ep1": "Ready Set Go · Justin Gatlin & Rodney Green", "rsg_bolt_ended": "Ready Set Go · with Usain Bolt, 2025",
    "rsg_bolt_2017": "Ready Set Go · with Usain Bolt, 2025", "rsg_bolt_2015": "Ready Set Go · with Usain Bolt, 2025",
    "hardtalk05": "BBC · 2005", "wsre17": "WSRE PBS Pensacola · 2017", "wsre16": "WSRE PBS Pensacola · 2016",
    "wear26": "WEAR-TV Pensacola · 2026", "foundation": "Justin Gatlin Foundation clinic · 2017",
    "ztv_haters": "Zarzaur Law · 2018", "trackalerts_bet": "Trackalerts · London 2017", "bbc15": "BBC · 2015",
    "ph_g06": "Photo: Dmitry Rozhkov · CC BY-SA 3.0", "ph_g07": "Photo: Dmitry Rozhkov · CC BY-SA 3.0",
    "ph_g11": "Photo: jenaragon94 · CC BY 2.0", "ph_g12": "Photo: jenaragon94 · CC BY 2.0",
    "ph_g13": "Photo: Citizen59 · CC BY-SA 3.0", "ph_g17": "Photo: Filip Bossuyt · CC BY 2.0", "ph_g18": "Photo: Filip Bossuyt · CC BY 2.0",
    "ph_g19": "Photo: Citizen59 · CC BY 3.0", "ph_g20": "Photo: Citizen59 · CC BY 3.0", "ph_g21": "Photo: Citizen59 · CC BY 3.0",
    "ph_g22": "Photo: Citizen59 · CC BY 3.0", "ph_g23": "Photo: Citizen59 · CC BY 3.0",
    "ph_g30": "Photo: Tab59 · CC BY-SA 2.0", "ph_g38": "Photo: Tab59 · CC BY-SA 2.0", "ph_g40": "Photo: Kent Capture · CC BY 2.0",
}
CROPS_ = {}
G = ("Justin Gatlin", "2017 world 100m champion", "")
BOLT = ("Usain Bolt", "8-time Olympic champion", "")

# cold open: the London final from the stands, natural sound (silence on 'set', the gun, the roar)
PRE_SB = ("london_goodall", 92.0, 126.0, "London 2017 · fan video, Jon Goodall", dict(raw=1))

SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("justin gatlin was born", 2), "presser17", 776.20, 787.92, "Justin Gatlin · London 2017 press conference",
     dict(subs=1, name=("Justin Gatlin", "after winning the 2017 world title", "Press conference, London"))),
    (("so he came back and he came back hot", 4), "jayhill", 3.89, 29.49, "Justin Gatlin · Mr Jay Hill Network",
     dict(subs=1, name=("Justin Gatlin", "on strike one", "Mr Jay Hill Network, 2023"))),
    (("now remember what they told him", 6), "rsg_ep1", 200.22, 240.83, "Justin Gatlin · Ready Set Go",
     dict(subs=1, name=("Justin Gatlin", "on the 2006 case", "Ready Set Go"))),
    (("now remember what they told him", 6), "rsg_ep1", 684.48, 707.60, "Justin Gatlin · Ready Set Go", dict(subs=1, tr="none")),
    (("most people figured he was done", 7), "bbc15", 493.43, 516.33, "Michael Johnson · BBC, 2015",
     dict(raw=1, vsrc="ph_g40", vss=0.0, quote="It was for an ADHD drug that he had been taking for 10 years... a minor infraction.", who="Michael Johnson, BBC, 2015")),
    (("and that's what get me", 10), "bbc15", 186.11, 198.05, "Steve Cram · BBC, 2015",
     dict(raw=1, vsrc="ph_g06", vss=0.0, quote="The one thing he probably can never be is a hero.", who="Steve Cram, BBC, 2015")),
    (("so that brings us back to london", 11), "itv", 49.40, 74.95, "Justin Gatlin · ITV News",
     dict(subs=1, name=("Justin Gatlin", "two weeks after London", "ITV News, Zurich"))),
    (("now listen to what bolt said", 12), "london_goodall", 140.0, 156.0, "London 2017 · fan video, Jon Goodall", dict(raw=1)),
    (("now listen to what bolt said", 12), "rsg_bolt_2017", 205.15, 227.43, "Justin Gatlin · Ready Set Go, with Usain Bolt",
     dict(subs=1, name=("Justin Gatlin", "on the bow", "Ready Set Go, 2025"))),
    (("now listen to what bolt said", 12), "presser17", 622.04, 646.52, "Usain Bolt · London 2017 press conference",
     dict(subs=1, tr="none", name=BOLT)),
    (("and it ain't stop there", 13), "voice_mixed", 87.06, 105.38, "Justin Gatlin · The Voice, London 2017",
     dict(subs=1, name=("Justin Gatlin", "on what Bolt told him", "The Voice, London 2017"))),
    (("and it ain't stop there", 13), "presser17", 1239.52, 1263.14, "Justin Gatlin · London 2017 press conference", dict(subs=1)),
    (("now gatlin got a podcast", 14), "itv", 92.48, 112.18, "Justin Gatlin · ITV News",
     dict(subs=1, name=("Justin Gatlin", "his first public apology", "ITV News, Aug 2017"))),
    (("so here go my take", 15), "rsg_bolt_ended", 45.64, 58.54, "Usain Bolt · Ready Set Go", dict(subs=1, name=BOLT)),
    (("so here go my take", 15), "rsg_bolt_ended", 101.32, 122.44, "Justin Gatlin · Ready Set Go", dict(subs=1, tr="none")),
    (("if usain bolt can let it go", 15), "presser17", 804.90, 825.58, "Justin Gatlin · London 2017 press conference", dict(subs=1)),
]

POOL = {
    1: [("london_danp", 4.0, dict(amb=1)), ("london_goodall", 20.0, dict(amb=1)), ("london_danp", 30.0, dict(amb=1)),
        ("london_goodall", 160.0, dict(amb=1)), ("fannery_bolt", 2.0, dict(amb=1)), ("london_goodall", 60.0, dict(amb=1)),
        ("london_danp", 55.0, dict(amb=1)), ("london_goodall", 200.0, dict(amb=1)), ("fannery_react", 1.0, dict(amb=1)),
        ("london_goodall", 236.0, dict(amb=1)), ("presser17", 690.0, {}), ("presser17", 1262.0, dict(bw=1))],
    2: [("wsre16", 2058.0, {}), ("wsre16", 2253.0, {}), ("wsre17", 2058.0, {}), ("wsre16", 2449.0, {}), ("wear26", 220.0, {}),
        ("wsre17", 2351.0, {}), ("wsre16", 3037.0, {}), ("wear26", 300.0, {}), ("wsre17", 2428.0, {})],
    3: [("jayhill", 60.0, {}), ("hardtalk05", 40.0, {}), ("jayhill", 300.0, dict(bw=1)), ("hardtalk05", 320.0, {}),
        ("wsre16", 2050.0, {}), ("jayhill", 520.0, {})],
    4: [("hardtalk05", 100.0, {}), ("ph_g40", 0.0, {}), ("hardtalk05", 520.0, {}), ("ph_g30", 0.0, {}), ("hardtalk05", 700.0, {}),
        ("ph_g38", 0.0, {}), ("hardtalk05", 900.0, {})],
    5: [("rsg_ep1", 60.0, {}), ("hardtalk05", 1000.0, dict(bw=1)), ("rsg_ep1", 140.0, {}), ("jayhill", 180.0, dict(bw=1)),
        ("rsg_ep1", 560.0, {}), ("hardtalk05", 1200.0, dict(bw=1)), ("rsg_ep1", 900.0, {})],
    6: [("rsg_ep1", 300.0, dict(bw=1)), ("ztv_haters", 30.0, {}), ("rsg_ep1", 1000.0, {}), ("rsg_ep1", 1100.0, dict(bw=1)),
        ("ztv_haters", 80.0, {}), ("rsg_ep1", 1500.0, {}), ("rsg_ep1", 1800.0, dict(bw=1)), ("rsg_ep1", 2100.0, {}),
        ("jayhill", 700.0, {}), ("rsg_ep1", 2300.0, dict(bw=1))],
    7: [("ph_g40", 0.0, {}), ("ph_g13", 0.0, {}), ("ph_g30", 0.0, {}), ("ph_g38", 0.0, {}), ("rsg_ep1", 2350.0, {}), ("ph_g40", 6.0, {})],
    8: [("ph_g06", 0.0, {}), ("ph_g07", 0.0, {}), ("rsg_bolt_2015", 30.0, {}), ("ph_g11", 0.0, {}), ("rsg_bolt_2015", 200.0, {}),
        ("ph_g12", 0.0, {}), ("rsg_bolt_2015", 330.0, {})],
    9: [("rsg_bolt_2015", 120.0, {}), ("ph_g07", 0.0, {}), ("rsg_bolt_2015", 400.0, {}), ("ph_g06", 0.0, {}), ("rsg_bolt_2015", 450.0, {})],
    10: [("ph_g19", 0.0, {}), ("ph_g20", 0.0, {}), ("ph_g21", 0.0, {}), ("ph_g22", 0.0, {}), ("ph_g23", 0.0, {}), ("itv", 30.0, {}),
         ("ph_g11", 0.0, dict(bw=1)), ("itv", 120.0, {})],
    11: [("london_goodall", 60.0, dict(amb=1)), ("london_danp", 70.0, dict(amb=1)), ("london_goodall", 100.0, dict(amb=1)),
         ("london_danp", 88.0, dict(amb=1, slow=0.6)), ("london_goodall", 128.0, dict(amb=1, slow=0.6)), ("london_goodall", 170.0, dict(amb=1)),
         ("london_goodall", 205.0, dict(amb=1)), ("trackalerts_bet", 7.5, {})],
    12: [("presser17", 600.0, {}), ("trackalerts_bet", 14.0, {}), ("london_goodall", 250.0, dict(amb=1)), ("presser17", 700.0, {}),
         ("voice_mixed", 20.0, {}), ("london_goodall", 300.0, dict(amb=1)), ("presser17", 1100.0, {}), ("wsre17", 2449.0, {})],
    13: [("ztv_haters", 100.0, dict(bw=1)), ("presser17", 1290.0, dict(bw=1)), ("ph_g17", 0.0, {}), ("ph_g18", 0.0, {}),
         ("wear26", 400.0, {}), ("foundation", 10.0, {})],
    14: [("rsg_bolt_ended", 10.0, {}), ("rsg_bolt_2017", 60.0, {}), ("rsg_bolt_ended", 140.0, {})],
    15: [("london_goodall", 330.0, dict(amb=1)), ("foundation", 20.0, {}), ("wsre17", 2440.0, {}), ("london_danp", 95.0, dict(amb=1, slow=0.6)),
         ("foundation", 40.0, {}), ("rsg_bolt_2017", 120.0, {}), ("london_goodall", 380.0, dict(amb=1)), ("wsre16", 3037.0, {}),
         ("foundation", 55.0, {}), ("london_goodall", 400.0, dict(amb=1, bw=1))],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, v=0.2: O(t0, t1 - t0, ("amb", nm, v))
    END = {p: PART.get(p + 1, PART[p] + 70) for p in PART}

    def roll(p, step=3.6):
        pool = POOL[p]; t = PART[p] - 0.05; i = 0
        while t < END[p] - 1.0:
            src, ss, o = pool[i % len(pool)]; o = dict(o); jump = (i // len(pool)) * 6.0
            if src.startswith("ph_"): jump = 0.0
            if i == 0: o.setdefault("tr", "leak")
            S(t, src, ss + jump, crop=CROPS_.get(src), **o); i += 1; t += step

    for p in PART: roll(p)
    for p, nm in ((2, "Pensacola"), (3, "Strike One"), (5, "Strike Two"), (7, "The Comeback"), (9, "Good vs. Evil"), (11, "London"), (15, "The Verdict")):
        chapter(PART[p] + 0.2, f"{p:02d}", nm)
    # 1
    O(PART[1] + 1.5, 3.2, ("number", "56,000", "in the stadium", "London · Usain Bolt's last 100m"))
    O(a("992", PART[1]) - 0.3, 3.4, ("title", "London · August 5, 2017", "9.92"))
    # 2
    O(a("six", PART[2] + 15), 3.4, ("number", "6", "straight NCAA sprint titles", "Tennessee · 2001 – 2002"))
    # 3
    O(PART[3] + 7.0, 3.4, ("title", "USATF Junior Championships · June 2001", "Amphetamine"))
    O(a("adderall", PART[3]) - 0.2, 3.4, ("wipe", ["It was his", "ADHD medicine."], "Prescribed since age 9"))
    O(a("didn't try to cheat", PART[3]) - 1.0, 4.0, ("quote", "Gatlin neither cheated nor did he intend to cheat.", "Arbitration panel, 2001"))
    O(a("next time", PART[3] + 20) - 0.2, 3.2, ("stamp", "IAAF warning, July 2002", "Next violation: a life ban"))
    # 4
    O(a("athens", PART[4]) - 0.2, 3.4, ("title", "Athens Olympics · 2004 · age 22", "100m gold, 9.85"))
    O(a("helsinki", PART[4]) - 0.2, 3.2, ("title", "World Championships · Helsinki 2005", "100m + 200m"))
    O(a("tied the world record", PART[4]) - 1.0, 3.4, ("number", "9.77", "tied the world record", "Doha · May 12, 2006"))
    # 5
    O(PART[5] + 4.0, 3.6, ("title", "Kansas Relays · April 22, 2006", "Positive: testosterone"))
    O(a("this one wasn't", PART[5]) - 0.2, 3.4, ("stamp", "For the record", "Strike two was not his medicine"))
    O(a("convicted", PART[5]), 3.4, ("title", "Trevor Graham · 2008", "Convicted · banned for life"))
    # 6
    O(a("wore a wire", PART[6]) - 0.3, 3.4, ("wipe", ["He wore", "a wire."], "Cooperation with federal investigators"))
    O(a("life ban turned", PART[6]) - 0.3, 5.0, ("board", "The sentence", [("Second offence", "Life", "possible", 0), ("After cooperating", "8 yrs", "", 0), ("Panel vote, 2 – 1", "4 yrs", "final", 1)], "Source: AAA / CAS rulings, 2007 – 2008"))
    O(a("blatant discrimination", PART[6] + 15) - 1.0, 4.2, ("quote", "Blatant discrimination in violation of the Americans with Disabilities Act.", "Dissenting arbitrator, Dec 2007"))
    O(a("being wronged", PART[6] + 20) - 1.5, 3.6, ("quote", "I believe he is being wronged.", "U.S. federal judge, 2008"))
    O(a("four whole years", PART[6] + 30) - 0.2, 3.4, ("number", "4 YEARS", "banned, from 24 to 28", "2006 – 2010"))
    # 7
    O(a("estonia", PART[7]) - 0.4, 3.2, ("title", "Rakvere, Estonia · Aug 3, 2010", "10.24"))
    O(a("bronze", PART[7]) - 0.8, 3.2, ("title", "London Olympics · 2012", "Bronze, 9.79"))
    O(a("nobody booed him", PART[7]) - 0.2, 4.0, ("wipe", ["Same city.", "Same man.", "No boos."], "London 2012"))
    # 8
    O(a("rome", PART[8]) - 0.2, 3.2, ("title", "Rome · June 6, 2013", "Gatlin 9.94 · Bolt 9.95"))
    O(a("974", PART[8]) - 0.4, 3.4, ("number", "9.74", "at age 33", "Doha · May 15, 2015"))
    # 9
    O(a("good against evil", PART[9]) - 1.2, 3.8, ("headline", "Mail & Guardian", "Usain Bolt wins 100m in clash of good against evil", "Aug 24, 2015"))
    O(a("four men", PART[9]) - 0.3, 5.2, ("board", "Beijing 2015 final · doping sanctions", [("Justin Gatlin", "2001, 2006", "", 1), ("Tyson Gay", "2013", "", 0), ("Asafa Powell", "2013", "", 0), ("Mike Rodgers", "2011", "", 0)], "Booed as the villain: one of them"))
    # 10
    O(a("asafa pal", PART[10]) - 0.5, 6.0, ("board", "Same sport, different sentences", [("Yohan Blake · 2009", "3 mo", "stimulant", 0), ("Powell & Simpson · 2013", "6 mo", "stimulant", 0), ("Tyson Gay · 2013", "1 yr", "steroid", 0), ("Justin Gatlin · 2006", "4 yrs", "testosterone", 1)], "Sources: CAS, USADA, JADCO"))
    O(a("lamin diak", PART[10]) - 0.3, 3.6, ("title", "IAAF president · convicted in Paris, 2020", "Lamine Diack"))
    # 11
    O(a("992", PART[11]) - 0.3, 5.4, ("board", "World Championships 100m final · London 2017", [("1  Justin Gatlin", "9.92", "age 35", 1), ("2  Christian Coleman", "9.94", "", 0), ("3  Usain Bolt", "9.95", "last individual race", 0)], ""))
    # 12
    O(a("perfect script", PART[12]) - 1.2, 3.6, ("quote", "It's not the perfect script.", "Seb Coe, IAAF president"))
    O(a("read the reports", PART[12]) - 2.0, 3.6, ("quote", "The people booing need to read the reports.", "Willie Gatlin, his father"))
    O(a("michael johnson", PART[12]) - 0.2, 4.0, ("quote", "We created a villain and hero story that created most of this.", "Michael Johnson, 2017"))
    O(a("allison felix", PART[12]) - 0.2, 3.0, ("quote", "I think it's unfair.", "Allyson Felix, 2017"))
    # 13
    O(a("british newspaper", PART[13]) - 0.5, 3.6, ("title", "The Telegraph · December 2017", "Undercover sting"))
    O(a("never charged", PART[13]) - 1.2, 3.2, ("stamp", "For the record", "Gatlin was never charged"))
    O(a("doha", PART[13]) - 0.2, 3.2, ("title", "World Championships · Doha 2019 · age 37", "Silver"))
    # 14
    O(a("ready set go", PART[14]) - 0.2, 3.2, ("title", "Ready Set Go · with Rodney Green", "The podcast"))
    # 15
    O(a("he wore a wire", PART[15]) - 0.2, 3.0, ("wipe", ["He served", "every day."], ""))
    # ambience: the stadium under London, natural sound rides on the fan clips (amb=1)
    AMB(PART[1], PART[2], "amb_stadium", 0.10)
    AMB(PART[11], PART[12], "amb_stadium", 0.10)
