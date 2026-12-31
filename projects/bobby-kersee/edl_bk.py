"""EDL for the Bobby Kersee video (Dec 2026). Identity THE ROSTER (bk_kinds.py): chalk + track-brick on warm charcoal,
the signature roster card strikes through each star who left him.
Angle (user): Bobby Kersee's dark side - control, drug accusations, stars walking out, Athing Mu kept off the 400.
Accusations are framed as what people said/testified; denials are stated. Places stay on screen only.
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part;
"END" = after the last line."""
from broll_bk import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Cursey", "Kersee"), ("Kersey", "Kersee"), ("Kersi", "Kersee"), ("Joyner -Kersee", "Joyner-Kersee"),
           ("Laverne's", "Levrone's"), ("McLoughlin", "McLaughlin"), ("Flojo", "Flo-Jo"), ("Griffin", "Griffith")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: Justin Gatlin on Athing Mu's fall in the 2024 trials final (fan footage of the fall underneath)
PRE_SB = ("rsg_gatlin_mu", 32.40, 46.30, "Ready Set Go podcast",
          dict(subs=1, subfix=SUBFIX_, vsrc="fan_mufall", vss=67.4, name=("Justin Gatlin", "on Athing Mu's fall, 2024 trials", "Ready Set Go podcast")))
