import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
import re
SR=44100;v=np.load("vo.npy");M=json.load(open("vo.json"));D=M[-1]["e"]+1.0;n=int(D*SR);x=np.zeros(n);r=np.random.default_rng(1);f=lambda m:440*2**((m-69)/12)
def add(a,t,g,o=x):
    i=int(max(t,0)*SR);e=min(n,i+len(a))
    if i<n:o[i:e]+=a[:e-i]*g
def lute(m,d=2.2):
    p=int(SR/f(m));b=r.uniform(-1,1,p);b=np.convolve(b,np.ones(5)/5,"same");o=np.zeros(int(d*SR));
    for k in range(0,len(o),p):
        q=min(p,len(o)-k);o[k:k+q]=b[:q];b=.4985*(b+np.roll(b,1))
    return o
def pad(ms,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(t/1.2,1)*np.minimum((d-t)/1.2,1);return sum(np.sin(2*np.pi*f(m)*t*(1+q)+m)*.5 for m in ms for q in(-.0015,.0015))*e
def bass(m,d=.5):
    q=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f(m)*q)+.45*np.sin(4*np.pi*f(m)*q)+.2*np.sin(6*np.pi*f(m)*q))*np.exp(-q*5)*np.minimum(q/.004,1)
B=60/124;SW=.64
W_=[(38,41,45,44),(43,46,50,49),(38,41,45,47),(45,43,40,37),(38,41,45,44),(43,46,50,47),(46,45,44,43),(45,43,40,37)]
CO=[(57,60,65),(58,62,65),(57,60,65),(55,61,64),(57,60,65),(58,62,65),(56,62,65),(55,61,64)]
ME=[(0,74),(.5,77),(1.5,76),(2.5,74),None,(1,74),(1.5,72),(2.5,70)],[(0,69),(1,68),(1.5,69),(3,65)],[(0,74),(.5,77),(1.5,81),(2.5,80)],[(0,79),(1,77),(1.5,76),(2.5,73),(3,74)]
t=0;i=0;sg=lambda b:int(b)+(SW if b%1 else 0)
while t<D:
    for q,a in enumerate(W_[i%8]):add(bass(a),t+q*B,.42)
    for b in(.5,2.5) if i%2 else (1.5,3.5):
        for a in CO[i%8]:add(lute(a,.5),t+sg(b)*B,.2)
    if i>1:
        for z in ME[i%4]:
            if z:add(lute(z[1],1.1),t+sg(z[0])*B,.26)
    for q in range(4):
        d_=int(.2*SR);nz=sosfilt(butter(2,3500,"high",fs=SR,output="sos"),r.normal(size=d_));add(nz*np.exp(-np.arange(d_)/SR*(16 if q%2 else 26)),t+q*B,.07 if q%2 else .04)
        if q%2:add(nz*np.exp(-np.arange(d_)/SR*40),t+(q+SW)*B,.04)
    t+=4*B;i+=1
ZV="../zvuk.py" if __import__("os").path.exists("../zvuk.py") else "../lik/zvuk.py";exec(open(ZV).read());exec(open("zvuci.py").read())
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.36+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
