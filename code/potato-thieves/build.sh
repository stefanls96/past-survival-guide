#!/bin/bash
# Renders out.mp4. "build.sh voice" first records the narration again (glas.py) and picks the takes (vo.py).
set -e
cd "$(dirname "$0")"
if [ "$1" = voice ]; then python3 glas.py 3; python3 vo.py 0:2 1:1 2:3 3:2 4:2 5:1 6:2 7:3 8:0 9:2 10:2 11:2 12:3 13:0 14:1 15:3 16:8; fi
python3 render.py s 0 > /dev/null   # writes ev.json, the times of the sounds
python3 mus.py
python3 ../lik/vrh.py mix.wav 3.8
N=$(python3 -c "import numpy as n;print(round(len(n.load('vo.npy'))/1470))"); H=$((N/2))
python3 render.py r 0 $H a.mp4 & A=$!
python3 render.py r $H 99999 b.mp4 & B=$!
wait $A; wait $B
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 44100 -c:a aac -b:a 192k -movflags +faststart out.mp4
rm -f a.mp4 b.mp4 l.txt
echo "Done: out.mp4"
