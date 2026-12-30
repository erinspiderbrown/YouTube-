"""No 4-word run heard more often than the script has it, per part (words_vo.json); drops whisper's zero-length ghosts."""
import json,sys; sys.path.insert(0,"/home/user/YouTube-/tools"); from vo_complete_gate import norm
P=json.load(open("parts.json")); po=json.load(open("parts_off.json")); L=sorted(po,key=po.get); W=json.load(open("words_vo.json"))
g={"thanks","for","watching!","degrees."}; W=[w for w in W if not(w["w"].lower() in g and w["e"]-w["s"]<.06) and w["w"]!="degrees."]; json.dump(W,open("words_vo.json","w")); bad=0
def ng(t):
    c={}
    for i in range(len(t)-3): k=tuple(t[i:i+4]); c[k]=c.get(k,0)+1
    return c
for i,l in enumerate(L):
    a=po[l]-.3; b=po[L[i+1]]-.3 if i+1<len(L) else 1e9; h=ng(norm(" ".join(w["w"] for w in W if a<=w["s"]<b))); s=ng(norm(P[l]))
    r=[" ".join(k) for k,c in h.items() if c>max(1,s.get(k,0))]
    if r: bad+=1; print(l,"REPEAT",r)
print("repeats:",bad)
