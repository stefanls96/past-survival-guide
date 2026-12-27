"""narration of the short: the same lines (and the same takes) as in the long video, plus a new end that runs into the first sentence"""
import os,sys
L=os.path.abspath("../viking-diary");sys.path.insert(0,L);_a=sys.argv;sys.argv=["vo.py"];_c=os.getcwd()
exec(open(L+"/vo.py").read().split("\nif len(sys.argv)>1:\n")[0]);os.chdir(L)
LOOP="Because";F0="There are twelve Vikings in this tent. And one bowl of water."
S=[("n",F0,.22),
("n","The first one washes his face in it. Then his hair. Then he blows his nose in it. And then he spits.",.25),
("f","And he passes it to the next man.",.25),
("n","And that man does exactly the same thing. In the same water.",.22),
("d","I've been counting. I'm number thirteen.",.50),
("n","It's at number nine now. Number nine has a cold.",.35),
("w","Number ten. Number eleven.",.25),
("n","I've crossed deserts. I've crossed frozen rivers. And I have never been this scared.",.30),
("w","Number twelve.",.35),
("n","And the girl walks up to me, and she holds it out. And everybody's looking.",.35),
("n","So I take the bowl. And I look inside. //w And something in there looks back at me.",1.25),
("n","The whole story is on our YouTube channel. Like, share, subscribe, and pray for me.",.18)]
def obr(a,db):
    a=librosa.resample(a,orig_sr=24000,target_sr=SR);on=np.where(np.abs(a)>.01*np.abs(a).max())[0];a=a[max(0,on[0]-900):on[-1]+2600].copy();a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())*10**(db/20);z=np.linspace(0,1,500);a[:500]*=z;a[-1500:]*=np.linspace(1,0,1500);return a
full=obr(*get("n","Because there are twelve Vikings in this tent. And one bowl of water.")[:2]);tt,mi,_=times(full,("Because "+F0).split());c0=int(tt[1]*SR);i0=max(0,c0-int(.10*SR));e=np.convolve(full[i0:c0+int(.05*SR)]**2,np.ones(300)/300,"same");cut=i0+int(np.argmin(e[150:-150]))+150;print("cut",cut/SR,"word",c0/SR,"level",float(np.sqrt(e.min())),mi)
M=[];O=[];TX=[];t=0.
def put(a,m,tx,T0,g):
    global t
    M.append(dict(s=t,e=t+len(a)/SR,who=m,w=[(cl(q),t+z) for q,z in zip(tx.split(),T0)]));O.extend([a,np.zeros(int(g*SR))]);t+=len(a)/SR+int(g*SR)/SR;TX.append(tx)
put(full[cut:],"n",F0,[max(0,z-cut/SR) for z in tt[1:]],S[0][2])
for m,tx,g in S[1:]:
    a,db,s=get(m,tx);a=obr(a,db);tx=re.sub(r"//. ","",tx);T0,mi,h=times(a,tx.split());print(f"{t:5.1f}",tx[:60],("MISSING "+str(mi)+" ".join(h)) if mi else "",flush=True);put(a,m,tx,T0,g)
put(full[:cut],"n",LOOP,[tt[0]],0);v_=np.concatenate(O);n=int(np.ceil(t*30));d=n/30-t;v_=np.concatenate([v_[:-cut],np.zeros(n*SR//30-len(v_)),v_[-cut:]]);M[-1]["s"]+=d;M[-1]["e"]+=d;M[-1]["w"]=[(a,b+d) for a,b in M[-1]["w"]]
os.chdir(_c);np.save("vo.npy",v_.astype(np.float32));json.dump(M,open("vo.json","w"));json.dump(TX,open("txt.json","w"));print("length",n/30)
exec(open("okreni.py").read())
