"""Captions for the Nelloms video: VO whisper words (fixed spellings), short cues, mapped onto the final timeline (soundbites inserted)."""
import json, re, nelloms_build as B
B.TL()
FIX = [("Nellums","Nelloms"),("Nellum's","Nelloms"),("Nellum","Nelloms"),("Nillins","Nelloms")]
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
for w in ws: w["w"] = w["w"].strip()
for old, new in FIX:
    ot = old.split(); i = 0
    while i <= len(ws) - len(ot):
        if [x["w"] for x in ws[i:i + len(ot)]] == ot:
            ws[i] = dict(w=new, s=ws[i]["s"], e=ws[i + len(ot) - 1]["e"]); del ws[i + 1:i + len(ot)]
        i += 1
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
    if split:   # a soundbite lands inside the cue: break it into the words before and after
        k = max(1, sum(1 for w in c if w["s"] < split[0]))
        parts = [c[:k], c[k:]] if k < len(c) else [c]
    else: parts = [c]
    for p in parts:
        if not p: continue
        fa, fb = B.FT(p[0]["s"]), B.FT(p[-1]["e"]) + 0.15
        out.append((fa, max(fb, fa + 0.8), " ".join(w["w"] for w in p)))
for i in range(len(out) - 1):
    if out[i][1] > out[i + 1][0]: out[i] = (out[i][0], out[i + 1][0] - 0.02, out[i][2])
srt = ("".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out)))
for a_, b_ in [("Nellums","Nelloms"),("Nelloms'","Nelloms"),("2047","20.47"),("4559","45.59"),("1330","13.30"),("45, 43","45.43"),("had them penciled","had him penciled"),("round 2 in","'round 2 in"),("2017, 300s","20.17, 3 hundredths"),("2017,","20.17,"),("300s from","3 hundredths from"),("ran 2023","ran 20.23"),("2023,","20.23,"),("Next winner","Next winter"),("just sentenced them\n","just sentenced him\n"),("They ESPN","That ESPN"),("Imma","I'ma")]:
    srt = srt.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
