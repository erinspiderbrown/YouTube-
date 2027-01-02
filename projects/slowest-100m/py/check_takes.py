import sys,json,os
sys.path.insert(0,"/home/user/YouTube-/tools")
import vo_complete_gate as G
P=json.load(open("/tmp/claude-0/s/166448735427/scratchpad/nasra/parts.json"))
D="/tmp/claude-0/s/166448735427/scratchpad/nasra/vo2"; TX=os.environ.get("TX","/tmp/claude-0/s/166448735427/scratchpad/nasra/takes_v2.json"); out=json.load(open(TX)) if os.path.exists(TX) else {}
for f in sys.argv[1:]:
    k=os.path.basename(f)[:-4]; lab=k.split("_",1)[0]
    if k in out: continue
    _,w=G.transcribe(f); s=G.norm(P[lab]); h=G.norm(" ".join(x.word for x in w))
    bad=G.missing(s,h); tl=G.tail_ok(s,h); tag=any(t in h for t in ("accent","proper","casual","laid"))
    ratio=len(h)/max(1,len(s))
    def ng(t,n=4):
        t=t.split() if isinstance(t,str) else list(t); c={}
        for i in range(len(t)-n+1): g=tuple(t[i:i+n]); c[g]=c.get(g,0)+1
        return c
    sc=ng(s); hc=ng(h); rep=[" ".join(g) for g,c in hc.items() if c>sc.get(g,0) and c>1]
    ok=(not bad and tl and not tag and ratio<1.15 and not rep)
    out[k]={"ok":ok,"bad":[m for _,m in bad],"tail":tl,"rep":rep,"tag":tag,"ratio":round(ratio,2),"words":[(x.word,round(x.start,2),round(x.end,2)) for x in w]}
    print(k,"OK" if ok else "XX",round(ratio,2),"tag" if tag else "",bad,"" if tl else "TAIL","REP:"+"|".join(rep) if rep else "",flush=True)
    json.dump(out,open(TX,"w"))
