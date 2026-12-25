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
B=60/104;P=[(52,59,64,67),(50,57,62,66),(48,55,60,64),(47,54,59,63),(52,59,64,67),(55,59,62,67),(48,55,60,64),(47,54,59,63)];mel=[76,77,76,None,79,None,76,74, 74,None,76,74,71,None,74,None, 72,74,72,None,76,74,72,71, 71,None,75,None,78,75,71,None, 83,None,81,79,76,None,79,76, 79,None,83,81,79,None,74,None, 76,72,76,None,79,76,72,None, 71,75,78,None,71,None,None,None];t=0;i=0
while t<D:
    c=P[i%8];add(pad(c[:3],4*B+1),t,.05);add(lute(c[0]-12,3),t,.5)
    for j,k in enumerate((0,2,3,2,1,2,3,2)):add(lute(c[k]),t+j*B/2+r.uniform(0,.012),.22)
    if 1:
        for j in range(8):
            m=mel[(i%8)*8+j]
            if m:add(lute(m,1.8),t+j*B/2,.26)
    if i>0:
        for j in(1,3):d_=int(.09*SR);add(r.normal(size=d_)*np.exp(-np.arange(d_)/SR*60),t+j*B,.05)
        for j in(0,2):d_=int(.22*SR);td_=np.arange(d_)/SR;add(np.sin(2*np.pi*(62*td_+3*np.exp(-td_*30)*-1))*np.exp(-td_*16),t+j*B,.5)
    t+=4*B;i+=1
ZV="../zvuk.py" if __import__("os").path.exists("../zvuk.py") else "../lik/zvuk.py";exec(open(ZV).read());exec(open("zvuci.py").read())
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.36+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
