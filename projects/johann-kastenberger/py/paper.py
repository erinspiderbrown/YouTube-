"""Real 1988 newspaper scans and the race sheet, filmed as paper on a dark desk: camera travel, light falloff, pen marks, small white English caption."""
import cv2,numpy as np,subprocess,sys,math,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1); S="/tmp/claude-0/s/851109951036/scratchpad/ks"; D="/usr/share/fonts/truetype/liberation/LiberationSans-"
AZ="az/{}.jpg"; W,H=1920,1080
# name: (scan, [(t,cx,cy,view width)], pen marks [(t,kind,x0,y0,x1,y1)], caption, sub)
C={
"win":("1114_08",[(0,614,215,500),(1,614,225,470),(3.6,622,470,440),(9,622,490,380)],[],"The real window","The arrow is the newspaper's: one floor down, onto a parked car"),
"nosec":("1114_08",[(0,1357,215,1010),(8,1357,205,900)],[],"“No secure interview room: how Ronnie got away”","AZ, November 14, 1988"),
"f14":("1114_01",[(0,930,860,1960),(8,900,860,1840)],[],"“Interview room a wreck. That's how Ronnie escaped.”","Front page, Monday morning"),
"cam":("0324_05",[(0,1420,660,820),(3,1270,440,760),(9,1262,425,640)],[],"The real bank camera picture","March 1988"),
"cam2":("0322_09",[(0,1175,930,440),(3.5,1172,700,420),(9,1172,690,360)],[],"Bank camera, February 19, 1988",""),
"acc":("0220_11",[(0,760,1430,1700),(8,730,1420,1480)],[],"“Robber on piecework: two banks held up”","February 20, 1988"),
"f22":("0322_09",[(0,850,420,1900),(8,850,400,1720)],[],"“Robber in carnival mask gets two million”","March 22, 1988. In schillings"),
"f24":("0324_01",[(0,700,880,1640),(8,680,880,1420)],[],"“Masked robber leaves police breathless”","Front page, March 24, 1988"),
"mug":("1115_10",[(0,256,430,430),(3,250,320,400),(9,250,310,340)],[],"Johann Kastenberger, 30","Police photo, 1988"),
"kof":("1115_10",[(0,820,195,1000),(8,1290,195,960)],[],"“You're getting in the trunk now”","Front of page 10, November 15, 1988"),
"bauer":("1115_10",[(0,1389,765,470),(8,1389,740,390)],[],"Margit Bauer, 54","Tobacco shop owner"),
"schr":("1115_10",[(0,300,790,320),(7,300,755,265)],[],"Karl Schreiner","Prison director"),
"call":("1115_10",[(0,211,625,390),(2.5,211,625,370),(5,150,708,250),(10,150,708,235)],[(5,"line",54,700,200,700),(5.6,"line",52,716,120,716)],"“One call to the prison would have been enough”",""),
"cops":("1115_10",[(0,1690,470,430),(8,1690,330,400)],[],"The real search","November 1988"),
"lad":("1115_10",[(0,1730,1010,340),(8,1730,820,320)],[],"","") ,
"kit":("1115_10",[(0,1491,1110,330),(8,1491,1080,280)],[],"The real kitchen","He made jam sandwiches here"),
"dogs":("1115_01",[(0,650,1850,900),(8,1150,1850,860)],[],"Search teams, November 14, 1988",""),
"f15":("1115_01",[(0,740,960,1640),(8,710,960,1460)],[],"“Shop owner barely escapes being taken hostage”","Front page, November 15, 1988"),
"map":("1116_10",[(0,690,740,470),(2,690,775,250),(4.6,712,850,240),(8,860,880,260),(11,732,753,450),(14,732,753,440)],[(2.2,"path",(691,790),(694,812),(700,840),(707,856)),(4.9,"path",(716,860),(780,872),(850,886),(893,897))],"The newspaper's own map of the escape",""),
"end":("1116_10",[(0,1160,150,520),(8,1320,150,520)],[],"“The escape is over”","November 16, 1988"),
"keys":("1114_08",[(0,1240,680,460),(3,1267,762,290),(9,1267,762,260)],[(3,"line",1190,766,1340,766),(3.5,"line",1186,781,1315,781)],"“They found two keys for bank boxes”",""),
"r1":("res",[(0,389,175,770),(2.2,389,170,760),(5,215,110,450),(10,215,105,420)],[(5.2,"oval",207,87,192,17)],"The real result sheet","7th Willi Haase mountain marathon, September 11, 1988"),
"r2":("res",[(0,315,125,290),(9,315,128,250)],[(1.2,"oval",318,87,27,14)],"Halfway: 4th",""),
"r3":("res",[(0,372,100,230),(9,370,90,190)],[(.9,"oval",371,87,28,14)],"3:16:07","Next man: 3:19:53"),
"r23":("res2",[(0,389,175,770),(2.2,240,330,480),(4,215,372,450),(10,215,372,420)],[(4.2,"oval",205,374,192,20)],"23rd: an inspector from the police sports club","4:05:46"),
}
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cam(K,t):
    if t<=K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<=b[0]: e=ease((t-a[0])/(b[0]-a[0])); return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return K[-1][1:]
