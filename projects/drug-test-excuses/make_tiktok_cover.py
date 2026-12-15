"""TikTok cover 1080x1920 from the thumbnail's real photo (Merritt 2012, Shankbone CC BY 3.0): face mid-frame,
the photo's own background blurred above and below, press wall knocked down like the thumbnail,
the thumbnail's text (white HE BLAMED / red A PILL + white swoosh) in the top third."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/drug-test-excuses"; F="/home/user/YouTube-/tools/fonts"
W,H=1080,1920
src=Image.open(f"{P}/photos/merritt_2012.jpg").convert("RGB")      # 1823x2279
src=ImageEnhance.Contrast(src).enhance(1.12); src=ImageEnhance.Sharpness(src).enhance(1.3)
a=np.asarray(src).astype(np.float32); mx=a.max(2); mn=a.min(2)
wall=((mx>105)&((mx-mn)<48)).astype(np.float32)
fm=Image.new("L",src.size,0); ImageDraw.Draw(fm).rectangle((620,620,1110,1170),fill=255); ImageDraw.Draw(fm).polygon([(660,1250),(1420,1250),(1480,2279),(500,2279)],fill=255)
wall*=1-np.asarray(fm.filter(ImageFilter.GaussianBlur(16))).astype(np.float32)/255
wm=Image.fromarray((wall*255).astype("uint8")).filter(ImageFilter.GaussianBlur(8))
wm=Image.fromarray(np.clip(np.asarray(wm).astype(np.float32)*1.35,0,255).astype("uint8"))
dark=ImageEnhance.Brightness(src.filter(ImageFilter.GaussianBlur(12))).enhance(0.22)
dark=Image.blend(dark,Image.new("RGB",src.size,(10,14,30)),0.35)
src=Image.composite(dark,src,wm)
s=W/src.width; ph=src.resize((W,round(src.height*s)),Image.LANCZOS)
top=500
bg=src.resize((round(src.width*H/src.height),H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
cx=bg.width//2; bg=bg.crop((cx-W//2,0,cx+W//2,H)) if bg.width>=W else bg.resize((W,H))
bg=ImageEnhance.Brightness(bg).enhance(0.4)
cv=bg.copy(); hh=ph.height; ys=np.arange(hh)[:,None]
al=np.clip(ys/240,0,1)*np.clip((hh-1-ys)/160,0,1)*np.ones((1,W))
cv.paste(ph,(0,top),Image.fromarray((al*255).astype(np.uint8)))
c=np.asarray(cv).astype(np.float32); yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None,:]
vig=1-0.3*(((xx-W/2)/(W/2))**2*0.6+((yy-H*0.55)/(H/2))**2*0.5)
c=np.clip(c*np.clip(vig,0.5,1)[...,None],0,255)
g=np.random.default_rng(1).normal(0,3.5,(H,W,1)); c=np.clip(c+g,0,255)
cv=Image.fromarray(c.astype(np.uint8))
fnt=lambda n: ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf",n)
def txt(s,f,y,fill):
    w=f.getlength(s); x=(W-w)/2
    l=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((x+6,y+10),s,font=f,fill=(0,0,0,230))
    l=l.filter(ImageFilter.GaussianBlur(12)); cv.paste(l,(0,0),l)
    ImageDraw.Draw(cv).text((x,y),s,font=f,fill=fill,stroke_width=3,stroke_fill=(0,0,0)); return w
txt("HE BLAMED",fnt(128),190,(255,255,255))
w=txt("A PILL",fnt(200),330,(232,30,30))
d=ImageDraw.Draw(cv); xl=(W-w)/2
d.polygon([(xl+16,592),(xl+w-6,574),(xl+w+10,588),(xl+30,612)],fill=(255,255,255))
cv.save(f"{P}/tiktok_cover.jpg",quality=94); print("ok")
