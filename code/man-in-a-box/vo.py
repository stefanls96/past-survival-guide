import numpy as np,json,librosa,sys
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
# Kokoro model files (kokoro-v1.0.onnx, voices-v1.0.bin) come from the kokoro-onnx releases page on GitHub
import os;K=os.environ.get("KOKORO","../am");T=Kokoro(K+"/kokoro-v1.0.onnx",K+"/voices-v1.0.bin");SR=44100
L=["There was a living man in this box. And it was his own idea.",
"Virginia, eighteen forty nine. Henry Brown is enslaved. He paid money, so his wife and children would not be sold.",
"They were sold anyway.",
"So he makes a crazy plan. He will mail himself to freedom.",
"The box is three feet long. Henry weighs two hundred pounds.",
"His friends nail it shut. He gets some water, and three air holes. And on the box, it says: this side up.",
"Nobody reads it.",
"They put him upside down. The blood rushes to his head. And he cannot make a sound.",
"He is sure that he will die.",
"Then, he hears two men. They are tired. They want to sit down.",
"So they tip the box over, and sit on it. And that saves his life.",
"Twenty seven hours later, somebody knocks. Is all right in there? And the box answers: all right, sir!",
"Henry stands up, reaches out his hand, and says: How do you do, gentlemen?",
"And those two tired men? They had no idea, that"]
G=[.2]*len(L);G[2]=.45;G[6]=.4;G[8]=.35
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);t=.05;out=[np.zeros(int(.05*SR))];M=[]
for l,g in zip(L,G):
    a,sr=T.create(l,voice="am_michael",speed=1.08,lang="en-us");a=librosa.resample(np.asarray(a),orig_sr=sr,target_sr=SR);on=np.where(np.abs(a)>.008)[0];a=a[max(0,on[0]-1500):on[-1]+2500].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    x,_=m.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language="en",word_timestamps=True);M.append(dict(s=t,e=t+len(a)/SR,w=[(q.word.strip().lower().strip(".,:?!'"),float(q.start)+t) for y in x for q in y.words]));print(round(t,1),round(t+len(a)/SR,1)," ".join(q[0] for q in M[-1]["w"]))
    out+=[a,np.zeros(int(g*SR))];t+=len(a)/SR+g
np.save("vo.npy",np.concatenate(out));json.dump(M,open("vo.json","w"));print(t)
