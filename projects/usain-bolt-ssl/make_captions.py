"""Captions for the Usain Bolt video: VO whisper words (fixed spellings), short cues, mapped onto the final timeline (soundbites inserted)."""
import json, re, bolt_build as B
B.TL()
FIX = [("You same boat","Usain Bolt"),("you same boat","Usain Bolt"),("You same","Usain"),("you same","Usain"),("you saying","Usain"),("Gina and Panton","Jean-Ann Panton"),("Gina and Pantin","Jean-Ann Panton"),("Kroskory","Croskery"),("Crossgary","Croskery"),("panting","Panton"),("goals,","golds,"),("hired","hide"),("Belle","Bail"),("of facade.","a facade.")]
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
for w in ws: w["w"] = w["w"].strip()
ws = [w for w in ws if not (w["w"] == "9." and 79.0 < w["s"] < 80.3)]   # whisper hallucination over silence between parts 2c/3a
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
for a_, b_ in [("958.","9.58."),("1919.","19.19."),("12 .7","12.7"),("6 .2","6.2"),("4 .5","4.5"),("12 ,000","12,000"),("Imma","I'ma"),("paper. 9.","paper."),("Gina and","Jean-Ann"),("Pantin","Panton"),("You same boat","Usain Bolt"),("You same","Usain"),("you same","Usain"),("you saying","Usain"),("hired from","hide from"),("Olympic goals","Olympic golds"),("Belle denied","Bail denied"),("Kroskory","Croskery"),("Crossgary","Croskery"),("panting","Panton"),("trial of facade","trial a facade"),("suspend a license","suspend their license")]:
    srt = srt.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
