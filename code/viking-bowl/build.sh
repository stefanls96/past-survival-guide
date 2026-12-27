#!/bin/bash
# Renders out.mp4. Add "voice" to also record the narration again (KOKORO=folder with the Kokoro model files).
set -e
cd "$(dirname "$0")"
# the voice cache is in ../viking-diary/cache
if [ "$1" = voice ]; then python3 vo.py; fi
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
