"""Captions for the Tara Davis-Woodhall video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted),
shifted for the 23.2 s mid-roll inserted in the silence before part 2a."""
import json, re, td_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_vo.json")) for w in sg["words"]]
MRD = 23.2
MR = 46.95   # mid-roll insert point: VO silence 46.35-47.25 before part 2a (chapter 1 card)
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
FIX = [("USA DA", "USADA"), ("$6.99", "6.99"), ("46-43", "46.43"), ("46 -43", "46.43"), ("phone block", "foam block"), ("Imma", "I'ma"),
       ("whole band", "whole ban"), ("month band", "month ban"), ("Meats", "Meets"), ("some type of weight", "some type of way"), ("Terra", "Tara"), ("terror", "Tara"),
       ("7 -16", "7.16"), ("716", "7.16"), ("Grand Slam track", "Grand Slam Track"), ("lowkey", "low-key"), ("Tara win", "Tara won"),
       ("$ 6.99", "6.99"), ("4 olympic golds", "4 Olympic golds"), ("olympic", "Olympic"), ("Your time is past", "Your time has passed"), ("Woodhall", "Davis"), ("Terry Davis", "Tara Davis"), ("Tera", "Tara")]
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
for a_, b_ in FIX: srt = srt.replace(a_, b_)
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; MR at", MR, "; last", s2t(out[-1][1]))
for k in ("1a", "2a", "4a", "7a", "8a", "9a"):
    t = B.FT(B.PART[k]); t = t + MRD if t >= MR else t
    print(k, f"{int(t // 60)}:{int(t % 60):02d}")
