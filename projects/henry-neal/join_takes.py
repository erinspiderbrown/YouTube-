"""Join gated halves / trimmed reads into one take per part (raw level kept, joins in measured silence with short fades)."""
import sys,subprocess,glob,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
Z="/tmp/claude-0/s/851109951036/scratchpad/neal"; SR=44100
def rd(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",glob.glob(Z+"/"+p)[0],"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
def join(out,segs,gap):
    o=[]
    for p,a,b in segs:
        x=rd(p); L=len(x)/SR; a=safe_point(x,SR,a,search=.22) if a else 0; b=safe_point(x,SR,b,search=.22) if b<L else L
        y=x[int(a*SR):int(b*SR)].copy(); e=np.sqrt(np.convolve(y**2,np.ones(441)/441,"same")); on=np.where(e>.003)[0]
        y=y[max(0,on[0]-int(.08*SR)):min(len(y),on[-1]+int(.25*SR))]; f=int(.02*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); o+=[y,np.zeros(int(gap*SR),np.float32)]
        print(out,p,round(a,2),round(b,2))
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",f"{Z}/{out}"],input=np.concatenate(o[:-1]).tobytes(),check=True)
J={"3a":lambda:join("vo2/3a_JOIN3A.mp3",[("half/3ax_DOxa*",0,99),("half/3ay_ytFa*",0,99)],.2),
"4c":lambda:join("vo2/4c_JOIN4C.mp3",[("half2/4cx_hhrN*",0,99),("half/4cy_fkEF*",0,99)],.3),
"8":lambda:[join("hc4/8b_ZBv4.mp3",[("half2/8bz_ZBv4*",0,6.85),("half2/8bz_ZBv4*",11.2,20.0)],.2),join("hc4/8b_c8oW.mp3",[("half2/8bz_c8oW*",0,6.72),("half2/8bz_c8oW*",10.95,19.63)],.2),join("hc4/8b_X2u2.mp3",[("half2/8bz_X2u2*",0,6.85),("half2/8bz_X2u2*",10.85,20.6)],.2)]}
for k in sys.argv[1:]: J[k]()
