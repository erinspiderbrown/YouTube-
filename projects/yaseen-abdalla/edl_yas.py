"""EDL for the Yaseen Abdalla video (4 Dec 2026): "He's Not The American Record Holder".
Identity: tools/passport.py (TWO PASSPORTS). VO: clone (A3b), accent-gated, vo_yas.mp3. Score Y1-Y4.
Footage: his own YouTube vlogs (Paris 2024, Valencia half, treadmill, career), podcasts (Running Effect, Inside Success,
Hogs+, Ready Set Go), Stride Report, TRACK All-Access, fan videos of the Valencia course. No Olympic broadcast, no NBC,
no Diamond League, no FloTrack/MileSplit/RunnerSpace, no NCAA/ESPN TV. In the Paris vlog, the stadium shots are his own
phone footage from the stands (no venue screens)."""

TAGS = {
    "hP_Q28tLq28": "The Running Effect Podcast · Nov 2026", "PBZijFdgKd4": "Inside Success · Nov 2026",
    "3pQcATGfrnU": "Hogs+ · 2024", "epBkaunZPC8": "Yaseen Abdalla · YouTube, Oct 2026",
    "pKR3eok7Ge8": "Yaseen Abdalla · YouTube, Valencia 2026", "cq3EE3E92mk": "Yaseen Abdalla · YouTube, Paris 2024",
    "4vAyabTBawo": "Yaseen Abdalla · YouTube, Oct 2026", "ffwI5E5BO4w": "Yaseen Abdalla · YouTube",
    "uQ_GFGDU4No": "TRACK: All-Access · Dec 2026", "kH2yHO3dU6s": "The Stride Report · NCAA XC 2024",
    "E6sA5B9moL8": "Valencia Half 2026 · StillVista", "Me0qymjd8M8": "Valencia Half 2026 · fan video, US Expat in Spain",
    "xIu7Q3XOe-A": "Yaseen Abdalla · YouTube Shorts", "ydocv8yRbE": "Ready Set Go podcast · 2025",
    "SXxvW4xyV04": "Fitzroy Dunkley · YouTube, 2023",
}
CAP = "crop=iw:ih*0.85:0:0"          # burned-in captions at the bottom of his vlogs
CROPS_ = {"pKR3eok7Ge8": CAP, "epBkaunZPC8": CAP, "ffwI5E5BO4w": "crop=iw*0.8:ih*0.8:iw*0.06:0",
          "uQ_GFGDU4No": "crop=iw:ih*0.74:0:0", "4vAyabTBawo": "crop=iw:ih*0.8:0:0", "cq3EE3E92mk": "crop=iw:ih*0.88:0:0"}

RE = "hP_Q28tLq28"
PRE_SB = (RE, 2040.08, 2050.84, TAGS[RE],
          dict(subs=1, name=("Yaseen Abdalla", "runs for Sudan · born in the U.S.", "The Running Effect Podcast, Nov 2026")))

