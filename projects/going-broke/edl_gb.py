"""EDL for "Why Track Athletes Are Going Broke" (Dec 2026). Identity "THE PAY STUB" (gb_kinds.py): receipts that print line by line,
red only for money taken out, green only for money that actually arrived. Facts: notes/research.md.
Rules: Kerley (suspended, accused) podcast/IG-live clips never longer than ~5 s. Fisher was filmed in front of a Prefontaine Classic
(Diamond League meet) wall: his audio plays over other B-roll with the quote on screen. No NBC/Olympic/DL/RunnerSpace/Flo footage.
Beat phrase forms: "+s" = s seconds after the part starts; "^" (soundbites) = in the silence just before the part."""
from broll_gb import BEATS, TAGS_B, BANNED_B, CROPS_B, LAND_B

TAGS = {"gabby_nc": "Networth & Chill · Your Rich BFF", "gabby_bt": "Gabby Thomas · Bodega Track", "symmonds": "Nick Symmonds Too · YouTube",
        "bi": "Business Insider · Big Business", "montano": "NYT Opinion · 2019", "felix": "NYT Opinion · 2019",
        "athlos60k": "via Bodega Track · Athlos NYC", "tapper": "Megan Tapper · via Bodega Track", "fisher": "Mookie Alexander · YouTube",
        "mj28": "The Telegraph", "lewis": "The JWP", "kerley_live": "Instagram Live · via Bodega Track",
        "kerley_eg": "Enhanced Games · Las Vegas", "gatlin": "Ready Set Go podcast", "masai": "RunningSphere x Fitz",
        "gall": "LetsRun.com · 2016", "ostrander": "Allie Ostrander · YouTube", "ostrander2": "Allie Ostrander · YouTube"}
TAGS.update(TAGS_B)
CROPS_ = dict(CROPS_B)
VERTCROP = set(); LAND = set(LAND_B)
BANNED_ = {"montano": [], "felix": []}
BANNED_.update(BANNED_B)
SUBFIX_ = [("Curly", "Kerley"), ("Simmons", "Symmonds"), ("Montagno", "Montaño"), ("Allison", "Allyson"), ("Lauren", "Lauryn")]

def L(ph, part, src, a, b, **o):
    o.setdefault("subs", 1); o.setdefault("subfix", SUBFIX_)
    return ((ph, part), src, a, b, TAGS.get(src, ""), o)
