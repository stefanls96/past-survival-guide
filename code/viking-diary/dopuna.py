"""draw only some shots again and put them into the finished pieces in d/: python3 dopuna.py word word ... (shots whose code has one of the words) or numbers"""
import sys,math,subprocess,glob,inspect,os
W_=sys.argv[1:];sys.argv=["render.py","s","1"]
import render as r
SH=r.SHT+[r.END];N=round(r.END*30);f=lambda i:min(N,math.ceil(SH[i]*30-1e-6))
code=lambda i:inspect.getsource(r.FN[i])
J=[i for i in range(len(r.FN)) if any((w.isdigit() and int(w)==i) or (not w.isdigit() and w in code(i)) for w in W_)];print("shots",J)
NEW=[]
for i in J:
    a,b=f(i),f(i+1)
    if NEW and NEW[-1][1]==a:NEW[-1][1]=b
    else:NEW.append([a,b])
print("frames",sum(b-a for a,b in NEW));P=[(a,b,f"n{j:02d}.mp4") for j,(a,b) in enumerate(NEW)]
Q=sorted(P,key=lambda p:p[0]-p[1]);G=[[],[]]
for p in Q:min(G,key=lambda g:sum(b-a for a,b,_ in g)).append(p)
q=[subprocess.Popen(" && ".join(f"python3 render.py r {a} {b} {o}" for a,b,o in g) or "true",shell=True) for g in G];assert all(x.wait()==0 for x in q)
open("l.txt","w").writelines(f"file {x}\n" for x in sorted(glob.glob("d/p*.mp4")));O=[];C=[];t=0
for j,(a,b) in enumerate(NEW):
    if a>t:C.append(f"[o{len(O)}]");O.append((t,a))
    C.append(f"[{j+1}:v]");t=b
if t<N:C.append(f"[o{len(O)}]");O.append((t,N))
F=f"[0:v]split={len(O)}"+"".join(f"[s{k}]" for k in range(len(O)))+";"+"".join(f"[s{k}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[o{k}];" for k,(a,b) in enumerate(O))+"".join(C)+f"concat=n={len(C)}:v=1:a=0[v]"
c="ffmpeg -v error -y -f concat -i l.txt "+" ".join("-i "+o for *_,o in P)+f' -filter_complex "{F}" -map "[v]" -r 30 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 sve.mp4';subprocess.run(c,shell=True,check=True)
for *_,o in P:os.remove(o)
E="-r 30 -c:v libx264 -preset medium -tune animation -b:v 1080k -maxrate 3200k -bufsize 6400k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
for c in(f"ffmpeg -v error -y -i sve.mp4 {E} -pass 1 -an -f null /dev/null",f"ffmpeg -v error -y -i sve.mp4 -i mix.wav -map 0:v -map 1:a {E} -pass 2 -af volume=-1.2dB -c:a aac -b:a 160k -ar 44100 -movflags +faststart tmp_o.mp4"):subprocess.run(c,shell=True,check=True)
os.replace("tmp_o.mp4","out.mp4");print("GOTOVO",os.path.getsize("out.mp4"))
