"""Thumbnail: real 2003 race photo of Suzy Favor Hamilton (shown on SI Now), dark clean side, 3 heavy italic white lines with one red word."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
SRC,OUT=sys.argv[1:3]; W,H=1920,1080; F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
im=Image.open(SRC).convert("RGB"); w,h=im.size; k=w/1280
im=im.crop((int(262*k),int(0*k),int(1092*k),int(467*k))).resize((W,H),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(4,45,2)); im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.08)
m=Image.new("L",(W,1)); m.putdata([int(255*min(1,max(0,(1010-x)/420))*.93) for x in range(W)]); im=Image.composite(Image.new("RGB",(W,H),(5,8,9)),im,m.resize((W,H)))
def t(x,y,s,sz,c):
    f=ImageFont.truetype(F,sz); l=Image.new("RGBA",(W,H)); ImageDraw.Draw(l).text((x+6,y+10),s,font=f,fill=(0,0,0,240)); l=l.filter(ImageFilter.GaussianBlur(12)); im.paste(l,(0,0),l); ImageDraw.Draw(im).text((x,y),s,font=f,fill=c); return f.getlength(s)
t(90,120,"SHE LIVED",146,(255,255,255)); t(90,290,"A DOUBLE",158,(255,255,255)); n=t(78,440,"LIFE",345,(235,20,24))
ImageDraw.Draw(im).polygon([(100,866),(90+n-20,838),(90+n,852),(116,896)],fill=(235,20,24)); im.save(OUT,quality=95)
