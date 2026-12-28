"""picks the best take of every line (all words heard, same voice colour, lively), puts them together and closes the loop"""
import numpy as np,json,re,difflib,librosa,sys,torch
from pathlib import Path
from tekst import T
from faster_whisper import WhisperModel
SR=44100;R=json.load(open("takes/info.json"));cl=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
from huggingface_hub import hf_hub_download
ve=VoiceEncoder();ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox","ve.safetensors")));ve.eval()
A={(int(i),n):np.load(f"takes/{i}_{n}.npy") for i in R for n in range(len(R[i]))};K=list(A)
E=np.array([ve.embeds_from_wavs([librosa.resample(A[k],orig_sr=24000,target_sr=16000)],sample_rate=16000)[0] for k in K]);E/=np.linalg.norm(E,axis=1,keepdims=True);c=np.median(E,0);c/=np.linalg.norm(c);sim=dict(zip(K,E@c))
RUC={int(a.split(":")[0]):int(a.split(":")[1]) for a in sys.argv[1:]}                     # line:take chosen by hand
P=[]
for i in range(len(T)):
    B=[]
    for n,q in enumerate(R[str(i)]):s=(q["q"]>=.97)*5+12*sim[(i,n)]+.10*min(q["r"],18);B.append((s,n));print(i,n,f"q{q['q']:.2f} sim{sim[(i,n)]:.3f} r{q['r']:.1f} f{q['f']:.0f} {q['d']:.1f}s {s:.2f}")
    n=RUC.get(i,max(B)[1]);P.append(n);print("   ->",n)
W=WhisperModel("small",device="cpu",compute_type="int8")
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
    a=librosa.resample(a,orig_sr=24000,target_sr=SR);on=np.where(np.abs(a)>.012*np.abs(a).max())[0];a=a[max(0,on[0]-900):on[-1]+2600].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean());z=np.linspace(0,1,500);a[:500]*=z;a[-1500:]*=np.linspace(1,0,1500);return a
# the last take says "And all of that, just because, in 1748, France made potatoes illegal": cut before "1748"
full=obr(A[(17,P[17])]);FT="And all of that, just because in 1748, France made potatoes illegal.".split();tt,mi=times(full,FT);print("loop take",[(a,round(b,2)) for a,b in zip(FT,tt)],mi)
c1=int(tt[6]*SR);i0=max(0,c1-int(.16*SR));e=np.convolve(full[i0:c1+int(.10*SR)]**2,np.ones(300)/300,"same");cut=i0+int(np.argmin(e[150:-150]))+150;print("cut at",cut/SR,"next word",tt[6],"level",float(np.sqrt(e.min())))
M=[];O=[];TX=[];t=0.
def put(a,tx,T0,g):
    global t
    M.append(dict(s=t,e=t+len(a)/SR,who="n",w=[(cl(q),t+z) for q,z in zip(tx.split(),T0)]));O.extend([a,np.zeros(int(g*SR))]);t+=len(a)/SR+int(g*SR)/SR;TX.append(tx)
put(full[cut:]," ".join(FT[7:] if 0 else FT[7:]) if 0 else "In 1748, France made potatoes illegal.",[max(0,z-cut/SR) for z in tt[6:]],T[0][3])
for i in range(1,17):
    a=obr(A[(i,P[i])]);tx=T[i][0];T0,mi=times(a,tx.split());print(f"{t:5.1f}",tx[:60],("MISSING "+str(mi)) if mi else "",flush=True);put(a,tx,T0,T[i][3])
put(full[:cut],"And all of that, just because",tt[:6],0)
v=np.concatenate(O);n=int(np.ceil(t*30));d=n/30-t;v=np.concatenate([v[:-cut],np.zeros(n*SR//30-len(v)),v[-cut:]]);M[-1]["s"]+=d;M[-1]["e"]+=d;M[-1]["w"]=[(a,b+d) for a,b in M[-1]["w"]]
np.save("vo.npy",v.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump(TX,open("txt.json","w"));print("length",n/30)
