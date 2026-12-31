"""Photo stills grabbed from news slideshows -> 14 s clips with the photo filling the 2.39 window (builder adds the slow push)."""
import subprocess,numpy as np,os
from PIL import Image
S="src"
def grab(s,t):
    o=f"obj/_g_{s}_{t}.png"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{S}/{s}.mp4","-frames:v","1",o],check=True); return Image.open(o).convert("RGB")
def bbox(im):
    a=np.asarray(im.convert("L")).astype(int); w=a.shape[1]; a=a[:,:int(w*.87)]
    r=np.where((a>14).mean(1)>.25)[0]; c=np.where((a>14).mean(0)>.12)[0]; return (c[0]+6,r[0]+6,c[-1]-6,r[-1]-6)
def mk(n,s,t,box=None,y=0.0,auto=False,zoom=1.0,x=.5):
    im=grab(s,t); W,H=im.size
    if auto: im=im.crop(bbox(im))
    if box: im=im.crop((int(W*box[0]),int(H*box[1]),int(W*box[2]),int(H*box[3])))
    s_=max(1920/im.width,804/im.height)*zoom; im=im.resize((int(im.width*s_)+1,int(im.height*s_)+1),Image.LANCZOS)
    # y: 0 = photo top at the top of the 2.39 window, 1 = photo bottom at its bottom
    top=138-int((im.height-804)*y); left=-int((im.width-1920)*x)
    c=Image.new("RGB",(1920,1080)); c.paste(im,(left,top)); c.save(f"obj/ph_{n}.png")
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","24","-t","14","-i",f"obj/ph_{n}.png","-c:v","libx264","-crf","15","-preset","veryfast","-tune","stillimage","-pix_fmt","yuv420p",f"{S}/ph_{n}.mp4"],check=True)
mk("rott","x5",.4,(0,0,.86,1),y=0)
mk("coach","x5",23,auto=1,y=.12); mk("port1","x5",44,auto=1,y=.05); mk("smile","x5",59,auto=1,y=.05); mk("smile2","x5",67,auto=1,y=.02)
mk("dark","x5",83,auto=1,y=.1); mk("close","x5",63.5,auto=1,y=0); mk("hood","x5",79,auto=1,y=.05); mk("bib","x5",14,auto=1,y=.0)
mk("win","x5",103,auto=1,y=.0); mk("mic","x5",89,auto=1,y=0); mk("shrine","x5",127,auto=1,y=.4)
mk("clock","cgtn",26,(.12,0,1,.74),y=0); mk("happy","cgtn",21.5,(0,0,1,.76),y=0); mk("flag","cgtn",31,(0,0,1,.76),y=.1); mk("armup","cgtn",34.8,(0,0,1,.76),y=0)
mk("road","wa",7.2,(0,0,1,.82),y=0); mk("tape","wa",463.6,(0,0,1,1),y=.35); mk("bw","wa",474,(0,0,1,1),y=.5)
P=[f"obj/ph_{n}.png" for n in "rott coach port1 smile smile2 dark close hood bib win mic shrine clock happy flag armup road tape bw".split()]
subprocess.run(["montage"]+P+["-resize","480x","-tile","5x","-geometry","+2+2","sheets/ph.jpg"])
