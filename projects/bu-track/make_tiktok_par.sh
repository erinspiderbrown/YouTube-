#!/bin/bash
# Same look as make_tiktok.sh, but the video is encoded in 4 parts at once, then joined with the original audio. IN COVER OUT WORKDIR
IN=$1; COV=$2; OUT=$3; W=$4; mkdir -p $W; N=4; L=168   # 168 s = 4032 frames at 24 fps
F="split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=10,eq=brightness=-0.18,scale=1080:1920:flags=bicubic[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"
for i in 0 1 2 3; do
  T="-t $L"; [ $i = 3 ] && T=""
  if [ $i = 0 ]; then ffmpeg -v error -y $T -i "$IN" -loop 1 -t 1.2 -i "$COV" -filter_complex "[0:v]$F[v0];[1:v]scale=1080:1920,format=yuv420p[c];[v0][c]overlay=0:0:enable='lt(t,1.2)'[v]" -map "[v]" -an -r 24 -threads 2 -c:v libx264 -preset faster -crf 22 $W/p0.mp4 &
  else ffmpeg -v error -y -ss $((i*L)) $T -i "$IN" -filter_complex "[0:v]$F[v]" -map "[v]" -an -r 24 -threads 2 -c:v libx264 -preset faster -crf 22 $W/p$i.mp4 & fi
done; wait
for i in 0 1 2 3; do echo "file 'p$i.mp4'"; done > $W/l.txt
ffmpeg -v error -y -f concat -i $W/l.txt -i "$IN" -map 0:v -map 1:a -c copy -movflags +faststart "$OUT"
