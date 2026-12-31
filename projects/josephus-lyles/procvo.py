"""Josephus VO (voice C). Every take PASSED tools/accent_gate.py. eleven_v4 often says a sentence twice:
KEEP lists the raw-time ranges of one clean read; each edge is moved into measured silence (safe_point).
Then atempo 0.94 + match_rhythm -> scratchpad/jl/proc/<lab>.mp3"""
import sys,subprocess,json,os,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/jl"; os.makedirs(f"{S}/proc",exist_ok=True)
PK=json.load(open("/home/user/YouTube-/projects/josephus-lyles/vo_picks.json")); SR=44100
KEEP={"1a":[(0,6.9)],"1b":[(0,7.8)],"1d":[(0,2.3)],"2b":[(0,7.2)],"2d":[(0,4.95)],"4a":[(0,6.75)],
 "4c":[(0,3.95),(7.7,13.45)],"4f2":[(4.1,99)],"5d":[(0,7.85)],"9b":[(0,5.6)],"11a1":[(0,3.8),(7.05,8.2)],"11c":[(0,8.1)]}
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
for lab,k in PK.items():
    x=rd(f"{S}/voall/{k}.mp3"); L=len(x)/SR; parts=[]
    for a,b in KEEP.get(lab,[(0,99)]):
        a=0 if a==0 else safe_point(x,SR,a,search=0.25); b=L if b>=L else safe_point(x,SR,b,search=0.25)
        y=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); parts.append(y)
        if lab in KEEP: print(lab,k,round(a,2),round(b,2))
    y=np.concatenate([np.concatenate([p,np.zeros(int(.35*SR),np.float32)]) for p in parts])[:-int(.35*SR)]
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],input=y.tobytes(),check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc/_t.mp3"); print(len(os.listdir(f"{S}/proc")))
