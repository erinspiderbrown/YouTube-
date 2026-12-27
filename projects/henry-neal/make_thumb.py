"""Thumbnail: real frame of Henry Neal from the 1990 Olympic Festival broadcast (ESPN clip, approved), athlete right, dark left, 3 lines, one red word."""
import sys,subprocess,numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
SRC,T,OUT=sys.argv[1:4]; W,H=1920,1080; F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
X0,Y0,CW=[float(v) for v in sys.argv[4:7]]
# average 3 motion-compensated neighbours is risky on a pan: use the single sharpest frame, gentle denoise, then enlarge
import cv2
fr=[]
for i in range(6):
    b=subprocess.run(["ffmpeg","-v","error","-ss",str(float(T)+i*.0334),"-i",SRC,"-frames:v","1","-vf","crop=636:476:109:2","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    fr.append(np.frombuffer(b,np.uint8).reshape(476,636,3))
s=[cv2.Laplacian(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.CV_64F).var() for f in fr]; b=fr[int(np.argmax(s))]
ref=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32); acc=b.astype(np.float32).copy(); n=1
for f in fr:   # stack the neighbours aligned to the sharpest frame (real detail, no AI)
    if f is b: continue
    M=np.eye(2,3,dtype=np.float32)
    try: cc,M=cv2.findTransformECC(ref,cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32),M,cv2.MOTION_AFFINE,(3,80,1e-5),None,5)
    except cv2.error: continue
    if cc<.975: continue
    acc+=cv2.warpAffine(f,M,(636,476),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); n+=1
im=(acc/n).clip(0,255).astype(np.uint8); print("stacked",n)
k=W/CW; M=np.float32([[k,0,-X0*k],[0,k,-Y0*k]]); im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
im=cv2.bilateralFilter(im,9,18,9); bl=cv2.GaussianBlur(im,(0,0),5); im=cv2.addWeighted(im,1.9,bl,-.9,0); bl=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.5,bl,-.5,0)
im=Image.fromarray(im[:,:,::-1]); im=im.point([int(255*min(1,(v/255)**.82*1.04)) for v in range(256)]*3); im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.1)
m=Image.new("L",(W,1)); m.putdata([int(255*min(1,max(0,(1120-x)/430))*.96) for x in range(W)]); im=Image.composite(Image.new("RGB",(W,H),(6,7,10)),im,m.resize((W,H)))
def t(x,y,s,sz,c):
    f=ImageFont.truetype(F,sz); l=Image.new("RGBA",(W,H)); ImageDraw.Draw(l).text((x+6,y+10),s,font=f,fill=(0,0,0,240)); l=l.filter(ImageFilter.GaussianBlur(12)); im.paste(l,(0,0),l); ImageDraw.Draw(im).text((x,y),s,font=f,fill=c); return f.getlength(s)
t(80,130,"TOO STRONG",138,(255,255,255)); t(80,300,"TO BE",190,(255,255,255)); n=t(70,500,"CLEAN?",226,(235,20,24))
ImageDraw.Draw(im).polygon([(92,802),(70+n-20,774),(70+n,788),(108,832)],fill=(235,20,24)); im.save(OUT,quality=95)
