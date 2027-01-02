"""Vertical cover, same photo and words as the thumbnail. One sharp real photo (K6ka, CC BY-SA 4.0): logos on the backdrop cleaned away, 3 lines of heavy italic."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S="/tmp/claude-0/s/851109951036/scratchpad/an/"; im=cv2.imread(S+"ph/tiff.jpg")
c=im[170:170+1250]; H,W=c.shape[:2]
q=cv2.resize(c,(W//3,H//3),interpolation=cv2.INTER_AREA); m=np.full(q.shape[:2],cv2.GC_PR_BGD,np.uint8); h,w=q.shape[:2]
m[:,:int(w*.20)]=cv2.GC_BGD; m[:int(h*.10)]=cv2.GC_BGD; m[:int(h*.95),int(w*.90):]=cv2.GC_BGD
cv2.ellipse(m,(int(w*.60),int(h*.58)),(int(w*.13),int(h*.27)),0,0,360,cv2.GC_FGD,-1); cv2.ellipse(m,(int(w*.60),int(h*.42)),(int(w*.24),int(h*.36)),0,0,360,cv2.GC_PR_FGD,2)
cv2.rectangle(m,(int(w*.56),int(h*.85)),(int(w*.70),h),cv2.GC_FGD,-1)
cv2.grabCut(q,m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(s[1:,4])).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
a=cv2.GaussianBlur(cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),2.2).clip(0,1); cv2.imwrite(S+"fr/mask.jpg",np.hstack([c,cv2.cvtColor((a*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)])[::3,::3])
c=c.astype(np.float32); hsv=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV); V=hsv[...,2].astype(float); Sa=hsv[...,1].astype(float)
PL=np.array([[866,520],[860,547],[850,575],[843,605],[839,630]])
for y in range(520,631): a[y,:int(np.interp(y,PL[:,1],PL[:,0]))]=0; a[y,int(np.interp(y,PL[:,1],PL[:,0])):1000]=1
ff=(a>.5).astype(np.uint8); cs,_=cv2.findContours(ff,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); P=np.zeros_like(ff); cv2.drawContours(P,cs,-1,1,-1)
Sa[520:631,:866]=0; skinny=((Sa>70)&(V>70)).astype(np.uint8); P=np.maximum(P,cv2.morphologyEx(skinny,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)))
logo=((V>72)&(Sa<62)&(P==0)).astype(np.uint8); logo=cv2.dilate(logo,np.ones((11,11),np.uint8))*(1-cv2.erode(P,np.ones((3,3),np.uint8)))
bgm=((logo==0)&(P==0)&(V<72)).astype(np.float32); k=(0,0); num=cv2.GaussianBlur(c*bgm[...,None],k,70); den=cv2.GaussianBlur(bgm,k,70)[...,None]+1e-4; bg=num/den
l=cv2.GaussianBlur(logo.astype(np.float32),k,1.6)[...,None]; rng=np.random.default_rng(1); c=c*(1-l)+(bg+rng.normal(0,1.6,c.shape[:2])[...,None])*l

yy,xx=np.mgrid[0:H,0:W]; pm=cv2.GaussianBlur(P.astype(np.float32),k,3)[...,None]; c=c*(.8*(1-pm)+pm*1.04)
xs=np.where(P.sum(0)>20)[0]; print(c.shape,im.shape,xs.min(),xs.max()); cx=(xs.min()+xs.max())//2; cw=min(W,int((xs.max()-xs.min())*1.08)); x0=int(np.clip(cx-cw//2,0,W-cw)); q=c[:,x0:x0+cw]; s_=1080/cw
q=cv2.resize(q,None,fx=s_,fy=s_,interpolation=cv2.INTER_LANCZOS4); T=1920-len(q); q=q[:1920-T]; O=np.zeros((1920,1080,3),np.float32); O[T:T+len(q)]=q
top=cv2.GaussianBlur(q[:40].mean(0,keepdims=True),(0,0),60); O[:T]=top; r=np.linspace(0,1,70)[:,None,None]; O[T:T+70]=top*(1-r)+O[T:T+70]*r
O+=np.random.default_rng(2).normal(0,1.2,O.shape[:2])[...,None]; y=np.arange(1920)[:,None,None]; O*=1-.7*np.clip((y-1600)/320,0,1)
# leftover bits of the backdrop's white lettering behind the hair
R=O[T+500:T+830,860:1080].clip(0,255).astype(np.uint8); h_=cv2.cvtColor(R,cv2.COLOR_BGR2HSV); z_=((h_[...,2]>60)&(h_[...,1]<75)).astype(np.uint8); z_[:,:85]=0
R2=cv2.inpaint(R,cv2.dilate(z_,np.ones((9,9),np.uint8)),7,cv2.INPAINT_TELEA); w_=np.zeros(R.shape[:2],np.float32); cv2.ellipse(w_,(150,125),(58,62),0,0,360,1,-1); w_=cv2.GaussianBlur(w_,(0,0),12)[...,None]; O[T+500:T+830,860:1080]=R2*(1-w_*.72)+np.array([38,34,33])*w_*.35
g=Image.fromarray(O.clip(0,255).astype(np.uint8)[...,::-1]); F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def fit(t,w):
    z=400
    while ImageFont.truetype(F,z).getlength(t)>w: z-=2
    return ImageFont.truetype(F,z)
sdw=Image.new("L",g.size,0); dd=ImageDraw.Draw(sdw); y=150; pos=[]
for t,w,col in [("HER STORY",860,"white"),("DOESN'T",760,"white"),("ADD UP",930,(228,20,28))]:
    f=fit(t,w); b=f.getbbox(t); pos.append((t,f,y-b[1],col)); y+=b[3]-b[1]+36
for t,f,a_,col in pos: dd.text((540,a_+8),t,font=f,fill=255,anchor='ma') if 0 else dd.text(((1080-f.getlength(t))/2,a_+8),t,font=f,fill=255)
g.paste((0,0,0),mask=sdw.filter(ImageFilter.GaussianBlur(20))); dd=ImageDraw.Draw(g)
for t,f,a_,col in pos: dd.text(((1080-f.getlength(t))/2,a_),t,font=f,fill=col)
g.save("/home/user/YouTube-/projects/alysha-newman/tiktok_cover.jpg",quality=95)
