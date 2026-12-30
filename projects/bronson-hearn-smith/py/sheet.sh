# sheet.sh FROM TO : 3 frames per shot
cd /tmp/claude-0/s/851109951036/scratchpad/bz; rm -f fr/s/*.jpg
for i in $(seq $1 $2); do n=$(printf %04d $i); f=render/shots/$n.mp4; [ -f $f ] || continue; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); for k in 0.12 0.5 0.88; do ffmpeg -nostdin -v error -y -threads 1 -ss $(python3 -c "print($D*$k)") -i $f -frames:v 1 -vf "scale=384:-2,drawtext=text='$i':fontcolor=lime:fontsize=20:x=4:y=4" fr/s/${n}_$k.jpg; done; done
montage fr/s/*.jpg -tile 6x -geometry +2+2 fr/sheet_$1.jpg
