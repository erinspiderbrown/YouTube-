"""EDL for the Roy "Robot" Martin video (8 Dec 2026). Shape "The Baton": the 200m high school record as a relay
(Roy 1985 -> Lyles 2016 -> Taylor 2026). Cold open on Roy (Fox 4, 2024): "that was my history, my history is gone."
Footage: ABC 1984 Olympic Trials re-upload (comp, 900-1240 s) + home VHS of Roosevelt meets (comp 0-260 s);
Dallas ISD HOF 2019 (photos + interview), National HS HOF 2019 (hof), TTFCA HOF 2013 (Coach James), Fox 4 KDFW 2024,
CBS Texas (Michael Johnson at Skyline), fan videos (Lyles 2016 Trials, Tate Taylor), LA Times / public-domain photos.
BANNED in comp/tnf: 269-900 s (CBS 1986 NCAA broadcast) and 1240 s+ (1984 100m, NBC 1988, Seoul NBC)."""

ABC, HOF, DISD, FOX, TTF = "comp", "hof", "disd", "fox4", "ttfca"
MJ, LYL, TAY, TAYR, RHS, HOLD = "mj_skyline", "lyles_fan", "taylor_fan", "taylor_reg", "roosevelt", "hold"
LEW, LEW2, JJK, HAY = "ph_lewis", "ph_lewis2", "ph_jjk", "ph_hayes"
TAGS = {ABC: "ABC Sports · 1984 U.S. Olympic Trials, Los Angeles", HOF: "National High School Track & Field Hall of Fame · 2019",
        DISD: "Dallas ISD Athletic Hall of Fame · 2019", FOX: "Fox 4 KDFW Dallas · June 2024", TTF: "TTFCA Hall of Fame induction · 2013",
        MJ: "CBS Texas", LYL: "fan video · 2016 U.S. Olympic Trials", TAY: "fan video · Texas Track Dad", TAYR: "fan video · ATHLETE2M",
        RHS: "Roosevelt High School, Dallas", HOLD: "",
        LEW: "Joe Kennedy, Los Angeles Times · CC BY 4.0", LEW2: "Joe Kennedy, Los Angeles Times · CC BY 4.0",
        JJK: "Steve Dykes, Los Angeles Times · CC BY 4.0", HAY: "Bob Hayes, 1964 · public domain"}
VHS = "home video · Roosevelt High meets, 1984-85"
PHOTO = "crop=iw*0.62:ih:iw*0.19:0"   # Dallas ISD photos sit inside black side bars
CROPS_ = {DISD: PHOTO, TAY: "crop=iw*0.66:ih*0.66:iw*0.17:ih*0.34"}   # taylor_fan: cut the burned-in "20.05" caption
HOFCROP = "crop=1600:900:160:0"   # hof interviews: cut the burned-in lower thirds
LAND = set()

# cold open: Roy, Fox 4 2024
PRE_SB = (FOX, 35.6, 39.95, TAGS[FOX], dict(raw=1, subs=1, name=("Roy Martin", "1985 national record holder", "Fox 4 · June 2024")))

