# folha.sh <n> <t,t,...>
cd /tmp/claude-0/s/454762153227/scratchpad/proj; rm -f ../out/s$1t*.jpg; timeout 100 node video3.cjs ../out/s$1t $2 >/dev/null; cd ../out
I="";k=0;for t in ${2//,/ };do I="$I -i s$1t_$t.jpg";k=$((k+1));done
ffmpeg -v error -y $I -filter_complex "$(for i in $(seq 0 $((k-1)));do printf '[%d]scale=280:-1[a%d];' $i $i;done)$(for i in $(seq 0 $((k-1)));do printf '[a%d]' $i;done)xstack=inputs=$k:fill=black:layout=$(for i in $(seq 0 $((k-1)));do printf '%s%d_%d' "$([ $i -gt 0 ]&&echo '|')" $((i%9*280)) $((i/9*498));done)" -frames:v 1 st$1.jpg
