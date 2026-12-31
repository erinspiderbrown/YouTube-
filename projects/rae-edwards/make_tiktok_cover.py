from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
s=Image.open("cs/ytthumb.jpg").convert("RGB")
c=s.crop((128,2,704,718)); k=1080/c.width
c=c.resize((1080,round(c.height*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,3))
y0=1920-c.height
# extend top with the photo's own background
top=c.crop((0,0,1080,60)).resize((1080,y0+160)).filter(ImageFilter.GaussianBlur(60))
refl=c.crop((0,0,1080,y0+160)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(110))
W=Image.new("RGB",(1080,1920)); W.paste(refl,(0,0))
W.paste(c,(0,y0))
# blend the seam on the background only (head starts ~10px below the edge)
a=np.asarray(W).astype(float)
side=np.asarray(W.filter(ImageFilter.GaussianBlur(45))).astype(float)
m=np.zeros((1920,1080)); yy=np.arange(1920)
m[:]=np.clip(1-np.abs(yy-y0)/130,0,1)[:,None]
x=np.arange(1080); hx0,hx1=(385-128)*k,(535-128)*k
keep=np.clip(np.maximum(hx0-x,x-hx1)/70,0,1)[None,:]
mm=np.where(yy[:,None]<y0,m,m*keep)[...,None]
a=a*(1-mm)+side*mm
g=np.clip((760-yy)/760,0,1)[:,None,None]; a*=1-.62*g
b=np.clip((yy-1500)/420,0,1)[:,None,None]; a*=1-.45*b
W=Image.fromarray(a.clip(0,255).astype("uint8"))
def line(t,w,y,col):
    f=ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf",400)
    l,tp,r,bt=f.getbbox(t); f=ImageFont.truetype(f.path,int(400*w/(r-l))); l,tp,r,bt=f.getbbox(t)
    X=(1080-(r-l))//2-l
    sh=Image.new("RGBA",W.size); ImageDraw.Draw(sh).text((X+4,y-tp+8),t,font=f,fill=(0,0,0,230))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); W.paste(sh,(0,0),sh)
    ImageDraw.Draw(W).text((X,y-tp),t,font=f,fill=col); return y+bt-tp
y=line("THIS IS",720,118,(255,255,255)); y=line("BAD",800,y+24,(244,14,10)); print(y,y0)
W.save("../output/RaeEdwards_tiktok_cover.png")
W.resize((540,960)).save("cs/cov.png")
