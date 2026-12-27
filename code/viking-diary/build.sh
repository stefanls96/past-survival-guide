#!/bin/bash
# whole video: ./build.sh  (KOKORO=folder with the voice model; add "voice" to record again)
set -e; cd "$(dirname "$0")"
[ "$1" = voice ] && python3 vo.py; python3 render.py s 1 >/dev/null; python3 mus.py; python3 ../lik/vrh.py mix.wav 4.2; ./crtaj.sh
printf "file %s\n" d/p*.mp4 > l.txt
O="-r 30 -c:v libx264 -preset medium -tune animation -b:v 1080k -maxrate 3200k -bufsize 6400k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -f concat -i l.txt $O -pass 1 -an -f null /dev/null
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a $O -pass 2 -af volume=-1.2dB -c:a aac -b:a 160k -ar 44100 -movflags +faststart -shortest out.mp4; rm -f ffmpeg2pass* l.txt
