"""Real web pages / broadcast boards on screen: camera travels, everything dims except the line being quoted, which lifts toward the viewer."""
import cv2,numpy as np,subprocess,sys,math,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/an"; D="/usr/share/fonts/truetype/liberation/LiberationSans-"; W,H=1920,1080
# name: (img, units wide, dur, [(t,cx,cy,view w)], [(t0,t1,x0,y0,x1,y1)])  -- the ruling, 29 April 2026, PDF points
P=lambda n:f"web/pg-{n:02d}.png"
def one(pg,y0,y1,dur=10,x0=68,x1=528,t0=.7,w=558,start=None):
    c=(y0+y1)/2; c=max(w*.285,c); return (P(pg),595.2,dur,[(0,297,(start or c+30),660),(1.3,298,c,w),(dur,298,c,w*.965)],[(t0,99,x0,y0,x1,y1)])
def two(pg,a,b,t1,dur=12,w=558):
    ca,cb=max(w*.285,sum(a)/2),max(w*.285,sum(b)/2)
    return (P(pg),595.2,dur,[(0,297,ca+30,660),(1.2,298,ca,w),(t1-.5,298,ca,w*.99),(t1+.3,298,cb,w*.99),(dur,298,cb,w*.965)],[(.7,t1-.25,68,a[0],528,a[1]),(t1,99,68,b[0],528,b[1])])
C={
"p_title":(P(1),595.2,10,[(0,297,330,700),(10,297,190,470)],[(.5,99,98,92,497,150)]),
"p_dates":(P(2),595.2,12,[(0,297,470,660),(1.3,240,497,420),(12,240,497,385)],[(.7,99,86,461,396,533)]),
"p_fn2":one(2,701,757),
"p_early":one(2,605,651),
"p_key":two(3,(193,225),(288,334),4.2),
"p_phone":one(3,568,628),
"p_none":(P(4),595.2,10,[(0,297,200,660),(1.2,232,118,400),(10,232,116,350)],[(.6,99,68,85,380,105)]),
"p_studio":one(4,380,425),
"p_post":one(4,407,453),
"p_fn6":one(4,714,757),
"p_call":one(5,126,171),
"p_mail":one(5,683,711),
"p_hist":one(5,697,738),
"p_rev1":(P(3),595.2,8,[(0,297,470,640),(1.1,243,433,430),(8,243,433,395)],[(.5,99,68,422,418,442)]),
"p_rev2":(P(4),595.2,8,[(0,297,240,640),(1.1,250,203,430),(8,250,203,395)],[(.5,99,68,192,433,212)]),
"p_rev3":one(5,464,510),
"p_offer":two(6,(475,520),(556,602),3.2),
"p_end":one(9,139,185),
"p_end2":one(9,195,254),
"p_cut":one(9,506,566),
"p_fn14":one(9,639,694),
"p_evade":one(7,385,431),
"p_kc":one(8,720,733,x1=412),
"p_ban":one(10,139,171),
}
LEN=dict(p_cut=10,p_fn6=9.4,p_key=11,p_end2=6.6,p_hist=6,p_fn2=4.5,p_early=3.5,p_phone=4,p_studio=3.8,p_post=4.6,p_call=4.2,p_mail=3.8,p_rev3=5.4,p_offer=4,p_end=3.2,p_fn14=3,p_evade=4,p_kc=4,p_ban=4.6)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cam(K,t):
    if t<=K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<=b[0]: e=ease((t-a[0])/(b[0]-a[0])); return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return K[-1][1:]
