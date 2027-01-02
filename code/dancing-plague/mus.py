import sys;sys.path.insert(0,"../lik")
from muz import *
E0=json.load(open("ev.json"));S=lambda i:M[i]["s"];Z=lambda i:M[i]["e"];W_=lambda i,w,n=0:[t for a,t in M[i]["w"] if a.startswith(w)][n];B=.40
q_=lambda t:np.ceil(t/B-1e-6)*B                                             # the picture dances on multiples of B
def dob(t,g,b=95,d=13):q=np.arange(int(.3*SR))/SR;add(np.sin(2*np.pi*(b*q+22*(1-np.exp(-q*30))/30))*np.exp(-q*d),t,g);add(sosfilt(butter(2,[300,1800],"band",fs=SR,output="sos"),r.normal(size=int(.05*SR)))*np.exp(-np.arange(int(.05*SR))/SR*70),t,g*.5)
def svirala(m,d,br=1.):
    q=np.arange(int(d*SR))/SR;p=2*np.pi*f(m)*q+.35*np.sin(2*np.pi*5.4*q)*np.minimum(1,q/.25);return (np.sin(p)+.5*br*np.sin(3*p)+.25*br*np.sin(5*p)+.12*br*np.sin(7*p))*np.minimum(1,np.minimum(q,d-q)/.018)
def orgulje(ms,d):t=np.arange(int(d*SR))/SR;e=np.minimum(t/.8,1)*np.minimum((d-t)/1.0,1);return sum(np.sin(2*np.pi*f(m)*h*t+m*h)*a for m in ms for h,a in((1,.5),(2,.25),(3,.10),(4,.08)))*np.clip(e,0,1)
# D dorian dance: two strains of 8 beats
MA=[[(0,74),(.5,76),(1,77),(1.5,76),(2,74),(3,69),(4,72),(4.5,74),(5,76),(5.5,74),(6,72),(7,67)],[(0,74),(.5,76),(1,77),(1.5,79),(2,81),(3,77),(4,76),(4.5,74),(5,72),(5.5,76),(6,74),(7,74)],
    [(0,81),(.5,81),(1,79),(1.5,77),(2,79),(3,76),(4,77),(4.5,77),(5,76),(5.5,74),(6,76),(7,72)],[(0,81),(.5,79),(1,77),(1.5,76),(2,77),(2.5,76),(3,74),(4,72),(4.5,74),(5,76),(5.5,72),(6,74),(7,74)]]
