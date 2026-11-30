"""East Germany doping ("they called them vitamins"), 30 Nov 2026. Soundbites + EDL for gdr_build.py.
Sources: PBS Secrets of the Dead "Doping for Gold" (2008, re-upload), ABC 20/20 "The Perfect Race" (c. 2000),
Trans World Sport (Krieger 2005, Geipel 2016), BBC World Sport Today (Koch, 2015), AP Archive, ARTE 1997, MDR doc,
the GDR's own film "The Swim Wonder", ABC Wide World of Sports (Koch 47.60, Canberra 1985, fan re-upload),
fan VHS of the 1986 Stuttgart shot put. User allowed short 70s/80s Olympic race moments for this video only.
No NBC, FloTrack/MileSplit, RunnerSpace, Diamond League. Koch's BBC interview was filmed at an IAAF gala:
played as audio over other footage (World Athletics backdrop rule). Accusations stay attributed (files say / she says)."""

TAGS = {
    "pbs_doping4gold": "PBS · Secrets of the Dead, \"Doping for Gold\" (2008)", "abc_2020": "ABC News · 20/20, \"The Perfect Race\"",
    "krieger_tws": "Trans World Sport (2005)", "geipel_tws": "Trans World Sport (2016)", "bbc_koch": "BBC World News · Sport Today (2015)",
    "ap_reinisch": "AP Archive · Nov 1997", "ap_trial98": "AP Archive · Berlin, March 1998", "ap_kipke": "AP Archive · Berlin trials",
    "arte97": "ARTE · \"Staatsgeheimnis Kinderdoping\" (1997)", "unterst": "MDR · \"Unterstützende Mittel\"",
    "swim_wonder": "\"The Swim Wonder\" · GDR film, 1970s", "koch_4760": "World Cup, Canberra, Oct 6, 1985 · ABC Wide World of Sports",
    "krieger_1986": "European Championships, Stuttgart 1986 · fan VHS", "wall89": "AP Archive · Berlin, November 1989",
    "ender_zz": "Zeitzeugen-Portal", "geipel_2008": "Deine Geschichte (2008)",
}
CROPS_ = {"arte97": "crop=iw:ih*0.9:0:0", "swim_wonder": "crop=iw*0.94:ih*0.86:iw*0.03:0", "koch_4760": "crop=iw*0.76:ih*0.9:iw*0.12:0",
          "krieger_1986": "crop=iw*0.76:ih:iw*0.12:0", "wall89": "crop=ih*16/9*0.75:ih*0.75:(iw-ih*16/9*0.75)/2:ih*0.2"}

# cold open: Krieger in his own words over his 1986 throw
PRE_SB = ("krieger_tws", 109.74, 139.96, "Andreas Krieger · Trans World Sport (2005)",
          dict(name=("Andreas Krieger", "1986 European shot put champion, as Heidi", "Trans World Sport, 2005"), subs=1))

