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
B=60/126;P=[(48,60,64,67),(53,60,65,69),(48,60,64,67),(55,59,62,67),(57,60,64,69),(53,60,65,69),(50,57,62,65),(55,59,62,67)];mel=[79,None,76,79,84,None,83,81, 81,None,77,81,84,83,81,None, 79,76,79,None,83,84,88,None, 86,83,79,None,83,None,79,None, 88,None,84,81,84,None,83,81, 84,81,77,None,81,83,84,None, 81,77,74,77,81,None,84,81, 83,None,86,None,79,None,None,None];t=0;i=0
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
# sleigh bells in the beat
for q in range(int(D/(60/126))):
    if q>7:
        for h in(5200,6900,8300):
            z=np.arange(int(.09*SR))/SR;add(np.sin(2*np.pi*h*z)*np.exp(-z*55),q*60/126,.018 if q%2 else .03,fx)
sw(700,180,.35,.2,W(0,"you")-.15)
for k in(W(1,"1647"),W(1,"normal"),W(2,"shops"),W(2,"holly"),W(3,"canterbury"),W(4,"football")-.35):pop(k)
sw(260,90,.4,.22,W(1,"cancelled")-.05);sw(260,90,.4,.22,W(2,"not")-.1);noise(200,1400,.12,.4,W(3,"closes")-.1,35);noise(120,900,.2,.45,W(3,"stocks")-.2,22)
for k in range(7):sw(280+70*(k%3),420+90*(k%3),.5,.035,W(4,"crowd")+k*.12,.04)
for k in range(9):noise(500,1900,.5,.07,W(4,"town")-.2+k*.22);sw(140,70,.12,.2,W(4,"town")-.1+k*.36)
noise(2500,9000,.5,.4,W(5,"smashed"),9);noise(4000,11000,.7,.2,W(5,"smashed")+.05,6)
sw(150,55,.25,.45,W(5,"knocked")-.05)
for k in range(3):sw(1500+300*k,1900+300*k,.18,.05,W(5,"knocked")+.35+k*.18,.05)
for k in range(8):pop(W(5,"holly")-.1+k*.1,.08)
sw(400,900,.3,.1,W(6,"most")-.1);sw(140,70,.12,.2,W(7,"play"))
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
