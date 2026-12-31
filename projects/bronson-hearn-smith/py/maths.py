"""Notebook sums written line by line (book.png -> math.png), with a slow camera."""
import cv2,numpy as np,subprocess,sys
cv2.setNumThreads(1); M_=cv2.imread('obj/math.png').astype(np.float32); B=cv2.resize(cv2.imread('obj/book.png'),(2048,1152),interpolation=cv2.INTER_AREA).astype(np.float32)
R={"bolt":(220,293,475,655),"b1":(300,382,475,920),"b2":(384,455,465,880),"bron":(565,634,475,745),"r1":(650,722,475,955),"r2":(726,800,465,870),"q":(290,400,1100,1600),"ans":(405,635,1120,1520)}
SHOTS={"mathb":(10.5,{"bolt":2.7,"b1":3.7,"bron":7.0,"r1":7.6},(700,480,1.30),(710,560,1.42),[]),
 "mathc":(13,{"b2":2.6,"r2":5.7},(710,540,1.40),(700,600,1.50),["bolt","b1","bron","r1"]),
 "mathd":(9,{"q":1.2,"ans":3.8},(960,540,1.18),(1230,480,1.42),["bolt","b1","b2","bron","r1","r2"])}
io=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
for n in sys.argv[1:] or SHOTS:
    D,ev,c0,c1,on=SHOTS[n]; N=int(D*24)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p",f"src/obj_{n}.mp4"],stdin=subprocess.PIPE)
    base=B.copy()
    for k in on: a,b,c,d=R[k]; base[a:b,c:d]=M_[a:b,c:d]
    for i in range(N):
        t=i/24; f=base.copy()
        for k,t0 in ev.items():
            if t<t0: continue
            a,b,c,d=R[k]; q=min(1,(t-t0)/(.35+(d-c)/620)); x=np.arange(d-c); w=np.clip((q*(d-c+40)-x)/40,0,1)[None,:,None]
            if k=="ans" and q<1:   # number first, then the ring sweeps round it
                yy,xx=np.mgrid[a:b,c:d]; ang=(np.arctan2(yy-520,xx-1320)+np.pi/2)%(2*np.pi)/(2*np.pi); ring=np.hypot((xx-1320)/176,(yy-520)/99)>.8
                w=np.where(ring,np.clip((q*2-1.02-ang)*20,0,1),np.clip((min(1,q*2.1)*(d-c+40)-(xx-c))/40,0,1))[...,None]
            f[a:b,c:d]=B[a:b,c:d]*(1-w)+M_[a:b,c:d]*w
        e=io(t/D); cx,cy,z=[c0[j]+(c1[j]-c0[j])*e for j in range(3)]; s=1920/2048*z; W,H=960/s,540/s; cx=min(max(cx,W),2048-W); cy=min(max(cy,H),1152-H)
        p.stdin.write(cv2.warpAffine(f.clip(0,255).astype(np.uint8),np.float32([[s,0,960-cx*s],[0,s,540-cy*s]]),(1920,1080),flags=cv2.INTER_CUBIC).tobytes())
    p.stdin.close(); p.wait(); print(n)