K = ("Andreas Krieger", "1986 European champion, as Heidi Krieger", "")
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    # 2 the country / the kids
    (("so in 1973", 2), "pbs_doping4gold", 234.91, 246.69, "Ute Krause · PBS",
     dict(subs=1, name=("Ute Krause", "Swimmer, joined a sports school at 10", "PBS · Secrets of the Dead"))),
    (("so in 1973", 2), "pbs_doping4gold", 258.19, 264.71, "Rica Reinisch · PBS",
     dict(subs=1, tr="none", name=("Rica Reinisch", "3-time Olympic champion, Moscow 1980", "PBS · Secrets of the Dead"))),
    (("the pill had a name", 3), "pbs_doping4gold", 352.54, 363.26, "Katharina Bullin · PBS",
     dict(subs=1, name=("Katharina Bullin", "Volleyball, Olympic silver 1980", "PBS · Secrets of the Dead"))),
    # 3 the pill
    (("by 1973", 3), "pbs_doping4gold", 492.02, 502.18, "PBS · Secrets of the Dead",
     dict(subs=1, name=("Dr. Ulrich Sünder", "GDR club doctor", "PBS · Secrets of the Dead"))),
    (("now this is where", 4), "abc_2020", 270.59, 296.49, "Carola Nitschke · ABC 20/20",
     dict(subs=1, name=("Carola Nitschke", "World record at 14, breaststroke", "ABC News · 20/20"), subfix=[("Karola", "Carola")])),
    (("now this is where", 4), "pbs_doping4gold", 513.40, 524.76, "Rica Reinisch · PBS", dict(subs=1, tr="none")),
    # 4 the plan
    (("so yall probably asking", 5), "abc_2020", 449.30, 487.04, "Hajo Seppelt · ABC 20/20",
     dict(subs=1, name=("Hajo Seppelt", "Journalist, read the Stasi files", "ABC News · 20/20"))),
    # 5 beating the test
    (("so the result", 5), "pbs_doping4gold", 1846.02, 1863.44, "Wilhelm Schänzer · PBS",
     dict(subs=1, name=("Wilhelm Schänzer", "Cologne anti-doping lab", "PBS · Secrets of the Dead"))),
    (("and keeping all this", 6), "pbs_doping4gold", 2149.66, 2181.76, "Werner Franke · PBS",
     dict(subs=1, name=("Werner Franke", "Molecular biologist, exposed the files", "PBS · Secrets of the Dead"))),
    # 6 the Stasi
    (("athletes were some of the only", 6), "pbs_doping4gold", 903.49, 915.43, "Dr. Rainer Hartwich · PBS",
     dict(subs=1, name=("Dr. Rainer Hartwich", "Jenapharm, head of clinical research", "PBS · Secrets of the Dead"))),
    (("and the results was crazy", 7), "pbs_doping4gold", 2238.70, 2248.94, "Dr. Rainer Hartwich on STS 646 · PBS", dict(subs=1)),
    # 7 results
    (("in montreal they women", 7), "pbs_doping4gold", 777.65, 794.41, "1976 U.S. Olympic swimmers · PBS", dict(subs=1)),
    (("the face of that montreal", 8), "pbs_doping4gold", 808.05, 818.41, "Wendy Boglioli, U.S. 4x100 free gold 1976 · PBS", dict(subs=1)),
    # 9 Rica Reinisch
    (("her coach been giving", 9), "pbs_doping4gold", 1276.45, 1288.79, "Rica Reinisch on coach Uwe Neumann · PBS", dict(subs=1, raw=1)),
    (("not long after moscow", 9), "pbs_doping4gold", 1321.25, 1334.23, "Rica Reinisch · PBS", dict(subs=1)),
    (("not long after moscow", 9), "pbs_doping4gold", 1350.59, 1379.16, "Rica Reinisch · PBS", dict(subs=1, tr="none")),
    (("not long after moscow", 9), "pbs_doping4gold", 1890.12, 1909.10, "Rica Reinisch, Moscow 1980 · PBS", dict(subs=1, tr="none")),
    (("her momma pulled her", 9), "pbs_doping4gold", 2019.10, 2039.54, "Rica Reinisch · PBS", dict(subs=1)),
    (("ute krause was another", 10), "abc_2020", 518.40, 529.44, "Rica Reinisch · ABC 20/20",
     dict(subs=1, name=("Rica Reinisch", "", "ABC News · 20/20"))),
    # 10 Ute Krause
    (("instead it was training", 10), "pbs_doping4gold", 688.03, 706.99, "Ute Krause · PBS",
     dict(subs=1, name=("Ute Krause", "Swimmer, SC Magdeburg", "PBS · Secrets of the Dead"))),
    (("instead it was training", 10), "pbs_doping4gold", 732.74, 742.42, "Ute Krause · PBS", dict(subs=1, tr="none")),
    (("katharina bullin played", 11), "pbs_doping4gold", 1474.92, 1486.60, "Ute Krause · PBS", dict(subs=1, subfix=[("Uta", "The Olympics")])),
    # 11 Katharina Bullin
    (("then they dropped her", 11), "pbs_doping4gold", 1921.34, 1952.95, "Katharina Bullin · PBS",
     dict(subs=1, name=("Katharina Bullin", "Olympic silver, Moscow 1980", "PBS · Secrets of the Dead"))),
    (("now heidi krieger", 12), "pbs_doping4gold", 2469.90, 2506.74, "Katharina Bullin · PBS", dict(subs=1)),
    (("now heidi krieger", 12), "pbs_doping4gold", 2599.47, 2611.49, "Katharina Bullin · PBS", dict(subs=1, tr="none")),
    # 12 Heidi Krieger
    (("in 1986 the files say", 12), "pbs_doping4gold", 2377.94, 2384.54, "Andreas Krieger · PBS", dict(subs=1, name=K)),
    (("the same year she won", 12), "pbs_doping4gold", 2309.20, 2328.22, "Werner Franke · PBS", dict(subs=1)),
    (("people on the street used to", 12), "pbs_doping4gold", 2396.08, 2414.14, "Andreas Krieger · PBS", dict(subs=1)),
    (("he said it plain", 12), "abc_2020", 617.04, 628.42, "Andreas Krieger · ABC 20/20", dict(subs=1)),
    (("ines geipel was a sprinter", 13), "krieger_tws", 302.57, 329.45, "Andreas Krieger · Trans World Sport", dict(subs=1)),
    # 13 Ines Geipel
    (("a friend of hers was", 13), "geipel_tws", 95.70, 125.58, "Ines Geipel · Trans World Sport",
     dict(subs=1, name=("Ines Geipel", "Sprinter, SC Motor Jena", "Trans World Sport, 2016"))),
    (("years later she read her file", 13), "geipel_tws", 170.76, 200.12, "Ines Geipel · Trans World Sport", dict(subs=1)),
    (("and it wasnt just them", 14), "geipel_tws", 237.06, 257.67, "Ines Geipel · Trans World Sport", dict(subs=1)),
    # 14 the others
    (("karola nitschke asked", 14), "abc_2020", 2211.59, 2216.25, "Carola Nitschke · ABC 20/20", dict(subs=1)),
    (("then in november 1989", 15), "abc_2020", 559.26, 567.90, "Former GDR athlete · ABC 20/20", dict(subs=1)),
    (("then in november 1989", 15), "abc_2020", 575.50, 582.96, "Birgit Meineke, 2-time world champion · ABC 20/20", dict(subs=1, tr="none")),
    # 15 the files
    (("they walked out with", 15), "abc_2020", 1574.36, 1592.18, "Werner Franke · ABC 20/20",
     dict(subs=1, name=("Werner Franke", "On the raid at Bad Saarow, 1990", "ABC News · 20/20"), subfix=[("Fanke", "Franke")])),
    (("and if yall want proof", 16), "abc_2020", 2159.51, 2173.19, "Manfred Höppner at trial · ABC 20/20",
     dict(subs=1, name=("Manfred Höppner", "GDR chief sports doctor, on trial", "ABC News · 20/20"))),
    # 16 when real testing came
    (("so they went to court", 17), "pbs_doping4gold", 2526.98, 2542.56, "Werner Franke · PBS", dict(subs=1)),
    # 17 trials
    (("and in july 2000", 17), "abc_2020", 1865.60, 1875.46, "Former GDR swimmer, on Dr. Kipke · ABC 20/20", dict(subs=1)),
    (("hoppner did apologize", 17), "pbs_doping4gold", 3052.48, 3068.76, "Dr. Ulrich Sünder · PBS", dict(subs=1)),
    # 18 compensation
    (("regular folks", 18), "pbs_doping4gold", 2829.96, 2846.00, "Giselher Spitzer, sports historian · PBS", dict(subs=1)),
    (("as of right now", 18), "geipel_tws", 449.92, 471.36, "Doping-Opfer-Hilfe · Trans World Sport", dict(subs=1)),
    (("so here go my verdict", 19), "pbs_doping4gold", 2977.77, 2998.41, "Werner Franke · PBS", dict(subs=1)),
    # 19 the verdict
    (("and then you got marita", 19), "geipel_tws", 507.27, 525.89, "Ines Geipel · Trans World Sport", dict(subs=1)),
    (("in 2017", 19), "bbc_koch", 79.33, 100.40, "Marita Koch · BBC World News, 2015",
     dict(subs=1, raw=1, vsrc="koch_4760", vss=271.0, name=("Marita Koch", "400m world record holder, 47.60", "Audio · BBC World News, 2015"))),
    (("in 2017", 19), "bbc_koch", 209.64, 241.46, "Werner Franke · BBC World News, 2015", dict(subs=1, tr="none", subfix=[("Birendonk", "Berendonk")])),
    (("same thing with the womens", 19), "pbs_doping4gold", 2776.29, 2787.05, "Petra Thümer, 2-time Olympic champion 1976 · PBS", dict(subs=1)),
    (("im sorry i cant respect", 19), "geipel_tws", 372.24, 386.80, "Ines Geipel · Trans World Sport", dict(subs=1)),
    (("they had kids taking", 19), "abc_2020", 2325.85, 2364.71, "Rica Reinisch · ABC 20/20", dict(subs=1, subfix=[("or just stick", "")])),
]
SPLIT_AT = {}

