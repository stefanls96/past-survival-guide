"""narration with an expressive voice (Chatterbox speaking in the colour of the British narrator of our first three videos, glas_ref.wav). Several takes per line; a take counts only if every word is heard, then the liveliest wins."""
import torch,numpy as np,librosa,re,difflib,json,os,sys
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
from tekst import T
os.makedirs("takes",exist_ok=True)
m=ChatterboxTTS.from_pretrained("cpu");W=WhisperModel("small",device="cpu",compute_type="int8")
N={"1748":"seventeen forty eight","1787":"seventeen eighty seven","three":"3"}
def cl(s):
    s=s.lower().replace("1748","seventeen forty eight").replace("1787","seventeen eighty seven").replace("forty-eight","forty eight").replace("eighty-seven","eighty seven").replace(" 3 "," three ")
    return re.sub(r"[^a-z' ]"," ",s).split()
def raspon(a):
    f,_,_=librosa.pyin(a,fmin=65,fmax=420,sr=24000);f=f[~np.isnan(f)];x=12*np.log2(f/np.median(f));return float(np.percentile(x,95)-np.percentile(x,5)),float(np.median(f))
only=[int(x) for x in sys.argv[2:]];tk=int(sys.argv[1])
R=json.load(open("takes/info.json")) if os.path.exists("takes/info.json") else {}
for i,(tx,say,e,g) in enumerate(T):
    if only and i not in only:continue
    for z in range(tk):
        n=len(R.get(str(i),[]));torch.manual_seed(100*i+n+3)
        w=m.generate(say or tx,exaggeration=e,cfg_weight=.45,temperature=.75,audio_prompt_path="glas_ref.wav").squeeze().numpy()
        h=" ".join(x.text for x in W.transcribe(librosa.resample(w,orig_sr=24000,target_sr=16000),language="en")[0])
        q=difflib.SequenceMatcher(None,cl(say if i==len(T)-1 else tx),cl(h)).ratio();r,f=raspon(w);np.save(f"takes/{i}_{n}.npy",w)
        R.setdefault(str(i),[]).append(dict(q=q,r=r,f=f,d=len(w)/24000,h=h));print(i,n,f"q{q:.2f} r{r:.1f} f{f:.0f} {len(w)/24000:.1f}s",h,flush=True)
        json.dump(R,open("takes/info.json","w"))
