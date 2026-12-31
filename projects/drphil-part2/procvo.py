"""Dr. Phil part 2 VO (voice C): picked accent-gate PASS takes, cut v4 repeats in measured silence, atempo 0.94 + match_rhythm -> dp2/proc/<lab>.mp3"""
import sys,subprocess,os,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/dp2"; os.makedirs(f"{S}/proc",exist_ok=True); SR=44100
PK={"1":"1_t2","2":"2_t4","3":"3_t4","4":"4_t2","5":"5_t1","6":"6_t2","7":"7_t2","8":"8_t2","9":"9_t1","10":"10_t1","11":"11_t2",
    "12":"12_t1","13a":"13a_t7","13b":"13b_t4","14":"14_t2","15":"15_t2"}
CUT_END={"4":5.45,"5":4.85}      # these takes say the whole line twice: keep the first
CUT_START={"15":4.3}             # says its first sentence twice: keep the second
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
for lab,k in PK.items():
    x=load(f"{S}/takes/{k}.mp3"); f=int(.01*SR)
    if lab in CUT_END: b=safe_point(x,SR,CUT_END[lab],search=0.3); x=x[:int(b*SR)]; x[-f:]*=np.linspace(1,0,f); print(lab,"end",round(b,2))
    if lab in CUT_START: b=safe_point(x,SR,CUT_START[lab],search=0.3); x=x[int(b*SR):]; x[:f]*=np.linspace(0,1,f); print(lab,"start",round(b,2))
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","atempo=0.94","-b:a","256k",f"{S}/proc/_t.mp3"],input=x.tobytes(),check=True)
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/proc/_t.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
os.remove(f"{S}/proc/_t.mp3")
