"""Captions for the Jamaica video: VO whisper words, short cues, mapped onto the final timeline (soundbites inserted),
shifted for the 23.2 s mid-roll inserted in the silence before part 2a."""
import json, re, jm_build as B
B.build_edl()
ws = [dict(w) for sg in json.load(open(f"{B.P}/words_raw.json")) for w in sg["words"]]
MRD = 23.2
MR = 54.45   # mid-roll insert point (final timeline): measured VO silence 54.15-54.8 before part 2a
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
FIX = [("Johann Blake", "Yohan Blake"), ("Johan", "Yohan"), ("Brianna", "Briana"), ("Conti", "Conte"), ("Balco", "BALCO"), ("Fraser Price", "Fraser-Pryce"),
       ("Shellyann", "Shelly-Ann"), ("Shelly Ann", "Shelly-Ann"), ("Jackco", "JADCO"), ("Merlin Ady", "Merlene Ottey"), ("Nandralone", "nandrolone"),
       ("Nestor", "Nesta"), ("Renee Ann", "Renee Anne"), ("Sharon", "Sherone"), ("Steven Francis", "Stephen Francis"), ("Campbell Brown", "Campbell-Brown"),
       ("oxalofrene", "oxilofrine"), ("methylhexanamine", "methylhexaneamine"), ("Wada", "WADA"), ("two-year band", "two-year ban"), ("year band", "year ban"),
       ("3 goals", "3 golds"), ("in 979", "in 9.79"), ("ran 980", "ran 9.80"), ("974,", "9.74,"), ("958 in", "9.58 in"), ("1919 in", "19.19 in"),
       ("people happen next", "peep what happened next"), ("exact sum of the", "exact summer the"), ("The quarter arbitration", "The Court of Arbitration"),
       ("Frader", "Frater"), ("Freida", "Frater"), ("2 year band", "2-year ban"), ("band back in", "ban back in"), ("JAGCO", "JADCO"), ("Jadco", "JADCO")]
srt = "".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out))
for a_, b_ in FIX: srt = srt.replace(a_, b_)
open(f"{B.P}/captions_mr.srt", "w").write(srt)
print(len(out), "cues; MR at", MR, "; last", s2t(out[-1][1]))
for k in ("1a", "2a", "3a", "4a", "5a", "6a", "7a", "8a", "9a", "10a", "10b", "11a"):
    t = B.FT(B.PART[k]); t = t + MRD if t >= MR else t
    print(k, f"{int(t // 60)}:{int(t % 60):02d}")
