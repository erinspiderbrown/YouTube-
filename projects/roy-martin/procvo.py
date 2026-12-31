import sys,subprocess,glob,os,numpy as np,shutil
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/martin"
P=dict(x.split(':') for x in "1a:p1a_t4 1b:p1b_t1 2a:p2a_t4 1c:p1c_t2 2b:p2b_t4 3:p3_t1 4:p4_t1 5a:p5a_t2 5b:p5b_t1 6:p6_t2 7:p7_t1 8:p8_t2 9a:p9a_t7 9b:p9b_t3 10a:p10a_t2 10b:p10b_t2 11a:p11a_t3 11b:p11b_t5 12:p12_t6 13a:p13a_t1 13b:p13b_t1 14a:p14a_t1 14b:p14b_t1 15:p15_t1 16:p16_t1 17:p17_t2 18a:p18a_t1 18b:p18b_t2 19:p19_t2 20:p20_t2 20b:p20b_t6 20c:p20c_t7 21a:p21a_t5 21b:p21b_t7".split())
files={os.path.basename(f)[:-4]:f for d in ("vo_raw","vo_raw2","vo_raw3","vo_raw4","vo_raw6") for f in glob.glob(f"{S}/{d}/*.mp3")}
SR=44100
ONLY=sys.argv[1:]
for lab,n in P.items():
    if ONLY and lab not in ONLY: continue
    src=files[n]; dst=f"{S}/pick/{lab}.mp3"
    if lab=="14a":
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
        b=safe_point(x,SR,8.26,search=0.3); y=x[:int(b*SR)].copy(); f=int(.01*SR); y[-f:]*=np.linspace(1,0,f); print("14a cut",b)
        subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","256k",dst],input=y.tobytes(),check=True)
    else: shutil.copy(src,dst)
    subprocess.run(["ffmpeg","-v","error","-y","-i",dst,"-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc/_t.mp3"); print(len(os.listdir(f"{S}/proc")))
