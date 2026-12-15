"""EDL for the Jamaica failed-tests video (Dec 2026). Identity v2 "PRESS" (jm_kinds.py): white grotesk over footage, real CAS pages.
Shape: cold open on Bolt (AP, London 2017: life bans for cheats, "proven to the world") -> 1 intro -> 2 Ben Johnson / Christie
-> 3 Ottey -> 4 Blake 2009 -> 5 Mullings -> 6 Fraser-Pryce -> 7 JADCO 2012 gap + Conte -> 8 the 2013 wave (VCB, Asafa, Simpson,
Francis, minister, audit) -> 9 Carter retest -> 10 Briana + the medal record after -> 11 the Bolt question (Conte) -> close.
Footage rules: no NBC, no Olympic broadcasts (Ottey interview 120-142 banned; Zurich 1996 broadcast unused), no Diamond League
(Gleaner jul18 23-38 unused), no World Champs broadcast graphics (benjohnson_1989 37-52), no RunnerSpace/Flo. Photos credited in TAGS.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part;
any other phrase = split the VO at that phrase (soundbite plays there)."""
import json
WC = "Wikimedia Commons"
_M = json.load(open("/home/user/YouTube-/projects/jamaica-failed-tests/photos_raw/meta.json"))
def _cr(k):
    m = _M.get(f"{k}.jpg", {}); a = m.get("artist", "").split(",")[0].split(" from ")[0].strip()
    return f"photo: {a} · {WC} · {m.get('lic', '')}"
TAGS = {"jm_ap_bolt_lifeban": "AP · London, August 2017", "jm_ap_jadco_wada": "AP · Kingston, 2013", "jm_asafa_974_rieti": "Rieti, September 2007",
        "jm_bbc_christie": "BBC · Linford", "jm_benjohnson_1989": "ABC News · 1989", "jm_benjohnson_steroids": "Ben Johnson interview",
        "jm_blake_trials12": "Jamaican trials · 2012", "jm_blake_workout": "Kingston training", "jm_bolt_200_crowd": "fan video · Berlin 2009",
        "jm_bolt_958_stands": "fan video · Berlin 2009", "jm_bolt_cram_carter": "Steve Cram interview · 2017", "jm_bolt_drug_question": "press conference · London 2017",
        "jm_bolt_mills_train": "Racers Track Club", "jm_bolt_returns_medal": "Trackalerts · 2017", "jm_conte_bolt": "In Depth with Graham Bensinger",
        "jm_francis_powell": "Stephen Francis interview · 2013", "jm_gleaner_agent_blame": "The Gleaner · 2013", "jm_gleaner_asafa_defence": "The Gleaner · 2013",
        "jm_gleaner_asafa_hearing": "The Gleaner · 2014", "jm_gleaner_asafa_reduced": "The Gleaner · 2014", "jm_gleaner_bolt_mills": "The Gleaner",
        "jm_gleaner_carter17": "The Gleaner · Jamaica Now · 2017", "jm_gleaner_carter21": "The Gleaner · 2021", "jm_gleaner_francis_nothing": "The Gleaner · 2013",
        "jm_gleaner_jamnow_jul20": "The Gleaner · Jamaica Now · 2013", "jm_gleaner_london_openday": "The Gleaner · London 2012",
        "jm_gleaner_vcb_presser": "The Gleaner · 2014", "jm_gleaner_vcb_speaks": "The Gleaner", "jm_gleaner_voxpop13": "The Gleaner · 2013",
        "jm_hwt_crowd12": "Half Way Tree, Kingston · 2012", "jm_mullings_ban": "podcast interview", "jm_ottey_interview": "BBC Sport",
        "jm_reuters_vcb": "Reuters", "jm_tvj_briana": "TVJ Sports · 2019", "jm_tvj_champs": "Champs, Kingston",
        "ph_asafa_cu": "Rieti, 2007", "ph_asafa_smile": "Rieti, 2007", "ph_bolt_wr": "fan video · Berlin 2009", "ph_carter_team": "The Gleaner · Beijing 2008 photo",
        "ph_vcb_cu": "The Gleaner · 2014", "ph_christie_cu": "BBC · Linford"}
