"""Download voice C takes listed in ElevenLabs run-status JSON files -> scratchpad/kerley/vo_raw/<part>_t<n>.mp3"""
import json,sys,re,subprocess,os
sess=json.load(open('/home/user/YouTube-/projects/fred-kerley/vo_sessions.json'))
out='/tmp/claude-0/s/851109951036/scratchpad/kerley/vo_raw'; os.makedirs(out,exist_ok=True)
for f in sys.argv[1:]:
    d=json.load(open(f)); print('all_completed',d.get('all_completed'),'fail',d.get('has_failures'))
    for g in d.get('generation_links',[]):
        u=g['download_url']; m=re.search(r'content_generation/([^/]+)/',u); k=sess.get(m.group(1)) if m else None
        if not k: print('nokey',u[:100]); continue
        p=f'{out}/{k}.mp3'
        if os.path.exists(p) and os.path.getsize(p)>1000: continue
        subprocess.run(['curl','-s','-o',p,u]); print(k,os.path.getsize(p))
