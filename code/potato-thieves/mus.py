import sys;sys.path.insert(0,"../lik")
from muz import *
E0=json.load(open("ev.json"));S=lambda i:M[i]["s"];NB=round(D/2.05);B=D/(NB*4);W_=lambda i,w,n=0:[t for a,t in M[i]["w"] if a.startswith(w)][n]
bar=lambda t:int(t/(4*B));noc=lambda t:S(12)-.1<=t<S(13)-.1 or S(15)-.1<=t<S(16)-.1;zat=lambda t:S(3)-.1<=t<S(6)-.1
def harp(m,d=1.2):                                                      # harpsichord: bright plucked string, right for the 1700s
    p=int(SR/f(m));b=r.uniform(-1,1,p);o=np.zeros(int(d*SR));b[:]=b-.5*np.roll(b,max(1,p//7))
    for k in range(0,len(o),p):q=min(p,len(o)-k);o[k:k+q]=b[:q];b=.4975*(b+np.roll(b,1))
    return o*np.minimum(1,(len(o)-np.arange(len(o)))/(.05*SR))
G=[(55,59,62,67),(50,54,57,62),(52,55,59,64),(48,52,55,60)];MN=[(52,55,59,64),(48,52,55,60),(45,48,52,57),(47,51,54,59)]
MEL=[[(0,79),(.5,78),(1,79),(1.5,83),(2,81),(3,79)],[(0,78),(.5,79),(1,81),(2,74),(3,78)],[(0,76),(.5,78),(1,79),(1.5,76),(2,83),(3,81)],[(0,79),(1,76),(1.5,78),(2,79),(3,74)]]
for i in range(NB):
    t=i*4*B;dark=noc(t+B) or zat(t+B);H=(MN if dark else G)[i%4]
    if noc(t+B):                                                        # night: tiptoe bass and small high notes
        for b,m in((0,H[0]-12),(1,H[2]-12),(2,H[1]-12),(3,H[2]-12)):add(bass(m,.35),t+b*B,.34)
        for b,m in((.5,H[3]+12),(1.5,H[1]+24),(2.5,H[2]+12),(3.5,H[1]+24)):add(harp(m,.5),t+b*B,.12)
        [hat(t+(b+.5)*B,.02,90) for b in range(4)]
    else:
        [kick(t+b*B,q) for b,q in((0,.38),(2,.34),(2.75,.18))];[hat(t+(b+.5)*B,.035,70) for b in range(4)]
        for b in range(4):add(bass(H[0]-12 if b%2==0 else H[2]-12,.35),t+b*B,.24)
        for b in range(8):add(harp(H[(0,2,1,3,2,3,1,2)[b]],.7),t+b*B/2,.13 if not dark else .10)
        if not dark:[add(harp(m,1.),t+b*B,.17) for b,m in MEL[i%4]]
        else:add(pad((H[0],H[1]),4*B+.4),t,.05)
zavrsi(.30,mute=((M[15]["e"]-.05,M[15]["e"]+.10,.6),(W_(5,"potatoes")-.12,W_(5,"potatoes")+.05,.2),(S(9),M[9]["e"]+.2,.45),(W_(8,"realized")-.05,W_(8,"realized")+.35,.15)))