for k in ("blake2", "blake3", "bolt1", "bolt3", "bolt4", "briana1", "briana2", "briana3", "safp1", "simpson1", "christie1", "bolt2", "carter1"):
    TAGS[f"ph_{k}"] = _cr(k)
CROPS_ = {"jm_benjohnson_steroids": "crop=iw*0.5:ih*0.8:iw*0.5:0", "jm_cgtn_asafa18": "crop=iw*0.8:ih*0.78:iw*0.1:0"}
VERTCROP = {"jm_tvj_champs"}; LAND = set()
BANNED_ = {"jm_gleaner_jul18": [(0, 999)], "jm_gleaner_jul18b": [(0, 999)], "jm_benjohnson_1989": [(36.5, 62)],
           "jm_ottey_interview": [(0, 3.5), (20.5, 35.5), (93, 100.5), (119.5, 158), (166, 176), (184.5, 999)], "jm_ottey_zurich96": [(0, 999)],
           "jm_cgtn_asafa18": [(0, 999)], "jm_bolt_cram_carter": [(97.5, 999)], "jm_conte_bolt": [(337, 999)],
           "jm_benjohnson_steroids": [(80, 999)], "jm_gleaner_carter17": [(12, 25), (128, 300)], "jm_bolt_returns_medal": [(0, 6.5), (136.5, 999)],
           "jm_hwt_crowd12": [(0, 3.5), (16.8, 999)], "jm_gleaner_agent_blame": [(36, 999)], "jm_gleaner_asafa_defence": [(0, 62), (78, 999)],
           "jm_gleaner_asafa_hearing": [(0, 66), (75.5, 999)], "jm_gleaner_asafa_reduced": [(18, 999)], "jm_gleaner_francis_nothing": [(35, 999)],
           "jm_gleaner_carter21": [(0, 73), (86.5, 999)], "jm_gleaner_vcb_speaks": [(35, 999)], "jm_gleaner_jamnow_jul20": [(300, 999)]}

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
PRE_SB = ("jm_ap_bolt_lifeban", 118.86, 124.54, TAGS["jm_ap_bolt_lifeban"], dict(subs=1))
SB_LIST = [
    L("^", "1a", "jm_ap_bolt_lifeban", 146.30, 150.92, subfix=[("You can't be the great", "You can be great")]),
    L("^", "2c", "jm_benjohnson_1989", 6.06, 25.72, **NM("Steroid expert", "on Ben Johnson", "ABC News · 1989")),
    L("he said it was ridiculous", "2c", "jm_bbc_christie", 100.67, 119.81, subfix=[("Nangelone", "nandrolone")], **NM("Linford Christie", "", "BBC · Linford")),
    L("^", "6a", "jm_mullings_ban", 46.59, 79.17, subfix=[("Fearsome eye", "Furosemide"), ("LASIKS", "Lasix")], **NM("Steve Mullings", "banned for life, 2011", "")),
    L("^", "7d", "jm_conte_bolt", 272.06, 301.26, **NM("Victor Conte", "founder of BALCO", "In Depth with Graham Bensinger")),
    L("june at da national trials", "8a", "jm_gleaner_vcb_presser", 91.44, 101.30, subfix=[("no clear athlete expected", "no clean athlete expects")],
      **NM("Veronica Campbell-Brown", "2-time Olympic 200m champion", "The Gleaner")),
    L("^", "8c", "jm_francis_powell", 74.83, 103.27, subfix=[("Sherwin", "Sherone"), ("cheetahs", "cheaters")], **NM("Stephen Francis", "coach of Asafa Powell and Sherone Simpson", "")),
    L("^", "8f", "jm_ap_jadco_wada", 46.14, 60.94, **NM("Natalie Neita-Headley", "Jamaica's sports minister", "AP · 2013")),
    L("^", "9b", "jm_gleaner_carter17", 31.06, 43.84, subfix=[("methylhexanamine", "methylhexaneamine")]),
    L("^", "10a", "jm_bolt_cram_carter", 30.32, 61.80, **NM("Usain Bolt", "with Steve Cram", "2017")),
    L("she said it was a cold", "10a", "jm_tvj_briana", 5.74, 18.20, subfix=[("Brianna", "Briana"), ("hydrochlorotheicide", "hydrochlorothiazide")]),
    L("^", "11d", "jm_conte_bolt", 26.58, 42.38, subfix=[("979 down to 58", "9.79 down to 9.58")]),
    L("^", "11d", "jm_conte_bolt", 200.20, 223.88, subfix=[("run 958", "run 9.58")]),
]

