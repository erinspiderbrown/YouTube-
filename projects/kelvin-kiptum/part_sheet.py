import sys,glob,subprocess
from PIL import Image,ImageDraw
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
F=[f"render/shots/{i:04d}.mp4" for i in range(a,b) if glob.glob(f"render/shots/{i:04d}.mp4.key")]
im=Image.new("RGB",(1920,((len(F)+3)//4)*290)); d=ImageDraw.Draw(im)
for j,f in enumerate(F):
    t=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    p=f"prev/fin/{f[-8:-4]}.jpg"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t*.6),"-i",f,"-frames:v","1","-vf","scale=480:-1",p])
    im.paste(Image.open(p),(j%4*480,j//4*290+20)); d.text((j%4*480+4,j//4*290+4),f[-8:-4],fill="yellow")
im.save(o,quality=85)
