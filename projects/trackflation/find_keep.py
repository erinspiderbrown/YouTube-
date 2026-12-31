"""Find KEEP ranges for takes where eleven_v4 repeated a sentence: one complete read (first 3 words .. last 3 words)."""
import sys,json
sys.path.insert(0,"/home/user/YouTube-/tools"); import vo_complete_gate as G
P=json.load(open("/home/user/YouTube-/projects/trackflation/parts.json"))
T=json.load(open("/tmp/claude-0/s/851109951036/scratchpad/trackflation/takes_tx.json"))
out={}
for k in sys.argv[1:]:
    lab=k.rsplit("_",1)[0]; s=G.norm(P[lab]); w0=T[k]["words"]
    hw=[];w=[]
    for x in w0:
        for t in G.norm(x[0]): hw.append(t); w.append(x)
    def find(g):
        r=[]
        for i in range(len(hw)-len(g)+1):
            if all(hw[i+j]==g[j] for j in range(len(g))): r.append(i)
        return r
    n=3
    ends=find(s[-n:]); 
    if not ends: n=2; ends=find(s[-n:])
    if not ends: print(k,"NO END",hw[-6:]); continue
    ei=ends[0]+n-1
    sts=[i for i in find(s[:3]) if i<ei] or [0]
    si=sts[-1]
    a=0 if si==0 else (w[si-1][2]+w[si][1])/2
    b=(w[ei][2]+w[ei+1][1])/2 if ei+1<len(w) and w[ei+1]!=w[ei] else 99
    miss=G.missing(s,hw[si:ei+1])
    out[lab]=[[round(a,2),round(b,2)]]
    print(k,out[lab],"missing:",[m for _,m in miss], "| tail after:", " ".join(hw[ei+1:ei+6]))
print(json.dumps(out))
