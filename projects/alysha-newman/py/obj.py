"""Recreation stills and real photos with a slow camera move -> src/rc_o_NAME.mp4 / rc_h_NAME.mp4. MV: focus x,y, zoom start, zoom end."""
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/an/"; FPS=24; W0,H0=2560,1440
MV={"knock":(.39,.40,1.0,1.5),"glass":(.53,.48,1.0,1.55),"phone":(.60,.70,1.45,1.05),"hosp":(.52,.35,1.0,1.4),"key":(.50,.48,1.05,1.5),"sign":(.60,.55,1.0,1.4),"kit":(.70,.48,1.35,1.0),"stage":(.33,.45,1.0,1.45),"laptop":(.36,.50,1.0,1.4),"letter":(.40,.55,1.5,1.05)}
# photos: file, crop box (16:9 window as x,y,w in fractions of width/height), focus and zoom
PH={}
sys.path.insert(0,"/home/user/YouTube-/projects/alysha-newman/py")
try: from photos import PH
except ImportError: pass
def view(im,cx,cy,z):
    s=.75*z; hw,hh=960/s,540/s; x=min(W0-hw,max(hw,cx*W0)); y=min(H0-hh,max(hh,cy*H0))
    return cv2.warpAffine(im,np.float32([[s,0,960-s*x],[0,s,540-s*y]]),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def job(n):
    if n in MV: im=cv2.imread(f"{S}img/{n}.png"); mv=MV[n]; o=f"rc_o_{n}"
    else:
        f,(x,y,w),mv=PH[n]; im=cv2.imread(f"{S}ph/{f}.jpg"); H,W=im.shape[:2]; cw=int(w*W); ch=int(cw*9/16); x0,y0=int(x*W),int(y*H); im=im[y0:y0+ch,x0:x0+cw]; o=f"rc_h_{n}"
    im=cv2.resize(im,(W0,H0),interpolation=cv2.INTER_LANCZOS4); cx,cy,a,b=mv; N=11*FPS
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/{o}.mp4"],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(view(im,cx,cy,a+(b-a)*(1-(1-i/N)**1.5)).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex:
        for f in ex.map(job,sys.argv[1:] or list(MV)+list(PH)): print(f,end=" ",flush=True)
