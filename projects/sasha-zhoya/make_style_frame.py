import sys; sys.path.insert(0,"/home/user/YouTube-/projects/sasha-zhoya")
from sz_look import *
S="/tmp/claude-0/s/851109951036/scratchpad/sz/sf/"; W,H=1920,1080
def load(n): return grade(Image.open(S+n).convert("RGB").resize((W,H),Image.LANCZOS))
# A: chapter card
bg=load("wa_14.9.png").filter(ImageFilter.GaussianBlur(18)); bg=ImageEnhance.Brightness(bg).enhance(0.32)
A=Image.blend(bg,Image.new("RGB",(W,H),INK),0.45); d=ImageDraw.Draw(A)
d.text((160,330),"04",font=mono(40,500),fill=MINT)
d.text((160,390),"the race that",font=syne(96,700),fill=CHALK)
d.text((160,500),"changed everything",font=syne(96,800),fill=CHALK)
d.text((164,690),"WORLD U20 CHAMPIONSHIPS · AUGUST 2021",font=mono(24,500),fill=DIM)
rail(d,W,H,3,3)
# B: stat + hurdle drawing
B=vignette(load("wa_20.9.png"),0.6); ov=Image.new("RGBA",(W,H)); o=ImageDraw.Draw(ov)
o.rectangle([0,0,760,H],fill=INK+(205,)); B=Image.alpha_composite(B.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(B)
d.text((110,170),"110M HURDLES · U20 FINAL",font=mono(24,500),fill=MINT)
d.text((100,210),"12.72",font=syne(230,800),fill=CHALK)
d.text((112,470),"world U20 record · +1.0 m/s",font=mono(26,500),fill=DIM)
bx,by=130,830
for i,(hcm,lab,col) in enumerate([(99.0,"JUNIOR 99.0 CM",MINT),(106.7,"SENIOR 106.7 CM",CHALK)]):
    x=bx+i*290; hh=int(hcm*2.0); gate(d,x,by-hh,int(hh*1.1),hh,col,4)
    xx=x+int(hh*1.1)+18; d.line([xx,by,xx,by-hh],fill=col,width=1); d.line([xx-8,by-hh,xx+8,by-hh],fill=col,width=1)
    d.text((x,by+22),lab,font=mono(20,500),fill=col)
d.line([100,by,700,by],fill=(90,100,120),width=1)
d.text((110,by+70),"+7.7 cm higher. Same 10 barriers.",font=mono(20,500),fill=DIM)
d.text((W-560,H-46),"Footage: World Athletics",font=mono(16,300),fill=(200,200,200))
# C: interview + lower third + quote
C=vignette(load("int.png"),0.5); d=ImageDraw.Draw(C)
ov=Image.new("RGBA",(W,H)); o=ImageDraw.Draw(ov); 
for i in range(420): o.line([0,H-420+i,W,H-420+i],fill=INK+(int(245*(i/420)**1.1),))
C=Image.alpha_composite(C.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(C)
gate(d,120,H-262,26,17,MINT,2,fill=MINT)
d.text((162,H-272),"sasha zhoya",font=syne(46,700),fill=CHALK)
d.text((164,H-212),"WORLD U20 CHAMPION · AUG 21, 2021",font=mono(20,500),fill=DIM)
q="“The hurdles go up seven centimetres. It's going to be a lot of work.”"
d.text((164,H-152),q,font=serif(52),fill=CHALK)
d.text((W-470,60),"Interview: Making Of Champs",font=mono(16,300),fill=(210,210,210))
# D: tracked label on pole vault still
D=vignette(grade(Image.open(S+"pv.png").convert("RGB").crop((240,0,1680,810)).resize((W,H),Image.LANCZOS)),0.5); d=ImageDraw.Draw(D)
px,py=1110,560
d.ellipse([px-8,py-8,px+8,py+8],outline=MINT,width=3); d.line([px+8,py-8,px+190,py-190],fill=MINT,width=2); d.line([px+190,py-190,px+520,py-190],fill=MINT,width=2)
d.text((px+200,py-292),"5.56",font=syne(96,800),fill=CHALK); d.text((px+202,py-174),"POLE VAULT · AGE 16 · APRIL 1, 2019",font=mono(20,500),fill=CHALK)
d.text((px+202,py-146),"world U18 best at the time",font=mono(18,400),fill=MINT)
d.text((W-500,H-46),"Footage: Vic Pascoe (YouTube)",font=mono(16,300),fill=(220,220,220))
rail(d,W,H,1,1)
# grid
G=Image.new("RGB",(W,H),(0,0,0))
for i,im in enumerate([A,B,C,D]): G.paste(im.resize((W//2,H//2),Image.LANCZOS),((i%2)*W//2,(i//2)*H//2))
G.save("/home/user/YouTube-/projects/sasha-zhoya/style_frames.jpg",quality=92)
for n,im in zip("ABCD",[A,B,C,D]): im.save(S+f"frame_{n}.jpg",quality=92)
