import json,glob,re,collections as C,statistics as S,datetime as D,math,random,sys
from os.path import basename
def sec(t):
    m=re.match(r"(?:(\d+):)?(\d+(?:\.\d+)?)",t); return (int(m[1] or 0)*60+float(m[2])) if m else None
def load(ev):
    seen=set();R=[]
    for f in sorted(glob.glob(f"wa/{ev}_20*.json")):
        for r in json.load(open(f)):
            t=sec(r["result"]);k=(r["athlete"]["id"],r["ISODate"],r["result"])
            if not t or k in seen or len(r["ISODate"] or "")<10: continue
            seen.add(k);v=r["venue"]; d=D.date.fromisoformat(r["ISODate"][:10])
            R.append(dict(a=r["athlete"]["id"],n=r["athlete"]["name"],nat=r["athlete"]["nationalityCode"],t=t,v=v,d=d,ind="(i)" in v,bu="Boston Univ" in v,s=d.year+(d.month>=11)))
    return R
def f(t): return f"{int(t//60)}:{t%60:05.2f}" if t else "-"
def pairs(R,test,other):
    G=C.defaultdict(lambda:([],[]))
    for r in R:
        if test(r): G[r["a"],r["s"]][0].append(r)
        elif other(r): G[r["a"],r["s"]][1].append(r)
    return {k:v for k,v in G.items() if v[0] and v[1]}
def summ(P,how):
    g=min if how=="best" else S.mean
    x=[g([r["t"] for r in b])-g([r["t"] for r in a]) for a,b in P.values()]
    if len(x)<5: return f"n={len(x)} too few"
    rnd=random.Random(1); m=sorted(S.mean(rnd.choices(x,k=len(x))) for _ in range(1000))
    return f"n={len(x):4d} mean gap {S.mean(x):+6.2f}s (95% {m[25]:+.2f} to {m[974]:+.2f}) median {S.median(x):+6.2f}  faster there {100*sum(i>0 for i in x)/len(x):.0f}%"
if __name__=="__main__":
    for ev in ["m_mile","m_3000","m_5000","w_mile","w_3000","w_5000"]:
        R=load(ev)
        if not R: continue
        bu=[r for r in R if r["bu"]]; print(f"\n##### {ev}: {len(R)} marks, {len({r['a'] for r in R})} athletes, BU {len(bu)} marks")
        O={"every other track":lambda r:True,"other indoor":lambda r:r["ind"],"outdoor":lambda r:not r["ind"]}
        for n,o in O.items():
            P=pairs(R,lambda r:r["bu"],o); print(f" BU vs {n:18s} BEST {summ(P,'best')}\n {'':25s} AVG  {summ(P,'avg')}")
        V=C.Counter(r["v"] for r in R if r["ind"])
        print(" same test, other indoor tracks (best there vs best everywhere else):")
        for v,_ in V.most_common(14):
            P=pairs(R,lambda r:r["v"]==v,lambda r:True); print(f"   {v[:62]:62s} {summ(P,'best')}")
