#!/bin/bash
cd /home/user/YouTube-/projects/tara-davis
args=()
for n in citius_usas own_bothdq own_hunterdq trackoholic whathappened bothdq rsg_gst finalleg_gst own_mj drugtest_vlog worldchamp_home twn_separate; do [ -f tr/$n.txt ] && continue
  ffmpeg -nostdin -loglevel error -y -i clips/$n.mp4 -ac 1 -ar 16000 tr/b2_$n.wav && args+=(tr/b2_$n.wav tr/$n); done
python3 /home/user/YouTube-/tools/transcribe.py "${args[@]}"
