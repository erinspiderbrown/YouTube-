"""EDL for Chris Nelloms 2, "the questions from the comments" (Dec 2026). Identity THE RECORD (nl2_kinds.py):
2.39:1 matte all the way, cold ink grade, Bodoni question cards, real viewer comments, court documents, typeset record rows.
Archive (user-approved 1990s ESPN Keebler/Sunkist, 1993 WUG, 1996 Penn, fan state-meet videos) in short clips;
twelve AI atmosphere clips (no people's faces) for the night, the court and the prison, each labelled "Illustration".
Victim never named; conviction stated plainly, no graphic detail. sunkist91 125-158 s (NBA ticker) banned.
Beat phrase = words from words_vo.json searched from the start of the part."""
KEE, KEE4, SUN, WUG, PENN, O87, O88, O89 = "k90_200", "k90_400", "sunkist91", "wug93", "penn96", "oh87", "oh88", "oh89"
TAGS = {KEE: "ESPN · Keebler Invitational, 1990", KEE4: "ESPN · Keebler Invitational, 1990", SUN: "ESPN · Sunkist Invitational, 1991",
        WUG: "World University Games broadcast · 1993", PENN: "CBS Sports · Penn Relays, 1996",
        O87: "fan video · Ohio state meet", O88: "fan video · Ohio state meet", O89: "fan video · Ohio state meet"}
CROPS_ = {}; LAND = set(); VERTCROP = set()
BANNED_ = {"sunkist91": [(124.5, 158.5)], "ncaa92": [(0, 9999)]}
SPLIT_AT = {}
SUBFIX_N = [("Nellum's", "Nelloms'"), ("Nellums", "Nelloms"), ("Nellum", "Nelloms"), ("piling away", "pulling away"),
            ("current runner", "curve runner"), ("medal toughness", "mental toughness"), ("scholar and great diploma", "scholarship and a diploma")]
