"""Stills: slow sub-pixel push/pull. Animated clips: graded upscale to 1080p, bad seconds cut."""
import cv2,numpy as np,subprocess,os,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/ks/"
def still(n):
    im=cv2.imread(f"{S}obj/{n}.png"); im=cv2.resize(im,(2560,1440),interpolation=cv2.INTER_LANCZOS4); D=12; F=24
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/rc_o_{n}.mp4"],stdin=subprocess.PIPE)
    fx,fy={"hood":(.5,.6),"jam":(.45,.6),"phone":(.5,.55),"vwkey":(.52,.55),"keys":(.5,.62),"box":(.5,.55),"clock":(.5,.45)}.get(n,(.5,.5))
    for i in range(D*F):
        z=1+.16*(1-(1-i/(D*F))**1.5); s=.75*z; M=np.float32([[s,0,960-s*2560*(.5+(fx-.5)*(z-1)*4)],[0,s,540-s*1440*(.5+(fy-.5)*(z-1)*4)]])
        p.stdin.write(cv2.warpAffine(im,M,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); p.wait(); return n
def anim(n):
    slow={"leap":1.0,"tea":1.6}.get(n,1.45); cut={"tea":"trim=0:1.6,setpts=PTS-STARTPTS,"}.get(n,"")
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{S}an/{n}.mp4","-an","-vf",f"{cut}setpts={slow*(3 if n=='tea' else 1)}*PTS,"+("minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1," if slow>1 else "fps=24,")+"scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=7:7:.7:3:3:0","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/rc_a_{n}.mp4"],check=True); return n
if __name__=="__main__":
    A=[(still,n) for n in "hood jam door cell phone garden vwkey box clock keys".split()]+[(anim,n) for n in "tea window leap field ridge audi trunk dog jamroad ashtray prints burnt stopped".split()]
    A=[a for a in A if not sys.argv[1:] or a[1] in sys.argv[1:]]
    with ProcessPoolExecutor(2) as ex:
        for f in [ex.submit(a,b) for a,b in A]: print(f.result(),end=" ",flush=True)
