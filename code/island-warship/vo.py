import supertonic,numpy as np,json,soundfile as sf,librosa
from faster_whisper import WhisperModel
T=supertonic.TTS();SR=44100
L=['This island is a warship. And its captain hopes that nobody will notice.', 'March, nineteen forty two. The Japanese navy is everywhere. Four Dutch ships must escape to Australia.', 'The first one never leaves. Its own crew sinks it.', 'On the fourth one, Captain Van Meert tells his men: if you want to go, go.', 'Then, he gives the others the craziest order of their lives. Cut down trees!', 'They cover the whole ship in branches. They paint the hull to look like rocks. And the ship becomes an island.', 'There is just one problem. Islands do not move.', 'So by day, they stay near the shore, and freeze. And at night, the island runs away.', 'The other two ships go without branches. The Japanese sink one. The other is sunk by its own crew.', 'Only the island is left.', 'Day after day, planes search the sea for ships. They see water. They see a beach. They see an island.', 'Eight days later, the island arrives in Australia.', 'Four ships. Only one made it. Because nobody noticed, that']

st=T.get_voice_style("M5");m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);t=.05;out=[np.zeros(int(.05*SR))];M=[]
for l in L:
    w,_=T.synthesize(l,st,total_steps=16,speed=1.12,lang="en",silence_duration=.22);a=np.asarray(w).ravel();on=np.where(np.abs(a)>.01)[0];a=a[max(0,on[0]-2500):on[-1]+4000].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    x,_=m.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);M.append(dict(s=t,e=t+len(a)/SR,w=[(q.word.strip().lower().strip(".,:?!'"),float(q.start)+t) for y in x for q in y.words]));print(round(t,1),round(t+len(a)/SR,1)," ".join(q[0] for q in M[-1]["w"]))
    out+=[a,np.zeros(int(.2*SR))];t+=len(a)/SR+.2
np.save("vo.npy",np.concatenate(out));json.dump(M,open("vo.json","w"))
print(t)
