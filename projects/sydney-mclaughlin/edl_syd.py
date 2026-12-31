"""EDL for "The Dark Side Of Sydney McLaughlin" (9 Dec 2026). Shape "Her Own Footage": cold open on her crying in the car
three days after the 2021 world record, six case files (loudest one in the room -> vlog years -> 2020 -> the video ->
after the wedding -> now), every claim backed by her own uploads and her own words.
BANNED (clip review 9 Dec): dohalook 0-30 (Doha broadcast), rio_remarkable (all broadcast), cbn 0-14 & 235-250 & 95-140,
paris72 0-12 / 350-365 (World Athletics wall) / 470-575 (Diamond League), ukfresh 18-26 & 92-118, heyky race inserts,
nbfamily 10-18, rivals 0-25, itgirls 0-12. NBC/Olympic/World Athletics/DL never."""

CAR, RSG, CLR, CBN = "car_cry", "readysetgo", "clearly", "cbn"
TAGS = {CAR: "her own video · June 2021 · re-upload", RSG: "Ready Set Go podcast", CLR: "Clearly Reformed podcast", CBN: "CBN",
        "heyky": "Hey Kentucky", "rivals": "Rivals", "ukfresh": "University of Kentucky", "nbfamily": "New Balance",
        "paris72": "USATF · Journey to Paris", "venue": "Sydney McLaughlin · YouTube", "bridal": "Sydney McLaughlin · YouTube",
        "ep1": "Sydney McLaughlin · YouTube", "wrestler": "Sydney McLaughlin · YouTube", "wisdom": "Sydney McLaughlin · YouTube",
        "fanprank": "Sydney McLaughlin · YouTube", "trickshot": "Sydney McLaughlin · YouTube", "dohalook": "Sydney McLaughlin · YouTube",
        "rai_car": "Toyota · YouTube", "gst": "Grand Slam Track", "forbes": "Forbes", "itgirls": "It Girls podcast",
        "nypost": "Instagram via New York Post", "funniest": "Instagram Live · fan compilation", "rioview": "NJ.com · 2016"}
CROPS_ = {"heyky": "crop=iw*0.76:ih*0.76:iw*0.12:0", CBN: "crop=iw*0.8:ih*0.8:iw*0.2:ih*0.04",
          "nypost": "crop=iw*0.34:ih*0.6:iw*0.045:ih*0.16", "itgirls": "crop=iw*0.8:ih*0.8:iw*0.2:ih*0.2",
          "forbes": "crop=iw*0.82:ih*0.82:0:0", "funniest": "crop=ih*9/16:ih:(iw-ih*9/16)/2:0"}
VERTCROP = {"funniest", "nypost"}   # fitted over a blurred fill like her phone videos
LAND = set()
BANNED_ = {"dohalook": [(0, 31)], "rio_remarkable": [(0, 99999)], CBN: [(0, 15), (95, 141), (234, 251)],
           "paris72": [(0, 12), (348, 367), (468, 577)], "ukfresh": [(17, 27), (91, 119)], "nbfamily": [(9, 19)],
           "rivals": [(0, 26)], "itgirls": [(0, 12)], "heyky": [(20, 37), (295, 360)], "fanprank": [(298, 346)],
           "wrestler": [(95, 131)], "wisdom": [(296, 99999)], "nypost": [(68, 99999)]}

PRE_SB = (CAR, 1.81, 8.63, TAGS[CAR], dict(raw=1, subs=1, rec=1))

