"""TV and phone frames: the object photo with a hole where the screen is, plus its own glass reflection on top."""
import cv2,numpy as np
def frame(name,win,scr,bulge,rad,refl,out):
    im=cv2.imread(f"obj/{name}.png").astype(np.float32); x0,y0,w=win; h=w*9/16; s=1920/w
    M=np.float32([[s,0,-x0*s],[0,s,-y0*s]]); bg=cv2.warpAffine(im,M,(1920,1080),flags=cv2.INTER_AREA)
    l,t,r,b=[(v-(x0 if i%2==0 else y0))*s for i,v in enumerate(scr)]
    Y,X=np.mgrid[0:1080,0:1920].astype(np.float32); cx,cy=(l+r)/2,(t+b)/2; hw,hh=(r-l)/2,(b-t)/2; u=(X-cx)/hw; v=(Y-cy)/hh
    dx=np.abs(X-cx)-(hw-bulge*s*v*v)+rad*s; dy=np.abs(Y-cy)-(hh-bulge*s*u*u)+rad*s
    d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-rad*s
    hole=np.clip(.5-d/2.2,0,1); edge=np.clip(1+d/(26*s),0,1)*hole*.55   # screen darkens toward its rim
    g=cv2.GaussianBlur(bg,(0,0),6).max(2)/255*refl
    a=1-hole+hole*np.clip(edge+g*.5,0,.8); col=np.where(hole[...,None]>.02,bg*0+np.minimum(255,(g*420)[...,None]),bg); col=np.where((hole[...,None]>.02)&(hole[...,None]<.98),bg,col)
    cv2.imwrite(out,np.dstack([col,a*255]).clip(0,255).astype(np.uint8)); print(out,[round(v) for v in(l,t,r,b)])
frame("tvclose",(520,212,1690),(839,268,1890,1058),14,52,.55,"frame_tv.png")
frame("phoneup",(150,20,2420),(1062,160,1657,1402),0,72,.28,"frame_ph.png")
