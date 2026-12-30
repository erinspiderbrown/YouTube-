import json,sys
for n in sys.argv[1:]:
    W=json.load(open(f'tr/{n}.json')); o='';l='.';
    for s,e,w in W:
        if l.endswith(('.','?','!')): o+=f'\n[{s}] '
        o+=w+' '; l=w
    print('##',n,o)
