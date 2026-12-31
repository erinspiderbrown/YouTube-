from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np
im=Image.open("obj/ph_dark.png").convert("RGB").crop((86,140,1836,1080))   # drop the photo's own black frame
s=1080/940*1.02; im=im.resize((int(1750*s),int(940*s)),Image.LANCZOS)
W=Image.new("RGB",(1920,1080),(3,7,9)); x0=-410
a=np.ones((im.height,im.width),np.float32); r=260; a[:,-r:]=np.linspace(1,0,r); m=Image.fromarray((a*255).astype("uint8"))
W.paste(im,(x0,1080-im.height),m)
g=np.asarray(W).astype(np.float32)/255; g=np.clip(g**.88*1.08,0,1); W=Image.fromarray((g*255).astype("uint8"))   # lift the shadows on the face evenly
W=ImageEnhance.Color(W).enhance(1.08).filter(ImageFilter.UnsharpMask(3,70,2))
F="/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf"; d=ImageDraw.Draw(W)
def line(t,size,cx,y,c):
    f=ImageFont.truetype(F,size); b=d.textbbox((0,0),t,font=f); d.text((cx-(b[2]+b[0])/2,y-b[1]),t,font=f,fill=c); return b[3]-b[1]
cx=1440
y=170; y+=line("3 MARATHONS",112,cx,y,"white")+52; y+=line("3 WINS",190,cx,y,"white")+64; h=line("GONE",290,cx,y,(255,0,0)); y+=h+36
p=[(cx-300+600*t/600, y+26-26*np.sin(np.pi*t/600)) for t in range(601)]
for i,(px,py) in enumerate(p): w=9+5*np.sin(np.pi*i/600); d.ellipse((px-w,py-w,px+w,py+w),fill=(255,0,0))
W.save("thumbnail_b.jpg",quality=93); W.resize((336,189),Image.LANCZOS).save("prev/thumb_smallb.jpg")
