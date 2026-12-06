"""Assemble the Yaseen 2:03:30 clone VO from accent-gate PASS takes (Erin Brown Real, 6 Dec 2026).
Gate results: 3_t1, 4_t1, 6b_t1, 7b_t2, 8_t2 FAILED (voice sim); every part used here PASSED.
3 = 3b_t1 (reworded: "da last four winners all ran two oh two or better"). 7b_t1 repeated its first two sentences after "life." -> cut at safe_point 14.52 s (sel/7b.mp3)."""
import subprocess, json, numpy as np
V = "/tmp/claude-0/s/851109951036/scratchpad/yas203/vo"
SR = 48000
LABS = ["1a", "1b", "2a", "2b", "3", "4", "5", "6a", "6b", "7a", "7b", "8"]   # proc/<lab>.mp3 = atempo 0.94 + match_rhythm
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.01)[0]
    return x[max(0, on[0]-int(0.06*SR)):min(len(x), on[-1]+int(0.12*SR))]
def part(l): return ''.join(c for c in l if c.isdigit())
out, offs, t = [], {}, 0.0
for i, lab in enumerate(LABS):
    x = trim(load(f"{V}/proc/{lab}.mp3"))
    if i:
        gap = 0.55 if part(lab) == part(LABS[i-1]) else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/home/user/YouTube-/projects/yaseen-203/vo_y.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/yaseen-203/parts_off.json","w"), indent=1); print(offs, round(t,1))
