import re,json,subprocess
B="/root/.claude/projects/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3.jsonl"
t=subprocess.run(["tail","-c","30000000",B],capture_output=True,text=True,errors="ignore").stdout.replace('\\"','"')
P=list(json.load(open("parts.json"))); nodes=[]; G={}
for m in re.finditer(r'"credit_costs":\{"(\w+)":\d+\},"node_id":"(\w+)"',t[t.index('Track meet VO'):]):
    g,n=m[1],m[2]
    if n not in nodes: nodes.append(n)
    G[g]=nodes.index(n)
print(len(nodes),len(P)); out={g:P[i] for g,i in G.items() if i<len(P)}
json.dump(out,open("gens.json","w"),indent=1); L=list(out)
for i in range(0,len(L),4): print(json.dumps(L[i:i+4]))
