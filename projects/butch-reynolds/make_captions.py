"""Captions for the Butch Reynolds video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted)."""
import json, br_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
FIX = {"Nangelone.": "nandrolone.", "Nebbiolo.": "Nebiolo.", "column.": "call him.", "4386,": "43.86,", "4329,": "43.29,", "44-14.": "44.14.",
       "sampled.": "sample.", "$27,356,000.": "$27,356,008.", "lined": "line", "day": "da", "them.": "him."}
MR, MRD = 112.39, 23.2   # mid-roll insert point and length
for i, w in enumerate(ws):
    w["w"] = w["w"].strip()
    if w["w"] == "them." and ws[i - 1]["w"].strip() != "cleared": continue
    if w["w"] in FIX and not (w["w"] == "day" and ws[i + 1]["w"].strip() not in ("A", "B")): w["w"] = FIX[w["w"]]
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
out = [(a, b, t.replace("cleared them", "cleared him").replace("accused them", "accused him")) for a, b, t in out]
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; last", s2t(out[-1][1]))
s = open(f"{B.P}/captions_mr.srt").read()
for a_, b_ in [("256.29", "2:56:29"), ("234-28", "2:34:28"), ("2-31-56", "2:31:56"), ("256 12", "2:56:12"), ("with 252.", "with 2:52:12."), ("in 319, 325", "in 3:19, 3:25"),
               ("run 320", "run 3:20"), ("Guro", "Gareau"), ("Jaclyn", "Jacqueline"), ("Bill Rogers", "Bill Rodgers"), ("Kyle Stroud", "Kyle Strode"), ("Imma", "I'ma"),
               ("close changes", "clothes changes"), ("maths out", "mats out"), ("Rich Rodriguez", "Richard Rodriguez"), ("Kip Dental", "Kip's dental"), ("Missoula Montana", "Missoula, Montana"),
               ("for the none at all.", "for the world federation said there's no doubt, none at all."), ("$27 ,356 ,000.", "$27,356,008."), ("Semi -final,", "Semifinal,"), ("44 -14.", "44.14.")]:
    s = s.replace(a_, b_)
open(f"{B.P}/captions_mr.srt", "w").write(s)
