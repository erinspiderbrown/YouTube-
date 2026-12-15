"""Thumbnail v2 (user 15 Dec 2026: cutout composites look AI and unprofessional).
One real, untouched race photo: LaShawn Merritt at the 2016 US Olympic Trials (jenaragon94, CC BY 2.0,
'2016 US Olympic Track and Field Trials 2397'). Light grade only, darker left side for the text,
big cream condensed type (Bebas Neue) with a soft shadow, the look of the channel's best-CTR thumbnails."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/drug-test-excuses"; F="/home/user/YouTube-/tools/fonts"
W,H=1920,1080
src=Image.open(f"{P}/photos/thumb/trials2463.jpg").convert("RGB")      # 3888x2592
im=src.crop((260,120,2080,1144)).resize((W,H),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Color(im).enhance(1.05)
a=np.asarray(im).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
left=np.clip(1-(xx-150)/850,0,1)**1.3*0.55                   # darken left for the type
vig=0.22*(((xx-W*0.62)/(W*0.75))**2+((yy-H*0.45)/(H*0.85))**2)
a=a*(1-np.clip(left+vig,0,0.7))[...,None]
im=Image.fromarray(a.clip(0,255).astype(np.uint8))
CREAM=(246,236,214)
def line(s,size,y,fill=CREAM,x=80):
    f=ImageFont.truetype(f"{F}/BebasNeue-Regular.ttf",size)
    l=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((x+4,y+10),s,font=f,fill=(0,0,0,210))
    l=l.filter(ImageFilter.GaussianBlur(14)); im.paste(l,(0,0),l)
    ImageDraw.Draw(im).text((x,y),s,font=f,fill=fill)
line("HE BLAMED",250,150)
line("A PILL",380,365,(255,214,64))
im.save(f"{P}/thumbnail_HD.jpg",quality=95,subsampling=0)
im.resize((1280,720),Image.LANCZOS).save(f"{P}/thumbnail.jpg",quality=94,subsampling=0)
print("ok")
