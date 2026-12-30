# pub.sh <n> <nome.mp4> <titulo do commit> : limita pico do som, confere e sobe
cd /tmp/claude-0/s/454762153227/scratchpad/out; F=/home/user/luz-da-parasha-videos/videos/$2
ffmpeg -v error -y -i s$1final.mp4 -c:v copy -af "aresample=192000,alimiter=limit=0.8:level=false:attack=3:release=60,aresample=48000" -c:a aac -b:a 192k -movflags +faststart $F || exit 1
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $F; ls -la $F | awk '{print $5}'
ffmpeg -hide_banner -i $F -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:"
cd /home/user/luz-da-parasha-videos; git add videos; git -c user.name="LuzDaParasha3D" -c user.email="noreply@anthropic.com" commit -qm "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_013F9nBDQKfkV6xTBPebJj7B"; git push origin main 2>&1 | tail -n 1; sleep 2
curl -sI -m 20 https://raw.githubusercontent.com/leojempa-dev/luz-da-parasha-videos/main/videos/$2 | grep -iE "^HTTP/2|content-length"; date
