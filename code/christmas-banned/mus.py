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
EV=json.load(open("ev.json"));CR=np.load("ljudi.npz")
def sfx(a,t,g,o=fx):add(a,t,g,o)
def modes(fs_,d,dec):q=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f0*q+i)*np.exp(-q*dec*(1+.25*i)) for i,(f0,a) in enumerate(fs_))
def nz(lo,hi,d,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));return w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2)
def th(f0,f1,d,dec):q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f1*q+(f0-f1)*(1-np.exp(-q*30))/30))*np.exp(-q*dec)
def korak(t,g=.16):                                    # boot in snow: many tiny cracks and a soft weight
    for k in range(16):noise(1800,6500,.012+.01*r.random(),g*(.4+.8*r.random()),t+.007*k+.004*r.random(),0)
    sfx(th(95,60,.10,40),t+.01,g*.9)
def drvo(t,g=.5,b=1):sfx(modes([(170*b,1),(311*b,.7),(523*b,.45),(890*b,.25)],.35,22),t,g*.45);noise(300,3200,.05,g*.7,t,70);sfx(th(110,55,.22,18),t,g*.7)
def zvon(t,g=.09,b=1150):sfx(modes([(b,1),(b*2.01,.6),(b*2.76,.45),(b*4.1,.25),(b*5.4,.14)],.9,5.5),t,g)
def lopta(t,g=.4,b=1):sfx(th(190*b,75*b,.20,20),t,g);noise(500,2600,.03,g*.5,t,90)
def staklo(t,g=.3):
    noise(2500,11000,.35,g*1.1,t,14)
    for k in range(34):z=t+abs(r.normal())*.16+(.35*r.random() if k>22 else 0);f0=r.uniform(2300,8800);sfx(modes([(f0,1),(f0*1.47,.5)],.22,r.uniform(18,45)),z,g*.16)
