"""Slow push-ins on the object photos made for this story (2.39 safe) and links for the footage."""
import subprocess,sys,json,os,glob
from concurrent.futures import ThreadPoolExecutor
CS="/tmp/claude-0/s/851109951036/scratchpad/bu"; S=f"{CS}/src"
def obj(n,png,x,y,w,D=14,z=.10,fx=.5,fy=.5):
    h=round(w*804/1920); y=min(y,720-h); N=D*24; k=f"(1+{z}*(1-pow(1-n/{N},1.6)))"
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","24","-t",str(D),"-i",f"{CS}/obj/{png}.png","-vf",
      f"scale=1280:720:flags=lanczos,crop={w}:{h}:{x}:{y},scale='trunc(3840*{k}/2)*2':-2:eval=frame:flags=lanczos,crop=3840:1608:(iw-3840)*{fx}:(ih-1608)*{fy},scale=1920:804:flags=area,pad=1920:1080:0:138:black,setsar=1",
      "-r","24","-c:v","libx264","-crf","15","-preset","fast","-pix_fmt","yuv420p","-an",f"{S}/obj_{n}.mp4"],check=True); print(n,flush=True)
J=[("asterisk","asterisk",200,236,720,16,.14,.55,.45),("bibs","bibs",0,40,1280,16,.10,.5,.4),("boarding","boarding",0,184,1280,16,.12,.35,.4),
 ("clock_a","clock_a",0,60,1280,16,.16,.88,.2),("clock_b","clock_b",0,60,1280,16,.16,.8,.2),("flatgym","flatgym",0,184,1280,18,.12,.15,.7),
 ("flipcards","flipcards",0,130,1280,20,.08,.5,.5),("lab","lab",0,120,1280,18,.12,.5,.6),("lapcounter","lapcounter",0,184,1280,16,.14,.35,.6),
 ("layers","layers",0,140,1280,18,.10,.5,.5),("napkin","napkin",120,130,1000,16,.10,.5,.3),("notebook","notebook",200,120,1060,18,.10,.5,.4),
 ("ticketpunch","ticketpunch",0,184,1280,16,.12,.6,.7),("windgauge","windgauge",0,60,1280,16,.14,.35,.35)]
if __name__=="__main__":
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda j:obj(*j),J))
    for d in glob.glob(f"{CS}/clips/*/"):
        n=os.path.basename(d[:-1]); m=f"{d}{n}.mp4"
        if os.path.exists(m) and not os.path.exists(f"{S}/{n}.mp4"): os.link(m,f"{S}/{n}.mp4")
        if os.path.exists(f"{d}tx.json"): json.dump(json.load(open(f"{d}tx.json")),open(f"{S}/{n}_words.json","w"))
