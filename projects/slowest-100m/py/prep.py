"""Stills to moving shots. obj/ = labelled recreations (rc_o_), real photos = rc_i_ (full frame, or a print floating over its own blurred backdrop)."""
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); S="/tmp/claude-0/s/166448735427/scratchpad/nasra/"; W,H=1920,1080; F=24
OBJ={}
IMG={"door":("img/door.png","print",0),"fifa":("img/fifa.png","print",0),"tower":("img/tower.png","print",0),"walk":("img/walk.png","small",0)}
def trim(im):
    g=im.max(2); c=np.where(g.max(0)>40)[0]; r=np.where(g.max(1)>40)[0]; c0=np.where((g>40).mean(0)>.25)[0]; r0=np.where((g>40).mean(1)>.25)[0]
    return im[:,c0[0]+4:c0[-1]-3]
def out(n): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/{n}.mp4"],stdin=subprocess.PIPE)
def cover(im,fx,fy,p,D):
    k=max(2560/im.shape[1],1440/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.2),-.35,0); h,w=im.shape[:2]
    for i in range(D*F):
        z=1.02+.15*(1-(1-i/(D*F))**1.5); s=.75*z; hw,hh=960/s,540/s; cx=min(max(w*(.5+(fx-.5)*min(1,.4+(z-1)*4)),hw),w-hw); cy=min(max(h*(.5+(fy-.5)*min(1,.4+(z-1)*4)),hh),h-hh)
        p.stdin.write(cv2.warpAffine(im,np.float32([[s,0,960-s*cx],[0,s,540-s*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).tobytes())
def printed(im,p,D,sg,PH=900):
    h,w=im.shape[:2]; k=max(W/w,H/h)*1.25; bg=cv2.resize(im,None,fx=k/8,fy=k/8,interpolation=cv2.INTER_AREA); bg=cv2.resize(cv2.GaussianBlur(bg,(0,0),7),None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC).astype(np.float32)*.42
    ph=min(PH,1500*PH/900*h/w); q=2*ph/h; im=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_LANCZOS4); b=22; im=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT,value=(238,240,241)); h,w=im.shape[:2]
    for i in range(D*F):
        u=i/(D*F); e=1-(1-u)**1.6; s=.5*(1+.09*e); a=np.deg2rad(sg*(1.6-1.1*e)); c,n=np.cos(a)*s,np.sin(a)*s; M=np.float32([[c,-n,960-c*w/2+n*h/2],[n,c,540-n*w/2-c*h/2]])
        x=int((bg.shape[1]-W)*(.5+.25*sg*(e-.5))); y=(bg.shape[0]-H)//2; o=bg[y:y+H,x:x+W].copy(); al=cv2.warpAffine(np.ones((h,w),np.float32),M,(W,H)); sh=cv2.resize(cv2.GaussianBlur(cv2.resize(np.roll(al,16,0),(240,135)),(0,0),4),(W,H))
        o*=(1-.6*sh)[...,None]; o=o*(1-al[...,None])+cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32)*al[...,None]; p.stdin.write(o.clip(0,255).astype(np.uint8).tobytes())
def job(n):
    if n in OBJ: p=out("rc_o_"+n); im=cv2.imread(f"{S}obj/{n}.png"); cover(im,*OBJ[n],p,11)
    else:
        f,m,fo=IMG[n]; im=cv2.imread(S+f); im=trim(im) if f.startswith("wg") else im[:int(im.shape[0]*.915)] if n=="race91" else im; p=out("rc_i_"+n)
        cover(im,*fo,p,9) if m=="cover" else printed(im,p,9,1 if sum(map(ord,n))%2 else -1,560 if m=="small" else 900)
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(job,sys.argv[1:] or [*OBJ,*IMG]): print(n,end=" ",flush=True)
