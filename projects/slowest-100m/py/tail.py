import sys,subprocess; sys.path[:0]=["/home/user/YouTube-/projects/slowest-100m","/home/user/YouTube-/tools"]
import sl_build as B, premium as PM
R=B.R; F=round(425.833333*24); K=F/24; r=lambda c:subprocess.run(["ffmpeg","-nostdin","-v","error","-y"]+c,check=True)
r(["-i",R+"/picture.mp4","-vf",f"trim=start_frame={F},setpts=PTS-STARTPTS","-an","-r","24","-c:v","libx264","-preset","veryfast","-crf","12",R+"/tail0.mp4"])
PM.apply_transitions(R+"/tail0.mp4",R+"/tail1.mp4",[(c-K,k) for c,k in B.trans_cuts() if c>K+1])
r(["-i",R+"/picture_tr.mp4","-map","0:v","-c","copy","-frames:v",str(F),R+"/head1.mp4"])
open(R+"/ht.txt","w").write(f"file '{R}/head1.mp4'\nfile '{R}/tail1.mp4'\n")
r(["-f","concat","-safe","0","-i",R+"/ht.txt","-map","0:v","-c","copy",R+"/picture_tr2.mp4"])
n=lambda f:subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
print("frames",n(R+"/picture.mp4"),n(R+"/picture_tr2.mp4"),n(R+"/head1.mp4"),F)
