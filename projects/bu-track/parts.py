"""BU track: narration parts for voice C, cut from script.md at sentence ends (max ~75 words a take). Ids sort in story order."""
import re,json,os
H=os.path.dirname(os.path.abspath(__file__))
def parts(limit=72):
    P={}
    for i,sec in enumerate(re.split(r"## Part \d+\n",open(H+"/script.md").read())[1:],1):
        t=" ".join(l for l in sec.split("\n") if l and not l.startswith(">")).replace("Geoff","Jeff").replace("Maier","Myer").replace("Dever","Deever")  # said the way the names sound
        S=re.split(r"(?<=[.?!]) (?=[A-Z])",t); n=max(1,round(len(t.split())/60)); tgt=len(t.split())/n; cur=[]; out=[]
        for s in S:
            cur.append(s)
            if len(" ".join(cur).split())>=tgt*.9 and len(out)<n-1: out.append(" ".join(cur)); cur=[]
        if cur: out.append(" ".join(cur))
        for j,o in enumerate(out): P[f"{i:02d}{'abcdef'[j]}"]=o
    return P
TAG="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
if __name__=="__main__":
    P=parts(); json.dump(P,open(H+"/parts.json","w"),indent=1)
    for k,v in P.items(): print(k,len(v.split()),v)
    print(len(P),"parts",sum(len(TAG+v) for v in P.values()),"chars per take")
