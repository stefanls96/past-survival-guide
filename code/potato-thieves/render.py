from stvari import *
from lss import lss
from petlja import zaj
from props import coin
M,END=zaj();S=[]
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
talk=lambda i,t:M[i]["s"]<=t<=M[i]["e"]
L=lambda s,t,t0,col=YL,x=540,y=300,z=150,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
hod=lambda t,t0,d,x0,x1:x0+(x1-x0)*cl((t-t0)/d)
def P(c,x,who,t,F,s=.92,y=GY,**k):person(c,x if callable(x) else (x,y),s,who,t,F,**k)
D_=lambda x=540,y=1050,R=900:LT((.80,.76,.72),[(x,y,R,(.34,.28,.18),0)],.26)               # daylight
N_=lambda x=540,y=1050,R=700:LT((.62,.68,.86),[(x,y,R,(.34,.32,.26),0)],.34)               # moonlight
C_=lambda x=540,y=1000,R=720:LT((.66,.64,.74),[(x,y,R,(.42,.34,.20),0)],.36)               # prison, cottage
def lk(a,b,q):
    """a hand that goes up swings a little outwards, so the elbow never folds shut"""
    z=sin(pi*cl(q))*120*(1 if a[0]>0 else -1);p=ap(a,b,q);return p[0]+z,p[1]
H=lambda v,k="mah",o="mir":k if v>.45 else o
def letk(c,x0,y0,vx,vy,h,s=1.,j=0):
    if h>=0:krompir(c,x0+vx*h,y0+vy*h+1500*h*h,s,h*7+j,j)
def znoj(c,x,y,t,s=1):
    for j in range(3):z=(t*1.1+j/3)%1;c.new_path();E(c,x+j*22*s+12*z,y+130*z*z,9*s,14*s);c.set_source_rgba(.65,.88,1,.95*(1-z));c.fill()
# ---------------------------------------------------------------- first = last picture
def poc(c,t):
    """t<0: the soldiers run in; t>=0: they have him"""
    B(c,"ulica");k=T(0,"illegal",0,0);v=t-k;a=t+3
    x1=lambda u:(hod(u-3,-.95,.90,-280,156),GY);x2=lambda u:(hod(u-3,-.95,.90,1360,924),GY);wk=1. if -.95<t<-.06 else 0.;p=sk(t,-.17,.20,.10,.14)
    F=ex("grin",look=(.9,.0)) if t<-.35 else ex("shock",look=(.9*sin(t*5),.1),mo=.5) if v<0 else ex("worry",look=(.2,.3))
    q=sm(dr(t,k-.02,.16));P(c,540,SEL[0],a,F,s=1.0,ra=ap((196,168+6*sin(a*3)),(166,40),q),rh="mah",held=drk(1.35) if v<0 else None,la=lk((-132,470),(-166,40),q),lh=H(q),seed=2,lean=.02*sin(a*4))
    if v>=0:letk(c,540+176,GY-760*1.0,10,-1000,v,1.35)
    for x,j,f in((x1,0,1),(x2,1,-1)):P(c,x,FR[j],a,ex("shout",mo=.55+.3*abs(sin(a*11+j)),look=(.9,-.1)) if t>-.1 and v<.6 else ex("angry",look=(.9,0)),fl=f,walk=wk,la=(-150,330),heldl=puska,ra=ap((130,440),(222,214),p),rh="pok" if p>.3 else "mir",lean=.05*p,seed=3+j)
    pecat(c,540,372,v) if v>-.12 else 0
    L("1748",t,-.30 if t<0 else -1,YL,540,300,230,k-.10);return D_()
