import json,sys
s,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
print(s,' '.join(f"{w['w']}[{w['s']:.2f}-{w['e']:.2f}]" if i%5==0 or w['w'][-1] in '.?!' else w['w'] for i,w in enumerate(w for g in json.load(open(f'src/{s}_words.json')) for w in g['words'] if a<=w['s']<=b)))