SB_LIST = [  # ((insert before phrase, part), src, a, b, credit[, opts])
    (("and peep how he got", 3), RE, 2259.96, 2264.58, TAGS[RE], dict(subs=1)),
    (("so he got the passport", 4), "PBZijFdgKd4", 2522.40, 2542.98, TAGS["PBZijFdgKd4"],
     dict(raw=1, subs=1, name=("Yaseen Abdalla", "on his Sudanese citizenship", "Inside Success, Nov 2026"))),
    (("so he got the passport", 4), "3pQcATGfrnU", 1325.67, 1335.45, TAGS["3pQcATGfrnU"], dict(raw=1, subs=1)),
    (("59 12 8th place", 5), "pKR3eok7Ge8", 671.29, 675.6, TAGS["pKR3eok7Ge8"], dict(raw=1, subs=1, crop=CAP,
     name=("Yaseen Abdalla", "on the last kilometre of the Valencia half", "his YouTube channel, Dec 2026"))),
    (("59 12 8th place", 5), "pKR3eok7Ge8", 683.55, 688.2, TAGS["pKR3eok7Ge8"], dict(raw=1, subs=1, crop=CAP)),
    (("nah", 6), "epBkaunZPC8", 19.95, 28.1, TAGS["epBkaunZPC8"], dict(raw=1, subs=1, crop=CAP,
     name=("Yaseen Abdalla", "two days after his 59:12", "his YouTube channel, Oct 2026"))),
    (("isama singa grew up", 7), "ydocv8yRbE", 595.74, 603.02, TAGS["ydocv8yRbE"],
     dict(subs=1, subfix=[("a Holloway", "Holloway")], name=("Joseph Fahnbulleh", "born in the U.S. · runs for Liberia", "Ready Set Go podcast, 2025"))),
    (("isama singa grew up", 7), "ydocv8yRbE", 639.94, 648.0, TAGS["ydocv8yRbE"], dict(subs=1)),
    (("adeja hodge grew up", 7), "SXxvW4xyV04", 120.28, 126.24, TAGS["SXxvW4xyV04"],
     dict(subs=1, name=("Issam Asinga", "raised in the U.S. · runs for Suriname", "Fitzroy Dunkley, 2023"))),
    (("thats not how that work", 7), RE, 2223.15, 2227.12, TAGS[RE], dict(raw=1, subs=1)),
    (("and he aint talking small", 8), RE, 2128.1, 2133.3, TAGS[RE], dict(subs=1)),
    (("and the field is stacked", 8), RE, 2146.75, 2160.02, TAGS[RE], dict(raw=1, subs=1)),
]

