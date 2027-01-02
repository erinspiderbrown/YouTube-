cd /tmp/claude-0/s/166448735427/scratchpad/nasra/web3
for s in hand leg1 two half quad1 quad2 kathy leg2 leg3 drop end; do
 for k in 0 1 2; do node shoot.cjs $s fr_$s 24 all $k 3 & done; wait
 ffmpeg -nostdin -v error -y -framerate 24 -i fr_$s/${s}_%04d.jpg -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p -color_range tv -vf scale=out_range=tv ../src/rc_a_$s.mp4 && echo done $s
done
