"""TikTok cover from the user's own YouTube thumbnail: same picture, the title lifted out (the track's lines are parallel, so the
spot is filled by sliding the same picture along them) and set again, bigger, in the top third.  python3 X.py THUMB OUT"""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=cv2.imread(sys.argv[1]).astype(np.float32); H0,W0=src.shape[:2]; W,H=1080,1920
m=np.zeros((H0,W0),np.float32); m[22:268,448:960]=1
ring=(cv2.dilate(m,np.ones((15,15)))-m>0); ring[:, 960:]=False; ring[:92]=False; ring[:,900:]=False
yy,xx=np.mgrid[0:H0,0:W0].astype(np.float32); best=None
for d in range(600,700,12):
    for s in np.arange(.28,.42,.002):
        r=cv2.remap(src,(xx+d).astype(np.float32),(yy+np.float32(d*s)).astype(np.float32),cv2.INTER_LINEAR); e=np.abs(r-src).mean(2)[ring].mean()
        if best is None or e<best[0]: best=(e,d,s,r)
print("fill",best[:3]); a=cv2.GaussianBlur(m,(0,0),5)[...,None]; im=src*(1-a)+best[3]*a
G=src[262:380,1400:1660]; G=np.vstack([np.hstack([G,G[:,::-1],G]),np.hstack([G,G[:,::-1],G])[::-1]]); q=np.zeros((H0,W0),np.float32); q[:104,452:]=1; q=cv2.GaussianBlur(q,(0,0),9)[...,None]; im[:160,452:452+600]=im[:160,452:1052]*(1-q[:160,452:1052])+G[:160,:600]*q[:160,452:1052]
x0,x1=22,884; k=W/(x1-x0); pic=cv2.resize(im[:,x0:x1],(W,round(H0*k)),interpolation=cv2.INTER_LANCZOS4); ph=pic.shape[0]; top=H-ph
g=src[262:380,1400:1660]; g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); row=np.hstack([g,g[:,::-1]]*3)[:,:W]; col=np.vstack([row,row[::-1]]*4)[:top+80]
cv=np.zeros((H,W,3),np.float32); cv[:top+80]=col; f=np.clip(np.arange(ph)/70,0,1)[:,None,None]; cv[top:]=cv[top:]*(1-f)+pic*f
cv*=(1-.38*np.clip(1-np.arange(H)/800,0,1))[:,None,None]
p=Image.fromarray(cv[...,::-1].clip(0,255).astype(np.uint8)).convert("RGBA")
F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def line(t,y,w,c):
    b=ImageFont.truetype(F,300).getbbox(t); f=ImageFont.truetype(F,int(300*w/(b[2]-b[0]))); l,u,r,d=f.getbbox(t); x=(W-(r-l))//2-l
    sh=Image.new("RGBA",p.size,(0,)*4); ImageDraw.Draw(sh).text((x+5,y-u+10),t,font=f,fill=(0,0,0,230),stroke_width=18,stroke_fill=(0,0,0,230)); p.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(p).text((x,y-u),t,font=f,fill=c,stroke_width=14,stroke_fill=(0,0,0,255)); return y+d-u+56
y=line("SLOWEST",200,930,(255,255,255,255)); line("EVER",y,800,(250,8,8,255))
p.convert("RGB").save(sys.argv[2],quality=95)
