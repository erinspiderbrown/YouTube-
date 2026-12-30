"""Merge the excerpt transcripts into <src>_words.json (absolute clip times)."""
import json,os
OFF={"untapped":dict(u1=1,u2=205,u3=1350,u4=1410,u5=2190,u7=2370,u8=2590,u9=1700,u10=1230),"awpod":dict(aw=2510),**{k:{k:0} for k in("gmb","sky","hearnint","erinshort","signing","bed","boltq","sons")}}
for src,ex in OFF.items():
    segs=[]
    for n,o in sorted(ex.items(),key=lambda q:q[1]):
        if os.path.exists(f"tr/{n}.json"): segs.append({"words":[{"w":w,"s":round(a+o,2),"e":round(b+o,2)} for a,b,w in json.load(open(f"tr/{n}.json"))]})
    json.dump(segs,open(f"src/{src}_words.json","w"))
