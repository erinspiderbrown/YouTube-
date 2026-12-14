"""Thumbnail: Butch Reynolds at the finish in Zurich, Aug 17 1988 (teammates lifting his arm), the $27,356,008
judgment struck in red, one big cream word. Clean house style: one sharp real photo, big condensed type."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P="/home/user/YouTube-/projects/butch-reynolds"; F="/home/user/YouTube-/tools/fonts"
O="/tmp/claude-0/s/851109951036/scratchpad/br/thumb"
subprocess.run(["ffmpeg","-v","error","-y","-ss","155.0","-i",f"{P}/footage/br_zurich88_wr.mp4","-frames:v","1",f"{O}/src.png"],check=True)
im=Image.open(f"{O}/src.png").convert("RGB")            # 640x480
ph=im.crop((150,20,570,470)).resize((700,750),Image.LANCZOS).crop((0,10,700,732))
ph=ImageEnhance.Contrast(ph).enhance(1.15); ph=ImageEnhance.Color(ph).enhance(1.1); ph=ImageEnhance.Sharpness(ph).enhance(1.8)
W,H=1280,720; can=Image.new("RGB",(W,H),(10,12,17)); can.paste(ph,(W-700,0))
m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m)
for x in range(W): d.line([(x,0),(x,H)],fill=int(max(0,min(255,255*(1-(x-(W-700))/260)))) if x>W-700 else 255)
can=Image.composite(Image.new("RGB",(W,H),(10,12,17)),can,m)
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-260,-200,W+260,H+200),fill=255); v=v.filter(ImageFilter.GaussianBlur(110))
can=Image.composite(can,Image.new("RGB",(W,H),(0,0,0)),v)
CREAM=(246,234,206); RED=(214,44,36)
fb=lambda s: ImageFont.truetype(f"{F}/BebasNeue-Regular.ttf",s)
def txt(xy,s,f,fill):
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+6,xy[1]+8),s,font=f,fill=(0,0,0,210))
    sh=sh.filter(ImageFilter.GaussianBlur(10)); can.paste(sh,(0,0),sh); ImageDraw.Draw(can).text(xy,s,font=f,fill=fill)
txt((56,120),"$27,356,008",fb(150),CREAM)
dr=ImageDraw.Draw(can); w=fb(150).getlength("$27,356,008")
dr.line([(44,250),(56+w+14,170)],fill=RED,width=16)
txt((50,300),"STOLEN?",fb(270),RED)
can.save(f"{P}/thumbnail.jpg",quality=92); print("ok")
