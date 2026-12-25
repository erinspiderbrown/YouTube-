"""Prepare source clips: jumbotron composites of the low-res interviews, graded Doha interview, photo moves, stadium shots, words files."""
import json,subprocess,shutil,glob,os
CS="/tmp/claude-0/s/851109951036/scratchpad/mun"; S=f"{CS}/src"; P="/home/user/YouTube-/projects/clarence-munyai"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
def words(src,out,off=0,a=-1,b=1e9):
    d=json.load(open(f"{CS}/tx/{src}.json")); r=[]
    for s in d:
        w=[{"w":x["w"],"s":round(x["s"]+off,3),"e":round(x["e"]+off,3)} for x in s["words"] if a<=x["s"]<b]
        if w: r.append({"words":w})
    return r
def jumbo(src,a,b,crop,out):
    d=b-a; run("-stream_loop","-1","-t",d,"-i",f"{CS}/web/st/out/screen.mp4","-ss",a,"-t",d,"-i",f"{S}/{src}.mp4","-filter_complex",
     f"[1:v]{crop},scale=1392:783:force_original_aspect_ratio=increase:flags=lanczos,crop=1392:783,unsharp=5:5:.4,fps=24,eq=contrast=1.08:saturation=.95,split[v][g];"
     f"[g]scale=1920:1080,gblur=sigma=90,eq=brightness=-.10:saturation=1.2,format=gbrp[glow];[0:v]setsar=1,format=gbrp[bg];[bg][glow]blend=all_mode=screen:all_opacity=.5,format=yuv420p[b1];"
     f"[b1][v]overlay=266:122[x];[x]scale='trunc(1920*(1+.07*t/{d})/2)*2':-2:eval=frame:flags=lanczos,crop=1920:1080,setsar=1,format=yuv420p[o]",
     "-map","[o]","-map","1:a","-r",24,"-c:v","libx264","-crf",15,"-preset","fast","-c:a","aac","-b:a","192k","-t",d,f"{S}/{out}.mp4")
    json.dump(words(src,out,-a,a-.2,b),open(f"{S}/{out}_words.json","w"))
jumbo("sabc2016",203.5,222,"crop=588:330:4:62","jt_felt")
jumbo("sabc2016",65,76,"crop=588:330:4:62","jt_dream")
jumbo("1969_interview",0,16,"crop=568:320:0:0","jt_int")
run("-i",f"{S}/doha2019.mp4","-vf","crop=1150:647:0:60,scale=1280:720,eq=brightness=.05:contrast=1.12:gamma=1.45,colorbalance=rs=.12:gs=-.05:bs=.12:rm=.11:gm=-.05:bm=.13,eq=saturation=.42","-c:v","libx264","-crf",15,"-c:a","copy",f"{S}/doha_g.mp4")
for a,b in [("doha2019","doha_g"),("roadrio","roadrio"),("1969_grigora","1969_grigora"),("kerley_notice","kerley_notice")]: json.dump(words(a,b),open(f"{S}/{b}_words.json","w"))
m=[]
for o in (480,1050,1410,1945,3240,3480): m+=words(f"sias_{o}","sias",o)
json.dump(m,open(f"{S}/sias_words.json","w"))
for n in ("title","c2","c3","c4","c5","c6","c7","end","screen"): shutil.copy(f"{CS}/web/st/out/{n}.mp4",f"{S}/st_{n}.mp4")
shutil.copy(f"{CS}/gen/bh_1969.mp4",f"{S}/bh_1969.mp4")
for n,c in (("erin1","crop=1206:678:0:210"),("erin2","crop=1206:678:0:200")):
    run("-loop",1,"-t",14,"-i",f"{P}/photos/{n}.jpg","-vf",f"{c},scale=2880:-2:flags=lanczos,fps=24,scale=1920:1080,setsar=1","-c:v","libx264","-crf",14,"-pix_fmt","yuv420p",f"{S}/ph_{n}.mp4")
print("prep ok")
