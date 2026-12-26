"""Download completed takes from saved run-status JSON files; map gen id -> part via gen_map.json."""
import json,sys,subprocess,os
M=json.load(open("/home/user/YouTube-/projects/suzy-favor-hamilton/gen_map.json"))
O="/tmp/claude-0/s/851109951036/scratchpad/suzy/vo_raw"
for f in sys.argv[1:]:
    d=json.load(open(f)); d=json.loads(d[0]["text"]) if isinstance(d,list) else d
    for g in d["generations"]:
        if g["status"]!="completed" or g["id"] not in M: continue
        out=f"{O}/{M[g['id']]}_{g['id']}.mp3"
        if os.path.exists(out): continue
        subprocess.run(["curl","-sS","-o",out,g["content_url"]],check=True); print("ok",M[g['id']],g["id"],g.get("duration_secs"))
