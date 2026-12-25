# sound tools shared by all videos; run inside mus.py after the music is made
import os
EV=json.load(open("ev.json"));CR=np.load(os.path.join(os.path.dirname(os.path.abspath(ZV)),"ljudi.npz"));E=EV
fx=np.zeros(n)
def W(i,w,k=0):
    z=[q[1] for q in M[i]["w"] if q[0].startswith(w)];return z[min(k,len(z)-1)]
def sw(f0,f1,d,g,t,vib=0):
    q=np.arange(int(d*SR))/SR;fr=f0*(f1/f0)**(q/d)*(1+vib*np.sin(2*np.pi*22*q));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(q/d,1))**.6,t,g,fx)
pop=lambda t,g=.13:sw(420,980,.08,g,t)
def noise(lo,hi,d,g,t,dec=0):
    q=int(d*SR);w=sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=q));add(w*(np.exp(-np.arange(q)/SR*dec) if dec else np.hanning(q)**2),t,g,fx)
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

def zv4(t,g=.07,fs_=(523,659,784,1046)):
    for q,h in enumerate(fs_):sfx(modes([(h,1),(h*2.01,.25)],.7,6),t+q*.06,g)
def novac(t,k=1,g=.05):[sfx(modes([(2900+300*r.random(),1),(4300,.7),(6100,.3)],.25,20),t+.09*q+.03*r.random(),g) for q in range(k)]
def cipela(t,g=.16):sfx(th(150,75,.09,36),t,g);noise(500,2600,.025,g*.5,t,90)
def pljus(t,g=.25):
    noise(500,4200,.35,g,t,9)
    for q in range(9):sw(500+900*r.random(),1100+900*r.random(),.05,g*.18,t+.03+.35*r.random())
def pecat(t,g=.6):sfx(th(130,45,.35,11),t,g);drvo(t,g*.5,.8)
def srce(t,g=.5):sfx(th(72,44,.16,18),t,g);sfx(th(64,40,.14,20),t+.17,g*.7)
def plamen(t,d,g=.3):
    q=int(d*SR);w=sosfilt(butter(2,[90,1500],"band",fs=SR,output="sos"),r.normal(size=q));sfx(w*np.minimum(1,np.arange(q)/SR/.05)*np.exp(-np.arange(q)/SR*1.3),t,g)
    for z in range(int(d*16)):noise(1500,6000,.012,g*.5*r.random(),t+d*r.random())
def voda(t,d,g=.05):q=int(d*SR);w=sosfilt(butter(2,[400,1800],"band",fs=SR,output="sos"),r.normal(size=q));w*=.6+.4*np.sin(2*np.pi*np.cumsum(3+2*np.repeat(r.random(q//2000+1),2000)[:q])/SR);sfx(w*np.hanning(q)**.3,t,g)
def more(t,d,g=.08):q=int(d*SR);w=sosfilt(butter(2,[150,900],"band",fs=SR,output="sos"),r.normal(size=q));sfx(w*(.55+.45*np.sin(2*np.pi*np.arange(q)/SR*.45))*np.hanning(q)**.25,t,g)
def motor(t,d,g=.10,b=92):q=np.arange(int(d*SR))/SR;fr=b*(1.06-.12*q/d);p=np.cumsum(fr)/SR;w=sum(((p*h)%1-.5)/h for h in(1,2,3));w=sosfilt(butter(2,[80,900],"band",fs=SR,output="sos"),w);sfx(w*(1+.3*np.sin(2*np.pi*13*q))*np.hanning(len(q))**.7,t,g)
def top_(t,g=.8):sfx(th(120,34,.9,5),t,g);noise(60,1200,.9,g*.7,t,5);noise(1500,6000,.12,g*.3,t,30)
def morze(t,s_=".-..",g=.045):
    for ch in s_:
        d=.055 if ch=="." else .15;q=np.arange(int(d*SR))/SR;sfx(np.sin(2*np.pi*760*q)*np.minimum(1,np.minimum(q,d-q)/.005),t,g);t+=d+.05
def lisce(t,g=.12,d=.22):papir(t,d,g)
def mis(t,g=.06):sw(2300,3100,.09,g,t);sw(2600,3400,.08,g*.8,t+.13)
def kist(t,g=.1):[noise(1500,5200,.11,g,t+q*.15) for q in range(1)]
