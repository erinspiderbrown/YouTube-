import sys, subprocess, json, numpy as np
V = "/tmp/claude-0/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3/scratchpad/kalen/vo"
SR = 48000
TAKES = [("1a","raw2/p1a_t1.mp3"),("1b","raw3/p1b_gs6gHNy.mp3"),("2","raw3/p2_gQ9HNd2.mp3"),
 ("3a","raw3/p3a_g9r3bfA.mp3"),("3b","raw4/p3b_gpKdk.mp3"),("4a","raw3/p4a_g14wv4H.mp3"),("4b","raw2/p4b_t2.mp3"),
 ("5","raw/p5_t1.mp3"),("6","raw/p6_t2.mp3"),("7a","raw3/p7a_cut.wav"),("7b","raw3/p7b_gbSwXXF.mp3"),
 ("8a1","raw4/p8a1v2_T2m.mp3"),("8a2","raw4/p8a2_HwE.mp3"),("8b","raw3/p8b_gwbVrFB.mp3")]
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same")); on = np.where(e > 0.01)[0]
    a = max(0, on[0] - int(0.06*SR)); b = min(len(x), on[-1] + int(0.12*SR)); return x[a:b]
out, offs, t = [], {}, 0.0
for i,(lab,f) in enumerate(TAKES):
    n = lab
    subprocess.run(f"ffmpeg -v error -nostdin -y -i {V}/{f} -af atempo=0.94 -ac 1 -ar 44100 {V}/proc/a{n}.wav && python3 /home/user/YouTube-/tools/match_rhythm.py {V}/proc/a{n}.wav {V}/proc/b{n}.wav > /dev/null && ffmpeg -v error -nostdin -y -i {V}/proc/b{n}.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 {V}/proc/p{n}.wav", shell=True, check=True)
    x = trim(load(f"{V}/proc/p{n}.wav"))
    if lab == "1b":   # take repeats its opening line after "fraud in da hundred": cut at the quietest 80 ms in the gap
        e = 20*np.log10(np.sqrt(np.convolve(x**2, np.ones(480)/480, mode="same"))+1e-9)
        a, b = int(32.2*SR), int(33.0*SR); c = a + int(np.argmin(np.convolve(e[a:b], np.ones(3840)/3840, mode="same")))
        print("1b cut at", c/SR); x = trim(x[:c])
    if i:
        same = lab[0] == TAKES[i-1][0][0]
        gap = 0.55 if same else 0.95
        out.append(np.zeros(int(gap*SR), np.float32)); t += gap
    offs[lab] = round(t, 2); out.append(x); t += len(x)/SR
y = np.concatenate(out)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","256k",f"{V}/vo_kw.mp3"], input=y.tobytes(), check=True)
json.dump(offs, open(f"{V}/parts_off.json","w")); print(offs, round(t,1))
