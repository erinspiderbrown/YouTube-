"""Sydney VO (voice C): picked PASS takes -> trim v4 repeats (cut in silence before the 2nd occurrence) -> atempo 0.94 + match_rhythm -> syd/proc/<lab>.mp3"""
import sys,subprocess,json,os,re,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/syd"; os.makedirs(f"{S}/proc",exist_ok=True)
PK=json.load(open(f"{S}/vo/picks.json")); SR=44100
def norm(w): return re.sub(r"[^a-z0-9]","",w.lower())
def words(lab):
    J=json.load(open(f"{S}/vochk/{lab}.json"))
    return [(norm(w["w"]),w["s"],w["e"]) for seg in J for w in seg["words"]]
log={}
for lab,k in PK.items():
    W=words(lab); n=[w[0] for w in W]; cut=None
    for i in range(6,len(n)-5):
        g=n[i:i+6]
        if any(n[j:j+6]==g for j in range(0,i-5)): cut=i; break
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{S}/vo/{k}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
    if cut:
        t=(W[cut-1][2]+W[cut][1])/2; b=safe_point(x,SR,t,search=min(.3,(W[cut][1]-W[cut-1][2])/2+.15))
        x=x[:int(b*SR)]
        f=int(.03*SR); x[-f:]*=np.linspace(1,0,f); log[lab]=f"cut at {b:.2f}s before '{W[cut][0]}'"
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],input=x.tobytes(),check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc/_t.mp3"); print(json.dumps(log,indent=1))
