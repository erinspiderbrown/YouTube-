#!/bin/bash
# Vertical TikTok version: blurred, darkened copy filling 1080x1920, the 16:9 video centred, the cover over the first 1.2 s (audio keeps playing).
IN="$1"; COVER="$2"; OUT="$3"
ffmpeg -v error -y -i "$IN" -loop 1 -t 1.2 -i "$COVER" -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.22[bg];\
[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v0];[1:v]scale=1080:1920,format=yuv420p[c];[v0][c]overlay=0:0:enable='lt(t,1.2)'[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 22 -threads 8 -c:a aac -b:a 192k -movflags +faststart "$OUT"
