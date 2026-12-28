"""python3 ../lik/pauza.py LINE [seconds=2.0]: adds silence after a line of vo.json (room for LIKE, SHARE, FOLLOW) without recording anything again"""
import numpy as np,json,sys
i=int(sys.argv[1]);n=round(float(sys.argv[2] if len(sys.argv)>2 else 2.0)*30);M=json.load(open("vo.json"));v=np.load("vo.npy");x=n/30
if M[i+1]["s"]-M[i]["e"]>1.5:raise SystemExit("there is a pause already")
k=int((M[i]["e"]+(M[i+1]["s"]-M[i]["e"])/2)*44100);np.save("vo.npy",np.concatenate([v[:k],np.zeros(n*1470,v.dtype),v[k:]]))
for m in M[i+1:]:m["s"]+=x;m["e"]+=x;m["w"]=[(a,b+x) for a,b in m["w"]]
json.dump(M,open("vo.json","w"));print("pause",round(M[i+1]["s"]-M[i]["e"],2),"length",(len(v)+n*1470)/44100)
