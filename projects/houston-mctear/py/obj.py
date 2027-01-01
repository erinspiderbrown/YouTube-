"""Recreation stills (slow camera move) + live objects: railroad mileposts with the year painted on, a 10-second stopwatch whose hand really runs, a check being filled in."""
import cv2,numpy as np,subprocess,sys,math,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/hm/"; D="/usr/share/fonts/truetype/"; FPS=24; W0,H0=2560,1440
F=lambda f,s:ImageFont.truetype(D+f,s)
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def load(n,crop=None):
    im=cv2.imread(f"{S}img/{n}.png")
    if crop: h,w=im.shape[:2]; x0,y0,x1,y1=crop; im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    return cv2.resize(im,(W0,H0),interpolation=cv2.INTER_LANCZOS4)
def out(name):
    return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/rc_{name}.mp4"],stdin=subprocess.PIPE)
def view(im,cx,cy,z,dx=0,dy=0):
    """cx,cy = focus (0-1); z = zoom (1 = whole picture)"""
    s=.75*z; hw,hh=960/s,540/s; x=min(W0-hw,max(hw,cx*W0)); y=min(H0-hh,max(hh,cy*H0))
    return cv2.warpAffine(im,np.float32([[s,0,960-s*x+dx],[0,s,540-s*y+dy]]),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def grain_ink(base,m,col):
    lum=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]/255; m=m[...,None]
    return (base*(1-m)+(np.array(col,np.float32)*(.5+.7*lum))*m).clip(0,255).astype(np.uint8)
# focus start -> end: (cx,cy,z0,z1)
MV={"park_night":(.60,.68,1.0,1.28),"underpier":(.45,.8,1.0,1.3),"sandwich":(.30,.72,1.30,1.05),"payphone":(.35,.62,1.05,1.45),"window81":(.35,.35,1.0,1.3),"teller":(.48,.55,1.0,1.28),
 "shoes":(.42,.45,1.3,1.05),"shack":(.38,.45,1.0,1.28),"brickhouse":(.48,.5,1.28,1.0),"van":(.62,.55,1.25,1.0),"sawmill":(.6,.5,1.0,1.25),"contracts":(.48,.45,1.0,1.3),"jail":(.5,.5,1.0,1.28),
 "tv":(.62,.38,1.12,1.45),"straight75":(.55,.5,1.25,1.02),"indoor91":(.5,.55,1.0,1.28),"police":(.3,.45,1.0,1.28),"desk79":(.55,.5,1.05,1.32),"check0":(.5,.45,1.0,1.2),"watch0":(.5,.55,1.0,1.2)}
def still(n):
    src={"check0":"check","watch0":"watch"}.get(n,n); im=load(src,(.06,.06,.94,.94) if n=="tv" else None); cx,cy,a,b=MV[n]; p=out("o_"+n); N=10*FPS
    for i in range(N):
        e=1-(1-i/N)**1.5; fr=view(im,cx,cy,a+(b-a)*e)
        if n=="police":   # the lights flash
            g=.5+.5*math.sin(i/FPS*2*math.pi*1.6); mask=np.float32([1+.10*g,1,1+.13*(1-g)]); fr=(fr*mask).clip(0,255).astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); return n
def post(y):
    """track footage runs (backwards in time = backwards on film), then the milepost with the year"""
    fwd=int(y) in (1989,1991); im=load("milepost")
    k=W0/2720; q=np.float32([(1689,392),(2009,407),(2011,891),(1678,902)])*k
    L=Image.new("L",(660,1000),0); d=ImageDraw.Draw(L); f=F("liberation/LiberationSans-Bold.ttf",500)
    d.text((330,470),y[:2],font=f,fill=238,anchor="ms"); d.text((330,900),y[2:],font=f,fill=238,anchor="ms")
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(660,0),(660,1000),(0,1000)]),q); m=cv2.GaussianBlur(cv2.warpPerspective(np.array(L),M,(W0,H0),flags=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.8)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); m*=np.clip((g.astype(np.float32)-70)/60,0,1)   # paint is missing where the wood shows through
    im=grain_ink(im,m,(34,30,28))
    cap=cv2.VideoCapture(f"{S}src/rc_a_track.mp4"); T=[]
    while True:
        ok,x=cap.read()
        if not ok: break
        T.append(cv2.resize(x,(1920,1080)))
    R=int(1.7*FPS); X=10; p=out("j_"+y); N=7*FPS; n=len(T)
    off={"1981":0,"1978":14,"1976":28,"1975":8,"1970":20}.get(y,0)
    for i in range(N):
        a=None
        if i<R:
            j=off+i*2.0; j=int(j)%(n-4); a=T[j if fwd else n-4-j]; b=T[(j if fwd else n-4-j)+1]; a=cv2.addWeighted(a,.5,b,.5,0)
        t=max(0,(i-R+X)/(N-R+X)); z=1.75-.0*t+.55*(1-(1-t)**2.2); fr=view(im,.685,.44,z)
        if a is None: o=fr
        elif i>=R-X: w=ez((i-R+X)/X); o=cv2.addWeighted(a,1-w,fr,w,0)
        else: o=a
        p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); return y
