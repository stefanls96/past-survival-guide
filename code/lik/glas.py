"""voices for one video: narrator + characters, word times, and a last sentence that runs into the first one.
S: list of (voice, text to say, text on screen or None, speed, pause after). voice "N" is the narrator.
The first item must be narrated. LOOP: words said right before the first sentence; both are spoken in one breath and cut."""
import numpy as np,json,os,librosa,difflib,re
from faster_whisper import WhisperModel
SR=44100;K=os.environ.get("KOKORO","../am")
def make(S,LOOP,nar="M5",nspeed=1.15,kn=None,out="."):
    from kokoro_onnx import Kokoro
    KO=Kokoro(K+"/kokoro-v1.0.onnx",K+"/voices-v1.0.bin");ST=None
    if not kn:
        import supertonic;ST=supertonic.TTS();sty=ST.get_voice_style(nar)
    W=WhisperModel("small.en" if 0 else "small",device="cpu",compute_type="int8",cpu_threads=2)
    def say(v,txt,sp):
        if v=="N" and ST:a,_=ST.synthesize(txt,sty,total_steps=16,speed=nspeed*sp,lang="en",silence_duration=.12);a=np.asarray(a).ravel()
        else:
            v_=kn if v=="N" else v;a,sr=KO.create(txt,voice=v_,speed=(nspeed if v=="N" else 1.05)*sp,lang="en-gb" if v_[0]=="b" else "en-us");a=librosa.resample(np.asarray(a),orig_sr=sr,target_sr=SR)
        on=np.where(np.abs(a)>.01*max(.3,np.abs(a).max()))[0];a=a[max(0,on[0]-900):on[-1]+2600].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean());return a
    cl=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
    def times(a,words):
        x,_=W.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True,initial_prompt=" ".join(words));h=[(cl(q.word),float(q.start),float(q.end)) for y in x for q in y.words];sw=[cl(q) for q in words];t=[None]*len(sw)
        for b in difflib.SequenceMatcher(None,sw,[q[0] for q in h],autojunk=False).get_matching_blocks():
            for k in range(b.size):t[b.a+k]=h[b.b+k][1]
        miss=[sw[i] for i in range(len(sw)) if t[i] is None];D=len(a)/SR
        if t[0] is None:t[0]=0.
        for i in range(len(t)):
            if t[i] is None:
                j=next((k for k in range(i,len(t)) if t[k] is not None),len(t));e=t[j] if j<len(t) else D-.12;t[i]=t[i-1]+(e-t[i-1])/(j-i+1)
        for i in range(1,len(t)):t[i]=max(t[i],t[i-1]+.02)
        return t,miss,[q[0] for q in h]
    # first sentence and the loop words in one breath
    v,tx,sc,sp,gap=S[0];lw=LOOP.split();full=say("N",LOOP+" "+tx[0].lower()+tx[1:],sp);tt,mi,_=times(full,lw+(sc or tx).split());c0=int(tt[len(lw)]*SR);win=full[max(0,c0-int(.10*SR)):c0+int(.05*SR)];e=np.convolve(win**2,np.ones(300)/300,"same");cut=max(0,c0-int(.10*SR))+int(np.argmin(e));print("loop cut",round(cut/SR,3),"word at",round(c0/SR,3),"level",round(float(np.sqrt(e.min())),4),"missing",mi)
    M=[];out_=[];t=0.
    def put(a,words,T0,g):
        nonlocal t
        M.append(dict(s=t,e=t+len(a)/SR,w=[(cl(q),t+z) for q,z in zip(words,T0)]));out_.append(a);out_.append(np.zeros(int(g*SR)));t+=len(a)/SR+int(g*SR)/SR
    TX=[sc or tx];put(full[cut:],(sc or tx).split(),[max(0,z-cut/SR) for z in tt[len(lw):]],gap)
    for v,tx,sc,sp,gap in S[1:]:
        a=say(v,tx,sp);w=(sc or tx).split();T0,mi,h=times(a,w);print(f"{t:5.1f} {v:10s} {len(w)/(len(a)/SR)*60:4.0f} wpm",(sc or tx),"| MISSING "+str(mi)+" heard "+" ".join(h) if mi else "");put(a,w,T0,gap);TX.append(sc or tx)
    put(full[:cut],lw,tt[:len(lw)],0);TX.append(LOOP);v_=np.concatenate(out_)
    n=int(np.ceil(t*30));END=n/30;v_=np.concatenate([v_[:-cut],np.zeros(n*SR//30-len(v_)),v_[-cut:]]);d=END-t;M[-1]["s"]+=d;M[-1]["e"]+=d;M[-1]["w"]=[(a,b+d) for a,b in M[-1]["w"]]
    np.save(out+"/vo.npy",v_.astype(np.float32));json.dump(M,open(out+"/vo.json","w"));json.dump(TX,open(out+"/txt.json","w"));print("length",END,"frames",n,"words/min",round(sum(len(q.split()) for q in TX)/END*60))