sh(0,(1.0,1.06,540,980))(poc)
# ---------------------------------------------------------------- leprosy, pigs
@sh(T(1),(1.0,1.07,560,930))
def _(c,t,u,d):
    B(c,"ulica");k=T(1,"leprosy");v=t-k;q=sm(dr(t,k,.16));bx=120*sm(dr(t,k,.25))
    for x,j,f in((170-bx*.5,1,1),(930+bx*.5,4,-1)):P(c,x,SEL[j],t,ex("worry",look=(.9,.1)) if v<0 else ex("shock",look=(.9,.1)),s=.84,y=1400,fl=f,seed=j,la=lk((-132,470),(-196,80),q),ra=lk((132,470),(196,80),q),lh=H(q),rh=H(q),lean=-.10*q)
    P(c,540,SEL[2],t,ex("worry",t,0,look=(.9,.1),mo=.1) if v<0 else ex("shock",look=(.7*sin(t*8),.2)),s=1.30,y=1640,ra=(220,180) if v<0 else (186,80+8*sin(t*40)),rh="mah",held=drk(1.3) if v<0 else None,la=None if v<0 else (-186,80+8*sin(t*40+1)),lh="mah",seed=5,lean=-.04*q)
    if v>=0:letk(c,540+214*1.3,1640-610*1.3,330,-700,v,1.7,3)
    L("LEPROSY?!",t,k+.02,RED,540,290,170);return D_(560,950)
@sh(T(1,"so"),(1.0,1.08,560,1080),"w")
def _(c,t,u,d):
    B(c,"stala");svinja(c,470,1440,1.75,t);korito(c,770,1500)
    for j in range(5):h=u-.18*j-.05;y=-150+1500*min(1,max(0,h)/.42)**2;(krompir(c,620+j*66,y,1.1,h*6+j,j) if 0<h<.42 else 0)
    L("NOM NOM",t,T(1,"pigs"),YL,540,330,170,1e9,-.05+.04*sin(t*14));return C_(560,1100,900)
# ---------------------------------------------------------------- war and prison
@sh(T(2),(1.0,1.06,540,960),"w")
def _(c,t,u,d):
    B(c,"bojiste");k=T(2,"captured");n=T(2,"parmentier");q=sm(dr(t,k-.02,.18));boca=lambda c,x,y,a,b:(obj(c,lambda:(path(c,[(x-10,y-66),(x+10,y-66),(x+10,y-40),(x+28,y-26,x+28,y+24,x+22,y+26),(x-22,y+26),(x-28,y+24,x-28,y-26,x-10,y-40)]),c.close_path()),hx("7ac0a8"),LN,5,lambda:(soft(c,x-12,y+6,10,26,(1,1,1),.6))),obj(c,lambda:c.rectangle(x-12,y-82,24,18),hx("b8824e"),LN,4))
    for j,z in enumerate((.35,1.5,2.6)):h=u-z;x,y=((820,900),(230,860),(880,820))[j];(oblik(c,x,y,230*bk(cl(h/.12))*max(0,1-h/.45),(1,.86,.45)),oblik(c,x,y,130*bk(cl(h/.12))*max(0,1-h/.45),(1,1,.86)),puff(c,x,y+60,h-.08,230,11,(.72,.67,.66),j,.9)) if 0<h<1 else 0
    P(c,540,PAR,t,(ex("shock",look=(.9 if u<1.5 else -.9,-.1)) if min(abs(u-.55),abs(u-1.7))<.28 else ex("calm",look=(.8,0))) if t<k else ex("shock",look=(.9*sin(t*4),0)),s=1.06,y=1490,ra=ap((196,190+8*sin(t*3)),(200,50),q),la=lk((-132,470),(-200,50),q),lh=H(q),rh="mah",held=boca if t<k else None,seed=4)
    for x0,x,j,f in((-640,190,0,1),(1720,890,1,-1)):X=lambda u_,x0=x0,x=x:(hod(u_,k-.38,.40,x0,x),GY+20);P(c,X,PRU[j],t,ex("angry",look=(.9,0),mo=.25),fl=f,walk=1. if k-.38<t<k+.02 else 0.,ra=(96,330),held=lambda c,x,y,a,b:puska(c,x,y,rot=1.22),la=(60,372),lh="drz",s=.96,seed=j)
    L("PARMENTIER",t,n,YL,540,300,150,k+.05);L("CAPTURED!",t,k+.06,RED,540,300,160);return LT((.84,.76,.74),[(540,1000,860,(.34,.24,.14),0)],.30)
