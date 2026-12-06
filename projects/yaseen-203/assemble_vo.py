"""Assemble the Yaseen 2:03:30 clone VO from accent-gate PASS takes (Erin Brown Real, 6 Dec 2026).
Gate results: 3_t1, 4_t1, 6b_t1, 7b_t2, 8_t2 FAILED (voice sim); every part used here PASSED.
v2 (10-12 min cut): 2b2 = 2b_t2 (passes Melak, not "held off"), D1_t5, D2_t1, D3_t1, Y1_t2, Y2_t2, Y3_t1, T1_t5, T2_t1 (vo2/raw). D1 v2 drops "out of Ethiopia" (place name on screen).
3 = 3b_t1 (reworded: "da last four winners all ran two oh two or better"). 7b_t1 repeated its first two sentences after "life." -> cut at safe_point 14.52 s (sel/7b.mp3)."""
import subprocess, json, sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools"); from safe_cuts import safe_point
V = "/tmp/claude-0/s/851109951036/scratchpad/yas203/vo"
SR = 48000
LABS = ["1a", "1b", "2a", "2b2", "D1", "D2", "D3", "3", "Y1", "Y2", "Y3", "4", "5", "6a", "6b", "7a", "7b", "T1", "T2", "8"]   # proc/<lab>.mp3 = atempo 0.94 + match_rhythm
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.01)[0]
    return x[max(0, on[0]-int(0.06*SR)):min(len(x), on[-1]+int(0.12*SR))]
def part(l): return l[0]
# v4 repetition glitches, cut at measured silence (trimmed-local seconds, snapped by safe_point):
# 2b2 repeated "grown man race / He competed / I gotta give him dat" 3x -> keep up to the 1st.
# D1 repeated its first two sentences after "course record." -> cut there.
# D2 and Y2 "Then, then his first marathon" -> drop the first "Then,".
# Y3 repeated "came right here ... ain't show up." -> keep the 1st, jump to "He coached himself ...".
KEEP = {"2b2": [(0, 29.9)], "D1": [(0, 20.08)], "Y2": [(0.57, None)], "D2": [(0.6, None)], "Y3": [(0, 11.69), (23.12, None)]}
def keep(x, lab):
    if lab not in KEEP: return x
    segs = []
    for a, b in KEEP[lab]:
        a = safe_point(x, SR, a, search=0.1 if lab == "D2" else 0.18) if a else 0.0
        b = safe_point(x, SR, b, search=0.18) if b else len(x)/SR
        y = x[int(a*SR):int(b*SR)].copy(); f = int(0.01*SR); y[:f] *= np.linspace(0,1,f); y[-f:] *= np.linspace(1,0,f)
        if segs: segs.append(np.zeros(int(0.45*SR), np.float32))
        segs.append(y)
    return trim(np.concatenate(segs))
out, offs, t = [], {}, 0.0
for i, lab in enumerate(LABS):
    x = keep(trim(load(f"{V}/proc/{lab}.mp3")), lab)
    if i:
        gap = 0.55 if part(lab) == part(LABS[i-1]) else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/home/user/YouTube-/projects/yaseen-203/vo_y.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/yaseen-203/parts_off.json","w"), indent=1); print(offs, round(t,1))