SM = "Sydney McLaughlin-Levrone"
SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("i aint gonna hold", "1c"), CAR, 101.16, 117.91, TAGS[CAR], dict(subs=1, rec=1)),
    (("after one year in", "3a"), "heyky", 108.43, 120.07, TAGS["heyky"], dict(subs=1, name=("Sydney McLaughlin", "freshman · University of Kentucky", "2018"))),
    (("and she aint", "4"), "wrestler", 13.49, 37.69, TAGS["wrestler"], dict(subs=1)),
    (("and she aint", "4"), "wisdom", 84.46, 95.80, TAGS["wisdom"], dict(subs=1)),
    (("and she aint", "4"), "trickshot", 26.80, 42.10, TAGS["trickshot"], dict(subs=1)),
    (("and she aint", "4"), "fanprank", 141.66, 147.96, TAGS["fanprank"], dict(subs=1)),
    (("now some people loved", "5a"), RSG, 1032.60, 1054.86, TAGS[RSG], dict(subs=1, name=(SM, "on her life before her faith", "Ready Set Go podcast"))),
    (("and thats the same year", "5c"), CBN, 172.12, 181.82, TAGS[CBN], dict(subs=1)),
    (("and i want to be clear", "7"), CLR, 1047.72, 1060.06, TAGS[CLR], dict(subs=1, name=("Andre Levrone", "her husband", "Clearly Reformed podcast"))),
    (("and i want to be clear", "7"), CLR, 1180.62, 1188.36, TAGS[CLR], dict(subs=1)),
    (("her own family", "8"), CAR, 146.44, 154.76, TAGS[CAR], dict(subs=1, rec=1)),
    (("her own family", "8"), CAR, 356.93, 377.91, TAGS[CAR], dict(subs=1, rec=1)),
    (("now think about that", "9"), CAR, 443.18, 461.60, TAGS[CAR], dict(subs=1, rec=1)),
    (("now that part", "12"), RSG, 917.04, 926.86, TAGS[RSG], dict(subs=1)),
    (("every answer go back", "13b"), RSG, 884.38, 891.66, TAGS[RSG], dict(subs=1)),
    (("and here go the part", "14a"), RSG, 814.06, 821.70, TAGS[RSG], dict(subs=1)),
    (("and here go the part", "14a"), RSG, 851.28, 854.18, TAGS[RSG], dict(subs=1)),
    (("i hear that", "15b"), CBN, 266.16, 276.98, TAGS[CBN], dict(subs=1, name=(SM, "CBN interview", "2024"))),
    (("so ima say what", "17a"), RSG, 3088.44, 3113.54, TAGS[RSG], dict(subs=1)),
    (("END", "17c"), CAR, 174.72, 181.48, TAGS[CAR], dict(raw=1, subs=1, rec=1, bw=1)),
]
SUBFIX_S = [("Andre LeVrone", "Andre Levrone"), ("Sidney", "Sydney"), ("plan a church", "plant a church"), ("Sydney McLaughlin", "Sydney McLaughlin")]
for sb in SB_LIST:
    if len(sb) > 5 and sb[5].get("subs"): sb[5]["subfix"] = SUBFIX_S

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
BEATS = {
    "1a": [("START", CAR, 60.0, dict(rec=1)), ("three days", CAR, 66.0, dict(rec=1, punch=0.2))],
    "1b": [("she just did what", "paris72", 600.0, SL), ("and here she go", CAR, 120.0, dict(rec=1))],
    "1c": [("i aint gonna hold", "ep1", 20.0, BW), ("but i went back", "heyky", 45.0, {}), ("the old videos", "wrestler", 16.0, {}),
           ("the interviews", "rivals", 33.0, {}), ("and something aint right", CAR, 200.0, dict(rec=1, slow=0.6, bw=1))],
    "2a": [("cause this the same", "rai_car", 309.0, {})],
    "2b": [("she made the olympic", "rioview", 20.0, {}), ("and she aint act", "rivals", 94.0, {}), ("she was talking laughing", "rai_car", 361.0, {}),
           ("and the whole sport", "nbfamily", 34.0, {})],
    "3a": [("after one year in", "ukfresh", 37.0, {}), ("she went pro", "nbfamily", 90.0, {}), ("she had a whole youtube", "ep1", 29.0, {}),
           ("vlogs", "ep1", 59.0, {})],
    "3b": [("she dressed up like", "wrestler", 160.0, {}), ("she let the camera", "wisdom", 110.0, {}), ("she pranked her fans", "fanprank", 253.0, {}),
           ("she was hitting trick", "trickshot", 175.0, {}), ("she was on instagram", "funniest", 230.0, {})],
    "4":  [("and she aint", "itgirls", 2223.0, {}), ("she said it herself", RSG, 1030.0, {})],
    "5a": [("now some people loved", "rai_car", 464.0, {}), ("she was polarizing", "wrestler", 32.0, {}), ("but you knew who", "ep1", 167.0, {})],
    "5b": [("then 2020 hit", "paris72", 198.0, BW), ("she done lost", "dohalook", 58.0, {}), ("she move out to", "paris72", 79.0, {}),
           ("she living by herself", "wisdom", 220.0, BW), ("and everything shut down", "paris72", 600.0, BWS)],
    "5c": [("she said thats when", CBN, 85.0, {}), ("and thats the same year", "funniest", 57.0, {})],
    "6":  [("his name andre", "paris72", 119.0, {}), ("ex nfl player", CLR, 1150.0, {}), ("they aint meet at no party", "venue", 47.0, {}),
           ("he messaged her", CLR, 1053.0, {}), ("then they started doing", CLR, 1160.0, {}), ("here go him", CLR, 1045.0, {})],
    "7":  [("and i want to be clear", "bridal", 102.0, {}), ("thats between them", "venue", 236.0, {}), ("but look at what", CAR, 300.0, dict(rec=1, bw=1)),
           ("june 2021", "paris72", 650.0, LB), ("and three days later", CAR, 101.0, dict(rec=1))],
    "8":  [("her own family", CAR, 380.0, dict(rec=1, bw=1)), ("thats what she said", CAR, 420.0, dict(rec=1)), ("and in that same video", CAR, 430.0, dict(rec=1, punch=0.4))],
    "9":  [("now think about that", RSG, 1035.0, BW), ("now it make her sick", CAR, 470.0, dict(rec=1, bw=1)), ("five weeks later", "nypost", 10.0, {}),
           ("and that same month", "nypost", 2.0, {}), ("and by may of", "bridal", 646.0, {}), ("she was 22 years", "venue", 710.0, SL)],
    "10": [("and it wasnt everybodys", "venue", 757.0, SL), ("in her own book", CBN, 286.0, {}), ("cause she was so young", "venue", 899.0, BWS)],
    "11": [("and after the wedding", "bridal", 442.0, {}), ("watch what happened", "ep1", 177.0, BW), ("before she was posting", "trickshot", 306.0, {}),
           ("after a couple travel", "paris72", 238.0, {}), ("and then basically nothing", "paris72", 753.0, BWS),
           ("the instagram lives", "funniest", 230.0, BW), ("and she told the story", RSG, 915.0, {})],
    "12": [("but listen to how", RSG, 880.0, {})],
    "13b": [("every answer go back", "forbes", 711.0, BW), ("the girl who used to clown", "wisdom", 252.0, {}), ("now sit there like", "forbes", 1220.0, {}),
            ("she even said it", RSG, 812.0, {})],
    "14a": [("and here go the part", "gst", 10.0, {}), ("cause on the track", "paris72", 436.0, {}), ("she got faster", "gst", 30.0, SL)],
    "14b": [("50 68", "gst", 40.0, {}), ("then she move up", "paris72", 278.0, {}), ("and run 47 78", "gst", 50.0, SL), ("whatever going on", "paris72", 700.0, BWS)],
    "15a": [("now to be fair", CBN, 187.0, {}), ("she say back then", CBN, 160.0, {})],
    "15b": [("i hear that", "venue", 905.0, {}), ("but peace dont", "forbes", 1650.0, BW), ("barely cracking a smile", "forbes", 203.0, BWS)],
    "16": [("and now she a mom", "venue", 662.0, SL), ("her husband in ministry", "paris72", 125.0, {}), ("and she says she", "paris72", 740.0, BWS)],
    "17a": [("so ima say", CAR, 500.0, dict(rec=1, bw=1)), ("i aint saying nobody", "bridal", 650.0, BW)],
    "17b": [("i dont know what go on", "venue", 920.0, BW), ("but the girl who used to vlog", "ep1", 20.0, {}), ("and talk to her fans", "funniest", 60.0, {}),
            ("every night", "wrestler", 305.0, SL)],
    "17c": [("and the last time", CAR, 104.0, dict(rec=1, bw=1)), ("and a year later", "bridal", 510.0, BW), ("and we aint seen", "ep1", 187.0, BWS)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    for p, beats in BEATS.items():
        for ph, src, ss, o in beats:
            t = 0.0 if ph == "START" else a(ph, PART[p] - 0.6) - 0.12
            o = dict(o)
            S(t, src, ss, crop=o.pop("crop", CROPS_.get(src)), **o)
    CH = lambda ph, p, num, ttl, sub, yr: O(a(ph, PART[p] - 0.6) + 0.02, 3.2, ("chapter", num, ttl, sub, yr))
    CH("cause this the same", "2a", "01", "The Loudest One", "Union Catholic · Kentucky · 2016 – 2018", 2016.6)
    CH("after one year in", "3a", "02", "The Vlog Years", "YouTube · weekly uploads · 2019 – 2020", 2019.4)
    CH("then 2020 hit", "5b", "03", "Lockdown", "Los Angeles · 2020", 2020.3)
    CH("and i want to be clear", "7", "04", "The Video", "Three days after the world record · 2021", 2021.5)
    CH("and after the wedding", "11", "05", "After The Wedding", "May 5, 2022 – today", 2022.35)
    CH("and now she a mom", "16", "06", "Now", "2026", 2026.5)
    t = a("16 years old", PART["2b"] - 0.5); number(t, 3.0, "16", "years old · Rio 2016 Olympic team", "still in high school")
    t = a("june 2021", PART["7"] - 0.5); date(t, 3.0, "June 27, 2021", "U.S. Olympic Trials · Eugene")
    t = a("51 90", PART["7"] - 0.5); number(t, 3.2, "51.90", "400m hurdles · world record", "first woman under 52")
    t = a("five weeks later", PART["9"] - 0.5); date(t, 3.4, "August 2021", "Olympic gold · engaged to Andre Levrone")
    t = a("and by may of", PART["9"] - 0.5); date(t, 3.6, "May 5, 2022", "Married · age 22")
    t = a("cause she was so young", PART["10"] - 0.5)
    quote(t - 0.6, 6.2, "Andre and I had to work extra hard to show them how committed we were to each other.", "Far Beyond Gold · 2024")
    t = a("one upload in three", PART["11"] - 0.5); title(t, 3.6, "YouTube · since July 2023", "1 upload in 3 years")
    t = a("50 68", PART["14b"] - 0.5); number(t, 1.6, "50.68", "400m hurdles · world record", "July 2022")
    t = a("50 37", PART["14b"] - 0.5); number(t, 2.4, "50.37", "400m hurdles · world record · Olympic gold", "August 2024")
    t = a("and run 47 78", PART["14b"] - 0.5); number(t + 0.3, 3.4, "47.78", "400m · 2nd fastest woman ever", "September 2025")
    t = a("baby girl savannah", PART["16"] - 0.5); date(t, 3.4, "July 12, 2026", "Savannah Michelle Levrone")
    SFX(a("and three days later", PART["7"] - 0.5) - 0.2, "boom", 0.30)
    AMB(PART["5b"], PART["5c"], "wind", 0.10)
