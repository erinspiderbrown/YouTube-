import cv2,numpy as np,subprocess
M=cv2.imread('obj/board.png'); H0,W0=M.shape[:2]; k=2048/W0; M=cv2.resize(M,(2048,int(H0*k)),interpolation=cv2.INTER_AREA); H=M.shape[0]
g=M.min(2).astype(np.float32); bg=cv2.GaussianBlur(M,(0,0),45).astype(np.float32); d=((bg.min(2)-g)>16).astype(np.uint8); d[:int(H*.12)]=0; d[int(H*.80):]=0; d[:,:int(W0*k*.22)]=0; d[:,int(W0*k*.80):]=0
d=cv2.dilate(d,np.ones((13,13),np.uint8)); Bk=cv2.inpaint(M,d,7,cv2.INPAINT_TELEA); rng=np.random.default_rng(1); nz=cv2.GaussianBlur(rng.normal(0,1.6,M.shape).astype(np.float32),(0,0),.8)
Bk=Bk.astype(np.float32); a=(d>0)[...,None]; Bk=np.where(a,cv2.GaussianBlur(Bk,(0,0),6)+nz,Bk); Mf=M.astype(np.float32)
rows=[(.13,.335),(.345,.495),(.505,.632),(.632,.78)]; T={0:-1,2:(1.3,2.2),1:(4.7,5.3),3:(8.1,8.9)}; xs=(.24,.575,.80)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","2","-pix_fmt","yuv420p","src/obj_board.mp4"],stdin=subprocess.PIPE)
def fr(t,T_):
    f=Bk.copy()
    for r,tt in T_.items():
        y0,y1=[int(v*H) for v in rows[r]]
        if tt==-1: f[y0:y1]=Mf[y0:y1]; continue
        for j,(x0,x1) in enumerate(((xs[0],xs[1]),(xs[1],xs[2]))):
            q=(t-tt[j])/(.7 if j==0 else .5)
            if q<=0: continue
            X0,X1=int(x0*2048),int(x1*2048); x=np.arange(X1-X0); w=np.clip((min(1,q)*(X1-X0+40)-x)/40,0,1)[None,:,None]; f[y0:y1,X0:X1]=f[y0:y1,X0:X1]*(1-w)+Mf[y0:y1,X0:X1]*w
    return f
for i in range(14*24):
    t=i/24; f=fr(t,T); e=min(1,t/13); e=e*e*(3-2*e); s=1920/2048*(1.06+.2*e); cx=1024; cy=H*(.44+.1*e); cy=min(max(cy,540/s),H-540/s)
    o=cv2.warpAffine(f.clip(0,255).astype(np.uint8),np.float32([[s,0,960-cx*s],[0,s,540-cy*s]]),(1920,1080),flags=cv2.INTER_CUBIC); p.stdin.write(o.tobytes())
p.stdin.close(); p.wait()
