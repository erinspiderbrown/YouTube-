"""Captions for the Roy Martin video: VO whisper words (fixed spellings), short cues, mapped onto the final timeline (soundbites inserted)."""
import json, re, martin_build as B
B.TL()
FIX = [("Lowes","Lyles"),("Kersey","Kersee"),("Joyner Kersee","Joyner-Kersee"),("43 -5","43.5"),("in 1975 and you","in 19.75 and you"),("Ernest","Earnest"),("Deloach","DeLoach")]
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
for a_, b_ in [("2028","20.28"),("2013, ","2013, "),("1018","10.18"),("ran 2005","ran 20.05"),("2005,","20.05,"),("43-5","43.5"),("into 200","in the 200"),("Imma","I'ma"),("state meeting Austin","state meet in Austin"),("Summer in 1984","Summer of 1984"),("Lowes","Lyles"),("Kersey","Kersee"),("put him in his track","put him in its track"),("ran 1975","ran 19.75"),("run in 1975","running 19.75"),("Joyner Kersee","Joyner-Kersee"),("43 -5","43.5"),("in 1975 and you","in 19.75 and you"),("track and field news","Track and Field News")]:
    srt = srt.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
