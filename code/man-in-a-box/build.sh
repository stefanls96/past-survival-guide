#!/bin/bash
# Renders out.mp4. Add "voice" to also regenerate the narration and music.
set -e
cd "$(dirname "$0")"
python3 render.py s 0 > /dev/null   # writes ev.json, the times of the sounds
if [ "$1" = voice ]; then python3 vo.py; python3 mus.py; fi
python3 render.py r 0 873 a.mp4 & A=$!
python3 render.py r 873 99999 b.mp4 & B=$!
wait $A; wait $B
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af volume=3.6dB,alimiter=limit=0.84:level=false:latency=1 -ar 44100 -c:a aac -b:a 192k -movflags +faststart out.mp4
rm -f a.mp4 b.mp4 l.txt
echo "Done: out.mp4"
