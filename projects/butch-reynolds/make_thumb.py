"""Thumbnail v2 (user, 14 Dec 2026: no video stills, they're low quality). Real press photo of Butch Reynolds
with the relay baton (USATF Hall of Fame banner photo, 1920x960 print scan), house style from the channel's top
thumbnails: one big sharp face, heavy italic white line + giant red word with an underline swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/butch-reynolds"; F="/home/user/YouTube-/tools/fonts"
W,H=1280,720
im=Image.open(f"{P}/photos/usatf_hof.png").convert("RGB")          # 1920x960
im=im.crop((0,0,1707,960)).resize((W,H),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.08)
im=ImageEnhance.Sharpness(im).enhance(1.4)
# darken the left side for the type, keep the face bright
sh=Image.new("L",(W,H),0); d=ImageDraw.Draw(sh)
for x in range(W): d.line([(x,0),(x,H)],fill=int(170*max(0,1-x/620)))
im=Image.composite(Image.new("RGB",(W,H),(0,0,0)),im,sh)
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-300,-220,W+300,H+220),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
im=Image.composite(im,Image.new("RGB",(W,H),(0,0,0)),v)
WHITE=(255,255,255); RED=(232,30,30)
fnt=lambda s: ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf",s)
def txt(xy,s,f,fill,stroke=0):
    l=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((xy[0]+5,xy[1]+8),s,font=f,fill=(0,0,0,230))
    l=l.filter(ImageFilter.GaussianBlur(9)); im.paste(l,(0,0),l)
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
f1,f2=fnt(88),fnt(136)
print(f1.getlength("THEY NEVER"),f2.getlength("PAID HIM"))
txt((48,52),"THEY NEVER",f1,WHITE,2)
txt((40,140),"PAID HIM",f2,RED,3)
# red brush underline under PAID HIM
w=f2.getlength("PAID HIM"); u=Image.new("RGBA",(W,H),(0,0,0,0)); du=ImageDraw.Draw(u)
du.polygon([(56,316),(40+w-10,300),(40+w+6,312),(70,334)],fill=(255,255,255,255))
im.paste(u,(0,0),u)
im.save(f"{P}/thumbnail.jpg",quality=93); print("ok")
