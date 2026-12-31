#!/bin/bash
S=/tmp/claude-0/s/851109951036/scratchpad/suzy; cd $S/vo2
( python3 /home/user/YouTube-/tools/accent_gate.py $(for f in *.mp3; do grep -qh " $f\|/$f" $S/accent_v2*.log 2>/dev/null || echo $f; done) > $S/accent_v2_$(date +%s).log 2>&1 ) &
python3 /home/user/YouTube-/projects/suzy-favor-hamilton/check_takes.py *.mp3 > $S/check_v2_$(date +%s).log 2>&1
wait; echo ok > $S/checks_v2.done
