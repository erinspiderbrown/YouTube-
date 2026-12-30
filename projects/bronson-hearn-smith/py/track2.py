"""Finish the track where the phone whips round (frames 225+): biggest yellow blob whose centre is nearest the prediction; wide gate. Then smooth."""
import cv2,numpy as np,json,glob,sys
sys.argv=['x']; exec(open('py/track.py').read().split('# start from')[0])
T={int(k):v for k,v in json.load(open('track.json')).items() if int(k)<=222}
def ctr(b): return np.array([b[0]+b[2]/2,b[1]+b[3]/2])
p=ctr(T[max(T)]); v=np.zeros(2); sz=T[max(T)][4]
for i in range(max(T)+1,len(F)):
    im=cv2.imread(F[i]); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=((h[...,0]>=22)&(h[...,0]<=33)&(h[...,1]>170)&(h[...,2]>120)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,15),np.uint8)); n,l,s,c=cv2.connectedComponentsWithStats(m); q=p+v; best=None
    for k in range(1,n):
        if s[k][4]<900: continue
        d=np.hypot(*(c[k]-q)); 
        if d>260: continue
        sc=d-0.004*s[k][4]
        if best is None or sc<best[0]: best=(sc,s[k],c[k])
    if best: _,b,c1=best; v=.6*v+.4*(np.array(c1)-p); p=np.array(c1); T[i]=[int(x) for x in b]
json.dump({k:T[k] for k in sorted(T)},open('track_all.json','w')); print(len(T),[(i,T[i]) for i in sorted(T) if i>=223][::8])
row=[]
for i in (12,60,84,122,146,170,195,214,226,236,242,250,258,266,280,300,330,355):
    im=cv2.imread(F[i]); 
    if i in T: x,y,w,h,_=T[i]; cv2.rectangle(im,(x-20,y-20),(x+w+20,y+h+20),(255,0,255),6)
    r=cv2.resize(im,(216,384)); cv2.putText(r,str(i),(5,25),0,.8,(0,0,255),2); row.append(r)
cv2.imwrite('fr/trk.jpg',np.vstack([np.hstack(row[:9]),np.hstack(row[9:])]))
