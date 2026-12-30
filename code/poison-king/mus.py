import sys;sys.path.insert(0,"../lik")
from muz import *
E0=json.load(open("ev.json"));S=lambda i:M[i]["s"];NB=round(D/2.05);B=D/(NB*4);W_=lambda i,w,n=0:[t for a,t in M[i]["w"] if a.startswith(w)][n]
noc=lambda t:S(3)-.1<=t<S(5)-.1 or S(9)-.1<=t<W_(9,"he")-.1 or S(10)-.1<=t<S(11)-.1
def lira(m,d=1.3):                                                      # plucked lyre
    p=int(SR/f(m));b=r.uniform(-1,1,p);b=np.convolve(b,np.ones(3)/3,"same");o=np.zeros(int(d*SR))
    for k in range(0,len(o),p):q=min(p,len(o)-k);o[k:k+q]=b[:q];b=.4982*(b+np.roll(b,1))
    return o*np.minimum(1,(len(o)-np.arange(len(o)))/(.05*SR))
def dob(t,g,b=95):q=np.arange(int(.3*SR))/SR;add(np.sin(2*np.pi*(b*q+22*(1-np.exp(-q*30))/30))*np.exp(-q*13),t,g)
def svirala(m,d):                                                       # reed pipe
    q=np.arange(int(d*SR))/SR;p=2*np.pi*f(m)*q+.35*np.sin(2*np.pi*5.4*q)*np.minimum(1,q/.25);return (np.sin(p)+.5*np.sin(3*p)+.22*np.sin(5*p))*np.minimum(1,np.minimum(q,d-q)/.03)
# D phrygian dominant: old, sneaky and still funny
G=[(50,54,57,62),(51,55,58,63),(50,54,57,62),(48,51,55,60)]
MEL=[[(0,74),(.5,75),(1,78),(1.5,75),(2,74),(3,69)],[(0,75),(.5,78),(1,79),(2,78),(2.5,75),(3,74)],[(0,81),(.5,79),(1,78),(1.5,75),(2,78),(3,74)],[(0,72),(1,75),(1.5,74),(2,72),(3,74)]]
for i in range(NB):
    t=i*4*B;H=G[i%4]
    if noc(t+B):
        for b,m in((0,H[0]-12),(1,H[2]-12),(2,H[1]-12),(3,H[2]-12)):add(bass(m,.35),t+b*B,.32)
        for b,m in((.5,H[3]+12),(1.5,H[1]+12),(2.5,H[2]+12),(3.5,H[1]+24)):add(lira(m,.5),t+b*B,.12)
        [hat(t+(b+.5)*B,.02,90) for b in range(4)]
    else:
        [dob(t+b*B,g) for b,g in((0,.44),(1.5,.24),(2,.36),(3.25,.18))];[hat(t+(b+.5)*B,.03,75) for b in range(4)];hat(t+3.75*B,.022,75)
        for b in range(4):add(bass(H[0]-12 if b%2==0 else H[2]-12,.35),t+b*B,.24)
        for b in range(8):add(lira(H[(0,2,1,3,2,3,1,2)[b]],.8),t+b*B/2,.13)
        [add(lira(m,1.1),t+b*B,.17) for b,m in MEL[i%4]]
        if i%8 in(4,5,6,7):[add(svirala(m,min(1.,B*.9)),t+b*B,.022) for b,m in MEL[i%4]]
zavrsi(.30,mute=((W_(0,"poisoned")-.05,W_(0,"poisoned")+.6,.25),(W_(1,"mother")-.35,W_(1,"mother")+.05,.25),(W_(9,"front")-.05,W_(9,"and")+.1,.45),(W_(14,"army")-.05,M[14]["e"]+.15,.35)))