BW = dict(bw=1)
P, CQ, TM, TR, VL, ST, FW, CA = "pKR3eok7Ge8", "cq3EE3E92mk", "4vAyabTBawo", "uQ_GFGDU4No", "E6sA5B9moL8", "kH2yHO3dU6s", "ffwI5E5BO4w", "PBZijFdgKd4"
BEATS = {  # part: [(phrase, src, ss, opts)] — each shot runs until the next beat
    1: [("this you seen", CQ, 602.0, {}), ("sitting right there", "epBkaunZPC8", 300.0, {}),
        ("every time his ass", P, 499.0, {}), ("he running for sudan", CQ, 834.6, dict(slow=0.5)),
        ("and i aint gonna hold you", RE, 2000.0, {}), ("you cant be african", CQ, 604.0, BW),
        ("american in the bio", TM, 307.0, {}), ("so im gonna break down", TR, 139.0, {}),
        ("what he finna do", VL, 341.0, {}), ("about to run a marathon", VL, 262.0, {})],
    2: [("born and raised right here", TM, 441.0, {}), ("austin texas", TR, 418.0, {}),
        ("his mama and daddy", "3pQcATGfrnU", 362.0, {}), ("and he was not no prodigy", FW, 27.0, {}),
        ("he aint even start", FW, 968.0, {}), ("as a sophomore", FW, 974.0, {}),
        ("but he kept working", FW, 900.0, {}), ("ended up running in college", ST, 2.0, {}),
        ("he was on a distance medley", FW, 1108.0, {}), ("fourth at cross country", ST, 30.0, {}),
        ("for the most part", ST, 62.0, BW), ("good enough to be in the race", TR, 232.0, {})],
    3: [("now here go", RE, 2090.0, BW), ("late 2021", CQ, 602.0, {}),
        ("real honest", CA, 2470.0, {}), ("nowhere near the team usa", TM, 467.0, BW),
        ("running for sudan gave him", CQ, 308.0, {})],
    4: [("so he got the passport", CQ, 834.6, dict(slow=0.5)), ("he went to worlds in 2022", CQ, 220.0, {}),
        ("he ran the olympic marathon", CQ, 132.0, {}), ("then worlds the next year", TR, 511.0, {}),
        ("so when america", TM, 441.0, BW), ("and he wore that sudan", CQ, 572.0, {}),
        ("then october 25th", P, 203.0, {}), ("go out with the", "Me0qymjd8M8", 2.0, {}),
        ("and he hang", P, 499.0, {})],
    5: [("59 12 8th place", P, 536.0, {}), ("seven dudes beat him", P, 573.0, {}), ("12 dudes broke the hour", VL, 300.0, {}), ("next to the africans", P, 560.0, BW),
        ("the american record is", TM, 280.0, {}), ("so yeah on the clock", P, 610.0, {}),
        ("thats the only thing he got", P, 620.0, {}), ("but usatf got a rule", TM, 307.0, BW), ("to set an american", TM, 441.0, BW),
        ("aint eligible because", CQ, 834.6, dict(slow=0.5)), ("and he know that rule", RE, 2050.0, {}),
        ("he put half marathon", "epBkaunZPC8", 300.0, {}), ("and listen to how", "epBkaunZPC8", 330.0, {})],
    6: [("nah", RE, 2100.0, BW), ("they say the record", TR, 697.0, {}),
        ("and look", CQ, 396.0, {}), ("joseph famboulet", "ydocv8yRbE", 600.0, {}),
        ("born in the states", "ydocv8yRbE", 700.0, {}), ("he made olympic finals", CQ, 367.0, {}),
        ("listen to him", "ydocv8yRbE", 585.0, {})],
    7: [("isama singa grew up", "SXxvW4xyV04", 30.0, {}), ("and he chose his daddy", "SXxvW4xyV04", 200.0, {}),
        ("adeja hodge grew up", CQ, 396.0, BW), ("none of them out here", CQ, 426.0, {}),
        ("they picked the flag", CQ, 833.0, {}), ("you seen pick sudan", CQ, 604.0, {}),
        ("and now that his ass", TM, 307.0, {}), ("thats not how that work", RE, 2230.0, BW),
        ("you chose to be african", CQ, 834.6, dict(slow=0.5)), ("so be african", CQ, 866.0, {}),
        ("run for sudan and own it", P, 536.0, {}), ("stop larking", "xIu7Q3XOe-A", 30.0, {})],
    8: [("now sunday morning", VL, 341.0, {}), ("bib 97", VL, 20.0, {}),
        ("and he aint talking small", RE, 2140.0, {}), ("he even said", RE, 2180.0, {}),
        ("and the field is stacked", VL, 262.0, {}), ("three more dudes", VL, 300.0, {}),
        ("two of the big names", VL, 381.0, {}), ("but that front pack", "Me0qymjd8M8", 12.0, {})],
    9: [("so where he really at", TR, 139.0, {}), ("on paper", P, 610.0, {}),
        ("but you seen two marathons", CQ, 572.0, BW), ("he trained a lot", TM, 280.0, {}),
        ("one of his big treadmill", TM, 467.0, {}), ("people asking questions", TM, 494.0, BW),
        ("marathon dont care", VL, 541.0, {}), ("joshua chapter guy", VL, 1022.0, {}),
        ("honestly i think", RE, 2200.0, {}), ("he aint top 10", VL, 381.0, {}),
        ("and even if he do", TM, 441.0, BW)],
    10: [("so is you seeing gonna", RE, 2262.0, {}), ("or is valencia", VL, 341.0, {}),
         ("whatever he run", CQ, 834.6, dict(slow=0.5)), ("tell me what time", P, 1053.0, {})],
}


