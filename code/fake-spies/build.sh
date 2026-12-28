#!/bin/bash
# Renders out.mp4. Voice: tekst.py -> ../lik/izraz.py 3 (records) -> ../lik/spoji.py (picks, joins) -> ../lik/tacno.py. vo.py made only the characters' voices (vo_likovi).
set -e
cd "$(dirname "$0")"
if [ "$1" = voice ]; then python3 ../lik/izraz.py 3; python3 ../lik/spoji.py; python3 ../lik/tacno.py; fi
python3 render.py s 0 > /dev/null   # writes ev.json, the times of the sounds
python3 mus.py
python3 ../lik/vrh.py mix.wav 3.6
N=$(python3 -c "import numpy as n;print(round(len(n.load('vo.npy'))/1470))"); H=$((N/2))
python3 render.py r 0 $H a.mp4 & A=$!
python3 render.py r $H 99999 b.mp4 & B=$!
wait $A; wait $B
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 44100 -c:a aac -b:a 192k -movflags +faststart out.mp4
rm -f a.mp4 b.mp4 l.txt
echo "Done: out.mp4"
