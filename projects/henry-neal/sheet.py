"""Contact sheet of every planned shot: start and end frame, with its time, before rendering."""
import subprocess,sys,hn_build as M
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw; import io
sh,_,E=M.TL(); it=[]
for i,(s,t1) in enumerate(sh):
    if s["src"].startswith("obj_") : continue
    d=(t1-s["T"])*s.get("slow",1); src=s.get("vsrc") or s["src"]; ss=s.get("vss",s["ss"]) if s.get("vsrc") else s["ss"]
    for u in (.15,max(.2,d-.15)): it.append((i,src,ss+u,s.get("crop") or M.CROPS.get(src,"")))
def g(a):
    i,src,t,c=a; b=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",f"{M.REAL}/{src}.mp4","-frames:v","1","-vf",(c+"," if c else "")+"scale=240:135","-f","image2pipe","-vcodec","png","-"],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert("RGB") if b else Image.new("RGB",(240,135)); ImageDraw.Draw(im).text((3,2),f"{i} {src} {t:.1f}",fill=(255,255,0)); return im
with ThreadPoolExecutor(4) as ex: ims=list(ex.map(g,it))
n=len(ims); per=72
for p in range(0,n,per):
    S=Image.new("RGB",(1920,135*9))
    for k,im in enumerate(ims[p:p+per]): S.paste(im,(k%8*240,k//8*135))
    S.save(f"{M.CS}/sheet{p//per}.jpg",quality=85)
print(n)
