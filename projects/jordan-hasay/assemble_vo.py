"""Assemble the Jordan Hasay clone VO (Erin Brown Real, eleven_v4, stab 0.35, sim 0.95), Dec 7 2026.
Every take used PASSED tools/accent_gate.py (see vo_takes.md). Part 3 failed twice -> split into 3a/3c (3c reworded);
5b failed + repeated lines -> split into 5x/5y; 6a reworded ("passed away, outta nowhere").
Repeat glitches cut at measured silence (raw seconds, safe_point): 1b at 10.23, 3a at 12.97, 7b at 13.53."""
import subprocess, json, numpy as np
V = "/tmp/claude-0/s/851109951036/scratchpad/hasay/vo"
SR = 48000
LABS = ["1a","1b","2a","2b","3a","3c","4a","4b","5a","5x","5y","6a","6b","7a","7b","8","9","10a","10b","11a","11b","12","13a","13b"]
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.01)[0]
    return x[max(0, on[0]-int(0.06*SR)):min(len(x), on[-1]+int(0.12*SR))]
num = lambda l: ''.join(c for c in l if c.isdigit())
out, offs, t = [], {}, 0.0
for i, lab in enumerate(LABS):
    x = trim(load(f"{V}/proc/{lab}.mp3"))
    if i:
        gap = 0.55 if num(lab) == num(LABS[i-1]) else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/home/user/YouTube-/projects/jordan-hasay/vo_hasay.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/jordan-hasay/parts_off.json","w"), indent=1); print(offs, round(t,1))
