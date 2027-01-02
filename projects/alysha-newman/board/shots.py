"""Board shots: state is carried row by row; flip times are placeholders until the narration exists."""
import json
U=-9; W=[0,-.2,14.6,0,.15]; W2=[0,.1,12.9,0,.1]; L=[-2.4,1.3,8.4,-1.4,1.1]
r=lambda i,z=11.2,x=.0:[x,1.725-1.15*i,z,x*.3,1.725-1.15*i-.05]
D=[["Feb 27, 2025","8:00 PM"],["Aug 17, 2025","8:00 AM"],["Aug 23, 2025","8:30 AM"],["Nov 14, 2025","The fourth one"]]
K=["Lost her car key","Email, March 6, 2025"]; DR=["Too much to drink","Stayed at a friend\u2019s house"]; NO=["No explanation","\u201c(or at all)\u201d"]
FM=["Filming moved up","Her assistant called at 8:15"]; TV=["\u201cWe got approval\u201d","Family Feud Canada"]; NB=["Not part of the ban","Ruling, page 2"]; HO=["At the hospital","Two hours away"]
up=lambda c,t=U:c+[t]
s={}
s["empty"]=dict(dur=7,cam=[[0,-4,.9,17,0,.1],[7,0,.1,14.2,0,.1]],cells={})
s["dates"]=dict(dur=8,cam=[[0]+W,[8]+W2],cells={f"{i}_0":up(D[i],.6+i*.55) for i in range(4)})
d0={"0_0":up(D[0])}
s["r1"]=dict(dur=8,cam=[[0]+W2,[2.2]+r(0),[8]+r(0,10.6)],cells={"0_0":up(D[0],2.0)})
s["r1pod"]=dict(dur=6,cam=[[0]+r(0,11.0,.5),[6]+r(0,10.5,.4)],cells={**d0,"0_2":up(DR,.5)})
s["r1key"]=dict(dur=8,cam=[[0]+r(0,11.0,.5),[8]+r(0,10.6)],cells={**d0,"0_2":up(DR),"0_1":up(K,.8)})
a={**d0,"0_1":up(K),"0_2":up(DR)}
s["r2"]=dict(dur=10,cam=[[0]+W2,[2.0]+r(1),[10]+r(1,10.5)],cells={**a,"1_0":up(D[1],.8),"1_1":up(NO,6.5)})
b={**a,"1_0":up(D[1]),"1_1":up(NO)}
s["move"]=dict(dur=9,cam=[[0]+r(.5,11.2),[9]+r(.5,10.6,.2)],cells={**b,"0_2":[up(DR),[None,None,3.2]],"1_2":up(DR,3.9)})
c={**b,"1_2":up(DR)}; del c["0_2"]
s["r3"]=dict(dur=8,cam=[[0]+W2,[1.8]+r(2),[8]+r(2,10.6)],cells={**c,"2_0":up(D[2],.8)})
s["r3b"]=dict(dur=8,cam=[[0]+r(2,11.1),[8]+r(2,10.5)],cells={**c,"2_0":up(D[2]),"2_2":up(TV,.6),"2_1":up(FM,3.0)})
e={**c,"2_0":up(D[2]),"2_1":up(FM),"2_2":up(TV)}
s["r4"]=dict(dur=6,cam=[[0]+W2,[1.6]+r(3),[6]+r(3,10.6)],cells={**e,"3_0":up(D[3],.8)})
s["r4b"]=dict(dur=8,cam=[[0]+r(3,11.1),[8]+r(3,10.6)],cells={**e,"3_0":up(D[3]),"3_2":up(HO,.6),"3_1":up(NB,4.0)})
g={**e,"3_0":up(D[3]),"3_1":up(NB),"3_2":up(HO)}
s["all"]=dict(dur=8,cam=[[0]+W2,[8]+W],cells=g)
s["end"]=dict(dur=9,cam=[[0]+W,[9]+r(0,10.6)],cells={**{k:v for k,v in g.items() if k!="1_2"},"0_2":up(DR)},focus=["0_0","0_1","0_2"],focusT=2.0)
json.dump(s,open("/tmp/claude-0/s/851109951036/scratchpad/an/shots.json","w"))
