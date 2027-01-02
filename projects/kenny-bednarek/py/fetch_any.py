"""fetch_any.py NAME=ID[:dest] ... : find the newest result URL for a generation id in the session log and save it."""
import sys,re,os,subprocess,glob
S="/tmp/claude-0/s/851109951036/scratchpad/kb/"
J="/root/.claude/projects/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3.jsonl"
f=open(J,'rb'); f.seek(0,2); n=f.tell(); f.seek(max(0,n-6_000_000)); t=f.read().decode('utf8','ignore').replace('\\"','"')
ps=[]
for a in sys.argv[1:]:
    dest,i=a.split('=')
    u=re.findall(r'https://[^"\s\\]*'+i+r'[^"\s\\]*',t)
    u=[x for x in u if 'content.mp3' in x or x.endswith('.png')]
    if not u: print('missing',dest,i); continue
    ps.append((dest,subprocess.Popen(['curl','-sfL','-o',S+dest,u[-1]])))
for d,p in ps: print(d,p.wait(),os.path.getsize(S+d) if os.path.exists(S+d) else 0)