SB_LIST = [
    # 2d "...here go what he was doin'." -> Gail Devers: he was cursing out Jackie
    L("^", "3a", "rsg_devers", 3407.30, 3419.05, raw=1, **NM("Gail Devers", "3-time Olympic champion", "Ready Set Go podcast")),
    # 3b "...how Bobby talk about dat day." -> "the wind was right"
    L("^", "3c", "ta_kersee", 344.90, 366.10, **NM("Bobby Kersee", "on the 10.49", "")),
    # 3d "...won three golds without him." -> Flo-Jo: one of the best coaches, outside of my husband
    L("^", "3e", "flojo92", 80.30, 84.95, **NM("Florence Griffith Joyner", "interview", "")),
    # 4e "...somethin' wild about Bobby own wife." -> Conte
    L("^", "4f", "conte_jjk", 2.80, 23.10, vsrc="bbc_jjk", vss=1040.0, **NM("Victor Conte", "BALCO founder", "")),
    # 6b "Listen to her." -> Mu trusts her coach / whatever Bobby says I'll do it
    L("^", "6c", "lr_mutrain", 550.65, 558.40, **NM("Athing Mu", "2023", "LetsRun.com")),
    L("^", "6c", "lr_mutrain", 379.30, 381.80),
    # 6d "...felt like dey knew why." -> LetsRun: the territory theory
    L("^", "6e", "lr_bobby_syd", 818.15, 833.40, raw=1, **NM("LetsRun.com", "podcast", "")),
    # 6f "...'bout da whole thing." -> Kersee's statement read on LetsRun + "nothing whatsoever I regret"
    L("^", "6g", "lr_musplit", 433.40, 452.10, **NM("Bobby Kersee's statement", "read on the LetsRun.com podcast", "")),
    L("^", "6g", "lr_musplit", 461.70, 463.50),
    # 6g "...couldn't believe it." -> the reaction
    L("^", "7a", "lr_musplit", 333.90, 348.95),
    L("^", "7a", "lr_musplit", 1249.20, 1254.65),
    L("^", "7a", "lr_musplit", 1294.75, 1296.45),
    # 7b "...why she don't race overseas." -> "I like America"
    L("^", "7c", "citius_kersee", 405.00, 417.10, **NM("Bobby Kersee", "coach of Sydney McLaughlin-Levrone", "CITIUS MAG")),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", delta="", tone="sodium": O(t, dur, ("number", v, lab, sub, delta, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    RO = lambda t, dur, upto, strike=None, foot="": O(t, dur, ("roster", upto, "Bobby Kersee, the roster", strike, foot))
    CL = lambda t, dur, v, where, when: O(t, dur, ("clock", v, where, when))
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    D = lambda t, dur, text, sub="": O(t, dur, ("date", text, sub))
    P = PART
    # ---- hook
    Q(P["1a"] + 6.0, 6.5, "I've coached it, I've preached it, I've watched it.", "Bobby Kersee, after the 2024 trials final", "watched it")
    IN(P["1b"] + 0.6, 4.4, "Bobby Kersee", "coach and manager", "World Class Athletic Club")
    TL(P["1b"] + 6.0, 7.0, "Coached by Bobby Kersee", [("FLO-JO", "3 golds, 1988"), ("JJK", "his wife, 3 golds"), ("FELIX", "7 golds"),
                                                       ("DEVERS", "3 golds"), ("SYDNEY", "4 golds")], "", "sodium")
    title(P["1d"] + 4.0, 4.4, "", "The dark side of Bobby Kersee.")
    # ---- 1 control
    chapter(P["2a"] - 0.05, 1, "Control")
    Q(P["2a"] + 4.0, 7.0, "You can't walk into the prisons being Mother Teresa.", "Bobby Kersee", "Mother Teresa")
    D(P["2b"] + 0.5, 4.5, "World Class Athletic Club", "coach and manager, 1980s")
    IN(P["2c"] + 0.5, 4.2, "Jackie Joyner-Kersee", "his athlete, then his wife", "married 1986")
    IN(P["2c"] + 6.0, 4.2, "Florence Griffith Joyner", "his sister-in-law", "married Al Joyner, 1987")
    # ---- 2 the wind
    chapter(P["3a"] - 0.05, 2, "The wind")
    CL(P["3a"] + 2.5, 5.5, "10.49", "Indianapolis", "July 16, 1988 · Olympic Trials · still the world record")
    N(P["3b"] + 1.0, 5.5, "0.0", "wind gauge, her race", "triple jump gauge, same stadium: over 4 m/s", "", "steel")
    D(P["3c"] + 3.5, 4.2, "Weeks later", "Flo-Jo leaves Bobby Kersee")
    RO(P["3d"] + 0.5, 6.0, 2, 2)
    D(P["3e"] + 0.5, 5.0, "February 1989", "Flo-Jo retires · weeks before year-round random testing")
    # ---- 3 accusations
    chapter(P["4a"] - 0.05, 3, "The accusations")
    Q(P["4b"] + 3.0, 8.0, "He didn't know how to coach me because I was drug free.", "Angela Bailey, sworn testimony, Dubin Inquiry, 1989", "drug free")
    IN(P["4c"] + 0.8, 4.4, "Darrell Robinson", "sprinter", "paid magazine interview, 1989")
    Q(P["4d"] + 0.6, 8.5, "I never asked him to take any drugs and never gave him any. It all comes down to a matter of money.", "Bobby Kersee, 1989", "matter of money")
    TL(P["4f"] + 6.5, 7.0, "His athletes and drug-test cases", [("PHILLIPS", "Andre Phillips"), ("FOSTER", "Greg Foster"), ("HARPER", "Dawn Harper")],
       "None of it ever proved against Bobby.", "steel")
    # ---- 4 the pattern
    chapter(P["5a"] - 0.05, 4, "The pattern")
    RO(P["5a"] + 1.0, 9.0, 3, 3)
    RO(P["5b"] + 0.3, 6.0, 4, 4, "Same story. Every time.")
    # ---- 5 athing
    chapter(P["6a"] - 0.05, 5, "Athing")
    N(P["6a"] + 4.0, 5.0, "20", "years old", "Olympic and world 800m champion")
    Q(P["6c"] + 5.5, 6.0, "No, no, no, no, no.", "Bobby Kersee, asked if Athing and Sydney would race the 400", "No")
    N(P["6d"] + 4.0, 5.5, "0", "open 400m races", "in 3 years with Bobby Kersee", "", "steel")
    D(P["6e"] + 0.5, 4.5, "2024", "torn hamstring · fell in the trials final")
    D(P["6e"] + 9.0, 4.5, "2025", "last at the Prefontaine Classic · no national final")
    D(P["6f"] + 0.5, 4.5, "September 2025", "Athing Mu leaves Bobby Kersee")
    Q(P["6g"] + 0.2, 6.5, "There's nothing whatsoever I regret.", "Bobby Kersee", "nothing whatsoever")
    # ---- 6 sydney
    chapter(P["7a"] - 0.05, 6, "Sydney")
    N(P["7a"] + 5.0, 5.0, "6", "world records, 400m hurdles", "with Bobby Kersee")
    Q(P["7c"] + 4.5, 7.0, "This shows the weakness of our sport.", "Bobby Kersee, on the Olympic schedule", "weakness")
    Q(P["7d"] + 6.5, 7.0, "He handed her an emotion wheel and walked back to his other athletes.", "from Sydney's book", "emotion wheel")
    # ---- close
    chapter(P["8a"] - 0.05, 7, "The verdict")
    RO(P["8a"] + 6.0, 7.0, 4, 4, "It was always their decision.")
    title(P["8c"] + 6.0, 4.6, "", "Nothing he regrets.")
