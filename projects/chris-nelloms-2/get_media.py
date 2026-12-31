"""Download music + SFX generations by session id. Usage: get_media.py STATUS.json..."""
import json,sys,re,subprocess,os
S="/tmp/claude-0/s/851109951036/scratchpad/nl2"
mu=json.load(open("/home/user/YouTube-/projects/chris-nelloms-2/music_nodes.json")); sx=json.load(open("/home/user/YouTube-/projects/chris-nelloms-2/sfx_nodes.json"))
m={}
for k,v in mu.items():
    if k!="flow": m[v[1]]=f"{S}/music/{k}.mp3"
for k,v in sx.items():
    for i,s in enumerate(v): m[s]=f"{S}/sfx/{k}{'' if i==0 else '_'+'bcd'[i-1]}.mp3"
for f in sys.argv[1:]:
    t=open(f).read(); 
    try: d=json.loads(t)
    except Exception: continue
    d=json.loads(d[0]["text"]) if isinstance(d,list) else d
    for g in d["generations"]:
        sid=re.search(r"content_generation/([^/]+)/",g["content_url"]).group(1)
        if sid in m and g["status"]=="completed" and not os.path.exists(m[sid]):
            subprocess.run(["curl","-sS","-o",m[sid],g["content_url"]],check=True); print("ok",m[sid])
