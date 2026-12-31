import sys,json,os,glob
sys.path.insert(0,"/home/user/YouTube-/tools")
import vo_complete_gate as G
P=json.load(open("/home/user/YouTube-/projects/lolo-jones/parts.json"))
P.update({"m2d":P["2d"]+" "+P["2e"],"m3a":P["3a"]+" "+P["3b"],"m5e":P["5d"]+" "+P["5e"]})
D="/tmp/claude-0/s/851109951036/scratchpad/lolo/wavt"; out={}
for f in [D+"/"+a+".wav" for a in sys.argv[1:]]:
    k=os.path.basename(f)[:-4]; lab=k.split("_")[1]
    _,w=G.transcribe(f); s=G.norm(P[lab]); h=G.norm(" ".join(x.word for x in w))
    bad=G.missing(s,h); tl=G.tail_ok(s,h); tag=any(t in h for t in ("accent","proper","casual","laid"))
    ratio=len(h)/max(1,len(s))
    def ng(t,n=4):
        t=t.split() if isinstance(t,str) else list(t); c={}
        for i in range(len(t)-n+1): g=tuple(t[i:i+n]); c[g]=c.get(g,0)+1
        return c
    sc=ng(s); hc=ng(h); rep=[" ".join(g) for g,c in hc.items() if c>sc.get(g,0) and c>1]
    out[k]={"bad":[m for _,m in bad],"tail":tl,"rep":rep,"tag":tag,"ratio":round(ratio,2),"words":[(x.word,round(x.start,2),round(x.end,2)) for x in w]}
    print(k,"OK" if (not bad and tl and not tag and ratio<1.15 and not rep) else "XX",round(ratio,2),"tag" if tag else "",bad,"" if tl else "TAIL","REP:"+"|".join(rep) if rep else "",flush=True)
json.dump(out,open("/tmp/claude-0/s/851109951036/scratchpad/lolo/takes_tx.json","w"))
