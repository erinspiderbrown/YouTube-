"""Prepare source clips: slow push-ins on the object photos (made for this story), 2.39 safe."""
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
CS="/tmp/claude-0/s/851109951036/scratchpad/neal"; S=f"{CS}/src"
def obj(n,png,x,y,w,D=14,z=.10,fx=.5,fy=.5):
    h=round(w*804/1920); y=min(y,720-h); N=D*24; k=f"(1+{z}*(1-pow(1-n/{N},1.6)))"
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","24","-t",str(D),"-i",f"{CS}/obj/{png}.png","-vf",
      f"crop={w}:{h}:{x}:{y},scale='trunc(3840*{k}/2)*2':-2:eval=frame:flags=lanczos,crop=3840:1608:(iw-3840)*{fx}:(ih-1608)*{fy},scale=1920:804:flags=area,pad=1920:1080:0:138:black,setsar=1",
      "-r","24","-c:v","libx264","-crf","15","-preset","fast","-pix_fmt","yuv420p","-an",f"{S}/obj_{n}.mp4"],check=True); print(n,flush=True)
J=[("archive","archive",0,60,1280,20,.12,.55,.4),("crt","crt",0,50,1280,20,.14,.75,.4),("fieldday","fieldday",0,184,1280,16,.12,.2,.8),
 ("folder","folder",0,150,1280,20,.12,.8,.3),("indoor","indoor",0,120,1280,16,.12,.5,.7),("jacket","jacket",240,110,1040,20,.10,.6,.3),
 ("lockers","lockers",330,90,950,20,.10,.6,.3),("phone","phone",0,0,1280,20,.12,.1,.4),("board","recordboard",0,150,1280,16,.08,.5,.5),
 ("board100","recordboard",160,140,800,16,.10,.7,.4),("samples","samples",0,170,1280,16,.10,.5,.5),("sandpit","sandpit",0,184,1280,16,.12,.9,.6),
 ("scale","scale",0,60,1280,16,.12,.45,.5),("thirtyfive","thirtyfive",0,184,1280,16,.12,.4,.8),("watches","watches",60,150,1160,20,.08,.5,.5)]
with ThreadPoolExecutor(2) as ex: list(ex.map(lambda j:obj(*j),J))
