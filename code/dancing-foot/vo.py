"""narration of the short: lines cut out of the finished voice of the long video (../dancing-plague/vo.npy)"""
import numpy as np,json
SR=44100;L="../dancing-plague/";V=np.load(L+"vo.npy");M0=json.load(open(L+"vo.json"));X=json.load(open(L+"txt.json"))
# line, number of words (None = all), silence after
S=[(0,None,.38),(1,None,.42),(8,None,.45),(9,None,.75),(14,7,.40),(17,None,.55),(28,None,.85),(36,None,.40),(37,None,.45),(38,None,.85),(39,None,3.3),(40,None,1.15)]
M=[];O=[np.zeros(int(.07*SR))];t=int(.07*SR)/SR;TX=[]
for i,k,g in S:
    m=M0[i];s,e=m["s"],m["e"];W=m["w"];tx=X[i].split()
    if k:                                                              # the line ends after k words, in the quietest place before the next one
        b=W[k][1];z=V[int((b-.45)*SR):int((b+.05)*SR)];q=np.convolve(z**2,np.ones(900)/900,"same")[450:-450];e=b-.45+(450+int(np.argmin(q)))/SR;W=W[:k];tx=tx[:k];print(" ".join(tx),"cut level",float(np.sqrt(q.min())))
    a=V[int(s*SR):int(e*SR)].copy();a[:300]*=np.linspace(0,1,300);a[-1200:]*=np.linspace(1,0,1200)
    M.append(dict(s=t,e=t+len(a)/SR,who="n",w=[(c,t+x-s) for c,x in W]));O+=[a,np.zeros(int(g*SR))];t+=len(a)/SR+int(g*SR)/SR;TX.append(" ".join(tx))
v=np.concatenate(O);n=int(np.ceil(t*30));v=np.concatenate([v,np.zeros(max(0,n*SR//30-len(v)))])[:n*SR//30];np.save("vo.npy",v.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump(TX,open("txt.json","w"));json.dump(n/30,open("kraj.json","w"));print("length",n/30)
