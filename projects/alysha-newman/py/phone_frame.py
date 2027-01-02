"""Phone frame on this video's own set: dark game-show stage with out-of-focus bulbs (replaces the old desk of books)."""
import cv2,numpy as np
S="/tmp/claude-0/s/851109951036/scratchpad/an/"; f=cv2.imread(S+"frame_ph.png",-1).astype(np.float32)
H,W=1080,1920; yy,xx=np.mgrid[0:H,0:W]; bg=np.zeros((H,W,3),np.float32)+np.array([16,10,8])
for x,s in((420,1),(1500,-1)): bg+=np.array([62,40,26])*(np.exp(-((xx-x-s*yy*.18)/(120+yy*.22))**2)*(1-.55*yy/H))[...,None]
rng=np.random.default_rng(4); b=np.zeros((H,W),np.float32)
for y in(70,1010):
    for x in range(-20,1960,96): cv2.circle(b,(x,y),21,1.,-1,cv2.LINE_AA)
for x in(60,1860):
    for y in range(160,960,92): cv2.circle(b,(x,y),21,1.,-1,cv2.LINE_AA)
b=cv2.GaussianBlur(b,(0,0),5)*.62+cv2.GaussianBlur(b,(0,0),40)*.5; bg+=b[...,None]*np.array([196,205,210])
m=np.zeros((H,W),np.uint8); x0,y0,x1,r=716,100,1206,72
cv2.rectangle(m,(x0,y0+r),(x1,H),255,-1); cv2.rectangle(m,(x0+r,y0),(x1-r,y0+r),255,-1); [cv2.circle(m,(c,y0+r),r,255,-1,cv2.LINE_AA) for c in(x0+r,x1-r)]
k=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.; sh=cv2.GaussianBlur(m,(0,0),45)[...,None]/255.
o=f.copy(); o[...,:3]=bg*(1-.7*sh)*(1-k)+f[...,:3]*k; cv2.imwrite(S+"frame_ph2.png",o.clip(0,255).astype(np.uint8)); cv2.imwrite(S+"fr/ph.jpg",o[...,:3].clip(0,255)[::2,::2])
