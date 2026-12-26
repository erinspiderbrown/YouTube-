"""Suzy Favor Hamilton VO (voice C). Every take PASSED tools/accent_gate.py. eleven_v4 sometimes says a sentence twice:
KEEP lists raw-time ranges of one clean read; each edge moved into measured silence (safe_point).
Then match_rhythm (no slow-down: user picked regular speed, 13 Dec 2026) -> scratchpad/suzy/proc/<lab>.mp3"""
import sys,subprocess,json,os,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/suzy"; os.makedirs(f"{S}/proc",exist_ok=True)
_VP=json.load(open("/home/user/YouTube-/projects/suzy-favor-hamilton/vo_picks.json"))["picks"]; SR=44100
PK={l:v[0] for l,v in _VP.items()}
KEEP={l:(v[1] if isinstance(v[1][0],list) else [v[1]]) for l,v in _VP.items() if v[1]}
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
def path(k):
    import glob; return glob.glob(f"{S}/vo_raw/*_{k}.mp3")[0]
only=sys.argv[1:]
for lab,k in PK.items():
    if (only and lab not in only) or not k: continue
    x=rd(path(k)); L=len(x)/SR; parts=[]
    for a,b in KEEP.get(lab,[(0,99)]):
        a=0 if a==0 else safe_point(x,SR,a,search=0.25); b=L if b>=L else safe_point(x,SR,b,search=0.25)
        y=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); parts.append(y)
        if lab in KEEP: print(lab,k,round(a,2),round(b,2))
    y=np.concatenate([np.concatenate([p,np.zeros(int(.35*SR),np.float32)]) for p in parts])[:-int(.35*SR)]
    tmp=f"{S}/proc/_t_{lab}.mp3"
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",tmp],input=y.tobytes(),check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",tmp,f"{S}/proc/{lab}.mp3"],check=True,capture_output=True); os.remove(tmp)
print(len(os.listdir(f"{S}/proc")))
