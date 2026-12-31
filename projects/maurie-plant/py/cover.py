"""Vertical cover from the user's thumbnail: photo kept whole, title moved above it, background extended with its own blurred bokeh."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2
P='/home/user/YouTube-/projects/maurie-plant/'
im=cv2.imread(P+'user_thumbnail.png')[:,:,:3]; c=im[:,118:1060]; S=1080/c.shape[1]
c=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4).astype(float); H=c.shape[0]; T=690
b=im[:330,20:800].copy(); b=cv2.resize(b[:110],(1080,T+330)); g=cv2.GaussianBlur(b,(0,0),70).astype(float)
o=np.zeros((1920,1080,3)); o[:T+330]=g*.9
D=230; yy=np.arange(H)[:,None]; k=np.clip(yy/D,0,1); k=np.repeat(.5-.5*np.cos(np.pi*k),1080,1)
# heads stay solid through the blend
m=np.zeros((H,1080),np.float32); f=lambda x,y:(int((x-118)*S),int(y*S))
cv2.ellipse(m,f(905,150),(int(136*S),int(155*S)),0,0,360,1,-1); cv2.ellipse(m,f(340,250),(int(190*S),int(135*S)),0,0,360,1,-1)
m=cv2.GaussianBlur(m,(0,0),9); k=np.maximum(k,m)[:,:,None]
o[T:T+H]=o[T:T+H]*(1-k)+c*k; r=1920-T-H
if r>0:
    o[T+H:]=cv2.GaussianBlur(cv2.resize(c[-60:],(1080,r)),(0,0),25)
y=np.arange(1920)[:,None,None]; o*=1-.92*np.clip((y-1500)/290,0,1)
o+=np.random.default_rng(1).normal(0,1.5,o.shape)
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)[:,:,::-1]); F='/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf'
L=[("THIS IS",250,205,'white'),("SO BAD",460,215,(255,8,8))]; sh=Image.new('L',im.size,0)
for t,yy,s,_ in L: ImageDraw.Draw(sh).text((540,yy+6),t,font=ImageFont.truetype(F,s),fill=255,anchor='mt',stroke_width=12)
im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(12)))
for t,yy,s,q in L: ImageDraw.Draw(im).text((540,yy),t,font=ImageFont.truetype(F,s),fill=q,anchor='mt')
im.save(P+'tiktok_cover.jpg',quality=95); im.resize((540,960)).save('/tmp/claude-0/s/851109951036/scratchpad/mp/cv.jpg')
