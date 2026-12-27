#!/bin/bash
# draws the whole video in pieces of 900 frames on two cores; finished pieces are kept in d/
cd "$(dirname "$0")"; mkdir -p d; N=17951
radi(){ for ((i=$1;i*900<N;i+=2)); do f=d/p$(printf %02d $i).mp4; [ -f $f ] || (python3 render.py r $((i*900)) $((i*900+900)) x$i.mp4 && mv x$i.mp4 $f); done; }
radi 0 & radi 1 & wait