NM = lambda n, r, w="": dict(name=(n, r, w))
# cold open: "If you get second place it's $8,000 ... if you're not on the podium, you leave a track meet in debt" (8.4 s)
PRE_SB = ("gabby_nc", 1284.08, 1292.45, TAGS["gabby_nc"], dict(subs=1, raw=1, subfix=SUBFIX_))
SB_LIST = [
    # 2a -> 2b: Allie Ostrander's 2024 prize money vs. what she spent
    L("^", "2b", "ostrander2", 0.0, 26.44, **NM("Allie Ostrander", "Pro distance runner", "her own channel")),
    # 2c "listen to what happened when it's a relay" -> Gabby: split four ways, $8,000 each
    L("^", "2d", "gabby_nc", 1196.05, 1203.40, raw=1),
    # 2d -> 3a: Gatlin, the first check and the overdraft
    L("^", "3a", "gatlin", 0.0, 21.26, **NM("Justin Gatlin", "Olympic 100m champion", "Ready Set Go")),
    # 3a "everybody got their hand out" -> Gabby: coach, agent, travel, no salary
    L("^", "3b", "gabby_nc", 565.58, 589.70, raw=1),
    # 3b "watch what happened to it" -> Symmonds: the agent's 15%, then the net
    L("^", "3c", "symmonds", 151.97, 163.27, **NM("Nick Symmonds", "6-time US 800m champion", "his own channel")),
    L("^", "3c", "symmonds", 328.40, 338.21),
    # 3c "she said the same thing" -> Lauryn Williams (Business Insider)
    L("^", "3d", "bi", 363.53, 379.49, **NM("Lauryn Williams", "Olympic medalist · track and bobsled", "")),
    # 3d -> 3e1: Gabby, $50K-$100K to get to Tokyo
    L("^", "3e1", "gabby_nc", 623.88, 637.42),
    # 3e2 (USATF CEO paid $1.2M) -> "times I don't even have money in my bank account"
    L("^", "4a", "bi", 456.35, 469.45),
    # 4a "everybody signed an NDA" -> Gabby: contracts so private you can't disclose them
    L("^", "4b", "gabby_nc", 2672.44, 2690.82),
    # 4c "here what Nike told her" -> Montaño
    L("^", "4d", "montano", 102.74, 111.06, **NM("Alysia Montaño", "US 800m champion", "")),
    # 4d -> Felix: asked for maternity protection, offered 70% less
    L("^", "4e", "felix", 51.36, 72.42, **NM("Allyson Felix", "11 Olympic medals", "")),
    # 5b "and it ain't new either" -> Geena Gall, 2016 Trials: two jobs
    L("^", "5c", "gall", 58.08, 75.52, **NM("Geena Gall", "2008 Olympian · 800m", "Olympic Trials, 2016")),
    # 6b (bankruptcy) -> Megan Tapper: not paid, wrote the money off
    L("^", "6c", "tapper", 140.50, 164.30, raw=1, **NM("Megan Tapper", "Olympic bronze · 100m hurdles", "")),
    # 6c "some of them still waiting" -> Grant Fisher (audio only: Pre Classic wall)
    L("^", "6d", "fisher", 189.38, 190.60, raw=1, subs=0, vsrc="gst_fan_philly", vss=612.0,
      quote="I haven't seen the money yet.", who="Grant Fisher · 2x Olympic bronze · June 2026"),
    L("^", "6d", "fisher", 205.88, 213.84, subs=0, vsrc="gst_powells", vss=455.0,
      quote="Every week I was getting a 40-page stack of documents in the mail.", who="Grant Fisher · on the Grand Slam Track bankruptcy"),
    # 6d "Michael said he ran out of money" -> Michael Johnson: athletes shouldn't be struggling
    L("^", "6e", "mj28", 7.44, 20.46, **NM("Michael Johnson", "Founder · Grand Slam Track", "")),
    # 6e -> Carl Lewis defends him
    L("^", "6f", "lewis", 13.42, 29.63, raw=1, **NM("Carl Lewis", "9-time Olympic champion", "")),
    # 7a "watch how fast they got paid" -> Athlos, $60K in the account
    L("^", "7b", "athlos60k", 1.39, 19.74, raw=1),
    # 8a "he said it was about the money" -> Kerley (accused: <= ~3 s), then the race call
    L("^", "8b", "kerley_live", 521.98, 524.60, raw=1, **NM("Fred Kerley", "Instagram Live", "")),
    L("^", "8b", "kerley_eg", 17.34, 24.06, raw=1),
    L("^", "8b", "kerley_eg", 39.64, 43.08, raw=1),
]

