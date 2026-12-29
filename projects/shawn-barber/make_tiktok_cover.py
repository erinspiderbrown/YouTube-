"""TikTok cover: the thumbnail's real photo at full res, own background extended up."""
from PIL import Image,ImageFilter,ImageDraw,ImageFont,ImageEnhance
import numpy as np
S="/tmp/claude-0/s/851109951036/scratchpad/sb/"
im=Image.open(S+"photos/wk.jpg").convert("RGB").crop((420,0,1160,1050)); k=1080/im.width
p=im.resize((1080,int(im.height*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)); y0=1920-p.height; print(y0)
W=Image.new("RGB",(1080,1920)); W.paste(p.crop((0,0,1080,30)).resize((1080,y0+160)).filter(ImageFilter.GaussianBlur(60)),(0,0))
a=np.ones((p.height,1080),np.float32); a[:130]=np.linspace(0,1,130)[:,None]; W.paste(p,(0,y0),Image.fromarray((a*255).astype("uint8")))
W=ImageEnhance.Brightness(W).enhance(1.12); v=np.asarray(W).astype(float); yy=np.arange(1920)[:,None,None]
v*=1-.82*np.clip((y0+190-yy)/330,0,1); v*=1-.5*np.clip((yy-1500)/420,0,1); W=Image.fromarray(v.clip(0,255).astype("uint8"))
F="../../tools/fonts/LibreFranklin-ExtraBold.ttf"; y=150
for t,w,c in (("TESTED POSITIVE",760,(255,255,255)),("COCAINE",940,(226,16,28)),("HE BLAMED A KISS",820,(255,255,255))):
    f=ImageFont.truetype(F,300); b=f.getbbox(t); f=ImageFont.truetype(F,int(300*w/(b[2]-b[0]+.21*(b[3]-b[1])))); b=f.getbbox(t); h=b[3]-b[1]
    L=Image.new("L",(b[2]-b[0]+20,h+20)); ImageDraw.Draw(L).text((10-b[0],10-b[1]),t,font=f,fill=255); L=L.transform((int(L.width+.21*L.height),L.height),Image.AFFINE,(1,.21,-.21*L.height,0,1,0),Image.BICUBIC)
    z=Image.new("L",W.size); z.paste(L,((1080-L.width)//2,y)); W.paste((0,0,0),(0,0),z.filter(ImageFilter.GaussianBlur(12))); W.paste(c,(0,0),z); y+=h+36
W.save("tiktok_cover.jpg",quality=94); W.resize((540,960)).save(S+"th/cov.png")
