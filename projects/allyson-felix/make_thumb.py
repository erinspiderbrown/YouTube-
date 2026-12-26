"""Thumbnail: real 2021 race photo (jenaragon94, CC BY 2.0, Commons), athlete right, dark left side, 3 heavy italic lines, one red word."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
SRC,OUT=sys.argv[1:3]; W,H=1920,1080; F="/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
im=Image.open(SRC).convert("RGB"); k=im.width/667
x0,y0,w=138,300,322; im=im.crop((int(x0*k),int(y0*k),int((x0+w)*k),int((y0+w*9/16)*k))).resize((W,H),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(3,35,2)); im=ImageEnhance.Contrast(im).enhance(1.1); im=ImageEnhance.Color(im).enhance(1.05)
m=Image.new("L",(W,1)); m.putdata([int(255*min(1,max(0,(1080-x)/400))*.95) for x in range(W)]); im=Image.composite(Image.new("RGB",(W,H),(6,7,10)),im,m.resize((W,H)))
def t(x,y,s,sz,c):
    f=ImageFont.truetype(F,sz); l=Image.new("RGBA",(W,H)); ImageDraw.Draw(l).text((x+6,y+10),s,font=f,fill=(0,0,0,240)); l=l.filter(ImageFilter.GaussianBlur(12)); im.paste(l,(0,0),l); ImageDraw.Draw(im).text((x,y),s,font=f,fill=c); return f.getlength(s)
t(80,150,"WHOSE SPOT",128,(255,255,255)); t(80,305,"IS SHE",190,(255,255,255)); n=t(70,500,"TAKING?",182,(235,20,24))
ImageDraw.Draw(im).polygon([(92,752),(70+n-20,724),(70+n,738),(108,782)],fill=(235,20,24)); im.save(OUT,quality=95)