NM = lambda n, r, w="": dict(name=(n, r, w))
def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_N); o.setdefault("raw", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
# cold open: the 1990 ESPN call, ending on "Chris Nellums, remember that name?"
PRE_SB = (KEE, 49.95, 60.35, TAGS[KEE], dict(subs=1, subfix=SUBFIX_N))
SB_LIST = [
    # 2b "...Chris told the Columbus paper it was three men." -> the 1993 broadcast's version, and "lucky to be alive"
    L("^", "2c", WUG, 31.25, 52.55),
    L("^", "2c", WUG, 73.70, 78.75),
    # 3b "...Dayton was just wild back then." -> who he was in 1990-91 (sets up the steroid question)
    L("^", "3c", SUN, 99.80, 109.50),
    L("^", "3c", KEE4, 69.15, 86.50),
    # 8e "...Twenty years." -> his own voice at 18
    L("^", "9a", KEE, 95.90, 106.15, **NM("Chris Nelloms", "age 18", "ESPN · June 1990")),
    # 10b "...done touched 'em." -> the call
    L("^", "10c", KEE, 58.35, 60.35, bw=1),
]

AI = lambda n: "ai_" + n
SL = dict(slow=0.5); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); AIS = dict(slow=0.5)
B = {   # part: [(phrase or START, src, ss, opts)]
 "1a": [("START", KEE4, 14.0, {}), ("who shot him", AI("street"), 0.0, AIS), ("was the shooting payback", AI("runner"), 0.0, AIS),
        ("did they offer him", AI("court"), 0.0, AIS), ("and a couple people", KEE, 80.0, BW)],
 "1b": [("START", AI("docs"), 0.0, AIS), ("the old newspaper stories", SUN, 12.0, BW), ("and what he said from prison", AI("corridor"), 0.0, AIS),
        ("and what his own daughter", AI("street"), 2.0, AIS), ("some of this stuff", WUG, 40.0, BWS)],
 "2a": [("START", AI("street"), 0.5, AIS), ("round two in the", AI("runner"), 0.0, AIS), ("and here go the thing", AI("bushes"), 0.0, AIS)],
 "2b": [("START", AI("runner"), 2.0, AIS), ("another one said", AI("police"), 0.0, AIS), ("sports illustrated", WUG, 66.0, BW),
        ("and a couple weeks", AI("bushes"), 2.0, dict(slow=0.5, bw=1))],
 "2c": [("START", AI("street"), 2.0, AIS), ("one story say", AI("bushes"), 1.0, AIS), ("another one say he crawled", AI("runner"), 1.0, dict(slow=0.5, bw=1)),
        ("either way he lost", AI("hospital"), 0.0, AIS)],
 "2d": [("START", AI("police"), 2.0, dict(slow=0.5, bw=1)), ("the police never said", AI("docs"), 2.0, AIS), ("chris said it himself", WUG, 80.0, BWS),
        ("and if somebody really", AI("bushes"), 3.0, AIS)],
 "3a": [("START", AI("street"), 1.0, dict(slow=0.5, bw=1)), ("i get why people", KEE4, 50.0, BW)],
 "3b": [("START", AI("runner"), 0.5, AIS), ("so by the court record", AI("docs"), 1.0, AIS), ("somebody who knew him", SUN, 60.0, BW)],
 "3c": [("START", O89, 41.0, {}), ("people said he looked", KEE, 8.0, {}), ("but they aint no", KEE4, 125.0, {}), ("looking grown", KEE, 66.0, dict(slow=0.6))],
 "4a": [("START", AI("docs"), 0.0, AIS), ("the official complaint", AI("docs"), 2.0, AIS), ("but chris didnt get", AI("police"), 0.0, AIS)],
 "4b": [("START", SUN, 10.0, BW), ("and chris said himself", KEE4, 142.0, BW), ("it came back and", AI("hospital"), 2.0, AIS),
        ("police went to his", AI("police"), 1.0, AIS)],
 "4c": [("START", AI("court"), 0.0, AIS), ("he was coaching at", PENN, 24.0, BW), ("his lawyer went right", AI("docs"), 1.0, AIS)],
 "4d": [("START", KEE, 100.0, BW), ("and his old coach", SUN, 42.0, {}), ("said chris had called", WUG, 110.0, BW)],
 "5a": [("START", AI("court"), 0.0, AIS), ("the girl got on", AI("stand"), 0.0, AIS), ("the charges covered", AI("docs"), 3.0, dict(slow=0.5, bw=1))],
 "5b": [("START", AI("court"), 2.0, AIS), ("his word against hers", AI("stand"), 2.5, dict(slow=0.5, bw=1)), ("the jury went out", AI("jury"), 0.0, AIS)],
 "5c": [("START", AI("court"), 3.5, dict(slow=0.5, bw=1)), ("they did find him", AI("jury"), 2.0, AIS), ("and this the line", AI("docs"), 0.5, AIS)],
 "5d": [("START", AI("docs"), 2.5, AIS)],
 "6a": [("START", AI("court"), 1.0, dict(slow=0.5, bw=1)), ("chris stood up", AI("stand"), 1.0, AIS)],
 "6a2": [("START", AI("stand"), 3.0, AIS), ("still saying", KEE, 100.0, BWS)],
 "6b": [("START", AI("court"), 3.0, AIS), ("his daddy said", WUG, 50.0, BWS)],
 "6c": [("START", AI("docs"), 1.5, AIS)],
 "6c2": [("START", AI("court"), 2.5, dict(slow=0.5, bw=1)), ("four of them stacked", AI("corridor"), 0.0, AIS), ("thats 40 years", AI("fence"), 0.0, AIS)],
 "7a": [("START", AI("corridor"), 1.5, AIS), ("in", AI("fence"), 1.0, AIS), ("either way he turned", AI("court"), 1.0, AIS)],
 "7b": [("START", AI("corridor"), 2.5, dict(slow=0.5, bw=1)), ("thats the part that", AI("fence"), 2.5, AIS), ("he aint say", KEE, 80.0, BWS)],
 "8a": [("START", AI("docs"), 0.0, AIS), ("the ohio appeals court", AI("court"), 0.5, AIS)],
 "8b": [("START", AI("court"), 2.0, AIS), ("and the judge gave him", AI("corridor"), 1.0, AIS)],
 "8c": [("START", AI("docs"), 1.0, AIS), ("chris appealed that too", AI("court"), 3.0, dict(slow=0.5, bw=1)), ("even his own appointed", AI("docs"), 3.0, AIS)],
 "8d": [("START", AI("corridor"), 0.0, AIS), ("and the federal judges", AI("docs"), 1.5, AIS)],
 "8e": [("START", AI("docs"), 2.5, AIS), ("to this day", AI("fence"), 1.5, AIS), ("after", AI("corridor"), 3.0, dict(slow=0.5, bw=1))],
 "9a": [("START", O88, 60.0, {}), ("he was soft spoken", KEE, 72.0, BW), ("his friend said", PENN, 2.0, {}), ("his daddy believed", WUG, 50.0, BWS)],
 "9b": [("START", AI("docs"), 1.0, AIS), ("his daughter gave up", AI("street"), 2.5, AIS), ("she went on the front", AI("docs"), 3.0, AIS)],
 "9c": [("START", AI("street"), 3.0, dict(slow=0.5, bw=1))],
 "9d": [("START", AI("court"), 0.0, AIS), ("a jury", AI("jury"), 1.0, AIS), ("every court that", AI("docs"), 2.0, AIS),
        ("and she came out", AI("street"), 3.5, AIS), ("i believe her", KEE4, 145.0, dict(bw=1, slow=0.5))],
 "10a": [("START", AI("fence"), 0.0, AIS), ("he 55 years old", AI("corridor"), 0.5, AIS), ("back in", AI("fence"), 2.0, AIS),
         ("and back then they", AI("track"), 0.0, AIS)],
 "10b": [("START", AI("corridor"), 2.0, dict(slow=0.5, bw=1)), ("and here go the strangest", O89, 0.5, {}), ("his two ohio", O89, 41.0, {}),
         ("36 years", O88, 10.0, {})],
 "10c": [("START", KEE, 47.0, dict(slow=0.6)), ("and people do", KEE, 56.0, dict(bw=1, slow=0.5))],
}

