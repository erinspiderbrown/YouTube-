"""Follow-cam on Bronson from the school race (1080x1920, 60 fps). He stays sharp; other pupils are blurred once they are close enough to recognise.
clip = [(t0,t1,speed),...] then hold with a slow push. usage: race.py NAME"""
import cv2,numpy as np,json,subprocess,sys
from scipy.ndimage import gaussian_filter1d as gf
cv2.setNumThreads(1)
T={int(k):v for k,v in json.load(open('track_all.json')).items()}; ks=np.array(sorted(T)); G=lambda f:np.interp(np.arange(-24,400),ks,[f(T[k]) for k in ks])
bx=gf(G(lambda b:b[0]+b[2]/2),5); by=gf(G(lambda b:b[1]+b[3]/2),5); bh=np.interp(np.arange(-24,400),[7,70,122,134,170,195,223,236,258,280,300,330,360],[22,30,46,50,62,74,140,190,230,300,170,130,100])   # vest height
def st(t): i=t*24+24; f=lambda a:float(np.interp(i,np.arange(len(a)),a)); return f(bx),f(by),f(bh)
OW,OH,KW,MW=1920,1080,6,760   # output size; a split-screen panel overrides these
BARE=False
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
UP=lambda a:cv2.resize(a.astype(np.float32),(OW,OH),interpolation=cv2.INTER_LINEAR)[...,None]
RIV=[((9.0,9.1,9.2,9.3),((570.5,824),(554.5,838),(523.3,841.5),(467.7,838.5))),((9.4,9.5,9.6,9.8),((658.8,842),(560.7,848),(453.3,826),(266.6,832.7)))]
def shot(t,push=0,wide=0,frz=0,mac=None):
    im=fr(t); x,y,h=st(t); H,W=im.shape[:2]
    cw=np.clip(h*KW,MW,1080)*(1-.13*push); 
    if wide: cw=1080
    ch=cw*OH/OW; body=y+h*.75 if h>60 else y+h
    cx=np.clip(x+(0 if h<150 else -.0*cw),cw/2,W-cw/2); top=y-h*1.35; cy=np.clip(min(body,top+ch*.33),ch/2,H-ch/2)
    if mac: (ax,ay,aw),(zx,zy,zw)=mac; q=push; cx,cy,cw=x+(ax+(zx-ax)*q)*h,y+(ay+(zy-ay)*q)*h,(aw+(zw-aw)*q)*h; ch=cw*OH/OW
    x0=int(max(0,cx-cw/2-12)); y0=int(max(0,cy-ch/2-12)); im=im.copy(); R=im[y0:int(cy+ch/2+12),x0:int(cx+cw/2+12)]; R[:]=cv2.bilateralFilter(R,7,16,4)
    s=OW/cw; HX,HY=OW/2,OH/2; M=np.float32([[s,0,HX-cx*s],[0,s,HY-cy*s]]); o=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_LANCZOS4 if s>1.2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # who is close enough to recognise: spectators always, rivals once he is ~45 px of vest
    k=np.clip((h-46)/12,0,1); Y,X=np.mgrid[0:OH//4,0:OW//4].astype(np.float32)*4+1.5; px,py=(x-cx)*s+HX,(y+h*.55-cy)*s+HY
    u=(X-px)/(h*s); v=(Y-(y-cy)*s-HY)/(h*s)   # in vest heights from the vest centre
    lw=float(np.interp(t,[11.2,11.6,12.6,12.9],[.8,.22,.22,.8])); rt=np.where(u<0,-u/lw,u/.8)
    head=np.hypot((u-.07)/.46,(v+.8)/.5); tors=np.maximum(rt,np.abs(v)/.72); legs=np.maximum(np.where(u<0,-u/(lw*1.7),u/1.35),np.abs(v-1.7)/1.35)
    e=np.minimum(np.minimum(head,tors),legs); far=np.clip((e-.95)/(.55 if h<70 or t>10 else .22),0,1); far=far*far*(3-2*far)
    low=np.clip((-2.6-u)/.4,0,1)*(h<40)+np.clip((Y-(py+h*s*(1.7 if h<85 else 3.2)))/(60),0,1); hb=far*np.clip((-.25-v)/.15,0,1); m=np.maximum(np.maximum(far*k,np.minimum(low,1)),hb*k); m=UP(cv2.GaussianBlur(m.astype(np.float32),(0,0),(13 if h<70 or t>10 else 8)/4))
    for ts,P in RIV:   # rivals passing right behind his head: blur the face itself
        if ts[0]-.04<=t<=ts[-1]+.04:
            rx,ry=[float(np.interp(t,ts,[q[i] for q in P])) for i in (0,1)]; d=np.hypot(X-((rx-cx)*s+HX),(Y-((ry-cy)*s+HY))*.85)/(h*s); m=np.maximum(m,UP(np.clip((.25-d)/.07,0,1)))
    sm=cv2.resize(o,(OW//4,OH//4),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(sm,(0,0),2.8),(OW,OH),interpolation=cv2.INTER_CUBIC)
    U=cv2.addWeighted(o,1.22,cv2.GaussianBlur(o,(0,0),2.6),-.22,0)
    V=UP(1-.26*np.clip((np.hypot((X-px)/1150,(Y-py)/760)-.35),0,1))
    U=U.astype(np.float32); R_=U; R_+=(b.astype(np.float32)-U)*m; R_*=V
    if frz:   # time stopped: the world goes dim and colourless around him, he stays lit
        w=np.clip((np.hypot((X-px)/(h*s*1.9+90),(Y-py-.3*h*s)/(h*s*2.9+110))-.75)/1.1,0,1); w=UP(w*w*(3-2*w))*frz; g=R_.mean(2,keepdims=True); R_=(R_*(1-.62*w)+g*.62*w)*(1-.46*w)
    R_=R_.clip(0,255).astype(np.uint8); return R_ if BARE or mac else hud(R_,t)
from PIL import Image,ImageDraw,ImageFont
_F="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"; F1=ImageFont.truetype(_F,30); F2=ImageFont.truetype(_F,64); F2S=ImageFont.truetype(_F,84); F3=ImageFont.truetype(_F.replace("Regular","Bold"),46)
CLOCK=False
def text(R_,items):
    lay=Image.new("L",(R_.shape[1],R_.shape[0]),0); d=ImageDraw.Draw(lay)
    for it in items: d.text(it[0],it[1],font=it[2],fill=255,anchor=it[3])
    return comp(R_,lay)
def comp(R_,lay):
    bb=lay.getbbox()
    if not bb: return R_
    R_=R_.copy()
    for y0,y1 in ((0,540),(540,1080)):   # only touch the strips that hold type
        b2=lay.crop((0,y0,lay.width,y1)).getbbox()
        if not b2: continue
        x0,x1=max(0,b2[0]-24),min(lay.width,b2[2]+24); q0,q1=max(0,y0+b2[1]-24),min(1080,y0+b2[3]+24); a=np.asarray(lay.crop((x0,q0,x1,q1)),np.float32)/255
        sh=np.clip(cv2.GaussianBlur(a,(0,0),7)*1.6,0,.6)[...,None]; a=a[...,None]; R_[q0:q1,x0:x1]=((R_[q0:q1,x0:x1]*(1-sh))*(1-a)+248*a).clip(0,255)
    return R_
def hud(R_,t):
    """Thin progress line of the whole race: 41 and a half steps, start to finish."""
    n=max(0,min(41.6,(t-.35)/10.68*41.6)); x0,x1,y=610,1310,62; lay=Image.new("L",(1920,1080),0); d=ImageDraw.Draw(lay); xp=x0+(x1-x0)*n/41.6
    d.line((x0,y,x1,y),fill=120,width=2); d.line((x0,y,xp,y),fill=255,width=4)
    for k in (0,10,20,30,41.6): q=x0+(x1-x0)*k/41.6; d.line((q,y-7,q,y+7),fill=200,width=2)
    d.ellipse((xp-8,y-8,xp+8,y+8),fill=255); lab="step 41\u00bd" if n>=41.55 else f"step {int(n)}"; d.text((xp,y+20),lab,font=F1,fill=255,anchor="mt")
    if CLOCK: d.text((110,975),f"{max(0,min(10.68,t-.35)):.2f}",font=F2,fill=255,anchor="ls")
    return comp(R_,lay)
FZ={}
def write(name,segs,hold=0,audio=None):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"src/{name}.mp4"],stdin=subprocess.PIPE)
    n=0
    D_=.9; 
    for j,(t0,t1,sp) in enumerate(segs):
        if hold>1 and j==len(segs)-1: t1=t1-sp*D_/2
        for i in range(int((t1-t0)/sp*24)): p.stdin.write(shot(t0+i*sp/24).tobytes()); n+=1
    if hold>1:
        t0,t1,sp=segs[-1]; tb=t1-sp*D_/2
        for i in range(int(D_*24)): z=i/24; p.stdin.write(shot(tb+sp*(z-z*z/(2*D_)),frz=max(0,(z/D_-.6)/.4)*.5).tobytes()); n+=1
    FZ[name]=n/24
    N=int(hold*24)
    if N and segs[-1][1]-segs[-1][0]>.3 and False: pass
    for i in range(N): q=i/max(1,N); p.stdin.write(shot(segs[-1][1],1-(1-q)**1.8,frz=(min(1,.5+i/10) if hold>1 else 0)).tobytes()); n+=1
    p.stdin.close(); p.wait(); print(name,round(n/24,2),"FZ",round(FZ[name],2),flush=True)
def macro(name,t,a,z,dur):
    p=pipe(name)
    for i in range(int(dur*24)): q=i/(dur*24); p.stdin.write(shot(t,q*(2-q),mac=(a,z)).tobytes())
    p.stdin.close(); p.wait(); print(name,dur,flush=True)
def pipe(name): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"src/{name}.mp4"],stdin=subprocess.PIPE)
def splitf(z,c0=4.0):
    """Same clip twice: real speed, and sped up so his steps come at Bolt's rate."""
    global OW,OH,KW,MW,BARE
    OW,OH,KW,MW,BARE=954,1080,3.6,470,True; L=[]
    for k in (1,10.68/9.72): L.append(shot(min(14.5,.35+(c0+z)*k)))
    OW,OH,KW,MW,BARE=1920,1080,6,760,False; f=np.zeros((1080,1920,3),np.uint8); f[:,:954]=L[0]; f[:,966:]=L[1]; c=c0+z
    g=np.linspace(1,.45,300,dtype=np.float32)[:,None,None]; f[780:]=(f[780:]*g).astype(np.uint8)
    return text(f,[((60,905),"Bronson, his real speed",F3,"ls"),((60,1005),f"{min(10.68,c):.2f}",F2S,"ls"),((1026,905),"Same clip at Bolt's step speed",F3,"ls"),((1026,1005),f"{min(9.72,c):.2f}",F2S,"ls")])
