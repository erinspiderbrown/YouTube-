"""EDL for "How America Destroyed Its Own Running League" (Dec 2026). Identity THE BOOKS (tl_kinds.py): graphite ledger,
cream type, ledger-green rules, red only for losses/strikes/double rules. Every figure, quote and date on screen is from
the verified research notes (notes/*.md) and the script; no invented quotes or headlines.
Banned footage avoided: no NBC/Olympic/Diamond League/RunnerSpace/Flo. gst_unveil bottom ticker cropped.
Beat phrase = words from words_vo.json searched from the start of the part."""
KING, T10, UNV, TEL, KERR = "gst_kingston1500", "gst_top10", "gst_unveil", "mj_telegraph", "kerr_miami"
OT, O75, OD, PRE_, NR, MIL, SJ, U98, TT, LR, LEW, FLM = ("oldfield_trib", "oldfield75", "oldfield_doc", "pre", "newsreel1955", "padilla_gp",
                                                       "gp1985_sanjose", "uniondale98", "ttss_promo", "gst_lr", "lewis_gst", "fleming")
TAGS = {KING: "Grand Slam Track \u00b7 Kingston, April 2025", T10: "Grand Slam Track \u00b7 2025 season",
        UNV: "CITIUS MAG \u00b7 Grand Slam Track launch, June 2024", TEL: "The Telegraph \u00b7 interview, 2026",
        KERR: "CITIUS MAG \u00b7 Grand Slam Track Miami, May 2025", OT: "Brian Oldfield archive footage \u00b7 1970s",
        O75: "Brian Oldfield \u00b7 75 ft throw, 1975", OD: "\u201cShot Putting with the Big O\u201d \u00b7 1986",
        PRE_: "Steve Prefontaine archive footage", NR: "AP / British Movietone \u00b7 amateur athletics, 1955",
        MIL: "TV broadcast \u00b7 Millrose Games, Madison Square Garden", SJ: "San Jose meet \u00b7 May 25, 1985",
        U98: "Same venue, 1998 \u00b7 Goodwill Games, Uniondale, N.Y. (TBS)", TT: "TrackTown USA promo \u00b7 2016",
        LR: "Grand Slam Track promo, 2024 \u00b7 via LetsRun", LEW: "The JWP \u00b7 Carl Lewis interview",
        FLM: "Sports Talk Tech \u00b7 with Margaret Fleming"}
