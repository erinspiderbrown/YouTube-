"""Prepare source clips: name objects (slow push-ins on the real-object photos), smoothed animation, closing beach cutaway, subtitle word files."""
import json,subprocess,glob,os,sys,collections
from concurrent.futures import ThreadPoolExecutor
CS="/tmp/claude-0/s/851109951036/scratchpad/suzy"; S=f"{CS}/src"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
X=["-r",24,"-c:v","libx264","-crf",15,"-preset","fast","-pix_fmt","yuv420p","-an"]
def obj(n,x,y,w,D=14,z=.10,fx=.5,fy=.5):
    h=round(w*804/1920); y=min(y,720-h); N=D*24; k=f"(1+{z}*(1-pow(1-n/{N},1.6)))"
    run("-loop",1,"-framerate",24,"-t",D,"-i",f"{CS}/obj/{n}.png","-vf",
        f"crop={w}:{h}:{x}:{y},scale='trunc(3840*{k}/2)*2':-2:eval=frame:flags=lanczos,crop=3840:1608:(iw-3840)*{fx}:(ih-1608)*{fy},scale=1920:804:flags=area,pad=1920:1080:0:138:black,setsar=1",*X,f"{S}/obj_{n}.mp4")
def anim(n,a,b,k): run("-ss",a,"-t",b-a,"-i",f"{S}/{n}.mp4","-vf",f"setpts={k}*(PTS-STARTPTS),minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080",*X,f"{S}/{n}_s.mp4")
def end():
    run("-ss",279.9,"-t",15.6,"-i",f"{S}/wisc3000.mp4","-ss",176.5,"-t",2.6,"-i",f"{S}/sinow.mp4","-ss",73.2,"-t",3.6,"-i",f"{S}/wisc3000.mp4","-filter_complex",
     "[0:v]fps=24,scale=1280:720,setsar=1,format=yuv420p[a];[1:v]setpts=2.1*(PTS-STARTPTS),fps=24,scale=1280:720,setsar=1,format=yuv420p[b];[2:v]setpts=1.8*(PTS-STARTPTS),fps=24,scale=1280:720,setsar=1,format=yuv420p[c];[a][b][c]concat=n=3:v=1[v]","-map","[v]",*X,f"{S}/end_mix.mp4")
J=[lambda:obj("favor",0,60,1280),lambda:obj("hamilton",0,60,1280),lambda:obj("kelly",230,410,740),lambda:obj("suzy",130,184,1150,24,.09),lambda:anim("anim_race",0,4.45,2),lambda:anim("anim_down",0,9.9,1.5),end]
if "words" not in sys.argv and "end" not in sys.argv:
    with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(j) for j in J]]
if "end" in sys.argv: end()
D=collections.defaultdict(list)
for f in glob.glob(f"{CS}/tx/r_*.json"):
    src,off=os.path.basename(f)[2:-5].rsplit("_",1); D[src].append((int(off),json.load(open(f))))
for src,v in D.items():
    out=[]; last=-1
    for off,d in sorted(v,key=lambda x:x[0]):
        for s in d:
            w=[dict(w=x["w"],s=x["s"],e=x["e"]) for x in s["words"] if x["s"]>=last-.01]
            if w: out.append(dict(words=w)); last=w[-1]["e"]
    json.dump(out,open(f"{S}/{src}_words.json","w"))
print("prep ok",sorted(D))
