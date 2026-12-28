"""NAME ACCENT GATE (user, 28 Dec 2026: "Don't pronounce any of the names with any accents that's not my original").
accent_gate.py scores 5 s windows, so one name said with a foreign accent can hide inside a passing take. This scores 1.6, 2.2 and 3 s
windows centred on every NAME (word times from a takes json: {take: {"words": [[w, s, e], ...]}}) against same-length windows of the same
take without a name. FAIL when the names lean away from US English: a non-US label at 0.45+ in 2 of the 3 windows.
usage: python3 name_accent_gate.py TAKES.json TAKE_DIR name1,name2,... TAKE_KEY..."""
import sys, json, numpy as np, torch
import accent_gate as A
T = json.load(open(sys.argv[1])); D = sys.argv[2]; N = tuple(sys.argv[3].lower().split(",")); bad = 0
def cls(x, t, w):
    a = max(0, int((t - w / 2) * A.SR)); s = x[a:a + int(w * A.SR)].copy()
    with torch.no_grad(): o = A.acc.classify_batch(torch.tensor(s).unsqueeze(0))
    p = o[0][0].numpy(); lab = o[3][0]; return lab, float(o[1][0])
for k in sys.argv[4:]:
    x = A.load(f"{D}/{k}.mp3"); W = T[k]["words"]; hits = [w for w in W if w[0].strip().lower().startswith(N)]; msg = []
    for w in hits:
        r = [cls(x, (w[1] + w[2]) / 2, d) for d in (1.6, 2.2, 3.0)]
        off = [f"{l} {s:.2f}" for l, s in r if l != "us"]; f = sum(l != "us" and s >= .45 for l, s in r) >= 2
        if f: bad += 1
        msg.append(f"{w[0].strip()}@{w[1]:.1f}{' FAIL' if f else ''}[{', '.join(off)}]")
    ctl = [cls(x, t, 2.2)[0] != "us" for t in np.arange(1.5, len(x) / A.SR - 1.5, 1.5)]
    print(k[:10], " ".join(msg), f"| non-name windows off-US: {sum(ctl)}/{len(ctl)}", flush=True)
sys.exit(1 if bad else 0)
