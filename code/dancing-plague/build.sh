#!/bin/bash
# whole video: ./build.sh   (add "voice" to record again; IZBOR.txt = chosen takes)
set -e; cd "$(dirname "$0")"
if [ "$1" = voice ]; then python3 glas.py 2; python3 vo.py $(cat IZBOR.txt); python3 ../lik/tacno.py; fi
python3 render.py s 1 >/dev/null; python3 mus.py; python3 ../lik/vrh.py mix.wav 4.2; ./crtaj.sh
printf "file %s\n" d/p*.mp4 > l.txt
O="-r 30 -c:v libx264 -preset medium -tune animation -b:v 1330k -maxrate 4000k -bufsize 8000k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -f concat -i l.txt $O -pass 1 -an -f null /dev/null
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a $O -pass 2 -af volume=-1.2dB -c:a aac -b:a 160k -ar 44100 -movflags +faststart -shortest tmp_o.mp4; mv tmp_o.mp4 out.mp4; rm -f ffmpeg2pass* l.txt
