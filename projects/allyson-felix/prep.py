"""Prepare source clips: slow push-ins on the object photos, still photos, recut soundbite pictures, subtitle word files."""
import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
CS="/tmp/claude-0/s/851109951036/scratchpad/af"; S=f"{CS}/src"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
X=["-r",24,"-c:v","libx264","-crf",15,"-preset","fast","-pix_fmt","yuv420p"]
def obj(n,x,y,w,D=14,z=.10,fx=.5,fy=.5):
    h=round(w*804/1920); y=min(y,720-h); N=D*24; k=f"(1+{z}*(1-pow(1-n/{N},1.6)))"
    run("-loop",1,"-framerate",24,"-t",D,"-i",f"{CS}/obj/{n}.png","-vf",
        f"crop={w}:{h}:{x}:{y},scale='trunc(3840*{k}/2)*2':-2:eval=frame:flags=lanczos,crop=3840:1608:(iw-3840)*{fx}:(ih-1608)*{fy},scale=1920:804:flags=area,pad=1920:1080:0:138:black,setsar=1",*X,"-an",f"{S}/obj_{n}.mp4")
def ph(n,f,crop): run("-loop",1,"-framerate",24,"-t",14,"-i",f"{CS}/photos/{f}","-vf",f"crop={crop},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1",*X,"-an",f"{S}/ph_{n}.mp4")
G="fps=24,setsar=1,format=yuv420p"
FULL="scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,"
def tog():   # her couch interview: cut away the coloured side panels, stay on Allyson
    run("-ss",231.5,"-t",15,"-i",f"{S}/togethxr.mp4","-filter_complex",
     f"[0:v]split[a][b];[a]trim=0:5.303,setpts=PTS-STARTPTS,crop=946:532:489:92,{FULL}{G}[x];[b]trim=5.303:13.65,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1.4,crop=828:915:78:80,split[c][d];[c]scale=1920:-2,crop=1920:1080,gblur=sigma=44,eq=brightness=-.2:saturation=.7[bg];[d]scale=640:-2:flags=lanczos[fg];[bg][fg]overlay=640:165,{G}[y];[x][y]concat=n=2:v=1[v]","-map","[v]","-map","0:a",*X,"-c:a","aac","-ar",48000,f"{S}/tog_mix.mp4")
def alive():   # the last line plays over Allyson's photo, not the interviewer
    run("-ss",247.5,"-t",17.5,"-i",f"{S}/alive.mp4","-i",f"{S}/ph_flag.mp4","-filter_complex",
     f"[0:v]trim=0:13.7,setpts=PTS-STARTPTS,{G}[x];[1:v]trim=0:3.8,setpts=PTS-STARTPTS,scale='trunc(1920*(1+.04*t/3.8)/2)*2':-2:eval=frame,crop=1920:1080,{G}[y];[x][y]concat=n=2:v=1[v]","-map","[v]","-map","0:a",*X,"-c:a","aac","-ar",48000,f"{S}/alive_mix.mp4")
def ott():   # race clips in the source are covered with the trials sheet
    run("-ss",19.0,"-t",14,"-i",f"{S}/ottey.mp4","-ss",5,"-i",f"{S}/obj_y2000.mp4","-filter_complex",
     f"[0:v]trim=0:6.05,setpts=PTS-STARTPTS,crop=372:209:10:14,{FULL}{G}[x];[1:v]trim=0:7.95,setpts=PTS-STARTPTS,{G}[y];[x][y]concat=n=2:v=1[v]","-map","[v]","-map","0:a",*X,"-c:a","aac","-ar",48000,f"{S}/ott_mix.mp4")
J=[lambda:obj("pool",150,95,1100,20,.08,.35,.35),lambda:obj("spikes",0,90,1280,14,.12,.6,.6),lambda:obj("wings",0,120,1280),lambda:obj("rule",60,190,1180,22,.12,.4,.6),
 lambda:obj("results",0,95,1280,20,.08,.62,.55),lambda:obj("chairs",0,150,1280,20,.10,.3,.6),lambda:obj("baton",60,170,1180,14,.12,.5,.7),lambda:obj("y2000",20,100,1260,22,.12,.2,.4),
 lambda:ph("relay","AllysonFelixRelais4x400_Londres2012.jpg","2840:1597:0:60"),lambda:ph("flag","AllysonFelixRelay4x400London2012_2.jpg","1900:1069:1450:430"),
 lambda:ph("2017","Allyson_Felix.jpg","1300:731:760:420"),lambda:ph("2008","2008_Olympic_Track_Trials_Muna_Lee_foreg.jpg","3840:2160:0:120"),lambda:ph("walk","Brussels_Memorial_Van_Damme_Allyson_Feli.jpg","1920:1080:0:380")]
if "words" not in sys.argv:
    with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(j) for j in J]]
    tog(); alive(); ott()
def load(n):
    d=json.load(open(f"{CS}/tx/{n}.json")); return [dict(words=[dict(w=w["w"],s=w["s"],e=w["e"]) for w in s["words"]]) for s in (d["segments"] if isinstance(d,dict) else d)]
SH=dict(tog_mix=("togethxr",231.5),alive_mix=("alive",247.5),ott_mix=("ottey",19.0))
for n in "togethxr jws andmom mackz tbr finalleg coachrob butler alive ottey nFSz".split(): json.dump(load(n),open(f"{S}/{n}_words.json","w"))
for n,(o,t) in SH.items(): json.dump([dict(words=[dict(w=w["w"],s=round(w["s"]-t,2),e=round(w["e"]-t,2)) for w in s["words"] if w["s"]>=t]) for s in load(o)],open(f"{S}/{n}_words.json","w"))
print("prep ok")
