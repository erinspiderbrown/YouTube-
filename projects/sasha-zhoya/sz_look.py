"""Sasha Zhoya visual identity: "Ten Barriers".
Motif: the 10 hurdles of a 110m race drawn as thin chalk gates; a rail of 10 gates tracks the story (one per chapter beat).
Type: Syne (display, lowercase), Martian Mono (data/labels), Instrument Serif italic (quotes). Palette: ink navy, chalk, mint accent."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
F="/home/user/YouTube-/tools/fonts/"
INK=(11,16,34); CHALK=(242,238,228); MINT=(127,224,196); DIM=(150,160,175)
def syne(sz,w=800):
    f=ImageFont.truetype(F+"Syne[wght].ttf",sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def mono(sz,w=400,wd=100):
    f=ImageFont.truetype(F+"MartianMono[wdth,wght].ttf",sz)
    try: f.set_variation_by_axes([wd,w])
    except Exception: pass
    return f
def serif(sz): return ImageFont.truetype(F+"InstrumentSerif-Italic.ttf",sz)
def grade(im):
    """crisp modern grade: slight contrast, cool shadows, warm-neutral highs"""
    a=np.asarray(im.convert("RGB")).astype(np.float32)/255
    a=np.clip((a-0.5)*1.12+0.5,0,1)
    l=a.mean(2,keepdims=True); sh=(1-l)**2
    a=a+sh*np.array([-0.025,0.0,0.035])
    return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def vignette(im,s=0.45):
    w,h=im.size; y,x=np.ogrid[:h,:w]; d=np.sqrt(((x-w/2)/(w/2))**2+((y-h/2)/(h/2))**2)
    m=np.clip(1-s*np.clip(d-0.55,0,1)**1.5,0,1)[...,None]
    return Image.fromarray((np.asarray(im).astype(np.float32)*m).astype(np.uint8))
def gate(d,x,y,w,h,col,lw=3,fill=None):
    """one hurdle: top bar + two legs + feet"""
    if fill: d.rectangle([x,y,x+w,y+lw*3],fill=fill)
    d.line([x,y,x+w,y],fill=col,width=lw)
    d.line([x+w*0.12,y,x+w*0.12,y+h],fill=col,width=lw); d.line([x+w*0.88,y,x+w*0.88,y+h],fill=col,width=lw)
    d.line([x,y+h,x+w*0.26,y+h],fill=col,width=lw); d.line([x+w*0.74,y+h,x+w,y+h],fill=col,width=lw)
def rail(d,W,H,lit,cur=None):
    """10 gates bottom-centre; gates < lit are passed (chalk), cur is mint"""
    gw,gh,sp=34,22,22; tot=10*gw+9*sp; x0=(W-tot)//2; y=H-70
    for i in range(10):
        x=x0+i*(gw+sp)
        if i==cur: gate(d,x,y,gw,gh,MINT,3,fill=MINT)
        elif i<lit: gate(d,x,y,gw,gh,CHALK,2)
        else: gate(d,x,y,gw,gh,(95,105,125),2)
def tracked(d,xy,t,f,fill,sp=0.18):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill); x+=f.getlength(ch)+f.size*sp
    return x
