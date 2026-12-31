"""Captions for the drug-test excuses video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted)."""
import json, dte_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
FIX = {}
MR, MRD = 82.65, 23.2   # mid-roll insert point and length
for i, w in enumerate(ws):
    w["w"] = w["w"].strip()
    if w["w"] in FIX: w["w"] = FIX[w["w"]]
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
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
FIX2 = [("Nandrelone", "nandrolone"), ("Bauman,", "Baumann,"), ("pregnant alone", "pregnenolone"), ("was extensive", "was ExtenZe"),
        ("heard his hamstring", "hurt his hamstring"), ("Jerrion", "Jarrion"), ("Jarian", "Jarrion"), ("Trimble on", "trenbolone"),
        ("Aryan knight in", "Erriyon Knighton"), ("Moxylone", "Moxylong"), ("band was up", "ban was up"), ("test them again", "test him again"),
        ("testing them too much to get back at them", "testing him too much to get back at him"), ("Jeremy Warner", "Jeremy Wariner"),
        ("4375", "43.75"), ("4374", "43.74"), ("silver 844", "silver, 8.44"), ("anti -doping", "anti-doping"), ("44 -22", "44.22"),
        ("the 92 Olympics", "the '92 Olympics"), ("World Federation", "world federation"), ("tell him the day", "tell 'em the day")]
s = open(f"{B.P}/captions_mr.srt").read()
for a_, b_ in FIX2:
    s = s.replace(a_, b_)
open(f"{B.P}/captions_mr.srt", "w").write(s)
