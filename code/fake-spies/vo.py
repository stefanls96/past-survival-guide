import supertonic,numpy as np,json,soundfile as sf,librosa
from faster_whisper import WhisperModel
T=supertonic.TTS();SR=44100
L=['This man got a medal from Hitler. And a medal from Britain. For the same job.', 'Nineteen forty one. Hwan wants to spy for Britain. They say no. Three times.', 'So he goes to the Germans, and says: send me to London!', 'They say yes. But Hwan never goes to London. He sits in Portugal, with a tourist guide, and makes everything up.', 'He even writes that men in Glasgow would do anything for a leeter of wine. In Scotland!', 'And the Germans believe him.', 'So he invents a helper. Then another. In the end, he has twenty seven. Not one of them exists. And the Germans pay for them all.', 'One day, a fake agent misses big news. Hwan says he got sick. Then, that he died.', 'So the Germans agree to pay a pension. To his widow. Who also does not exist.', 'By now, Britain has finally hired him.', 'Then comes D-Day. Hwan tells the Germans: Normandy is only a trick! And they keep whole divisions waiting in the wrong place.', 'For that, Germany gives him a medal. And so does Britain.']

st=T.get_voice_style("M5");m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);t=.15;out=[np.zeros(int(.15*SR))];M=[]
for l in L:
    w,_=T.synthesize(l,st,total_steps=16,speed=1.12,lang="en",silence_duration=.22);a=np.asarray(w).ravel();on=np.where(np.abs(a)>.01)[0];a=a[max(0,on[0]-2500):on[-1]+4000].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    x,_=m.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);M.append(dict(s=t,e=t+len(a)/SR,w=[(q.word.strip().lower().strip(".,:?!'"),float(q.start)+t) for y in x for q in y.words]));print(round(t,1),round(t+len(a)/SR,1)," ".join(q[0] for q in M[-1]["w"]))
    out+=[a,np.zeros(int(.2*SR))];t+=len(a)/SR+.2
np.save("vo.npy",np.concatenate(out));json.dump(M,open("vo.json","w"))
print(t)