CX,CY,RR=1284,829,352
def dial():
    L=Image.new("L",(W0,H0),0); d=ImageDraw.Draw(L)
    for i in range(100):
        t=math.radians(i*3.6-90); maj=i%10==0; mid=i%5==0; r0=RR-(46 if maj else 32 if mid else 20); w=9 if maj else 5 if mid else 3
        d.line((CX+math.cos(t)*r0,CY+math.sin(t)*r0,CX+math.cos(t)*RR,CY+math.sin(t)*RR),fill=225,width=w)
    f=F("liberation/LiberationSans-Bold.ttf",82)
    for i in range(10):
        t=math.radians(i*36-90); d.text((CX+math.cos(t)*(RR-98),CY+math.sin(t)*(RR-98)),str(i),font=f,fill=228,anchor="mm")
    return np.array(L).astype(np.float32)/255
def watch(mode):
    """run = hand sweeps nine real seconds; fast = two seconds; both stop dead on 9"""
    base=grain_ink(load("watch"),cv2.GaussianBlur(dial(),(0,0),.8),(30,28,26)); span,t0,Du={"run":(9.0,.6,14),"fast":(2.1,.35,8),"hold":(.01,0,8)}[mode]
    p=out("o_watch_"+mode); N=int(Du*FPS)
    for i in range(N):
        t=i/FPS; s=9.0*min(1,max(0,(t-t0)/span)); a=math.radians(s*36-90); z=1.15+.55*(1-(1-i/N)**1.6)
        if t>t0+span: z+=.07*ez((t-t0-span)/.12)*(1-.35*ez((t-t0-span-.12)/.5))
        im=base.copy(); H=np.zeros((H0,W0),np.float32); tip=(CX+math.cos(a)*(RR-26),CY+math.sin(a)*(RR-26)); tail=(CX-math.cos(a)*78,CY-math.sin(a)*78); nx,ny=-math.sin(a),math.cos(a)
        poly=np.array([(tail[0]+nx*9,tail[1]+ny*9),(CX+nx*8,CY+ny*8),(tip[0]+nx*2,tip[1]+ny*2),(tip[0]-nx*2,tip[1]-ny*2),(CX-nx*8,CY-ny*8),(tail[0]-nx*9,tail[1]-ny*9)])
        cv2.fillPoly(H,[(poly*16).astype(np.int32)],1.,cv2.LINE_AA,4); cv2.circle(H,(CX,CY),20,1.,-1,cv2.LINE_AA)
        x0,x1,y0,y1=CX-420,CX+420,CY-420,CY+420; sh=cv2.GaussianBlur(np.roll(np.roll(H[y0:y1,x0:x1],12,0),10,1),(0,0),7)[...,None]*.38; h=H[y0:y1,x0:x1,None]
        r=im[y0:y1,x0:x1].astype(np.float32)*(1-sh); im[y0:y1,x0:x1]=(r*(1-h)+np.float32([28,24,22])*h).clip(0,255).astype(np.uint8)
        p.stdin.write(view(im,.50,.575,z).tobytes())
    p.stdin.close(); p.wait(); return mode
