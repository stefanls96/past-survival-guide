"""music and mix for looping videos: everything wraps past the end, so the last second runs into the first"""
import numpy as np,json,soundfile as sf,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;v=np.load("vo.npy");M=json.load(open("vo.json"));D=len(v)/SR;n=len(v);x=np.zeros(n);r=np.random.default_rng(1);f=lambda m:440*2**((m-69)/12);HERE=os.path.dirname(os.path.abspath(__file__))
def add(a,t,g,o=x):
    i=int(round(t*SR))%n
    while len(a):e=min(n-i,len(a));o[i:i+e]+=a[:e]*g;a=a[e:];i=0
def lute(m,d=2.2):
    p=int(SR/f(m));b=r.uniform(-1,1,p);b=np.convolve(b,np.ones(5)/5,"same");o=np.zeros(int(d*SR))
    for k in range(0,len(o),p):q=min(p,len(o)-k);o[k:k+q]=b[:q];b=.4985*(b+np.roll(b,1))
    return o*np.minimum(1,(len(o)-np.arange(len(o)))/(.05*SR))
def pad(ms,d):t=np.arange(int(d*SR))/SR;e=np.minimum(t/1.2,1)*np.minimum((d-t)/1.2,1);return sum(np.sin(2*np.pi*f(m)*t*(1+q)+m)*.5 for m in ms for q in(-.0015,.0015))*e
def low(m,d=2.6):q=np.arange(int(d*SR))/SR;v_=sum(np.sin(2*np.pi*f(m)*h*q*(1+.0008*h))/h**1.3 for h in(1,2,3,4,5));return v_*np.minimum(q/.12,1)*np.minimum((d-q)/.5,1)*.5
def bass(m,d=.5):q=np.arange(int(d*SR))/SR;return(np.sin(2*np.pi*f(m)*q)+.45*np.sin(4*np.pi*f(m)*q)+.2*np.sin(6*np.pi*f(m)*q))*np.exp(-q*5)*np.minimum(q/.004,1)
def kick(t,g):q=np.arange(int(.2*SR))/SR;add(np.sin(2*np.pi*58*q)*np.exp(-q*18),t,g)
def hat(t,g,dec=70):q=int(.12*SR);add(sosfilt(butter(2,3500,"high",fs=SR,output="sos"),r.normal(size=q))*np.exp(-np.arange(q)/SR*dec),t,g)
def zavrsi(gm=.36,mute=()):
    """effects from zvuci.py, a little room, music goes down under the voice"""
    global x
    g=globals();ZV=HERE+"/zvuk.py";g["ZV"]=ZV;exec(open(ZV).read(),g);exec(open("zvuci.py").read(),g);fx=g["fx"]
    ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());y=.9*x+.18*fftconvolve(np.concatenate([x,x]),ir)[n:2*n]
    env=np.convolve(np.abs(np.concatenate([v[-44100:],v,v[:44100]])[::441]),np.ones(40)/40,"same")[100:-100];dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
    for a,b,k in mute:
        q=np.arange(n)/SR;dk*=1-(1-k)*np.clip(np.minimum((q-a)/.15,(b-q)/.25),0,1)
    y*=.1/np.sqrt((y**2).mean())*dk;o=np.tanh((v*1.7+y*gm+fx)*1.1);sf.write("mix.wav",o/np.abs(o).max()*.9,SR);print("mix",round(D,2),"seam",abs(o[0]-o[-1]))
