"""EDL for "What Happened To Quincy Hall?" (Dec 2026). Identity THE DRIFT (qh_kinds.py): gold for the fast years, rust for the slide;
signature kind `drift` (a fence-line time scale 43 to 47 s with his races as posts and the 46.82 high school record dashed).
Angle (user): what happened to the Olympic champ. Opinion from his own words: ran the final hurt, never got it right, trains alone,
got comfortable, and his camp chose silence. No countries in the VO; places on screen only.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part; "END" closes the video."""
from broll_qh import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Quincy Hall's", "Quincy Hall's"), ("finna", "finna"), ("feeling", "final")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Rome 2025 mixed zone (Golden Gala wall = audio only over the fan-shot Paris final, words on screen)
PRE_SB = ("insidelane_rome", 34.20, 43.20, "The Inside Lane",
          dict(vsrc="arz_final", vss=48.0, quote="You don't know what I'm talking about, but it's coming down this year.",
               who="Quincy Hall, June 2025", qtone="coming down", subs=0))
SB_LIST = [
    # 2d "...trainin' by hisself." -> his own version
    L("^", "3a", "waymaker", 272.8, 294.0, **NM("Quincy Hall", "Olympic 400m champion", "Waymaker, 2024")),
    # 3a "...here go what he talkin' 'bout." -> fishing, horses, 20 dogs
    L("^", "3b", "citius_trials", 138.24, 157.4, **NM("Quincy Hall", "minutes after winning the 2024 Trials", "CITIUS MAG")),
    L("^", "3b", "citius_trials", 158.0, 160.3, raw=1),
    # 3b "...like no superstar." -> the grill
    L("^", "3c", "br_grill", 33.34, 43.8, **NM("Quincy Hall", "on his gold grill", "Bleacher Report")),
    # 3c "...skipped right past." -> the injury he ran through
    L("^", "3d", "citius_semi", 76.86, 100.36, **NM("Quincy Hall", "2024 Trials, before the final", "CITIUS MAG")),
    # 4a "...Gold." -> get home, Q
    L("^", "4b", "usatoday", 27.5, 40.12, **NM("Quincy Hall", "after the Olympic final", "USA TODAY")),
    # 4c "...what really happened in dat final." -> the hamstring
    L("^", "4d", "waymaker", 99.11, 125.11),
    # 4d "...four by four" -> fragile
    L("^", "4e", "nightcap", 1312.0, 1317.8, raw=1, **NM("Quincy Hall", "August 2024", "Nightcap")),
    # 5d "...real honest 'bout dat." -> money
    L("^", "6a", "waymaker", 1152.89, 1159.83),
    L("^", "6a", "nightcap", 320.77, 323.23),
    # 6b "...he tell a reporter dis." -> weight (Golden Gala wall: audio only)
    L("^", "6c", "insidelane_rome", 16.84, 30.96, vsrc="citius_semi", vss=60.0, subs=0,
      quote="I was 159 before I ran that race, now I'm 171. We just got our weight up.", who="Quincy Hall, June 2025", qtone="171"),
    # 7a "...coach in California." -> phone in hand
    L("^", "7b", "waymaker", 217.39, 239.35),
    # 7c "...in dat same talk." -> comfortable
    L("^", "7d", "waymaker", 787.40, 802.18),
    # 7d "...da trail rides." -> dog company, horses
    L("^", "8a", "waymaker", 1009.65, 1019.23),
    # 9a "...gold in twenty twenty-eight." -> still training
    L("^", "9b", "trailride26", 155.96, 161.72, raw=1, **NM("Quincy Hall", "2026", "YouTube vlog")),
    # close: you only lose when you quit
    L("END", "9d", "usatoday", 40.56, 54.06),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", delta="", tone="sodium": O(t, dur, ("number", v, lab, sub, delta, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    D = lambda t, dur, text, sub="": O(t, dur, ("date", text, sub))
    DR = lambda t, dur, pts, header="", foot="": O(t, dur, ("drift", pts, header, foot))
    CM = lambda t, dur, rows, header, upto=None, foot="": O(t, dur, ("claims", rows, header, upto, foot))
    CK = lambda t, dur, v, where="", when="": O(t, dur, ("clock", v, where, when))
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    VS = lambda t, dur, *x: O(t, dur, ("versus",) + x)
    P = PART
    GST = [("Due to some circumstances.", "His own post, April 2025", "coral"),
           ("A small injury.", "His agent, same week", "coral"),
           ("Makes more sense to focus on the 400.", "Same agent, days later", "coral")]
    # ---- hook
    IN(P["1a"] + 3.0, 4.2, "Quincy Hall", "Olympic 400m champion", "Paris 2024")
    CK(P["1a"] + 8.0, 5.0, "46.47", "U.S. championships heat", "July 23, 2026  /  16th overall")
    VS(P["1b"] + 6.0, 6.5, "Paris 2024", "43.40", "2026 best", "45.51", "two years later")
    title(P["1c"] + 1.0, 4.4, "", "What happened to Quincy Hall?")
    # ---- 1 roots
    chapter(P["2a"] - 0.05, 1, "Kansas City")
    D(P["2a"] + 4.0, 4.5, "Raytown South High School", "2016 Missouri state 400m champion")
    N(P["2a"] + 9.0, 4.5, "46.82", "high school state record", "age 17")
    D(P["2b"] + 0.5, 4.5, "College of the Sequoias", "junior college  /  state titles")
    IN(P["2b"] + 7.0, 4.4, "University of South Carolina", "2019 NCAA 400m hurdles champion", "Gamecocks")
    TL(P["2c"] + 1.0, 5.5, "As a pro hurdler", [("48.10", "personal best"), ("0", "U.S. teams made")], "", "steel")
    N(P["2d"] + 4.0, 5.0, "44.37", "bronze, 2023 World Championships", "personal best  /  Budapest")
    # ---- 2 the Olympic year
    chapter(P["3a"] - 0.05, 2, "The good year")
    N(P["3a"] + 3.0, 4.5, "44.17", "U.S. Olympic Trials champion", "Eugene  /  June 23, 2024")
    Q(P["3e"] + 3.6, 5.4, "The only reason I wouldn't use the current U.S. champion is because I don't think he would be a starter.",
      "Noah Lyles, July 2024", "starter")
    Q(P["3f"] + 0.5, 5.5, "My blocks ready anytime you feel like you can beat me in the 400.", "Quincy Hall on X, July 2024", "blocks ready")
    # ---- 3 the final
    chapter(P["4a"] - 0.05, 3, "The gold, on one leg")
    CK(P["4a"] + 8.5, 4.5, "43.40", "Olympic 400m final", "Paris  /  August 7, 2024")
    TL(P["4b"] + 0.5, 6.0, "Olympic 400m, U.S. men", [("2008", "LaShawn Merritt"), ("2024", "Quincy Hall")], "16 years in between", "sodium")
    Q(P["4e"] + 0.2, 5.5, "I've never really been able to work on my foot speed because I'm fragile.", "Quincy Hall, Nightcap, August 2024", "fragile")
    # ---- 4 the money
    chapter(P["5a"] - 0.05, 4, "The money")
    IN(P["5a"] + 3.0, 4.4, "Grand Slam Track", "Michael Johnson's league", "signed late 2024")
    CM(P["5b"] + 3.0, 9.0, GST, "Why he left Grand Slam Track")
    N(P["5c"] + 2.0, 4.5, "45.87", "Noah Lyles, first 400 of 2025", "")
    # ---- 5 vanished
    chapter(P["6a"] - 0.05, 5, "Gone")
    N(P["6a"] + 3.0, 5.0, "45.99", "8th of 8", "first race of 2025", "", "rust")
    N(P["6b"] + 2.5, 4.5, "44.22", "a win", "Rome  /  June 6, 2025")
    D(P["6c"] + 0.5, 5.0, "June 6, 2025", "his last race for almost a year")
    Q(P["6d"] + 3.0, 6.0, "Hate to say it but I won't be running due to an injury, but I'll be back.", "Quincy Hall, Instagram story, July 2025", "I'll be back")
    TL(P["6e"] + 0.3, 5.0, "2025", [("OUT", "U.S. championships"), ("OUT", "World Championships, Tokyo")], "", "rust")
    Q(P["6e"] + 6.0, 4.0, "We don't want to give any information until we really have to.", "his agent", "any information")
    # ---- 6 alone
    chapter(P["7a"] - 0.05, 6, "By himself")
    D(P["7a"] + 4.0, 5.0, "Columbia, South Carolina", "his coach: California")
    Q(P["7d"] + 0.2, 4.5, "When you get comfortable... that stuff starts going back down.", "Quincy Hall", "comfortable")
    # ---- 7 2026
    chapter(P["8a"] - 0.05, 7, "2026")
    N(P["8a"] + 3.0, 5.0, "45.54", "8th of 8", "first race back, May 2026", "", "rust")
    N(P["8b"] + 6.0, 4.5, "45.51", "7th", "Clyde Hart 400m, College Station", "", "rust")
    CK(P["8d"] + 3.0, 5.5, "46.47", "U.S. championships, heat 3", "6th  /  16th overall  /  no final")
    DR(P["8e"] + 1.0, 11.0, [(43.40, "Olympic final"), (44.17, "Trials 2024"), (44.22, "June 2025"), (45.51, "May 2026"), (46.47, "nationals 2026")],
       "Two years, three seconds", "Not even four tenths faster than he was at 17.")
    # ---- close
    chapter(P["9a"] - 0.05, 8, "What's next")
    D(P["9a"] + 3.0, 3.8, "LA 2028", "his next target")
    title(P["9d"] + 6.0, 5.0, "", "Was that one night the whole story?")
