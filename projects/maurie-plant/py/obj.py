"""Recreation stills: slow push. Names sit on real objects (stadium sign, bib, report cover) in perspective; the sign swaps letter by letter."""
import cv2,numpy as np,subprocess,os,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/mp/"; D="/usr/share/fonts/truetype/liberation/"
FN=lambda f,s:ImageFont.truetype(D+f+".ttf",s); FPS=24
Q={"sign":[(618,188),(1300,188),(1300,686),(618,686)],"bib":[(634,320),(1220,304),(1230,796),(650,876)],"report":[(470,230),(1106,64),(1530,690),(770,926)]}
SZ={"sign":(1364,996),"bib":(1172,1060),"report":(1000,1290)}
def sign(l1,l2,mask=None):
    im=Image.new("L",SZ["sign"],0); d=ImageDraw.Draw(im); f=FN("LiberationSans-Bold",250)
    for tx,y in ((l1,300),(l2,560),("MEET",820)):
        f_=f
        while f_.getlength(tx)>1180: f_=FN("LiberationSans-Bold",f_.size-6)
        d.text((682,y),tx,font=f_,fill=235,anchor="ms")
    return np.array(im)
def swap(a,b,p):
    """letters change left to right: a soft-edged vertical front with a small gap"""
    w=a.shape[1]; x=int(p*(w+200)-100); g=60; o=np.zeros_like(a); o[:,:max(0,x-g)]=b[:,:max(0,x-g)]; o[:,min(w,max(0,x+g)):]=a[:,min(w,max(0,x+g)):]; return o
def bib():
    im=Image.new("L",SZ["bib"],0); d=ImageDraw.Draw(im); d.text((586,330),"MAURIE PLANT",font=FN("LiberationSans-Bold",138),fill=235,anchor="ms"); d.text((586,490),"MEET",font=FN("LiberationSans-Bold",138),fill=235,anchor="ms"); d.text((586,900),"207",font=FN("LiberationSans-Bold",330),fill=235,anchor="ms"); return np.array(im)
def report():
    im=Image.new("L",SZ["report"],0); d=ImageDraw.Draw(im); c=520
    d.text((c,250),"The Senate",font=FN("LiberationSerif-Regular",58),fill=205,anchor="ms"); d.line((250,300,790,300),fill=190,width=4)
    d.text((c,490),"DRUGS IN SPORT",font=FN("LiberationSerif-Bold",104),fill=225,anchor="ms"); d.text((c,570),"An interim report",font=FN("LiberationSerif-Regular",52),fill=205,anchor="ms")
    d.text((c,1060),"May 1989",font=FN("LiberationSerif-Regular",50),fill=205,anchor="ms"); return np.array(im)
def put(base,q,mask,col,sz):
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(sz[0],0),sz,(0,sz[1])]),np.float32([(x*4/3,y*4/3) for x,y in q]))
    m=cv2.warpPerspective(mask,A,(2560,1440),flags=cv2.INTER_AREA).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),.7)[...,None]
    lum=base.astype(np.float32)/255; return (base*(1-m)+(np.array(col,np.float32)*(.55+.6*lum))*m).clip(0,255).astype(np.uint8)
def still(a):
    n,kind=a; im=cv2.resize(cv2.imread(f"{S}obj/{n}.png"),(2560,1440),interpolation=cv2.INTER_LANCZOS4); Du=12; seq=lambda t:im
    INK=(38,30,26)
    if kind in ("s_plant","s_norman","s_freeman"):
        L={"s_plant":("MAURIE","PLANT"),"s_norman":("PETER","NORMAN"),"s_freeman":("CATHY","FREEMAN")}; m1=sign(*L[kind]); m0=sign("","") if kind=="s_plant" else sign(*L["s_plant"])
        if kind!="s_plant": a0=put(im,Q[n],m0,INK,SZ[n]); a1=put(im,Q[n],m1,INK,SZ[n])
        else:
            z=sign("",""); a0=put(im,Q[n],m1,INK,SZ[n]); a1=a0
        T={"s_plant":99,"s_norman":3.1,"s_freeman":.5}[kind]
        seq=lambda t:a0 if t<T else a1 if t>T+.8 else put(im,Q[n],swap(m0,m1,(t-T)/.8),INK,SZ[n])
    elif kind=="bib": x=put(im,Q[n],bib(),INK,SZ[n]); seq=lambda t:x
    elif kind=="report": x=put(im,Q[n],report(),(34,34,40),SZ[n]); seq=lambda t:x
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}src/rc_o_{kind}.mp4"],stdin=subprocess.PIPE)
    fx,fy={"sign":(.5,.42),"bib":(.49,.55),"report":(.5,.45),"medal":(.52,.55),"bottle":(.5,.55)}.get(n,(.5,.5)); g=.26 if n=="sign" else .2
    for i in range(Du*FPS):
        z=1+g*(1-(1-i/(Du*FPS))**1.7); s=.75*z; M=np.float32([[s,0,960-s*2560*(.5+(fx-.5)*(z-1)*4)],[0,s,540-s*1440*(.5+(fy-.5)*(z-1)*4)]])
        fr=cv2.warpAffine(seq(i/FPS),M,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if i==5*FPS: cv2.imwrite(f"{S}fr/oo_{kind}.jpg",cv2.resize(fr,(640,360),interpolation=cv2.INTER_AREA))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); return kind
if __name__=="__main__":
    A=[("sign","s_plant"),("sign","s_norman"),("sign","s_freeman"),("bib","bib"),("report","report")]+[(n,n) for n in "bottle chair room medal hand flush shelf phone javelin locker stall empty letter board hall files kit podium cash spikes".split()]
    A=[a for a in A if not sys.argv[1:] or a[1] in sys.argv[1:]]
    with ProcessPoolExecutor(3) as ex:
        for f in ex.map(still,A): print(f,end=" ",flush=True)
