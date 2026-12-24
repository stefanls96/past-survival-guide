import supertonic,numpy as np,json,soundfile as sf,librosa
from faster_whisper import WhisperModel
T=supertonic.TTS();SR=44100
L=["This is your bed for tonight. And these two strangers come with it.",
"It is thirteen ninety-six. The innkeeper promises you: no fleas. No lice. Very clean.",
"Then he mentions the mice. And the rats. But relax, he has set traps.",
"This is not a joke. It is from a real phrasebook, written to teach English travellers French.",
"And it teaches you what to say in bed. Like: ouch, these fleas are biting me! I scratched my back until it bled.",
"The advice? Wash your legs, and rub them well. Because the fleas are waiting in the dust, under the rushes on the floor.",
"And in a busy inn, sharing a bed with strangers was normal. So, honestly. Would you get in? Or sleep with the horses?"]

st=T.get_voice_style("M5");m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);t=.15;out=[np.zeros(int(.15*SR))];M=[]
for l in L:
    w,_=T.synthesize(l,st,total_steps=16,speed=1.08,lang="en",silence_duration=.22);a=np.asarray(w).ravel();on=np.where(np.abs(a)>.01)[0];a=a[max(0,on[0]-2500):on[-1]+4000].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    x,_=m.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);M.append(dict(s=t,e=t+len(a)/SR,w=[(q.word.strip().lower().strip(".,:?!'"),float(q.start)+t) for y in x for q in y.words]));print(round(t,1),round(t+len(a)/SR,1)," ".join(q[0] for q in M[-1]["w"]))
    out+=[a,np.zeros(int(.32*SR))];t+=len(a)/SR+.32
np.save("vo.npy",np.concatenate(out));json.dump(M,open("vo.json","w"))