CROPS_ = {UNV: "crop=1280:652:0:0", FLM: "crop=600:338:652:70", LEW: "crop=1080:608:0:1120"}
LAND = {LEW}; VERTCROP = set()
BANNED_ = {PRE_: [(28.0, 92.0), (266.0, 284.0)]}   # likely Munich 1972 Olympic broadcast inside the "pre" compilation
SPLIT_AT = {}
SUBFIX_N = [("Grand Slam track", "Grand Slam Track"), ("Lavrone", "Levrone")]
NM = lambda n, r, w="": dict(name=(n, r, w))
def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_N)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
MJ = NM("Michael Johnson", "Founder, Grand Slam Track", "The Telegraph \u00b7 2026")
# cold open: Johnson in his own words
PRE_SB = (TEL, 1354.85, 1379.75, TAGS[TEL], dict(subs=1, subfix=SUBFIX_N, name=MJ["name"]))
SB_LIST = [
    # 3h end (34 world bests, 0 ratified) -> the 1986 documentary on Oldfield's 75 ft
    L("^", "3i", OD, 140.9, 155.5, raw=1),
    # 7j end -> Johnson on the problems he set out to fix
    L("^", "8a", TEL, 2690.4, 2717.4, **MJ),
    # 4a "...Mobil started sponsoring an indoor circuit" -> Carl Lewis on amateurs vs pros
    L("^", "4b", UNV, 1758.75, 1772.4, raw=1, **NM("Carl Lewis", "9-time Olympic champion", "Grand Slam Track launch \u00b7 June 2024")),
    # 6a "...it was on ESPN" -> the TrackTown promo itself
    L("^", "6b", TT, 0.0, 13.2, raw=1),
    # 7a end -> the Grand Slam Track pitch, Johnson's own voice
    L("^", "7b", LR, 10.55, 34.9, raw=1),
    # 7a before "In 2024" -> Johnson on what was wrong with the sport
    L("in 2024", "7a", TEL, 1102.45, 1127.75, **MJ),
    # 7b end -> Johnson at the launch
    L("^", "7c", UNV, 519.4, 539.2, **NM("Michael Johnson", "at the Grand Slam Track launch", "CITIUS MAG \u00b7 June 2024")),
    # 7d2 end (athletes owed ~$13M) -> Johnson on not being able to pay
    L("^", "7e", TEL, 1425.62, 1447.2, **MJ),
    # 7e "...about half of what they was owed." -> Carl Lewis defends Johnson
    L("then on december", "7e", LEW, 13.45, 29.25, raw=1, **NM("Carl Lewis", "on the unpaid athletes", "The JWP")),
    # 7i vendors about fifteen -> Fleming on vendors
    L("and let me be clear", "7i", FLM, 695.05, 699.95, raw=1, **NM("Margaret Fleming", "Front Office Sports", "Sports Talk Tech")),
    # 7j "...said everybody been paid." -> Johnson says it
    L("the same week", "7j", TEL, 1538.84, 1557.6, **MJ),
    # 8b end -> Lewis on why grand slams in tennis and golf work
    L("^", "8c", UNV, 1814.0, 1841.3, **NM("Carl Lewis", "Grand Slam Track launch", "CITIUS MAG \u00b7 June 2024")),
    # 9b "pay in full before you promise big" -> Fleming on escrow
    L("^", "9c", FLM, 547.6, 560.2, **NM("Margaret Fleming", "Front Office Sports", "Sports Talk Tech")),
]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6)
B = {
 "1a": [("START", KING, 40.0, {}), ("that's what the bankruptcy", TEL, 200.0, BW), ("and what most people", OT, 175.0, BW), ("it wasn't even", T10, 71.0, SL)],
 "1b": [("START", OT, 142.0, BW), ("and took them on tour", OT, 255.0, {}), ("three and a half", PRE_, 132.0, BWS), ("another group", U98, 213.0, {}),
        ("and never held", U98, 638.0, BW), ("it was tracktown", TT, 14.0, {}), ("and that one", TT, 23.0, BWS)],
 "1c": [("START", KING, 60.0, BWS), ("i went through", NR, 15.0, BW), ("a college thesis", OD, 122.0, BW), ("and the bankruptcy", TEL, 500.0, BW),
        ("and whether it could", T10, 252.0, SL)],
 "2a": [("START", NR, 9.0, {}), ("the millrose games", MIL, 97.0, {}), ("madison square garden", MIL, 141.0, {}), ("people packed", NR, 44.0, {}),
        ("in 1979", MIL, 249.0, {})],
 "2b": [("START", NR, 21.0, {}), ("the olympics was on", PRE_, 210.0, {}), ("and prefontaine", PRE_, 304.0, {}), ("the people was there", MIL, 357.0, {})],
 "2c": [("START", NR, 27.0, BW), ("and if you took", NR, 56.0, BW), ("jim ryun told", PRE_, 117.0, {}), ("he said they hold", NR, 68.0, BWS)],
 "2d": [("START", NR, 50.0, BW), ("off that alone", NR, 74.0, BW), ("and sent telegrams", NR, 3.0, BW), ("they only cleared", NR, 80.0, BWS)],
 "2e": [("START", PRE_, 179.0, {}), ("as an amateur", PRE_, 210.0, {}), ("so the amateurs", PRE_, 290.0, BWS)],
 "2f": [("START", PRE_, 117.0, {}), ("and if you aint", PRE_, 288.0, {}), ("track and field news", PRE_, 304.0, {}), ("two months later", PRE_, 164.0, BWS)],
 "3a": [("START", OT, 142.0, {}), ("played in the", OT, 52.0, BW), ("he bought a hockey", OT, 261.0, {}), ("so this man", OT, 172.0, {})],
 "3b": [("START", OT, 202.0, BW), ("he put in", OT, 127.0, {}), ("he called it", OT, 172.0, {}), ("and he told", OT, 142.0, SL)],
 "3c1": [("START", PRE_, 335.0, {}), ("so when this offer", PRE_, 351.0, {})],
 "3c2": [("START", OT, 52.0, {}), ("all in one show", OT, 276.0, {})],
 "3d": [("START", OT, 261.0, {}), ("one event at", OT, 291.0, {}), ("and even races", OT, 217.0, {}), ("the first meet", OT, 142.0, BW),
        ("three weeks later", OT, 52.0, BW)],
 "3e": [("START", PRE_, 226.0, {}), ("the officials fired", PRE_, 257.0, BWS)],
 "3f": [("START", OT, 187.0, BW), ("lee evans got", OT, 22.0, BW), ("john carlos said", OT, 112.0, BW), ("and mel pender", OT, 202.0, BWS)],
 "3g": [("START", OT, 142.0, {}), ("so year one", OT, 232.0, BW), ("year two got", OT, 261.0, {}), ("and it pulled", OT, 172.0, {})],
 "3h": [("START", O75, 10.0, {}), ("he threw the shot", O75, 30.0, SL), ("the amateur world record", OT, 157.0, {}), ("and it never counted", O75, 60.0, BWS),
        ("by the end", OT, 217.0, BW)],
 "3i": [("START", OD, 511.0, {}), ("and he could make", OD, 609.0, {}), ("ben jipcho won", PRE_, 132.0, BW), ("jim ryun won", PRE_, 382.0, BWS)],
 "3j": [("START", OT, 247.0, BW), ("but the agents", OT, 291.0, BW), ("o'hara said after", OT, 276.0, BWS)],
 "3k": [("START", OT, 232.0, BWS), ("and the obituary", NR, 86.0, BWS), ("brian oldfield put it", OD, 1874.0, BW)],
 "3l": [("START", OT, 202.0, BW), ("but the people inside", OT, 127.0, BW), ("the sport wasn't ready", OD, 1923.0, BWS)],
 "4a": [("START", MIL, 54.0, {}), ("by 1982", MIL, 184.0, {}), ("and mobil started", MIL, 530.0, {})],
 "4b": [("START", SJ, 8.0, {}), ("632 athletes", SJ, 20.0, {}), ("and it kicked off", SJ, 37.0, {}), ("doug padilla", MIL, 638.0, {})],
 "4c": [("START", MIL, 400.0, BW), ("the real money", T10, 172.0, BW), ("by the end of the nineties", U98, 163.0, {}), ("the golden league", U98, 538.0, BW),
        ("the diamond league replaced", T10, 294.0, BWS)],
 "4d": [("START", U98, 213.0, BW), ("them leagues sell", U98, 88.0, BW), ("track sells it", U98, 563.0, {}), ("thats the hole", T10, 111.0, BWS)],
 "5a": [("START", U98, 213.0, {}), ("a chicago lawyer", U98, 88.0, {}), ("track and field news reported", U98, 13.0, {})],
 "5b": [("START", U98, 163.0, {}), ("and the part that", U98, 113.0, BW), ("and michael johnson", U98, 38.0, {})],
 "5c": [("START", U98, 538.0, {}), ("marion jones won", U98, 613.0, {}), ("and melissa morrison", U98, 638.0, {}), ("and track and field news printed", U98, 213.0, BWS)],
 "5d": [("START", U98, 739.0, BW), ("the day before", NR, 86.0, BW), ("and the knicks", MIL, 141.0, BW), ("same city", U98, 213.0, BWS)],
 "5e": [("START", U98, 689.0, BW), ("the eight meets", U98, 714.0, BW), ("but that meet showed", U98, 739.0, BWS)],
 "6a": [("START", TT, 1.0, {}), ("four of them", TT, 6.0, {}), ("they had a real draft", TT, 18.0, {})],
 "6b": [("START", TT, 22.0, {}), ("in 2017", TT, 8.0, BW), ("they even had", TT, 25.0, BWS)],
 "6c": [("START", TT, 3.0, BWS), ("the new york final", TT, 11.0, BW), ("and that may", TT, 16.0, BWS)],
 "6d": [("START", TT, 25.0, BWS), ("in february", T10, 314.0, BW), ("he left tracktown", TT, 0.5, BWS)],
 "6e": [("START", OD, 1777.0, BW), ("ryan crouser broke", OD, 1339.0, {}), ("thats how thin", OD, 1095.0, BWS)],
 "7a": [("START", TEL, 120.0, {}), ("four olympic golds", UNV, 1430.0, {}), ("he told a business", UNV, 900.0, {}), ("in 2024", UNV, 300.0, {}),
        ("chaired by", UNV, 700.0, BW)],
 "7b": [("START", T10, 10.0, {}), ("forty eight contracted", T10, 51.0, {}), ("four slams", T10, 132.0, {}), ("sydney mclaughlin", T10, 638.0, {}),
        ("and reports said", T10, 699.0, {})],
 "7c": [("START", KING, 60.0, {}), ("the telegraph later", KING, 150.0, SL), ("days after that", T10, 111.0, BW), ("johnson later said", TEL, 1300.0, BW)],
 "7d1": [("START", KERR, 20.0, {}),("racing was real", T10, 618.0, {})],
 "7d2": [("START", T10, 314.0, BW), ("by july", TEL, 1500.0, BW)],
 "7e": [("START", TEL, 1600.0, BW), ("in october", T10, 172.0, BW), ("then on december", T10, 496.0, BWS)],
 "7f": [("START", KING, 100.0, BW), ("winners alliance alone", UNV, 700.0, BW), ("johnson himself put", TEL, 900.0, BW), ("and on the list", T10, 638.0, BW)],
 "7g": [("START", T10, 638.0, {}), ("in the later filings", T10, 597.0, BWS)],
 "7h": [("START", TEL, 2000.0, BW), ("johnson said that", TEL, 2100.0, BW), ("he agreed to give", TEL, 2200.0, BW)],
 "7i": [("START", T10, 435.0, BW), ("and let me be clear", TEL, 2300.0, BW)],
 "7j": [("START", TEL, 1520.0, {}), ("the same week", T10, 172.0, BW), ("and as of the last", KING, 160.0, BWS)],
 "8a": [("START", KING, 60.0, BWS), ("number one is", OT, 142.0, BW), ("vandenberg bought", U98, 88.0, BW), ("and grand slam track promised", T10, 233.0, BW)],
 "8b": [("START", T10, 192.0, BW), ("football got the fall", NR, 44.0, BW), ("tracks real season", T10, 253.0, BW), ("in 2025", KERR, 60.0, BW)],
 "8c": [("START", KING, 20.0, {}), ("every league had", U98, 213.0, BW), ("fans show up", MIL, 97.0, {})],
 "8d": [("START", U98, 88.0, BW), ("vandenberg paid", U98, 113.0, BW), ("in football tv pays", T10, 111.0, BWS)],
 "8e": [("START", OT, 217.0, {}), ("teams called", TT, 6.0, {}), ("every league tried", T10, 415.0, BW), ("and fans aint know", KING, 60.0, BWS)],
 "8f": [("START", OT, 112.0, BW), ("the grand slam athletes", T10, 496.0, BW), ("and like one agent", T10, 699.0, BWS)],
 "8g": [("START", T10, 294.0, BW), ("in track you got", U98, 388.0, BW), ("so every new league", KING, 100.0, BWS)],
 "9a": [("START", MIL, 551.0, {}), ("the pre classic sold", PRE_, 210.0, {}), ("millrose been around", MIL, 97.0, {}), ("athlos pays", T10, 172.0, {}),
        ("and usatf started", T10, 314.0, {})],
 "9b": [("START", NR, 9.0, {}), ("start small", MIL, 270.0, {}), ("build on meets", MIL, 249.0, {}), ("own the streaming", T10, 652.0, {})],
 "9c": [("START", OT, 142.0, BWS), ("michael johnson said", UNV, 1430.0, {}), ("both of them had", T10, 30.0, SL), ("and til somebody fix", KING, 60.0, BWS)],
 "9d": [("START", T10, 652.0, SL)],
}

