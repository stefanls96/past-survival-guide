"""records the expressive British narrator (Chatterbox, colour of glas_ref.wav): python3 ../lik/izraz.py TAKES [part names]. Reads tekst.py, writes takes/."""
import torch,numpy as np,librosa,re,difflib,json,os,sys
sys.path.insert(0,".")
def delovi():
    import tekst as X
    P=[("L",X.LOOP+" "+X.FIRST[0],X.LSAY+" "+X.FIRST[1],X.FIRST[2])]
    P+=[(f"0-{k+1}",a,b or a,e) for k,(a,b,e) in enumerate(getattr(X,"F2",[]))]
    for i,(p,_) in enumerate(X.T):
        if isinstance(p,list):P+=[(f"{i}-{k}",a,b or a,e) for k,(a,b,e) in enumerate(p)]
    return P
def cl(s):
    s=s.lower().replace("’","'").replace("-"," ")
    for a,b in(("27","twenty seven"),("9 ","nine "),("2 days","two days"),("3 times","three times"),("hwan","juan"),("1 ","one ")):s=s.replace(a,b)
    return re.sub(r"[^a-z' ]"," ",s).split()
def raspon(a):
    f,_,_=librosa.pyin(a,fmin=65,fmax=420,sr=24000);k=f[~np.isnan(f)]
    if len(k)<8:return 0,0,0
    x=12*np.log2(k/np.median(k));z=k[-12:];p=k[-45:-12] if len(k)>50 else k[:-6]
    return float(np.percentile(x,95)-np.percentile(x,5)),float(np.median(k)),float(12*np.log2(np.median(z[-6:])/np.median(k)))   # range, pitch, how high the end is
if __name__=="__main__":
    torch.set_num_threads(2)
    from chatterbox.tts import ChatterboxTTS
    from faster_whisper import WhisperModel
    os.makedirs("takes",exist_ok=True);m=ChatterboxTTS.from_pretrained("cpu");W=WhisperModel("small",device="cpu",compute_type="int8")
    tk=int(sys.argv[1]);only=sys.argv[2:];R=json.load(open("takes/info.json")) if os.path.exists("takes/info.json") else {}
    for z in range(tk):
        for j,(nm,tx,say,e) in enumerate(delovi()):
            if only and nm not in only:continue
            L=R.setdefault(nm,[]);n=len(L);torch.manual_seed(1000*j+n+3)
            w=m.generate(say,exaggeration=e,cfg_weight=.45,temperature=.75,audio_prompt_path="../potato-thieves/glas_ref.wav").squeeze().numpy()
            h=" ".join(x.text for x in W.transcribe(librosa.resample(w,orig_sr=24000,target_sr=16000),language="en")[0]);q=difflib.SequenceMatcher(None,cl(say),cl(h)).ratio();r,f,k=raspon(w);np.save(f"takes/{nm}_{n}.npy",w)
            L.append(dict(q=q,r=r,f=f,k=k,d=len(w)/24000,h=h));json.dump(R,open("takes/info.json","w"));print(nm,n,f"q{q:.2f} r{r:.1f} f{f:.0f} end{k:+.1f} {len(w)/24000:.1f}s",h,flush=True)
