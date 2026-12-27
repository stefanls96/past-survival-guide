# the cut above falls in the middle of "be|cause"; turn the loop 6 frames, so the video starts exactly at "there"
import numpy as np,json
v=np.load("vo.npy");k=6*44100//30;np.save("vo.npy",np.concatenate([v[k:],v[:k]]));M=json.load(open("vo.json"));E_=M[-1]["e"];d=.2
for m in M:m["s"]=max(0,m["s"]-d);m["e"]-=d;m["w"]=[[a,max(0,b-d)] for a,b in m["w"]]
M[-1]["e"]=E_;json.dump(M,open("vo.json","w"))
