cd /tmp/claude-0/s/454762153227/scratchpad/proj; trap 'pkill -CONT -x sd-cli' EXIT; pkill -STOP -x sd-cli
for n in $@; do PAUSA=.75 python3 voz5.py v$n.json ../out/sv${n}t intima:1 1.0 2>&1 | grep -oE "^dur [0-9.]+|.*Error.*"; ffmpeg -v error -y -i ../out/sv${n}t.wav -ac 1 -ar 16000 ../out/sv${n}_16.wav; echo "== v$n"; python3 tr.py ../out/sv${n}_16.wav 2>&1 | grep -v sandbox; done
