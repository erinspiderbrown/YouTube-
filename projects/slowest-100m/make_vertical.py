"""Vertical 1080x1920: video centred on its own blur (never black: a blue floor under it), title on top, big captions below the picture
while the narrator talks (interviews already carry theirs). Cover on the first 1.2 s."""
import json,re,subprocess,numpy as np
from PIL import Image
N="/tmp/claude-0/s/166448735427/scratchpad/nasra/"; V=N+"../output/Slowest_100m.mp4"; O=N+"../output/Slowest_100m_vertical.mp4"; D=N+"ttw/"
MT,MR=55.8333,557/24; un=lambda t:t-MR if t>MT+1 else t
VO=np.array([w["s"] for w in json.load(open(N+"w.json"))[0]["words"]])
p=lambda x:sum(float(a)*b for a,b in zip(x.replace(",",".").split(":"),(3600,60,1)))
ts=lambda x:f"{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}"
ev=[]
for c in open("captions_sl.srt").read().split("\n\n"):
    l=c.strip().split("\n")
    if len(l)<3: continue
    a,b=map(p,l[1].split(" --> "))
    tx=" ".join(l[2:])
    if tx!="17.97." and ((VO>a-.25)&(VO<b)).sum()<.4*len(tx.split()): continue   # an interview line: it has its own subtitle
    ws=" ".join(l[2:]).split(); a,b=un(a),un(b); k=max(1,-(-len(ws)//4)); gs=[list(g) for g in np.array_split(ws,k)]; L=[len(w)+2 for w in ws]; tot=sum(L); i=0; t=a
    for g in gs:
        st=t; d=[(b-a)*L[i+j]/tot for j in range(len(g))]; ge=st+sum(d)
        for j in range(len(g)):
            tx=" ".join((r"{\alpha&H00&}" if q<=j else r"{\alpha&H70&}")+w for q,w in enumerate(g)); ev.append((t,t+d[j],tx)); t+=d[j]
        i+=len(g); t=ge
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: C,Libre Franklin ExtraBold,80,&H00FFFFFF,&H64000000,&H64000000,0,1,3,2,8,90,150,1310
Style: T,Libre Franklin ExtraBold,68,&H00FFFFFF,&H64000000,&H64000000,0,1,3,2,8,90,90,400
[Events]
Format: Start, End, Style, Text
"""+f"Dialogue: 0:00:01.20,0:07:45.40,T,Who let her\\Nrun this race?\n"+"".join(f"Dialogue: {ts(a)},{ts(b)},C,{x}\n" for a,b,x in ev)
open(D+"v.ass","w").write(ass)
y=np.linspace(0,1,480)[:,None,None]; Image.fromarray(np.repeat((np.array([30,66,98])*(1-y)+np.array([20,46,72])*y),270,1).astype(np.uint8)).save(D+"floor.png")
F="[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=10,eq=brightness=-0.10,format=rgb24,split[b1][b2];[b2]format=gray,lut=y='clip((val-8)*2.6,0,255)'[m];[b1][m]alphamerge[bl];[1:v]format=rgb24[fl];[fl][bl]overlay=shortest=1:format=rgb,scale=1080:1920:flags=bicubic,format=yuv420p[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"
S=2796; ps=[]
for i in range(4):
    off=i*S/24; f=F+f",setpts=PTS+{off}/TB,ass={D}v.ass:fontsdir=/home/user/YouTube-/tools/fonts,setpts=PTS-{off}/TB"
    inp=["-ss",str(off)]+(["-t",str(S/24)] if i<3 else [])+["-i",V,"-loop","1","-framerate","24","-i",D+"floor.png"]
    if i==0: inp+=["-i","tiktok_cover.jpg"]; f+="[x];[2:v]scale=1080:1920[c];[x][c]overlay=0:0:enable='lt(t,1.2)'"
    ps.append(subprocess.Popen(["ffmpeg","-nostdin","-v","error","-y"]+inp+["-filter_complex",f+"[v]","-map","[v]","-an","-r","24","-frames:v",str(S if i<3 else 11182-3*S),"-threads","1","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",D+f"p{i}.mp4"]))
assert not any(q.wait() for q in ps)
open(D+"l.txt","w").write("".join(f"file 'p{i}.mp4'\n" for i in range(4)))
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-i",D+"l.txt","-i",V,"-map","0:v","-map","1:a","-c","copy","-movflags","+faststart",O],check=True); print("VDONE",len(ev))
