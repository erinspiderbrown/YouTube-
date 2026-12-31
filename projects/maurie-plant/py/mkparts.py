import re,json
s=open("script.md").read(); out={}
for n,b in re.findall(r"## Part (\d+)\n(.*?)(?=\n## |\Z)",s,re.S):
    ps=[p.strip() for p in b.strip().split("\n\n")]; cur="";i=0
    def put():
        global cur,i
        if cur: out[f"{int(n):02d}{'abcdefgh'[i]}"]=cur; i+=1; cur=""
    for p in ps:
        if cur and len(cur)+len(p)>330: put()
        cur=(cur+" "+p).strip()
    put()
for a,b in [("Maurie","Morry"),("Letsile Tebogo","Let-see-lay Tuhbowho"),("Jane Flemming","Jane Fleming"),("Lamine Diack","Lameen Dee-ack")]:
    out={k:v.replace(a,b) for k,v in out.items()}
json.dump(out,open("parts.json","w"),indent=1)
for k,v in out.items(): print(k,len(v),v,"\n")
f=out; whole=f["07a"]+" "+f["07b"]+" "+f["07c"]
i=whole.index("He had on da same"); j=whole.index("Cathy Freeman.")
f["07a"]=whole[:i].strip(); f["07b"]=whole[i:j].strip(); f["07c"]=whole[j:].strip()
f["08b"]+=" "+f.pop("08c")
json.dump(f,open("parts.json","w"),indent=1); print(len(f),sum(map(len,f.values())),f["07a"],"|",f["07b"],"|",f["07c"])