BW = dict(bw=1); SL = dict(slow=0.6); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); SLB = dict(slow=0.5, lb=1); BL = dict(blur=1)
BEATS = {
    "1a": [("+0", "jm_bolt_958_stands", 120.0, SL), ("on paper", "jm_bolt_958_stands", 165.0, SL), ("not one", "ph_bolt1", 0.0, {}),
           ("but look", "jm_bolt_958_stands", 112.0, SL)],
    "1b": [("+0", "jm_bolt_mills_train", 145.0, {}), ("four of", "ph_carter_team", 0.0, {}), ("da man who held", "jm_asafa_974_rieti", 44.0, SL),
           ("da women", "jm_blake_trials12", 150.0, SL), ("da list go back", "jm_benjohnson_1989", 0.5, BW)],
    "1c": [("+0", "jm_gleaner_london_openday", 30.0, {}), ("right before", "jm_hwt_crowd12", 5.0, SL), ("pretty much stopped", "jm_ap_jadco_wada", 2.0, BW),
           ("so i'ma go", "jm_bolt_mills_train", 62.0, SL), ("da one name", "ph_bolt3", 0.0, {})],
    "2a": [("+0", "jm_benjohnson_1989", 88.0, BW), ("ben johnson", "jm_benjohnson_steroids", 12.0, {}), ("moved up north", "jm_benjohnson_1989", 93.0, BWS),
           ("he beat carl lewis", "jm_benjohnson_steroids", 60.0, {})],
    "2b": [("+0", "jm_benjohnson_1989", 0.0, BW), ("stanozolol", "jm_benjohnson_1989", 3.0, BWS), ("under oath", "jm_benjohnson_1989", 22.0, BW),
           ("banned him for life", "jm_benjohnson_steroids", 40.0, BW), ("he came from", "jm_tvj_champs", 0.0, SL)],
    "2c": [("+0", "jm_bbc_christie", 46.0, {}), ("olympic champ", "jm_bbc_christie", 78.0, SL), ("test positive", "jm_bbc_christie", 123.0, BW),
           ("he said it was ridiculous", "jm_bbc_christie", 294.0, {}), ("two years anyway", "jm_bbc_christie", 401.0, BWS)],
    "3a": [("+0", "jm_ottey_interview", 4.0, {}), ("34 medals", "jm_ottey_interview", 52.0, SL), ("diplomatic passport", "jm_ottey_interview", 74.0, {}),
           ("summer of", "jm_ottey_interview", 76.0, BW), ("she 39", "jm_ottey_interview", 104.0, BWS)],
    "3b": [("+0", "jm_ottey_interview", 162.0, BW), ("her own federation", "jm_ottey_interview", 112.0, {}), ("da world federation", "jm_ottey_interview", 58.0, SL),
           ("da panel said", "jm_ottey_interview", 54.0, SL)],
    "3c": [("+0", "jm_ottey_interview", 110.0, {}), ("at da trials", "jm_ottey_interview", 64.0, SL), ("dey picked her", "jm_ottey_interview", 8.0, BW),
           ("her own teammates", "jm_ottey_interview", 60.0, BWS), ("nine years later", "jm_ottey_interview", 80.0, SL)],
    "4a": [("+0", "jm_bolt_958_stands", 130.0, SL), ("da whole island", "jm_hwt_crowd12", 8.0, {}), ("five athletes", "jm_gleaner_voxpop13", 6.0, BW),
           ("yohan blake", "jm_gleaner_bolt_mills", 74.0, {}), ("same coach", "jm_bolt_mills_train", 4.0, {}), ("every day", "jm_blake_workout", 200.0, SL)],
    "4b": [("+0", "jm_blake_workout", 230.0, BW), ("da anti-doping people", "jm_ap_jadco_wada", 72.0, BW), ("three months", "ph_blake3", 0.0, BW),
           ("sheri-ann brooks", "jm_blake_trials12", 130.0, BWS), ("two years later", "ph_blake2", 0.0, {})],
    "5a": [("+0", "jm_bolt_200_crowd", 30.0, SL), ("steve mullings", "jm_mullings_ban", 140.0, {}), ("two-year ban", "jm_mullings_ban", 200.0, BW),
           ("he ran", "jm_tvj_champs", 2.0, SL), ("three weeks later", "jm_mullings_ban", 150.0, BW), ("hide other drugs", "jm_ap_jadco_wada", 104.0, BWS)],
    "5b": [("+0", "jm_mullings_ban", 220.0, BW), ("he took it", "jm_mullings_ban", 260.0, BW), ("steve still say", "jm_mullings_ban", 300.0, {})],
    "6a": [("+0", "ph_safp1", 0.0, {}), ("olympic champ", "jm_blake_trials12", 156.0, SL), ("oxycodone", "jm_conte_bolt", 82.0, BW),
           ("bad toothache", "jm_gleaner_asafa_defence", 70.5, {}), ("forgot to write", "jm_ap_jadco_wada", 90.0, BW)],
    "6b": [("+0", "jm_blake_trials12", 160.0, SL), ("six months", "ph_safp1", 3.0, BW), ("da paper said", "jm_gleaner_voxpop13", 30.0, BW),
           ("eight in one year", "jm_hwt_crowd12", 6.0, BWS)],
    "7a": [("+0", "jm_gleaner_london_openday", 86.0, {}), ("da biggest summer", "jm_gleaner_london_openday", 40.0, {}), ("was called", "jm_ap_jadco_wada", 4.0, {})],
    "7b": [("+0", "jm_gleaner_london_openday", 50.0, BL), ("out of competition mean", "jm_ap_jadco_wada", 100.0, BW), ("for five months", "jm_ap_jadco_wada", 118.0, BWS)],
    "7c": [("+0", "jm_ap_jadco_wada", 10.0, BW), ("she quit", "jm_ap_jadco_wada", 75.0, BW), ("made a mockery", "jm_ap_jadco_wada", 130.0, BWS),
           ("victor conte", "jm_conte_bolt", 30.0, {})],
    "7d": [("+0", "jm_conte_bolt", 120.0, {}), ("da numbers", "jm_ap_jadco_wada", 106.0, BW), ("look what happened", "jm_hwt_crowd12", 4.0, {})],
    "7e": [("+0", "jm_gleaner_london_openday", 60.0, {}), ("yohan blake got silver", "ph_blake1", 0.0, {}), ("shelly-ann won", "ph_safp1", 1.0, {}),
           ("twelve medals", "jm_gleaner_london_openday", 30.0, BL), ("and it happened", "jm_gleaner_london_openday", 66.0, SL)],
    "8a": [("+0", "jm_gleaner_voxpop13", 40.0, BW), ("veronica campbell-brown", "jm_reuters_vcb", 0.0, {}), ("diuretic", "jm_gleaner_vcb_speaks", 10.0, {}),
           ("june at da national trials", "jm_gleaner_agent_blame", 3.0, {}), ("stimulant called", "jm_gleaner_jamnow_jul20", 94.0, {})],
    "8b": [("+0", "jm_asafa_974_rieti", 86.0, BW), ("974", "jm_asafa_974_rieti", 45.0, SL), ("him and sherone", "jm_gleaner_agent_blame", 15.0, {}),
           ("my fault", "ph_asafa_cu", 0.0, BW), ("stephen francis", "jm_francis_powell", 2.0, {})],
    "8c": [("+0", "jm_gleaner_asafa_reduced", 7.0, {}), ("cut it to six", "jm_gleaner_asafa_hearing", 67.0, {}), ("so asafa came back", "ph_asafa_smile", 0.0, {}),
           ("at least seven", "jm_gleaner_voxpop13", 60.0, BW), ("da whole basket", "jm_gleaner_voxpop13", 90.0, BWS)],
    "8d": [("+0", "jm_gleaner_vcb_presser", 140.0, {}), ("open cup", "jm_reuters_vcb", 19.0, BW), ("in a room full", "jm_gleaner_vcb_presser", 20.0, BW),
           ("deplorable", "jm_gleaner_vcb_presser", 170.0, {})],
    "8e": [("+0", "jm_ap_jadco_wada", 14.0, {}), ("da sports minister", "jm_ap_jadco_wada", 26.0, {})],
    "8f": [("+0", "jm_ap_jadco_wada", 62.0, {}), ("a month later", "jm_ap_jadco_wada", 80.0, BW), ("chairman", "jm_gleaner_francis_nothing", 22.0, {}),
           ("da same man", "jm_gleaner_francis_nothing", 28.0, BWS)],
    "9a": [("+0", "ph_carter_team", 0.0, {}), ("nesta carter", "jm_gleaner_carter17", 52.0, {}), ("retested", "jm_conte_bolt", 222.0, BW),
           ("came back positive", "jm_gleaner_carter21", 80.5, BW)],
    "9b": [("+0", "jm_gleaner_carter17", 64.0, {}), ("bolt had to give back", "jm_bolt_returns_medal", 30.0, {}), ("triple triple", "jm_gleaner_carter17", 314.0, BWS),
           ("here go bolt", "jm_bolt_returns_medal", 60.0, {})],
    "10a": [("+0", "jm_tvj_briana", 20.0, {}), ("best young sprinter", "ph_briana2", 0.0, {}), ("national championships", "jm_tvj_briana", 47.0, SL),
            ("she said it was a cold", "jm_tvj_briana", 125.5, {}), ("panel believed her", "jm_tvj_briana", 158.0, {}), ("two years later", "ph_briana1", 0.0, {})],
    "10b": [("+0", "jm_bolt_200_crowd", 16.0, SL), ("six gold medals", "ph_bolt1", 2.0, {}), ("off a cliff", "jm_bolt_958_stands", 200.0, SL)],
    "10c": [("+0", "jm_bolt_958_stands", 165.0, {}), ("then he retired", "jm_ap_bolt_lifeban", 192.0, {}), ("nine medals", "jm_gleaner_london_openday", 40.0, BL),
            ("da machine", "jm_tvj_champs", 46.0, BWS)],
    "11a": [("+0", "ph_bolt_wr", 0.0, {}), ("nobody before him", "jm_bolt_958_stands", 175.0, SL), ("and he never failed", "jm_bolt_mills_train", 125.0, {}),
            ("dat's da record", "jm_gleaner_bolt_mills", 50.0, {})],
    "11b": [("+0", "jm_bolt_mills_train", 146.0, BW), ("da man before him", "jm_asafa_974_rieti", 88.0, BW), ("four of da men", "ph_carter_team", 0.0, BW),
            ("ben johnson", "jm_benjohnson_1989", 89.0, BW), ("one surprise test", "jm_ap_jadco_wada", 120.0, BWS)],
    "11c": [("+0", "jm_conte_bolt", 24.0, {})],
    "11d": [("+0", "jm_ap_bolt_lifeban", 60.0, {}), ("given a gift", "jm_bolt_mills_train", 160.0, {}), ("banned for life", "jm_ap_bolt_lifeban", 115.0, {}),
            ("maybe he da one", "jm_bolt_958_stands", 182.0, SL), ("even greater", "ph_bolt3", 0.0, {})],
    "11e": [("+0", "jm_bolt_mills_train", 64.0, BWS), ("da fastest of all", "jm_bolt_958_stands", 190.0, SLB), ("i ain't sayin", "jm_bolt_drug_question", 26.0, {}),
            ("i got questions", "jm_bolt_drug_question", 32.0, SL)],
    "11f": [("+0", "ph_bolt4", 0.0, {}), ("or da one", "jm_bolt_958_stands", 205.0, SLB)],
}
MONTHS = [("Feb", 29), ("Mar", 31), ("Apr", 30), ("May", 31), ("Jun", 30), ("Jul", 27)]
WALL = [("Ben Johnson", "1988, 1993"), ("Yohan Blake", "2009"), ("Asafa Powell", "2013"), ("Nesta Carter", "2008 retest"),
        ("Steve Mullings", "2004, 2011"), ("Shelly-Ann Fraser-Pryce", "2010"), ("Veronica Campbell-Brown", "2013, cleared"), ("Briana Williams", "2019, no ban")]
