"""Giant type standing BEHIND the athlete: matte each frame (ISNet onnx), put stretched Anybody type between background and person.
python3 behind.py OUT SRC SS DUR "crop=w:h:x:y" "LINE1|LINE2" [cy] [grow]"""
import sys, subprocess, numpy as np, onnxruntime as ort
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CS="/tmp/claude-0/s/851109951036/scratchpad/suzy"; FT="/home/user/YouTube-/tools/fonts/Anybody-VF.ttf"
W,H=1920,1080
def font(sz,wd,wg):
    f=ImageFont.truetype(FT,int(sz)); f.set_variation_by_axes([wd,wg]); return f
def block(txt,width,wd=100,wg=900,gap=.10,col=(243,239,230)):
    ims=[]
    for ln in txt.split("|"):
        f=font(400,wd,wg); b=f.getbbox(ln); im=Image.new("L",(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(im).text((-b[0],-b[1]),ln,font=f,fill=255)
        ims.append(im.resize((width,int(im.height*width/im.width)),Image.LANCZOS))
    g=int(gap*min(i.height for i in ims)); h=sum(i.height for i in ims)+g*(len(ims)-1); m=Image.new("L",(width,h),0); y=0
    for i in ims: m.paste(i,(0,y)); y+=i.height+g
    return m
def main(out,src,ss,dur,crop,txt,cy=.46,width=1760,wdm=100):
    ss,dur,cy,width=float(ss),float(dur),float(cy),int(width); n=round(dur*24)
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(dur+.3),"-i",f"{CS}/src/{src}.mp4","-vf",f"{crop},scale={W}:{H}:flags=lanczos,unsharp=5:5:.5,fps=24","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)[:n]
    so=ort.SessionOptions(); so.intra_op_num_threads=2; s=ort.InferenceSession(f"{CS}/matte/m.onnx",so); inp=s.get_inputs()[0]; pa=None
    ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    lay={}
    for i,f in enumerate(fr):
        x=np.asarray(Image.fromarray(f).resize((1024,1024),Image.BILINEAR),np.float32); x=((x-128)/256).transpose(2,0,1)[None]
        a=np.squeeze(s.run(None,{inp.name:x})[0]); a=np.clip((a-.12)/.76,0,1); a=a if pa is None else .72*a+.28*pa; pa=a
        A=Image.fromarray((a*255).astype(np.uint8)).resize((W,H),Image.BICUBIC); Af=np.asarray(A,np.float32)[...,None]/255
        t=i/24; k=1-(1-min(1,t/1.1))**3
        wd=50+(float(wdm)-50)*k; key=round(wd); 
        if key not in lay: lay[key]=block(txt,width,key,gap=.12)
        m=lay[key]; z=.94+.05*t/dur; mm=m.resize((int(m.width*z),int(m.height*z)),Image.LANCZOS)
        T=Image.new("L",(W,H),0); T.paste(mm,((W-mm.width)//2,int(H*cy-mm.height/2)))
        sh=np.asarray(A.filter(ImageFilter.GaussianBlur(26)).transform((W,H),Image.AFFINE,(1,0,-14,0,1,-10)),np.float32)[...,None]/255
        tm=np.asarray(T,np.float32)[...,None]/255*min(1,t/.35)
        bg=f.astype(np.float32); y=.62*bg   # dim plate behind
        col=np.array([244,240,232],np.float32)*(1-.55*sh)
        y=y*(1-tm*.97)+col*tm*.97; y=y*(1-Af)+bg*Af
        ff.stdin.write(np.clip(y,0,255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print(out,n)
if __name__=="__main__": main(*sys.argv[1:])
