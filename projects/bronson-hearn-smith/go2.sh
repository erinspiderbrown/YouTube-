cd /tmp/claude-0/s/851109951036/scratchpad/bz; R=/tmp/claude-0/s/851109951036/scratchpad/bz/render/shots
for n in rc_split rc_count rc_rest "rc_s35 rc_s38"; do python3 py/race.py $n & done; wait
for k in $(grep -lE "rc_split|rc_count|rc_rest|rc_s35|rc_s38" $R/*.key); do rm -f "$k" "${k%.key}"; done
python3 bz_build.py shots concat trans mux