F=lambda s,b=0:ImageFont.truetype(D+("Bold" if b else "Regular")+".ttf",s)
def findbar(t):
    """Browser find bar: types a word, 0 results."""
    a=ease((t-6.6)/.35)
    if a<=0: return None
    lay=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(lay); x0,y0,x1,y1=1010,190,1700,286
    d.rounded_rectangle((x0,y0,x1,y1),14,fill=(250,250,250,255)); w1,w2="drug test","Senate"
    if t<9.7: s=w1[:max(0,int((t-7.0)/.11))]; done=t>8.35
    else: s=w2[:max(0,int((t-9.9)/.11))]; done=t>10.85
    d.text((x0+34,(y0+y1)//2),s,font=F(42),fill=(25,25,25,255),anchor="lm")
    if done: d.text((x1-34,(y0+y1)//2),"0 results",font=F(36,1),fill=(190,20,20,255),anchor="rm")
    elif int(t*2.4)%2==0: q=x0+36+F(42).getlength(s); d.line((q,y0+24,q,y1-24),fill=(25,25,25,255),width=3)
    r=np.array(lay).astype(np.float32)/255; r[...,3]*=a; return r
def job(a):
    n,still=a; f,U,dur,K,SP=C[n]; im=cv2.imread(f); k=im.shape[1]/U; small=im.shape[1]<1000
    if n=="p_pod": im=np.clip(255*(im/255.)**.8*1.12,0,255).astype(np.uint8)
    if small: im=cv2.resize(im,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4); k*=3
    tilt=0.55 if sum(map(ord,n))%2 else -0.55
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); V=(1-.42*np.clip(np.hypot((xx-960)/1250,(yy-540)/760),0,1)**2)[...,None]
    white=im[:4000].mean()>150
    def frame(t):
        cx,cy,w=cam(K,t); z=W/(w*k); th=math.radians(tilt*(1-.6*ease(t/3))); c,q=math.cos(th)*z,math.sin(th)*z
        X=np.array([[c,-q,W/2-(c*cx-q*cy)*k],[q,c,H/2-(q*cx+c*cy)*k],[0,0,1]])
        fl=cv2.INTER_AREA if z<.75 else cv2.INTER_CUBIC
        o=cv2.warpPerspective(im,X,(W,H),flags=fl,borderMode=cv2.BORDER_CONSTANT,borderValue=(16,16,17)).astype(np.float32)
        o*=V*(.93 if white else 1.)
        for t0,t1,x0,y0,x1,y1 in SP:
            if not t0<=t<=t1+.25: continue
            e=ease((t-t0)/.28)*(1-ease((t-t1)/.22)); s=1+.045*e
            m=np.zeros((H,W),np.float32); bx,by=(x0+x1)/2*k,(y0+y1)/2*k
            P=np.array([[s,0,bx*(1-s)],[0,s,by*(1-s)],[0,0,1]]); Y=X@P
            Q=np.array([[x0*k,y0*k,1],[x1*k,y0*k,1],[x1*k,y1*k,1],[x0*k,y1*k,1]])@Y.T; cv2.fillConvexPoly(m,(Q[:,:2]/Q[:,2:]*16).astype(np.int32),1.,cv2.LINE_AA,4)
            sh=cv2.GaussianBlur(m,(0,0),22)[...,None]; m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]*min(1,e*1.6)
            top=cv2.warpPerspective(im,Y,(W,H),flags=fl).astype(np.float32)*(.97 if white else 1.12)
            o=o*(1-(.45 if n=="p_pod" else .70 if white else .66)*e)*(1-.45*sh*e*(n!="p_pod")); o=o*(1-m)+np.minimum(top,255)*m
        if n=="p_find":
            b=findbar(t)
            if b is not None: al=b[...,3:]; o=o*(1-.35*al.max())*(1-al)+b[...,2::-1]*255*al
        return o.clip(0,255).astype(np.uint8)
    if still is not None: cv2.imwrite(f"{S}/fr/pp_{n}.jpg",cv2.resize(frame(still if still<dur else dur-.5),(640,360),interpolation=cv2.INTER_AREA)); return n
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/src/rc_{n}.mp4"],stdin=subprocess.PIPE)
    dur=LEN.get(n,dur)
    for i in range(int(dur*24)): p.stdin.write(frame(i/24).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    os.chdir(S); A=sys.argv[1:]; st=None
    
    if A and A[0]=="still": st=float(A[1]); A=A[2:]
    with ProcessPoolExecutor(3) as ex:
        for n in ex.map(job,[(n,st) for n in (A or C)]): print(n,end=" ",flush=True)
