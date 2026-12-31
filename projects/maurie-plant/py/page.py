"""Real web pages / broadcast boards on screen: camera travels, everything dims except the line being quoted, which lifts toward the viewer."""
import cv2,numpy as np,subprocess,sys,math,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/mp"; D="/usr/share/fonts/truetype/liberation/LiberationSans-"; W,H=1920,1080
o=1500
# name: (img, units wide, dur, [(t,cx,cy,view w)], [(t0,t1,x0,y0,x1,y1)])
C={
"p_photo":("web/obit.png",700,8,[(0,250,330,560),(2.4,190,385,370),(8,190,385,330)],[]),
"p_asst":("web/obit.png",700,8,[(0,250,o+1000,540),(1.2,252,o+1024,545),(8,252,o+1024,525)],[(.7,9,6,o+1009,496,o+1038)]),
"p_agent":("web/obit.png",700,7,[(0,250,1290,540),(1.2,252,1300,545),(7,252,1300,525)],[(.5,9,6,1276,498,1318)]),
"p_medal":("web/obit.png",700,12,[(0,250,o+985,520),(1,252,o+988,545),(12,252,o+988,522)],[(.3,9,6,o+972,498,o+1001)]),
"p_find":("web/obit.png",700,14,[(0,345,200,700),(2.0,345,330,700),(5.6,250,o+300,600),(9.5,250,o+1100,600),(14,250,o+1250,600)],[]),
"p_quote":("web/indy.png",700,14,[(0,280,600,560),(1.2,270,625,525),(14,270,625,512)],[(.5,3.9,36,614,503,636),(4.0,20,36,614,503,647)]),
"p_att":("web/indy.png",700,8,[(0,270,625,480),(1.2,195,640,390),(8,195,640,365)],[(.4,9,36,634,356,648)]),
"p_let":("web/indy.png",700,14,[(0,270,660,540),(1.2,270,680,530),(5.2,270,683,512),(6.2,190,684,330),(14,190,684,310)],[(1.3,5.3,36,683,503,708),(5.4,20,36,683,300,697)]),
"p_four":("web/indy.png",700,14,[(0,270,520,540),(1.4,240,512,440),(3.2,240,530,430),(5.4,200,548,390),(14,200,550,360)],[(1.2,2.9,36,492,200,505),(3.0,4.7,36,537,328,549),(4.8,20,36,558,226,571)]),
"p_rtgold":("web/rt.png",700,8,[(0,350,320,650),(8,350,330,580)],[]),
"p_rtnamed":("web/rt.png",700,8,[(0,250,o+610,480),(1,250,o+615,430),(8,250,o+615,400)],[(.4,9,54,o+579,436,o+623)]),
"p_cathy":("web/rt.png",700,12,[(0,250,o+970,480),(1,250,o+975,430),(12,250,o+980,400)],[(.4,2.0,54,o+940,436,o+969),(2.1,20,54,o+968,436,o+1012)]),
"p_meet":("web/meet.png",700,8,[(0,350,220,700),(1.4,296,195,650),(8,296,195,630)],[(.9,9,4,150,585,216)]),
"p_date":("web/meet.png",700,8,[(0,300,260,600),(1.4,170,340,380),(8,170,340,350)],[(.7,9,4,319,256,374)]),
"p_flem":("web/flem.png",700,10,[(0,350,300,700),(1.2,290,330,600),(3.6,240,470,480),(10,240,470,450)],[(.5,3.0,8,212,552,246)]),
"p_board":("fr/board.jpg",640,10,[(0,320,180,640),(1.1,270,120,430),(3.8,270,120,420),(4.7,280,250,400),(10,280,250,380)],[(.4,3.8,127,62,414,85),(4.1,20,127,276,512,290)]),
"p_res25":("fr/res25.jpg",640,6,[(0,320,180,640),(1.2,290,240,430),(6,290,240,410)],[(.5,9,127,276,512,290)]),
"p_pod":("fr/pod2.jpg",640,8,[(0,320,180,560),(1.6,280,190,500),(8,262,195,450)],[(2.0,9,108,155,222,345)]),
"p_msg":("web/msg.png",435,16,[(0,217,90,500),(5.5,217,240,490),(7.2,217,345,470),(10.0,217,345,460),(11.2,217,640,480),(16,217,640,465)],[(7.0,10.1,6,284,424,412),(10.8,20,6,546,424,712)]),
}
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cam(K,t):
    if t<=K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<=b[0]: e=ease((t-a[0])/(b[0]-a[0])); return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return K[-1][1:]
def mkmsg():
    im=Image.open("/root/.claude/uploads/9c604270-316e-5b2c-b8cd-3de373b077b3/d6638874-image.jpg").convert("RGB").crop((156,560,1000+26,2210))
    from PIL import ImageFilter
    b=im.filter(ImageFilter.GaussianBlur(17)); u=2; keep=[(0,30),(95,305),(300,330),(430,505)]
    # view-unit lines (30 px above each): keep the lines we quote sharp, blur the rest
    lh=lambda i:(2*(64+33*i-17)-60+0, 2*(64+33*i+16)-60)
    out=b.copy()
    for i in range(24):
        y0,y1=lh(i); y0+=0; y1+=0
        if i in (0,1): out.paste(im.crop((0,y0,im.width,y1)),(0,y0))
        if i==8: x=392; out.paste(im.crop((x+110,y0,im.width,y1)),(x+110,y0))
        if i==9: out.paste(im.crop((0,y0,im.width,y1)),(0,y0))
        if i==10: out.paste(im.crop((0,y0,462,y1)),(0,y0))
        if i==15: x=590; out.paste(im.crop((x,y0,im.width,y1)),(x,y0))
        if i in (16,17,18,19,20): out.paste(im.crop((0,y0,im.width,y1)),(0,y0))
    out=out.resize((out.width*2,out.height*2),Image.LANCZOS); out.save(S+"/web/msg.png"); print(out.size)
