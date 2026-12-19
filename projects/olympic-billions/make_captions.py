"""Captions for the Olympic billions video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted),
shifted for the 23.2 s mid-roll inserted before the chapter 2 card. Usage: make_captions.py MR_T"""
import json, re, sys, ob_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_vo.json")) for w in sg["words"]]
MRD = 23.2
MR = float(sys.argv[1])   # mid-roll insert time in the rendered (pre-mid-roll) file, measured
for w in ws: w["w"] = w["w"].strip()
cues, cur = [], []
for w in ws:
    cur.append(w)
    if w["w"].endswith((".", "?", "!", ",")) and len(cur) >= 3 or len(cur) >= 7:
        cues.append(cur); cur = []
if cur: cues.append(cur)
def s2t(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out = []
for c in cues:
    a, b = c[0]["s"], c[-1]["e"] + 0.15
    split = [s["t"] for s in B.SOUNDBITES if a < s["t"] < b]
    parts = [c]
    if split:
        k = max(1, sum(1 for w in c if w["s"] < split[0]))
        if k < len(c): parts = [c[:k], c[k:]]
    for p in parts:
        fa, fb = B.FT(p[0]["s"]), B.FT(p[-1]["e"]) + 0.15
        fa, fb = (fa + MRD if fa >= MR else fa), (fb + MRD if fb > MR else fb)
        out.append((fa, max(fb, fa + 0.8), " ".join(w["w"] for w in p)))
for i in range(len(out) - 1):
    if out[i][1] > out[i + 1][0]: out[i] = (out[i][0], out[i + 1][0] - 0.02, out[i][2])
FIX = [("Fred Curley", "Fred Kerley"), ("Curley", "Kerley"), ("In Alison Felix", "And Allyson Felix"), ("Alison", "Allyson"), ("Grand Slam track", "Grand Slam Track"), ("Curly", "Kerley"), ("Simmons", "Symmonds"), ("Montagno", "Montaño"), ("Allison", "Allyson"), ("Lauren", "Lauryn"), ("Shikari", "Sha'Carri"), ("Athlo's", "Athlos"), ("Aflo's", "Athlos"), ("Alex has", "Alexis")]
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
FIX += [("Azapati", "Azzopardi"), ("Paul Gasol", "Pau Gasol"), ("Jarene Riches", "Jereem Richards"), ("Marchand", "Marchan"), ("Shaquem", "Shakeem"), ("Julian Alfred", "Julien Alfred"), ("The Noah's, the Julian's, the Sydney's", "The Noahs, the Juliens, the Sydneys"), ("they write.", "they right."), ("Lucan House", "Lutkenhaus"), ("Luckin house", "Lutkenhaus"), ("sub par", "sub-par"), ("set her out her own", "said it out her own"), ("Luekenhaus", "Lutkenhaus"), ("16 year old", "16-year-old"), ("3.06.7 -3", "3:06.73"), ("3.06.7.3", "3:06.73")]
FIX += [("NBA payday players", "NBA pay they players"), ("metal stripped", "medals stripped"), ("relay goal", "relay gold"),
        ("hunter woodhull", "Hunter Woodhall"), ("crying by the check", "crying 'bout a check"), ("really give me", "really get me"),
        ("if you hear be here", "If you here, be here"), ("took him both", "took 'em both"), ("the IOC keeps them", "the IOC keep some"),
        ("wasn't gonna pay him", "wasn't gonna pay 'em"), ("jim thorpe", "Jim Thorpe"), ("the dream team", "the Dream Team"),
        ("usain bolt", "Usain Bolt"), ("cover the best", "cover the rest"), ("one car company", "One car company"),
        ("US ATF", "USATF"), ("coca -cola", "Coca-Cola"), ("t -shirt", "T-shirt"), ("nbc", "NBC"), ("tv", "TV"), ("say pay me but that", "say pay me. But they")]
for a_, b_ in FIX: srt = srt.replace(a_, b_)
for a_, b_ in [(r"\bolympics\b", "Olympics"), (r"\bolympians\b", "Olympians"), (r"\bolympic\b", "Olympic"), (r"\bioc\b", "IOC"), (r"\bi\b", "I"), (r"\bi'ma\b", "I'ma"), (r"\bnba\b", "NBA")]:
    srt = re.sub(a_, b_, srt)
srt = re.sub(r" -(year|old)", r"-\1", srt)
srt = re.sub(r"(\d+) -(\d) -(\d)\b", r"\1.\2\3", srt)
srt = re.sub(r"(\d+) [-.](\d+)", r"\1.\2", srt)
srt = srt.replace("3.06.7 -3", "3:06.73").replace("Then my PRs.", "Those my PRs.")
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; MR at", MR, "; last", s2t(out[-1][1]))
for k in ("1a", "2a", "3a", "5a", "6a", "7a", "8a", "9a"):
    t = B.FT(B.PART[k]); t = t + MRD if t >= MR else t
    print(k, f"{int(t // 60)}:{int(t % 60):02d}")
