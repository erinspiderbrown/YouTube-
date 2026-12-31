from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
F='/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf'; W,H=1920,1080
p=Image.open('fr/c_1.5.png').convert('RGB'); k=1.12; p=p.resize((int(1080*k),int(1920*k)),Image.LANCZOS); a=np.asarray(p).astype(np.float32)[:H]
bg=np.median(a[40:500,5:120].reshape(-1,3),0); X0=W-a.shape[1]+90
c=np.ones((H,W,3),np.float32)*bg; w=min(a.shape[1],W-X0); 
al=np.clip(np.arange(w)/160,0,1)[None,:,None]
c[:,X0:X0+w]=c[:,X0:X0+w]*(1-al)+a[:,:w]*al
x=np.arange(W)[None,:]/W; yy=np.arange(H)[:,None]/H; q=x-.13*np.clip((yy-.6)/.3,0,1); g=np.interp(q,[0,.33,.42,.56,1],[.88,.84,.6,.04,0])[...,None]; c=c*(1-g)+np.array([10,2,22])*g
im=Image.fromarray(c.clip(0,255).astype(np.uint8)); T=[("HE'S NOT",70,170,250,'white'),("EVEN",70,360,250,'white'),("TRYING",60,570,268,(232,20,30))]
sh=Image.new('L',im.size,0); d=ImageDraw.Draw(sh)
fs=lambda t,s,m:next(ImageFont.truetype(F,z) for z in range(s,40,-2) if ImageFont.truetype(F,z).getlength(t)<=m)
T=[(t,x,y,fs(t,s,900),c_) for t,x,y,s,c_ in T]
for t,x_,y,f,_ in T: d.text((x_+6,y+12),t,font=f,fill=255,anchor='lt')
im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(16)))
d=ImageDraw.Draw(im); y=150
for t,x_,_,f,col in T:
    d.text((x_,y),t,font=f,fill=col,anchor='lt',stroke_width=5 if col!='white' else 0,stroke_fill='white'); b=f.getbbox(t,anchor='lt'); y+=b[3]+42
d.polygon([(70,y+30),(930,y-18),(900,y+12),(95,y+52)],fill=(232,20,30))
im.resize((1280,720),Image.LANCZOS).save('../output/Bronson_thumbnail.jpg',quality=94); im.save('fr/th.png')
