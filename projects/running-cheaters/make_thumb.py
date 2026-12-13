"""Thumbnail: Rosie Ruiz in the laurel wreath (HBO 1985 frame, 1980 finish), big cream condensed words, clean house style."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/running-cheaters"; F="/home/user/YouTube-/tools/fonts"
O="/tmp/claude-0/s/851109951036/scratchpad/rc/thumb"
subprocess.run(["ffmpeg","-v","error","-y","-ss","110.0","-i",f"{P}/footage/ruiz_notsogreat_1985.mp4","-frames:v","1",f"{O}/src.png"],check=True)
im=Image.open(f"{O}/src.png").convert("RGB")           # 1920x1080
im=im.crop((150,40,150+1920*0.9,40+1080*0.9)).resize((1280,720),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.08); im=ImageEnhance.Sharpness(im).enhance(1.6)
W,H=im.size
# shift subject right: pad left with darkened mirror of the frame
can=Image.new("RGB",(W,H)); can.paste(im,(200,0))
left=im.crop((0,0,200,H)).transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(18)); can.paste(left,(0,0))
# left-side dark gradient for text + vignette
g=Image.new("L",(W,H)); d=ImageDraw.Draw(g)
for x in range(W): d.line([(x,0),(x,H)],fill=int(max(0,235*(1-x/(W*0.62)))))
can=Image.composite(Image.new("RGB",(W,H),(8,8,12)),can,g)
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-200,-160,W+200,H+160),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
can=Image.composite(can,Image.new("RGB",(W,H),(0,0,0)),v)
dr=ImageDraw.Draw(can); CREAM=(246,234,206); RED=(228,40,36)
f1=ImageFont.truetype(f"{F}/BebasNeue-Regular.ttf",190); f2=ImageFont.truetype(f"{F}/BebasNeue-Regular.ttf",250)
def txt(xy,s,f,fill):
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+6,xy[1]+8),s,font=f,fill=(0,0,0,200))
    can.paste(sh.filter(ImageFilter.GaussianBlur(10)),(0,0),sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(can).text(xy,s,font=f,fill=fill)
txt((48,150),"SHE NEVER",f1,CREAM)
txt((44,300),"RAN IT.",f2,RED)
can.save(f"{P}/thumbnail.jpg",quality=92)
print("ok")