def strokes(txt,x,y,sz,rng):
    """hand lettering: jittered glyph outlines, one letter at a time"""
    f=F("dejavu/DejaVuSans-Oblique.ttf",sz); o=[]
    for c in txt:
        o.append((c,x,y+rng.integers(-4,5),f)); x+=f.getlength(c)*.93+rng.integers(-1,3)
    return o
def check():
    im=load("check"); rng=np.random.default_rng(4); k=1.8605; ang=math.radians(13.2)
    def line(txt,x,y,sz):
        L=Image.new("L",(W0,H0),0); d=ImageDraw.Draw(L); xs=[]
        hf=[p for p in HF if os.path.exists(p)]
        f=ImageFont.truetype(hf[0],sz)
        d.text((400,700),txt,font=f,fill=255,anchor="ls"); w=f.getlength(txt); A=np.array(L).astype(np.float32)/255
        M=np.float32([[math.cos(ang),-math.sin(ang)*1.0,x*k-400*math.cos(ang)+700*math.sin(ang)],[math.sin(ang),math.cos(ang),y*k-400*math.sin(ang)-700*math.cos(ang)]])
        return A,M,w
    parts=[(line("Thirty-five thousand",330,302,104),.5,1.9),(line("$35,000",805,338,112),2.3,1.0)]
    p=out("o_check"); N=9*FPS
    for i in range(N):
        t=i/FPS; m=np.zeros((H0,W0),np.float32)
        for (A,M,w),s,du in parts:
            e=min(1,max(0,(t-s)/du))
            if e<=0: continue
            B=A.copy(); x=int(400+w*e*1.02); B[:,x:]=0; m=np.maximum(m,cv2.warpAffine(B,M,(W0,H0),flags=cv2.INTER_AREA))
        z=1.18+.3*ez(t/7); p.stdin.write(view(grain_ink(im,m*.93,(92,46,30)),.47,.44,z).tobytes())
    p.stdin.close(); p.wait(); return "check"
HF=[S+"fonts/hand.ttf"]
# real photos shown in the "9 Seconds" promo films: (clip, second, crop box, focus/zoom)
PH={"melrose":("nine2",20.6,(0,0,1,1),(.45,.4,1.0,1.25)),"runbw":("nine2",29.6,(0,0,1,1),(.55,.4,1.25,1.0)),"whoosh":("nine2",33,(0,0,1,1),(.5,.55,1.0,1.25)),"clip75":("nine2",38,(.27,.42,.76,.91),(.6,.5,1.0,1.2)),
"finish75":("nine2",42,(.22,.17,.85,.80),(.72,.3,1.0,1.25)),"headline":("nine2",45,(.19,.13,.84,.78),(.5,.5,1.0,1.18)),"plaque":("nine2",50,(0,0,1,1),(.5,.52,1.0,1.35)),"sicover":("nine2",54,(0,0,1,1),(.6,.5,1.25,1.0)),
"aliair":("nine2",57,(.17,.13,.84,.80),(.7,.4,1.0,1.3)),"harold1":("nine2",60,(0,0,1,1),(.5,.4,1.0,1.2)),"harold2":("nine2",63,(0,0,1,1),(.5,.4,1.2,1.0)),"taping":("nine2",67.7,(0,0,1,1),(.6,.5,1.0,1.25)),"face":("nine2",69.7,(0,0,1,1),(.5,.45,1.0,1.2)),
"card":("nine2",93,(.28,.34,.72,.78),(.5,.5,1.0,1.15)),"baker":("nine2",83,(.0,.03,.64,.67),(.5,.5,1.0,1.18)),"haglund":("nine2",89,(0,0,1,1),(.55,.35,1.0,1.25)),
"crouch":("why",3.2,(0,0,.84,.84),(.5,.4,1.0,1.2)),"relay":("why",14,(0,0,.86,.86),(.5,.45,1.0,1.2)),"award":("why",23.5,(0,0,.84,.84),(.5,.5,1.0,1.2)),"alitc":("why",29.8,(0,0,.84,.84),(.6,.35,1.2,1.0)),
"side":("why",31.6,(0,0,.84,.84),(.5,.4,1.0,1.2)),"shoe":("why",39.5,(0,0,.84,.84),(.45,.5,1.2,1.0)),"coach":("why",45.6,(0,0,.84,.84),(.5,.4,1.0,1.2)),"tapebreak":("why",53.4,(0,0,.84,.84),(.5,.4,1.0,1.25)),"close":("roy",43,(0,0,1,1),(.5,.4,1.0,1.15))}
def photo(n):
    s,t,(x0,y0,x1,y1),mv=PH[n]; w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f"{S}src/{s}.mp4"],capture_output=True,text=True).stdout.strip().split(",")[:2])
    im=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",f"{S}src/{s}.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout,np.uint8).reshape(h,w,3)
    im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    if w<1000: im=cv2.bilateralFilter(im,5,18,3)
    im=cv2.resize(im,(W0,H0),interpolation=cv2.INTER_CUBIC); im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),4),-.35,0)
    cx,cy,a,b=mv; p=out("h_"+n); N=8*FPS
    for i in range(N): p.stdin.write(view(im,cx,cy,a+(b-a)*(1-(1-i/N)**1.5)).tobytes())
    p.stdin.close(); p.wait(); return n