RM = "Roy “Robot” Martin"
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("and it aint start", "3"), ABC, 1074.5, 1094.95, TAGS[ABC], dict(raw=1, subs=1)),                       # "take a look at lane two ... he's a high schooler"
    (("and the name", "4"), HOF, 7.86, 24.04, TAGS[HOF], dict(subs=1, crop=HOFCROP, name=(RM, "Roosevelt High School, class of 1985", ""))),
    (("robot", "5a"), HOF, 24.68, 44.94, TAGS[HOF], dict(subs=1, crop=HOFCROP, name=("Olanders Johnson", "classmate · gave him the name", ""))),
    (("his teammates say", "7"), HOLD, 0.0, 6.0, "", dict(raw=1, vsrc=MJ, vss=24.5, bw=1,
        quote="You knew first place was gone. You tried to beat out the other guys for second.", who="Michael Johnson, Skyline High School")),
    (("now here go", "8"), HOF, 90.24, 115.82, TAGS[HOF], dict(subs=1, crop=HOFCROP, name=("Aaron Wallace", "Roosevelt teammate · 9 NFL seasons, Raiders", ""))),
    (("he finished 4th", "9a"), ABC, 1121.3, 1156.45, TAGS[ABC], dict(raw=1, subs=1)),               # the final, live
    (("he finished 4th", "9a"), ABC, 1195.35, 1205.85, TAGS[ABC], dict(raw=1, subs=1)),               # replay: "Jefferson just out-kicks him"
    (("the colleges was", "11a"), HOLD, 0.0, 6.5, "", dict(raw=1, vsrc=DISD, vss=72.0, bw=1,
        quote="There has never been one like him in high school. Carl Lewis, Michael Johnson, nobody.", who="Earnest James, Roosevelt coach · Dallas Morning News")),
    (("the colleges was", "11a"), TTF, 1016.8, 1034.7, TAGS[TTF], dict(raw=1, subs=1, name=("Earnest James", "Roosevelt High School coach", "2013"))),
    (("but roy aint fold", "14a"), DISD, 70.1, 83.75, TAGS[DISD], dict(raw=1, subs=1, crop="", name=(RM, "on Coach James", "2019"))),
    (("then in 2024", "19"), DISD, 111.3, 138.85, TAGS[DISD], dict(raw=1, subs=1, crop="")),
    (("think about that", "20"), FOX, 87.45, 101.6, TAGS[FOX], dict(raw=1, subs=1, name=("Roy Martin", "his storage unit, Dallas", "June 2024"))),
    (("think about that", "20"), FOX, 133.2, 139.55, TAGS[FOX], dict(raw=1, subs=1)),
    (("and ima keep it", "20b"), FOX, 147.8, 151.95, TAGS[FOX], dict(raw=1, subs=1)),
    (("and ima keep it", "20b"), FOX, 155.15, 161.5, TAGS[FOX], dict(raw=1, subs=1)),
    (("END", "21b"), ABC, 1074.5, 1076.85, TAGS[ABC], dict(raw=1, subs=1, bw=1)),                   # bookend: "you see Roy Martin Jr."
]
SUBFIX_R = [("Rod Martin", "Roy Martin"), ("Coach Aang", "Coach James"), ("hit my story", "hit my storage"), ("No courses left.", "No questions asked."),
            ("some I just took it", "somebody just took it"), ("Swin", "Swinton"), ("Myricks", "Myricks"), ("Quow", "Quow")]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = SUBFIX_R
PRE_SB[4]["subfix"] = SUBFIX_R

