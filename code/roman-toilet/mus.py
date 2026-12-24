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
fx=np.zeros(n)
def W(i,w,k=0):
    z=[q[1] for q in M[i]["w"] if q[0].startswith(w)];return z[min(k,len(z)-1)]
def sw(f0,f1,d,g,t,vib=0):
    q=np.arange(int(d*SR))/SR;fr=f0*(f1/f0)**(q/d)*(1+vib*np.sin(2*np.pi*22*q));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(q/d,1))**.6,t,g,fx)
pop=lambda t,g=.13:sw(420,980,.08,g,t)
def noise(lo,hi,d,g,t,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));add(w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2),t,g,fx)
for s in M[1:]:noise(400,2600,.35,.12,s["s"]-.35)
for k in range(12):sw(500+120*(k%4),1100+90*(k%3),.07,.028,.4+k*.31)
sw(180,560,.35,.18,W(0,"stick")-.25)
for k in(W(1,"20"),W(1,"walls")-.3,W(1,"doors")-.3,W(1,"19")-.2,W(3,"wiped")-.15,W(4,"no")-.1,W(5,"round")-.2):pop(k)
sw(260,90,.4,.22,W(2,"no")-.1)
for q,h in enumerate((523,659,784,1046)):z=np.arange(int(.7*SR))/SR;add(np.sin(2*np.pi*h*z)*np.exp(-z*5),W(2,"instead")-.05+q*.07,.07,fx)
for k in range(4):noise(500,2600,.2,.16,W(3,"rinsed")-.1+k*.22)
sw(300,800,.3,.12,W(3,"passed")-.1);sw(600,240,.6,.13,W(4,"but"),.04)
for k in range(8):noise(1500,5000,.12,.09,W(4,"maybe")-.05+k*.24)
for k in range(4):sw(1500+180*k,1300,.06,.10,W(5,"small")-.2+k*.1)
sw(170,60,.35,.35,W(5,"yes")-.08);sw(95,48,.5,.34,W(6,"rats")-.1);sw(2300,2900,.12,.06,W(6,"rats")+.2)
noise(90,1400,1.6,.4,W(6,"flames")-.1,1.6);sw(300,1200,.3,.16,W(6,"flames")-.05)
pop(W(7,"sponge")-.1);sw(1500,1200,.08,.12,W(7,"or")-.05)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
