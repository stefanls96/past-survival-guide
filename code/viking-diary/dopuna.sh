#!/bin/bash
# only the changed parts are drawn; the rest is taken from the pieces in d/ (Dec 27: new end of the bowl scene, line 57, and the last line, 101)
set -e; cd "$(dirname "$0")"
python3 render.py s 1 >/dev/null; [ -f mix_gotov ] || { python3 mus.py; python3 ../lik/vrh.py mix.wav 4.2; touch mix_gotov; }
python3 - <<'P'
import json,math,subprocess,os,glob
M=json.load(open("vo.json"));f=lambda i:math.ceil((M[i]["s"]-.06)*30-1e-6);N=round((M[-1]["e"]+1.6)*30);D=91   # D: line 57 is 91 frames longer than before
NEW=[(0,f(5)),(f(51),f(52)),(f(55),f(56)),(f(57),f(58)),(f(101),N)]                                           # drawn again; the rest comes from d/
P=[(a+(b-a)*k//2,a+(b-a)*(k+1)//2,f"n{j}{k}.mp4") for j,(a,b) in enumerate(NEW) for k in(0,1)]
q=[subprocess.Popen(" && ".join(f"python3 render.py r {a} {b} {o}" for a,b,o in P[k::2]),shell=True) for k in(0,1)];assert all(x.wait()==0 for x in q)
open("l.txt","w").writelines(f"file {x}\n" for x in sorted(glob.glob("d/p*.mp4")));F="";C=[];inp="-f concat -i l.txt "+" ".join("-i "+o for *_,o in P);t=0;O=[]
for j,(a,b) in enumerate(NEW):
    if a>t:O.append((t,a,len(C)));C.append(f"[o{len(O)-1}]")
    C+=[f"[{1+2*j}:v]",f"[{2+2*j}:v]"];t=b
F=f"[0:v]split={len(O)}"+"".join(f"[s{k}]" for k in range(len(O)))+";"
for k,(a,b,_) in enumerate(O):h=D if a>=f(58) else 0;F+=f"[s{k}]trim=start_frame={a-h}:end_frame={b-h},setpts=PTS-STARTPTS[o{k}];"
F+="".join(C)+f"concat=n={len(C)}:v=1:a=0[v]"
E="-r 30 -c:v libx264 -preset medium -tune animation -b:v 1080k -maxrate 3200k -bufsize 6400k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
for c in(f'ffmpeg -v error -y {inp} -filter_complex "{F}" -map "[v]" {E} -pass 1 -an -f null /dev/null',f'ffmpeg -v error -y {inp} -i mix.wav -filter_complex "{F}" -map "[v]" -map {1+len(P)}:a -af volume=-1.2dB {E} -pass 2 -c:a aac -b:a 160k -ar 44100 -movflags +faststart tmp_out.mp4'):subprocess.run(c,shell=True,check=True)
print("frames",N)
P
mv tmp_out.mp4 out.mp4; rm -f ffmpeg2pass* l.txt n??.mp4; ls -l out.mp4; echo GOTOVO
