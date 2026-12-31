import sys,json,subprocess,numpy as np
for q in sys.argv[1:]:
    s,t=q.split(':'); t=float(t); x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t-2),"-t","4","-i",f"src/{s}.mp4","-vn","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    d=20*np.log10(np.sqrt([np.mean(x[i:i+1600]**2)+1e-10 for i in range(0,len(x)-1600,1600)])); W=[w for g in json.load(open(f"src/{s}_words.json")) for w in g["words"] if t-2<=w["s"]<=t+2]
    print(f"\n{q}\n ",' '.join(f"{w['w'].strip()}[{w['s']:.2f}-{w['e']:.2f}]" for w in W)); print("  dB:",' '.join(f"{t-2+i*.1:.1f}:{v:.0f}" for i,v in enumerate(d)))
