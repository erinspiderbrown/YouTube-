"""Barber thumbnail: real photo (Commons WK040044, CC BY 2.0), own background extended left, heavy italic text."""
import sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
S="/tmp/claude-0/s/851109951036/scratchpad/sb/"; W,H=1920,1080
im=Image.open(S+"photos/wk.jpg").convert("RGB"); k=1.30
p=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); p=p.filter(ImageFilter.UnsharpMask(1.4,60,2))
x0=W-p.width+80; y0=-60; c=Image.new("RGB",(W,H))
m=p.crop((0,0,170,p.height)).transpose(Image.FLIP_LEFT_RIGHT)
edge=p.crop((0,0,60,p.height)).resize((x0+80,p.height)).filter(ImageFilter.GaussianBlur(18))
c.paste(edge,(0,y0)); a=Image.new("L",p.size,255); d=ImageDraw.Draw(a)
for i in range(70): d.line([(i,0),(i,p.height)],fill=int(255*i/70))
c.paste(p,(x0,y0),a); c=ImageEnhance.Contrast(ImageEnhance.Brightness(c).enhance(1.18)).enhance(1.05)
g=Image.new("L",(W,1))
for x in range(W): g.putpixel((x,0),int(235*max(0,min(1,1-(x-620)/620))+0))
c=Image.composite(Image.new("RGB",(W,H),(7,9,16)),c,g.resize((W,H)))
f=sys.argv[1]
def line(t,y,w,col):
    s=400; F=ImageFont.truetype(f,s); b=F.getbbox(t); s=int(s*w/(b[2]-b[0]+.21*(b[3]-b[1]))); F=ImageFont.truetype(f,s); b=F.getbbox(t); h=b[3]-b[1]
    L=Image.new("L",(b[2]-b[0]+20,h+20)); ImageDraw.Draw(L).text((10-b[0],10-b[1]),t,font=F,fill=255)
    sh=.21; ow=int(L.width+sh*L.height); L=L.transform((ow,L.height),Image.AFFINE,(1,sh,-sh*L.height,0,1,0),Image.BICUBIC)
    z=Image.new("L",(W,H)); z.paste(L,(50,y)); 
    c.paste((0,0,0),(0,0),z.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,int(v*1.2)))); c.paste(col,(0,0),z); return y+h+34
y=line("TESTED POSITIVE",230,800,(255,255,255)); y=line("COCAINE",y,980,(226,16,28)); y=line("HE BLAMED A KISS",y,860,(255,255,255))
d=ImageDraw.Draw(c); d.polygon([(60,y+22),(900,y-6),(905,y+4),(70,y+44)],fill=(226,16,28))
c.save(S+"th/thumb.jpg",quality=95); c.save("thumb_barber.jpg",quality=94)