V = dict(tag=VHS); VB = dict(tag=VHS, bw=1); BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6)
DF = dict(full=1)
BEATS = {
    "1a": [("START", LYL, 9.0, {}), ("then a tate taylor", TAYR, 26.0, {}), ("you had roy martin", DISD, 29.0, {})],
    "1b": [("thats the order", DISD, 33.0, BW), ("tate taylor ran", TAY, 50.0, {}), ("noah lyles went on", LYL, 13.5, SL),
           ("but the man who held", DISD, 23.0, BW), ("most people never", FOX, 44.0, BWS)],
    "1c": [("and this story hit", RHS, 180.0, {})],
    "2a": [("1985 dallas texas", ABC, 162.0, V), ("a senior from roosevelt", ABC, 174.0, V), ("and that record sat", ABC, 238.0, V)],
    "2b": [("31", DISD, 16.0, BW), ("michael johnson came", MJ, 27.0, {}), ("a whole generation", ABC, 66.0, VB), ("till noah lyles in", LYL, 10.0, {})],
    "3":  [("and it aint start", ABC, 18.0, V), ("roy said he found", HOF, 45.0, {}), ("the school police came", ABC, 36.0, V),
           ("next thing you know", HOF, 66.0, SL)],
    "4":  [("and the name", DISD, 95.0, {}), ("that came from a girl", HOF, 90.0, {})],
    "5a": [("robot", ABC, 1086.0, SL), ("straight up and down", DISD, 79.0, BW), ("still aint nobody", ABC, 180.0, V),
           ("he won the state title", ABC, 222.0, V), ("as a junior he ran", DISD, 33.0, {})],
    "5b": [("track and field news", DISD, 111.0, {}), ("the next year they", DISD, 29.0, {}), ("first one ever to win", DISD, 42.0, {})],
    "6":  [("and you gotta understand", ABC, 1060.0, {}), ("michael johnson ran in", MJ, 20.5, {}), ("the same michael johnson", MJ, 52.0, {}),
           ("in high school he could", ABC, 1086.0, SL), ("not one time", DISD, 53.0, {})],
    "7":  [("his teammates say", DISD, 68.0, {}), ("the stadium was packed", ABC, 48.0, VB)],
    "8":  [("now here go", ABC, 912.0, {}), ("summer of 1984", ABC, 929.0, {}), ("hes 17 years old", DISD, 104.0, {}),
           ("grown men carl lewis", LEW, 0.0, {}), ("top 3 go to the", ABC, 1100.0, {})],
    "9a": [("he finished 4th", ABC, 1196.0, BWS), ("thats a high school kid", ABC, 1150.0, BWS)],
    "9b": [("think about that", ABC, 1086.0, BWS), ("if he leaned one", ABC, 1060.0, SL)],
    "10a": [("so he go back", ABC, 140.0, V), ("may 1985", ABC, 222.0, V), ("people in the stands", ABC, 48.0, VB), ("and he run 20", ABC, 236.0, V)],
    "10b": [("same year he ran", ABC, 162.0, V), ("his coach ernest james", DISD, 72.0, {})],
    "11a": [("the colleges was", DISD, 107.5, {}), ("he stayed home and", ABC, 6.0, V), ("and one of the coaches", DISD, 111.0, {})],
    "11b": [("bob hayes the fastest", HAY, 0.0, {})],
    "12": [("and his freshman year", DISD, 107.5, BW), ("at nationals the whole", DISD, 98.0, {}), ("and roy ran a", DISD, 131.0, {}),
           ("they ended up winning", DISD, 53.0, {})],
    "13a": [("then it all started", DISD, 140.0, BW), ("one year later 1987", DISD, 107.5, BWS), ("just like that the", HOF, 90.0, BW)],
    "13b": [("i really feel like", ABC, 140.0, VB), ("these kids was 18", DISD, 49.0, BW)],
    "14a": [("but roy aint fold", DISD, 127.0, {}), ("and moved in with", JJK, 0.0, {})],
    "14b": [("one of the best coaches", JJK, 4.0, {}), ("and he living in", DISD, 127.0, {}), ("comeback mode", DISD, 140.0, {})],
    "15": [("1988 olympic trials", DISD, 131.0, {}), ("same race that broke", ABC, 1196.0, BWS), ("and this time he ran", DISD, 98.0, {}),
           ("joe deloach and carl", LEW2, 0.0, {}), ("he made it", DISD, 136.5, {}), ("roy martin was an", DISD, 123.5, {})],
    "16": [("at the olympics he", DISD, 131.0, SL), ("sixth in his heat", DISD, 140.0, BW), ("and not long after", FOX, 65.0, BW)],
    "17": [("21", FOX, 55.0, BW), ("thats younger than most", LYL, 13.0, BWS), ("and the man that ran", FOX, 131.0, {}),
           ("days on the highway", DISD, 140.0, BWS)],
    "18a": [("now dont go get", FOX, 113.0, {}), ("he came back and", DISD, 3.0, SL), ("started his own track", ABC, 140.0, V)],
    "18b": [("texas put him in", TTF, 1062.0, {}), ("and in 2019 he", HOF, 0.5, {}), ("thats his flowers", DISD, 10.0, dict(crop="crop=iw:ih*0.8:0:0"))],
    "19": [("then in 2024", FOX, 109.0, {}), ("he kept all his", FOX, 102.0, {}), ("every medal", FOX, 73.0, {}),
           ("every trophy", FOX, 44.0, {}), ("all of it", FOX, 128.0, {}), ("gone", FOX, 145.0, BW)],
    "20": [("think about that", FOX, 138.0, BW), ("the man that held", DISD, 29.0, BW), ("and all he asking", FOX, 131.0, SL)],
    "20b": [("and ima keep it", RHS, 180.0, {}), ("in 2017", RHS, 186.0, {}), ("i walked into that", RHS, 192.0, SL)],
    "20c": [("same school he ran", ABC, 174.0, V), ("and thats where my", ABC, 222.0, V), ("right there where his", ABC, 240.0, V)],
    "21a": [("so when you see tate", TAYR, 28.0, {}), ("noah lyles breaking", LYL, 12.0, {}), ("i just want you", DISD, 29.0, {})],
    "21b": [("the kid from roosevelt", ABC, 174.0, V), ("the one they called", DISD, 95.0, {}), ("his name roy martin", ABC, 1086.0, BWS)],
}

