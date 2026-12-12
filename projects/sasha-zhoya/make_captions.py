"""Captions for the Tyrese Cooper video: VO whisper words (fixed spellings), short cues, mapped onto the final timeline (soundbites inserted)."""
import json, re, zhoya_build as B
B.build_edl()
FIX = [("Tyreese","Tyrese"),("Miami, New Orleans,","Miami Norland,"),("Norlin","Norland"),("Hines","Hinds"),("Karani","Kirani"),("Spreaders","Sprinters"),("raised","raced"),("band,","ban,"),("Imma","I'ma")]
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
for w in ws: w["w"] = w["w"].strip()
pass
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
for a_, b_ in [("20 .98","20.98"),("4523","45.23"),("3287","32.87"),("2051","20.51"),("47 -19","47.19"),("45 -23","45.23"),("1 .37","1:37"),("A 22.","A .22."),("break down how I\nwent","break down how it\nwent"),("down how I\n","down how it\n"),("a 22 with","a .22 with"),("\n22 with one","\n.22 with one")]:
    srt = srt.replace(a_, b_)
open(f"{B.P}/captions.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
# --- Zhoya number/name fixes on the written srt
s = open(f"{B.P}/captions.srt").read()
for a_, b_ in [("Zoya", "Zhoya"), (" dues ", " dudes "), ("3 -4", "3-4"), ("72 .71", "7,271"), ("Then the 202.", "Then the 200 too."), ("Day Sports Institute", "their sports institute"), ("20 -26 came", "2026 came"), ("20.26 came", "2026 came"), ("Jacobi", "Ja'Kobe"), ("Le Ezra", "Le'Ezra")]:
    s = s.replace(a_, b_)
s = re.sub(r"(?<![\d:,])\b(\d+) [.-](\d+)\b", r"\1.\2", s)
s = re.sub(r"(?<![\d:,])\b1([23])(\d\d)\b(?![,:])", r"1\1.\2", s)
s = re.sub(r"\b734\b", "7.34", s)
s = s.replace("20.26 came", "2026 came")
open(f"{B.P}/captions.srt", "w").write(s)
s = open(f"{B.P}/captions.srt").read().replace("Brown ran 12\n", "Brown ran 12.72\n").replace("\n-72 at the World", "\nat the World")
open(f"{B.P}/captions.srt", "w").write(s)
s = open(f"{B.P}/captions.srt").read().replace("scholarship at Day Sports\n", "scholarship at their sports\n").replace("\nInstitute, but", "\ninstitute, but")
open(f"{B.P}/captions.srt", "w").write(s)
