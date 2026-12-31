"""Cut each picked raw take to the one clean read that will be used -> ks/kept/<lab>.mp3 (still raw: gate runs on this)."""
import json,sys,glob,subprocess,os,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/ks"; os.makedirs(S+"/kept",exist_ok=True); SR=44100
V=json.load(open("/home/user/YouTube-/projects/johann-kastenberger/vo_picks.json"))
for lab,(g,K) in V.items():
    if sys.argv[1:] and lab not in sys.argv[1:]: continue
    f=glob.glob(f"{S}/vo2/{lab}_{g}*.mp3")[0]
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32); L=len(x)/SR; o=[]
    for a,b in K or [[0,99]]:
        a=0 if a==0 else safe_point(x,SR,a,search=0.2); b=L if b>=L else safe_point(x,SR,b,search=0.2)
        y=x[int(a*SR):int(b*SR)].copy(); n=int(.012*SR); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); o+=[y,np.zeros(int(.3*SR),np.float32)]
        if K: print(lab,round(a,2),round(b,2),"tail dB",round(20*np.log10(np.abs(x[int(b*SR)-1500:int(b*SR)]).max()+1e-6)))
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",f"{S}/kept/{lab}.mp3"],input=np.concatenate(o[:-1]).tobytes(),check=True)
