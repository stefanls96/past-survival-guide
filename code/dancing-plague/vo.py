"""best take of every line in the order ORD, a little slower, with the times of all words; python3 vo.py [line:take ...]"""
import numpy as np,json,re,difflib,librosa,sys,subprocess,soundfile as sf
from tekst import T,ORD,TEMPO,TISINA
SR=44100;R=json.load(open("takes/info.json"));cl=lambda s:re.sub(r"[^a-z0-9']","",s.lower());RUC={int(a.split(":")[0]):int(a.split(":")[1]) for a in sys.argv[1:]}
from faster_whisper import WhisperModel
W=WhisperModel("small.en",device="cpu",compute_type="int8")
def times(a,words):
    x,_=W.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);h=[(cl(q.word),float(q.start)) for y in x for q in y.words];sw=[cl(q) for q in words];t=[None]*len(sw)
    for b in difflib.SequenceMatcher(None,sw,[q[0] for q in h],autojunk=False).get_matching_blocks():
        for k in range(b.size):t[b.a+k]=h[b.b+k][1]
    miss=[sw[i] for i in range(len(sw)) if t[i] is None];D=len(a)/SR
    if t[0] is None:t[0]=0.
    k=0
    while k<len(t):
        if t[k] is None:
            j=k
            while j<len(t) and t[j] is None:j+=1
            b=t[j] if j<len(t) else D-.15
            for m in range(k,j):t[m]=t[k-1]+(b-t[k-1])*(m-k+1)/(j-k+1)
            k=j
        k+=1
    return [max(0,min(z,D)) for z in t],miss
def obr(a):
    a=a.astype(np.float64);r=np.sqrt(np.convolve(a**2,np.ones(480)/480,"same"));q=r<.03*r.max();k=0;cut=[]
    while k<len(q):
        if q[k]:
            m=k
            while m<len(q) and q[m]:m+=1
            if k>0 and m<len(q) and m-k>.50*24000:h=int((m-k-.50*24000)/2);cut.append(((k+m)//2-h,(k+m)//2+h))
            k=m
        else:k+=1
    for s,e in cut[::-1]:w=np.linspace(0,1,240);a=np.concatenate([a[:s-240],a[s-240:s]*(1-w)+a[e-240:e]*w,a[e:]])
    a=librosa.resample(a.astype(np.float32),orig_sr=24000,target_sr=SR);sf.write("/tmp/u.wav",a,SR);subprocess.run(f"ffmpeg -v error -y -i /tmp/u.wav -af atempo={TEMPO} /tmp/v.wav",shell=True,check=True);a=sf.read("/tmp/v.wav",dtype="float32")[0]
    on=np.where(np.abs(a)>.012*np.abs(a).max())[0];a=a[max(0,on[0]-4400):on[-1]+2600].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean());z=np.linspace(0,1,2200);a[:2200]*=z;a[-1500:]*=np.linspace(1,0,1500);return a
M=[None]*len(T);O=[np.zeros(int(.12*SR))];t=int(.12*SR)/SR
for i in ORD:
    V=R[str(i)];n=RUC.get(i,max(range(len(V)),key=lambda k:(V[k]["q"]>=.97)*5+V[k]["q"]*4+.05*min(V[k]["r"],18)));a=obr(np.load(f"takes/{i}_{n}.npy"));tx=T[i][1];g=T[i][4]*(TISINA if T[i][4]<2 else 1);T0,mi=times(a,tx.split());print(f"{t:6.1f} {i}:{n}",tx[:60],("MISSING "+str(mi)) if mi else "",flush=True)
    M[i]=dict(s=t,e=t+len(a)/SR,who="n",w=[(cl(q),t+z) for q,z in zip(tx.split(),T0)]);O+=[a,np.zeros(int(g*SR))];t+=len(a)/SR+int(g*SR)/SR
v=np.concatenate(O);n=int(np.ceil(t*30));v=np.concatenate([v,np.zeros(max(0,n*SR//30-len(v)))]);np.save("vo.npy",v.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump([a[1] for a in T],open("txt.json","w"));json.dump(n/30,open("kraj.json","w"));print("length",n/30)
