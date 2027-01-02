"""Pull finished voice takes from this session's creative_get_generations results; label from gens.json {generation_id: part}."""
import json,re,glob,os,subprocess
B="/root/.claude/projects/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3"; S="/tmp/claude-0/s/851109951036/scratchpad/kb"
M=json.load(open("/home/user/YouTube-/projects/kenny-bednarek/gens.json")); U={}
t=subprocess.run(["tail","-c","30000000",B+".jsonl"],capture_output=True,text=True,errors="ignore").stdout.replace('\\"','"').replace("\\u0026","&")
for m in re.finditer(r'"generation_id":"(\w+)"[^{}]*?"full_res_url":"([^"]+)"',t): U[m[1]]=m[2]
for g,l in M.items():
    o=f"{S}/vo2/{l}_{g}.mp3"
    if g in U and not os.path.exists(o): subprocess.run(["curl","-sSf","-o",o,U[g]])
    if not os.path.exists(o): print("missing",l,g)
for g,l in json.load(open(S+"/sfx.json")).items():
    o=f"{S}/sfx/{l}.mp3"
    if g in U and not os.path.exists(o): subprocess.run(["curl","-sSf","-o",o,U[g]])
    if not os.path.exists(o): print("missing sfx",l,g)
for g,l in json.load(open(S+"/imgs.json")).items():
    o=f"{S}/img/{l}.png"
    if g in U and not os.path.exists(o): subprocess.run(["curl","-sSf","-o",o,U[g]])
    if not os.path.exists(o): print("missing img",l,g)
print(len(os.listdir(S+"/vo2")))
