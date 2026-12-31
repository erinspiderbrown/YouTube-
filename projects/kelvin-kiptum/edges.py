import re,json
W=json.load(open("final_words.json"))
for l in open("chk5.txt"):
    if " SB " in l:
        a,b=[float(x) for x in re.findall(r"[\d.]+",l)[:2]]
        x=[w for w in W if a-1.8<w[1]<b+1.8]
        print(f"{a:.1f}-{b:.1f}  IN:"," ".join(f"{w[0]}@{w[1]-a:+.1f}" for w in x if w[1]<a+1.5),"  OUT:"," ".join(f"{w[0]}@{w[1]-b:+.1f}" for w in x if w[1]>b-1.8))
