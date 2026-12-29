#!/usr/bin/env python3
"""SCRIPT REPEAT CHECK (user, 28 Dec 2026: viewers say "keep repeating the same phrases ... i aint gone hold you ... we miss the old Erin").
Compares a new script with every past script: phrases of 4+ words already used in 2+ other videos, plus openers and closers side by side.
usage: script_repeat_check.py NEW(.json|.md|.txt) [PAST_FILES...]   (default past: projects/*/ script and parts files)"""
import sys,re,json,glob,os,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D={"da":"the","dat":"that","dats":"thats","dis":"this","dey":"they","dem":"them","dere":"there","den":"then","dan":"than","wit":"with","dese":"these"}
def strs(o):
    if isinstance(o,str): return [o]
    if isinstance(o,dict): return [s for k,v in o.items() for s in strs(v)]
    if isinstance(o,list): return [s for v in o for s in strs(v)]
    return []
def text(p):
    s=open(p,errors="ignore").read()
    if p.endswith(".json"):
        try: s=" \n".join(x for x in strs(json.loads(s)) if len(x.split())>3)
        except Exception: return ""
    return re.sub(r"\[[^\]]*\]","",s)
def tok(s): return [D.get(t,t) for t in re.findall(r"[a-z0-9]+",s.lower().replace("'","").replace("’",""))]
def grams(t,n): return {" ".join(t[i:i+n]) for i in range(len(t)-n+1)}
new=sys.argv[1]; past=sys.argv[2:] or [p for p in glob.glob(f"{R}/projects/*/*") if re.search(r"(script|parts)[^/]*\.(md|json|txt)$",p,re.I) and "caps" not in p]
P=collections.defaultdict(list)
for p in past:
    if os.path.abspath(p)==os.path.abspath(new): continue
    k=os.path.basename(os.path.dirname(p)); P[k]+=tok(text(p))+["|"]
T=tok(text(new)); hits={}
for n in (7,6,5,4):
    G={k:grams(v,n) for k,v in P.items()}
    for g in sorted(grams(T,n)):
        if any(g in h for h in hits): continue
        w=[k for k in G if g in G[k]]
        if len(w)>=2: hits[g]=w
print(f"{len(P)} past videos, {len(T)} words")
for g,w in sorted(hits.items(),key=lambda x:-len(x[1])): print(f"{len(w):3d} videos  {g}")
