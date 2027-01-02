"""The one real stands angle of the push (Bodega Track, phone video): tracked zooms, slow motion, a freeze with a spotlight on the contact."""
import cv2,numpy as np,subprocess,sys
S="/tmp/claude-0/s/851109951036/scratchpad/kb/"; cv2.setNumThreads(2)
def load(f):
    c=cv2.VideoCapture(f); o=[]
    while True:
        k,i=c.read()
        if not k: return o
        o.append(i)
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def key(K,f): return [float(np.interp(f,[k[0] for k in K],[k[j] for k in K])) for j in range(1,len(K[0]))]
def out(n,fr):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",f"{S}src/rc_s_{n}.mp4"],stdin=subprocess.PIPE)
    for i,x in enumerate(fr):
        p.stdin.write(x.tobytes())
    p.stdin.close(); p.wait(); print(n,i/24)
def crop(im,cx,cy,w):
    H,W=im.shape[:2]; h=w*9/16; cx=min(W-w/2,max(w/2,cx)); cy=min(H-h/2,max(h/2,cy)); z=1920/w
    o=cv2.warpAffine(im,np.float32([[z,0,960-z*cx],[0,z,540-z*cy]]),(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(o,1.35,cv2.GaussianBlur(o,(0,0),2.2),-.35,0),(z,960-z*cx,540-z*cy)
K=[(30,372,322,900),(55,387,300,820),(79,378,343,740),(103,351,644,700),(108,344,690,660),(116,366,761,590),(120,368,794,560),(124,361,832,530),(128,355,860,560),(134,352,930,640),(148,345,1010,760)]
ks=np.array(K,float)
g=np.arange(30,149.); sm=[np.convolve(np.pad(np.interp(g,ks[:,0],ks[:,j]),6,mode="edge"),np.ones(13)/13,"valid") for j in(1,2,3)]
cam=lambda f:[float(np.interp(f,g,s)) for s in sm]
def seq(hi,a,b,sp,hold=None,hd=0):
    t=a; fz=0; n=0
    while t<b:
        im=hi[min(len(hi)-1,int(round((t-1)*4)))]; cx,cy,w=cam(t); e=0
        if hold and t>=hold and fz<hd*24:
            e=ease(fz/7)*(1-ease((fz-hd*24+6)/6)); fz+=1; w*=1-.10*ease(fz/(hd*24)); adv=0
        else: adv=sp
        if hold and t>=hold and fz>=hd*24: w*=.90+.10*ease((t-hold)/8)
        o,(z,tx,ty)=crop(im,cx,cy,w)
        if e>0:
            m=np.zeros((1080,1920),np.float32); cv2.ellipse(m,(int(z*356+tx),int(z*818+ty)),(int(z*146),int(z*124)),0,0,360,1,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),46)[...,None]
            o=(o*(1-.72*e*(1-m))).clip(0,255).astype(np.uint8)
        yield o; t+=adv; n+=1
# wide walk after the push, frame numbers at 23.976
W=[(199,642,767,760),(209,632,794,700),(219,662,817,660),(228,704,845,640),(238,750,871,640),(247,784,886,620),(257,778,899,600),(267,739,910,580),(276,704,922,560),(286,671,930,540),(300,620,940,520),(329,610,950,500)]
def walk(sp):
    ws=np.array(W,float); g2=np.arange(199,330.); s2=[np.convolve(np.pad(np.interp(g2,ws[:,0],ws[:,j]),8,mode="edge"),np.ones(17)/17,"valid") for j in(1,2,3)]
    t=199.
    while t<329:
        a=int(t); f=t-a; im=cv2.imread(f"{S}bod/{a:04d}.jpg"); 
        yield crop(im[:1900],*[float(np.interp(t,g2,s)) for s in s2])[0]; t+=sp
if __name__=="__main__":
    hi=load(S+"bod_hi.mp4"); print(len(hi))
    J=dict(race=lambda:seq(hi,32,112,.5),push=lambda:seq(hi,100,147,.28,124,2.2),replay=lambda:seq(hi,112,146,.25),walk=lambda:walk(.55))
    for n in sys.argv[1:] or J: out(n,J[n]())
