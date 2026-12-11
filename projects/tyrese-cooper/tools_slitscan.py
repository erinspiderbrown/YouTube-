"""slit-scan photo-finish strip: center column of every frame, stacked left->right"""
import sys,subprocess,numpy as np
from PIL import Image
src,ss,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
col=float(sys.argv[5]) if len(sys.argv)>5 else 0.5
W,H=640,360
raw=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(dur),"-i",src,"-vf",f"scale={W}:{H},fps=60","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); x=int(W*col)
strip=np.stack([f[:,x-1:x+1].mean(1) for f in fr],1).astype(np.uint8)
Image.fromarray(strip).resize((strip.shape[1]*2,H*2)).save(out); print(out,strip.shape)