def pride(_):
    """One word typed on a sheet of paper."""
    rng=np.random.default_rng(3); base=np.full((H0,W0,3),(214,226,232),np.float32); g=cv2.GaussianBlur(rng.normal(0,1,(H0,W0)).astype(np.float32),(0,0),1.1)*5+cv2.GaussianBlur(rng.normal(0,1,(H0,W0)).astype(np.float32),(0,0),60)*130
    base+=g[...,None]; yy,xx=np.mgrid[0:H0,0:W0]; base*=(1-.42*np.clip(np.hypot((xx-W0*.42)/W0,(yy-H0*.4)/H0),0,1)**1.6)[...,None]; base=base.clip(0,255).astype(np.uint8)
    f=ImageFont.truetype("/home/user/YouTube-/tools/fonts/CourierPrime-Bold.ttf",250); p=out("o_pride"); N=7*FPS; st=[.15+.24*i for i in range(5)]
    Ls=[]
    for i,c in enumerate("PRIDE"):
        L=Image.new("L",(W0,H0),0); ImageDraw.Draw(L).text((790+i*178,800+[0,5,-3,4,-2][i]),c,font=f,fill=[235,215,240,205,232][i],anchor="ls"); a=np.array(L).astype(np.float32)/255; Ls.append(cv2.GaussianBlur(a,(0,0),1.3)*(.86+.14*np.clip(cv2.GaussianBlur(rng.normal(0,1,(H0,W0)).astype(np.float32),(0,0),2)*4,-1,1)))
    im=base
    k=0
    for i in range(N):
        t=i/FPS
        while k<5 and t>=st[k]: im=grain_ink(im,Ls[k],(38,34,34)); k+=1
        kick=max([0]+[1-(t-s)/.1 for s in st if 0<=t-s<.1]); p.stdin.write(view(im,.46,.51,1.05+.28*ez(t/6),dy=5*kick).tobytes())
    p.stdin.close(); p.wait(); return "pride"
def trackrev(_):
    subprocess.run(["ffmpeg","-v","error","-y","-i",S+"src/rc_a_track.mp4","-an","-vf","reverse,scale=1920:1080:flags=lanczos","-c:v","libx264","-crf","16","-threads","2",S+"src/rc_a_back.mp4"],check=True); return "back"
def run(a):
    if a[0]=="h": return photo(a[1])
    if a[0]=="p": return pride(0)
    if a[0]=="t": return trackrev(0)
    return run0(a)
def run0(a): return still(a[1]) if a[0]=="s" else post(a[1]) if a[0]=="j" else watch(a[1]) if a[0]=="w" else check()
if __name__=="__main__":
    A=[("s",n) for n in MV]+[("w",m) for m in ("run","fast","hold")]+[("c","check")]+[("h",n) for n in PH]+[("p","pride"),("t","back")]+[("j",y) for y in ("1988","1981","1978","1976","1975","1970","1989","1991")]
    if sys.argv[1:]: A=[a for a in A if a[1] in sys.argv[1:] or a[0]+":" in sys.argv[1:]]
    with ProcessPoolExecutor(3) as ex:
        for f in ex.map(run,A): print(f,end=" ",flush=True)
