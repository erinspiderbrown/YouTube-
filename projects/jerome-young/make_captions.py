"""Captions for the Jerome Young video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted)."""
import json, jy_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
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
        out.append((fa, max(fb, fa + 0.8), " ".join(w["w"] for w in p)))
for i in range(len(out) - 1):
    if out[i][1] > out[i + 1][0]: out[i] = (out[i][0], out[i + 1][0] - 0.02, out[i][2])
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
s = open(f"{B.P}/captions.srt").read()
for a_, b_ in [("Nandralone", "nandrolone"), ("Nandrelone", "nandrolone"), ("American tracks", "American track"), ("year to high", "year of high"),
               ("year to\nhigh", "year of\nhigh"), ("45 -01", "45.01"), ("44 -83", "44.83"), ("4409", "44.09"), ("254 -20", "2:54.20"), ("44 -24", "44.24"),
               ("30 ,000", "30,000"), ("4450", "44.50"), ("Day reason.", "Their reason?"), ("In five days", "And five days"), ("Horadia", "Heredia"),
               ("ain't gonna hold", "ain't gon' hold")]:
    s = s.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(s)