E = lambda n, t, y, s, c=0: ("entry", n, t, y, s, c)
QT = lambda text, who, when="": ("quote", text, who, when)
FG = lambda v, l, s="": ("fig", v, l, s)
ST = lambda rows, head="", foot="": ("stat", rows, head, foot)
DT = lambda text, sub="": ("date", text, sub)
IN = lambda n, r, w="": ("iname", n, r, w)
LEAGUES = [(1973, 1976, "International Track Association", "touring pros"), (1999, 1999, "Track & Field Association", "one meet \u00b7 3,184 fans"),
           (2014, 2024, "American Track League", "agent-run meets"), (2016, 2017, "TrackTown Summer Series", "teams and a draft"),
           (2025, 2025, "Grand Slam Track", "$40.6M in liabilities")]
OVS = [   # (phrase or START, part, delay, dur, spec)
 ("START", "1a", 0.4, 6.4, ST([("Revenue, 2025", "$1.8M"), ("Liabilities", "$40.6M", 1)], "Grand Slam Track", "Chapter 11 filing \u00b7 Dec. 2025")),
 ("back in", "1b", 0.0, 3.6, IN("Mike O'Hara", "International Track Association", "1973")),
 ("in 1999", "1b", 0.0, 3.4, DT("JUNE 6, 1999", "Track & Field Association \u00b7 Long Island")),
 ("so this aint", "1c", 0.0, 9.0, ("tline", LEAGUES, None)),
 ("START", "2a", 0.0, 3.6, E(1, "The amateur era", "before 1973", "When getting paid could end your career")),
 ("in 1929", "2a", 0.0, 3.6, FG("15,000", "packed the Garden to watch a mile", "Millrose Games \u00b7 1929")),
 ("START", "2b", 0.3, 4.2, FG("No. 5", "most popular sport in the country", "Harris Poll \u00b7 end of 1972")),
 ("jim ryun told", "2c", 0.0, 7.6, QT("Their power is based on the Olympics every four years. They certify you for the Olympics and hold it over you.", "Jim Ryun", "New York Times \u00b7 June 7, 1973")),
 ("in 1970", "2d", 0.0, 4.0, FG("$1,000", "up to, for each of three Americans", "a promoter's claim \u00b7 1970 (SI)")),
 ("as an amateur he", "2e", 0.0, 8.0, QT("For a single race, I made $4,000... After two weeks in Europe, I could take home $24,000... And it was tax free.", "Ben Jipcho", "Sports Illustrated \u00b7 May 1974")),
 ("in march of", "2f", 0.0, 7.4, QT("If I decide to compete at Montr\u00e9al, to make all the sacrifices necessary, I'll be a poor man... If you're not a millionaire, there's no way.", "Steve Prefontaine", "AP \u00b7 March 1975")),
 ("START", "3a", 0.0, 4.2, E(2, "International Track Association", "1973\u20131976", "The first pro tour", 1)),
 ("mike o'hara was", "3a", 0.0, 4.0, IN("Mike O'Hara", "Founder, International Track Association", "1964 Olympic volleyball")),
 ("he put in", "3b", 0.0, 5.4, ST([("O'Hara's own money", "$100,000"), ("Nine investors", "$500,000")], "Start-up money", "WSJ, 1973 \u00b7 O'Hara interview, 1993 (via Heyse)")),
 ("and he told sports", "3b", 0.0, 5.0, QT("We want to make track and field the primary sport in the world; it was there once.", "Mike O'Hara", "Sports Illustrated \u00b7 Dec. 1972")),
 ("jim ryun had", "3c1", 0.0, 6.0, QT("My first thought was, 'Where do I sign?'", "Jim Ryun", "had $200 in his checking account \u00b7 SI, 1972")),
 ("he went and got", "3c2", 0.0, 7.6, ("roster", "The ITA signed", [("Jim Ryun", "mile"), ("Kip Keino", "1500"), ("Lee Evans", "400"), ("Larry James", "400"),
      ("Bob Seagren", "pole vault"), ("Randy Matson", "shot put"), ("Brian Oldfield", "shot put"), ("Wyomia Tyus", "sprints"), ("Ben Jipcho", "steeple, mile"),
      ("Dave Wottle", "800")], "International Track Association \u00b7 1973\u201376")),
 ("the first meet was", "3d", 0.0, 6.6, ST([("Pocatello, Idaho \u00b7 Mar. 3, 1973", "10,480"), ("Los Angeles \u00b7 three weeks later", "12,280")], "Opening crowds")),
 ("ryun reportedly got", "3f", 0.0, 6.6, ST([("Jim Ryun, signing bonus (reported)", "$65,000"), ("Lee Evans", "$6,000"), ("John Carlos, offered", "$6,000")], "Signing money")),
 ("the first season averaged", "3g", 0.0, 5.0, ST([("Average crowd, 1973", "7,500"), ("Needed to break even", "8,000", 1)], "Year one")),
 ("and it pulled", "3g", 0.0, 3.6, FG("8.1", "rating on NBC, Saturday night", "best of all three networks that night")),
 ("he threw the shot", "3h", 0.2, 5.4, FG("75 ft", "Brian Oldfield \u00b7 May 10, 1975", "amateur world record then: 71 ft 7 in")),
 ("by the end the league", "3h", 0.0, 4.4, ST([("World bests claimed", "34"), ("Ratified", "0", 1)], "Pro records")),
 ("START", "3i", 0.2, 8.6, ST([("Oldfield, a whole year of pro track", "$17,125"), ("Jipcho, by May 1974", "$7,950"), ("Ryun, all of 1975", "$100", 1)], "What the pros made", "NYT \u00b7 SI")),
 ("START", "3k", 0.0, 3.8, DT("AUGUST 25, 1976", "Last ITA meet \u00b7 Gresham, Oregon")),
 ("o'hara said they", "3k", 0.0, 4.6, QT("We did not anticipate the amateur athlete making the dollar he is now making.", "Mike O'Hara", "UPI \u00b7 Aug. 1976")),
 ("brian oldfield put", "3k", 0.0, 4.6, QT("The fans don't care, the management doesn't care, no one does.", "Brian Oldfield", "UPI \u00b7 1976")),
 ("START", "4a", 0.0, 4.0, E(3, "The Grand Prix era", "1978\u2013", "The sport goes pro, mostly overseas")),
 ("in 1978", "4a", 0.0, 3.6, DT("1978", "Amateur Sports Act")),
 ("632 athletes", "4b", 0.0, 6.4, ST([("Athletes", "632"), ("Meets", "15"), ("World records", "7"), ("At the final", "~$500,000")], "Mobil Grand Prix \u00b7 1985")),
 ("but out of fifteen", "4c", 0.0, 4.6, FG("2 of 15", "Grand Prix meets held in this country", "San Jose and the Pre Classic \u00b7 1985")),
 ("the diamond league replaced", "4c", 0.0, 4.2, FG("1", "Diamond League meet left in this country", "the Pre Classic \u00b7 since 2016")),
 ("now compare that", "4d", 0.4, 7.4, ST([("NBA, new TV deal (11 years)", "$76B"), ("NFL, TV deals", "~$110B"), ("Track", "meet by meet", 1)], "Who pays whom")),
 ("START", "5a", 0.0, 4.0, E(4, "Track & Field Association", "1999", "One meet on Long Island", 1)),
 ("a chicago lawyer", "5a", 0.0, 4.0, IN("Brian Vandenberg", "Founder, Track & Field Association", "Chicago lawyer and athlete manager")),
 ("espn aint pay", "5b", 0.0, 4.0, FG("$0", "ESPN paid for the meet", "Vandenberg bought the time slot \u00b7 T&FN")),
 ("START", "5c", 0.0, 3.4, DT("SUNDAY, JUNE 6, 1999", "TFA pro championship \u00b7 Long Island")),
 ("printed the attendance", "5c", 1.4, 4.2, FG("3,184", "attendance", "Track & Field News \u00b7 June 1999")),
 ("the day before", "5d", 0.0, 10.4, ST([("Belmont Stakes \u00b7 Sat.", "85,818"), ("Knicks vs Pacers \u00b7 Sat.", "19,763"), ("Mets vs Yankees \u00b7 Sun.", "56,294"),
      ("Track & Field Association \u00b7 Sun.", "3,184", 1)], "New York, June 5-6, 1999")),
 ("START", "5e", 0.0, 4.2, FG("~$1.5M", "estimated loss", "per Brian Vandenberg")),
 ("START", "6a", 0.0, 4.0, E(5, "TrackTown Summer Series", "2016\u20132017", "Teams, a draft, and ESPN", 1)),
 ("a win paid", "6b", 0.0, 3.6, FG("$4,000", "for a win", "TrackTown Summer Series \u00b7 2016")),
 ("the new york final", "6c", 0.0, 4.6, ST([("Portland", "a few hundred", 1), ("New York final (reported)", "~3,800")], "Crowds, 2017")),
 ("in february", "6d", 0.6, 5.4, DT("FEB. 2018", "Lananna on leave: conflict-of-interest concerns tied to that inquiry")),
 ("an agent named", "6e", 0.0, 4.0, IN("Paul Doyle", "American Track League", "agent \u00b7 from 2014")),
 ("START", "7a", 0.0, 4.2, E(6, "Grand Slam Track", "2024\u20132025", "Michael Johnson's league", 1)),
 ("he told a business", "7a", 0.0, 6.0, QT("Track has a problem, for sure, but it's not a demand problem. The demand is there. The supply is the problem.", "Michael Johnson", "Sports Business Journal \u00b7 2024")),
 ("forty eight contracted", "7b", 0.0, 7.4, ST([("Contracted Racers", "48"), ("Challengers", "48"), ("Slams a year", "4"), ("A win", "$100,000"), ("Prize money, year one", "up to $12.6M")], "The pitch \u00b7 June 2024")),
 ("johnson later said", "7c", 0.0, 6.0, QT("We had an investor that wasn't able to honor their complete commitment to the league.", "Michael Johnson", "July 24, 2025 \u00b7 via Front Office Sports")),
 ("but on june", "7d2", 0.0, 4.6, FG("~$13M", "owed to athletes by July", "reported \u00b7 2025")),
 ("then on december", "7e", 0.0, 3.6, DT("DECEMBER 11, 2025", "Grand Slam Track files Chapter 11")),
 ("START", "7f", 0.0, 9.0, ("sheet", "Grand Slam Track", "Chapter 11 \u00b7 filed Dec. 11, 2025", [("Revenue, 2025", "$1.8M", 0), ("Owed to Winners Alliance", "$17M+", 1),
      ("Johnson's own money in", "$2.7M+", 0)], ("Total liabilities", "$40.6M"), None, "Grand Slam Track Chapter 11 filing")),
 ("START", "7g", 0.0, 11.0, ("sheet", "Athletes on the creditor list", "Grand Slam Track \u00b7 filed Dec. 2025", [("Sydney McLaughlin-Levrone", "$356,250", 1),
      ("Gabby Thomas", "$249,375", 1), ("Kenny Bednarek", "$225,000", 1), ("Marileidy Paulino", "$211,875", 1), ("Melissa Jefferson-Wooden", "$190,625", 1)], None, 0,
      "Grand Slam Track Chapter 11 filing, top-20 unsecured creditors")),
 ("START", "7h", 0.0, 4.2, FG("$500,000", "creditors say Johnson paid himself, June 2025", "Johnson: reimbursement \u00b7 returned without admitting wrongdoing")),
 ("START", "7i", 0.0, 5.0, ST([("Athletes", "~70%"), ("Vendors", "~15%", 1)], "The plan \u00b7 approved April 2026", "share of what each was owed")),
 ("bankruptcy aint fraud", "7i", 0.0, 5.0, FG("Chapter 11", "is not fraud", "No court has found Michael Johnson committed fraud")),
 ("START", "8a", 0.0, 4.0, E(7, "Seven problems", "1973\u20132026", "The same ones, every time")),
 ("number one is", "8a", 0.0, 3.4, FG("01", "The money", "spending like it was already big")),
 ("START", "8b", 0.0, 3.4, FG("02", "No home season", "")),
 ("in 2025", "8b", 0.0, 5.0, ST([("Continental Tour meets", "19"), ("Grand Slam meets", "2"), ("Diamond League meet", "1"), ("Crammed into", "15 weeks", 1)], "One summer, 2025")),
 ("START", "8c", 0.0, 3.4, FG("03", "Stars don't sell tickets", "not the way people think")),
 ("START", "8d", 0.0, 3.4, FG("04", "TV", "the leagues pay to be on")),
 ("START", "8e", 0.0, 3.4, FG("05", "The format", "")),
 ("START", "8f", 0.0, 3.4, FG("06", "No protection", "for the athletes")),
 ("START", "8g", 0.0, 3.4, FG("07", "Nobody owns the sport", "")),
 ("START", "9a", 0.0, 4.0, E(8, "Could it ever work?", "2027\u2013", "What already does")),
 ("the pre classic sold", "9a", 0.0, 4.4, ST([("Pre Classic", "50th meet, sold out"), ("Millrose Games", "since 1908")], "Still standing")),
 ("fifty years ago", "9c", 0.0, 5.4, QT("We want to make track and field the primary sport in the world; it was there once.", "Mike O'Hara", "Sports Illustrated \u00b7 1972")),
]
SFX_ = [("START", "7e", "boom", 0.28), ("START", "3k", "boom", 0.26)]
AMB_ = [("2a", "4a", "amb_crowd_old", 0.10), ("7a", "8a", "amb_stadium", 0.08)]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in B.items():
        for ph, src, ss, o in beats:
            t = PART[p] if ph == "START" else a(ph, PART[p] - 0.3) - 0.08
            S(max(0.0, t), src, ss, **dict(o))
    for ph, p, dl, dur, spec in OVS:
        t = PART[p] if ph == "START" else a(ph, PART[p] - 0.3)
        O(t + dl, dur, spec)
    for ph, p, nm, g in SFX_:
        t = PART[p] if ph == "START" else a(ph, PART[p] - 0.3)
        O(t, 0.5, ("sfx", nm, g))
    for p0, p1, nm, g in AMB_: O(PART[p0] - 0.3, PART[p1] - PART[p0], ("amb", nm, g))