RECORD = [("1985", "Roy Martin", "20.13", "Roosevelt High School, Dallas · stood 31 years", 1),
          ("2016", "Noah Lyles", "20.09", "T.C. Williams High School, Virginia", 0),
          ("2026", "Tate Taylor", "19.75", "", 0)]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for ph, src, ss, o in beats:
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    CH = lambda ph, p, leg, ttl, sub: O(a(ph, PART[p] - 0.6) + 0.02, 3.0, ("chapter", leg, ttl, sub))
    CH("and it aint start", "3", "Leg 1", "The Robot", "Roosevelt High School · Dallas")
    CH("now here go", "8", "Leg 2", "Los Angeles, 1984", "U.S. Olympic Trials")
    CH("the colleges was", "11a", "Leg 3", "SMU", "1985 – 1987")
    CH("but roy aint fold", "14a", "Leg 4", "The Comeback", "Long Beach · Indianapolis · 1988")
    CH("then in 2024", "19", "Leg 5", "The Storage Unit", "Dallas · June 2024")
    t = a("thats the order", PART["1b"] - 0.5); O(t, 6.2, ("ledger", RECORD))
    t = a("tate taylor ran", PART["1b"] - 0.5); number(t + 0.6, 3.2, "19.75", "Tate Taylor · 200m", "2026")
    t = a("ran 20 .13", PART["2a"] - 0.5); number(t, 3.4, "20.13", "National high school record · 200m", "Roy Martin · Roosevelt High School · 1985")
    t = a("31", PART["2b"] - 0.5); number(t - 0.2, 2.8, "31", "years the record stood", "1985 – 2016")
    t = a("ran 20 .28", PART["5a"] - 0.5); number(t, 3.2, "20.28", "200m as a high school junior", "#2 high school time ever, 1984")
    t = a("track and field news", PART["5b"] - 0.5); title(t, 4.2, "Track & Field News", "High school athlete of the year · 1984 and 1985")
    t = a("michael johnson ran in", PART["6"] - 0.5); title(t + 0.4, 3.4, "Skyline High School · Dallas", "Michael Johnson")
    t = a("summer of 1984", PART["8"] - 0.5); date(t, 4.0, "June 1984", "U.S. Olympic Trials · Los Angeles Coliseum")
    t = a("he finished 4th", PART["9a"] - 0.5); number(t, 3.4, "4th", "1984 Olympic Trials · 200m final", "top 3 made the team · age 17")
    t = a("may 1985", PART["10a"] - 0.5); date(t, 3.6, "May 1985", "UIL state meet · Austin")
    t = a("and he run 20", PART["10a"] - 0.5); number(t + 0.4, 3.4, "20.13", "National high school record · 200m", "May 1985")
    t = a("ran 10 .18", PART["10b"] - 0.5); number(t, 3.0, "10.18", "100m · fastest high schooler in the country", "1985")
    t = a("better than bob hayes", PART["11a"] - 0.5); quote(t - 2.4, 4.4, "The greatest pure sprinter I've ever seen ... better than Bob Hayes.", "SMU coach · New York Times, May 1985")
    t = a("ran a 43", PART["12"] - 0.5); number(t, 3.2, "43.5", "4x400 relay leg · SMU", "1986 NCAA Championships")
    t = a("by one point", PART["12"] - 0.5); title(t - 0.6, 3.4, "1986 NCAA Championships", "SMU wins the team title by 1 point")
    t = a("one year later 1987", PART["13a"] - 0.5); date(t + 0.6, 3.4, "1987", "Out of SMU")
    t = a("and moved in with", PART["14a"] - 0.5); title(t + 0.5, 3.6, "Long Beach, California", "Bob Kersee & Jackie Joyner-Kersee")
    t = a("1988 olympic trials", PART["15"] - 0.5); date(t, 3.4, "July 1988", "U.S. Olympic Trials · Indianapolis")
    t = a("ran 2005", PART["15"] - 0.5); number(t, 3.4, "20.05", "3rd · 1988 Olympic Trials · 200m", "behind Joe DeLoach and Carl Lewis")
    t = a("at the olympics he", PART["16"] - 0.5); title(t, 3.6, "Seoul, 1988", "200m semifinal · 6th in his heat")
    t = a("21 years old", PART["16"] - 0.5); number(t, 3.0, "21", "years old", "walked away from the sport")
    t = a("long haul truck driver", PART["17"] - 0.5); title(t - 0.4, 3.6, "After the track", "Long-haul truck driver")
    t = a("paul quinn college", PART["18a"] - 0.5); title(t - 0.3, 3.4, "Dallas", "Coach · Paul Quinn College")
    t = a("texas put him in", PART["18b"] - 0.5); title(t, 3.2, "2013", "Texas Track & Field Coaches Hall of Fame")
    t = a("and in 2019 he", PART["18b"] - 0.5); title(t, 3.4, "2019", "National High School Track & Field Hall of Fame")
    t = a("then in 2024", PART["19"] - 0.5); date(t + 3.2, 3.4, "June 2024", "Public Storage · Dallas")
    t = a("in 2017", PART["20b"] - 0.5); date(t, 4.0, "2017", "Dallas Roosevelt High School · freshman year")
    t = a("i just want you", PART["21a"] - 0.5); O(t, 6.0, ("ledger", RECORD))
    SFX(a("he finished 4th", PART["9a"] - 0.5) - 0.1, "boom", 0.34)
    SFX(a("long haul truck driver", PART["17"] - 0.5) - 0.6, "truck", 0.30)
    SFX(a("every medal", PART["19"] - 0.5), "door", 0.30)
    AMB(PART["7"], PART["8"], "stadium", 0.14)
    AMB(PART["10a"], PART["10b"], "crowd_roar", 0.10)
    AMB(PART["17"], PART["18a"], "wind", 0.10)