Q = lambda n, q, sub="": ("question", n, q, sub)
CM = lambda text: ("comment", text)
QT = lambda text, who, when="": ("quote", text, who, when)
FG = lambda v, l, s="": ("figure", v, l, s)
DT = lambda text, sub="": ("date", text, sub)
IN = lambda n, r, w="": ("iname", n, r, w)
OVS = [   # (phrase or START, part, delay, dur, spec)
 ("the court rulings", "1b", 0.0, 3.2, ("doc", "ca2001", [])),
 ("START", "2a", 0.0, 3.4, Q(1, "Who shot him?", "August 1992 · Dayton, Ohio")),
 ("august", "2a", 0.3, 4.2, DT("AUGUST 2, 1992 · ABOUT 2:00 A.M.", "Dayton, Ohio · a late run near the house")),
 ("and a couple weeks", "2b", 0.6, 4.4, ("rows", "That night, four versions", [("UPI", "Someone called out \u201cChris\u201d", "close range", ""),
      ("NCAA News", "A drive-by", "", ""), ("Sports Illustrated", "Someone sprang from the bushes", "", ""), ("Columbus Dispatch", "Three men", "his own account", "")])),
 ("doctors put", "2c", 0.0, 3.8, FG("20 pints", "of blood put back in him", "he lost about 10 · August 1992")),
 ("nobody ever got arrested", "2d", 0.0, 3.2, ("rows", "The case file", [("Arrests", "None", "", "x"), ("Suspects named", "None", "", "x"), ("Motive given", "None", "", "x")])),
 ("chris said it himself", "2d", 0.2, 3.6, QT("The simple fact that I don't know who did this\u2026", "Chris Nelloms", "after the shooting")),
 ("START", "3a", 0.0, 3.4, Q(2, "Was the shooting payback?")),
 ("was the shooting payback", "3a", 0.0, 3.4, CM("Judging by the date of the shooting and the age he started abusing that girl. They were abusing him for abusing her")),
 ("the shooting was", "3b", 0.0, 8.8, ("timeline", [("Aug 1992", "Shot", ""), ("1995", "Abuse begins", "per prosecutors"), ("Jul 1997", "Complaint", ""),
      ("May 1998", "Arrested", "")], "By the court record", [0, 1])),
 ("somebody who knew him", "3b", 0.0, 6.6, CM("That shooting was years before any those rape accusations. That happened at least 3-4 years earlier. Had nothing to do with that. Back then Dayton was a wild city.")),
 ("START", "3c", 0.0, 2.4, Q(3, "Steroids?")),
 ("people said he looked", "3c", 0.0, 2.6, CM("He looked like he was in his 30s in high school")),
 ("but they aint no", "3c", 0.0, 4.0, ("rows", "Steroids: the record", [("Failed tests", "None on record", "", "x"), ("Suspensions", "None", "", "x"), ("Reports", "None", "", "x")])),
 ("START", "4a", 0.0, 3.4, Q(4, "How did the case even start?", "July 1997 to May 1998")),
 ("the official complaint", "4a", 0.2, 3.4, DT("JULY 1, 1997", "Complaint filed · Montgomery County, Ohio")),
 ("police went to his", "4b", 0.2, 3.4, DT("MAY 1998 · A MONDAY MORNING", "Arrested at home · Trotwood, Ohio")),
 ("bond was", "4c", 0.0, 4.0, FG("$100,000", "bond", "he paid 10% · out in two days")),
 ("he was coaching at", "4c", 0.2, 3.6, IN("Wilberforce University", "Assistant track coach · suspended without pay", "1998")),
 ("START", "4d", 0.0, 4.8, QT("I know I'm innocent. It feels like someone has stabbed me in the back.", "Chris Nelloms", "The Lantern · May 1998")),
 ("and his old coach", "4d", 0.3, 4.4, IN("Russ Rogers", "His coach at Ohio State", "The Lantern · May 1998")),
 ("START", "5a", 0.0, 3.2, Q(5, "The trial", "January 1999 · Montgomery County Common Pleas Court")),
 ("the jury went out", "5b", 0.2, 2.8, FG("5 hours", "the jury deliberated", "over two days")),
 ("START", "5c", 0.0, 11.4, ("rows", "The verdict · January 8, 1999", [("7 counts", "Rape of a child under 13", "Guilty", "hi"),
      ("1 count", "Felonious sexual penetration", "Guilty", "hi"), ("1 count", "Attempted rape", "Not guilty", "x"), ("1 count", "Dropped by the state", "", "x")])),
 ("START", "5d", 0.0, 8.6, ("doc", "ca2001", [11, 12])),
 ("START", "6a", 0.0, 2.8, Q(6, "Sentencing", "February 12, 1999")),
 ("and he said he hoped", "6a", 0.0, 9.4, QT("I hope someone will have mercy on me and forgive me, and that my family will understand.", "Chris Nelloms", "sentencing · February 12, 1999")),
 ("she said nobody know", "6b", 0.0, 4.2, QT("Maybe one day I can forgive him.", "Her mother", "sentencing · February 1999")),
 ("START", "6c", 0.0, 5.6, QT("A man manipulated her, frightened her and scared her into keeping that secret for quite some time.", "Angela Frydman", "assistant prosecutor · February 1999")),
 ("four of them stacked", "6c2", 0.0, 4.6, FG("40 to life", "life on 8 counts, 4 of them back to back", "first parole eligibility: 2039")),
 ("START", "7a", 0.0, 3.4, Q(7, "Did they offer him a deal?")),
 ("did they offer him", "7a", 0.0, 2.6, CM("I swear they offered him a deal but he took it trial.")),
 ("in", "7a", 0.0, 11.2, ("rows", "The plea he turned down", [("2006", "3 years", "his account", ""), ("2006", "10 years", "Dayton Daily News", ""),
      ("1999", "100 years", "what he faced at trial", "hi"), ("Today", "40 to life", "what he got", "hi")])),
 ("he said he asked", "7b", 0.0, 5.4, QT("Why didn't you take that three-year plea and maybe you could have been home?", "Chris Nelloms", "Dayton Daily News · 2006")),
 ("START", "8a", 0.0, 3.4, Q(8, "Didn't he win his appeal?")),
 ("the ohio appeals court", "8a", 0.0, 7.4, ("rows", "Ohio Court of Appeals · Second District", [("Counts I-III, V", "The Kentucky acts", "thrown out: no jurisdiction", "x"),
      ("Counts VI, VIII-X", "The Dayton acts", "upheld", "hi")])),
 ("START", "8b", 0.0, 3.8, DT("JUNE 23, 2000", "Resentenced · same judge, same courtroom")),
 ("and the judge gave him", "8b", 0.0, 8.6, ("rows", "Before and after the appeal", [("Feb 1999", "8 life terms, 4 back to back", "40 to life", "hi"),
      ("Jun 2000", "4 life terms, back to back", "40 to life", "hi")])),
 ("START", "8c", 0.0, 7.8, ("doc", "ca2001", [7, 8, 9])),
 ("START", "8d", 0.0, 3.6, DT("APRIL 28, 2005", "U.S. Court of Appeals · Sixth Circuit")),
 ("to get around the", "8d", 0.0, 7.0, ("doc", "ca6", None)),
 ("START", "8e", 0.0, 5.8, ("doc", "ca6b", None)),
 ("after", "8e", 0.0, 5.0, ("timeline", [("Feb 1999", "Sentenced", ""), ("Jun 2000", "Resentenced", ""), ("2000", "New trial denied", ""),
      ("Apr 2005", "Federal appeal lost", ""), ("2005 to now", "Nothing filed", "")], "His appeals", [4])),
 ("START", "9a", 0.0, 3.0, Q(9, "The people who knew him")),
 ("i got comments", "9a", 1.2, 6.8, CM("Those that know him have never seen any side of him that was mean spirited, aggressive or angry. He has always been kind and helpful. He was very involved as a parent as well.")),
 ("START", "9b", 0.0, 3.6, DT("2006", "Dayton Daily News · front page")),
 ("START", "9c", 0.0, 4.3, QT("I wanted to let the public know that Chris Nelloms is not innocent.", "His daughter, age 19", "Dayton Daily News · 2006")),
 ("she said he dont", "9c", 0.0, 2.8, QT("What he fails to realize is he's ruined my life.", "His daughter, age 19", "Dayton Daily News · 2006")),
 ("and she said there", "9c", 0.0, 3.8, QT("There was evidence. I just want people to know that I'm not a liar.", "His daughter, age 19", "Dayton Daily News · 2006")),
 ("a jury", "9d", 0.0, 8.4, ("rows", "Where I stand", [("1999", "A jury", "guilty", "hi"), ("1999", "The judge", "40 to life", "hi"),
      ("2000-2005", "Every appeal", "conviction kept", "hi"), ("2006", "She went on the record", "age 19", "hi")])),
 ("START", "10a", 0.0, 2.6, Q(10, "Where is he now?")),
 ("inmate", "10a", 0.0, 4.0, FG("A372261", "Ohio inmate number", "a prison in central Ohio · age 55")),
 ("back in", "10a", 0.0, 4.0, QT("I'm on merit status, so we're first to call for chow.", "Chris Nelloms", "Dayton Daily News · 2006")),
 ("START", "10b", 0.0, 5.0, FG("2038", "first parole hearing", "December 2038 · he'll be 67")),
 ("his two ohio", "10b", 0.0, 7.6, ("rows", "Ohio high school records · June 2, 1990", [("200 m", "20.47", "still standing", "hi"), ("400 m", "45.59", "still standing", "hi")])),
]
SFX_ = [("guilty", "5c", "gavel", 0.32), ("START", "10a", "cell", 0.30), ("START", "6c2", "boom", 0.30)]
AMB_ = [("2a", "3a", "amb_night", 0.12), ("5a", "7a", "amb_court", 0.10)]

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
