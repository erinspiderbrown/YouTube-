"""Captions + chapters on the final timeline (VO words shifted by the soundbite gaps, clip words from the on-screen subtitles, +mid-roll)."""
import json,sys,subprocess,re
import kb_build as M
MR_T,MR=float(sys.argv[1]),23.2
M.TL()   # fills SOUNDBITES so FT() knows the gaps
adj=lambda t:t+(MR if t>=MR_T-.05 else 0)
W=[dict(w=w["w"],s=adj(M.FT(w["s"])),e=adj(M.FT(w["s"]))+w["e"]-w["s"]) for w in M.WORDS]
json.dump([{"words":W}],open("/tmp/claude-0/s/851109951036/scratchpad/kb/w.json","w"))
subprocess.run(["python3","/home/user/YouTube-/tools/make_captions.py","script_caps.md","/tmp/claude-0/s/851109951036/scratchpad/kb/w.json","/tmp/claude-0/s/851109951036/scratchpad/kb/vo.srt"],check=True)
cues=[]
p=lambda x:sum(float(a)*b for a,b in zip(x.replace(",",".").split(":"),(3600,60,1)))
shots,_,END=M.TL(); bites=[]
for a,t1 in shots:
    if a.get("sb") and a.get("en"):
        T=a["T"]; stop=a["_sbend"]; bites.append((adj(T),adj(T)+t1-T))
        for i,(c,tx) in enumerate(a["en"]): cues.append((adj(T)+c-a["ss"],adj(T)+(a["en"][i+1][0] if i+1<len(a["en"]) else stop)-a["ss"],tx))
        continue
    if not (a.get("sb") or a.get("subs")): continue
    T=a["T"]; ws=M.sub_words(a["src"],a["ss"],t1-T,a.get("_sbend"),a.get("subfix")); bites.append((adj(T),adj(T)+t1-T))
    cur=[]
    for w in ws:
        cur.append(w)
        if w[0].strip()[-1:] in ".?!" or len(" ".join(x[0].strip() for x in cur))>34:
            cues.append((adj(T)+cur[0][1],adj(T)+cur[-1][2]+.2," ".join(x[0].strip() for x in cur))); cur=[]
    if cur: cues.append((adj(T)+cur[0][1],adj(T)+cur[-1][2]+.2," ".join(x[0].strip() for x in cur)))
for c in open("/tmp/claude-0/s/851109951036/scratchpad/kb/vo.srt").read().split("\n\n"):
    l=c.strip().split("\n")
    if len(l)<3: continue
    a,b=[p(x) for x in l[1].split(" --> ")]
    for x,y in bites:
        if a<x<b:
            if b>y: a=y+.05
            else: b=x-.05
        elif x-.1<=a<y: d=y+.05-a; a+=d; b=max(b,a+.6)
    cues.append((a,b," ".join(l[2:])))
cues=[(a,b,re.sub(r'\s+',' ',t).strip()) for a,b,t in cues if t.strip()]; cues.sort(); out=[]
cues=[(x,MR_T if x<MR_T-.3 and y>MR_T else y,t) if x<MR_T-.3 else (max(x,MR_T+MR) if x<MR_T+MR else x,y,t) for x,y,t in cues]
def ts(x): m=int(round(x*1000)); return f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}"
for i,(a,b,t) in enumerate(cues):
    if i+1<len(cues): b=min(b,cues[i+1][0]-.02)
    out.append(f"{i+1}\n{ts(a)} --> {ts(max(b,a+.3))}\n{t}\n")
open("captions_kb.srt","w").write("\n".join(out)); print(len(cues))
