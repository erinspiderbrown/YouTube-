"""Track Bronson (yellow vest) through the school race: bbox per 24 fps frame. Yellow vest, black shorts below; grass is paler/greener."""
import cv2,numpy as np,json,glob
F=sorted(glob.glob('rf/*.jpg')); prev=None; out={}
def cand(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=((h[...,0]>=24)&(h[...,0]<=32)&(h[...,1]>200)&(h[...,2]>170)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,l,s,c=cv2.connectedComponentsWithStats(m)
    return [(s[i],c[i]) for i in range(1,n) if s[i][4]>12]
# start from a frame where he is alone and big (t=10.4) and go both ways
i0=int(10.4*24); 
def pick(cs,p,sz,r):
    b=None
    for s,c in cs:
        d=np.hypot(c[0]-p[0],c[1]-p[1]); 
        if d<r and (sz is None or .35<s[4]/sz<2.8):
            sc=d+60*abs(np.log(s[4]/sz)) if sz else -s[4]
            if b is None or sc<b[0]: b=(sc,s,c)
    return b
im=cv2.imread(F[i0]); cs=cand(im); s,c=max(cs,key=lambda q:q[0][4]); out[i0]=[int(v) for v in s]
for step in (-1,1):
    p,sz,v=np.array(c),s[4],np.zeros(2); i=i0+step; miss=0
    while 0<=i<len(F):
        q=p+v; b=pick(cand(cv2.imread(F[i])),q,sz,45+10*miss+.35*np.sqrt(sz))
        if b: _,s1,c1=b; v=.5*v+.5*(np.array(c1)-p)/(miss+1); p=np.array(c1); sz=.6*sz+.4*s1[4]; out[i]=[int(x) for x in s1]; miss=0
        else:
            miss+=1
            if miss>14: break
        i+=step
json.dump({k:out[k] for k in sorted(out)},open('track.json','w')); k=sorted(out); print(k[0],k[-1],len(k)); print([(i,out[i]) for i in k[::12]])
