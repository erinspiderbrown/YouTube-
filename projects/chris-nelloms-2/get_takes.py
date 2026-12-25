"""Download completed ElevenLabs takes from saved run-status JSON files; map each to its part by prompt prefix.
Usage: python3 get_takes.py STATUS.json ...  -> scratchpad/nl2/vo_raw/<lab>_<genid>.mp3"""
import json,sys,subprocess,os
T="[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] "
P=json.load(open("/home/user/YouTube-/projects/chris-nelloms-2/parts.json"))
O="/tmp/claude-0/s/851109951036/scratchpad/nl2/vo_raw"
for f in sys.argv[1:]:
    d=json.load(open(f)); d=json.loads(d[0]["text"]) if isinstance(d,list) else d
    for g in d["generations"]:
        if g["status"]!="completed": continue
        pr=g["prompt"].replace(T,"")[:60]
        lab=[k for k,v in P.items() if v[:60].startswith(pr[:min(60,len(pr))]) or pr.startswith(v[:len(pr)])]
        if len(lab)!=1: print("??",g["id"],pr,lab); continue
        out=f"{O}/{lab[0]}_{g['id']}.mp3"
        if os.path.exists(out): continue
        subprocess.run(["curl","-sS","-o",out,g["content_url"]],check=True); print("ok",lab[0],g["id"],g.get("duration_secs"))
