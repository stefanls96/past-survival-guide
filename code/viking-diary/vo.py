"""Narration: one voice (Michael) with moods, other people with their own voices. Every line is spoken in three takes and the liveliest one is kept."""
import sys,os,json,numpy as np,librosa,re,difflib
from scipy.signal import butter,sosfilt
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from tekst import T
SR=44100;K=os.environ["KOKORO"];KO=Kokoro(K+"/kokoro-v1.0.onnx",K+"/voices-v1.0.bin");V=lambda n:KO.get_voice_style(n)
MI=V("am_michael");MIX=lambda n,q:(MI*(1-q)+V(n)*q).astype(np.float32)
MOOD=dict(n=(1.09,0),f=(1.18,.6),w=(.94,-4.5),s=(.87,-1.2),h=(1.09,.8),d=(1.0,-1.0))
WHO=dict(K=("am_onyx",.98,-1.6,1.0),V=("am_fenrir",.93,-1.2,.6),G=("bm_lewis",1.12,0,0),A=("bm_george",1.05,.6,0))
SAY=[("caliph","kaylif"),("the Rus are","the Roose are"),("Ahmad","Ahmahd")]
SAY=[s for s in SAY if s[0]!="caliph"]
def f0(a):
    f=librosa.yin(a,fmin=65,fmax=320,sr=24000,frame_length=1024,hop_length=480);e=librosa.feature.rms(y=a,frame_length=1024,hop_length=480)[0][:len(f)];f=f[:len(e)][e>.25*e.max()];f=f[(f>70)&(f<300)];return 12*np.log2(f/np.median(f)) if len(f)>8 else np.zeros(1)
def take(m,tx):
    for a,b in SAY:tx=tx.replace(a,b)
    if m in WHO:
        n,sp,pi,db=WHO[m];a,_=KO.create(tx,voice=n,speed=sp,lang="en-gb" if n[0]=="b" else "en-us");a=np.asarray(a);a=librosa.effects.pitch_shift(a,sr=24000,n_steps=pi) if pi else a;return a,db,0
    sp,db=MOOD[m];best=None
    for st,k in((MI,1),(MIX("am_puck",.16),1.0),(MIX("am_fenrir",.16),.985)):
        a,_=KO.create(tx,voice=st,speed=sp*k,lang="en-us");a=np.asarray(a);x=f0(a);s=float(np.percentile(x,92)-np.percentile(x,8));s=s if m in"nfhd" else -abs(s-5.0)
        if best is None or s>best[0]:best=(s,a)
    return best[1],db,best[0]
W=None if len(sys.argv)>1 else WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);cl=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
def times(a,words):
    x,_=W.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);h=[(cl(q.word),float(q.start)) for y in x for q in y.words];sw=[cl(q) for q in words];t=[None]*len(sw)
    for b in difflib.SequenceMatcher(None,sw,[q[0] for q in h],autojunk=False).get_matching_blocks():
        for k in range(b.size):t[b.a+k]=h[b.b+k][1]
    miss=[sw[i] for i in range(len(sw)) if t[i] is None];D=len(a)/SR
    if t[0] is None:t[0]=0.
    for i in range(len(t)):
        if t[i] is None:j=next((k for k in range(i,len(t)) if t[k] is not None),len(t));e=t[j] if j<len(t) else D-.12;t[i]=t[i-1]+(e-t[i-1])/(j-i+1)
    for i in range(1,len(t)):t[i]=max(t[i],t[i-1]+.02)
    return t,miss,[q[0] for q in h]
import hashlib
def get(m,tx):
    if "//" in tx:
        a,b=tx.split("//");q=[get(m,a.strip()),get(b[0],b[2:].strip())];n_=[z/np.sqrt((z[np.abs(z)>.01]**2).mean())*.1*10**(d/20) for z,d,_ in q];return np.concatenate([n_[0],np.zeros(int(.28*24000),np.float32),n_[1]]).astype(np.float32),0,0
    return get1(m,tx)
def get1(m,tx):
    """every line is kept in cache/, so changing one line records only that line"""
    os.makedirs("cache",exist_ok=True);f="cache/"+hashlib.md5(repr((m,tx,MOOD.get(m),WHO.get(m),SAY)).encode()).hexdigest()+".npz"
    if os.path.exists(f):z=np.load(f);return z["a"],float(z["db"]),float(z["s"])
    r=take(m,tx);np.savez(f+".tmp.npz",a=r[0],db=r[1],s=r[2]);os.replace(f+".tmp.npz",f);return r
if len(sys.argv)>1:
    k=int(sys.argv[1]);[get(x[0],x[1]) for x in [x for x in T if not isinstance(x,str)][k::2]];sys.exit()
M=[];O=[];t=0.;ch="";TX=[]
for x in T:
    if isinstance(x,str):ch=x[2:];CH=t;print("==",x,round(t,1));continue
    m,tx,gap=x;a,db,s=get(m,tx);tx=re.sub(r"//. ","",tx);a=librosa.resample(a,orig_sr=24000,target_sr=SR);on=np.where(np.abs(a)>.01*np.abs(a).max())[0];a=a[max(0,on[0]-900):on[-1]+3000].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())*10**(db/20);z=np.linspace(0,1,600);a[:600]*=z;a[-1500:]*=np.linspace(1,0,1500)
    w=tx.split();T0,mi,h=times(a,w);print(f"{t:6.1f} {m} {len(w)/(len(a)/SR)*60:4.0f} wpm r{s:5.1f} {tx[:60]}",("| MISSING "+str(mi)+" heard: "+" ".join(h)) if mi else "",flush=True)
    M.append(dict(s=t,e=t+len(a)/SR,who=m,ch=ch,w=[(cl(q),t+z) for q,z in zip(w,T0)]));O+=[a,np.zeros(int(gap*SR))];t+=len(a)/SR+int(gap*SR)/SR;TX.append(tx)
v=np.concatenate(O);np.save("vo.npy",v.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump(TX,open("txt.json","w"));print("length",round(t,1),"s",round(sum(len(q.split()) for q in TX)/t*60),"wpm")
