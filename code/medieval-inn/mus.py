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
B=60/112;P=[(50,57,62,65),(48,55,60,64),(50,57,62,65),(45,52,57,61),(53,60,65,69),(48,55,60,64),(46,53,58,62),(45,52,57,61)];mel=[74,None,77,79,81,None,79,77, 76,None,72,74,76,None,79,76, 77,76,74,None,81,79,77,None, 76,77,76,73,69,None,73,None, 81,None,84,82,81,79,77,None, 79,None,76,77,79,None,76,72, 74,75,77,None,74,72,70,None, 69,None,73,76,81,None,None,None];t=0;i=0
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
fx=np.zeros(n)
def W(i,w,k=0):
    z=[q[1] for q in M[i]["w"] if q[0].startswith(w)];return z[min(k,len(z)-1)]
def sw(f0,f1,d,g,t,vib=0):
    q=np.arange(int(d*SR))/SR;fr=f0*(f1/f0)**(q/d)*(1+vib*np.sin(2*np.pi*22*q));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(q/d,1))**.6,t,g,fx)
pop=lambda t,g=.13:sw(420,980,.08,g,t)
def noise(lo,hi,d,g,t,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));add(w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2),t,g,fx)
for s in M[1:]:noise(400,2600,.35,.12,s["s"]-.35)
sw(160,520,.35,.16,W(0,"these")-.1)
for k in(W(1,"fleas"),W(1,"lice"),W(1,"very"),W(3,"real"),W(3,"teach"),W(5,"wash"),W(5,"rub"),W(6,"normal")-.3):pop(k)
for k in range(3):sw(300,700,.16,.12,W(1,"clean")+k*.42,.05)
for k in range(5):sw(2300+300*(k%2),2900,.09,.05,W(2,"mice")+k*.11)
sw(95,48,.5,.34,W(2,"rats")-.1);noise(60,500,.4,.3,W(2,"rats")-.1,9);noise(900,6000,.12,.4,W(2,"traps")-.05,40)
for k in range(8):noise(2200,7000,.09,.13,W(4,"scratched")-.05+k*.14)
for k in range(5):sw(500+90*k,900+90*k,.07,.05,W(4,"bled")-.5+k*.13)
for k in range(3):noise(500,2500,.3,.10,W(5,"wash")+k*.4)
sw(300,110,.8,.13,W(5,"waiting")-.2,.03)
for k in range(2):noise(300,1500,.5,.12,W(6,"horses")-.1+k*.3);sw(520,300,.45,.05,W(6,"horses")+k*.3,.09)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