@sh(T(3),(1.0,1.05,540,1000),"w")
def _(c,t,u,d):
    B(c,"tamnica");k=T(3,"potatoes",0,-.05);q=sk(t,T(3,"fed",0,-.1),.30,.12,.10)
    P(c,250,PARZ,t,ex("worry",look=(.9,.3)) if t<k else ex("wow",look=(.9,.5)),s=1.0,y=1480,seed=4);resetke(c,-20,470,330,1520,6)
    P(c,lambda u_:(hod(u_,T(3),.9,1240,850),1480),PRU[0],t,ex("smug",look=(.9,.2)),fl=-1,s=1.0,walk=1. if u<.9 else 0.,ra=ap((160,380),(236,330),q),rh="drz",held=zdr(4,.8),seed=1);return C_(620,1060,800)
def dan(n,z,Fz,lab,r):
    def f(c,t,u,d):
        B(c,"tamnica");P(c,540,PARZ if n<9 else PARB,t,Fz(t),s=1.18,y=1560,seed=4,head=.05*(n>5)*sin(t*3));j=cl((u-.0)/.10);y=1330-700*(1-j**2)
        for x_,k_ in(((170,5),(910,6)) if n>5 else ()):gomilak(c,x_,1500,k_+n//2,1.15,x_)
        cinija(c,540,y,1.9,n);prah_=u-.10;puff(c,540,1500,prah_,300,11,(.8,.76,.72),n,.5);L(lab,t,r+.06,YL,540,290,190);return C_(540,1100,720)
    return f
sh(T(3,"every"),(1.0,1.03,540,1020))(dan(3,0,lambda t:ex("worry",look=(.2,.9)),"DAY 1",T(3,"every")))
sh(T(3,"single"),(1.06,1.09,540,1020))(dan(6,0,lambda t:ex("flat",look=(.2,.9)),"DAY 2",T(3,"single")))
sh(T(3,"day"),(1.12,1.18,540,1020))(dan(10,0,lambda t:ex("flat",look=(0,0),lid=.45),"DAY 1000",T(3,"day")))
@sh(T(4),(1.0,1.10,540,860),"w")
def _(c,t,u,d):
    B(c,"tamnica");k=T(4,"sick");q=sm(dr(t,T(4)+.1,.3));v=sm(dr(t,k-.15,.2));P(c,540,dict(PARZ,skin=mix(PARZ["skin"],hx("a8c070"),.35*v)),t,ex("worry",look=(-.8,.6),mo=.05) if t<k else ex("shock",look=(-.9,.2),mo=.35,lid=.25),s=1.55,y=1900,la=lk((-132,470),(-206,96+6*sin(t*22)),q),lh=H(q),ra=lk((132,470),(206,96+6*sin(t*22+2)),v) if v>0 else None,rh=H(v),seed=4,head=.05*sin(t*3));znoj(c,650,560,t,1.5);return C_(540,860,700)
@sh(T(4,"but"),(1.10,1.0,540,980))
def _(c,t,u,d):
    B(c,"tamnica");k=T(4,"perfectly");q=sk(t,k-.02,.26,.12,.12);sjaj(c,540,900,t,cl(q),1100);[gomilak(c,x,1500,12,1.1,j) for j,x in((1,150),(2,930))]
    P(c,540,PARB,t,ex("wow",look=(-.6,.3)) if t<k else ex("grin",look=(.1,0)),s=1.12,y=1560,la=lk((-132,470),(-196,96),q),ra=lk((132,470),(196,96),q),lh="drz",rh="drz",seed=4)
    [krug(c,x,y,((t-k)*1.2+j*.37)%1,YL,8,14,70) for j,(x,y) in enumerate(((210,640),(880,700),(330,430)))] if t>k+.15 else 0;L("3 YEARS LATER",t,T(4,"three"),YL,540,290,140,k);L("HEALTHY!",t,k+.05,GR,540,290,180);return C_(540,960,900)
@sh(T(5),(1.0,1.24,620,860))
def _(c,t,u,d):
    B(c,"tamnica");q=sk(t,T(5)+.15,.35,.14,.08);P(c,500,PARB,t,mixx(ex("calm",look=(.8,.4)),ex("wow",look=(.95,0)),dr(t,T(5,"something"),.3)),s=1.42,y=1800,ra=lk((160,430),(206,130),q),rh="mah",held=drk(1.5),seed=4,head=.07*sin((t-T(5,"nobody"))*11)*(0<t-T(5,"nobody")<1.0)+.03*sin(t*2));return C_(700,860,700)
@sh(T(5,"potatoes"),(1.0,1.12,540,900),"w")
def _(c,t,u,d):
    grad(c,[(0,"4a6ab0"),(1,"f0b860")],(-100,-100,1300,2200));sjaj(c,540,880,t,1,1700,16,al=.34);k=T(5,"safe");p=1+.10*math.exp(-max(0,t-k)*7)*sin((t-k)*22)*(t>k);krompir(c,540,880+16*sin(t*2.4),5.6*bk(cl(u/.3))*p,.06*sin(t*2),7)
    for d_ in(-1,1):c.save();c.translate(540+d_*250,850+16*sin(t*2.4));c.scale(d_,1);c.rotate(-.30+.22*sin(t*8));[obj(c,lambda:(path(c,[(0,0),(60-q*6,-70-q*4,170-q*26,-90+q*22,220-q*44,-40+q*44),(150-q*24,10+q*20,60,34+q*8,0,30)]),c.close_path()),(1,1,1),hx("6a7aa8"),6) for q in(0,1,2)];c.restore()
    c.new_path();E(c,540,590+16*sin(t*2.4),130,32);c.set_source_rgb(*hx("8a6010"));c.set_line_width(32);c.stroke();c.new_path();E(c,540,590+16*sin(t*2.4),130,32);c.set_source_rgb(*hx("ffe070"));c.set_line_width(20);c.stroke();L("SAFE!",t,k+.04,GR,540,330,230);return LT((1,1,1),(),.22)
# ---------------------------------------------------------------- home: nobody wants them
@sh(T(6),(1.06,1.0,540,960),"w")
def _(c,t,u,d):
    B(c,"ulica")
    for x,j,s_,y in((330,2,.80,1390),(780,4,.80,1390),(150,0,.96,1500),(560,1,.96,1500),(930,3,.96,1500)):P(c,x,SEL[j],t,ex("sad",look=(.1,.8)),s=s_,y=y,seed=j,ra=(60,352),rh="drz",held=zdr(0,.62),head=.05+.03*sin(t*1.6+j),lean=.03*sin(t*1.2+j))
    for j,(x,y) in enumerate(((560,1040),(150,1040),(930,1040))):h=(t*.9+j*.33)%1;[(c.new_path(),c.arc(x-120,y-60,30+q*18+20*h,-2.4,-1.2),c.set_source_rgba(1,1,1,.8*(1-h)),c.set_line_width(7),c.stroke()) for q in(0,1)]
    return D_()
@sh(T(6,"so"),(1.0,1.06,500,950))
def _(c,t,u,d):
    B(c,"ulica");k=T(6,"potatoes",0,-.08);q=sk(t,k-.02,.26,.14,.12);[P(c,x,SEL[j],t,ex("wow",look=(.9,.1)) if t<k+.15 else ex("yuck",look=(.9,.2)),s=.86,y=1420,fl=-1,seed=j) for x,j in((930,0),(760,3))]
    P(c,330,PAR,t,ex("smile",t,talk(6,t),look=(.9,0)) if t<k else ex("grin",look=(.8,0)),s=1.22,y=1620,ra=lk((132,470),(230,200),q),rh=H(q),held=drk(1.6) if t>k-.10 else None,seed=4);return D_(480,950)
@sh(T(7),(1.0,1.08,540,920))
def _(c,t,u,d):
    B(c,"ulica");k=T(7,"rather");[P(c,x,SEL[j],t,ex("yuck",look=(-.9 if j!=2 else .9,-.4),lid=.55),s=1.18,y=y,fl=f,seed=j,head=.10*sin(t*9+j)*(t>k-.1),ra=(192,70) if j==2 else None,rh="mah" if j==2 else "mir") for x,j,f,y in((220,0,-1,1610),(870,3,1,1610),(540,2,1,1690))];L("NO.",t,k,RED,540,330,260);return D_()
@sh(T(7,"than"),(1.05,1.18,640,1000))
def _(c,t,u,d):B(c,"stala");k=T(7,"food",0,.05);svinja(c,360,1560,2.3,t,1 if t<k else 0);korito(c,900,1640);L("HEY!",t,k,YL,820,470,170,1e9,.08);return C_(600,1050,900)
@sh(T(8),(1.0,1.16,540,860),"w")
def _(c,t,u,d):
    B(c,"ulica");k=T(8,"realized");sjaj(c,540,820,t,sm(dr(t,k,.2)),1100,al=.30);P(c,540,PAR,t,ex("sad",look=(.5,.8)) if t<k else ex("wow",look=(.1,-.3)),s=1.45,y=1800,ra=lk((132,470),(204,40),sk(t,k,.22,.1,.12)) if t>k-.1 else None,rh=H(dr(t,k,.2),"pok"),seed=4,head=.10*(t<k));L("!",t,k,YL,840,420,330,1e9,.12);return D_(540,860)
@sh(T(8,"they"),(1.0,1.04,540,980))
def _(c,t,u,d):
    B(c,"ulica");a=T(8,"they");X1=lambda u_:(hod(u_,a-.1,1.7,760,-260),1400);X2=lambda u_:(hod(u_,a+1.0,1.3,-260,1340),1400);P(c,X1,SEL[1],t,ex("yuck",look=(-.8,-.5),lid=.6),s=.92,fl=-1,walk=1,seed=1);t2=t>a+1.0
    P(c,X2,SEL[4],t,ex("shock",look=(-.5,.1)),s=.92,walk=1.3,sp=1.5,la=(-170,110),ra=(170,110),lh="mah",rh="mah",seed=6) if t2 else 0
    f=-1 if t<a+1.35 else 1;P(c,540,PAR,t,ex("smile",look=(.9,0)) if t<a+1.0 else ex("worry",look=(.9,0)) if t<a+1.7 else ex("sad",look=(.7,.4)),s=1.04,y=1530,fl=f,ra=ap((226,215),(180,400),sm(dr(t,a+1.8,.3))),rh="mah",held=drk(1.45),seed=4);return D_()
@sh(T(9),(1.0,1.26,540,790))
def _(c,t,u,d):B(c,"ulica");k=T(9,"want");q=sm(dr(t,k,.3));P(c,540,PAR,t,mixx(ex("calm",look=(.6,.2)),ex("smug",look=(0,0)),q),s=1.62,y=1930,seed=4,head=-.06*q,lean=.02*q);return LT((.72,.66,.72),[(540,760,560,(.44,.36,.22),0)],.46)
# ---------------------------------------------------------------- the field
rast=lambda t0:lambda r,k:(lambda t:min(1.08,bk(cl((t-t0-r*.16-abs(k)*.03)/.32))))
@sh(T(10),(1.0,1.05,540,1040),"w")
def _(c,t,u,d):
    B(c,"polje");k=T(10,"1787")+.45;r_=rast(k);redovi(c,t,lambda r,q:r_(r,q)(t),0,6);q=sk(t,T(10,"huge"),.3,.14,.12);P(c,540,PAR,t,ex("smile",look=(.6,.3)) if t<T(10,"huge") else ex("grin",look=(0,0)),s=.98,y=1440,la=lk((-132,470),(-226,150),q),ra=lk((132,470),(226,150),q),lh=H(q),rh=H(q),seed=4);L("1787",t,T(10,"1787"),YL,540,300,230);return D_()
@sh(T(10,"and"),(1.0,1.03,540,1000))
def _(c,t,u,d):
    B(c,"polje");redovi(c,t,lambda r,q:1,0,4);t0=T(10,"and")+.08
    for m,(x,j) in enumerate(((200,0),(880,1),(540,2))):
        z=t0+.40*m;h=t-z
        if h>-.18:q=cl((h+.18)/.18)**2;P(c,x,FR[j],t,ex("angry" if h<.5 else "flat",look=(0,0)),s=1.02 if m<2 else 1.12,y=GY+(60 if m==2 else 0)-1500*(1-q),fl=-1 if x>600 else 1,la=(-150,330),heldl=puska,seed=j,sq=1-.10*math.exp(-max(0,h)*10)*(h>0),shad=GY+64 if m==2 else GY+4);puff(c,x,GY+(60 if m==2 else 0),h,190,9,hx("d8b890"),j)
    return D_()
@sh(T(11),(1.0,1.05,540,980),"w")
def _(c,t,u,d):
    B(c,"polje");k=T(11,"whatever");f_=T(11,"fortune");up=sm(u/.35);c.save();c.rectangle(-200,-200,1500,1790);c.clip()
    for m,(x,j) in enumerate(((230,0),(850,4),(540,3))):P(c,x,SEL[j],t,ex("worry",look=((540-x)/500,-.1)) if t<k else ex("wow",look=((540-x)/500,-.9)) if t<f_ else ex("grin",look=((540-x)/500,-.9),mo=.6),s=1.16,y=1800+260*(1-sm((u-.10*m)/.30))-8*abs(sin(t*6+m))*(t>f_),shad=0,nolegs=1,seed=j)
    c.restore();ograda(c,1620,h=540);[biljka(c,x,1720,1.25,t,j) for j,x in enumerate((90,330,560,790,1010))];q=bk(cl((t-k)/.3))
    if t>k:
        c.save();c.translate(540,470);c.scale(q,q);obj(c,lambda:smooth(c,[(-400,-110),(-250,-240),(20,-226),(260,-248),(420,-100),(400,90),(240,190),(0,170),(-240,196),(-420,80)]),hx("fffaf0"),WLN,7);c.restore()
        [obj(c,lambda:E(c,396-m*22,672+m*50,32-m*11,24-m*8),hx("fffaf0"),WLN,6) for m in(0,1)]
        if q>.7:
            for j in range(26):z=j;r=0 if j<8 else 1 if j<15 else 2 if j<21 else 3;n0=(0,8,15,21)[r];n_=(8,7,6,5)[r];h=(t-k-.12-j*.022)/.2;(coin(c,540+(j-n0-(n_-1)/2)*62,590-r*44-260*(1-min(1,h))**2,1.5,t*.25,j) if h>0 else 0)
            [krug(c,x,y,((t-k)*.9+j*.4)%1,YL,8,10,46) for j,(x,y) in enumerate(((330,380),(760,400),(560,330)))]
    return D_()
WLN=hx("2a1a22")
def lopov(c,x,j,t,s=.84,y=1370,dz=1,fl=1,v=1.,F=None):
    """thief on tiptoe with a sack over the shoulder"""
    X=x if callable(x) else (lambda u_:(x,y));xx,_y=X(t)
    P(c,X,SEL[j],t,F or ex("worry",look=(.9*sin(t*2.4+j),.1),mo=0),s=s,fl=fl,walk=.75*v,sp=.8,lean=.12,la=(-30,300) if dz else (-196,150),lh="drz" if dz else "mah",ra=(240,120),rh="mah",seed=j)
    if dz:dzak(c,xx-fl*92*s,_y-520*s,1.05*s,-.35*fl+.05*sin(t*8))
@sh(T(12),(1.0,1.05,540,1000),"w")
def _(c,t,u,d):
    B(c,"poljen");redovi(c,t,r0=0,r1=3);a=T(12)
    for m,j in enumerate((0,4)):lopov(c,lambda u_,m=m:(hod(u_,a-.2,d+1.4,-260-m*280,760-m*280),1350),j,t,dz=0)
    P(c,860,FR[0],t,ex("sleep" if (t*.8)%2.2>1.3 else "flat",look=(0,0)) if 0 else ex("flat",look=(.8,0)),s=1.10,y=1530,fl=1,la=(-150,330),heldl=puska,seed=1);return N_(480,1000)
@sh(T(12,"and"),(1.0,1.08,540,980))
def _(c,t,u,d):
    B(c,"poljen");redovi(c,t,r0=0,r1=2);k=T(12,"stole",0,-.12);q=sk(t,k,.18,.22,.20);h=t-k
    P(c,430,SEL[0],t,ex("worry",look=(.8,.8),mo=0) if h<0 else ex("grin",look=(.8,-.1)),s=1.16,y=1560,lean=.16*(1-cl(q))-.05*cl(q),ra=ap((170,420),(196,190),q),rh="drz",seed=0,held=lambda c,x,y,a,b:(c.save(),c.translate(x+4,y+30),biljka(c,0,0,1.5,t,1),[tap(c,[(0,0),(-30+q_*30,34),(-40+q_*40,70)],6,hx("7a5a3a"),1,.6,.6) for q_ in range(3)] if h>-.05 else 0,[krompir(c,-46+q_*46,76+16*(q_%2),.95,q_,q_) for q_ in range(3)] if h>-.05 else 0,c.restore()))
    c.new_path();E(c,628,1520,110,26);c.set_source_rgb(*hx("1a1428"));c.fill();puff(c,628,1510,h,200,10,hx("6a5a6a"),3);P(c,900,FR[1],t,ex("flat",look=(.8,0)),s=.84,y=1380,fl=1,la=(-150,330),heldl=puska,seed=2);L("YOINK!",t,k+.02,YL,540,300,190,1e9,-.05);return N_(560,1050)
# ---------------------------------------------------------------- they like it
@sh(T(13),(1.0,1.05,560,980),"w")
def _(c,t,u,d):B(c,"koliba");lonac(c,795,1090,.95,t);P(c,250,SEL[3],t,ex("smile",look=(.9,.3)),s=.96,y=1440,seed=3);P(c,470,SEL[0],t,ex("worry",look=(.9,.5)),s=1.02,y=1500,ra=(258+12*sin(t*5),236+8*cos(t*5)),rh="drz",held=lambda c,x,y,a,b:[tap(c,[(x-18,y-46),(x+16,y+30),(x+46-14*sin(t*5),y+118)],w_,k_,1,1,1) for w_,k_ in((19,LN),(10,hx("b8824e")))],seed=0);return LT((.72,.62,.62),[(790,1060,680,(.60,.38,.16),.6)],.36)
@sh(T(13,"and"),(1.0,1.12,540,860))
def _(c,t,u,d):
    B(c,"koliba");k=T(13,"liked");b_=T(13,"and")+.22;h=t-k;q=sk(t,b_,.25,.12,.06);v=sm(dr(t,k-.03,.18));sjaj(c,540,820,t,v,1200,al=.30);ch=.28*abs(sin(t*12)) if b_+.2<t<k else 0
    P(c,540,dict(SEL[0],lice=(1,) if v<.5 else ()),t,mixx(ex("worry",look=(.5,.6),mo=.45 if t<b_+.2 else ch),ex("grin",look=(0,-.1),mo=.7),v),s=1.46,y=1820,ra=ap(ap((150,330),(74,112),q),(200,110),v),rh="mah",held=lambda c,x,y,a,b:(krompir(c,x,y,1.45,.3,2),[(c.new_path(),c.arc(x-52+g_*7,y-38+g_*24,18,0,2*pi),c.set_source_rgb(*hx("fbeec0")),c.fill()) for g_ in range(3)] if t>b_+.25 else 0),seed=0);L("MMM!",t,k+.03,YL,540,300,220);return C_(540,860,800)
@sh(T(14),(1.06,1.0,540,960),"w")
def _(c,t,u,d):
    B(c,"ulica")
    for j in range(9):z=(t*.75+j*.111)%1;x=90+j*113+40*sin(j*2);krompir(c,x,1300-1100*sin(pi*z)*(.75+.25*((j*7)%4)/3),.95,t*4+j,j) if z<.96 else 0
    for m,(x,j,s_,y) in enumerate(((300,2,.82,1380),(790,4,.82,1380),(130,0,.98,1500),(950,3,.98,1500))):jp=60*abs(sin(t*7+m*1.3));P(c,x,SEL[j],t,ex("laugh" if m%2 else "grin",look=(.3*sin(t*3+m),-.5)),s=s_,y=y-jp,air=jp/90,shad=y+4,la=(-186,50+20*sin(t*9+m)) if m!=3 else None,ra=(186,50+20*cos(t*9+m)) if m!=2 else None,lh="mah",rh="mah" if m!=2 else "mir",held=drk(1.3) if m==3 else None,seed=j)
    P(c,540,KRALJ,t,ex("grin",look=(.8,-.1)),s=1.10,y=1590,ra=(196,130+10*sin(t*6)),rh="mah",held=drk(1.6),seed=7)
    L("POTATOES!",t,T(14,"everybody"),YL,540,280,170);return D_()
# ---------------------------------------------------------------- the guard who sees nothing
@sh(T(15),(1.0,1.10,500,930),"w")
def _(c,t,u,d):
    B(c,"poljen");redovi(c,t,r0=0,r1=3);a=T(15);k=T(15,"didn't");s1=T(15,"single")
    for m,j in enumerate((4,1,0)):lopov(c,lambda u_,m=m:(hod(u_,a+m*1.05-.6,2.9,-300,1380),1370),j,t,s=.86) if a+m*1.05-.7<t<a+m*1.05+2.4 else 0
    e=ex("flat",look=(0,0)) if t<k else ex("flat",look=(-.95,0)) if t<s1 else ex("flat",look=(0,0),lid=.35);wh=t>s1
    P(c,650,FR[0],t,dict(e,mo=.10 if wh else e["mo"]),s=1.36,y=1760,la=(-150,330),heldl=puska,seed=1)
    if wh:[txt(c,"\u266a",700+60*z+20*sin(z*8),760-190*z,90,YL) if 0 else (obj(c,lambda:E(c,850+60*z+18*sin(z*9),770-200*z,17,13),YL,WLN,5),tap(c,[(865+60*z+18*sin(z*9),770-200*z),(866+60*z+18*sin(z*9),735-200*z),(866+60*z+18*sin(z*9),712-200*z)],7,YL,1,1,1)) for q in(0,1) for z in[((t-s1)*.8+q*.5)%1] if (t-s1)*.8+q*.5>=.5*q]
    return N_(540,1000)
@sh(T(16),(1.0,1.05,540,980))
def _(c,t,u,d):
    B(c,"poljen");redovi(c,t,r0=0,r1=3);a=T(16);k=T(16,"ordered");e=M[16]["e"];o=sm(dr(t,a+.05,.5))
    obj(c,lambda:c.rectangle(790,1190,230,190),hx("8a5a36"),LN,6,lambda:wood(c,790,1190,230,190,hx("8a5a36"),0,4));P(c,905,PAR,t,ex("smug",look=(-.8,.3)) if t<k else ex("smug",look=(0,0)),s=.92,y=1196,fl=-1,ra=lk((132,470),(196,70+14*sin(t*8)),sm(dr(t,e+.2,.25))) if t>e+.2 else None,rh=H(dr(t,e+.2,.25)),seed=4)
    ograda(c,1490,rupa=(400,760));kapija(c,400,1490,o,330)
    for m,j in enumerate((0,1,4)):
        t0=a+.7+m*1.05
        if t>t0:lopov(c,lambda u_,t0=t0:(hod(u_,t0,2.1,520,1380),1500+30*sm((u_-t0)/.6)),j,t,s=.98,F=ex("grin" if m else "worry",look=(-.6 if t<t0+1.3 else .6,-.1),mo=.2 if m else 0))
    q=sk(t,a+.7,.25,.12,.12);P(c,232,FR[1],t,ex("smile" if t>a+.7 else "flat",look=(.8,0)),s=1.08,y=1560,ra=lk((132,470),(134,-14),q),rh=H(q),la=(-150,330),heldl=puska,seed=2)
    W3=(e+.10,e+.32,e+.54);lik.TX.append((lambda c,tt:lss(c,t,W3,M[17]["s"]-.38,540,190,.86,1,"FOLLOW"),0,0,0,t,0,0,0));return N_(520,1050)
sh(T(17),(1.0,1.0,540,980),"w")(lambda c,t,u,d:poc(c,t-END))
S=[(a,(lambda c,t,u,d,f=f:f(c,t)) if f is poc else f,cm,fl) for a,f,cm,fl in S]
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S];WHIP.update(j for j,q in enumerate(S) if q[3]=="w")
UD=[(T(0,"illegal",0,0),22),(T(1,"leprosy"),14),(T(2,"captured"),20),(T(3,"every")+.10,16),(T(3,"single")+.10,18),(T(3,"day")+.10,26)]+[(T(10,"and")+.08+.40*m,16+4*m) for m in range(3)]+[(T(12,"stole",0,-.12),14)]
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return m[0]+(m[1]-m[0])*s,m[2],m[3],.0,j[0],j[1]
def scene(c,i,t):return FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i])
if __name__=="__main__":
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP],UD=UD),open("ev.json","w"));go(scene,SHT,cam)
