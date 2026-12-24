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
fx=np.zeros(n)
def W(i,w,k=0):
    z=[q[1] for q in M[i]["w"] if q[0].startswith(w)];return z[min(k,len(z)-1)]
def sw(f0,f1,d,g,t,vib=0):
    q=np.arange(int(d*SR))/SR;fr=f0*(f1/f0)**(q/d)*(1+vib*np.sin(2*np.pi*22*q));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(q/d,1))**.6,t,g,fx)
pop=lambda t,g=.13:sw(420,980,.08,g,t)
def noise(lo,hi,d,g,t,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));add(w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2),t,g,fx)
for s in M[1:]:noise(400,2600,.3,.10,s["s"]-.3)
def bell(t,g=.07,fs=(523,659,784,1046)):
    for q,h in enumerate(fs):z=np.arange(int(.6*SR))/SR;add(np.sin(2*np.pi*h*z)*np.exp(-z*6),t+q*.06,g,fx)
thud=lambda t,g=.4:(sw(170,55,.28,g,t),noise(200,2200,.1,g*.5,t,30))
bell(.05);bell(W(0,"britain")-.45);sw(300,900,.3,.12,W(0,"same")-.2)
pop(W(1,"wants")-.1)
for q in("no","three","times"):thud(W(1,q)-.06)
pop(W(2,"send")-.15);bell(W(3,"yes")-.1);thud(W(3,"london")-.1,.3);pop(W(3,"tourist")-.15);pop(W(3,"makes")-.1)
for q in("men","glasgow","anything","wine"):pop(W(4,q)-.12)
for q in range(3):z=np.arange(int(.5*SR))/SR;add(np.sin(2*np.pi*(2100+q*310)*z)*np.exp(-z*9),W(4,"in",1)+q*.12,.06,fx)
pop(W(6,"helper")-.25);pop(W(6,"another")-.2)
a0=W(6,"end")-.4;a1=[q[1] for q in M[6]["w"] if q[0].startswith(("27","twenty"))][0]
for q in range(14):sw(420+45*q,700+60*q,.05,.08,a0+(a1-a0)*q/14)
sw(900,120,.6,.2,W(6,"not")-.05)
for q in range(12):z=np.arange(int(.2*SR))/SR;add((np.sin(2*np.pi*2900*z)+np.sin(2*np.pi*4100*z))*np.exp(-z*24),W(6,"pay")-.4+q*.13+r.uniform(0,.04),.045,fx)
sw(500,200,.35,.16,W(7,"misses")-.1);sw(330,250,.5,.14,W(7,"sick")-.2,.05);thud(W(7,"died")-.15,.45)
pop(W(8,"widow")-.25);sw(800,150,.5,.18,W(8,"exist")-.15);bell(W(9,"hired")-.2)
for q in range(4):thud(W(10,"d")-.1+q*.33,.28)
for q in range(5):sw(1250,1250,.05,.05,W(10,"tells")-.1+q*.11)
pop(W(10,"normandy")-.15);sw(420,130,.5,.2,W(10,"wrong")-.2);bell(W(11,"medal")-.35);bell(W(11,"and")-.15,.08)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
