"""VO v2 (voice C, user pick Dec 8 2026): copy the picked PASS takes, fix repeats, atempo 0.94 + match_rhythm -> martin/proc2/<lab>.mp3"""
import sys,subprocess,json,os,shutil,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/martin"; os.makedirs(f"{S}/proc2",exist_ok=True); os.makedirs(f"{S}/pick2",exist_ok=True)
PK=json.load(open(f"{S}/v2/picks.json")); SR=44100
CUT_START={"10a":4.1, "17":0.95}   # 10a_t4 says its first sentence twice, 17_t1 says "twenty-one" twice: keep the second
for lab,k in PK.items():
    src=f"{S}/v2/{k}.mp3"; dst=f"{S}/pick2/{lab}.mp3"
    if lab in CUT_START:
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
        b=safe_point(x,SR,CUT_START[lab],search=0.3); y=x[int(b*SR):].copy(); f=int(.01*SR); y[:f]*=np.linspace(0,1,f); print(lab,"cut",b)
        subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",dst],input=y.tobytes(),check=True)
    else: shutil.copy(src,dst)
    subprocess.run(["ffmpeg","-v","error","-y","-i",dst,"-af","atempo=0.94","-b:a","256k",f"{S}/proc2/_t.mp3"],check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc2/_t.mp3",f"{S}/proc2/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc2/_t.mp3"); print(len(os.listdir(f"{S}/proc2")))
