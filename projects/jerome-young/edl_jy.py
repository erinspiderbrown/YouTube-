"""EDL for the Jerome Young video (Dec 2026). Identity "The Sealed Transcript" (jy_kinds.py).
Shape: cold open on Tyree Washington ("I had to wrap them up and send them back") -> 9 chapters -> verdict -> closes on Tyree.
Footage rules: no NBC / Olympic broadcast / Diamond League / RunnerSpace / FloTrack / MileSplit / NCAA / World Championships broadcasts.
Inside AP and Channels TV news packages the Sydney 2000 race / podium inserts (Olympic broadcast) are BANNED seconds:
rog 58-77 (relay celebration) plays as audio over other B-roll; nig 0-41.5 (Sydney race) never shown.
Paris 2003 is shown only through independent photos (Commons, ThePostGame interview stills), never the broadcast.
doc_* clips are typed-page GRAPHICS summarising the public record (credited "Graphic · source: ..."), not scans.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
import json, os
DOCCRED = json.load(open("/tmp/claude-0/s/851109951036/scratchpad/jy/all/doc_credits.json"))
PH = {"ph_paris_a": "Photo: Will Palmer · CC BY 2.0 · Wikimedia Commons · Paris 2003", "ph_syd400": "Photo: Ian @ ThePaperboy.com · CC BY 2.0 · Wikimedia Commons · Sydney 2000",
      "ph_paris_b": "Photo: Khardan · CC BY-SA 2.0 fr · Wikimedia Commons · Paris 2003", "ph_mj08": "Photo: Francesco Cataldo · CC BY-SA 2.0 · Wikimedia Commons · 2008",
      "ph_mjsyd": "Photo: Wikimedia Commons · Sydney 2000", "ph_mjvic": "Photo: Wikimedia Commons · Sydney 2000", "ph_tyree": "Photo: Wikimedia Commons · Tyree Washington",
      "ph_wet400": "Photo: Wikimedia Commons · Sydney 2000", "ph_paris_c": "Photo: Wikimedia Commons · Stade de France · 2003", "ph_paris_d": "Photo: Wikimedia Commons · Stade de France · 2003"}
TAGS = {"usa97": "CBS Sports · USA Outdoor Championships · Indianapolis · June 1997", "gwm": "TBS · Goodwill Games · New York · July 1998",
        "gww": "TBS · Goodwill Games · New York · July 1998", "gw4": "TBS · Goodwill Games · New York · July 1998",
        "sch": "fan video · National Scholastic meet · Raleigh · 1997", "mj": "The High Performance Podcast",
        "ap99": "AP Archive · U.S. Senate hearing on Olympic doping · October 1999", "ap08": "AP Archive · Beijing · August 2008",
        "rog": "AP Archive · Beijing · August 2008", "nig": "Channels Television · Abuja · 2013", "iwan": "Iwan Thomas · interview",
        "typ": "ThePostGame · Tyree Washington", "tyn": "Holla At Your Boy · Jamie Nieto"}
TAGS.update(DOCCRED); TAGS.update(PH)
CROPS_ = {}
VERTCROP = set(); LAND = set()
ALL = [(0, 99999)]
BANNED_ = {"rog": [(57.5, 78.0)], "nig": [(0, 41.5)], "ap08": [(40.0, 99999)], "mj": [(300, 340)], "tyn": [(0, 38.5), (49.0, 63.0)], "sch": [(0, 11.5)]}

PRE_SB = ("typ", 122.10, 133.05, TAGS["typ"], dict(raw=1, subs=1, name=("Tyree Washington", "2003 world 400m runner-up", "ThePostGame")))

JY, TW, AP_, MJ = "Jerome Young", "Tyree Washington", "Antonio Pettigrew", "Michael Johnson"
NIGFIX = [("30 years", "13 years"), ("rewards", "awards"), ("good medalists fell out", "gold medalists filed out"), ("letters", "medals"),
          ("Badan's", "Bada's")]
SB_LIST = [  # ((insert phrase or "^" for part start, part), src, a, b, credit[, opts])
    (("^", "3b"), "usa97", 163.17, 180.87, TAGS["usa97"], dict(raw=1)),                                   # live call: Pettigrew, Jerome fades
    (("^", "3e"), "gwm", 101.99, 119.30, TAGS["gwm"], dict(raw=1)),                                      # "Pettigrew recruited Jerome Young"
    (("remember that number", "3e"), "gwm", 285.99, 292.63, TAGS["gwm"], dict(raw=1)),                   # "Michael Johnson across the line"
    (("^", "4a"), "gwm", 400.42, 412.86, TAGS["gwm"], dict(raw=1, subs=1, name=(JY, "age 21", "Goodwill Games · 1998"))),
    (("^", "6e"), "ap99", 87.42, 97.00, TAGS["ap99"], dict(raw=1, subs=1, name=("U.S. Olympic official", "testifying to the Senate", "October 1999"))),
    (("^", "8a"), "tyn", 124.91, 149.53, TAGS["tyn"], dict(raw=1, subs=1, name=(TW, "on Paris 2003", "Holla At Your Boy"))),
    (("^", "9e"), "gwm", 418.76, 427.26, TAGS["gwm"], dict(raw=1, subs=1, name=(AP_, "Goodwill Games · 1998", "Jerome's college coach"))),
    (("^", "9f"), "mj", 125.25, 148.15, TAGS["mj"], dict(raw=1, subs=1, name=(MJ, "on giving his relay gold back", "The High Performance Podcast"))),
    (("the gold went to", "10a"), "rog", 59.84, 69.60, TAGS["rog"], dict(raw=1, vsrc="ap08", vss=0.0, subs=1)),
    (("^", "10b"), "nig", 42.14, 59.38, TAGS["nig"], dict(raw=1, subs=1, subfix=NIGFIX)),
    (("^", "11a"), "typ", 49.60, 67.60, TAGS["typ"], dict(raw=1, subs=1, name=(TW, "2003 world 400m champion", "awarded 2009"))),
    (("^", "11a"), "iwan", 0.00, 19.32, TAGS["iwan"], dict(raw=1, subs=1, name=("Iwan Thomas", "Great Britain · 1997 world 4x400", "gold 28 years later"))),
    (("^", "11a"), "iwan", 26.72, 32.48, TAGS["iwan"], dict(raw=1, subs=1)),
    (("^", "11c"), "mj", 234.87, 245.79, TAGS["mj"], dict(raw=1, subs=1)),
    (("END", "12d"), "typ", 172.31, 182.67, TAGS["typ"], dict(raw=1, subs=1)),
]
PRE_SB[4]["subfix"] = [("Killer Roy", "Killeroid")]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1)
BEATS = {
    "1a": [("+0", "usa97", 128.0, SL), ("he gave a drug test", "doc_sample", 0.0, {}), ("came back dirty", "typ", 47.5, SL)],
    "1b": [("+0", "doc_sample", 4.0, {}), ("should've been the end", "usa97", 300.0, BWS)],
    "1c": [("+0", "ap99", 1.0, {}), ("cleared him", "ap99", 11.0, BW), ("kept his name a secret", "doc_panel", 0.0, {})],
    "1d": [("+0", "ph_wet400", 0.0, {}), ("walked away", "ph_mjvic", 0.0, {}), ("three years later", "ph_paris_d", 0.0, {}),
           ("champion of the world", "typ", 59.2, SL), ("everybody in charge", "ap99", 30.0, BW)],
    "1e": [("+0", "typ", 177.0, BWS), ("almost nobody", "ph_paris_c", 0.0, BW)],
    "2a": [("+0", "sch", 14.0, {}), ("a teacher talked", "sch", 22.0, SL), ("cross country", "sch", 34.0, {})],
    "2b": [("+0", "sch", 42.0, SL), ("track and field news", "sch", 55.0, {}), ("best high school", "sch", 63.0, SL)],
    "2c": [("+0", "usa97", 34.0, {}), ("remember this name", "usa97", 37.0, SL), ("a world champion", "usa97", 270.0, {}), ("coaching there", "usa97", 280.0, SL)],
    "3a1": [("+0", "usa97", 68.0, {}), ("twenty years old", "usa97", 17.0, SL), ("grown men", "usa97", 102.0, {})],
    "3a2": [("+0", "usa97", 2.0, {}), ("and antonio", "usa97", 40.0, SL)],
    "3b": [("+0", "usa97", 323.0, {}), ("put him on the team", "usa97", 247.0, {}), ("fifth in the whole world", "usa97", 85.0, SL)],
    "3c": [("+0", "gw4", 1.0, {}), ("won the college title", "gw4", 20.0, {}), ("national title", "gw4", 34.0, {}), ("best time he ever ran", "gw4", 50.0, SL)],
    "3d": [("+0", "gwm", 25.0, {}), ("michael johnson", "gwm", 31.0, {}), ("his own coach", "gwm", 160.0, SL)],
    "3e": [("+0", "gwm", 275.0, SL), ("fastest four by four", "gwm", 300.0, {}), ("remember that number", "gwm", 305.0, SLB),
           ("today it don't exist", "gwm", 380.0, BWS)],
    "4a": [("+0", "usa97", 140.0, BW), ("june", "doc_sample", 0.0, {}), ("second straight national", "usa97", 230.0, BWS)],
    "4b": [("+0", "typ", 47.5, SL), ("positive for", "doc_sample", 4.5, {}), ("positive again", "doc_sample", 7.0, {})],
    "4c": [("+0", "usa97", 290.0, BWS), ("trevor graham group", "ap99", 40.0, BW), ("marion jones", "ap99", 47.0, BW)],
    "4d": [("+0", "doc_sample", 8.0, {}), ("simple", "doc_sample", 10.0, {}), ("that ain't what happened", "ap99", 54.0, BW)],
    "4e": [("+0", "doc_panel", 0.0, {}), ("blacked out", "doc_panel", 2.5, SL)],
    "4f": [("+0", "ap99", 59.0, {}), ("behind closed doors", "ap99", 63.0, BW), ("throw the whole thing", "doc_panel", 6.0, {})],
    "4g": [("+0", "doc_panel", 5.0, {}), ("reasonable doubt", "doc_panel", 8.0, SL)],
    "4h": [("+0", "ap99", 75.0, BWS), ("a positive b sample", "doc_sample", 6.0, {}), ("let it slide", "ap99", 99.0, BW)],
    "4i": [("+0", "gw4", 60.0, SL), ("finish fourth", "gw4", 70.0, BW), ("relay pool", "ph_wet400", 0.0, {})],
    "5a": [("+0", "ph_syd400", 0.0, {}), ("lead off", "ph_wet400", 0.0, {}), ("fastest team", "ph_syd400", 4.0, SL)],
    "5b": [("+0", "ph_mjsyd", 0.0, {}), ("harrison twins", "ph_mjvic", 0.0, {}), ("they went by", "ph_syd400", 6.0, SL)],
    "5c1": [("+0", "ph_mjvic", 2.0, SL)],
    "5c2": [("+0", "ph_mj08", 0.0, {}), ("jerome included", "ph_wet400", 4.0, BW)],
    "5d": [("+0", "doc_panel", 6.0, BW), ("wasn't even supposed", "doc_cas04", 6.0, {}), ("nobody outside", "ap99", 3.0, BWS)],
    "6a": [("+0", "ap99", 5.0, {}), ("they asked for the name", "doc_cas03", 0.0, {}), ("confidentiality", "doc_cas03", 6.0, SL)],
    "6b": [("+0", "ap99", 16.0, BW), ("for three years", "ap99", 24.0, BWS)],
    "6c": [("+0", "doc_cas03", 0.0, {}), ("ain't have to give up", "doc_cas03", 3.0, {}), ("thirteen positive", "doc_cas03", 7.0, SL)],
    "6d": [("+0", "doc_cas03", 9.0, BW), ("honestly", "ap99", 80.0, BW), ("a system", "ap99", 100.0, BWS)],
    "6e": [("+0", "ap99", 5.5, {}), ("hand over", "ap99", 70.0, BW), ("sports illustrated", "ap99", 82.0, {})],
    "6f": [("+0", "ap99", 33.0, BW), ("nineteen olympic medals", "ph_mjvic", 0.0, BW), ("wasn't in that leak", "ap99", 104.0, BW),
           ("the walls was closing", "ap99", 90.0, BWS)],
    "7a": [("+0", "ph_paris_d", 0.0, {}), ("world championship final", "ph_paris_c", 0.0, {}), ("tyree washington", "typ", 0.5, {}),
           ("ain't lost", "ph_tyree", 0.0, {})],
    "7b": [("+0", "ph_paris_b", 0.0, {}), ("he hold him off", "typ", 59.2, SLB), ("champion of the world", "ph_paris_a", 0.0, {})],
    "7c": [("+0", "ph_paris_a", 4.0, SL)],
    "7d": [("+0", "ph_paris_c", 3.0, BW), ("he the athlete", "ph_paris_d", 3.0, BW)],
    "7e": [("+0", "typ", 165.0, BW), ("dig up dirt", "ph_paris_b", 5.0, BWS)],
    "7f": [("+0", "ph_paris_d", 6.0, BWS), ("a day later", "ph_paris_c", 6.0, BW)],
    "7g": [("+0", "typ", 201.5, {}), ("like nothing happened", "typ", 203.0, SL)],
    "8a": [("+0", "doc_cas04", 0.0, {}), ("got it wrong", "doc_cas04", 4.0, {}), ("committed a doping", "doc_cas04", 6.0, SL)],
    "8b": [("+0", "doc_cas04", 8.0, {}), ("never should've been", "ph_wet400", 0.0, BW)],
    "8c": [("+0", "ap08", 0.0, {}), ("michael johnson included", "ph_mjvic", 0.0, BW)],
    "8d": [("+0", "ph_paris_d", 0.0, BWS), ("finish sixth", "ph_paris_c", 0.0, BW), ("positive for", "typ", 47.5, SL)],
    "8e": [("+0", "doc_ban", 0.0, {}), ("second offense", "doc_ban", 4.0, {}), ("lifetime ban", "doc_ban", 7.0, SL),
           ("he still said", "ph_paris_a", 0.0, BWS)],
    "9a": [("+0", "ph_mj08", 0.0, {}), ("the court said", "doc_cas04", 2.0, BW), ("only took jerome", "ph_syd400", 0.0, BW)],
    "9b1": [("+0", "doc_trial", 0.0, {}), ("trevor graham went on trial", "doc_trial", 2.5, {})],
    "9b2": [("+0", "doc_trial", 5.0, SL)],
    "9c": [("+0", "doc_trial", 6.0, {}), ("growth hormone", "typ", 47.5, SL), ("angel heredia", "doc_trial", 9.0, SL)],
    "9d": [("+0", "ap99", 40.0, BW), ("a big name", "usa97", 255.0, BWS), ("delivery truck", "usa97", 315.0, BWS)],
    "9e": [("+0", "usa97", 270.0, BWS), ("growth hormone", "gwm", 420.0, BW), ("on them relays", "gwm", 160.0, BWS)],
    "9f": [("+0", "mj", 30.0, {}), ("gave his medal back", "ph_mj08", 0.0, {})],
    "10a": [("+0", "ap08", 10.0, {}), ("strip the whole team", "rog", 4.0, {})],
    "10b": [("+0", "doc_admit", 0.0, {}), ("epo and growth hormone", "doc_admit", 3.0, {}), ("every result", "doc_admit", 6.0, SL),
            ("world championship medal", "ph_paris_a", 2.0, BW)],
    "10c": [("+0", "ph_tyree", 0.0, {}), ("six years after", "tyn", 130.0, SL)],
    "10d": [("+0", "usa97", 330.0, BW), ("that one got stripped", "gwm", 340.0, BW), ("waited almost thirty years", "iwan", 2.0, {})],
    "11a": [("+0", "ph_paris_d", 2.0, BW), ("banned for life", "doc_trial", 9.0, BW), ("one of his athletes", "ph_paris_a", 6.0, BW)],
    "11b": [("+0", "usa97", 265.0, BWS), ("coaching college", "usa97", 33.0, BWS)],
    "11c": [("+0", "sch", 15.0, {}), ("same city", "sch", 28.0, SL)],
    "11d": [("+0", "sch", 40.0, {}), ("young four hundred runner", "sch", 48.0, SL), ("his coach in america", "sch", 60.0, {})],
    "11e": [("+0", "sch", 66.0, BWS)],
    "12a": [("+0", "typ", 177.5, BWS), ("he admitted", "doc_admit", 4.0, BW), ("pull this off by himself", "ap99", 8.0, BW)],
    "12b": [("+0", "doc_sample", 6.0, BW), ("cleared him in secret", "doc_panel", 8.0, BW), ("sent him to the olympics", "ph_wet400", 0.0, BW)],
    "12c": [("+0", "doc_cas04", 6.0, BW), ("never stand on that podium", "ph_paris_a", 0.0, BW), ("tyree get his moment", "typ", 165.0, SL)],
    "12d": [("+0", "rog", 12.5, {}), ("recipe for cover ups", "rog", 18.0, SL), ("bein' nice", "typ", 13.0, {})],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMBQ = lambda t0, t1, nm, g: O(t0, t1 - t0, ("amb", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            o_ = dict(o_); S(max(0.0, T(ph, p)), src, ss, **o_)
    at = lambda ph, p: T(ph, p)
    CH = lambda p, num, ttl, sub: O(PART[p] + 0.02, 3.4, ("chapter", num, ttl, sub))
    # ---- cold open
    O(at("+0.2", "1a"), 3.6, ("date", "June 26, 1999", "USA Championships · Eugene, Oregon"))
    NUM(at("+0.1", "1b"), 3.4, "A + B", "nandrolone · anabolic steroid", "both samples positive", "POSITIVE")
    O(at("kept his name a secret", "1c") + 0.2, 4.2, ("reveal", "ATHLETE A", "ATHLETE A", "name withheld · 2000 – 2003"))
    # ---- 01
    CH("2a", "01", "The kid from Hartford", "Jamaica · Connecticut · Raleigh")
    O(at("+0.3", "2a") + 3.6, 4.0, ("iname", JY, "born August 14, 1976", "Clarendon, Jamaica"))
    NUM(at("+0.2", "2b"), 3.8, "45.01", "400m · Connecticut state record", "senior year · 1995", "AGE 18")
    O(at("antonio pettigrew", "2c") + 0.2, 4.0, ("iname", AP_, "1991 world 400m champion", "coach · St. Augustine's College"))
    # ---- 02
    CH("3a1", "02", "The rise", "1997 – 1998")
    O(at("butch reynolds", "3a2"), 3.4, ("iname", "Butch Reynolds", "400m world record holder", "43.29 · 1988"))
    NUM(at("+0.1", "3b"), 3.6, "44.83", "400m · 3rd · USA Championships", "June 1997 · age 20", "")
    NUM(at("national title", "3c") + 0.2, 3.6, "44.09", "400m · national champion", "New Orleans · June 21, 1998", "LIFETIME BEST")
    NUM(at("+0.1", "3e"), 3.8, "2:54.20", "4x400m · world record", "Goodwill Games · July 1998", "ANNULLED")
    # ---- 03
    CH("4a", "03", "The name under the bar", "June 1999 – July 2000")
    NUM(at("+0.2", "4a") + 3.6, 3.4, "44.24", "400m · national champion", "Eugene · June 26, 1999", "SAME DAY")
    O(at("trevor graham group", "4c"), 3.8, ("iname", "Trevor Graham", "coach · Sprint Capitol, Raleigh", "Marion Jones · Tim Montgomery"))
    O(at("+0.1", "4e"), 4.4, ("date", "March 2000", "USATF panel · suspended · name blacked out"))
    O(at("+0.1", "4f"), 3.6, ("date", "July 10, 2000", "Doping Appeals Board · behind closed doors"))
    O(at("+0.2", "4h"), 5.0, ("ledger", "What they had", [("2 weeks before", "test", "negative"), ("June 26, 1999", "A sample", "positive"),
                                                          ("June 26, 1999", "B sample", "positive"), ("6 days after", "test", "negative")]))
    NUM(at("+0.2", "4i"), 3.4, "4th", "400m · Olympic Trials", "Sacramento · July 2000", "DAYS LATER")
    # ---- 04
    CH("5a", "04", "Gold", "Sydney · September 2000")
    O(at("+0.1", "5b") + 1.0, 5.2, ("ledger", "4x400m · Sydney 2000", [("heat", "Young · Taylor · C. Harrison · A. Harrison", "3:03.52"),
                                                                     ("semi", "Young · Taylor · C. Harrison · A. Harrison", "2:58.78"),
                                                                     ("final", "A. Harrison · Pettigrew · C. Harrison · Johnson", "2:56.35")]))
    NUM(at("+0.1", "5c1"), 3.2, "5", "Olympic gold medals", "Michael Johnson · his last", "")
    # ---- 05
    CH("6a", "05", "Confidential", "2000 – 2003")
    NUM(at("thirteen positive", "6c"), 3.6, "13", "positive cases · 1996 – 2000", "names kept from the IAAF", "HIDDEN")
    O(at("+0.1", "6e"), 3.8, ("iname", "Dr. Wade Exum", "USOC director of drug control", "1991 – 2000"))
    NUM(at("positive tests from", "6f") + 0.2, 3.8, "100+", "positive tests · U.S. athletes · 1988 – 2000", "athletes who won 19 Olympic medals", "")
    # ---- 06
    CH("7a", "06", "Paris", "August 26, 2003")
    NUM(at("+0.2", "7b") + 2.6, 3.8, "44.50", "400m · world champion", "Stade de France · August 26, 2003", "")
    O(at("+0.1", "7c"), 3.6, ("quote", "I ran a perfect race. Tonight is a great moment.", "Jerome Young · August 26, 2003", ""))
    O(at("+0.2", "7d"), 4.8, ("reveal", "ATHLETE A", "JEROME YOUNG", "Los Angeles Times · August 27, 2003"))
    O(at("+0.1", "7e") + 1.4, 4.6, ("quote", "If no one knows you, who cares? But if you did something like he did, you wait until his big day to dig up dirt.",
                                      "Raymond Stewart · his coach · 2003", ""))
    O(at("+0.1", "7f"), 4.4, ("testimony", "Jerome Young · Los Angeles Times · August 2003", "asked about the 1999 positive",
                               "Yes, it's something that happened. But it's something that I've moved on. It's a closed door."))
    O(at("a day later", "7f") + 0.2, 4.0, ("quote", "I wish to make clear that I have never committed a doping offense.", "Jerome Young · statement · August 29, 2003", ""))
    # ---- 07
    CH("8a", "07", "The paper trail", "2004")
    O(at("+0.2", "8b") + 1.0, 4.0, ("ledger", "Ineligible", [("June 26, 1999", "doping offence", "positive"), ("Sept 2000", "Olympic relay gold", "annulled"),
                                                             ("June 25, 2001", "ban would have ended", "")]))
    O(at("+0.1", "8d") + 1.2, 3.4, ("date", "July 23, 2004", "Paris · 6th · recombinant EPO"))
    NUM(at("lifetime ban", "8e"), 3.6, "LIFE", "USADA · second offence", "November 10, 2004", "LIFETIME BAN")
    # ---- 08
    CH("9b1", "08", "Testimony", "San Francisco · May 22, 2008")
    O(at("+0.1", "9d"), 5.2, ("testimony", "Jerome Young · U.S. v. Graham · May 2008", "on the witness stand",
                               "I was a big name before I got in trouble."))
    O(at("+0.1", "9f") + 0.6, 3.8, ("iname", MJ, "4x400m · Sydney 2000", "returned his relay gold · June 2008"))
    # ---- 09
    CH("10a", "09", "Who paid for it", "2008 – 2009")
    O(at("+0.1", "10c"), 4.4, ("reveal", "JEROME YOUNG", "TYREE WASHINGTON", "2003 world 400m champion · awarded 2009"))
    O(at("+0.1", "10d") + 1.0, 4.6, ("ledger", "Stripped", [("1997", "world 4x400m gold", "annulled"), ("1998", "4x400m world record", "annulled"),
                                                            ("2000", "Olympic 4x400m gold", "stripped"), ("2003", "world 400m gold", "stripped")]))
    # ---- 10
    CH("11a", "10", "After", "2010 – 2026")
    O(at("+0.1", "11a") + 3.6, 3.8, ("iname", "Raymond Stewart", "coach · lifetime ban", "USADA · June 2010"))
    O(at("+0.1", "11b"), 3.6, ("date", "August 2010", "Antonio Pettigrew · 1967 – 2010"))
    O(at("+0.2", "11c"), 3.6, ("date", "Raleigh, North Carolina", "last listed residence"))
    O(at("former national champion", "11e"), 3.6, ("reveal", "FORMER NATIONAL CHAMPION", "LIFETIME BAN", "not in the video description"))
    # ---- verdict (no chapter card: the user's own take)
    O(at("+0.1", "12d") + 0.2, 4.4, ("quote", "A recipe for cover-ups.", "Jacques Rogge · IOC president · on secret national doping rules", ""))
    for p in ("4a", "7b", "8d"): SFX(PART[p] - 0.1, "heartbeat", 0.28)
    SFX(at("lifetime ban", "8e") + 0.2, "gavel", 0.34)
    AMBQ(PART["7a"], PART["7c"] + 2.0, "stadium", 0.16)
    AMBQ(PART["3a1"], PART["3b"], "stadium", 0.12)