F=lambda s,b=0:ImageFont.truetype(D+("Bold" if b else "Regular")+".ttf",s)
def findbar(t):
    """Browser find bar: types a word, 0 results."""
    a=ease((t-6.6)/.35)
    if a<=0: return None
    lay=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(lay); x0,y0,x1,y1=1010,190,1700,286
    d.rounded_rectangle((x0,y0,x1,y1),14,fill=(250,250,250,255)); w1,w2="drug test","Senate"
    if t<9.7: s=w1[:max(0,int((t-7.0)/.11))]; done=t>8.35
    else: s=w2[:max(0,int((t-9.9)/.11))]; done=t>10.85
    d.text((x0+34,(y0+y1)//2),s,font=F(42),fill=(25,25,25,255),anchor="lm")
    if done: d.text((x1-34,(y0+y1)//2),"0 results",font=F(36,1),fill=(190,20,20,255),anchor="rm")
    elif int(t*2.4)%2==0: q=x0+36+F(42).getlength(s); d.line((q,y0+24,q,y1-24),fill=(25,25,25,255),width=3)
    r=np.array(lay).astype(np.float32)/255; r[...,3]*=a; return r
def job(a):
    n,still=a; f,U,dur,K,SP=C[n]; im=cv2.imread(f); k=im.shape[1]/U; small=im.shape[1]<1000
    if n=="p_pod": im=np.clip(255*(im/255.)**.8*1.12,0,255).astype(np.uint8)
    if small: im=cv2.resize(im,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4); k*=3
    tilt=0.55 if sum(map(ord,n))%2 else -0.55
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); V=(1-.42*np.clip(np.hypot((xx-960)/1250,(yy-540)/760),0,1)**2)[...,None]
    white=im[:4000].mean()>150
    def frame(t):
        cx,cy,w=cam(K,t); z=W/(w*k); th=math.radians(tilt*(1-.6*ease(t/3))); c,q=math.cos(th)*z,math.sin(th)*z
        X=np.array([[c,-q,W/2-(c*cx-q*cy)*k],[q,c,H/2-(q*cx+c*cy)*k],[0,0,1]])
        fl=cv2.INTER_AREA if z<.75 else cv2.INTER_CUBIC
        o=cv2.warpPerspective(im,X,(W,H),flags=fl,borderMode=cv2.BORDER_CONSTANT,borderValue=(16,16,17)).astype(np.float32)
        o*=V*(.93 if white else 1.)
        for t0,t1,x0,y0,x1,y1 in SP:
            if not t0<=t<=t1+.25: continue
            e=ease((t-t0)/.28)*(1-ease((t-t1)/.22)); s=1+.045*e
            m=np.zeros((H,W),np.float32); bx,by=(x0+x1)/2*k,(y0+y1)/2*k
            P=np.array([[s,0,bx*(1-s)],[0,s,by*(1-s)],[0,0,1]]); Y=X@P
            Q=np.array([[x0*k,y0*k,1],[x1*k,y0*k,1],[x1*k,y1*k,1],[x0*k,y1*k,1]])@Y.T; cv2.fillConvexPoly(m,(Q[:,:2]/Q[:,2:]*16).astype(np.int32),1.,cv2.LINE_AA,4)
            sh=cv2.GaussianBlur(m,(0,0),22)[...,None]; m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]*min(1,e*1.6)
            top=cv2.warpPerspective(im,Y,(W,H),flags=fl).astype(np.float32)*(.97 if white else 1.12)
            o=o*(1-(.45 if n=="p_pod" else .70 if white else .66)*e)*(1-.45*sh*e*(n!="p_pod")); o=o*(1-m)+np.minimum(top,255)*m
        if n=="p_find":
            b=findbar(t)
            if b is not None: al=b[...,3:]; o=o*(1-.35*al.max())*(1-al)+b[...,2::-1]*255*al
        return o.clip(0,255).astype(np.uint8)
    if still is not None: cv2.imwrite(f"{S}/fr/pp_{n}.jpg",cv2.resize(frame(still if still<dur else dur-.5),(640,360),interpolation=cv2.INTER_AREA)); return n
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/src/rc_{n}.mp4"],stdin=subprocess.PIPE)
    for i in range(dur*24): p.stdin.write(frame(i/24).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    os.chdir(S); A=sys.argv[1:]; st=None
    if A and A[0]=="msg": mkmsg(); A=A[1:]
    if A and A[0]=="still": st=float(A[1]); A=A[2:]
    with ProcessPoolExecutor(3) as ex:
        for n in ex.map(job,[(n,st) for n in (A or C)]): print(n,end=" ",flush=True)
