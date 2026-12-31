"""EDL for "Butch Reynolds" (Dec 2026). Identity "THE DOCKET" (br_kinds.py).
Shape: cold open on Butch ("$27.3 million ... didn't get a penny") -> Akron, the 43.86 sign, Zurich 43.29 -> Monte Carlo test,
H5/H6 -> cleared twice -> IAAF panel -> Supreme Court -> trials -> $27,356,008 -> 1993 comeback, Nebiolo hands him gold ->
vacated -> close on "clear my name".
Footage rules: no NBC / Olympic / World Championships / Diamond League / RunnerSpace / Flo / NCAA / ESPN broadcasts.
Race footage: Zurich 1988 + 1990 (Weltklasse, pre-Diamond League, re-uploads), 1988 US Trials (Spanish TVE re-upload),
1993 USA Championships (TNT). Documents are re-typed from the court records (citations on screen).
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
import json
SB = json.load(open("/home/user/YouTube-/projects/butch-reynolds/sb_picks.json"))
WC = "Wikimedia Commons"
TAGS = {"bolt": "The Bolt Podcast", "pm": "Pro Mindset podcast", "wh": "Wharton School talk · University of Pennsylvania",
        "z88": "Weltklasse Zürich · August 17, 1988", "lag": "Weltklasse Zürich · August 17, 1988",
        "t88": "TVE · U.S. Olympic Trials · 1988", "u93": "TNT · USA Championships · 1993", "u93i": "TNT · USA Championships · 1993",
        "z90": "Weltklasse Zürich · 1990",
        "ph_scotus": f"photo: {WC} · CC BY-SA 4.0", "ph_doors": f"photo: {WC} · CC BY-SA 4.0",
        "ph_stevens": "photo: Steve Petteway · U.S. Supreme Court", "ph_evans": f"Lee Evans · photo: {WC} · CC BY-SA 2.0",
        "ph_mj": f"Michael Johnson · photo: Barcex · {WC} · CC BY-SA 4.0", "ph_osu": f"Ohio Stadium · photo: {WC} · CC BY-SA 4.0",
        "ph_akron": f"Akron, Ohio · photo: {WC} · CC0", "ph_court": f"U.S. courthouse, Columbus · photo: {WC} · CC BY-SA 4.0",
        "ph_monaco": f"Stade Louis II, Monaco · photo: {WC}", "ph_sign": "",
        "ph_ban": "re-typed from news reports · November 1990", "ph_aaa": "re-typed from the AAA decision · June 1991",
        "ph_iaaf": "re-typed from news reports · May 1992", "ph_order": "Reynolds v. IAAF, 505 U.S. 1301 (1992)",
        "ph_judg": "Reynolds v. IAAF · S.D. Ohio · December 3, 1992", "ph_appeal": "Reynolds v. IAAF, 23 F.3d 1110 (6th Cir. 1994)"}
CROPS_ = {"pm": "crop=iw/2:ih*0.78:iw/2:0"}   # Butch's half of the split screen, above the uploader's burned-in captions
VERTCROP = {"pm"}; LAND = set()
# lag: intro graphics + uploader title card (0-56), Olympic lower-third interview (530-); z90: results graphic
BANNED_ = {"lag": [(0, 56.5), (528.0, 999)], "z90": [(30.0, 82.0)]}

BR = "Butch Reynolds"
def sb(k, **o): s = SB[k]; return s["src"], s["a"], s["b"]
SRCN = {"br_bolt_podcast": "bolt", "br_promindset": "pm", "br_wharton_talk": "wh", "br_usa93": "u93"}
def SBX(k):
    s = SB[k]; return SRCN[s["src"]], s["a"], s["b"]
NAME_BOLT = (BR, "400m world record holder, 1988 – 1999", "The Bolt Podcast")
_s1 = SBX("S1")
PRE_SB = (_s1[0], _s1[1], _s1[2], TAGS["bolt"], dict(raw=1, subs=1, name=NAME_BOLT))
def L(ph, part, k, **o):
    src, a, b = SBX(k); o.setdefault("raw", 1); o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS[src], o)
SB_LIST = [
    L("^", "2c", "S2"),
    L("^", "3b", "S3", vsrc="z90", vss=82.0, slow=0.8, name=(BR, "speaking at the Wharton School", "University of Pennsylvania")),
    L("^", "3c", "S4", vsrc="lag", vss=313.0, bw=1),
    L("^", "4b", "S5", name=(BR, "today", "Pro Mindset podcast")),
    L("^", "5a", "S6"),
    L("^", "5a", "S7"),
    L("^", "5b", "S8"),
    L("^", "6a", "S9"),
    L("^", "6b", "S10"),
    L("^", "7a", "S11", vsrc="z88", vss=26.0, bw=1),
    L("^", "9a", "T93", name=("TNT broadcast", "USA Championships", "June 1993")),
    L("^", "10a", "S12", vsrc="u93", vss=300.0, slow=0.7),
    L("^", "10b", "S13", vsrc="ph_judg", vss=0.0),
    L("^", "10b", "S14"),
    L("^", "11a", "S17", vsrc="ph_scotus", vss=0.0, bw=1),
    L("^", "11b", "S18"),
    L("END", "12a", "S16"),
]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1); BL = dict(blur=1)
BEATS = {
    "1a": [("+0", "z88", 112.0, SLB), ("a judge in ohio", "ph_court", 0.0, {}), ("27 million", "z88", 130.0, BWS), ("the crazy part", "z88", 156.0, BW),
           ("never even heard", "lag", 57.0, {}), ("fastest man alive", "lag", 455.0, SL)],
    "1b": [("+0", "z90", 98.0, BWS), ("supreme court", "ph_scotus", 0.0, {}), ("walk off", "ph_appeal", 0.0, {}), ("hold you", "bolt", 1700.0, {}),
           ("by the end", "bolt", 2000.0, {})],
    "2a": [("+0", "ph_akron", 0.0, {}), ("junior college", "t88", 25.0, SL), ("ohio state", "ph_osu", 0.0, {}), ("little sign", "ph_sign", 0.0, {}),
           ("lee evans", "ph_evans", 0.0, {}), ("thin air", "z88", 69.0, SL), ("nobody had touched", "z88", 78.0, {}), ("put it on your wall", "ph_sign", 3.0, {})],
    "2b": [("+0", "z88", 8.0, {}), ("packed stadium", "z88", 26.0, {}), ("banging on the boards", "z88", 87.0, SL)],
    "2c": [("+0", "lag", 455.0, {}), ("half a second", "z88", 104.0, SLB), ("stood for 20 years", "lag", 370.0, SL), ("a month later", "t88", 0.0, {}),
           ("silver", "t88", 25.0, SL), ("24 years old", "lag", 142.0, SL), ("face of the event", "z88", 148.0, {})],
    "3a": [("+0", "ph_monaco", 0.0, {}), ("finish third", "z90", 197.0, {}), ("random drug test", "z90", 98.0, BW), ("regular stuff", "z90", 82.0, {}),
           ("tested 5 times", "z90", 115.0, SL), ("honeymoon", "bolt", 2400.0, {}), ("his agent", "z90", 296.0, BWS)],
    "3b": [("+0", "z88", 156.0, BWS), ("one lawyer", "ph_ban", 0.0, BW), ("already out there", "z90", 115.0, BWS)],
    "3c": [("+0", "z90", 98.0, BL), ("banned him", "ph_ban", 0.0, {}), ("medical side", "ph_ban", 4.0, {}), ("none at all", "z90", 115.0, BWS)],
    "4a": [("+0", "z90", 181.0, {}), ("a week after", "z90", 197.0, SL), ("clean", "z90", 280.0, SL)],
    "4b": [("+0", "ph_ban", 2.0, BW), ("labeled h5", "z90", 98.0, BL), ("lab director", "ph_ban", 5.0, BW), ("unlucky", "z88", 156.0, BWS)],
    "4c": [("+0", "z88", 0.0, BWS), ("experts said", "pm", 1230.0, {}), ("same person", "z90", 82.0, BWS)],
    "5a": [("+0", "bolt", 2600.0, {}), ("right way", "pm", 1100.0, {}), ("june of 91", "ph_aaa", 0.0, {}), ("strong evidence", "ph_aaa", 4.0, {}),
           ("neither one", "z90", 82.0, SL), ("review board", "ph_court", 3.0, {}), ("cleared them too", "z88", 121.0, SL)],
    "5b": [("+0", "ph_iaaf", 0.0, {}), ("american rulings", "z90", 148.0, BW), ("their own panel", "z90", 164.0, BWS), ("guilty", "ph_iaaf", 5.0, {}),
           ("no appeal", "z88", 156.0, BWS), ("only rules", "z90", 115.0, BWS)],
    "6a": [("+0", "ph_court", 0.0, {}), ("olympic trials", "t88", 60.0, BW), ("federal judge", "ph_court", 4.0, {}), ("same night", "z88", 0.0, BWS),
           ("straight to the supreme court", "ph_doors", 0.0, {})],
    "6b": [("+0", "ph_stevens", 0.0, {}), ("full supreme court", "ph_order", 0.0, {}), ("end of it", "ph_scotus", 3.0, {}), ("contaminated", "t88", 94.0, BWS),
           ("lose your own olympics", "t88", 60.0, BW)],
    "7a": [("+0", "t88", 128.0, SL), ("first round", "t88", 135.0, {}), ("semi-final", "t88", 145.0, {}), ("his best since", "t88", 94.0, SL),
           ("in the final", "t88", 150.0, SL), ("caught at the line", "t88", 163.0, SLB), ("fifth", "t88", 110.0, BW), ("relay alternate", "z90", 115.0, BW),
           ("dropped him", "t88", 42.0, BWS), ("four more months", "ph_ban", 0.0, BW)],
    "8a": [("+0", "ph_court", 0.0, {}), ("lost races", "lag", 171.0, BWS), ("lost endorsements", "z88", 130.0, BW), ("lost his name", "z90", 82.0, BW),
           ("show up to court", "ph_court", 5.0, {})],
    "8c": [("+0", "ph_court", 2.0, {}), ("default judgment", "z88", 130.0, BWS), ("ill will", "ph_judg", 0.0, {})],
    "8b": [("+0", "ph_court", 3.0, {}), ("big sponsors", "u93", 207.0, {}), ("paying attention", "u93", 290.0, SL), ("walked into court", "ph_court", 0.0, {}),
           ("he said no", "ph_judg", 5.0, {})],
    "9a": [("+0", "u93i", 92.0, {}), ("world indoor title", "u93", 188.0, {}), ("world championships", "u93", 207.0, {}), ("michael johnson", "u93", 0.0, {}),
           ("relay team", "u93", 230.0, SL), ("still stand", "u93", 260.0, SL)],
    "9b": [("+0", "u93i", 92.0, BWS), ("primo", "u93", 350.0, {})],
    "10a": [("+0", "ph_appeal", 0.0, {}), ("threw out", "z88", 156.0, BWS), ("not cause", "z88", 0.0, BWS), ("personal jurisdiction", "ph_appeal", 3.0, {}),
            ("paperwork reason", "ph_appeal", 6.0, {}), ("one penny", "z90", 115.0, BWS)],
    "10b": [("+0", "ph_scotus", 0.0, BW), ("arbitrator", "lag", 313.0, BWS), ("own federation", "z88", 121.0, BWS)],
    "10c": [("+0", "z88", 130.0, BWS), ("none of it mattered", "lag", 171.0, BWS), ("accused", "z90", 98.0, BWS), ("judge on their own", "z90", 164.0, BWS)],
    "11a": [("+0", "u93", 230.0, {}), ("95", "u93", 250.0, SL), ("96", "t88", 128.0, BW), ("hamstring", "t88", 42.0, BWS), ("11 years", "lag", 455.0, SL),
            ("michael johnson", "ph_mj", 0.0, {}), ("retired", "z88", 148.0, SL), ("ain't nobody ever", "z88", 165.0, BWS)],
    "11b": [("+0", "bolt", 600.0, {}), ("family", "bolt", 1000.0, {}), ("same story", "pm", 700.0, {}), ("36 years later", "bolt", 3400.0, {})],
    "12a": [("+0", "z88", 112.0, SLB), ("drug cases", "lag", 171.0, BWS), ("circled numbers", "ph_ban", 2.0, BL), ("every court", "ph_scotus", 0.0, {}),
            ("ain't a cheater", "lag", 483.0, SL), ("couldn't admit", "ph_iaaf", 0.0, BW), ("fastest man in the world", "lag", 455.0, SL),
            ("proving", "z88", 0.0, SL), ("let me know", "bolt", 2600.0, {})],
}

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    NUM = lambda t, dur, *a_: O(t, dur, ("number",) + a_)
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    AMBQ = lambda t0, t1, nm, g: O(t0, t1 - t0, ("amb", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    at = lambda ph, p: T(ph, p)
    CH = lambda p, num, ttl, cite, sub="": O(PART[p] + 0.02, 3.6, ("chapter", num, ttl, cite, sub))
    ROWS = lambda t, dur, ttl, rws, side="right", foot="": O(t, dur, ("rows", ttl, rws, side, foot))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    # ---- open
    NUM(at("27 million", "1a") + 0.1, 3.4, "$27,356,008", "owed to him by a court", "he collected $0", "")
    # ---- 1 the record
    CH("2a", 1, "The Record", "Akron, Ohio  ·  Zürich, 1988")
    IN(at("lee evans", "2a") + 0.1, 3.4, "Lee Evans", "43.86 · Mexico City, 1968", "")
    O(at("+0.1", "2b"), 3.4, ("date", "August 17, 1988", "Weltklasse · Zürich, Switzerland"))
    NUM(at("4329", "2c") - 0.2, 4.0, "43.29", "400m world record", "Lee Evans' 43.86 stood for 20 years", "")
    # ---- 2 the sample
    CH("3a", 2, "Sample H5", "Herculis meet · Monaco · August 12, 1990")
    O(at("finish third", "3a") + 0.1, 3.2, ("date", "August 12, 1990", "3rd · random drug test"))
    O(at("labeled h5", "4b") - 0.2, 12.5, ("specimens", "H6"))
    # ---- 3 cleared twice
    CH("5a", 3, "Cleared, Twice", "AAA arbitration · June 1991  ·  TAC review board")
    ROWS(at("their own panel", "5b") + 0.1, 5.6, "IAAF panel · May 1992", [("PANEL", "3 people"), ("HEARING", "about 2 hours"), ("DECISION", "7 pages"),
                                                                       ("APPEAL", "!NONE")], "right")
    SFX(at("guilty", "5b") + 0.15, "stamp", 0.34)
    # ---- 4 the supreme court
    CH("6a", 4, "Reynolds v. IAAF", "505 U.S. 1301 (1992)")
    IN(at("+0.1", "6b"), 3.6, "John Paul Stevens", "Supreme Court Justice", "June 20, 1992")
    ROWS(at("+0.3", "7a"), 8.0, "1992 U.S. Olympic Trials", [("ROUND 1", "fastest in the field"), ("SEMIFINAL", "44.14"), ("FINAL", "5th"),
                                                            ("RELAY ALTERNATE", "made the team"), ("OLYMPICS", "!DROPPED")], "right")
    # ---- 5 the judgment
    CH("8a", 5, "$27,356,008", "U.S. District Court · S.D. Ohio")
    NUM(at("default judgment", "8c") + 0.1, 4.0, "$27,356,008", "default judgment", "December 3, 1992 · the IAAF never showed up", "")
    O(at("ill will", "8c") + 0.2, 4.4, ("quote", "The IAAF acted with ill will and a spirit of revenge.", "the judgment · December 3, 1992"))
    SFX(at("he said no", "8b") + 0.05, "gavel", 0.34)
    ROWS(at("world indoor title", "9a") - 0.2, 7.5, "1993", [("WORLD INDOOR 400", "GOLD · 45.26"), ("WORLDS 400", "SILVER · 44.13"),
                                                            ("4x400 RELAY", "WORLD RECORD · 2:54.29")], "right")
    IN(at("primo", "9b") + 0.1, 3.8, "Primo Nebiolo", "IAAF president", "1981 – 1999")
    # ---- 6 vacated
    CH("10a", 6, "Vacated", "23 F.3d 1110 (6th Cir. 1994)")
    NUM(at("threw out", "10a") + 0.1, 4.2, "$27,356,008", "judgment vacated", "May 17, 1994 · not guilty, just no jurisdiction", "VACATED", True)
    ROWS(at("+0.1", "10b"), 17.0, "the record", [("SUPREME COURT", "let him run"), ("ARBITRATOR", "cleared"), ("U.S. FEDERATION", "cleared"),
                                                 ("FEDERAL JUDGE", "$27,356,008"), ("IAAF", "!BANNED")], "right", "the accuser was also the judge")
    NUM(at("11 years", "11a") + 0.1, 3.8, "11", "years as the world record", "August 17, 1988 – August 26, 1999", "")
    IN(at("michael johnson", "11a") + 0.1, 3.4, "Michael Johnson", "broke it in 1999", "")
    O(at("circled numbers", "12a") + 0.1, 4.2, ("specimens", "H6"))
    for p in ("3a", "10a"): SFX(PART[p] - 0.1, "heartbeat", 0.26)
    AMBQ(PART["2b"], PART["2c"] + 3.0, "crowd", 0.16)
