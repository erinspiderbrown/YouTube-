#!/bin/bash
cd /home/user/YouTube-/projects/sam-blaskowski
args=()
for f in clips/*.mp4; do n=$(basename $f .mp4); [ -f tr/$n.txt ] && continue
  ffmpeg -nostdin -loglevel error -y -i $f -ac 1 -ar 16000 tr/$n.wav && args+=(tr/$n.wav tr/$n); done
[ ${#args[@]} -gt 0 ] && python3 /home/user/YouTube-/tools/transcribe.py "${args[@]}"
rm -f tr/*.wav
