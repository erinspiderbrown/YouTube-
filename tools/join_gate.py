"""JOIN GATE (user, 30 Dec 2026: "no abrupt cuts or switches from videos where it cuts off the sentences, as well as the narration").
Looks at both sides of every narration<->clip handoff in the two finished stems.
 1. LEVEL: the last 30 ms before a stem goes silent, and the first 30 ms after it starts, must be at least 14 dB under that stem's own speech
    (a join that lands on a word is loud there).
 2. GAP: 0.10 s or more between one voice ending and the other starting.
 usage: python3 join_gate.py VO_STEM.wav CLIP_STEM.wav JOINS.json   JOINS = [{"name":..., "t0": clip start, "t1": clip end}, ...] seconds"""
import sys, json, subprocess, numpy as np
SR = 16000; H = 160
def db(p):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    n = len(x) // H; return 20 * np.log10(np.sqrt(np.mean(x[:n * H].reshape(n, H) ** 2, 1)) + 1e-7)
def main():
    vo, cl = db(sys.argv[1]), db(sys.argv[2]); J = json.load(open(sys.argv[3])); bad = 0
    def edge(d, a, b, where):   # d over [a,b] s: speech level, level right at the outer edge, first/last loud frame
        s = d[max(0, int(a * 100)):int(b * 100)]
        if len(s) < 10: return None
        sp = np.percentile(s, 80)
        if sp < -60: return None   # that stem is silent here (no narration after the last clip): no edge to judge
        on = np.where(s > sp - 22)[0]
        if not len(on): return None
        k = on[0] if where == "start" else on[-1]; rim = s[max(0, k - 3):k + 1].min() if where == "start" else s[k:k + 4].min()
        raw = s[:3].max() if where == "start" else s[-3:].max()
        # how fast it jumps: 30 ms around the first / last loud frame
        w = s[k:k + 5].max() - (s[k - 4] if k >= 4 else -120) if where == "start" else s[max(0, k - 4):k + 1].max() - (s[k + 4] if k + 4 < len(s) else -120)
        return dict(sp=sp, t=a + k / 100, raw=raw - sp, jump=w)
    for j in J:
        t0, t1 = j["t0"], j["t1"]; msg = []
        for nm, e in (("clip in", edge(cl, t0, t1, "start")), ("clip out", edge(cl, t0, t1, "end")), ("voice out", edge(vo, max(0, t0 - 6), t0, "end")), ("voice in", edge(vo, t1, t1 + 6, "start"))):
            if e is None: continue
            if e["raw"] > -14: msg.append(f"{nm} is loud at the cut ({e['raw']:.0f} dB)")
            j[nm] = e["t"]
        if "voice out" in j and j.get("clip in", 1e9) - j["voice out"] < .10: msg.append("no breath before the clip")
        if "voice in" in j and j["voice in"] - j.get("clip out", 0) < .10: msg.append("no breath after the clip")
        print(("FAIL " if msg else "ok   ") + f"{t0:7.2f}-{t1:7.2f} {j['name']:12s} " + "; ".join(msg)); bad += bool(msg)
    print("PASS" if not bad else f"FAIL: {bad} joins"); sys.exit(bool(bad))
main()
