import sys,subprocess; sys.path[:0]=["/home/user/YouTube-/projects/slowest-100m","/home/user/YouTube-/tools"]
import sl_build as B, premium as PM
R=B.R; r=lambda c:subprocess.run(["ffmpeg","-nostdin","-v","error","-y"]+c,check=True)
pk=subprocess.run(["ffprobe","-v","error","-read_intervals","56%75","-select_streams","v","-show_entries","packet=pts_time,flags","-of","csv=p=0",R+"/picture_tr2.mp4"],capture_output=True,text=True).stdout.split()
cu=B.trans_cuts(); K=min(t for t in (float(l.split(",")[0]) for l in pk if "K" in l) if t>57 and all(abs(t-c)>.4 for c,_ in cu)); F=round(K*24); K=F/24; print("K",K)
r(["-i",R+"/picture.mp4","-frames:v",str(F),"-an","-r","24","-c:v","libx264","-preset","veryfast","-crf","12",R+"/h0.mp4"])
PM.apply_transitions(R+"/h0.mp4",R+"/h1.mp4",[(c,k) for c,k in cu if c<K-.3])
r(["-ss",f"{K+.005:.4f}","-i",R+"/picture_tr2.mp4","-map","0:v","-c","copy","-avoid_negative_ts","make_zero",R+"/h2.mp4"])
open(R+"/hh.txt","w").write(f"file '{R}/h1.mp4'\nfile '{R}/h2.mp4'\n")
r(["-f","concat","-safe","0","-i",R+"/hh.txt","-map","0:v","-c","copy",R+"/picture_tr3.mp4"])
n=lambda f:int(subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().strip(","))
print("frames",n(R+"/picture.mp4"),n(R+"/picture_tr3.mp4"),n(R+"/h1.mp4"),F)
