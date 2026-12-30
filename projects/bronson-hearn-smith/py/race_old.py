"""Follow-cam on Bronson from the school race (1080x1920, 60 fps). He stays sharp; other pupils are blurred once they are close enough to recognise.
clip = [(t0,t1,speed),...] then hold with a slow push. usage: race.py NAME"""
import cv2,numpy as np,json,subprocess,sys
from scipy.ndimage import gaussian_filter1d as gf
cv2.setNumThreads(1)
T={int(k):v for k,v in json.load(open('track_all.json')).items()}; ks=np.array(sorted(T)); G=lambda f:np.interp(np.arange(-24,400),ks,[f(T[k]) for k in ks])
bx=gf(G(lambda b:b[0]+b[2]/2),5); by=gf(G(lambda b:b[1]+b[3]/2),5); bh=np.interp(np.arange(-24,400),[7,70,122,134,170,195,223,236,258,280,300,330,360],[22,30,46,50,62,74,140,190,230,300,170,130,100])   # vest height
def st(t): i=t*24+24; f=lambda a:float(np.interp(i,np.arange(len(a)),a)); return f(bx),f(by),f(bh)
SH="cache"
cap=cv2.VideoCapture('src/school.mp4'); cap.set(cv2.CAP_PROP_ORIENTATION_AUTO,1); FP=cap.get(5)
_c={}
def fr(t):
    n=int(round(t*FP))
    if n not in _c:
        cur=getattr(fr,'n',None)
        if cur is None or n<cur or n>cur+90: cap.set(1,n); cur=n
        while cur<=n: ok,im=cap.read(); cur+=1
        fr.n=cur; _c.clear(); _c[n]=im
    return _c[n]
def shot(t,push=0,wide=0):
    im=fr(t); x,y,h=st(t); H,W=im.shape[:2]
    cw=np.clip(h*6,430,1080)*(1-.16*push); 
    if wide: cw=1080
    ch=cw*9/16; body=y+h*.75 if h>60 else y+h
    cx=np.clip(x+(0 if h<150 else -.0*cw),cw/2,W-cw/2); top=y-h*1.35; cy=np.clip(min(body,top+ch*.33),ch/2,H-ch/2)
    s=1920/cw; M=np.float32([[s,0,960-cx*s],[0,s,540-cy*s]]); o=cv2.warpAffine(im,M,(1920,1080),flags=cv2.INTER_LANCZOS4 if s>1.2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # who is close enough to recognise: spectators always, rivals once he is ~45 px of vest
    k=np.clip((h-52)/22,0,1); Y,X=np.mgrid[0:1080,0:1920].astype(np.float32); px,py=(x-cx)*s+960,(y+h*.55-cy)*s+540
    u=(X-px)/(h*s); v=(Y-(y-cy)*s-540)/(h*s)   # in vest heights from the vest centre
    lw=float(np.interp(t,[11.2,11.6,12.6,12.9],[.8,.42,.42,.8])); rt=np.where(u<0,-u/lw,u/.8)
    head=np.hypot((u-.07)/.46,(v+.8)/.5); tors=np.maximum(rt,np.abs(v)/.72); legs=np.maximum(np.where(u<0,-u/(lw*1.7),u/1.35),np.abs(v-1.7)/1.35)
    e=np.minimum(np.minimum(head,tors),legs); far=np.clip((e-.95)/.25,0,1)
    low=np.clip((-2.6-u)/.4,0,1)*(h<40)+np.clip((Y-(py+h*s*(1.7 if h<85 else 3.2)))/(60),0,1); hb=far*np.clip((-.25-v)/.15,0,1); m=np.maximum(np.maximum(far*k,np.minimum(low,1)),hb); m=cv2.GaussianBlur(m,(0,0),7)[...,None]
    sm=cv2.resize(o,(480,270),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(sm,(0,0),3.2),(1920,1080),interpolation=cv2.INTER_CUBIC)
    U=cv2.addWeighted(o,1.5,cv2.GaussianBlur(o,(0,0),2.2 if s<2.4 else 3.5),-.5,0)
    V=1-.34*np.clip((np.hypot((X-px)/1150,(Y-py)/760)-.35),0,1)[...,None]
    return ((U*(1-m)+b*m)*V).clip(0,255).astype(np.uint8)
def write(name,segs,hold=0,audio=None):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"src/{name}.mp4"],stdin=subprocess.PIPE)
    n=0
    for t0,t1,sp in segs:
        for i in range(int((t1-t0)/sp*24)): p.stdin.write(shot(t0+i*sp/24).tobytes()); n+=1
    N=int(hold*24)
    for i in range(N): q=i/max(1,N); p.stdin.write(shot(segs[-1][1],1-(1-q)**1.8).tobytes()); n+=1
    p.stdin.close(); p.wait(); print(name,round(n/24,2),flush=True)
S=lambda n:.35+n/41.6*10.68
C={"rc_real":([(0.0,14.6,1)],0),"rc_pre":([(1.2,S(20.6),1)],.1),"rc_s21":([(S(20.55),S(20.6),1)],14),"rc_s0":([(0.05,S(3),.55)],10),"rc_s10":([(S(4),S(12),.6)],11),"rc_s20":([(S(14),S(22),.45)],9),
 "rc_s30":([(S(24),S(31),.4)],9),"rc_s35":([(S(31),S(35.5),.35)],10),"rc_s38":([(S(35.5),S(38.3),.3)],11),"rc_fin":([(S(38.3),S(41.9),.4),(S(41.9),14.6,.8)],3)}
if __name__=="__main__":
    if sys.argv[1]=="test":
        cv2.imwrite("fr/rc.jpg",np.vstack([np.hstack([cv2.resize(shot(t,p),(640,360)) for t,p in r]) for r in ([(.4,0),(2.9,1),(5.6,0)],[(5.6,1),(8.05,0),(9.3,0)],[(10.1,0),(10.7,0),(11.05,0)],[(12.0,0),(13,0),(14.3,0)])]))
    else:
        for n in sys.argv[1:]: write(n,*C[n])
