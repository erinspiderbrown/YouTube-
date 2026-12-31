"""Vertical cover from the user's own thumbnail: tight on the masked man, old lettering covered with the photo's own trees, sky extended up, title redrawn."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2
P='/home/user/YouTube-/projects/johann-kastenberger/'
im=cv2.imread(P+'user_thumbnail.png')[:,:,:3]; X0=836; c=im[:,X0:].copy(); h,w=c.shape[:2]
gm=np.full((h,w),cv2.GC_PR_BGD,np.uint8); cv2.ellipse(gm,(330,180),(125,150),0,0,360,cv2.GC_PR_FGD,-1); gm[420:,60:640]=cv2.GC_PR_FGD
cv2.ellipse(gm,(330,190),(90,120),0,0,360,cv2.GC_FGD,-1); gm[560:900,280:600]=cv2.GC_FGD; gm[:400,:170]=cv2.GC_BGD; gm[:260,500:]=cv2.GC_BGD; gm[:14]=cv2.GC_BGD
cv2.grabCut(c,gm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
fg=((gm==1)|(gm==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(fg); fg=(l==1+np.argmax(st[1:,4])).astype(np.float32)
fg=cv2.GaussianBlur(cv2.dilate(fg,np.ones((3,3))),(0,0),1.2)[:,:,None]
# lettering out: trees from right of the lamp post, mirrored, feathered
pa=c[60:480,652:836][:,::-1]; pw=pa.shape[1]; pa=cv2.resize(pa,(230,420)); bg=c.astype(float).copy(); m=np.zeros((h,w),np.float32); m[84:440,:172]=1; m=cv2.GaussianBlur(m,(0,0),13)
m[:, :3]=m[:,3:4]; f=c.astype(float).copy(); f[60:480,:230]=cv2.GaussianBlur(pa,(0,0),2.5); a=np.maximum(m,(m>.5)*1.)[:,:,None]; a=cv2.GaussianBlur(a[:,:,0],(0,0),5)[:,:,None]*(1-fg); c=c*(1-a)+f*a
S=1080/w; c=cv2.resize(c.clip(0,255).astype(np.uint8),None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4).astype(float); fg=cv2.resize(fg,(1080,c.shape[0]))[:,:,None]; H=c.shape[0]; T=1920-H
yy=np.linspace(0,1,1920)[:,None,None]; top=np.array([66,42,24],float); low=np.array([150,120,92],float); sky=top*(1-np.clip(yy*1920/(T+160),0,1))+low*np.clip(yy*1920/(T+160),0,1); o=np.repeat(sky,1080,1)
D=260; k=np.ones((H,1,1)); k[:D,0,0]=.5-.5*np.cos(np.linspace(0,np.pi,D)); k=np.maximum(k,fg); o[T:]=o[T:]*(1-k)+c*k
y=np.arange(1920)[:,None,None]; o*=1-.5*np.clip((y-1600)/320,0,1); o+=np.random.default_rng(1).normal(0,1.5,o.shape)
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)[:,:,::-1]); F='/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf'
L=[("MARATHON",270,152,'white'),("CHAMPION",425,152,(255,8,8))]; sh=Image.new('L',im.size,0)
for t,y,s,_ in L: ImageDraw.Draw(sh).text((540,y+6),t,font=ImageFont.truetype(F,s),fill=255,anchor='mt',stroke_width=10)
im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(14)))
for t,y,s,f in L: ImageDraw.Draw(im).text((540,y),t,font=ImageFont.truetype(F,s),fill=f,anchor='mt')
im.save(P+'tiktok_cover.jpg',quality=95); im.resize((540,960)).save('/tmp/claude-0/s/851109951036/scratchpad/ks/fr/cv.jpg')
