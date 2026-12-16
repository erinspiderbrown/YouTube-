"""EDL for the Sam Blaskowski video (Dec 2026). Identity "TIMESTAMP" (sb_kinds.py): race-clock red vs phone-screen blue-white.
Shape: cold open on Sam happy about his 9.89 (CITIUS) -> 1 who he was, and that I exposed him -> 2 D3, airport, YMCA -> 3 Star Athletics,
the 9.89, Wisconsin news -> 4 Poland -> 5 the Snap video (bleeped) -> 6 it gets worse (DMs, pool post) -> 7 the silence, Gatlin, Nike
-> 8 the AI apology -> 9 dropped by Star Athletics -> 10 defenders vs me, Jojo -> 11 where he at now -> close on my "come talk to me".
All footage is vertical (phone object). Footage rules: CITIUS Poland interview has a Diamond League / World Athletics logo wall:
AUDIO ONLY over other B-roll. No NBC/Olympic/DL/RunnerSpace/Flo/NCAA broadcasts used. The slur is never audible (snapb.mp4 is
muffled + bleeped, overlay text pixelated); profanity in clips is avoided by the cut points.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
TAGS = {"race_989_fan": "fan video · Music City Track Carnival, May 30, 2026", "d3_record": "UW-La Crosse · D3 100m record, 10.05",
        "citius_interview": "CITIUS Mag podcast", "citius_poland": "CITIUS Mag", "wtmj_news": "WTMJ 620 · Wisconsin's Midday News",
        "expose_original": "@TheErinBrown · September 14, 2026", "snapb": "Snapchat video · posted by @TheErinBrown, Sept 14, 2026",
        "deeper_screenshot": "@TheErinBrown · September 17, 2026", "apology": "@TheErinBrown · September 24, 2026",
        "dropped": "@TheErinBrown · September 23, 2026", "youtuber_defending": "@TheErinBrown, responding to Coach Rob",
        "friend_interview": "@TheErinBrown · interview with Jojo", "gatlin_short": "Justin Gatlin · Track Buzz", "gatlin_full": "Track Buzz",
        "user_aoty": "@TheErinBrown", "user_wisconsin": "@TheErinBrown", "user_protected": "@TheErinBrown", "user_ghost": "@TheErinBrown",
        "ph_race": "fan video · May 30, 2026", "ph_snap": "Snapchat video · posted by @TheErinBrown", "ph_dennis": "Instagram · @samblaskowski",
        "ph_pool": "Snapchat story · sent to @TheErinBrown"}
CROPS_ = {}
VERTCROP = set(); LAND = set()
BANNED_ = {"citius_poland": [(0, 999)]}   # logo wall: never shown, audio only (vsrc)

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Sam the weekend he ran 9.89, happy (CITIUS)
PRE_SB = ("citius_interview", 21.70, 32.95, TAGS["citius_interview"], dict(subs=1, raw=1, subfix=[("nine nines", "9.9s"), ("nine eight", "9.8")]))
SB_LIST = [
    # 2b: the airport job, in his own words
    L("He said he learned", "2b", "citius_interview", 959.50, 966.20, raw=1, **NM("Sam Blaskowski", "on CITIUS Mag", "June 2026")),
    # 2b -> 2c: the YMCA line
    L("^", "2c", "citius_interview", 549.80, 557.95, raw=1),
    # 3c: the race itself, natural sound
    L("Wind legal", "3c", "race_989_fan", 0.0, 13.5, raw=1, subs=0),
    # 5b -> 5c: the Snap (muffled + bleeped, overlay pixelated), caption says what it is
    L("^", "5c", "snapb", 0.0, 5.8, raw=1, subs=0, en=[(0.3, "[N-word]  [N-word]  [N-word]")]),
    # 5c -> 6a: my first post
    L("^", "6a", "expose_original", 4.20, 9.55, raw=1, subfix=[("Sam.", "Sam.")]),
    # 6a -> 6b: people from his college coming to me (Jojo interview, my words)
    L("^", "6b", "friend_interview", 551.85, 574.40, raw=1, subfix=[("store", "story")]),
    # 6c -> 6d: the pool post, me reading it
    L("^", "6d", "deeper_screenshot", 86.85, 98.85, raw=1),
    # 8b -> 9a: the AI checker
    L("^", "9a", "apology", 22.45, 29.25, raw=1, subfix=[("100%", "100%")]),
    # 9b -> 10a: dropped
    L("^", "10a", "dropped", 118.70, 130.60, raw=1, subfix=[("star athletics", "Star Athletics")]),
    # 10a -> 10b: Coach Rob forgives him, then my answer
    L("^", "10b", "youtuber_defending", 150.40, 156.05, raw=1, subfix=[("Blackhouse", "Blaskowski")], **NM("Coach Rob", "YouTube", "")),
    L("^", "10b", "youtuber_defending", 158.60, 182.95, raw=1, **NM("Erin Brown", "@TheErinBrown", "")),
    # 10c -> 11a: Jojo
    L("^", "11a", "friend_interview", 455.80, 470.85, raw=1, **NM("Jojo", "went to high school with Sam", "")),
]
EXTRA_SB = []   # filled below once the WTMJ / Poland / Gatlin transcripts are read
try:
    from edl_sb_extra import EXTRA
    SB_LIST += [L(*e[:5], **e[5]) for e in EXTRA]
except ImportError: pass
SB_LIST.append(L("END", "11d", "apology", 79.05, 112.75, raw=1, subfix=[("Aaron", "Erin")]))

SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1); BL = dict(blur=1)
R_ = dict(px=1400)   # phone on the right, graphics on the left
BEATS = {
    "1a": [("+0", "race_989_fan", 1.0, dict(slow=0.6, px=1400)), ("+7.5", "wtmj_news", 33.0, R_), ("+11.5", "wtmj_news", 42.0, {})],
    "1b": [("+0", "user_ghost", 5.0, BW), ("+5", "citius_interview", 300.0, BW), ("+10", "expose_original", 22.0, {})],
    "1c": [("+0", "user_protected", 62.0, {}), ("+4", "ph_snap", 0.0, BL), ("+7.5", "apology", 19.0, {})],
    "2a": [("+0", "wtmj_news", 52.0, {}), ("+5", "d3_record", 0.0, dict(px=1400)), ("+11", "user_wisconsin", 12.0, {}), ("+15", "d3_record", 4.0, SL)],
    "2b": [("+0", "citius_interview", 900.0, {}), ("+6", "wtmj_news", 60.0, {}), ("+10", "user_wisconsin", 20.0, {})],
    "2c": [("+0", "citius_interview", 200.0, {}), ("+5", "user_protected", 20.0, {}), ("+10", "wtmj_news", 44.0, {})],
    "3a": [("+0", "ph_dennis", 0.0, dict(px=1400)), ("+5", "wtmj_news", 33.0, {}), ("+9.5", "user_ghost", 26.0, {})],
    "3b": [("+0", "deeper_screenshot", 4.0, {}), ("+5", "wtmj_news", 36.0, SL)],
    "3c": [("+0", "user_protected", 24.0, {}), ("+5", "ph_race", 0.0, dict(px=1400)), ("Wind legal", "race_989_fan", 8.0, dict(slow=0.5, px=1400))],
    "3d": [("+0", "wtmj_news", 2.0, {})],
    "4a": [("+0", "citius_interview", 1130.0, {}), ("+6", "user_protected", 64.0, {}), ("+11", "wtmj_news", 56.0, BW)],
    "4b": [("+0", "citius_interview", 1500.0, BW)],
    "5a": [("+0", "expose_original", 16.0, {}), ("+5", "deeper_screenshot", 40.0, dict(px=1400))],
    "5b": [("+0", "ph_snap", 0.0, dict(px=1400, blur=1)), ("+7", "ph_snap", 2.0, BW)],
    "5c": [("+0", "expose_original", 70.0, dict(px=1400))],
    "6a": [("+0", "deeper_screenshot", 12.0, {}), ("+5", "deeper_screenshot", 41.0, dict(slow=0.5)), ("+9", "user_wisconsin", 31.0, {})],
    "6b": [("+0", "deeper_screenshot", 44.0, dict(px=1400))],
    "6c": [("+0", "deeper_screenshot", 52.0, {}), ("+5", "ph_pool", 0.0, dict(px=1400)), ("+10", "ph_pool", 2.0, dict(px=1400, slow=0.5))],
    "6d": [("+0", "ph_pool", 4.0, BW)],
    "7a": [("+0", "ph_dennis", 2.0, BW), ("+5", "user_ghost", 27.0, {}), ("+10", "gatlin_full", 40.0, {})],
    "7b": [("+0", "user_protected", 30.0, BW)],
    "8a": [("+0", "apology", 1.0, dict(px=1400)), ("+8", "apology", 40.0, {})],
    "8b": [("+0", "apology", 18.0, {})],
    "9a": [("+0", "ph_dennis", 3.0, dict(px=1400))],
    "9b": [("+0", "deeper_screenshot", 6.0, BW), ("+5", "user_ghost", 28.0, BWS)],
    "10a": [("+0", "user_ghost", 90.0, {}), ("+5", "youtuber_defending", 100.0, {})],
    "10b": [("+0", "ph_pool", 1.0, dict(px=1400, bw=1)), ("+6", "ph_snap", 1.0, BW)],
    "10c": [("+0", "friend_interview", 110.0, {})],
    "11a": [("+0", "citius_interview", 1140.0, BW), ("+6", "user_protected", 65.0, {})],
    "11b": [("+0", "user_ghost", 8.0, BW)],
    "11c": [("+0", "race_989_fan", 6.0, BWS)],
    "11d": [("+0", "expose_original", 0.5, {}), ("+5", "ph_snap", 3.0, BW)],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    POST = lambda t, dur, *x: O(t, dur, ("post",) + x)
    ST = lambda t, dur, *x: O(t, dur, ("statement",) + x)
    # ---- 1 open
    number(PART["1a"] + 0.4, 5.0, "9.89", "100 meters · wind +1.5", "Music City Track Carnival · May 30, 2026")
    IN(PART["1a"] + 7.6, 3.8, "Sam Blaskowski", "Nike athlete", "Star Athletics")
    date(PART["1b"] + 0.2, 3.6, "Four months later", "No training group")
    title(PART["1b"] + 10.2, 3.8, "@TheErinBrown", "I'm the one that exposed him.")
    # ---- 2 D3, airport
    chapter(PART["2a"] - 0.05, 1, "La Crosse")
    title(PART["2a"] + 6.0, 4.6, "Division 3 · UW-La Crosse", "14 national titles")
    number(PART["2a"] + 13.8, 4.2, "10.05", "Fastest time in Division 3 history", "UW-La Crosse")
    # ---- 3 Star Athletics, 9.89
    chapter(PART["3a"] - 0.05, 2, "Star Athletics")
    IN(PART["3a"] + 3.2, 4.2, "Dennis Mitchell", "coach, Star Athletics", "Clermont, Florida")
    date(PART["3c"] + 0.2, 4.0, "May 30, 2026", "Cleveland, Tennessee")
    number(PART["3c"] + 5.2, 4.6, "9.89", "Wind legal · +1.5", "Fastest man in America at the time, second fastest in the world")
    # ---- 4 Poland
    title(PART["4a"] + 1.0, 4.6, "Blaskowski", "Great-grandparents came over from Poland in 1905")
    number(PART["4a"] + 10.5, 3.8, "10.14", "racing overseas", "after skipping the US championships")
    # ---- 5 the video
    chapter(PART["5a"] - 0.05, 3, "The video")
    POST(PART["5b"] + 0.3, 6.6, "Snapchat · high school", "Sam, singing along", "The N-word. Over and over.")
    date(PART["5c"] + 0.2, 4.0, "September 14, 2026", "The video goes up")
    # ---- 6 worse
    chapter(PART["6a"] - 0.05, 4, "It gets worse")
    POST(PART["6c"] + 0.3, 6.0, "Snapchat story · public", "Posted for everybody to see")
    quote(PART["6c"] + 10.4, 5.0, "Why can't Black people swim?", "Sam's Snapchat story")
    # ---- 7 silence
    title(PART["7a"] + 9.0, 4.4, "Only one big name spoke up", "Justin Gatlin")
    title(PART["7b"] + 0.2, 4.4, "Nike", "No statement. Still nothing.")
    # ---- 8 apology
    chapter(PART["8a"] - 0.05, 5, "The apology")
    ST(PART["8a"] + 2.9, 11.6, "Sam Blaskowski", "Instagram · September 23, 2026",
       ["There is no excuse for that kind of language.", "I take full ownership.", "I am embarrassed and ashamed…",
        "…rebuild the bridges of trust I damaged."], (0, 2))
    # ---- 9 dropped
    ST(PART["9a"] + 1.0, 9.6, "Star Athletics", "Statement · September 23, 2026",
       ["Star Athletics does not condone racism,", "discrimination or bullying of any kind…", "the appropriate next steps is to have",
        "Sam Blaskowski leave Star Athletics."], (2, 3))
    # ---- 10 defenders
    chapter(PART["10a"] - 0.05, 6, "The defense")
    quote(PART["10b"] + 0.4, 5.6, "He typed it, he looked at it, and he hit post.", "")
    # ---- 11 now
    chapter(PART["11a"] - 0.05, 7, "Where he at now")
    title(PART["11a"] + 6.0, 5.0, "Citizenship · pending", "European Indoors, March 2027")
    number(PART["11c"] + 0.4, 4.4, "9.85", "Lachlan Kennedy · July 2026", "not the fastest white man any more")
    for p in ("5b", "6c"): SFX(PART[p] + 0.2, "phone", 0.30)
    SFX(PART["1a"] + 0.3, "shutter", 0.22)
