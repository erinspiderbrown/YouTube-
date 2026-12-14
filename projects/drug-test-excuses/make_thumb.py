"""Thumbnail: real red-carpet photo of LaShawn Merritt (Shankbone, CC BY 3.0), face big on the right,
house style: white Montserrat Black Italic line + giant red word with a white swoosh, top-left."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/drug-test-excuses"; F="/home/user/YouTube-/tools/fonts"
W,H=1280,720
src=Image.open(f"{P}/photos/merritt_2012.jpg").convert("RGB")      # 1823x2279
ph=src.crop((0,60,1823,1460)).resize((938,720),Image.LANCZOS)
ph=ImageEnhance.Contrast(ph).enhance(1.12); ph=ImageEnhance.Sharpness(ph).enhance(1.3)
bg=src.crop((0,0,600,900)).resize((W,H)).filter(ImageFilter.GaussianBlur(40))
bg=ImageEnhance.Brightness(bg).enhance(0.35)
# knock down the bright press wall (bright, low-saturation pixels), not the face
import numpy as np
a=np.asarray(ph).astype(np.float32); mx=a.max(2); mn=a.min(2)
wall=((mx>105)&((mx-mn)<48)).astype(np.float32)
fm=Image.new("L",ph.size,0); ImageDraw.Draw(fm).rectangle((330,300,560,560),fill=255)
wall*= 1-np.asarray(fm.filter(ImageFilter.GaussianBlur(8))).astype(np.float32)/255   # keep the face/teeth
wm=Image.fromarray((wall*255).astype("uint8")).filter(ImageFilter.GaussianBlur(7))
dark=ImageEnhance.Brightness(ph.filter(ImageFilter.GaussianBlur(6))).enhance(0.22)
dark=Image.blend(dark,Image.new("RGB",ph.size,(10,14,30)),0.35)
ph=Image.composite(dark,ph,wm)
im=bg.copy()
m=Image.new("L",ph.size,255); dm=ImageDraw.Draw(m)
for x in range(260): dm.line([(x,0),(x,H)],fill=int(255*x/260))
im.paste(ph,(W-938,0),m)
sh=Image.new("L",(W,H),0); d=ImageDraw.Draw(sh)
for x in range(W): d.line([(x,0),(x,H)],fill=int(190*max(0,1-x/700)))
im=Image.composite(Image.new("RGB",(W,H),(8,10,20)),im,sh)
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-300,-220,W+300,H+220),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
im=Image.composite(im,Image.new("RGB",(W,H),(0,0,0)),v)
WHITE=(255,255,255); RED=(232,30,30)
fnt=lambda s: ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf",s)
def txt(xy,s,f,fill,stroke=0):
    l=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((xy[0]+5,xy[1]+8),s,font=f,fill=(0,0,0,230))
    l=l.filter(ImageFilter.GaussianBlur(9)); im.paste(l,(0,0),l)
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
f1,f2=fnt(84),fnt(150)
txt((48,70),"HE BLAMED",f1,WHITE,2)
txt((40,160),"A PILL",f2,RED,3)
w=f2.getlength("A PILL"); u=Image.new("RGBA",(W,H),(0,0,0,255*0)); du=ImageDraw.Draw(u)
du.polygon([(56,350),(40+w-10,334),(40+w+6,346),(70,368)],fill=(255,255,255,255))
im.paste(u,(0,0),u)
im.save(f"{P}/thumbnail.jpg",quality=93); print("ok")
