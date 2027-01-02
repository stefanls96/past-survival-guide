# can every word be understood through the music? whisper hears the finished sound
import soundfile as sf,librosa,numpy as np,json,re,difflib,subprocess
from faster_whisper import WhisperModel
from tekst import T,ORD
subprocess.run("ffmpeg -v error -y -i out.mp4 -ac 1 -ar 16000 /tmp/o.wav",shell=True,check=True);a=sf.read("/tmp/o.wav",dtype="float32")[0];M=json.load(open("vo.json"));W=WhisperModel("small.en",device="cpu",compute_type="int8");v=np.load("vo.npy")
cl=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower()).split();bad=[]
for k in range(0,len(ORD),6):
    I=ORD[k:k+6];s,e=M[I[0]]["s"]-.1,M[I[-1]]["e"]+.3;h=" ".join(x.text for x in W.transcribe(a[int(s*16000):int(e*16000)],language="en")[0]);t=" ".join(T[i][1] for i in I);A,B=cl(t),cl(h);m=difflib.SequenceMatcher(None,A,B)
    for op,i1,i2,j1,j2 in m.get_opcodes():
        if op!="equal":bad.append((round(s),A[i1:i2],B[j1:j2]))
print(len(bad));[print(b) for b in bad]
b=sf.read("mix.wav")[0];n=len(v);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for s,e in((0,10),(60,90),(140,150),(155,180),(207,213),(214,240),(290,300),(330,350),(395,430),(480,503)):print(s,e,round(r(b[s*44100:e*44100]),1))