PH = {n: f"/home/user/YouTube-/projects/jamaica-failed-tests/photos/port_{k}.png" for n, k in (
    ("Usain Bolt", "bolt"), ("Ben Johnson", "benj"), ("Yohan Blake", "blake"), ("Asafa Powell", "asafa"), ("Nesta Carter", "carter"),
    ("Steve Mullings", "mullings"), ("Shelly-Ann Fraser-Pryce", "safp"), ("Veronica Campbell-Brown", "vcb"), ("Briana Williams", "briana"))}
D = "/home/user/YouTube-/projects/jamaica-failed-tests/docs"

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    SFX = lambda t, nm, g=0.4: O(t, 0.5, ("sfx", nm, g))
    def T(ph, p):
        return PART[p] + float(ph[1:]) if ph.startswith("+") else a(ph, PART[p] - 0.6) - 0.12
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, T(ph, p)), src, ss, **dict(o_))
    at = lambda ph, p: T(ph, p)
    CASE = lambda p, num, nm, yr, ev, sub, rul, dur=5.2: O(PART[p] + 0.05, dur, ("case", num, nm, yr, ev, sub, rul))
    ROWS = lambda t, dur, ttl, rws, side="right", foot="": O(t, dur, ("rows", ttl, rws, side, foot))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    VD = lambda t, dur, txt, sub="": O(t, dur, ("verdict", txt, sub))
    NUM = lambda t, dur, *x: O(t, dur, ("number",) + x)
    DOC = lambda t, dur, pg, box, cap, src: O(t, dur, ("doc", f"{D}/{pg}", box, cap, src))
    # ---- open
    title(PART["1a"] + 0.2, 4.2, "Usain Bolt, 8-time Olympic champion", "Never failed a drug test.")
    O(PART["1b"] + 0.1, 9.0, ("circle", "Usain Bolt", WALL, "", PH))
    # ---- 2 Ben Johnson, Christie
    CASE("2a", 1, "Ben Johnson", 1988, "Seoul Olympics", "Stanozolol", "Gold stripped. Life ban in 1993")
    NUM(at("he beat carl lewis", "2a") + 0.3, 3.8, "9.79", "100m world record, 1988", "taken away three days later")
    CASE("2c", 2, "Linford Christie", 1999, "Indoor meet, Dortmund", "Nandrolone", "2 years")
    # ---- 3 Ottey
    CASE("3a", 3, "Merlene Ottey", 1999, "Lucerne", "Nandrolone", "Cleared on appeal, 2000")
    ROWS(at("her own federation", "3b") - 0.1, 9.0, "Ottey, 1999 to 2000", [("Jamaican federation", "+Cleared"), ("World federation", "!Suspended"),
                                                                          ("Arbitration, July 2000", "+Cleared")], "right")
    ROWS(at("at da trials", "3c"), 8.0, "Sydney 2000 selection", [("Ottey at the trials", "4th"), ("Top three", "selected"), ("Ottey", "!picked anyway")], "right")
    # ---- 4 Blake 2009
    CASE("4a", 4, "Yohan Blake", 2009, "National championships", "Methylhexaneamine", "3 months on appeal", 5.0)
    IN(at("yohan blake", "4a") + 1.2, 3.4, "Yohan Blake", "Bolt's training partner", "Racers Track Club")
    # ---- 5 Mullings
    CASE("5a", 5, "Steve Mullings", 2011, "National trials", "Furosemide", "Life ban, upheld 2013")
    NUM(at("he ran", "5a") + 0.3, 3.4, "9.80", "Steve Mullings, June 4, 2011", "three weeks before the positive")
    DOC(at("+0", "5b") + 0.2, 6.4, "pg_mullings.png", (0.12, 0.349, 0.915, 0.393), "Court of Arbitration for Sport, March 2013", "CAS 2012/A/2696 Mullings v. JADCO")
    # ---- 6 Fraser-Pryce
    CASE("6a", 6, "Shelly-Ann Fraser-Pryce", 2010, "Shanghai", "Oxycodone", "6 months", 5.0)
    VD(at("eight", "6b") + 0.6, 3.4, "8 in one year", "athletes from Jamaica, as reported in 2010")
    # ---- 7 JADCO 2012
    title(PART["7a"] + 0.2, 4.2, "London Olympics, 2012", "The summer the home testing stopped")
    O(at("from february", "7b"), 10.0, ("calendar", "JADCO out-of-competition tests, 2012", MONTHS, [], "Five months before London.", 1))
    IN(at("renee anne shirley", "7c") + 0.6, 3.6, "Renee Anne Shirley", "former executive director, JADCO", "Sports Illustrated, 2013")
    O(at("+0", "7e") + 0.1, 10.0, ("medals", "Jamaica at the Olympics, all sports", [("2008 Beijing", 11, 6, 0), ("2012 London", 12, 4, 1)], ""))
    # ---- 8 the 2013 wave
    title(PART["8a"] + 0.2, 4.0, "2013", "It all hit at once")
    CASE("8b", 7, "Asafa Powell", 2013, "National trials", "Oxilofrine", "18 months, cut to 6", 4.6)
    O(at("my fault", "8b"), 5.6, ("quote", "My fault here however is not cheating but instead not being more vigilant.", "Asafa Powell, 2013"))
    DOC(at("cut it to six", "8c") + 0.2, 6.6, "pg_powell.png", (0.12, 0.798, 0.915, 0.842), "Court of Arbitration for Sport", "CAS 2014/A/3571 Powell v. JADCO")
    VD(at("at least seven", "8c") + 0.5, 3.6, "7+ positives", "Jamaican athletes, 2013")
    CASE("8d", 8, "Veronica Campbell-Brown", 2013, "Kingston", "Hydrochlorothiazide", "Cleared, February 2014", 4.8)
    DOC(at("deplorable", "8d") - 1.2, 7.4, "pg_vcb.png", (0.12, 0.859, 0.915, 0.903), "Court of Arbitration for Sport, 2014", "CAS 2014/A/3487 Campbell-Brown v. JAAA & IAAF")
    ROWS(at("+0", "8f") + 0.2, 9.4, "JADCO, late 2013", [("WADA audit", "October"), ("JADCO board", "!resigned"), ("Its chairman", "2008 Olympic team doctor")], "right")
    # ---- 9 Carter
    CASE("9a", 9, "Nesta Carter", 2008, "Beijing relay, retested 2016", "Methylhexaneamine", "Relay gold stripped, 2017", 5.0)
    DOC(at("january", "9b") + 0.2, 5.6, "pg_carter.png", (0.18, 0.751, 0.76, 0.779), "Decision of the IOC, January 25, 2017", "as set out in CAS 2017/A/4984 Carter v. IOC")
    # ---- 10 Briana + after
    CASE("10a", 10, "Briana Williams", 2019, "National championships", "Hydrochlorothiazide", "Reprimand, no ban", 4.6)
    O(at("+0", "10b") + 0.1, 12.0, ("medals", "Jamaica at the Olympics, all sports", [("2008 Beijing", 11, 6, 0), ("2012 London", 12, 4, 0), ("2016 Rio", 11, 6, 1)],
                                    "Rio had more golds than London"))
    O(at("then he retired", "10c"), 11.0, ("medals", "After Bolt", [("2016 Rio", 11, 6, 0), ("2020 Tokyo", 9, 4, 0), ("2024 Paris", 6, 1, 1)], "Tokyo was held in 2021"))
    # ---- 11 the question
    NUM(at("958", "11a") - 0.1, 3.6, "9.58", "100m world record", "Berlin, 2009")
    O(at("+0", "11b") + 0.1, 13.5, ("circle", "Usain Bolt", WALL, "", PH))
    O(at("given a gift", "11d") - 0.4, 4.6, ("quote", "I was given a gift.", "Usain Bolt"))
    title(PART["11f"] + 0.2, 6.0, "The question", "The one clean man in the dirtiest neighborhood in track, or the one who never got caught?")
    for p in ("2b", "8a", "11e"): SFX(PART[p] - 0.1, "heartbeat", 0.22)
    O(PART["7a"], PART["7e"] - PART["7a"], ("amb", "crowd", 0.10))
