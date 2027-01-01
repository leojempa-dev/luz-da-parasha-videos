# monta.sh <id> <nome>: pausa o desenho, monta, põe a capa, confere e salva a capa em jpg
S=/tmp/claude-0/s/454762153227/scratchpad; R=/home/user/luz-da-parasha-videos
trap 'pkill -CONT -x sd-cli' EXIT; pkill -STOP -x sd-cli
rm -f $S/out/feito$1; bash $S/proj/rend.sh $1 && bash $S/proj/fecha.sh $1 $2 && ffmpeg -v error -y -i $S/out/capa$1.png -q:v 2 $R/capas/$2.jpg
cd $S/out; for t in 0.3 1.1 1.8; do ffmpeg -v error -y -ss $t -i $R/videos/$2.mp4 -frames:v 1 -vf scale=300:-1 f$1_$t.png; done; ffmpeg -v error -y -i f$1_0.3.png -i f$1_1.1.png -i f$1_1.8.png -filter_complex hstack=3 f$1.png; echo fim
