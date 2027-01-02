#!/bin/bash
# Insert the subscribe/join mid-roll at T (measured silence before the Part 1 card), short dip + blur in and out.
# Renders three pieces separately (the one-pass filter ran out of memory on a 13-min video), then joins them.
# Usage: insert_midroll.sh IN.mp4 OUT.mp4 [T]
set -e
IN=$1; OUT=$2; T=${3:-88.95}
MR=/home/user/YouTube-/projects/midroll/midroll_subscribe_join.mp4
D=0.35; W=$(mktemp -d)
ENC="-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -r 24 -c:a aac -b:a 192k -ar 48000 -ac 2"
TO=$(echo "$T-$D" | bc)
# the intro clip opens on the tail of its own burned-in caption: lay the next caption (frame 14) over the first 14 frames
ffmpeg -v error -y -i "$IN" -vf "select=eq(n\,14),crop=1100:200:400:850" -frames:v 1 "$W/c.png"
ffmpeg -v error -y -i "$IN" -i "$W/c.png" -t $T -filter_complex "[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1,min(min(X,1099-X)/30,min(Y,199-Y)/20))'[c];[0:v][c]overlay=400:850:enable='lt(n,14)',fade=t=out:st=$TO:d=$D[v]" -map "[v]" -map 0:a -af "afade=t=out:st=$TO:d=$D" $ENC "$W/a.mp4" &
ffmpeg -v error -y -i "$MR" -filter_complex "[0:v]fps=24,scale=1920:1080,setsar=1,split[x][y];[x]trim=0:0.5,setpts=PTS-STARTPTS,boxblur=20:1,fade=t=in:st=0:d=$D[b];[y]trim=0.5,setpts=PTS-STARTPTS,fade=t=out:st=$(echo "23.2-0.5-$D" | bc):d=$D[m];[b][m]concat=n=2:v=1:a=0[v];[0:a]aresample=48000,afade=t=in:st=0:d=0.2,afade=t=out:st=$(echo "23.2-$D" | bc):d=$D[a]" -map "[v]" -map "[a]" $ENC "$W/m.mp4" &
ffmpeg -v error -y -ss $T -i "$IN" -vf "fade=t=in:st=0:d=0.2" -af "afade=t=in:st=0:d=0.03" $ENC "$W/b.mp4" &
wait
printf "file '%s'\nfile '%s'\nfile '%s'\n" "$W/a.mp4" "$W/m.mp4" "$W/b.mp4" > "$W/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/l.txt" -c copy -movflags +faststart "$OUT"
rm -rf "$W"