def paper(n):
    f={"res":"doc/res-000.jpg","res2":"doc/res-001.jpg"}.get(n,AZ.format(n)); g=cv2.imread(f,0); k=5 if n[:3]=="res" else 3
    if n=="1115_01": g=g
    g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(g,(0,0),1.5*k/3).astype(np.float32)/255
    if k==3: g=np.clip((g-.18)/.64,0,1)
    r=np.random.default_rng(3); no=cv2.resize(r.normal(0,1,(g.shape[0]//6,g.shape[1]//6)).astype(np.float32),(g.shape[1],g.shape[0]),interpolation=cv2.INTER_CUBIC)
    g=.09+g*(.80+.014*no); return (np.stack([g*.965,g*.985,g],2)*255).clip(0,255).astype(np.uint8),k
def pen(im,k,marks,t):
    if not marks: return im
    hit=[m for m in marks if t>=m[0]]
    if not hit: return im
    im=im.copy()
    for m in hit:
        p=ease((t-m[0])/ (1.6 if m[1]=="path" else .7)); w=max(5,int(1.7*k)); col=(26,22,150)
        if m[1]=="line": P=[(m[2]+(m[4]-m[2])*i/20,m[3]+math.sin(i*.9)*.6+6) for i in range(21)]
        elif m[1]=="oval": P=[(m[2]+m[4]*math.cos(a),m[3]+m[5]*math.sin(a)+a*.6) for a in [ -2.2+i*(2*math.pi+.35)/50 for i in range(51)]]
        else:
            q=m[2:]; P=[]
            for a,b in zip(q,q[1:]): P+=[(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12) for i in range(13)]
            w=int(3.2*k)
        P=P[:max(2,int(len(P)*p))]; Q=(np.array(P)*k*8).astype(np.int32); lay=np.zeros(im.shape[:2],np.uint8); x0,y0=(Q.min(0)//8-30).clip(0); x1,y1=Q.max(0)//8+30
        cv2.polylines(lay,[Q.reshape(-1,1,2)],False,255,w,cv2.LINE_AA,3); a=(lay[y0:y1,x0:x1,None]/255*.85).astype(np.float32); s=im[y0:y1,x0:x1]; im[y0:y1,x0:x1]=(s*(1-a)+np.minimum(s,255)*a*np.array(col)/255*1.0+a*np.array(col)*.25).clip(0,255).astype(np.uint8)
    return im
def caption(h,s):
    lay=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(lay); y=896
    if s: d.text((110,y),s,font=ImageFont.truetype(D+"Regular.ttf",28),fill=(255,255,255,235),anchor="ls"); y-=46
    if h: d.text((110,y),h,font=ImageFont.truetype(D+"Bold.ttf",44),fill=(255,255,255,255),anchor="ls")
    return np.array(lay).astype(np.float32)/255
def job(a):
    n,still=a; f,K,M,h,s=C[n]; im,k=paper(f); dur=14; tilt=(-1.3 if sum(map(ord,n))%2 else 1.1)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); L=np.exp(-(((xx-1020)/1150)**2+((yy-500)/620)**2))*.86+.16; bot=np.clip((yy-640)/190,0,1)*(1 if h else 0); L=L*(1-.9*bot*bot*(3-2*bot))
    cap=caption(h,s); L=L[...,None]
    def frame(t):
        cx,cy,w=cam(K,t); z=W/(w*k); th=math.radians(tilt); c,q=math.cos(th)*z,math.sin(th)*z
        A=np.array([[c,-q,W/2-(c*cx-q*cy)*k],[q,c,H/2-(70 if h else 0)-(q*cx+c*cy)*k],[0,0,1]]); P=np.array([[1,0,0],[0,1,0],[0.00002,-.00007,1.0-.00002*960+.00007*540]]); X=P@A
        o=cv2.warpPerspective(pen(im,k,M,t),X,(W,H),flags=cv2.INTER_AREA if z<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(14,14,15)).astype(np.float32)*L
        al=cap[...,3:]*ease((t-.35)/.5); return (o*(1-al)+cap[...,2::-1]*255*al).clip(0,255).astype(np.uint8)
    if still is not None: cv2.imwrite(f"{S}/fr/pp_{n}.jpg",cv2.resize(frame(still),(640,360),interpolation=cv2.INTER_AREA)); return n
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/src/rc_{n}.mp4"],stdin=subprocess.PIPE)
    for i in range(dur*24): p.stdin.write(frame(i/24).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    os.chdir(S); A=sys.argv[1:]; st=None
    if A and A[0]=="still": st=6.5; A=A[1:]
    with ProcessPoolExecutor(3) as ex:
        for n in ex.map(job,[(n,st) for n in (A or C)]): print(n,end=" ",flush=True)