def edl(a, S, O, number, title, name, quote, date, chapter, PART):
    for p, beats in BEATS.items():
        for ph, src, ss, o_ in beats:
            S(max(0.0, PART[p] + float(ph[1:])), src, ss, **dict(o_))
    IN = lambda t, dur, *x: O(t, dur, ("iname",) + x)
    N = lambda t, dur, v, lab, sub="", tone="ink": O(t, dur, ("number", v, lab, sub, tone))
    RC = lambda t, dur, *x: O(t, dur, ("receipt",) + x)
    DOC = lambda t, dur, *x: O(t, dur, ("doc",) + x)
    P = PART
    # ---- open
    IN(P["1a"] + 0.4, 3.6, "Gabby Thomas", "3-time Olympic gold medalist", "Paris 2024")
    title(P["1c"] + 0.3, 5.0, "Prize money · contracts · the bills", "Why track athletes are going broke")
    # ---- Part 1: the prize money
    chapter(P["2a"] - 0.05, 1, "The prize money")
    N(P["2a"] + 3.4, 3.4, "$10,000", "for winning a Diamond League meet", "the sport's top circuit", "green")
    N(P["2a"] + 7.4, 3.6, "$1,000", "for 8th place", "plus your own flight", "red")
    N(P["2b"] + 3.0, 4.0, "$8,800", "for winning the US title", "USATF Outdoor Championships", "ink")
    RC(P["2c"] + 0.4, 10.6, "WHAT GOLD PAYS", [("World Championships gold", "$70,000", "+"), ("Olympic gold (World Athletics)", "$50,000", "+"),
                                               ("Team USA medal bonus", "$37,500", "+")], "", "", "World Athletics · USOPC")
    RC(P["2d"] + 1.6, 16.0, "EVERYBODY ELSE", [("US Open, lose in round 1", "$110,000", "+"), ("NBA rookie minimum", "$1,272,870", "+"),
                                               ("NFL practice squad, per week", "$16,800", "+")], "", "", "USTA · NBA CBA · NFL CBA")
    # ---- Part 2: the bills
    chapter(P["3a"] - 0.05, 2, "The bills")
    RC(P["3c"] + 0.1, 5.0, "NICK SYMMONDS  /  BEST YEAR, 2015", [("Gross earnings", "$350,000", "+"), ("Agent 15%", "$52,500", "-"), ("Coach ~10%", "$35,000", "-"),
       ("Travel, massage, physio", "~$25,000", "-"), ("Taxes 40-50%", "~$90,000", "-")], "TAKE HOME", "~$150K", "Source: Nick Symmonds, Dec 2020")
    N(P["3d"] + 3.0, 4.6, "$50K-$100K", "Gabby's cost to get to Tokyo", "coach, agent, travel", "red")
    N(P["3e1"] + 3.0, 6.0, "1 in 2", "top-10 US athletes made under $15,000", "USATF Foundation survey · 2012", "red")
    N(P["3e2"] + 0.6, 5.6, "26.5%", "of Olympic hopefuls made under $15,000", "Commission on the State of US Olympics · 2024", "red")
    N(P["3e2"] + 11.0, 4.6, "$1.2M", "USATF CEO pay", "tax filing · 2018", "strike")
    # ---- Part 3: the contracts
    chapter(P["4a"] - 0.05, 3, "The contracts")
    DOC(P["4b"] + 3.2, 15.0, "Nike vs. Boris Berian · court papers, 2016",
        ["Fall out of the world top 10: pay cut 20%", "Race fewer than 10 meets: cut 25-50%", "Hurt 6 months: contract can end",
         "Nike: 'standard in track and field'"], (0, 1, 2))
    N(P["4d"] + 3.0, 4.4, "70% less", "Nike's offer to Allyson Felix", "her NYT op-ed · May 2019", "strike")
    # ---- Part 4: the second job
    chapter(P["5a"] - 0.05, 4, "The second job")
    IN(P["5a"] + 3.4, 3.4, "Jacory Patterson", "400m", "")
    date(P["5a"] + 9.6, 4.4, "10:45 PM - 5:00 AM", "UPS night shift · practice at 8:30")
    N(P["5a2"] + 0.8, 3.6, "44.16", "US 400m champion · 2025", "a year after the UPS shift", "green")
    IN(P["5b"] + 0.3, 3.4, "Dylan Beard", "110m hurdles", "")
    N(P["5c"] + 5.2, 3.4, "$20,000+", "Freddie Crittenden's family GoFundMe", "Paris 2024", "ink")
    # ---- Part 5: Grand Slam Track
    chapter(P["6a"] - 0.05, 5, "Grand Slam Track")
    RC(P["6a"] + 8.0, 7.6, "GRAND SLAM TRACK  /  THE PITCH", [("Funding", "$30,000,000", "+"), ("Win an event", "$100,000", "+")], "", "", "Michael Johnson · 2025")
    RC(P["6b"] + 5.0, 8.4, "CHAPTER 11  /  DEC 2025", [("Owed", "$40,679,508", "-"), ("In the bank", "$831,385", "+")], "", "", "US Bankruptcy Court, Delaware")
    RC(P["6c"] + 0.2, 15.0, "STILL OWED", [("Sydney McLaughlin-Levrone", "$356,250", "-"), ("Gabby Thomas", "$249,375", "-"),
       ("Kenny Bednarek", "$225,000", "-"), ("Eric Edwards Jr.", "~$19,000", "-")], "", "", "court filings · AP")
    N(P["6d"] + 0.4, 3.6, "~70¢", "on the dollar", "bankruptcy plan · April 2026", "strike")
    # ---- Part 6: who can pay
    chapter(P["7a"] - 0.05, 6, "Somebody paid")
    IN(P["7a"] + 0.6, 3.4, "Alexis Ohanian", "Founder · Athlos", "")
    N(P["7a"] + 6.0, 3.6, "$60,000", "to win · Athlos NYC", "October 2025", "green")
    N(P["7b"] + 0.2, 3.2, "20 min", "until the money hit", "", "green")
    # ---- Part 7: where the money is
    chapter(P["8a"] - 0.05, 7, "Where the money at")
    IN(P["8a"] + 3.4, 3.6, "Fred Kerley", "2-time Olympic medalist", "suspended · whereabouts failures")
    N(P["8b"] + 2.0, 3.6, "$250,000", "one race · Enhanced Games", "Las Vegas · 9.97", "green")
    N(P["8b"] + 6.8, 3.6, "28", "US titles to make the same", "at $8,800 each", "ink")
    title(P["9a"] + 5.0, 4.6, "", "The money at the top don't come down.")