def bend(t0,t1,g=1.,mel=1,rog=0,tamno=0,brz=0):
    t=q_(t0);k=0
    while t<t1-.05:
        b=k%8;e=min(1,(t1-t)/.4);gg=g*e
        dob(t,(.52 if b%4==0 else .34)*gg,88 if b%2==0 else 120);b%2==1 and dob(t+B/2,.20*gg,150,22)
        if brz:dob(t+B/2,.26*gg,130,20);b%4==3 and [dob(t+B*.25*z,.18*gg,150,24) for z in(1,3)]
        hat(t+B/2,.03*gg,60)
        if b%4==0:
            for m in((38,45) if not tamno else (38,44)):add(svirala(m+12,min(4*B,t1-t+.05),.8),t,.020*gg)
        add(bass((38,45,38,45,36,43,38,45)[b],.3),t,.20*gg)
        if b==0 and mel:
            for o,m in MA[(k//8)%4]:
                if t+o*B<t1-.1:
                    m=m-(1 if tamno and m in(76,81) else 0);d=.5*B if o%1 or any(abs(o+.5-p)<.01 for p,_ in MA[(k//8)%4]) else B;add(svirala(m,d*.92),t+o*B,.042*gg*mel);rog and add(svirala(m-12,d*.92,1.4),t+o*B,.034*gg*mel);add(lute(m-12,.5),t+o*B,.07*gg)
        t+=B;k+=1
def tiho(t0,t1,H,g=1.,bt=.62,basso=1):
    """sneaky plucked music, no drum"""
    t=t0;k=0
    while t<t1-.3:
        h=H[(k//8)%len(H)];b=k%8;add(lute(h[(0,2,1,3,2,3,1,2)[b]],1.4),t,.105*g);b%4==0 and basso and add(bass(h[0]-12,.9),t,.22*g);b==0 and add(pad([h[0],h[1]],min(8*bt*.5+1.4,max(1.5,t1-t+.5))),t,.016*g);t+=bt/2;k+=1
DM=[(50,57,62,65),(48,55,60,64),(46,53,58,62),(45,52,57,61)];KO=[(43,50,55,58),(43,50,54,57),(41,48,53,56),(38,45,50,54)]
LUD=[(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)]
# 1: no music at all, only a low breath under the feet
add(low(38,S(2)-.2),0,.16);add(low(45,S(2)-.2),.4,.05)
tiho(S(2),S(4)+.2,DM,.8);add(low(38,Z(5)-S(4)),S(4),.20);tiho(S(6),S(7)+.1,DM,.7);add(pad([62,69],Z(7)-S(7)+.6),S(7),.020);add(low(38,3.),S(8)+.6,.18)
tiho(S(10),S(12)-.1,DM,1.);add(orgulje([38,50,57,62,65],Z(12)-S(12)+.6),S(12)-.1,.034)
tiho(S(13),Z(17)+.2,LUD,1.,.50);tiho(S(18),Z(20)+.2,DM,.9,.7);tiho(S(21),Z(23)+.1,LUD,.9,.5);add(low(41,2.),S(24)+.9,.16)
tiho(S(25),S(101)-.2,LUD,1.1,.42);tiho(S(26),W_(28,"band")-.25,LUD,1.1,.42)
# 2: the band
t0=W_(28,"band")-.12;[dob(t0-.42+.07*z,.12+.05*z,140,24) for z in range(6)];bend(t0,S(31)+.1,1.,1,1);bend(S(31)+.1,S(34),1.05,1,1,0,1);bend(S(34),S(37)-.1,.85,1);bend(S(37)-.1,S(38)+.02,1.35,1,1,0,1)
# 3: silence, then it does not stop
K0=Z(39);[add(low(38,2.9),K0+.2,.10)]
bend(S(40)-.05,S(42)-.1,1.2,1,1,0,1);bend(S(42),S(45)-.1,.85,1,0,1);bend(S(45),S(46)+.2,.6,1);bend(S(46)+.2,S(47)-.1,.6,1,0,1);bend(S(47),S(49)-.1,.75,1);bend(S(49),S(92)-.2,.42,.5,0,1);bend(S(92),S(51)-.1,.8,1)
bend(S(51),S(53)-.05,1.25,1,1,1,1);bend(S(53),S(54)-.1,.9,1,1,1);tiho(S(54),S(55)-.1,DM,.9,.7);bend(S(55)-.05,S(56)-.35,1.2,1,1,1,1);bend(S(56)-.1,W_(56,"stop")-.02,.9,1,1)
for t,m in((S(51),41),(W_(55,"with"),44)):add(low(38,3.4),t,.16);add(low(m,3.4),t,.10)
# 4: the brilliant plan
tiho(S(57),S(63)-.35,LUD,1.05,.46);add(low(38,2.6),S(64)-.1,.14)
for z in np.arange(q_(W_(60,"violins")-.1),W_(60,"no")-.1,B):                          # the violins
    for m in(69,76):q=np.arange(int(.36*SR))/SR;p=np.cumsum(f(m)*(1+.006*np.sin(2*np.pi*5.8*q)))/SR;add((2*(p%1)-1)*np.minimum(1,np.minimum(q,.36-q)/.05),z,.022)
add(orgulje([38,50,57,62,66],Z(65)-S(65)+.5),S(65)-.1,.034);tiho(S(66),S(69)-.2,DM,.9,.56);add(pad([50,57,62,65],Z(70)-S(69)+1.1),S(69)-.1,.028);tiho(S(69),Z(70),DM,.55,1.1,0)
t=S(71)-.1;CH=[(38,50,57,62,65),(36,48,55,60,64),(34,46,53,58,62),(33,45,52,57,61)];k=0
while t<W_(76,"stops")-.3:d=min(5.2,W_(76,"stops")-t+.4);add(orgulje(CH[k%4],d+.8),t,.024);t+=5.2;k+=1
add(orgulje([38,50,57],2.6),W_(76,"stops")+.1,.014)
for d_,c in((0,(38,50,57,62,66,69)),(4.4,(43,50,59,62,67,71))):add(orgulje(c,min(5.6,Z(78)+.9-S(78)+.3-d_ if d_ else 5.6)),S(78)-.3+d_,.030)
tiho(S(79),S(82)-.1,LUD,1.,.56);tiho(S(82),W_(82,"fear")-.3,DM,.9,.7);add(low(38,3.),W_(82,"fear")-.05,.24);add(low(39,3.),W_(82,"fear")-.05,.14);tiho(S(83),Z(84)+.3,DM,1.,.6)
tiho(S(85),W_(86,"drum")-.1,LUD,.75,.8);add(pad([60,64,67],Z(85)-S(85)+1),S(85),.020)
t=W_(86,"drum")+.1                                                                       # the drum down the street, every time a little closer
k=0
while t<E0["TAP"]-.5:dob(t,.20+.025*k,88);dob(t+.4,.11+.014*k,120);dob(t+.6,.09+.012*k,120);t+=.8;k+=1
K=E0["RIB"];zavrsi(.33,mute=())
