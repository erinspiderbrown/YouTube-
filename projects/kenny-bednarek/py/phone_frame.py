"""Phone frame on this video's own set: the locker room wall with the four headbands, out of focus."""
import cv2,numpy as np
S="/tmp/claude-0/s/851109951036/scratchpad/kb/"; f=cv2.imread(S+"frame_ph.png",-1).astype(np.float32)
H,W=1080,1920; bg=cv2.GaussianBlur(cv2.resize(cv2.imread(S+"img/bands.png"),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),16).astype(np.float32)*.55
m=np.zeros((H,W),np.uint8); x0,y0,x1,r=716,100,1206,72
cv2.rectangle(m,(x0,y0+r),(x1,H),255,-1); cv2.rectangle(m,(x0+r,y0),(x1-r,y0+r),255,-1); [cv2.circle(m,(c,y0+r),r,255,-1,cv2.LINE_AA) for c in(x0+r,x1-r)]
k=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.; sh=cv2.GaussianBlur(m,(0,0),45)[...,None]/255.
o=f.copy(); o[...,:3]=bg*(1-.7*sh)*(1-k)+f[...,:3]*k; cv2.imwrite(S+"frame_ph2.png",o.clip(0,255).astype(np.uint8)); cv2.imwrite(S+"fr/ph.jpg",o[...,:3].clip(0,255)[::2,::2])
