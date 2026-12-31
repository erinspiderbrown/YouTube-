"""Real web pages / broadcast boards on screen: camera travels, everything dims except the line being quoted, which lifts toward the viewer."""
import cv2,numpy as np,subprocess,sys,math,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); S="/tmp/claude-0/s/166448735427/scratchpad/hogue"; D="/usr/share/fonts/truetype/liberation/LiberationSans-"; W,H=1920,1080
# every shot is built from the quote's measured place on the real page (shot.cjs -> qpos.json): name -> (page img, units wide, dur, camera, spotlights)
import json
Q=json.load(open(S+"/quotes.json")); QP=json.load(open(S+"/qpos.json")); HEAD=("head","lies","cops","famed","vhead"); C={}
for k,(pg,_) in Q.items():
    x0,y0,x1,y1=QP[k]; f=f"pg/{pg}.png"; cx,cy=(x0+x1)/2,(y0+y1)/2; w=min(760,max(430,(x1-x0)*1.3)); cx=min(max(cx,w/2-40),740-w/2)
    if k in HEAD: C["p_"+k]=(f,700,8,[(0,350,cy+175,740),(10,350,cy+150,640)],[])
    else: C["p_"+k]=(f,700,8,[(0,cx+(350-cx)*.5,cy-70,min(800,w*1.32)),(1.3,cx,cy,w),(10,cx,cy,w*.93)],[(.8,20,x0-4,y0-4,x1+4,y1+4)])
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cam(K,t):
    if t<=K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<=b[0]: e=ease((t-a[0])/(b[0]-a[0])); return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return K[-1][1:]
F=lambda s,b=0:ImageFont.truetype(D+("Bold" if b else "Regular")+".ttf",s)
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
            sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),2.75),(W,H))[...,None]; m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]*min(1,e*1.6)
            top=cv2.warpPerspective(im,Y,(W,H),flags=fl).astype(np.float32)*(.97 if white else 1.12)
            o=o*(1-(.45 if n=="p_pod" else .70 if white else .66)*e)*(1-.45*sh*e*(n!="p_pod")); o=o*(1-m)+np.minimum(top,255)*m
        return o.clip(0,255).astype(np.uint8)
    if still is not None: cv2.imwrite(f"{S}/fr/pp_{n}.jpg",cv2.resize(frame(still if still<dur else dur-.5),(640,360),interpolation=cv2.INTER_AREA)); return n
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/src/rc_{n}.mp4"],stdin=subprocess.PIPE)
    for i in range(dur*24): p.stdin.write(frame(i/24).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    os.chdir(S); A=sys.argv[1:]; st=None
    if A and A[0]=="still": st=float(A[1]); A=A[2:]
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(job,[(n,st) for n in (A or C)]): print(n,end=" ",flush=True)
