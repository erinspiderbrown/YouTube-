"""Combine check_takes (completeness/repeat) and accent gate logs into picks per part."""
import json,re,glob,os
H="/tmp/claude-0/s/166448735427/scratchpad/nasra"
P=json.load(open("/tmp/claude-0/s/166448735427/scratchpad/nasra/parts.json")); T={}
for _f in sorted(glob.glob(f"{H}/takes_v2*.json")): T.update(json.load(open(_f)))
acc={}
for f in glob.glob(f"{H}/accent_v2*.log"):
    for ln in open(f):
        m=re.match(r"(PASS|FAIL)\s+(\S+)\.mp3",ln)
        if m: acc[m.group(2)]=m.group(1)
out={}
for p in P:
    ks=sorted(k for k in T if k.split("_",1)[0]==p and os.path.exists(f"{H}/vo2/{k}.mp3"))
    best=None
    for k in ks:
        a=acc.get(k,"?"); t=T[k]
        st=("OK" if t["ok"] else "REP" if t["rep"] and not t["bad"] else "TAIL" if not t["tail"] and not t["bad"] and not t["rep"] else "BAD")
        rank={"OK":0,"TAIL":1,"REP":2,"BAD":9}[st]+(0 if a=="PASS" else 5 if a=="?" else 20)
        if best is None or rank<best[0]: best=(rank,k,st,a)
    out[p]=best
    print(p, best)
json.dump({p:(b[1] if b else None) for p,b in out.items()},open("vo_picks_auto.json","w"),indent=1)
