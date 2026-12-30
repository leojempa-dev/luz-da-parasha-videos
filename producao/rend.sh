# rend.sh <n> [esperar_n]
cd /tmp/claude-0/s/454762153227/scratchpad/proj; n=$1
[ -n "$2" ] && while [ ! -f ../out/feito$2 ]; do sleep 3; done
node video3.cjs ../out/s${n}t | tail -n 1 || exit 1
ffmpeg -v error -y -i ../out/s${n}t.mp4 -vf hqdn3d=1.2:1.2:3:3 -c:v libx264 -preset fast -b:v 3900k -maxrate 6500k -bufsize 13000k -g 60 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart ../out/s${n}final.mp4 || exit 1
rm -f ../out/s${n}t.p?.mp4; touch ../out/feito$n
cd ../out; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 s${n}final.mp4; ls -la s${n}final.mp4
ffmpeg -hide_banner -i s${n}final.mp4 -vf "blackdetect=d=0.4:pix_th=0.03,fps=1/10,scale=250:-1,tile=9x2" -an -frames:v 1 -y chk$n.jpg 2>&1 | grep black_start
ffmpeg -hide_banner -i s${n}final.mp4 -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:"; date
