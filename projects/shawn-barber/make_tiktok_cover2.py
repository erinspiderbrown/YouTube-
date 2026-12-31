"""Vertical cover from the user's own FINALLY EXPOSED thumbnail: same photo, same lettering, own background extended up."""
from PIL import Image,ImageFilter
import numpy as np
im=Image.open("/root/.claude/uploads/9c604270-316e-5b2c-b8cd-3de373b077b3/5e6a84ab-image.png").convert("RGB")
p=im.crop((0,0,745,941)); h=round(941*1080/745); p=p.resize((1080,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2)); y0=1920-h
bg=im.crop((760,0,1200,200)).resize((1080,1920)).filter(ImageFilter.GaussianBlur(90)); W=np.asarray(bg).astype(float)*.8
a=np.ones((h,1080,1)); a[:70]=np.linspace(0,1,70)[:,None,None]; W[y0:]=W[y0:]*(1-a)+np.asarray(p)*a
t=im.crop((728,185,1650,640)); tw,th=1036,round(455*1036/922); t=np.asarray(t.resize((tw,th),Image.LANCZOS)).astype(float)
m=np.minimum.outer(np.minimum(np.arange(th),np.arange(th)[::-1]),np.full(tw,999)); mx=np.minimum(np.arange(tw),np.arange(tw)[::-1])[None]
m=(np.clip(np.minimum(m,mx)/48,0,1)); m=m*np.clip((np.arange(tw)[None]+(th-np.arange(th))[:,None]-45)/30,0,1); m=m[...,None]; x=22; y=76; W[y:y+th,x:x+tw]=W[y:y+th,x:x+tw]*(1-m)+t*m
Image.fromarray(W.clip(0,255).astype("uint8")).save("tiktok_cover.jpg",quality=94)