def lanac(t,g=.03):[sfx(modes([(r.uniform(3800,7600),1)],.12,40),t+k*.035+.01*r.random(),g) for k in range(7)]
def papir(t,d,g=.10):
    q=int(d*SR);w=sosfilt(butter(2,[2200,9500],"band",fs=SR,output="sos"),r.normal(size=q));e=np.repeat(r.random(q//600+1)**2,600)[:q];sfx(w*e*np.hanning(q)**.4,t,g)
def skripa(t,d,g=.06):q=np.arange(int(d*SR))/SR;fr=240+190*q/d+26*np.sin(2*np.pi*9*q);p=np.cumsum(fr)/SR;w=2*(p%1)-1;w=sosfilt(butter(2,[500,2600],"band",fs=SR,output="sos"),w);sfx(w*np.hanning(len(w))**.5,t,g)
def vetar(t,d,g):q=int(d*SR);w=sosfilt(butter(2,[180,900],"band",fs=SR,output="sos"),r.normal(size=q));w*=1+.6*np.sin(2*np.pi*np.arange(q)/SR*.9);sfx(w*np.hanning(q)**.6,t,g)
def ljudi(k,t,g):sfx(CR[k]*np.minimum(1,(len(CR[k])-np.arange(len(CR[k])))/4000),t,g)
E=EV
for s_ in(5,9,12):noise(500,5200,.24,.16,[0,3.2,6.1,8.3,10.35,14.56,17.66,20.34,22.48,24.34,25.95,27.81,29.55][s_]-.08)
# 0 toast and door
sw(300,620,.16,.07,E["mug"]-.05);pop(E["mug"]+.16,.09)
for k in range(9):noise(1500,6000,.02,.05*r.random(),.3+.11*k)
drvo(E["door"]+.03,.85,.8);drvo(E["door"]+.13,.45,1.1);vetar(E["door"],1.8,.20)
for z in E["steps0"]:sfx(th(140,70,.10,34),z,.22);noise(400,2000,.03,.10,z,80)
sw(900,300,.12,.05,E["door"]+.12)
# 1-2 town crier
for k in range(7):zvon(E["bell"]+k*.185,.075,1150 if k%2 else 1240)
papir(E["roll"],.42,.16);ljudi("mur",4.3,.28)
sfx(th(130,42,.45,9),E["stamp"],.70);drvo(E["stamp"],.35,.7);ljudi("gasp",E["stamp"]+.06,.85)
# 3 working day
for z in E["walk"]:korak(z,.13)
# 4 holly
for q,g in((0,.09),(.16,.06),(.33,.035)):zvon(E["shopsign"]+q,g,2100)
for k in range(5):papir(E["holly"]+.03*k,.16,.10)
pop(E["holly"]+.12,.12);sw(260,80,.32,.22,E["no"]);sfx(th(120,50,.3,12),E["no"]+.02,.45);papir(E["drop"],.4,.13);korak(E["drop"]+.42,.16)
# 5 shutters and sign
sw(500,250,.1,.04,E["sh1"]-.12);drvo(E["sh1"],.60,1.15);drvo(E["sh2"],.75,1.0);drvo(E["flip"]+.06,.22,1.9);lanac(E["flip"],.035)
for k in range(5):noise(1500,5000,.04,.06,E["flip"]+.18+k*.12)
# 6 mayor and stocks
for z in E["steps6"]:korak(z,.20)
lanac(E["steps6"][1],.02);lanac(E["steps6"][3],.02);sw(900,200,.2,.07,E["stocks"]-.2);drvo(E["stocks"],1.0,.62);drvo(E["stocks"]+.07,.5,.8);korak(E["stocks"]+.05,.25);lanac(E["stocks"]+.05,.04)
# 7 crowd gathers
for k in range(9):korak(E["crowd"]+.08*k,.09)
for k in range(4):sfx(th(78,46,.35,9),E["crowd"]+.30*k,.34)
ljudi("mur",E["crowd"]+.05,.42)
# 8 ball
sw(180,760,.40,.10,E["ball"]-.12);ljudi("ooh",E["ball"]+.05,.62)
for k,f0 in enumerate((1567,1975,2349,3135)):sfx(modes([(f0,1),(f0*2,.3)],.6,7),E["ball"]+.18+.05*k,.035)
# 9 wild
for k,z in enumerate(E["hops"]):lopta(z,.42,1+.06*(k%3))
ljudi("cheer",24.40,.60)
# 10 glass
noise(300,1800,.26,.16,E["smash"]-.26);lopta(E["smash"],.55,.9);staklo(E["smash"]+.01,.42);drvo(E["smash"]+.02,.3,1.3);sfx(modes([(4200,1),(6100,.6)],.3,16),E["smash"]+.55,.03)
# 11 mayor falls
sw(700,1400,.28,.06,E["bonk"]-.30);lopta(E["bonk"],.75,1.25);sfx(modes([(420,1),(633,.5),(1010,.25)],.22,24),E["bonk"],.40);sw(500,170,.40,.09,E["bonk"]+.05,.03);sfx(th(100,38,.5,8),E["land"],.85);korak(E["land"]+.01,.34);lanac(E["land"]+.02,.05);ljudi("haha",E["land"]+.10,.42)
for k in range(4):sw(1500+300*(k%3),1900+300*(k%3),.16,.035,E["land"]+.12+k*.16,.05)
# 12 holly
for k,z in enumerate(E["pops"]):sw(420+45*k,980+70*k,.08,.10,z);papir(z,.09,.05)
ljudi("cheer",E["pops"][2],.30)
# 13 secret party
vetar(31.5,2.4,.13);drvo(E["board"],.55,1.0);skripa(E["open"]-.10,.26,.09);drvo(E["open"]+.10,.45,1.2);ljudi("party",E["open"]+.12,.42)
for q in(0,.045):sfx(modes([(2250,1),(3680,.6),(5400,.3)],.35,13),E["clink"]+q,.075)
# 14-15 choice
pop(37.2,.09)
for k in range(2):lopta(38.62+k*.45,.22,1.1)
lopta(E["kick"],.70,1.0);sw(300,1000,.28,.08,E["kick"]);drvo(E["kick"]+.30,.5,1.5);lanac(E["kick"]+.31,.05);drvo(E["flip2"]+.08,.28,1.9);ljudi("cheer",E["kick"]+.28,.50);zvon(E["flip2"]+.10,.05,2100)
# sleigh bells in the beat
for q in range(int(D/(60/126))):
    if q>7:
        for h in(5200,6900,8300):z=np.arange(int(.09*SR))/SR;add(np.sin(2*np.pi*h*z)*np.exp(-z*55),q*60/126,.012 if q%2 else .02,fx)
ir=r.normal(size=int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR*6);ir/=np.sqrt((ir**2).sum());x=.9*x+.18*fftconvolve(x,ir)[:n]
V=np.zeros(n);V[:min(n,len(v))]=v[:n];env=np.convolve(np.abs(V[::441]),np.ones(40)/40,"same");dk=np.interp(np.arange(n),np.arange(len(env))*441,1-.6*np.clip(env/.03,0,1))
x*=.1/np.sqrt((x**2).mean())*dk;y=np.tanh((V*1.7+x*.36+fx)*1.1);y*=np.minimum((D-np.arange(n)/SR)/.25,1);sf.write("mix.wav",y/np.abs(y).max()*.9,SR)
