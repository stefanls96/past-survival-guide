#!/bin/bash
# ./build.sh  (the voice is cut out of ../dancing-plague/vo.npy by vo.py)
set -e; cd "$(dirname "$0")"
python3 render.py s 0 >/dev/null; python3 mus.py; python3 ../lik/vrh.py mix.wav 3.8
N=$(python3 -c "import json;print(round(json.load(open('kraj.json'))*30))"); H=$((N/2))
python3 render.py r 0 $H a.mp4 & A=$!; python3 render.py r $H 99999 b.mp4 & B=$!; wait $A; wait $B
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 44100 -c:a aac -b:a 192k -movflags +faststart out.mp4; rm -f a.mp4 b.mp4 l.txt
