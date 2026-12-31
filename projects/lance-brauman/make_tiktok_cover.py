from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
S=Image.open("/root/.claude/uploads/9c604270-316e-5b2c-b8cd-3de373b077b3/311bc321-image.png").convert("RGB"); print(S.size)
P="/home/user/YouTube-/projects/lance-brauman/"
S.resize((1920,1080),Image.LANCZOS).save("yt_thumb.jpg",quality=93); S.save(P+"thumbnail_user.jpg",quality=94)
import cv2
a=np.asarray(S).copy(); m=np.zeros(a.shape[:2],np.uint8); m[125:455,560:764]=255
b=cv2.inpaint(a[:,:,::-1].copy(),m,9,cv2.INPAINT_TELEA)[:,:,::-1]
g=cv2.GaussianBlur(b,(0,0),22); mm=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.; mm[:,768:]=0
b=(b*(1-mm)+g*mm).astype("uint8")
x0,x1=684,1470; c=Image.fromarray(b).crop((x0,0,x1,941)); k=1080/c.width; c=c.resize((1080,round(941*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,3))
y0=1920-c.height; print(y0)
W=Image.new("RGB",(1080,1920)); top=c.crop((0,0,1080,40)).resize((1080,y0+200)).filter(ImageFilter.GaussianBlur(90)); W.paste(top,(0,0))
al=np.zeros((c.height,1080),np.float32)+1; al[:170]=np.linspace(0,1,170)[:,None]
W.paste(c,(0,y0),Image.fromarray((al*255).astype("uint8")))
v=np.asarray(W).astype(float); yy=np.arange(1920)[:,None,None]
v*=1-.80*np.clip((y0+190-yy)/300,0,1); v*=1-.5*np.clip((yy-1500)/420,0,1); W=Image.fromarray(v.clip(0,255).astype("uint8"))
F="/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf"
f=ImageFont.truetype(F,300); l,t,r,bt=f.getbbox("CRIMINAL"); f=ImageFont.truetype(F,int(300*940/(r-l))); l,t,r,bt=f.getbbox("CRIMINAL")
X=(1080-(r-l))//2-l; Y=300
sh=Image.new("RGBA",W.size); ImageDraw.Draw(sh).text((X+3,Y-t+8),"CRIMINAL",font=f,fill=(0,0,0,235)); sh=sh.filter(ImageFilter.GaussianBlur(16)); W.paste(sh,(0,0),sh)
d=ImageDraw.Draw(W); d.text((X,Y-t),"CRIMINAL",font=f,fill="white"); by=Y+bt-t
hx,hy=int((880-x0)*k),y0+18   # arrow down to the white cap
A=Image.new("RGBA",(2160,3840)); D=ImageDraw.Draw(A); s=np.array([hx-110,by+45.]);e=np.array([hx-22,hy+8.]); u=(e-s)/np.linalg.norm(e-s); n=np.array([-u[1],u[0]])
q=lambda p:tuple(p*2); h=e-u*42
D.polygon([q(s-n*2),q(h-n*8),q(h-n*24),q(e),q(h+n*24),q(h+n*8),q(s+n*2)],fill="white"); A=A.resize(W.size,Image.LANCZOS); W.paste(A,(0,0),A)
W.save("tt_cover.png"); W.save(P+"tiktok_cover.jpg",quality=94); W.resize((540,960)).save("cs/cov.png")
