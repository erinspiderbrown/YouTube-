"""Halves of long parts that kept failing the gate in one spot: <part>x / <part>y, saved to scratch half/."""
import json,os,re,subprocess,glob
B="/root/.claude/projects/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3"; S="/tmp/claude-0/s/851109951036/scratchpad/neal/half"
H={"3ax":"He from Greenville, Texas","3ay":"He jumped fifty feet","4cx":"Bob Hayes. So dey","8bz":"Dat's twenty-nine years","4cy":"He ain't change nothin'"}; G={}
def scan(o):
    if isinstance(o,dict):
        for g in o.get("generations") or []:
            if isinstance(g,dict) and g.get("content_url") and g.get("status")=="completed": G[g["id"]]=g
        for v in o.values(): scan(v)
    elif isinstance(o,list): [scan(v) for v in o]
    elif isinstance(o,str) and '"generations"' in o:
        try: scan(json.loads(o))
        except Exception: pass
for f in sorted(glob.glob(B+"/tool-results/*.txt"),key=os.path.getmtime)[-12:]: scan(open(f,errors="ignore").read())
for ln in open(B+".jsonl",errors="ignore").readlines()[-60:]:
    try: scan(json.loads(ln))
    except Exception: pass
for i,g in G.items():
    if "T03:5" < "": pass
    b=g["prompt"].split("] ",1)[-1]
    for k,v in H.items():
        o=f"{S}/{k}_{i}.mp3"
        if b.startswith(v) and g.get("created_at_unix_ms",0)>1798343800000 and not os.path.exists(o): subprocess.run(["curl","-sSf","-o",o,g["content_url"]],check=True); print(o[-28:],g["duration_secs"])
