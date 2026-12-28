"""python3 ../lik/spoji.py [part:take ...]: picks the best take of every part (all words heard, same voice colour, lively, the tone falls at the end, no halting), keeps the characters' own voices from the first recording (vo_likovi), closes the loop, writes vo.npy, vo.json, txt.json."""
import numpy as np,json,re,difflib,librosa,sys
sys.path.insert(0,".")
import tekst as X
from izraz import delovi
from faster_whisper import WhisperModel
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
from huggingface_hub import hf_hub_download
SR=44100;R=json.load(open("takes/info.json"));cl=lambda s:re.sub(r"[^a-z0-9']","",s.lower());D_={a:(b,c) for a,b,c,_ in delovi()}
A={(i,n):np.load(f"takes/{i}_{n}.npy") for i in R for n in range(len(R[i]))};K=list(A)
ve=VoiceEncoder();ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox","ve.safetensors")));ve.eval()
emb=lambda w,sr:ve.embeds_from_wavs([librosa.resample(w,orig_sr=sr,target_sr=16000)],sample_rate=16000)[0]
c=emb(librosa.load("../potato-thieves/vo.npy" if 0 else "../potato-thieves/glas_ref.wav",sr=24000)[0],24000);c/=np.linalg.norm(c)
sim={k:float(np.dot(e:=emb(A[k],24000),c)/np.linalg.norm(e)) for k in K}
RUC=dict(a.split(":") for a in sys.argv[1:]);P={}
for i in D_:
    B=[]
    for n,q in enumerate(R[i]):s=(q["q"]>=.97)*5+12*sim[(i,n)]+.10*min(q["r"],18)-.35*max(0,q["k"]+1)-8*max(0,q["d"]/len(D_[i][0].split())-.33);B.append((s,n));print(i,n,f"q{q['q']:.2f} sim{sim[(i,n)]:.3f} r{q['r']:.1f} f{q['f']:.0f} end{q['k']:+.1f} {q['d']:.1f}s {s:.2f}","" if q["q"]>=.97 else q["h"])
    P[i]=int(RUC.get(i,max(B)[1]));print("   ->",P[i])
W=WhisperModel("medium.en",device="cpu",compute_type="int8")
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
    return t,miss
def obr(a):
    a=a.astype(np.float64);r=np.sqrt(np.convolve(a**2,np.ones(480)/480,"same"));q=r<.03*r.max();k=0;cut=[]
    while k<len(q):
        if q[k]:
            m=k
            while m<len(q) and q[m]:m+=1
            if k>0 and m<len(q) and m-k>.42*24000:h=int((m-k-.42*24000)/2);cut.append(((k+m)//2-h,(k+m)//2+h))
            k=m
        else:k+=1
    for s,e in cut[::-1]:w=np.linspace(0,1,240);a=np.concatenate([a[:s-240],a[s-240:s]*(1-w)+a[e-240:e]*w,a[e:]])
    a=librosa.resample(a.astype(np.float32),orig_sr=24000,target_sr=SR);on=np.where(np.abs(a)>.012*np.abs(a).max())[0];a=a[max(0,on[0]-3000):on[-1]+2600].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean());z=np.linspace(0,1,2200);a[:2200]*=z;a[-1500:]*=np.linspace(1,0,1500);return a
nl=len(X.LOOP.split());full=obr(A[("L",P["L"])]);tt,mi=times(full,D_["L"][0].split());print("loop",[(a,round(b,2)) for a,b in zip(D_["L"][0].split(),tt)][:nl+4],mi)
q_=int(.01*SR);rm=np.array([np.sqrt((full[k*q_:(k+1)*q_]**2).mean()) for k in range(int((tt[nl]+.4)*100))]);lo=rm<.004;best=(0,0);k=int(tt[nl-1]*100)
while k<len(lo):
    m=k
    while m<len(lo) and lo[m]:m+=1
    best=max(best,(m-k,k));k=m+1
print("pause before the first sentence",best[0]/100)
if best[0]>=10:cut=(best[1]+best[0]-3)*q_;tt[nl]=max(tt[nl],cut/SR+.03);z=int(.14*SR)
else:raise SystemExit("no pause at the loop cut, take another L")
full=np.concatenate([full[:cut],np.zeros(z,full.dtype),full[cut:]]);cut+=z;tt=[b if q<nl else b+z/SR for q,b in enumerate(tt)]
V0=np.load("vo_likovi.npy");M0=json.load(open("vo_likovi.json"));TX0=json.load(open("txt.json"));M=[];O=[];TX=[];t=0.
def put(p,g):
    """p: [(audio, words, times)] parts of one line"""
    global t
    m=dict(s=t,w=[]);O2=[];x=0.
    for j,(a,ws,T0) in enumerate(p):
        if j:O2.append(np.zeros(int(.24*SR)));x+=int(.24*SR)/SR
        m["w"]+=[(cl(q),t+x+z) for q,z in zip(ws,T0)];O2.append(a);x+=len(a)/SR
    m["e"]=t+x;M.append(m);O.extend(O2+[np.zeros(int(g*SR))]);t+=x+int(g*SR)/SR;TX.append(" ".join(" ".join(q[1]) for q in p))
def deo(nm):
    a=obr(A[(nm,P[nm])]);w=D_[nm][0].split();T0,mi=times(a,w);print(f"{t:5.1f}",nm,D_[nm][0][:70],"MISSING "+str(mi) if mi else "",flush=True);return a,w,T0
put([(full[cut:],X.FIRST[0].split(),[max(0,z-cut/SR) for z in tt[nl:]])]+[deo(f"0-{k+1}") for k in range(len(getattr(X,"F2",[])))],X.T[0][1])
for i,(p,g) in enumerate(X.T[1:],1):
    if isinstance(p,int):m=M0[p];a=V0[int(m["s"]*SR):int(m["e"]*SR)];put([(a,TX0[p].split(),[q[1]-m["s"] for q in m["w"]])],g)
    else:put([deo(f"{i}-{k}") for k in range(len(p))],g)
put([(full[:cut],X.LOOP.split(),tt[:nl])],0)
v=np.concatenate(O);n=int(np.ceil(t*30));d=n/30-t;v=np.concatenate([v[:-cut],np.zeros(n*SR//30-len(v)),v[-cut:]]);M[-1]["s"]+=d;M[-1]["e"]+=d;M[-1]["w"]=[(a,b+d) for a,b in M[-1]["w"]]
assert [len(m["w"]) for m in M]==[len(m["w"]) for m in M0],"words changed"
assert TX==TX0 or print([(a,b) for a,b in zip(TX,TX0) if a!=b])
np.save("vo.npy",v.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump(TX,open("txt.json","w"));print("length",n/30,"was",M0[-1]["e"])
