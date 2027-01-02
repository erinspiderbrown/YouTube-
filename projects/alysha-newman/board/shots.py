"""Board shots: state is carried row by row; flip times are placeholders until the narration exists."""
import json
U=-9; W=[0,-.2,14.6,0,.15]; W2=[0,.1,12.9,0,.1]; L=[-2.4,1.3,8.4,-1.4,1.1]
r=lambda i,z=11.2,x=.0:[x,1.725-1.15*i,z,x*.3,1.725-1.15*i-.05]
D=[["Feb 27, 2025","8:00 PM"],["Aug 17, 2025","8:00 AM"],["Aug 23, 2025","8:30 AM"],["Nov 14, 2025","The fourth one"]]
K=["Lost her car key","Email, March 6, 2025"]; DR=["Too much to drink","Stayed at a friend\u2019s house"]; NO=["No explanation","\u201c(or at all)\u201d"]
FM=["Filming moved up","Her assistant called at 8:15"]; TV=["\u201cWe got approval\u201d","Family Feud Canada"]; NB=["Not part of the ban","Ruling, page 2"]; HO=["At the hospital","Rushed there overnight"]
up=lambda c,t=U:c+[t]
# ---- cue times from the narration: q(part, phrase, offset) = seconds after the shot's own start
WD=json.load(open("/tmp/claude-0/s/851109951036/scratchpad/an/words_vo.json")); PO=json.load(open("/tmp/claude-0/s/851109951036/scratchpad/an/parts_off.json"))
_n=lambda x:"".join(c for c in x.lower() if c.isalnum())
def W_(part,ph):
    if ph=="START": return PO[part]
    k=[_n(x) for x in ph.split()]
    for i,w in enumerate(WD):
        if w["s"]>=PO[part]-.3 and [_n(x["w"]) for x in WD[i:i+len(k)]]==k: return w["s"]
    raise KeyError(ph)
def Q(part,start): b=W_(part,start)-.08; return lambda ph,o=-.12: round(W_(part,ph)-b+o,2)
s={}
q=Q("01b","so i put"); t0=q("four of")
s["dates"]=dict(dur=8,cam=[[0,0,.1,15.4,0,.1],[8]+W2],cells={f"{i}_0":up(D[i],t0+i*.42) for i in range(4)})
d0={"0_0":up(D[0])}
q=Q("05a","START")
s["r1"]=dict(dur=8,cam=[[0]+W2,[1.9]+r(0),[8]+r(0,10.6)],cells={"0_0":up(D[0],max(.5,q("february")))})
s["r1pod"]=dict(dur=7,cam=[[0]+r(0,11.0,.5),[7]+r(0,10.5,.4)],cells={**d0,"0_2":up(DR,.35)})
q=Q("06c","START")
s["r1key"]=dict(dur=10,cam=[[0]+r(0,11.0,.5),[10]+r(0,10.4)],cells={**d0,"0_2":up(DR),"0_1":up(K,.45)})
a={**d0,"0_1":up(K),"0_2":up(DR)}
q=Q("07a","START")
s["r2"]=dict(dur=9,cam=[[0]+W2,[1.8]+r(1),[9]+r(1,10.5)],cells={**a,"1_0":up(D[1],q("august"))})
s["r2b"]=dict(dur=9,cam=[[0]+r(.5,11.9),[9]+r(.5,11.4)],cells={**a,"1_0":up(D[1]),"1_1":up(NO,.5)})
b={**a,"1_0":up(D[1]),"1_1":up(NO)}
q=Q("07b","but if that story"); m=q("go here")
s["move"]=dict(dur=9,cam=[[0]+r(.5,11.4),[9]+r(.5,11.0)],cells={**b,"0_2":[up(DR),[None,None,round(m-.35,2)]],"1_2":up(DR,m+.2)})
c={**b,"1_2":up(DR)}; del c["0_2"]
q=Q("08a","START")
s["r3"]=dict(dur=9,cam=[[0]+W2,[1.8]+r(2),[9]+r(2,10.6)],cells={**c,"2_0":up(D[2],q("august"))})
q=Q("09b","but her lawyer")
s["r3b"]=dict(dur=8,cam=[[0]+r(2,11.1),[8]+r(2,10.5)],cells={**c,"2_0":up(D[2]),"2_2":up(TV),"2_1":up(FM,q("moved up"))})
e={**c,"2_0":up(D[2]),"2_1":up(FM),"2_2":up(TV)}
q=Q("10a","START")
s["r4"]=dict(dur=6,cam=[[0]+W2,[1.6]+r(3),[6]+r(3,10.6)],cells={**e,"3_0":up(D[3],q("november"))})
q=Q("11a","and that's the only")
s["r4b"]=dict(dur=7,cam=[[0]+r(3,11.1),[7]+r(3,10.6)],cells={**e,"3_0":up(D[3]),"3_2":up(HO,q("where i got"))})
q=Q("11c","START")
s["r4c"]=dict(dur=9,cam=[[0]+r(2.5,11.4),[9]+r(2.6,11.0)],cells={**e,"3_0":up(D[3]),"3_1":up(NB,.4),"3_2":[up(HO),[None,None,q("the hospital")]]})
g={**e,"3_0":up(D[3]),"3_1":up(NB),"3_2":up(HO)}
s["all"]=dict(dur=9,cam=[[0]+W2,[9]+W],cells=g)
q=Q("18a","and your answer")
s["end"]=dict(dur=20,cam=[[0]+W,[20]+r(.35,10.4,.3)],cells={**{k:v for k,v in g.items() if k!="1_2"},"0_2":up(DR)},focus=["0_0","0_1","0_2"],focusT=q("she gave one"))
TRIM=dict(r1=6.2,r1pod=5.6,r1key=8.4,r2=7.5,r2b=6.5,move=3.5,r3b=3.5,r4=4.3,r4b=5,r4c=6,end=11)  # seconds used in the edit
for k,v in TRIM.items(): s[k]["dur"]=v
json.dump(s,open("/tmp/claude-0/s/851109951036/scratchpad/an/shots.json","w"))
