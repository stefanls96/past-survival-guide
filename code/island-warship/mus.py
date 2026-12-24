import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
import re
SR=44100;v=np.load("vo.npy");M=json.load(open("vo.json"));D=1721/30;n=int(D*SR);x=np.zeros(n);r=np.random.default_rng(1);f=lambda m:440*2**((m-69)/12)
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
def mar(m,d=.7):
    q=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f(m)*q)+.35*np.sin(2*np.pi*f(m)*4*q)*np.exp(-q*18))*np.exp(-q*7)*np.minimum(q/.003,1)
BAR=D/28;B=BAR/4
P1=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,56,59,64)];P2=[(48,55,60,64),(43,55,59,62),(45,57,60,64),(41,57,60,65)]
SEQ=P1*3+P2*2+P1+P2
ME=[[(0,76),(.5,72),(1,69),(2,72),(2.5,71),(3,69)],[(0,77),(1,76),(1.5,74),(2,72)],[(0,74),(.5,71),(1,67),(2,71),(3,74)],[(0,76),(1,71),(2,68),(2.5,71),(3,76)]]
MJ=[[(0,79),(.5,76),(1,79),(2,84),(3,79)],[(0,79),(1,74),(1.5,79),(2,83)],[(0,81),(.5,76),(1,81),(2,84),(3,81)],[(0,81),(1,77),(1.5,81),(2,79),(3,77)]]
for i,c in enumerate(SEQ):
    t=i*BAR;mj=12<=i<20 or i>=24
    for q,a in((0,c[0]),(1.5,c[0]),(2,c[0]+7),(3.5,c[0]+7)):add(lute(a-12 if a>47 else a,1.4),t+q*B,.42)
    for q in(.5,1,1.75,2.5,3,3.5):
        for a in c[1:]:add(lute(a+12,.5),t+q*B+r.uniform(0,.008),.10)
    add(pad(c[1:],BAR+1),t,.022)
    if i%8>=1 or i>8:
        for q,a in(MJ if mj else ME)[i%4]:add(mar(a),t+q*B,.17)
    for q in(0,2):d_=int(.22*SR);td_=np.arange(d_)/SR;add(np.sin(2*np.pi*(60*td_-3*np.exp(-td_*30)))*np.exp(-td_*16),t+q*B,.42)
    for q in range(8):d_=int(.06*SR);add(r.normal(size=d_)*np.exp(-np.arange(d_)/SR*80),t+q*B/2,.05 if q%2 else .022)
    if i%4==3:
        for q in range(6):add(np.sin(2*np.pi*150*np.arange(int(.1*SR))/SR)*np.exp(-np.arange(int(.1*SR))/SR*30),t+(2.5+q*.25)*B,.22)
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
rust=lambda t,g=.2:noise(2500,8000,.28,g,t)
boom=lambda t,g=.6:(sw(120,38,.9,g,t),noise(60,900,.9,g*.8,t,4))
rust(W(0,"warship")-.15,.3);bell(W(0,"warship")-.05,.06);rust(M[0]["w"][-1][1]-1.6)
sw(180,120,1.4,.14,W(1,"navy")-.1,.02);pop(W(1,"four")-.1);pop(W(1,"must")-.1)
for q in range(8):sw(260+40*(q%3),520,.10,.12,W(2,"its")+.2+q*.17)
pop(W(3,"captain")-.1);pop(W(3,"if")-.1);sw(300,900,.35,.12,W(4,"craziest")-.1)
for q in range(3):wood(W(4,"cut")-.05+q*.39,.5)
noise(300,3000,.6,.3,W(4,"trees")+.25,4)
for q in range(9):rust(M[5]["s"]+.15+q*.2,.16)
for q in range(5):noise(900,3000,.2,.14,W(5,"they",1)+q*.3)
bell(W(5,"becomes")-.1);sw(500,180,.5,.16,W(6,"problem")-.1);pop(W(6,"islands")-.1)
sw(110,95,1.6,.12,W(7,"stay")-.1,.02);sw(300,900,.5,.18,W(7,"runs")-.6);noise(200,1500,1.5,.18,W(7,"island")-.2)
boom(W(8,"japanese")+.2);[sw(260+40*(q%3),520,.10,.11,W(8,"other",1)+.3+q*.17) for q in range(8)];pop(W(9,"island")-.3)
sw(120,85,2.4,.18,W(10,"planes")-.6,.02)
for q in range(3):pop(W(10,"they",q)-.1,.16)
bell(W(11,"australia")-.1,.09)
for q in range(3):wood(M[12]["s"]+.06+q*.16,.45)
bell(W(12,"only")-.2);rust(W(12,"because")-.1,.12)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());xx_=np.concatenate([x,x]);x=.9*x+.18*fftconvolve(xx_,ir)[n:2*n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.42+fx)*1.1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
