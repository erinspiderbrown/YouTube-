"""EDL for the Fred Kerley video (Dec 2026). Identity PHOTO FINISH vs COUNTDOWN (kf_kinds.py).
Host's angle (user, 20 Dec 2026): he got suspended at the right time; the Enhanced Games paid him to train while his rivals
keep getting hurt, so he can make the LA team. One inconvenient fact (the three missed tests are his fault) is stated once.
Countries and places are on screen only (the clone script never says them).
Beat phrase forms: "+s" = s seconds after the part starts; "^" = soundbite in the silence just before the part."""
from broll_kf import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B
from kf_look import AMBER

TAGS = dict(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = dict(BANNED_B)
SUBFIX_ = [("Curly", "Kerley"), ("Curly,", "Kerley,"), ("Curley,", "Kerley,"), ("Kearney", "Kerley"), ("announcement?", "enhancements?"),
           ("Hence", "Enhanced"), ("affinity.", "infinity."), ("been to him.", "been him."), ("22 to Fred", "'22 Fred"), ("Matadi", "Matadi")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: "I'm very confident. I'm locked in ... I'm him. Who gonna stop me besides myself?"
PRE_SB = ("egdoc", 9.25, 18.55, TAGS["egdoc"], dict(subs=1, subfix=SUBFIX_))
SB_LIST = [
    # 2a "he ain't fail no drug test" -> his own words: the story is whereabouts
    L("^", "2b", "egdoc", 24.75, 28.75, raw=1, vsrc="egdoc", vss=49.0),
    # 3b regular jobs -> 99% of athletes end up broke, 9 to 5
    L("^", "3c", "egdoc", 73.3, 91.95, raw=1),
    # 4a Enhanced Games allows drugs -> "are you going to take the enhancements? No sir."
    L("^", "4b", "egdoc", 61.4, 69.75, raw=1),
    # 4c doctors, recovery -> salary, training base, medical screening
    L("^", "4d", "egdoc", 113.7, 130.85, raw=1),
    # 5a blocks four times -> the race call: clean start
    L("^", "5b", "eg100", 9.3, 19.05, raw=1),
    # 6a rhythm runner -> 2024 trials: not '22 Fred yet, but it's coming
    L("^", "6b", "trials", 143.45, 155.6, raw=1, **NM("Fred Kerley", "after the US trials, 2024", "CITIUS MAG")),
    # 7a Noah pulled up -> "just a cramp"
    L("^", "7a2", "noahcramp", 0.0, 15.7, raw=1, **NM("Noah Lyles", "after pulling up", "CITIUS MAG")),
    # 7e2 shows up when it count -> Olympic medals, world titles, no one never beat me
    L("^", "7f", "egdoc", 152.1, 159.9, raw=1),
    # 7f ain't nobody runnin' away from Fred -> "I'm Fred Kerley, that's my title."
    L("^", "8a", "noah965", 0.0, 6.3, raw=1, **NM("Fred Kerley", "press conference, 2023", "CITIUS MAG")),
    # close: I always was him. Wake up. I'm him.
    L("END", "8f", "egdoc", 260.9, 272.2, raw=1),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="cyan": O(t, dur, ("number", v, lab, sub, tone))
    Q = lambda t, dur, *x: O(t, dur, ("quote",) + x)
    PF = lambda t, dur, *x: O(t, dur, ("photofinish",) + x)
    BC = lambda t, dur, *x: O(t, dur, ("banclock",) + x)
    RV = lambda t, dur, *x: O(t, dur, ("rivals",) + x)
    VS = lambda t, dur, *x: O(t, dur, ("versus",) + x)
    TL = lambda t, dur, *x: O(t, dur, ("tally",) + x)
    P = PART
    # ---- hook
    title(P["1a"] + 3.0, 4.0, "Banned · 2025", "Two years. Season gone.")
    PF(P["1b"] + 5.0, 7.6, "Enhanced Games · Las Vegas · May 24, 2026 · 100m", [("Prelims", 9.93), ("Final", 9.97, AMBER)])
    title(P["1d"] + 7.2, 4.4, "", "Can Fred Kerley make the LA team?")
    # ---- 1: the ban
    chapter(P["2a"] - 0.05, 1, "The ban")
    N(P["2b"] + 0.4, 4.4, "3", "missed tests in 12 months", "whereabouts failures · no failed drug test", "amber")
    date(P["2b"] + 5.0, 3.4, "May · June · December 2024", "Three missed tests")
    BC(P["2c"] + 0.3, 7.2, "The ban clock", [(2025.62, "Suspended", "amber"), (2027.61, "Free", "amber")], "Aug 11, 2027", "Negligent, and to a certain extent, reckless.")
    title(P["2d"] + 3.2, 3.8, "", "That's on him.")
    # ---- 2: what a ban costs everybody else
    chapter(P["3a"] - 0.05, 2, "What a ban costs")
    # ---- 3: the deal
    chapter(P["4a"] - 0.05, 3, "The deal")
    date(P["4a"] + 3.4, 3.6, "September 2025", "Signs with the Enhanced Games")
    N(P["4e"] + 1.2, 5.0, "$250,000", "for one meet", "Enhanced Games prize money")
    # ---- 4: the race
    chapter(P["5a"] - 0.05, 4, "9.93")
    date(P["5a"] + 3.6, 3.6, "May 24, 2026", "Las Vegas")
    PF(P["5b"] + 0.5, 8.2, "First real race in almost a year", [("Prelims", 9.93), ("Final, same day", 9.97, AMBER)])
    VS(P["5e"] + 0.2, 6.6, "Usain Bolt · 2009 opener", "9.93", "Fred Kerley · 2026 opener", "9.93", "Bolt ran 9.58 that August.")
    N(P["5e"] + 7.4, 3.0, "10.03", "Bolt's opener, 2008", "the year he first broke the world record")
    # ---- 5: rhythm, Kishane
    chapter(P["6a"] - 0.05, 5, "Rhythm")
    N(P["6b"] + 1.6, 4.4, "9.76", "by June, 2022", "the year he won the world title")
    IN(P["6c"] + 0.6, 4.6, "Kishane Thompson", "Olympic silver, 100m", "2024")
    title(P["6e"] + 5.6, 4.6, "", "The suspended guy raced more.")
    # ---- 6: the team
    chapter(P["7a"] - 0.05, 6, "Who's healthy?")
    RV(P["7a3"] + 4.4, 7.4, "The field", [("Noah Lyles", "9.79", "pulled up in the 200 final · season over", "amber"),
                                          ("Kishane Thompson", "", "hurt again · missed his trials", "amber"),
                                          ("Kenny Bednarek", "", "Olympic silver · world silver"),
                                          ("Oblique Seville", "", "world champion · up and down")])
    PF(P["7b"] + 0.4, 6.6, "US championships · 100m", [("2nd and 3rd", 9.88), ("Kerley PB", 9.76)], 9.70, 10.00)
    TL(P["7d"] + 2.0, 8.6, "Every US team, 2017 to 2024", [("2017", "400m"), ("2019", "400m"), ("2021", "100m"), ("2022", "100m"), ("2023", "100m"), ("2024", "100m")], "Never missed one.")
    TL(P["7e"] + 0.3, 6.6, "When it counts", [("2019", "Worlds bronze · 400"), ("2021", "Olympic silver · 100")], "")
    TL(P["7e2"] + 0.2, 5.2, "When it counts", [("2022", "World champion · 100"), ("2024", "Olympic bronze · 100")], "")
    # ---- verdict
    chapter(P["8a"] - 0.05, 7, "LA 2028")
    Q(P["8b"] + 0.3, 6.6, "Running from trauma and toxicity. Giving my heart to everybody and forgetting about myself.", "Fred Kerley on social media, paraphrased", "trauma and toxicity")
    BC(P["8d"] + 0.3, 7.6, "The road back", [(2025.62, "Suspended", "amber"), (2026.4, "9.93 in Vegas"), (2027.61, "Free", "amber"), (2028.5, "LA trials")], "Aug 2027", "A full year to race before it matters.")
    title(P["8e"] + 10.0, 4.0, "", "Made every team he showed up for.")
