"""The 1 August 2023 heat, broken down: freeze frames, a spotlight that follows lane four, and a running clock. Short re-cut pieces of the clip."""
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1); S="/tmp/claude-0/s/166448735427/scratchpad/nasra/"; W,H=1920,1080
G0=6.37; CROSS=28.2; FS=CROSS-21.81   # wide shot: clock = t-6.37; finish shot: she crosses at 28.2 = 21.81
# her position in the wide shot (source s -> centre x,y as a share of the frame)
T=.24+np.array([5.5,6,6.5,7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12,12.5]); X=np.array([.539,.537,.54,.567,.575,.575,.555,.468,.406,.344,.287,.219,.169,.097,.01]); Y=np.array([.43,.43,.42,.40,.40,.41,.385,.37,.32,.30,.29,.27,.24,.20,.17])
TF=np.array([25.5,26.5,27.5,28.5,29.5,30.5]); XF=np.array([.31,.31,.32,.367,.40,.40]); YF=np.array([.46,.47,.50,.54,.58,.58])
def L(*k): return k
# name: dur, time map (t,src), camera (t,zoom,cx,cy | 'her'), spotlight on/off times, label, clock (mode)
C={
 "start":(15.2,[(0,5.5),(1.5,5.5),(2.4,6.4),(5,8.7),(6.5,9.9),(8.3,11.5),(8.8,11.8),(9.9,11.9),(10.9,12.6),(15.2,16.9)],
   [(0,2.7,.54,.44),(1.5,2.7,.54,.44),(3.2,1.9,.56,.44),(5.5,1.75,.46,.42),(7.2,2.2,.33,.36),(8.8,2.9,.2,.3),(9.9,2.9,.2,.3),(11.4,1.35,.38,.52),(15.2,1.3,.42,.5)],(.25,10.6),[("Lane 4",0,10.6)],("run",G0,1.9,15.2,99)),
 "win":(4.0,[(0,16.4),(1.55,17.95),(2.6,17.95),(4,19.2)],[(0,1.5,.55,.42),(1.55,1.9,.68,.42),(4,2.0,.7,.42)],None,[],("run",G0,0,4,11.58)),
 "empty":(3.4,[(0,19.0),(3.4,22.4)],[(0,1.5,.34,.44),(3.4,1.42,.34,.44)],None,[],("run",G0,0,3.4,99)),
 "fin":(9.0,[(0,25.4),(2.85,28.25),(3.1,28.3),(5.6,29.7),(9,30.6)],[(0,1.25,.42,.6),(2.9,1.6,.37,.55),(5.5,2.0,.4,.55),(9,2.15,.4,.55)],None,[],("run",FS,0,9,21.81)),
 "wide2":(7.0,[(0,7.2),(7,12.3)],[(0,1.6,.5,.42),(7,1.9,.3,.36)],(0,7),[],None),
 "fin2":(8.0,[(0,26.3),(8,29.9)],[(0,1.9,.33,.5),(8,2.3,.4,.53)],None,[],None),
 "end":(9.0,[(0,27.0),(6.5,30.4),(9,30.6)],[(0,1.35,.42,.58),(9,1.9,.4,.55)],None,[],("run",FS,0,9,21.81)),
}
e=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def key(K,t):
    if t<=K[0][0]: return np.array(K[0][1:],float)
    for a,b in zip(K,K[1:]):
        if t<=b[0]: u=e((t-a[0])/(b[0]-a[0])); return np.array(a[1:],float)*(1-u)+np.array(b[1:],float)*u
    return np.array(K[-1][1:],float)
F=lambda s,b=1:ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-"+("Bold" if b else "Regular")+".ttf",s)
def text(items):
    l=Image.new("L",(W,H),0); d=ImageDraw.Draw(l)
    for s,x,y,sz,an,a in items: d.text((x,y),s,font=F(sz),fill=int(255*a),anchor=an)
    sh=np.asarray(l.resize((480,270)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6)).resize((W,H)),np.float32)/255
    return np.asarray(l,np.float32)[...,None]/255,sh[...,None]
def job(a):
    n,stills=a; dur,TM,CM,SP,LB,CK=C[n]; lo,hi=TM[0][1],TM[-1][1]
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(lo-.1),"-t",str(hi-lo+.6),"-i",S+"src/sun.mp4","-vf","fps=25,format=bgr24","-f","rawvideo","-"],capture_output=True).stdout
    V=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); N=round(dur*24); R=range(N) if stills is None else [int(s*24) for s in stills]
    p=None if stills is not None else subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",S+f"src/rc_r_{n}.mp4"],stdin=subprocess.PIPE)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for i in R:
        t=i/24; s=float(np.interp(t,[k[0] for k in TM],[k[1] for k in TM])); f=min(len(V)-1.001,(s-lo+.1)*25); k=int(f); im=V[round(f)]
        z,cx,cy=key(CM,t); hw,hh=.5/z,.5/z; cx=min(max(cx,hw),1-hw); cy=min(max(cy,hh),1-hh); M=np.float32([[z,0,W/2-z*cx*W],[0,z,H/2-z*cy*H]])
        o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=cv2.addWeighted(o,1.4,cv2.GaussianBlur(o,(0,0),2.4),-.4,0).astype(np.float32)
        hx=(float(np.interp(s,T,X))*W*z+M[0,2]); hy=(float(np.interp(s,T,Y))*H*z+M[1,2])
        if SP:
            g=e((t-SP[0])/.4)*(1-e((t-SP[1])/.5)); r=np.hypot((xx-hx)/(66*z),(yy-hy)/(88*z)); m=np.clip((r-.85)/.4,0,1)[...,None]; o*=1-.62*g*m
        it=[]
        for s_,t0,t1 in LB: it.append((s_,hx,hy-100*z if hy-100*z>70 else hy+118*z,40,"ms",e((t-t0)/.4)*(1-e((t-t1)/.3))))
        if CK:
            v=max(0,s-CK[1]); it.append((f"{min(v,CK[4]):.2f}",110,985,66,"ls",e((t-CK[2])/.25)))
        if it: al,sh=text(it); o*=1-.55*sh; o=o*(1-al)+255*al
        o=o.clip(0,255).astype(np.uint8)
        if p: p.stdin.write(o.tobytes())
        else: cv2.imwrite(f"{S}fr/r_{n}_{t:05.2f}.jpg",cv2.resize(o,(640,360),interpolation=cv2.INTER_AREA))
    if p: p.stdin.close(); p.wait()
    return n
if __name__=="__main__":
    if sys.argv[1]=="still": A=[("start",[.8,2.6,5,7,8.6,9.8,10.8,13]),("win",[1,2]),("empty",[1]),("fin",[1,2.85,4.5,7]),("fin2",[1])]
    else: A=[(n,None) for n in sys.argv[1:]]
    with ProcessPoolExecutor(1) as ex: print(*ex.map(job,A))
