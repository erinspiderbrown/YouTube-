cd /tmp/claude-0/s/851109951036/scratchpad/ks; mkdir -p ttw; IN=../output/Kastenberger_final.mp4; L=160; C=/home/user/YouTube-/projects/johann-kastenberger/tiktok_cover.jpg
F="split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=10,eq=brightness=-0.18,scale=1080:1920:flags=bicubic[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"
E="-an -r 24 -threads 1 -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p"
ffmpeg -v error -y -t $L -i $IN -i $C -filter_complex "[0:v]$F[v0];[1:v]scale=1080:1920[c];[v0][c]overlay=0:0:enable='lt(t,1.2)'[v]" -map "[v]" $E ttw/p0.mp4 &
for i in 1 2 3; do T="-t $L"; [ $i = 3 ] && T=""
ffmpeg -v error -y -ss $((i*L)) $T -i $IN -filter_complex "[0:v]$F[v]" -map "[v]" $E ttw/p$i.mp4 & done; wait
printf "file 'p0.mp4'\noutpoint 159.99\nfile 'p1.mp4'\noutpoint 159.99\nfile 'p2.mp4'\noutpoint 159.99\nfile 'p3.mp4'\n" > ttw/l.txt
ffmpeg -v error -y -f concat -i ttw/l.txt -i $IN -map 0:v -map 1:a -c copy -movflags +faststart ../output/Kastenberger_vertical.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 ../output/Kastenberger_vertical.mp4; echo TTDONE
