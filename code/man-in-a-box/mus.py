import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
import re
SR=44100;v=np.load("vo.npy");M=json.load(open("vo.json"));D=58.0;n=int(D*SR);x=np.zeros(n);r=np.random.default_rng(1);f=lambda m:440*2**((m-69)/12)
def add(a,t,g,o=x):
    # wraps past the end, so the music and effects loop without a gap
    i=int(round(t*SR))%n
    while len(a):e=min(n-i,len(a));o[i:i+e]+=a[:e]*g;a=a[e:];i=0
def lute(m,d=2.2):
    p=int(SR/f(m));b=r.uniform(-1,1,p);b=np.convolve(b,np.ones(5)/5,"same");o=np.zeros(int(d*SR));
    for k in range(0,len(o),p):
        q=min(p,len(o)-k);o[k:k+q]=b[:q];b=.4985*(b+np.roll(b,1))
    return o
def pad(ms,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(t/1.2,1)*np.minimum((d-t)/1.2,1);return sum(np.sin(2*np.pi*f(m)*t*(1+q)+m)*.5 for m in ms for q in(-.0015,.0015))*e
def low(m,d=2.6):
    q=np.arange(int(d*SR))/SR;v=sum(np.sin(2*np.pi*f(m)*h*q*(1+.0008*h))/h**1.3 for h in(1,2,3,4,5));return v*np.minimum(q/.12,1)*np.minimum((d-q)/.5,1)*.5
BAR=D/24;B=BAR/4
CH_=[(45,60,64,69),(45,60,64,69),(41,60,65,69),(43,59,62,67),(45,60,64,69),(40,59,64,68),(41,57,60,65),(43,59,62,67)]
END_=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65),(48,60,64,67),(43,59,62,67),(40,59,64,68),(40,59,64,68)]
SEQ=CH_+CH_+END_
MEL=[(0,76),(1.5,74),(2,72),None],[(0,69),(2,72)],[(0,72),(1,74),(2,72),(3,69)],[(0,71),(2,67)]
for i,c in enumerate(SEQ):
    t=i*BAR;s_=.4 if 11.4<t<13.4 or 33.5<t<36.2 else 1
    add(low(c[0]-12+(12 if c[0]<41 else 0),BAR+.4),t,.16);add(pad(c[1:],BAR+1),t,.035)
    for j,k in enumerate((0,1,2,3,2,1,2,3)):add(lute(c[k]-(12 if k==0 else 0),1.8),t+j*B/2+r.uniform(0,.01),.30*s_)
    if i%8>1:
        for q in MEL[i%4]:
            if q:add(lute(q[1]+(3 if i>15 and q[1]==76 else 0),1.8),t+q[0]*B,.26*s_)
    if 4<=i<14 or i>=16:
        for q in(0,2):d_=int(.2*SR);td_=np.arange(d_)/SR;add(np.sin(2*np.pi*(58*td_))*np.exp(-td_*18),t+q*B,.4*s_)
        for q in(1,3):d_=int(.07*SR);add(r.normal(size=d_)*np.exp(-np.arange(d_)/SR*70),t+q*B,.03*s_)
fx=np.zeros(n)
def W(i,w,k=0):
    z=[q[1] for q in M[i]["w"] if q[0].startswith(w)];return z[min(k,len(z)-1)]
def sw(f0,f1,d,g,t,vib=0):
    q=np.arange(int(d*SR))/SR;fr=f0*(f1/f0)**(q/d)*(1+vib*np.sin(2*np.pi*22*q));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(q/d,1))**.6,t,g,fx)
pop=lambda t,g=.13:sw(420,980,.08,g,t)
def noise(lo,hi,d,g,t,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));add(w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2),t,g,fx)
for s in M[1:]:noise(400,2600,.3,.09,s["s"]-.3)
wood=lambda t,g=.4:(sw(210,120,.09,g,t),noise(300,1800,.07,g*.6,t,45))
def bell(t,g=.07,fs=(523,659,784,1046)):
    for q,h in enumerate(fs):z=np.arange(int(.6*SR))/SR;add(np.sin(2*np.pi*h*z)*np.exp(-z*6),t+q*.06,g,fx)
wood(W(0,"box")+.05,.25);pop(W(0,"own")-.1)
for q in range(4):z=np.arange(int(.2*SR))/SR;add((np.sin(2*np.pi*2900*z)+np.sin(2*np.pi*4100*z))*np.exp(-z*24),W(1,"paid")-.05+q*.1,.05,fx)
sw(120,48,.7,.4,W(2,"sold")-.1);bell(W(3,"crazy")-.1,.05);wood(W(3,"mail")-.1);pop(W(4,"three")-.1);sw(200,90,.25,.25,W(4,"henry")-.1)
for q in range(5):wood(M[5]["s"]+.15+q*.39,.38)
pop(W(5,"some")-.1);[pop(W(5,"three")-.1+q*.12) for q in range(3)];wood(W(5,"this")-.1,.5)
sw(300,900,.5,.16,M[6]["s"]+.05);wood(M[6]["s"]+.65,.6);sw(700,180,.6,.16,W(7,"upside")-.1)
for q in range(9):sw(62,44,.12,.55,W(7,"cannot")+q*.62);sw(56,40,.12,.4,W(7,"cannot")+.17+q*.62)
sw(300,900,.4,.16,M[10]["s"]+.15);wood(M[10]["s"]+.62,.6);wood(W(10,"sit")-.05,.35);wood(W(10,"sit")+.08,.35);bell(W(10,"saves")-.15)
for q in range(3):wood(W(11,"knocks")-.1+q*.19,.55)
pop(W(11,"is")-.1);pop(W(11,"all",1)-.1);noise(300,2500,.5,.25,M[12]["s"]-.1,5);bell(M[12]["s"]+.25,.09);pop(W(12,"how")-.1);pop(W(13,"two")-.1)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());xx_=np.concatenate([x,x]);x=.9*x+.18*fftconvolve(xx_,ir)[n:2*n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
