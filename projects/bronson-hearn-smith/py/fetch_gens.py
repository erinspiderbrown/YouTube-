"""Pull finished generations (voice takes, music, sfx) found in this session's tool results. Part is matched by prompt text."""
import json,re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
B="/root/.claude/projects/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3"; S="/tmp/claude-0/s/851109951036/scratchpad/bz"
P=json.load(open("/tmp/claude-0/s/851109951036/scratchpad/bz/parts.json"))
F="SbezGeFF0wr3ElqJw6SX"; G={}
def scan(o):
    if isinstance(o,dict):
        if o.get("generations") and o.get("flow_id")==F:
            for g in o["generations"]:
                if g.get("status")=="completed" and g.get("content_url") and g.get("created_at_unix_ms",0)>1798631900000: G[g["id"]]=g
        for v in o.values(): scan(v)
    elif isinstance(o,list):
        for v in o: scan(v)
    elif isinstance(o,str) and '"generations"' in o and F in o:
        try: scan(json.loads(o))
        except Exception: pass
for f in glob.glob(B+"/tool-results/*.txt"):
    t=open(f,errors="ignore").read()
    if F in t: scan(t)
for ln in subprocess.run(["tail","-c","30000000",B+".jsonl"],capture_output=True,text=True,errors="ignore").stdout.splitlines():
    if F in ln and "generations" in ln:
        try: scan(json.loads(ln))
        except Exception: pass
def job(g):
    p=g["prompt"]; m=re.search(r"Track (\d)",p)
    if g["model_id"]=="eleven_v4":
        b=p.split("] ",1)[1]; ks=[k for k,v in P.items() if v[:75]==b[:75]]
        if not ks: return
        outs=[f"{S}/vo2/{ks[0]}_{g['id']}.mp3",f"{S}/vo_raw/{ks[0]}_{g['id']}.mp3"]
    elif g["model_id"].startswith("gpt-image"): outs=[f"{S}/obj/{p.split()[1].strip('.')}.png"]
    elif m: outs=[f"{S}/music/M{m.group(1)}.mp3"]
    elif p.startswith("SFX"): outs=[f"{S}/sfx/{p.split()[0][3:]}.mp3"]
    else: return
    if os.path.exists(outs[-1]): return
    for o in outs: subprocess.run(["curl","-sSf","-o",o,g["content_url"]],check=False)
    return outs[0]
with ThreadPoolExecutor(8) as ex: r=[x for x in ex.map(job,G.values()) if x]
print(len(G),"gens",len(r),"new"); c={}
for f in os.listdir(S+"/vo2"): c[f.split("_")[0]]=c.get(f.split("_")[0],0)+1
print({k:c.get(k,0) for k in P}); print(os.listdir(S+"/music"))
