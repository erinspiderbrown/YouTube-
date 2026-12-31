"""For every take: the one contiguous stretch that reads the whole line once (best match to the script), with its raw times and the silence around it."""
import sys,json,re,glob,difflib; sys.path.insert(0,"/home/user/YouTube-/tools"); from vo_complete_gate import norm
P=json.load(open("parts.json")); T={}; 
for f in sorted(glob.glob("takes_v2_*.json")): T.update(json.load(open(f)))
acc={}
for f in glob.glob("accent_v2_*.log"):
    for l in open(f):
        m=re.match(r"(PASS|FAIL)\s+(\S+)\.mp3.*sim=([\d.]+)",l)
        if m: acc[m[2]]=(m[1],float(m[3]))
out={}
for k in sorted(T):
    lab=k.split("_")[0]; s=norm(P[lab]); s=s.split() if isinstance(s,str) else list(s); W=T[k]["words"]; toks=[(t,i) for i,w in enumerate(W) for t in (lambda n:n.split() if isinstance(n,str) else n)(norm(w[0]))]
    t=[x[0] for x in toks]; n=len(s); best=(0,0,len(t))
    for a in range(0,max(1,len(t)-n//2)):
        for b in range(max(a+int(n*.8),1),min(len(t),a+int(n*1.25))+1):
            r=difflib.SequenceMatcher(None,s,t[a:b],autojunk=False).ratio()
            if r>best[0]: best=(r,a,b)
    r,a,b=best; i0,i1=toks[a][1],toks[b-1][1]; pre=W[i0][1]-W[i0-1][2] if i0 else None; post=W[i1+1][1]-W[i1][2] if i1+1<len(W) else None
    whole=(i0==0 and i1==len(W)-1); miss=[x for x in difflib.ndiff(s,t[a:b]) if x[0] in "-+"]
    out[k]=dict(r=round(r,3),a=W[i0][1],b=W[i1][2],whole=whole,acc=acc.get(k)); 
    print(k[:8],acc.get(k,("?",0)),round(r,2),"WHOLE" if whole else f"keep {W[i0][1]}-{W[i1][2]} of {W[-1][2]} gap {pre} {post}"," ".join(miss)[:150])
json.dump(out,open("windows.json","w"))
