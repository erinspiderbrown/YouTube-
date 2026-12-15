#!/bin/bash
# transcribe every footage mp4 that lacks a transcript
cd /home/user/YouTube-/projects/jamaica-failed-tests
args=()
for f in footage/*.mp4; do n=$(basename $f .mp4); [ -f tr/$n.txt ] && continue
  ffmpeg -nostdin -loglevel error -y -i $f -ac 1 -ar 16000 tr/$n.wav && args+=(tr/$n.wav tr/$n); done
[ ${#args[@]} -gt 0 ] && python3 /home/user/YouTube-/tools/transcribe.py "${args[@]}"
rm -f tr/*.wav
