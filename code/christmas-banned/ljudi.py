# short crowd sounds, layered from several voices
import supertonic,numpy as np
T=supertonic.TTS();SR=44100;o={}
def say(v,s,sp):
    w,_=T.synthesize(s,T.get_voice_style(v),total_steps=10,speed=sp,lang="en",silence_duration=.05);a=np.asarray(w).ravel();on=np.where(np.abs(a)>.02)[0];a=a[on[0]:on[-1]+3000];return a/np.abs(a).max()
def mixv(L,spread,n):
    r=np.random.default_rng(4);x=np.zeros(int(n*SR))
    for k,(v,s,sp) in enumerate(L):
        a=say(v,s,sp);f=r.uniform(.94,1.07);a=np.interp(np.arange(0,len(a),f),np.arange(len(a)),a);i=int(r.uniform(0,spread)*SR);e=min(len(x),i+len(a));x[i:e]+=a[:e-i]*r.uniform(.6,1)
    return x/np.sqrt((x**2).mean()+1e-9)*.1
V=["M1","M2","M3","M4","F1","F2","F3","F4","F5"]
o["gasp"]=mixv([(v,"Oh!" if k%2 else "What?",1.15) for k,v in enumerate(V[:7])],.16,.9)
o["cheer"]=mixv([(v,q,1.0+.05*(k%3)) for k,v in enumerate(V) for q in(("Hooray!","Yeah!") if k%2 else ("Yeah!","Hey!"))],.55,1.9)
o["ooh"]=mixv([(v,"Ooooh!",.95) for v in V],.18,1.2)
o["mur"]=mixv([(v,s,1.1) for v,s in zip(V,["What is this about?","No Christmas at all?","That cannot be right.","He closed the shop.","Look at him.","This is not fair.","Who does he think he is?","We want Christmas.","Come on then."])],.5,2.2)
o["haha"]=mixv([(v,"Ha ha ha ha!",1.1) for v in V[:8]],.3,1.6)
o["party"]=mixv([(v,s,1.05) for v,s in zip(V,["Merry Christmas!","Cheers!","Merry Christmas everyone!","Cheers my friend!","Merry Christmas!","Happy Christmas!","Cheers!","Merry Christmas!","To Christmas!"])],.5,2.4)
np.savez("ljudi.npz",**o);print({k:len(v)/SR for k,v in o.items()})
