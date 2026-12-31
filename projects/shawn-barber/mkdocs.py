"""Real pages of the public ruling: slow push on the page, the quoted words in full light, the rest dimmed."""
import re,cv2,numpy as np,subprocess,html,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); K=250/72; F=24; D=9
W=[];pg=0
for ln in open("docs/b.html"):
    if "<page" in ln: pg+=1
    m=re.search(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*)</word>',ln)
    if m: W.append((pg,*map(float,m.groups()[:4]),html.unescape(m[5])))
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower().replace("‑","-"))
T=[n(w[5]) for w in W]
def find(ph):
    p=[n(x) for x in ph.split()]
    for i in range(len(T)-len(p)+1):
        if T[i:i+len(p)]==p: return i,i+len(p)
    raise SystemExit("NOT FOUND "+ph)
J={"cover":"DECISION August 11, 2016","ad":"drug-free and disease-free","asked":None}
def job(a):
    nm,ph,tail=a; i,j=find(ph); j=min(j+tail,len(W)); p=W[i][0]; ws=[w for w in W[i:j] if w[0]==p]
    im=cv2.imread(f"docs/p-{p:02d}.png"); h,w=im.shape[:2]
    m=np.zeros((h,w),np.float32); L={}
    for x in ws: L.setdefault(round(x[2]),[]).append(x)
    for k,v in L.items(): cv2.rectangle(m,(int(min(x[1] for x in v)*K)-10,int(min(x[2] for x in v)*K)-6),(int(max(x[3] for x in v)*K)+10,int(max(x[4] for x in v)*K)+6),1,-1)
    m=cv2.GaussianBlur(m,(0,0),5)[...,None]; pap=im.astype(np.float32)*np.array([.95,.95,.95]); out0=pap*(.42+.58*m)
    g=np.random.default_rng(3).normal(0,3,(h,w,1)).astype(np.float32); out0=np.clip(out0+g,0,255).astype(np.uint8)
    cy=np.mean([(x[2]+x[4])/2 for x in ws])*K; cx=w/2; span=max(x[4] for x in ws)*K-min(x[2] for x in ws)*K
    s0=min(1920/(w*.80),700/max(span,1)); 
    if nm=="cover": s0=1920/(w*1.02)
    q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"src/obj_d_{nm}.mp4"],stdin=subprocess.PIPE)
    N=D*F
    for f in range(N):
        t=1-(1-f/N)**1.5; s=s0*(1+.09*t); M=np.float32([[s,0,960-s*cx],[0,s,540-s*(cy-14+14*t)]])
        q.stdin.write(cv2.warpAffine(out0,M,(1920,1080),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderValue=(16,17,18)).tobytes())
    q.stdin.close(); q.wait(); return nm
A=[("craig","posted in the “casual encounter” section of Craigslist",0),("premed","This was a pre-meditated effort by the Athlete to have a sexual",0),("stress","sexual encounter of some sort",0),("cover","IN THE MATTER OF AN ANTI-DOPING RULE VIOLATION BY",2),("ad","drug-free and disease-free",0),
("asked","Barber didn’t ask her if she was",4),("money","There was no money exchanged",6),("makeup","bathroom and she yelled out to him that she was doing her make-up",0),
("tylenol","The drug was in a Tylenol",5),("lab","estimated at 96 ng/mL in the “A” sample",0),("four","sanction be a four-year period of ineligibility",0),
("intent","violation committed by Mr. Barber was not intentional",0),("broker","an on-line advertisement and a third-party broker",6),
("risky","viewed as risky, careless and foolish",0),("nofault","that he bears no fault or negligence in",0),("decl","Mr. Barber declined a drink offered by W",0),("known","he could not have known that she had ingested the cocaine",0)]
if __name__=="__main__":
    for a in A: print(a[0]," ".join(w[5] for w in W[find(a[1])[0]:find(a[1])[1]+a[2]]))
    with ProcessPoolExecutor(3) as ex: print(list(ex.map(job,A)))
