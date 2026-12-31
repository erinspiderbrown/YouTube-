"""Assemble the Cooper clone VO (voice C: Erin Brown Real, eleven_v4, stab 0.35, sim 0.95). Every take PASSED tools/accent_gate.py; repeats trimmed in procvo.py."""
import subprocess, json, numpy as np
V = "/tmp/claude-0/s/851109951036/scratchpad/tc"; SR = 48000
LABS = ["1a", "1b", "1c", "2a", "2b", "2c", "2d", "3a", "3b", "3c", "3d", "3e", "4a", "4b", "4c", "4d", "4e", "5a", "5b", "5c", "6a", "6b", "6c", "6cc", "6d", "6e", "7a", "7b", "7c", "7d", "7e", "7f", "8a", "8b", "8c", "9a", "9b", "9c", "9d", "9e"]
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
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/home/user/YouTube-/projects/tyrese-cooper/vo_cooper.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/tyrese-cooper/parts_off.json","w"), indent=1); print(round(t,1))
