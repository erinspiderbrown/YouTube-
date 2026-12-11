"""Zhoya VO (voice C): picked accent-gate PASS takes -> remove v4 repeats in measured silence -> atempo 0.94 + match_rhythm -> tc/proc/<lab>.mp3
Repeat handling: default keeps the first copy (cut before the 2nd); DROPFIRST parts keep the 2nd, complete copy."""
import sys,subprocess,json,os,re,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/sz"; os.makedirs(f"{S}/proc",exist_ok=True)
PK=json.load(open(f"{S}/picks.json")); SR=44100
DROPFIRST={"2d","3b2","7d"}
def norm(w): return re.sub(r"[^a-z0-9]","",w.lower())
def words(k):
    J=json.load(open(f"{S}/vck/{k}.json"))
    return [(norm(w["w"]),w["s"],w["e"]) for seg in J for w in seg["words"] if norm(w["w"])]
def bpt(x,W,i):
    if i==0: return 0.0
    t=(W[i-1][2]+W[i][1])/2; return safe_point(x,SR,t,search=min(.3,max(.05,(W[i][1]-W[i-1][2])/2+.15)))
log={}
for lab,k in PK.items():
    W=words(k); n=[w[0] for w in W]; rep=None
    for i in range(6,len(n)-5):
        js=[j for j in range(0,i-5) if n[j:j+6]==n[i:i+6]]
        if js: rep=(js[0],i); break
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{S}/voall/{k}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
    if rep:
        j,i=rep; f=int(.03*SR)
        if lab in DROPFIRST:
            a,b=bpt(x,W,j),bpt(x,W,i); h=x[:int(a*SR)].copy(); tl=x[int(b*SR):].copy()
            if len(h)>f: h[-f:]*=np.linspace(1,0,f)
            tl[:f]*=np.linspace(0,1,f); x=np.concatenate([h,np.zeros(int(.25*SR),np.float32),tl]) if len(h) else tl
            log[lab]=f"dropped first copy {a:.2f}-{b:.2f}"
        else:
            b=bpt(x,W,i); x=x[:int(b*SR)]; x[-f:]*=np.linspace(1,0,f); log[lab]=f"cut at {b:.2f}s before '{W[i][0]}'"
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],input=x.tobytes(),check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc/_t.mp3"); print(json.dumps(log,indent=1))
