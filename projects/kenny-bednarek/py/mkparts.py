import re,json
s=open("script.md").read(); out={}
for n,b in re.findall(r"## Part (\d+)\n(.*?)(?=\n## |\Z)",s,re.S):
    ps=[p.strip() for p in b.strip().split("\n\n")]; cur="";i=0
    def put():
        global cur,i
        if cur: out[f"{int(n):02d}{'abcdefgh'[i]}"]=cur; i+=1; cur=""
    for p in ps:
        if p.startswith('[CLIP'): put(); continue
        if cur and len(cur)+len(p)>330: put()
        cur=(cur+" "+p).strip()
    put()
for a,b in [("Junelle","Janelle")]: out={k:v.replace(a,b) for k,v in out.items()}
json.dump(out,open("parts.json","w"),indent=1); json.dump(out,open("/tmp/claude-0/s/851109951036/scratchpad/kb/parts.json","w"))
T="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
print(len(out),sum(map(len,out.values())))
print(json.dumps([{"label":k,"prompt":T+v} for k,v in out.items()],ensure_ascii=False))
