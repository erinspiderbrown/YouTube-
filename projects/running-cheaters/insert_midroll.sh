#!/bin/bash
# Insert the subscribe/join mid-roll at T (right before the PART 1 card), with a short dip + blur in and out.
# Usage: insert_midroll.sh IN.mp4 OUT.mp4 [T]
IN=$1; OUT=$2; T=${3:-47.95}
MR=/home/user/YouTube-/projects/midroll/midroll_subscribe_join.mp4
D=0.35
ffmpeg -v error -y -i "$IN" -i "$MR" -filter_complex "
[0:v]trim=0:$T,setpts=PTS-STARTPTS,fps=24,format=yuv420p,fade=t=out:st=$(echo "$T-$D" | bc):d=$D[a];
[1:v]fps=24,scale=1920:1080,setsar=1,format=yuv420p,split[m1][m2];
[m1]trim=0:0.5,setpts=PTS-STARTPTS,boxblur=20:1,fade=t=in:st=0:d=$D[mb];
[m2]trim=0.5,setpts=PTS-STARTPTS,fade=t=out:st=$(echo "23.2-0.5-$D" | bc):d=$D[mm];
[0:v]trim=start=$T,setpts=PTS-STARTPTS,fps=24,format=yuv420p,fade=t=in:st=0:d=$D[b];
[0:a]atrim=0:$T,asetpts=PTS-STARTPTS,afade=t=out:st=$(echo "$T-$D" | bc):d=$D[aa];
[1:a]aresample=48000,afade=t=in:st=0:d=0.2,afade=t=out:st=$(echo "23.2-$D" | bc):d=$D[ma];
[0:a]atrim=start=$T,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=$D[ba];
[mb][mm]concat=n=2:v=1:a=0[mv];
[a][aa][mv][ma][b][ba]concat=n=3:v=1:a=1[v][au]" \
 -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
