"""TikTok cover (1080x1920): one frame of the airport interview, its own background extended up, title in the top third.
python3 make_tiktok_cover.py almost.mp4 T OUT"""
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,t,out=sys.argv[1:4];W,H=1080,1920
raw=subprocess.run(["ffmpeg","-v","error","-ss",t,"-i",src,"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
im=np.frombuffer(raw,np.uint8).reshape(H,W,3)[534:1436]          # the real picture band, without the page's text
S=1.36; big=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
big=cv2.addWeighted(big,1.45,cv2.GaussianBlur(big,(0,0),1.6),-.45,0); x0=56; big=big[:,x0:x0+W].astype(np.float32)
top=694; h=big.shape[0]; cv=np.zeros((H,W,3),np.float32)
strip=cv2.GaussianBlur(big[:60],(0,0),30)[:1].mean(1,keepdims=True)
blue=cv2.GaussianBlur(big[40:420,620:1080],(0,0),60); bg=cv2.GaussianBlur(cv2.resize(blue,(W,H)),(0,0),80)*.62; cv[:]=bg
a=np.ones((h,1),np.float32); k=46; a[:k,0]=(np.arange(k)/k)**1.2*1.0
n=min(h,H-top); 
m=((big[...,0]>150)&(big[...,0]>big[...,2]*.98)).astype(np.float32); m[:,:170]=0; m[:,600:]=0; m[260:]=0
m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),(0,0),3)          # the headscarf stays solid
b=np.clip(np.arange(h)/250,0,1)[:,None]**1.3; A=np.maximum(np.repeat(b,W,1),m*a)[...,None].astype(np.float32)
cv[top:top+n]=cv[top:top+n]*(1-A[:n])+big[:n]*A[:n]
y=np.arange(H)[:,None,None]; cv*=np.clip(1-np.clip((y-1500)/420,0,1)*.75,0,1)
cv=(cv-128)*1.06+124
p=Image.fromarray(cv.clip(0,255).astype(np.uint8)).convert("RGBA")
F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def line(txt,y,w,col):
    f=ImageFont.truetype(F,300); l,_,r,_=f.getbbox(txt); f=ImageFont.truetype(F,int(300*w/(r-l))); l,tt,r,b=f.getbbox(txt)
    sh=Image.new("RGBA",p.size,(0,)*4); ImageDraw.Draw(sh).text(((W-(r-l))//2-l+4,y-tt+8),txt,font=f,fill=(0,0,0,210)); p.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(p).text(((W-(r-l))//2-l,y-tt),txt,font=f,fill=col); return y+b-tt+34
y=170; y=line("WHO LET HER",y,900,(255,255,255,255)); y=line("RUN THIS",y,900,(232,18,26,255)); y=line("RACE?",y,640,(255,255,255,255))
p.convert("RGB").save(out,quality=95)
