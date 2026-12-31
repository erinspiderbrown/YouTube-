"""Slow camera move on each object photo, full 16:9. Moves differ: in / out / drift. math_* = notebook lines written one at a time."""
import cv2,numpy as np,subprocess,os,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); D,F=14,24
MOVE={"c0":"in","c10":"right","c20":"in","c30":"left","c35":"in","c38":"right","math":"none","book":"none"}
CYC=["in","right","out","left"]
def pipe(n): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"src/obj_{n}.mp4"],stdin=subprocess.PIPE)
def job(a):
    n,mv=a; im=cv2.imread(f"obj/{n}.png"); h,w=im.shape[:2]; big=cv2.resize(im,(2400,int(h*2400/w)),interpolation=cv2.INTER_AREA); H,W=big.shape[:2]; p=pipe(n); N=D*F
    b0=max(1920/W,1080/H)
    for i in range(N):
        q=1-(1-i/N)**1.5; z,dx=(1+.13*q,0) if mv=="in" else (1.13-.13*q,0) if mv=="out" else (1.09,(q-.5)*110*(1 if mv=="left" else -1))
        s=b0*z; M=np.float32([[s,0,960+dx-s*W/2],[0,s,540-s*H/2]]); p.stdin.write(cv2.warpAffine(big,M,(1920,1080),flags=cv2.INTER_LINEAR).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    L=sys.argv[1:]
    with ProcessPoolExecutor(2) as ex:
        for n in ex.map(job,[(n,MOVE.get(n,CYC[i%4])) for i,n in enumerate(L)]): print(n,flush=True)
