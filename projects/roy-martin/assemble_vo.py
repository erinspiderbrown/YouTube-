"""Assemble the Roy Martin clone VO (Erin Brown Real, eleven_v4, stab 0.35, sim 0.95), Dec 8 2026.
Every take PASSED tools/accent_gate.py (vo_takes.md). 14a: repeated sentence cut in procvo; 9a/21b reworded, 12 merged after failed takes."""
import subprocess, json, numpy as np
V = "/tmp/claude-0/s/851109951036/scratchpad/martin"
SR = 48000
LABS = ["1a", "1b", "1c", "2a", "2b", "3", "4", "5a", "5b", "6", "7", "8", "9a", "9b", "10a", "10b", "11a", "11b", "12", "13a", "13b", "14a", "14b", "15", "16", "17", "18a", "18b", "19", "20", "20b", "20c", "21a", "21b"]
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
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/home/user/YouTube-/projects/roy-martin/vo_martin.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/roy-martin/parts_off.json","w"), indent=1); print(offs, round(t,1))
