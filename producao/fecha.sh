# fecha.sh <n> <nome-saida>: capa no 1º segundo + pico do som corrigido, a partir de s<n>final.mp4
cd /tmp/claude-0/s/454762153227/scratchpad/out; V=/home/user/luz-da-parasha-videos/videos/$2.mp4
ffmpeg -v error -y -i s$1final.mp4 -loop 1 -framerate 30 -t 1.25 -i capa$1.png -filter_complex "[1]format=yuva420p,fade=t=out:st=0.9:d=0.35:alpha=1[c];[0:v][c]overlay=eof_action=pass,format=yuv420p[v];[0:a]aresample=192000,alimiter=limit=0.8:level=false:attack=3:release=60,aresample=48000[a]" -map "[v]" -map "[a]" -c:a aac -b:a 192k -c:v libx264 -preset faster -b:v 4000k -maxrate 6500k -bufsize 13M -movflags +faststart $V
echo "$1 $(stat -c %s $V) $(ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $V | tr '\n' ' ')"; ffmpeg -hide_banner -i $V -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:"
ffmpeg -v error -y -ss 0.4 -i $V -frames:v 1 -vf scale=300:-1 q$1.png; TZ=America/Sao_Paulo date
