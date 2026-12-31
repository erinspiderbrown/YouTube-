"""TikTok cover 1080x1920 from the same real photo as the thumbnail (photos/usatf_hof.png): Butch's face mid-frame,
the photo's own background blurred above and below, the thumbnail's text (white THEY NEVER / red PAID HIM) in the top third."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/butch-reynolds"; F="/home/user/YouTube-/tools/fonts"
W,H=1080,1920
src=Image.open(f"{P}/photos/usatf_hof.png").convert("RGB")
src=ImageEnhance.Contrast(src).enhance(1.1); src=ImageEnhance.Color(src).enhance(1.06)
x0,x1=830,1730; sub=src.crop((x0,0,x1,960)); s=W/sub.width
sub=sub.resize((W,round(960*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
top=620
bg=src.resize((round(1920*H/960),H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
cx=round((x0+x1)/2*H/960); bg=bg.crop((cx-W//2,0,cx+W//2,H)); bg=ImageEnhance.Brightness(bg).enhance(0.45)
cv=bg.copy(); hh=sub.height; ys=np.arange(hh)[:,None]
a=np.clip(ys/220,0,1)*np.clip((hh-1-ys)/160,0,1)*np.ones((1,W))
cv.paste(sub,(0,top),Image.fromarray((a*255).astype(np.uint8)))
c=np.asarray(cv).astype(np.float32); yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None,:]
vig=1-0.3*(((xx-W/2)/(W/2))**2*0.6+((yy-H*0.55)/(H/2))**2*0.5)
c=np.clip(c*np.clip(vig,0.5,1)[...,None],0,255)
cv=Image.fromarray(c.astype(np.uint8))
fnt=lambda n: ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf",n)
def txt(s,f,y,fill):
    w=f.getlength(s); x=(W-w)/2
    l=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((x+6,y+10),s,font=f,fill=(0,0,0,230))
    l=l.filter(ImageFilter.GaussianBlur(12)); cv.paste(l,(0,0),l)
    ImageDraw.Draw(cv).text((x,y),s,font=f,fill=fill,stroke_width=3,stroke_fill=(0,0,0)); return w
txt("THEY NEVER",fnt(128),210,(255,255,255))
w=txt("PAID HIM",fnt(176),360,(232,30,30))
d=ImageDraw.Draw(cv); xl=(W-w)/2
d.polygon([(xl+16,592),(xl+w-6,574),(xl+w+10,588),(xl+30,612)],fill=(255,255,255))
cv.save(f"{P}/tiktok_cover.jpg",quality=94); print("ok")