# B-roll pools per section: (src, ss[, opts]) - shots are laid every ~3.6 s through each window
POOL = {
    1: [("koch_4760", 197.0, dict(slow=0.6)), ("koch_4760", 225.0, dict(slow=0.7)), ("koch_4760", 250.5, {}), ("abc_2020", 201.0, {}),
        ("swim_wonder", 410.0, {}), ("pbs_doping4gold", 207.0, {}), ("abc_2020", 151.0, {}), ("pbs_doping4gold", 427.0, dict(bw=1))],
    2: [("pbs_doping4gold", 158.0, {}), ("pbs_doping4gold", 176.0, {}), ("pbs_doping4gold", 186.0, dict(bw=1)), ("abc_2020", 151.0, {}),
        ("pbs_doping4gold", 205.0, {}), ("pbs_doping4gold", 212.0, {}), ("pbs_doping4gold", 221.0, {}), ("swim_wonder", 245.0, {}),
        ("swim_wonder", 2300.0, {}), ("pbs_doping4gold", 269.0, {}), ("pbs_doping4gold", 292.0, {}), ("swim_wonder", 1700.0, {})],
    3: [("pbs_doping4gold", 427.0, {}), ("abc_2020", 201.0, {}), ("pbs_doping4gold", 443.0, {}), ("arte97", 455.0, {}),
        ("abc_2020", 222.0, {}), ("pbs_doping4gold", 505.0, {}), ("swim_wonder", 850.0, {}), ("arte97", 425.0, {})],
    4: [("pbs_doping4gold", 391.0, {}), ("arte97", 655.0, {}), ("pbs_doping4gold", 466.0, {}), ("unterst", 300.0, {}),
        ("pbs_doping4gold", 666.0, {}), ("arte97", 760.0, {}), ("pbs_doping4gold", 674.0, {}), ("swim_wonder", 1240.0, {}),
        ("arte97", 1090.0, {}), ("unterst", 320.0, {}), ("pbs_doping4gold", 845.0, {}), ("krieger_1986", 360.0, {})],
    5: [("pbs_doping4gold", 1157.0, dict(bw=1)), ("pbs_doping4gold", 1171.0, {}), ("pbs_doping4gold", 1204.0, {}), ("arte97", 1270.0, {}),
        ("swim_wonder", 1640.0, {}), ("pbs_doping4gold", 1810.0, {}), ("arte97", 1295.0, {}), ("pbs_doping4gold", 1827.0, {})],
    6: [("pbs_doping4gold", 845.0, {}), ("pbs_doping4gold", 857.0, {}), ("pbs_doping4gold", 866.0, {}), ("unterst", 245.0, {}),
        ("pbs_doping4gold", 920.0, {}), ("arte97", 845.0, {}), ("pbs_doping4gold", 2214.0, {}), ("pbs_doping4gold", 2225.0, {})],
    7: [("pbs_doping4gold", 749.0, {}), ("swim_wonder", 1230.0, {}), ("abc_2020", 731.0, {}), ("abc_2020", 760.0, {}),
        ("pbs_doping4gold", 766.0, {}), ("abc_2020", 1005.0, dict(slow=0.7)), ("pbs_doping4gold", 1745.0, {}), ("swim_wonder", 2990.0, {})],
    8: [("abc_2020", 805.0, {}), ("pbs_doping4gold", 1751.0, {}), ("abc_2020", 1010.0, {}), ("swim_wonder", 2700.0, {}),
        ("arte97", 1230.0, {}), ("pbs_doping4gold", 2556.0, {}), ("wall89", 20.0, {})],
    9: [("pbs_doping4gold", 250.94, {}), ("pbs_doping4gold", 1751.0, {}), ("pbs_doping4gold", 1755.0, dict(slow=0.7)), ("pbs_doping4gold", 1297.0, {}),
        ("pbs_doping4gold", 1313.0, {}), ("pbs_doping4gold", 1989.0, dict(bw=1)), ("pbs_doping4gold", 2009.0, {}), ("ap_reinisch", 30.0, {})],
    10: [("pbs_doping4gold", 226.81, {}), ("pbs_doping4gold", 682.0, {}), ("swim_wonder", 1340.0, {}), ("pbs_doping4gold", 1459.0, dict(bw=1)),
         ("swim_wonder", 2240.0, {}), ("pbs_doping4gold", 2437.0, {})],
    11: [("pbs_doping4gold", 341.88, {}), ("pbs_doping4gold", 1684.0, {}), ("pbs_doping4gold", 1772.0, {}), ("pbs_doping4gold", 1914.0, {}),
         ("pbs_doping4gold", 2455.0, dict(bw=1)), ("pbs_doping4gold", 2507.0, {}), ("pbs_doping4gold", 2513.0, {})],
    12: [("krieger_1986", 25.0, {}), ("krieger_tws", 143.0, {}), ("krieger_1986", 135.0, {}), ("krieger_tws", 156.0, {}),
         ("krieger_tws", 202.0, {}), ("krieger_1986", 473.0, dict(slow=0.6)), ("krieger_1986", 622.0, {}), ("krieger_tws", 220.0, {}),
         ("krieger_tws", 230.0, dict(bw=1)), ("krieger_tws", 288.0, {}), ("krieger_tws", 293.0, {}), ("krieger_tws", 300.0, {})],
    13: [("geipel_tws", 4.98, {}), ("geipel_tws", 23.9, {}), ("geipel_tws", 69.0, {}), ("geipel_tws", 79.0, {}),
         ("geipel_tws", 129.0, {}), ("geipel_tws", 145.0, {}), ("geipel_tws", 160.0, {}), ("geipel_tws", 205.0, dict(bw=1)),
         ("geipel_tws", 211.0, {}), ("geipel_tws", 341.0, {})],
    14: [("swim_wonder", 1010.0, {}), ("abc_2020", 1230.0, {}), ("abc_2020", 1700.0, {}), ("swim_wonder", 1830.0, {}),
         ("abc_2020", 2218.0, {}), ("abc_2020", 549.0, {}), ("swim_wonder", 2530.0, {})],
    15: [("wall89", 0.0, {}), ("wall89", 41.0, {}), ("wall89", 85.0, {}), ("pbs_doping4gold", 2567.0, {}), ("abc_2020", 1520.0, {}),
         ("abc_2020", 1550.0, {}), ("abc_2020", 1595.0, {}), ("abc_2020", 1610.0, {}), ("pbs_doping4gold", 2579.0, {}), ("arte97", 870.0, {})],
    16: [("krieger_1986", 175.0, dict(slow=0.6)), ("pbs_doping4gold", 1137.0, {}), ("krieger_1986", 365.0, {}), ("pbs_doping4gold", 2370.0, {}),
         ("krieger_1986", 455.0, dict(bw=1))],
    17: [("ap_trial98", 5.0, {}), ("ap_trial98", 30.0, {}), ("abc_2020", 2005.0, {}), ("ap_kipke", 10.0, {}), ("abc_2020", 2027.0, {}),
         ("ap_kipke", 40.0, {}), ("abc_2020", 2040.0, {}), ("ap_trial98", 70.0, {}), ("pbs_doping4gold", 3001.0, {}), ("pbs_doping4gold", 3016.0, {})],
    18: [("geipel_tws", 410.0, {}), ("geipel_tws", 420.0, {}), ("geipel_tws", 480.0, {}), ("pbs_doping4gold", 2802.0, {}),
         ("pbs_doping4gold", 2816.0, {}), ("geipel_tws", 430.0, {})],
    19: [("krieger_tws", 401.0, {}), ("krieger_tws", 405.0, {}), ("geipel_tws", 352.0, {}), ("geipel_tws", 358.0, {}),
         ("koch_4760", 197.0, dict(slow=0.6)), ("koch_4760", 245.0, {}), ("koch_4760", 252.0, {}), ("koch_4760", 0.0, {}),
         ("swim_wonder", 2990.0, {}), ("koch_4760", 210.0, dict(slow=0.6)), ("pbs_doping4gold", 3078.0, {}), ("koch_4760", 250.0, dict(slow=0.5))],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, v=0.2: O(t0, t1 - t0, ("amb", nm, v))
    END = {p: PART.get(p + 1, PART[p] + 80) for p in PART}

    def roll(p, step=3.6):
        """Lay the part's B-roll pool across its whole window, every ~step s, cycling the pool."""
        pool = POOL[p]; t = PART[p] - 0.05; i = 0
        while t < END[p] - 1.0:
            src, ss, o = pool[i % len(pool)]; o = dict(o); jump = (i // len(pool)) * 6.0
            if i == 0: o.setdefault("tr", "leak")
            S(t, src, ss + jump, crop=CROPS_.get(src), **o); i += 1; t += step

    for p in PART: roll(p)
    # chapter slates (AKTE tabs)
    for p, nm in ((2, "The Country"), (3, "The Pill"), (4, "The Plan"), (7, "The Medals"), (9, "The Kids"), (15, "The Files"), (17, "The Trial"), (19, "The Verdict")):
        chapter(PART[p] + 0.2, f"{p:02d}", nm)
    # part 1: cold open data
    O(PART[1] + 0.3, 3.8, ("title", "Canberra · October 6, 1985", "47.60"))
    O(a("forty one years later", PART[1]) if False else PART[1] + 14.0, 3.0, ("stamp", "Still the world record", "Women's 400m · 41 years"))
    O(PART[1] + 31.0, 3.4, ("number", "17 million", "people in East Germany", "2nd in the Olympic medal table · 3 times"))
    O(PART[1] + 49.0, 3.6, ("wipe", ["They called them", "vitamins."], "10,000 – 15,000 athletes"))
    # 2
    O(PART[2] + 22.0, 3.6, ("quote", "Diplomats in tracksuits.", "The SED leadership, on its athletes"))
    O(PART[2] + 36.0, 3.2, ("number", "1973", "every child screened", "ESA talent system"))
    # 3
    O(PART[3] + 3.0, 3.8, ("title", "VEB Jenapharm · Jena", "Oral-Turinabol"))
    O(PART[3] + 22.0, 3.6, ("wipe", ["\"Unterstützende Mittel\"", "supporting means."], "Secret report, 1973"))
    SFX(PART[3] + 30.0, "pills", 0.35)
    # 4
    O(PART[4] + 6.0, 3.6, ("stamp", "Streng geheim · Staatsplan 14.25", "October 23, 1974 · 9 pages"))
    O(PART[4] + 34.0, 3.4, ("title", "Chief sports doctor · Stasi codename \"Technik\"", "Manfred Höppner"))
    O(PART[4] + 54.0, 4.0, ("board", "Höppner to the Stasi, 1977", [("Women's 400m", "−4 to 5 s", "in 4 years", 1), ("Women's discus", "+11 to 20 m", "in 4 years", 1)], "Source: Franke & Berendonk, Clinical Chemistry 1997"))
    # 5
    O(PART[5] + 4.0, 3.4, ("title", "European Cup · Helsinki, 1977", "Ilona Slupianek: positive"))
    O(PART[5] + 18.0, 3.4, ("title", "Central doping lab · Kreischa", "Testing to beat the test"))
    O(PART[5] + 41.0, 3.2, ("number", "0", "positive tests at the Olympics", "GDR athletes, 1972 – 1988"))
    # 6
    O(PART[6] + 4.0, 3.4, ("number", "1,000+", "Stasi informants in sport", "Franke & Berendonk 1997"))
    O(PART[6] + 32.0, 3.6, ("stamp", "STS 646 · mestanolone", "Never approved for humans"))
    # 7
    O(PART[7] + 2.0, 6.0, ("medals", [(1968, 9, 25, "5TH"), (1972, 20, 66, "3RD"), (1976, 40, 90, "2ND"), (1980, 47, 126, "2ND"), (1988, 37, 102, "2ND")], "A country of 17 million"))
    O(PART[7] + 22.0, 3.0, ("number", "11 of 13", "women's swimming events", "Montreal 1976"))
    O(PART[7] + 30.0, 3.4, ("quote", "We came here to swim, not sing.", "GDR coach Rolf Gläser, Montreal 1976"))
    # 8
    O(PART[8] + 3.0, 3.6, ("title", "4 golds at 17 · Montreal 1976", "Kornelia Ender"))
    O(PART[8] + 22.0, 3.6, ("title", "6 golds · Seoul 1988", "Kristin Otto"))
    # 9
    O(PART[9] + 4.0, 3.8, ("title", "3 Olympic golds at 15 · Moscow 1980", "Rica Reinisch"))
    # 10
    O(PART[10] + 1.0, 3.6, ("title", "Swimmer · SC Magdeburg", "Ute Krause"))
    # 11
    O(PART[11] + 1.0, 3.6, ("title", "Volleyball · SC Dynamo Berlin", "Katharina Bullin"))
    O(PART[11] + 22.0, 3.0, ("number", "12", "operations", "Katharina Bullin"))
    # 12
    O(PART[12] + 1.0, 3.6, ("title", "Shot put · SC Dynamo Berlin", "Heidi Krieger"))
    O(PART[12] + 17.0, 6.0, ("dose", "2590", "Heidi Krieger · Oral-Turinabol, 1986", "Berendonk/Franke files"))
    O(PART[12] + 31.0, 3.2, ("title", "European champion · Stuttgart 1986", "21.10 m"))
    O(PART[12] + 52.0, 3.4, ("wipe", ["They killed", "Heidi."], "Andreas Krieger"))
    # 13
    O(PART[13] + 1.0, 3.6, ("title", "Sprinter · SC Motor Jena", "Ines Geipel"))
    O(PART[13] + 30.0, 3.6, ("quote", "This would be the chance to put her on ice for a long time.", "Stasi file \"OPK Ernesto\", as Geipel reads it"))
    # 14
    O(PART[14] + 2.0, 6.0, ("board", "They spoke out", [("Christiane Knacke", "1998", "gave her medals back", 1), ("Petra Schneider", "2005", "asked to strike her record", 1), ("Carola Nitschke", "1998", "asked to remove her records", 1), ("Birgit Boese", "~12", "age she started", 0)], ""))
    # 15
    O(PART[15] + 3.0, 3.4, ("date", "November 9, 1989", "The Wall falls"))
    O(PART[15] + 20.0, 3.6, ("title", "NVA military medical academy · Bad Saarow, Dec 1990", "The raid"))
    O(PART[15] + 46.0, 3.6, ("title", "Brigitte Berendonk · 1991", "Doping-Dokumente"))
    # 16
    O(PART[16] + 18.0, 3.6, ("wipe", ["1996: no woman", "past 21 m."], "Out-of-competition testing, from 1989"))
    # 17
    O(PART[17] + 18.0, 3.4, ("number", "58", "girls given steroids", "Dr. Lothar Kipke · 15 months, suspended"))
    O(PART[17] + 28.0, 5.0, ("board", "Berlin, July 18, 2000", [("Manfred Ewald", "22 mo", "suspended", 1), ("Manfred Höppner", "18 mo", "suspended", 1), ("Days in prison", "0", "", 0)], "Aiding and abetting bodily harm"))
    # 18
    O(PART[18] + 2.0, 5.0, ("board", "Compensation", [("2002 act", "194", "people · €10,500 once", 1), ("2006 Jenapharm", "184", "people · €9,250", 0), ("2016 act", "1,449", "people · €10,500 once", 1)], "Expired 2020 · no new law as of Nov 2026"))
    O(PART[18] + 26.0, 3.4, ("number", "98%", "had a mental disorder", "101 athletes doped as minors · vs 43% overall"))
    # 19
    O(PART[19] + 22.0, 5.0, ("board", "Marita Koch · Oral-Turinabol", [("1981 – 1984", "530 – 1,460 mg", "per year", 1)], "Source: documents published by Berendonk & Franke; Koch denies doping"))
    O(PART[19] + 50.0, 3.6, ("title", "Neubrandenburg · July 9, 1988", "76.80 m"))
    O(PART[19] + 62.0, 3.4, ("title", "Women's 400m world record", "47.60 · still standing"))
    # ambience
    AMB(PART[7], PART[9], "amb_pool", 0.12)
    AMB(PART[10] - 2, PART[11], "amb_pool", 0.10)
    AMB(PART[1], PART[2], "amb_stadium", 0.10)
    AMB(PART[19] + 40, PART[19] + 80, "amb_stadium", 0.10)
    SFX(PART[15] + 25.0, "reel", 0.3)
