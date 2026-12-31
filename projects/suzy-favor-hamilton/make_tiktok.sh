#!/bin/bash
# Vertical TikTok version: blurred, darkened fill (blurred at quarter size for speed), 16:9 video centred, cover over the first 1.2 s.
ffmpeg -v error -y -i "$1" -loop 1 -t 1.2 -i "$2" -filter_complex \
"[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=10,eq=brightness=-0.18,scale=1080:1920:flags=bicubic[bg];\
[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v0];[1:v]scale=1080:1920,format=yuv420p[c];[v0][c]overlay=0:0:enable='lt(t,1.2)'[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset faster -crf 22 -c:a aac -b:a 192k -movflags +faststart "$3"
