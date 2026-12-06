"""Assemble the Gabby Thomas clone VO from accent-gate PASS takes (see vo_takes.md)."""
import subprocess, json, numpy as np, os
V = "/tmp/claude-0/s/851109951036/scratchpad/gabby/vo"
SR = 48000
TAKES = [("1a","gvo2/p1a_t2"),("1b","gvo1/p1b"),("2ax","gvo3/p2ax_t2"),("2ay","gvo3/p2ay_t1"),("2b","gvo2/p2b_t3"),
 ("3x","gvo3/p3x_t2"),("3y","gvo3/p3y_t2"),("4x","gvo3/p4x_t1"),("4y","gvo3/p4y_t2"),("5a","gvo1/p5a"),("5b","gvo1/p5b"),
 ("6a","gvo1/p6a"),("6b","gvo1/p6b"),("7a","gvo2/p7a_t2"),("7b","gvo2/p7b_t2"),("8x","gvo3/p8x_t1"),("8y","gvo3/p8y_t1"),
 ("9","gvo2/p9_t3"),("10a","gvo2/p10a_t3"),("10b","gvo2/p10b_t3"),("11a","gvo1/p11a"),("11b","gvo1/p11b"),
 ("12ax","gvo3/p12ax_t1"),("12ay","gvo3/p12ay_t1"),("12b","gvo2/p12b_t2"),("13","gvo1/p13"),("14","gvo1/p14"),("15","gvo2/p15_t2")]
CUTS = {'10b': ('start', 5.3, 6.3), '12b': ('end', 24.6, 25.7)}  # 10b said its first line twice; 12b tail repeated 'But peep what Gabby did'
os.makedirs(f"{V}/proc", exist_ok=True)
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.01)[0]
    return x[max(0, on[0]-int(0.06*SR)):min(len(x), on[-1]+int(0.12*SR))]
def part(l): return ''.join(c for c in l if c.isdigit())
out, offs, t = [], {}, 0.0
for i,(lab,f) in enumerate(TAKES):
    subprocess.run(f"ffmpeg -v error -nostdin -y -i {V}/{f}.mp3 -af atempo=0.94 -ac 1 -ar 44100 {V}/proc/a{lab}.wav && python3 /home/user/YouTube-/tools/match_rhythm.py {V}/proc/a{lab}.wav {V}/proc/b{lab}.wav > /dev/null && ffmpeg -v error -nostdin -y -i {V}/proc/b{lab}.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 {V}/proc/p{lab}.wav", shell=True, check=True)
    x = trim(load(f"{V}/proc/p{lab}.wav"))
    if lab in CUTS:   # take repeats a line: cut at the quietest 80 ms in the window (local seconds after trim)
        kind, a, b = CUTS[lab]; e = np.convolve(x**2, np.ones(3840)/3840, mode="same")
        c = int(a*SR) + int(np.argmin(e[int(a*SR):int(b*SR)])); print(lab, kind, "cut at", round(c/SR,2))
        x = trim(x[c:]) if kind == "start" else trim(x[:c])
    if i:
        gap = 0.55 if part(lab) == part(TAKES[i-1][0]) else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k",f"{V}/vo_gt.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open("/home/user/YouTube-/projects/gabby-thomas/parts_off.json","w"), indent=1); print(offs, round(t,1))
