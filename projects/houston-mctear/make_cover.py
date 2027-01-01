"""Vertical cover from the user's thumbnail: same photo, title moved above the runner, crowd extended upward."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2
P='/home/user/YouTube-/projects/houston-mctear/'
im=cv2.imread(P+'user_thumbnail.png')[:,:,:3]; X0,X1=262,832
# take the old arrow and title out of the crowd
m=np.zeros(im.shape[:2],np.uint8); m[60:130,716:1000]=255; m[20:115,815:1000]=255
bg=cv2.GaussianBlur(im[150:330,760:840],(0,0),8)
im=cv2.inpaint(im,cv2.dilate(m,np.ones((3,3))),9,cv2.INPAINT_TELEA)
patch=cv2.resize(im[200:330,760:832],(200,130)); k=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),5)[:,:,None]
tex=np.zeros_like(im,dtype=float); tex[10:140,716:916]=patch*.72; im=(im*(1-k)+tex*k)
c=im[:,X0:X1]; s=1080/c.shape[1]; c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4); T=500
c=c[:1920-T]; H=len(c); o=np.zeros((1920,1080,3)); o[T:]=c
up=c[:T+160][::-1].copy(); up=cv2.GaussianBlur(up,(0,0),45)*.62; o[:T]=0
g=np.zeros((T+160,1080,3)); g[:]=up
D=150; y=np.clip(np.arange(160)/D,0,1); y=(.5-.5*np.cos(np.pi*y))[:,None]; y=np.repeat(y,1080,1)
hm=np.zeros((160,1080),np.float32); hx=int((653-X0)*s); cv2.ellipse(hm,(hx,int(75*s)),(int(64*s),int(70*s)),0,0,360,1,-1); hm=cv2.GaussianBlur(hm,(0,0),4)
k=np.maximum(y,hm)[:,:,None]; o[T:T+160]=o[T:T+160]*k+g[T:]*(1-k); o[:T]=g[:T]
yy=np.arange(1920)[:,None,None]; o*=1-.75*np.clip((yy-1560)/360,0,1)
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)[:,:,::-1]); F='/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf'
L=[("HIGH",150,190),("SCHOOLER",335,162)]; sh=Image.new('L',im.size,0)
im=im.resize((2160,3840),Image.LANCZOS); sh=Image.new('L',im.size,0); W=lambda q:[(x*2,y*2) for x,y in q]
def arrow(d,f): d.line(W([(1000,520),(905,606)]),fill=f,width=28); d.polygon(W([(868,640),(884,578),(930,629)]),fill=f)
d=ImageDraw.Draw(sh)
for t,y0,z in L: d.text((1080,y0*2+10),t,font=ImageFont.truetype(F,z*2),fill=255,anchor='mt',stroke_width=20)
arrow(d,255); im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(28))); d=ImageDraw.Draw(im)
for t,y0,z in L: d.text((1080,y0*2),t,font=ImageFont.truetype(F,z*2),fill='white',anchor='mt')
arrow(d,'white'); im=im.resize((1080,1920),Image.LANCZOS); im.save(P+'tiktok_cover.jpg',quality=95)
