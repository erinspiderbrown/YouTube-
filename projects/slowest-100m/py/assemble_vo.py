import re
"""Assemble the Bronson clone VO (voice C: Erin Brown Real, eleven_v4, stab 0.35, sim 0.95). Every take PASSED tools/accent_gate.py; repeats trimmed in procvo.py."""
import subprocess, json, numpy as np
V = "/tmp/claude-0/s/166448735427/scratchpad/nasra"; SR = 48000
LABS = list(json.load(open("/tmp/claude-0/s/166448735427/scratchpad/nasra/parts.json")))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","loudnorm=I=-16:TP=-1.5","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    x = x.copy(); q = int(.07*SR); x[-q:] *= np.linspace(1, 0, q)   # a take that ends while the last sound still rings
    x = np.concatenate([x, np.zeros(int(.4*SR), np.float32)])   # takes that end right on the word: fade over silence, not the word
    # Generous edges (onset -0.10 s, last sound +0.30 s at a -50 dB floor) plus fades, so no word tail is ever chopped (user, 18 Dec 2026).
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.003)[0]
    y = x[max(0, on[0]-int(0.10*SR)):min(len(x), on[-1]+int(0.30*SR))].copy()
    fi, fo = int(0.03*SR), int(0.12*SR); y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)**2
    return y
num = lambda l: re.match(r'\d+', l)[0]
out, offs, t = [], {}, 0.0
for i, lab in enumerate(LABS):
    x = trim(load(f"{V}/proc/{lab}.mp3"))
    if i:
        gap = 0.55 if num(lab) == num(LABS[i-1]) else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k","/tmp/claude-0/s/166448735427/scratchpad/nasra/vo_sl.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/tmp/claude-0/s/166448735427/scratchpad/nasra/parts_off.json","w"), indent=1); print(round(t,1))
