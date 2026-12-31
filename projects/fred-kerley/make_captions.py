"""Captions for the Fred Kerley video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted),
shifted for the 23.2 s mid-roll inserted before the chapter 2 card. Usage: make_captions.py MR_T"""
import json, re, sys, kf_build as B
B.build_edl()
ws = [dict(w) for w in B.WORDS]
MRD = 23.2
MR = float(sys.argv[1])   # mid-roll insert time in the rendered (pre-mid-roll) file, measured
for w in ws: w["w"] = w["w"].strip()
_m = []   # glue split numbers ("9" ".97", "$250" ",000") back into one word
for w in ws:
    if _m and w["w"][:1] in ".," and w["w"][1:2].isdigit(): _m[-1] = dict(_m[-1], w=_m[-1]["w"] + w["w"], e=w["e"])
    else: _m.append(w)
ws = _m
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
    elif B.FT(a) < MR < B.FT(c[-1]["e"]):   # never let a cue run across the mid-roll
        k = max(1, sum(1 for w in c if B.FT(w["s"]) < MR))
        if k < len(c): parts = [c[:k], c[k:]]
    for p in parts:
        fa, fb = B.FT(p[0]["s"]), B.FT(p[-1]["e"]) + 0.15
        fa, fb = (fa + MRD if fa >= MR else fa), (fb + MRD if fb > MR else fb)
        out.append((fa, max(fb, fa + 0.8), " ".join(w["w"] for w in p)))
for i in range(len(out) - 1):
    if out[i][1] > out[i + 1][0]: out[i] = (out[i][0], out[i + 1][0] - 0.02, out[i][2])
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
FIX = [("Curly","Kerley"),("Curley","Kerley"),("Kearney","Kerley"),("Kishan ","Kishane "),("Kishawn","Kishane"),("Bednarik","Bednarek"),("Seville","Seville"),("Matadi","Matadi"),("tv","TV"),("Keeshane","Kishane"),("Liles","Lyles"),("Oblixaville","Oblique Seville"),("enhanced games","Enhanced Games"),("His band","His ban"),("that band","that ban"),("2.3 years","2, 3 years")]
for a_, b_ in FIX: srt = srt.replace(a_, b_)
for a_, b_ in [(r"\bolympics\b", "Olympics"), (r"\bolympians\b", "Olympians"), (r"\bolympic\b", "Olympic"), (r"\bioc\b", "IOC"), (r"\bi\b", "I"), (r"\bi'ma\b", "I'ma"), (r"\bnba\b", "NBA")]:
    srt = re.sub(a_, b_, srt)
srt = re.sub(r" -(year|old)", r"-\1", srt)
srt = re.sub(r"(\d+) -(\d) -(\d)\b", r"\1.\2\3", srt)
srt = re.sub(r"(\d+) [-.](\d+)", r"\1.\2", srt)
srt = srt.replace("3.06.7 -3", "3:06.73").replace("Then my PRs.", "Those my PRs.")
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; MR at", MR, "; last", s2t(out[-1][1]))
for k in ("1a", "2a", "3a", "4a", "5a", "6a", "7a", "8a"):
    t = B.FT(B.PART[k]); t = t + MRD if t >= MR else t
    print(k, f"{int(t // 60)}:{int(t % 60):02d}")
