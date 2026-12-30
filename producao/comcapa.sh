# comcapa.sh <n> <nome-base> : capa nos primeiros 0,9 s, som intacto; sai videos/<nome>-capa.mp4 e capas/<nome>.jpg
cd /tmp/claude-0/s/454762153227/scratchpad/out; R=/home/user/luz-da-parasha-videos; mkdir -p $R/capas; V=$R/videos/$2-capa.mp4
ffmpeg -v error -y -i capa$1.png -q:v 2 $R/capas/$2.jpg
ffmpeg -v error -y -i $R/videos/$2-final.mp4 -loop 1 -framerate 30 -t 1.25 -i capa$1.png -filter_complex "[1]format=yuva420p,fade=t=out:st=0.9:d=0.35:alpha=1[c];[0:v][c]overlay=eof_action=pass,format=yuv420p[v]" -map "[v]" -map 0:a -c:a copy -c:v libx264 -preset faster -b:v 4000k -maxrate 6500k -bufsize 13M -movflags +faststart $V
echo "$1 $(stat -c %s $V) $(ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $V | tr '\n' ' ')"
for t in 0.4 60 150; do ffmpeg -v error -y -ss $t -i $V -frames:v 1 -vf scale=300:-1 q$1_$t.png; done; ffmpeg -v error -y -i q$1_0.4.png -i q$1_60.png -i q$1_150.png -filter_complex hstack=3 q$1.png