def split():
    a=[splitf]; 
    for nm,fn,dur in (("rc_split",splitf,9.5),):
        p=pipe(nm)
        for i in range(int(dur*24)): p.stdin.write(fn(i/24).tobytes())
        p.stdin.close(); p.wait(); print(nm,dur,flush=True)
S=lambda n:.35+n/41.6*10.68
C={"rc_real":([(0.0,14.6,1)],0),"rc_pre":([(0.0,5.64,.83)],0),"rc_s21":([(5.62,5.99,.75)],8),"rc_rest":([(5.99,11.6,1.5)],0),"rc_gun":([(0.0,.46,1)],6.6),"rc_count":([(0.0,14.6,1)],0),"rc_s0":([(0.05,S(3),.55)],10),"rc_s10":([(S(4),S(12),.6)],11),"rc_s20":([(S(14),S(22),.45)],9),
 "rc_s30":([(S(24),S(31),.4)],9),"rc_s35":([(S(31),S(35.5),.35)],10),"rc_s38":([(S(35.5),S(38.3),.3)],11),"rc_fin":([(S(38.3),S(41.9),.4),(S(41.9),14.6,.8)],3)}
if __name__=="__main__":
    if sys.argv[1]=="test":
        cv2.imwrite("fr/rc.jpg",np.vstack([np.hstack([cv2.resize(shot(t,p),(640,360)) for t,p in r]) for r in ([(.4,0),(2.9,1),(5.6,0)],[(8.6,1),(8.05,0),(9.3,0)],[(10.1,0),(10.7,0),(11.05,0)],[(12.0,0),(12.4,0),(9.0,0)])]))
    elif sys.argv[1]=="test2":
        G_=((.07,-.72,2.6),(.10,-.74,1.9)); B_=((0,-.15,3.0),(.02,-.05,2.3))
        cv2.imwrite("fr/rc2.jpg",np.vstack([np.hstack([cv2.resize(f,(640,360)) for f in r]) for r in ([shot(5.99,1,frz=1),shot(9.3,.6,frz=1),splitf(3)],[shot(10.1,1,mac=G_),shot(10.45,1,mac=G_),shot(10.8,1,mac=G_)],[shot(9.9,1,mac=B_),shot(10.1,1,mac=B_),shot(10.45,1,mac=B_)])]))
    else:
        M_={"rc_mglass":(10.45,(.07,-.72,2.6),(.10,-.74,1.9),5),"rc_mbib":(10.1,(0,-.15,3.0),(.02,-.05,2.3),5)}
        for n in sys.argv[1:]:
            CLOCK=n=="rc_count"
            if n in M_: macro(n,*M_[n])
            elif n=="rc_split": split()
            else: write(n,*C[n])
