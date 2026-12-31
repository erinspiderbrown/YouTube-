"""Slow push on each object photo (sub-pixel warp, 24 fps, 2.39 picture inside 16:9)."""
import cv2,numpy as np,subprocess,glob,os,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); D,F=14,24; Z=.14
def job(f):
    n=os.path.basename(f)[:-4]; im=cv2.imread(f); h,w=im.shape[:2]; k0=1920/w
    big=cv2.resize(im,(2400,int(h*2400/w)),interpolation=cv2.INTER_LANCZOS4); H,Wd=big.shape[:2]
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"src/obj_{n}.mp4"],stdin=subprocess.PIPE)
    N=D*F; out=np.zeros((1080,1920,3),np.uint8)
    for i in range(N):
        s=(1920/Wd)*(1+Z*(1-(1-i/N)**1.6)); M=np.float32([[s,0,960-s*Wd/2],[0,s,402-s*H*.5]])
        out[138:942]=cv2.warpAffine(big,M,(1920,804),flags=cv2.INTER_CUBIC); p.stdin.write(out.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex:
        for n in ex.map(job,sorted(glob.glob("obj/*.png"))): print(n,flush=True)