def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    for p, beats in BEATS.items():
        for i, (ph, src, ss, o) in enumerate(beats):
            t = 0.0 if (p == 1 and i == 0) else a(ph, PART[p] - 0.5) - 0.12
            o = dict(o)
            if i == 0 and p > 1: o.setdefault("tr", "leak")
            S(t, src, ss, crop=CROPS_.get(src), **o)
    for p, nm in ((2, "Born in Texas"), (4, "The Sudan Jersey"), (6, "Pick a Flag"), (8, "Sunday in Valencia")):
        chapter(PART[p] + 0.2, f"{p // 2:02d}", nm)
    # 1
    O(a("sitting right there", PART[1]) - 0.4, 5.2, ("bio", "@yaseenaabdalla", "Half Marathon American Record (59:12)", "DM \"READY\" for 1:1 Coaching"))
    O(a("he running for sudan", PART[1]) - 0.2, 2.8, ("stamp", "Republic of the Sudan", "every race he enters"))
    O(a("you cant be african", PART[1]) - 0.2, 4.2, ("wipe", ["African on the start line.", "American in the bio."], ""))
    # 2
    O(a("austin texas", PART[2]) - 0.3, 2.8, ("title", "Born and raised in the U.S.", "Austin, Texas", "bl", "P<USAABDALLA<<YASEEN"))
    O(a("as a sophomore", PART[2]) + 0.2, 3.2, ("number", "24:42", "his 5K as a sophomore", "high school · Austin"))
    O(a("1508 by senior", PART[2] + 15) - 0.2, 2.6, ("number", "15:08", "5K by senior year"))
    O(a("ended up running in college", PART[2]) - 0.2, 4.4, ("board", "College · 3 schools", [("Texas", "Longhorns", "DMR title, NCAA indoors 2022", 0), ("Tennessee", "Volunteers", "", 0), ("Arkansas", "Razorbacks", "4th, NCAA XC 2024", 1)], ""))
    # 3
    O(a("late 2021", PART[3]) - 0.2, 2.8, ("stamp", "Late 2021", "switches to Sudan"))
    O(a("his words", PART[3]) - 0.1, 3.4, ("quote", "I was just not good enough.", "Yaseen Abdalla, on Team USA"))
    # 4
    O(a("he went to worlds in 2022", PART[4]) - 0.2, 6.2, ("board", "Running for Sudan", [("World Champs 2022", "5000m", "out in the heats", 0), ("Olympic marathon 2024", "2:11:41", "33rd", 0), ("World Champs 2023", "2:13:32", "21st", 0)], ""))
    O(a("then october 25th", PART[4]) - 0.2, 3.0, ("title", "Valencia Half Marathon · Oct 25, 2026", "Lead pack, 59-minute group"))
    # 5
    O(a("59 12 8th place", PART[5]) - 0.2, 3.4, ("number", "59:12", "8th place · Valencia half", "Oct 25, 2026 · running for Sudan"))
    O(a("seven dudes beat him", PART[5]) - 0.2, 7.4, ("board", "Valencia Half · Oct 25, 2026", [("1. R. Kwizera", "58:03", "born in Burundi", 0), ("2. T. Ndikumwenayo", "58:09", "born in Burundi", 0), ("3. V. Kipruto", "58:12", "Kenya", 0), ("4. T. Worku", "58:33", "Ethiopia", 0), ("5. O. Kapkama", "58:42", "Kenya", 0), ("6. J. Yimer", "59:01", "Ethiopia", 0), ("7. J. Kipkosgei", "59:03", "Kenya", 0), ("8. Y. Abdalla", "59:12", "Sudan", 1)], "12 men under the hour"))
    O(a("its 29th", PART[5]) - 0.2, 3.0, ("number", "29th", "59:12 on the 2026 world list", "not even top 25"))
    O(a("the american record is", PART[5]) - 0.2, 6.2, ("h2h", "Half marathon · American record", "His bio", "Record book", [("Holder", "Yaseen", "Mantz", "b"), ("Time", "59:12", "59:17", ""), ("Represents", "Sudan", "USA", "b")], "Conner Mantz · Houston · Jan 2025"))
    O(a("but usatf got a rule", PART[5]) - 0.2, 6.0, ("headline", "USATF Competition Rules · Rule 261.1(a)", "A U.S. citizen ... eligible to represent the United States in all levels of international competition.", ""))
    O(a("aint eligible because", PART[5]) - 0.3, 3.0, ("stamp", "Not eligible", "represents Sudan"))
    O(a("he put half marathon", PART[5]) - 0.3, 5.6, ("bio", "@yaseenaabdalla", "Half Marathon American Record (59:12)", "DM \"READY\" for 1:1 Coaching"))
    # 6
    O(a("they say the record", PART[6]) - 0.3, 3.2, ("number", "59:17", "the American record", "Conner Mantz · ratified by USATF"))
    O(a("joseph famboulet", PART[6]) - 0.2, 3.0, ("title", "Born in the U.S. · runs for Liberia", "Joseph Fahnbulleh", "bl", "P<LBRFAHNBULLEH<<JOSEPH"))
    # 7
    O(a("adeja hodge grew up", PART[7]) - 0.2, 3.2, ("title", "Grew up in Georgia · runs for the British Virgin Islands", "Adaejah Hodge", "bl", "P<VGBHODGE<<ADAEJAH"))
    O(a("none of them out here", PART[7]) - 0.3, 6.2, ("board", "Picked a flag", [("Joseph Fahnbulleh", "Liberia", "mom's country", 0), ("Issam Asinga", "Suriname", "dad's country", 0), ("Adaejah Hodge", "BVI", "born there", 0), ("Yaseen Abdalla", "Sudan", "claims the U.S. record", 1)], ""))
    O(a("you chose to be african", PART[7]) - 0.1, 4.0, ("wipe", ["You chose Sudan.", "Own it."], ""))
    O(a("stop larking", PART[7]) - 0.2, 2.6, ("stamp", "Pick a flag", "stand on it"))
    # 8
    O(a("now sunday morning", PART[8]) + 2.9, 3.4, ("date", "Sunday, December 6", "Valencia Marathon · 8:15 a.m. · bib 97"))
    O(a("he said", PART[8] + 3) - 0.1, 5.0, ("quote", "I've said world record. I've said American record. I've said 2:03, 2:02.", "Yaseen Abdalla, Nov 2026"))
    O(a("and the field is stacked", PART[8]) - 0.2, 7.6, ("board", "Valencia Marathon · the field", [("Kenenisa Bekele", "2:01:41", "age 44", 0), ("Birhanu Legese", "2:02:48", "", 0), ("Alexander Mutiso", "2:03:11", "", 0), ("Vincent Ngetich", "2:03:13", "", 0), ("Yaseen Abdalla", "2:11:41", "PB · Sudan", 1)], "Kejelcha and Korir: out"))
    O(a("two of the big names", PART[8]) - 0.2, 2.8, ("stamp", "Out", "Kejelcha · Korir"))
    # 9
    O(a("on paper", PART[9]) - 0.1, 3.6, ("number", "2:03 – 2:04", "what a 59:12 half says on paper"))
    O(a("but you seen two marathons", PART[9]) - 0.2, 3.4, ("h2h", "Paper vs. real", "Half says", "He ran", [("Marathon", "2:03–2:04", "2:11 · 2:13", "")], ""))
    O(a("people asking questions", PART[9]) - 0.4, 3.2, ("stamp", "Strava", "distance vs. laps"))
    O(a("joshua chapter guy", PART[9]) - 0.2, 3.4, ("title", "Valencia 2023 · marathon debut · 37th", "Joshua Cheptegei · 2:08:59", "bl", "P<UGACHEPTEGEI<<JOSHUA"))
    O(a("honestly i think", PART[9]) - 0.1, 4.4, ("number", "2:07–2:08", "my prediction for Sunday", "not top 10 · the teens, maybe worse"))
    O(a("and even if he do", PART[9]) - 0.1, 4.0, ("h2h", "American marathon record", "If he runs", "Record book", [("Holder", "Yaseen?", "Mantz", "b"), ("Time", "< 2:04:43", "2:04:43", "")], "still runs for Sudan"))
    # sound design cues (4 Dec 2026 redo): street-race beds under Valencia, heartbeat before the verdict, riser into the prediction
    AMB = lambda t0, t1, nm, g=0.16: O(t0, t1 - t0, ("amb", nm, g))
    AMB(a("then october 25th", PART[4]) - 0.3, a("59 12 8th place", PART[5]) + 6.0, "amb_road_a", 0.13)
    AMB(a("and the field is stacked", PART[8]) - 0.3, PART[9] - 0.3, "amb_road_b", 0.12)
    AMB(a("or is valencia", PART[10]) - 0.2, a("tell me what time", PART[10]) + 3.0, "amb_road_a", 0.10)
    SFX(a("aint eligible because", PART[5]) - 0.9, "heart_a", 0.30)
    SFX(a("honestly i think", PART[9]) - 2.6, "riser_a", 0.20)
    SFX(a("you chose to be african", PART[7]) - 0.6, "heart_b", 0.26)

