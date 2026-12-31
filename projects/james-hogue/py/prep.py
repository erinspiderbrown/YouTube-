"""Stills to moving shots. obj/ = labelled recreations (rc_o_), real photos = rc_i_ (full frame, or a print floating over its own blurred backdrop)."""
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); S="/tmp/claude-0/s/166448735427/scratchpad/hogue/"; W,H=1920,1080; F=24
OBJ={"jersey":(.5,.5),"trunk":(.5,.6),"shed":(.5,.42),"evid":(.5,.55),"sat":(.5,.5),"letter":(.47,.62),"dorm":(.4,.7),"phone":(.55,.55),"cabin":(.6,.6),"camp":(.5,.6),"oaks":(.45,.55),"suv":(.45,.55),"stash":(.5,.6),"library":(.62,.6),"tape":(.5,.5)}
# name: (file, mode cover|print, focus)
# small = press or film photos: a small print (560 px tall), on screen a few seconds. LoC photos are free to use and fill the frame.
IMG={"palo":("wg/58.png","small",0),"race91":("img/prince96.jpg","small",0),"court":("wg/100.png","small",0),"yard":("wg/115.png","small",0),"paw":("img/paw.jpg","small",0),"guide":("loc/guide.png","small",0),"stg":("loc/stg.png","small",0),
 "mug91":("wg/110.png","print",0),"mug98":("img/at3.jpg","print",0),"mug06":("img/mug2006.jpg","print",0),"shack":("img/at1.jpg","print",0),"dig":("img/v5.png","print",0),"harv":("loc/harv.jpg","print",0),
 "nassau":("loc/nassau.png","cover",(.5,.4)),"wither":("loc/wither.png","cover",(.6,.45)),"blair":("loc/blair.png","cover",(.42,.4)),"arch":("loc/arch.png","cover",(.5,.5)),"alex":("loc/2017881919.jpg","cover",(.45,.4)),"robert":("loc/2017881917.jpg","cover",(.5,.5)),
 "aspski":("loc/2017686750.jpg","cover",(.45,.5)),"aspski2":("loc/2017686751.jpg","cover",(.45,.5)),"aspmt":("loc/2017686848.jpg","cover",(.55,.35)),"aspsnow":("loc/2017686862.jpg","cover",(.6,.45)),"courth":("loc/2011631838.jpg","cover",(.5,.45))}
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
