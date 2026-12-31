"""Captions for the Hasay video: VO whisper words (fixed spellings), short cues, mapped onto the final timeline (soundbites inserted)."""
import json, re, hasay_build as B
B.TL()
FIX = [("and Back when", "and Galen Rupp, back when"), ("In pen, and then", "In pen. And then"), ("Jordan Hussein", "Jordan Hasay"), ("Jordan Hussey", "Jordan Hasay"), ("2 2057", "2:20:57"), ("two 2057", "2:20:57"), ("4 14 50", "4:14.50"),
       ("before 14,", "4:14,"), ("Yousada Ban", "USADA bans"), ("Dina Kaster than", "Deena Kastor"), ("Mary Kane", "Mary Cain"), ("223 flat", "2:23 flat"),
       ("225 top", "2:25, top"), ("237 .57,", "2:37:57,"), ("Semi -final", "Semi-final"), ("Four time All -American", "4-time All-American"),
       ("low -key", "low-key"), ("10 ,000", "10,000"), ("saying road", "saying wrote"), ("to be a shining", "'To Be A Shining"), ("star.", "Star.'"),
       ("Joan Benoit Samuelson, course", "Joan Benoit Samuelson's course"), ("16 year old", "16-year-old")]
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
for a_, b_ in [("Semi -final", "Semi-final"), ("All -American", "All-American"), ("low -key", "low-key"), ("10 ,000", "10,000"), ("Four time", "4-time"), ("in 223", "in 2:23")]:
    srt = srt.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
