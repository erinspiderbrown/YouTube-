"""Download round-2 takes from saved run-status JSONs; trim any spoken style tag off the front using ElevenLabs' own word times."""
import json,glob,subprocess,re,sys
S="/tmp/claude-0/s/851109951036/scratchpad/mun"
P=json.load(open("parts.json")); nm=lambda s:re.sub(r"\W+","",s.lower())[:60]
key={nm(v):k for k,v in P.items()}; n={}
for f in sys.argv[1:]:
    d=json.load(open(f)); W={m["generation_id"]:m for m in d["media"]}
    for g in d["generations"]:
        if g["status"]!="completed": print("NOT DONE",g["id"],g["status"]); continue
        m=W[g["id"]]; txt=m["prompt"].split("] ",1)[1]; lab=key.get(nm(txt))
        if not lab: print("??",txt[:50]); continue
        w=m["words"]; i=[k for k,x in enumerate(w) if x["text"].endswith("]")][0]; st=w[i+1]["start"]
        import os
        if os.path.exists(f"{S}/vo2/{lab}_{g['id']}.mp3"): n[lab]=n.get(lab,0)+1; continue
        raw=f"{S}/vo2_full/{lab}_{g['id']}.mp3"; subprocess.run(["curl","-sS","-f","-o",raw,g["content_url"]],check=True)
        cut=max(0,st-0.06) if st>0.9 else 0
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{cut:.3f}","-i",raw,"-q:a","0",f"{S}/vo2/{lab}_{g['id']}.mp3"],check=True)
        n[lab]=n.get(lab,0)+1
        if cut: print(lab,g["id"],"tag spoken, trimmed",round(cut,2))
print(n,len(n))
