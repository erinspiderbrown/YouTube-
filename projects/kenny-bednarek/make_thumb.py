"""Thumbnail: one sharp real photo (Quejaytee, CC BY-SA 4.0, Commons), kept whole with its own flag background, darkened to the left for the words."""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
im=cv2.imread("/tmp/claude-0/s/851109951036/scratchpad/kb/ph/k10.jpg"); H,W=im.shape[:2]; print(W,H)
# face is at about x .50 y .22: 16:9 window, subject in the right third; the left is the photo's own edge mirrored and blurred to dark
cw=int(W*.80); ch=int(cw*720/1280*1.0); y0=int(H*.02)
x0=int(W*.50-cw*.70); pad=max(0,-x0); src=cv2.copyMakeBorder(im,0,0,pad,0,cv2.BORDER_REFLECT_101); x0+=pad
q=cv2.resize(src[y0:y0+ch,x0:x0+cw],(1280,720),interpolation=cv2.INTER_AREA).astype(np.float32)
g=q.mean(2,keepdims=True); q=g+(q-g)*.9; q=((q/255)**1.08)*255*1.03
bl=cv2.GaussianBlur(q,(0,0),14); xx=np.arange(1280)[None,:,None]; a=np.clip((700-xx)/220,0,1); q=q*(1-a)+bl*a
q*=1-.86*np.clip((820-xx)/420,0,1)
yy=np.arange(720)[:,None,None]; q*=1-.5*np.clip((yy-520)/200,0,1)
o=Image.fromarray(q.clip(0,255).astype(np.uint8)[...,::-1]); F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def fit(t,w):
    z=400
    while ImageFont.truetype(F,z).getlength(t)>w: z-=2
    return ImageFont.truetype(F,z)
RED=(228,20,28); y=62; pos=[]
for t,w,c in (("NOT SO",430,"white"),("NICE",560,RED),("AFTER ALL",560,"white")):
    f=fit(t,w); b=f.getbbox(t); pos.append((t,f,y-b[1],c)); y+=b[3]-b[1]+34
s=Image.new("L",o.size,0); d=ImageDraw.Draw(s)
for t,f,yy_,c in pos: d.text((56,yy_+7),t,font=f,fill=255)
o.paste((0,0,0),mask=s.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(o)
for t,f,yy_,c in pos: d.text((52,yy_),t,font=f,fill=c)
d.polygon([(60,y+4),(600,y-10),(596,y+2),(64,y+20)],fill=RED)
o.save("/home/user/YouTube-/projects/kenny-bednarek/thumb_idea.jpg",quality=94)
