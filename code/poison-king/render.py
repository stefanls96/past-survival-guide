from stvari import *
from lss import lss
from petlja import zaj
M,END=zaj();S=[]
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
L=lambda s,t,t0,col=YL,x=540,y=300,z=150,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
hod=lambda t,t0,d,x0,x1:x0+(x1-x0)*cl((t-t0)/d)
def P(c,x,who,t,F,s=.92,y=GY,**k):person(c,x if callable(x) else (x,y),s,who,t,F,**k)
D_=lambda x=540,y=1000,R=900:LT((.80,.76,.72),[(x,y,R,(.34,.28,.18),0)],.26)               # daylight
N_=lambda x=540,y=1050,R=700:LT((.62,.68,.86),[(x,y,R,(.34,.32,.26),0)],.34)               # moonlight
C_=lambda x=540,y=1000,R=720:LT((.66,.62,.70),[(x,y,R,(.42,.34,.20),0)],.36)               # evening, prison
J_=lambda x=540,y=1000,R=800:LT((.78,.72,.76),[(x,y,R,(.36,.26,.16),0)],.28)               # sunrise
def lk(a,b,q):
    """a hand that goes up swings a little outwards, so the elbow never folds shut"""
    z=sin(pi*cl(q))*110*(1 if a[0]>0 else -1);p=ap(a,b,q);return p[0]+z,p[1]
H=lambda v,k="mah",o="mir":k if v>.45 else o
zel=lambda P_,q:dict(P_,skin=mix(P_["skin"],hx("9cc85a"),.62*q))                           # turns green
def pije(c,x,who,t,F,q,s=.92,y=GY,liq=GN,z=1.25,frm=(204,160),**k):
    """lifts a cup to his mouth: q 0 = held up, 1 = drinking. The arm is in front of the face"""
    P(c,x,dict(who,lice=(1,)) if q>.35 else who,t,F,s=s,y=y,ra=ap(frm,(128+22*(z-1.25),140+20*(z-1.25)),q),rh="drz",held=drp(z,-1.12*cl(q),liq,t),head=k.pop("head",0)-.10*cl(q),**k)
def znoj(c,x,y,t,s=1):
    for j in range(3):z=(t*1.1+j/3)%1;c.new_path();E(c,x+j*22*s+12*z,y+130*z*z,9*s,14*s);c.set_source_rgba(.65,.88,1,.95*(1-z));c.fill()
def prska(c,x,y,h,vx,n=12,col=hx("a82a44"),seed=1):
    """wine that somebody spits out"""
    if 0<h<.75:
        q=random.Random(seed)
        for j in range(n):a=.5+q.random();X=x+vx*a*h;Y=y-150*q.random()*h*2+1300*h*h*(.6+.5*q.random());c.new_path();E(c,X,Y,8+8*q.random(),7+6*q.random());c.set_source_rgba(*col,1-h/.8);c.fill()
TY=1190
# ---------------------------------------------------------------- first = last picture
def poc(c,t):
    """one uninterrupted scene: it runs from the last line (t<0) over the cut into the first line, nothing starts or stops at t=0"""
    B(c,"dvor_");k=T(0,"poisoned",0,-.02);v=t-k;a=t+3;q=sk(t,k-.62,.24,.12,.06)*(v<.16)+(1-sm(dr(v,.16,.16)))*(v>=.16);g=sm(dr(v,-.02,.35));pad_=max(0,v-.72);f=min(1,pad_/.5)**2
    for x,j,fl in((150,0,1),(930,3,-1)):sh_=v>.05;P(c,x,GO[j],a,ex("shock",look=(.9,-.1)) if sh_ else ex("grin" if j else "smile",look=(.9,-.2)),s=.88,fl=fl,ra=ap((196,190+8*sin(a*3+j)),(206,250),sm(dr(v,.05,.2))),rh="drz",held=drp(1.1,.1*sin(a*3),hx("8a2438"),a),seed=j)
    F=ex("laugh",look=(.2,-.1),mo=.5+.35*abs(sin(a*7))) if v<-.62 else ex("calm",look=(.2,-.2),lid=.5,mo=0) if v<-.06 else ex("shock",look=(.3*sin(a*20),.1),mo=.7)
    if f<1:
        W_=zel(dict(OTAC,krn=0 if v>.70 else 1),g);y=GY+900*f
        if v<.16:pije(c,540,W_,a,F,cl(q),s=1.0,y=y,seed=2,frm=(204,150+8*sin(a*3)))
        else:P(c,540,W_,a,F,s=1.0,y=y,ra=lk((150,150),(204,84+14*sin(a*26)),1-q),la=lk((-132,470),(-204,84+14*sin(a*26+1)),1-q),rh="mah",lh="mah",seed=2,lean=-.30*sm(dr(v,.55,.5))+.03*sin(a*24)*(v<.7))
    if v>.70:h=v-.70;kr=(GY-800-84+20+6);Y=min(TY+2,kr-520*h+1350*h*h);z_=1 if Y<TY+2 else 0;h1=.98;rt=-(h*9) if z_ else .16*math.exp(-max(0,h-h1)*6)*sin((h-h1)*24);K_=(540+110*min(1,h/.9),Y)
    sto(c,TY);tanjir(c,250,TY+6,.95,"supa");tanjir(c,850,TY+6,.95,"supa");tanjir(c,440,TY+16,1.15,"pile")
    if v>.70:LWs(1.2);kruna(c,K_[0],K_[1],1.1,rt)
    if v>=.16:h=v-.16;X,Y=700+240*h,min(TY-6,900-200*h+1700*h*h);pehar(c,X,Y,1.2,min(1.6,h*6) if Y<TY-6 else 1.57,None)
    L("120 BC",t,T(0,"120",0,-.12),YL,540,300,210,k-.06);L("POISONED!",t,k+.02,GR,540,300,185);return D_()
sh(0,(1.03,1.08,540,1000))(poc)
@sh(T(0,"dinner",0,-.06),(1.0,1.06,540,960))
def _(c,t,u,d):
    B(c,"dvor_");k=T(0,"party",0,-.02);h=t-k
    for m,(x,j) in enumerate(((140,0),(410,1),(690,2),(945,3))):
        fl=1 if m%2==0 else -1;z=h-.05*m;F=ex("worry",look=(.7,.9),mo=0) if z<0 else ex("yuck",look=(.4,.2),mo=.45) if z<.35 else ex("shock",look=(.5,.5),mo=.3);P(c,x,GO[j],t,F,s=.94,fl=fl,ra=(176,236),rh="drz",held=drp(1.1,.1*sin(t*9+j),hx("8a2438"),t),seed=j,head=-.08*(0<z<.3))
        prska(c,x+fl*50,GY-690*.94,z,fl*430,14,seed=j)
    sto(c,TY);[tanjir(c,x,TY+6,.85,"supa") for x in(150,900)];tanjir(c,360,TY+14,1.0,"pile");LWs(1.1);kruna(c,650,TY+2,1.05);return D_()
# ---------------------------------------------------------------- the boy and his mother
@sh(T(1),(1.0,1.08,540,1040),"w")
def _(c,t,u,d):
    B(c,"dvor_");y=2010-150*sk(t,T(1)+.10,.30,.05,.12)-28*sm(dr(t,T(1,"only"),.3));P(c,470,DEC,t,ex("shock",look=(.9,.25),mo=0),s=1.02,y=y,seed=3,shad=0,nolegs=1,la=None);sto(c,TY)
    LWs(1.2);kruna(c,760,TY+2,1.25);tanjir(c,140,TY+8,1.0,"supa")
    for d_ in(-1,1):h_=y<1900;x=470+d_*128;(obj(c,lambda:smooth(c,[(x-34,TY-20),(x-30,TY-44),(x,TY-50),(x+30,TY-44),(x+34,TY-18),(x+24,TY+16),(x-24,TY+16)]),DEC["skin"],dkn(DEC["skin"],.36),5,lambda:[tap(c,[(x+q,TY-22),(x+q,TY+12)],3.4,mix(DEC["skin"],(.7,.32,.34),.5),.9,1,1) for q in(-14,0,14)]) if h_ else 0)
    L("HIS SON",t,T(1,"son"),YL,540,300,180);return D_(500,1080)
@sh(T(1,"but"),(1.0,1.16,540,900))
def _(c,t,u,d):
    B(c,"dvor_");k=T(1,"good");q=sm(dr(t,k,.5));P(c,540,DEC,t,mixx(ex("worry",look=(-.6,.2),mo=0),ex("angry",look=(1,.05),lid=.38,frown=.6),q),s=1.55,y=1950,seed=3,head=.05*q);L("HMM...",t,k,YL,540,300,170);return D_(540,900,760)
@sh(T(1,"his",1,-.06),(1.0,1.12,540,900),"w")
def _(c,t,u,d):
    B(c,"dvor_");k=T(1,"mother");h=t-k;z=cl((h+.16)/.20)**2;y0=1900-1.42*(800+84-20);P(c,540,dict(MAMA,krn=1 if h>.04 else 0),t,ex("smug",look=(-.9*(h<.45),0),lid=.35),s=1.42,y=1900,ra=(196,196+5*sin(t*3)),rh="drz",held=drb(1.25,.12+.06*sin(t*4),dy=-62),sq=1-.05*math.exp(-max(0,h-.04)*12)*(h>.04),seed=2)
    if h<=.04:LWs(1.4);kruna(c,540,(1-z)*-200+z*(y0+8),.92*1.42*.95)
    L("MOM.",t,k+.10,hx("c89af0"),540,300,210);return D_(540,860,760)
@sh(T(2),(1.0,1.05,540,1000),"w")
def _(c,t,u,d):
    B(c,"dvor_");k=T(2,"charge");q=sk(t,k,.32,.10,.05);P(c,360,DEC,t,ex("worry",look=(.9,.0) if t<k+.2 else (.3,.9),mo=0),s=.86,y=1520,seed=3)
    P(c,770,dict(MAMA,krn=1),t,ex("grin",look=(.9,.3)),fl=-1,s=1.04,y=1480,ra=ap((150,330),(250,300),q),rh="mah",la=(-60,330),lh="mir",lean=.05*q,seed=2);sto(c,TY);tanjir(c,700-330*q,TY+12,1.25,"supa",GN,t);para(c,700-330*q,TY-70,t,1.6);L("EAT UP!",t,k+.12,YL,540,300,180);return D_()
@sh(T(2,"dinner"),(1.0,1.18,540,900))
def _(c,t,u,d):
    B(c,"dvor_");P(c,540,DEC,t,ex("shock",look=(0,1),mo=.05),s=1.5,y=1840,seed=3,head=.02*sin(t*40));sto(c,1230);tanjir(c,540,1330,3.0,"supa",GN,t);z=cl(u/1.1)
    for j in range(5):q=(t*.6+j/5)%1;c.new_path();E(c,330+j*105+20*sin(q*7+j),1170-420*q,24+40*q,20+34*q);c.set_source_rgba(*GN,.42*(1-q)*min(1,q*6));c.fill()
    lob(c,800+16*sin(t*3),1010-250*z,5.0*bk(cl(u/.35)),.92*(1-cl((z-.75)/.25)),lic(GN,.55));return C_(540,1050,900)
# ---------------------------------------------------------------- away
@sh(T(3),(1.0,1.05,540,980),"w")
def _(c,t,u,d):
    B(c,"dvorn");X=lambda u_:(hod(u_,T(3)-.1,d+.35,-60,1230),1500);P(c,X,DEC,t,ex("shock",look=(-.8,.1),mo=.2),s=.95,walk=1.35,sp=1.5,lean=.16,la=None,seed=3)
    for j in range(4):puff(c,X(t)[0]-150-j*50,1500,(u*2.2+j*.22)%.7,60,5,hx("8a84b0"),j,.7)
    return N_(X(t)[0],1100,760)
@sh(T(3,"hid"),(1.0,1.10,540,1080),"w")
def _(c,t,u,d):
    B(c,"plann");q=sk(t,T(3,"hid")+.28,.25,.08,.14);c.save();c.rectangle(-200,-200,1500,1680);c.clip();P(c,560,DEC,t,ex("worry",look=(.95*sin(t*3.2),0),mo=0),s=1.15,y=2150-205*q,shad=0,nolegs=1,seed=3);c.restore();kamen(c,540,1560,840,400,3,"5a5a7a");kamen(c,130,1600,380,210,5,"4e4e6c");kamen(c,980,1610,340,190,7,"4e4e6c");return N_(560,1000,560)
def vatra(c,x,y,t):
    soft(c,x,y-70,300,240,(1,.7,.3),.40);[tap(c,[(x-80,y+a),(x,y-6),(x+84,y-a)],24,hx("5a3624"),1,1,1) for a in(16,-12)]
    for j,(d_,s_) in enumerate(((-30,.8),(30,.85),(0,1.25))):h=(110+24*sin(t*11+j*2))*s_;X=x+d_+5*sin(t*13+j);w_=36*s_;fillp(c,[(X-w_,y),(X-w_*1.2,y-h*.5,X-w_*.2,y-h*.6,X+4*sin(t*9),y-h*1.25),(X+w_*.3,y-h*.6,X+w_*1.2,y-h*.5,X+w_,y)],hx(("f08030","f08030","f8b840")[j]),.96)
@sh(T(4),(1.0,1.06,540,1040),"w")
def _(c,t,u,d):
    B(c,"pecina");k=T(4,"one");v=t-k;kamen(c,400,1500,300,170,2,"5c5468");W_=DEC if v<0 else MLAD;s=.86 if v<0 else 1.02;P(c,400,W_,t,ex("sad",look=(.9,.5)) if v<0 else ex("worry",look=(.6,-.6),mo=0),s=s,y=1540,sit=1,ra=(92,474),la=(-92,474),rh="mir",lh="mir",seed=3,shad=0);vatra(c,780,1540,t);puff(c,400,1240,v,260,11,(.85,.82,.92),2,.6);L("GROWN UP",t,k+.05,YL,540,300,150,T(4,"he",1));return LT((.52,.54,.72),[(740,1400,680,(.62,.40,.16),0)],.36)
@sh(T(4,"would"),(1.0,1.05,540,960))
def _(c,t,u,d):
    B(c,"pecina");k=T(4,"home");e=T(4,"eat");q=bk(cl((t-k)/.3));P(c,270,MLAD,t,ex("worry",look=(.8,-.7),mo=0) if t<e else ex("sad",look=(.4,.9)),s=1.12,y=1640,la=None if t<e else (-20,330),ra=None if t<e else (52,330),lh="mah",rh="mah",seed=3);misao(c,735,500,q,1.0,-1)
    if q>.6:c.save();c.new_path();c.rectangle(440,250,600,440);c.clip();P(c,690,dict(MAMA,krn=1),t,ex("smug",look=(.3,.1),lid=.35),s=.62,y=950,shad=0,seed=2,ra=(190,250),rh="drz",held=lik3.iza(lambda c,x,y,a,b:(tanjir(c,x+30,y-14,1.05,"supa",GN,t),para(c,x+30,y-90,t,1.2))));c.restore()
    L("GRRR",t,e,YL,760,1180,130,1e9,.08+.05*sin(t*30));return LT((.56,.58,.76),[(420,1200,760,(.52,.36,.16),0)],.34)
# ---------------------------------------------------------------- a little poison every day
def zalog(c,x,y,n,seed=1,s=.8):
    """pile of empty bottles"""
    q=random.Random(seed);r_=0;k=0;m=max(1,math.ceil((math.sqrt(8*n+1)-1)/2-1e-6))
    while k<n:
        for j in range(max(1,m-r_)):
            if k<n:boca(c,x+(j-(max(1,m-r_)-1)/2)*78*s,y-56*s-r_*92*s,s,q.uniform(-.12,.12),0);k+=1
        r_+=1
def kasika(c,x,y,rot,pun):
    c.save();c.translate(x,y);c.rotate(rot);w_=hx("a87a4a");tap(c,[(60,0),(0,0),(-70,-2)],17,LN,1,1,1);tap(c,[(60,0),(0,0),(-70,-2)],9,w_,1,1,1);obj(c,lambda:E(c,-104,-2,40,22),w_,LN,5);pun and obj(c,lambda:E(c,-104,-8,31,15),GN,GD,4,lambda:soft(c,-112,-12,9,4,(1,1,1),.8));c.restore()
@sh(T(5),(1.0,1.06,540,980),"w")
def _(c,t,u,d):
    B(c,"planz");k=T(5,"morning");q=sk(t,T(5)+.15,.3,.1,.1);kamen(c,840,1560,330,230,4);boca(c,800,1268,1.0);boca(c,890,1272,.9,.05);P(c,400,MLAD,t,ex("sleep",mo=.7*cl(q),smile=.2) if t<k+.2 else ex("smile",look=(.9,.5)),s=1.04,y=1540,la=lk((-132,470),(-214,60),q) if t<k+.45 else None,ra=lk((132,470),(214,60),q) if t<k+.45 else lk((214,60),(190,320),sm(dr(t,k+.45,.3))),lh="mah",rh="mah",seed=3);L("DAY 1",t,k,YL,540,300,200);return J_(420,1000)
@sh(T(5,"he"),(1.0,1.10,560,900))
def _(c,t,u,d):
    B(c,"planz");k=T(5,"bit",0,-.05);q=sk(t,T(5,"swallowed"),.5,.05,.02);g=t>k;W_=dict(MLAD,lice=(1,))
    P(c,520,W_,t,ex("worry",look=(.4,.6),mo=.55*cl(q)) if not g else ex("yuck",look=(.2,.1),mo=0,lid=.7),s=1.5,y=1880,seed=3,ra=ap((206,230),(150,112),cl(q)) if not g else ap((150,112),(210,220),sm(dr(t,k+.05,.25))),rh="drz",held=u_ruci(lambda c,x,y:kasika(c,x-8,y-4,.10,not g)),head=.05*g*sin(t*30));znak(c,815,440,1.0,bk(cl((t-T(5,"swallowed")-.1)/.25)));L("GULP",t,k+.03,GR,300,360,140,1e9,-.12);return J_(540,860,740)
@sh(T(5,"just"),(1.10,1.0,540,880))
def _(c,t,u,d):
    B(c,"planz");k=T(5,"sick",0,-.12);g=sm(dr(t,T(5,"just"),.5));P(c,540,zel(MLAD,g),t,ex("worry",look=(.6*sin(t*5),.3),mo=0) if t<k else ex("yuck",look=(-.2,.6),lid=.5,mo=.12),s=1.5,y=1880,seed=3,la=lk((-132,470),(-34,330),g),lh="mah",ra=lk((132,470),(60,330),g),rh="mah",head=.10*sin(t*4),lean=.05*sin(t*3.1));znoj(c,650,600,t,1.5)
    for j in range(3):q=((t-T(5,"just"))*.8+j/3)%1;c.new_path();E(c,430+j*120+20*sin(q*8),470-200*q,12+10*q,12+10*q);c.set_source_rgba(*GN,.7*(1-q));c.fill()
    znak(c,815,440,1.0,1);L("BLEH.",t,k+.03,GR,540,300,180);return J_(540,880,740)
@sh(T(6),(1.0,1.08,540,940),"w")
def _(c,t,u,d):
    B(c,"planz");k=T(6,"more",0,-.05);z=T(6,"little",0,-.25);q=sk(t,z,.28,.1,.05)*(t<k+.12)+(1-sm(dr(t,k+.12,.2)))*(t>=k+.12);g=.45+.55*sm(dr(t,k,.3));kamen(c,870,1620,300,210,4);zalog(c,870,1420,3,2,.8)
    pije(c,480,zel(MLAD,g),t,ex("worry",look=(.7,.3),mo=.1) if t<z+.1 else ex("calm",lid=.6,mo=0) if t<k+.12 else ex("shock",look=(.4*sin(t*18),0),mo=.05,lid=.1),cl(q),s=1.32,y=1760,z=1.45,liq=GN if t<k+.12 else None,seed=3,lean=.05*sin(t*5)*(t>k));znak(c,850,470,.9,1);L("DAY 2",t,T(6,"next"),YL,540,300,200);return J_(500,900,760)
def dan(n,lab,r,W_,g,F):
    def f(c,t,u,d):
        B(c,"planz");kk=n//2;zalog(c,150,1620,kk,3,.86);zalog(c,935,1620,kk,8,.86);j=cl(u/.10);P(c,540,zel(W_,g),t,F(t),s=1.12,y=1650,seed=3,ra=(204,200),rh="drz",held=drp(1.35,0,GN,t));puff(c,150,1620,u-.05,220,9,(.8,.72,.66),n,.5);puff(c,935,1620,u-.05,220,9,(.8,.72,.66),n+1,.5);L(lab,t,r+.05,YL,540,300,200);return J_(540,1100,760)
    return f
sh(T(7),(1.0,1.03,540,1040),"w")(dan(6,"DAY 100",T(7),MLAD,.55,lambda t:ex("yuck",look=(.8,.1),mo=0)))
sh(T(7,"years"),(1.07,1.12,540,1040))(dan(20,"DAY 1000",T(7,"years"),BRAD,.22,lambda t:ex("flat",look=(.8,.0))))
@sh(T(7,"his"),(1.0,1.12,540,900))
def _(c,t,u,d):
    B(c,"planz");k=T(7,"used",0,.05);a=T(7,"his");q=sk(t,a+.08,.25,.08,.04)*(t<k)+(1-sm(dr(t,k,.2)))*(t>=k);v=sm(dr(t,k,.2));zalog(c,100,1700,14,3,.9);zalog(c,990,1700,14,8,.9);sjaj(c,540,820,t,v,1200,al=.28)
    pije(c,520,BRAD,t,ex("calm",lid=.7,mo=0,smile=.3) if t<k else ex("grin",look=(0,-.1)),cl(q),s=1.42,y=1820,z=2.0,liq=GN if t<k else None,frm=(214,190),seed=3);L("MMM!",t,k+.05,YL,540,300,220);return J_(540,860,800)
# ---------------------------------------------------------------- home
@sh(T(8),(1.0,1.05,540,1000),"w")
def _(c,t,u,d):
    B(c,"dvor_");a=T(8);[P(c,x,GO[j],t,ex("shock",look=(.9,0)),s=.84,y=1400,fl=-1,seed=j,la=(-150,200),ra=(150,200),lh="mah",rh="mah") for x,j in((960,0),(790,2))];X=lambda u_:(hod(u_,a-.1,d+.1,-200,470),1500);P(c,X,BRAD,t,ex("smug",look=(.9,0)),s=1.12,walk=1.,sp=.9,seed=3);return D_(480,1000)
@sh(T(8,"locked"),(1.0,1.06,540,940),"w")
def _(c,t,u,d):
    B(c,"tamnica_");k=T(8,"mother");P(c,540,MAMA,t,ex("angry",look=(.2,0),mo=.0) if t<k else ex("shout",look=(0,0),mo=.4+.3*sin(t*16)),s=1.16,y=1560,la=(-190,200),ra=(190,200),lh="drz",rh="drz",seed=2,lean=.03*sin(t*14));q=sk(t,T(8,"locked")+.12,.16,.02,.05);c.save();c.translate(0,-1500*(1-min(1,q)));resetke(c,40,1040,120,1640,6);c.restore();L("BYE, MOM.",t,k,hx("c89af0"),540,320,170);return C_(540,980,800)
@sh(T(8,"took"),(1.0,1.08,540,940),"w")
def _(c,t,u,d):
    B(c,"dvor_");k=T(8,"throne");h=t-k;z=cl((h+.2)/.2)**2;v=sm(dr(t,k,.2));sjaj(c,540,760,t,v,1200,al=.30);presto(c,540,1290,1.15);s=1.10;y=1500;P(c,540,dict(KRALJ1,krn=1 if h>0 else 0),t,ex("smile",look=(0,-.6)) if h<0 else ex("smug",look=(0,0)),s=s,y=y,sit=1,la=(-150,452),ra=(150,452),lh="mir",rh="mir",seed=3,sq=1-.05*math.exp(-max(0,h)*12)*(h>0),shad=0);skut(c,540,y,s,KRALJ1)
    if h<=0:LWs(1.1);kruna(c,540,(1-z)*60+z*(y-s*(800+84-20)+8),.92*s*.95)
    return D_(540,900,860)
@sh(T(9),(1.0,1.10,540,880),"w")
def _(c,t,u,d):
    B(c,"dvorn");k=T(9,"enemies");P(c,300,GO[1],t,ex("smug",t,1,look=(.9,0),frown=.6),s=1.30,y=1760,lean=.06,seed=1);P(c,800,GO[2],t,ex("angry",look=(.9,.2),lid=.4),fl=-1,s=1.30,y=1760,lean=.06,ra=(178,280),rh="drz",held=drb(1.05,.06*sin(t*5),dy=-62),seed=2);L("PSST...",t,T(9,"scare"),YL,540,300,160);return N_(540,900,640)
@sh(T(9,"he"),(1.0,1.10,540,960),"w")
def _(c,t,u,d):
    B(c,"dvor_");z=T(9,"drank",0,-.05);k=T(9,"poison")+.45;q=sk(t,z,.3,.12,.05)*(t<k)+(1-sm(dr(t,k,.25)))*(t>=k);w_=T(9,"front")
    for x,j,fl in((120,1,1),(300,0,1),(790,3,-1),(970,2,-1)):P(c,x,GO[j],t,ex("worry",look=(.9,-.1),mo=0) if t<z+.2 else ex("shock",look=(.9,-.1),mo=.5+.3*(t>w_)),s=.82,y=1400,fl=fl,seed=j,la=(-60,250) if t>w_ else None,ra=(110,250) if t>w_ else None,lh="mah",rh="mah")
    pije(c,540,KRALJ1,t,ex("smug",look=(0,0)) if t<z else ex("calm",lid=.75,mo=0) if t<k else ex("smug",look=(.8*sin(t*2.2),0)),cl(q),s=1.14,y=1540,z=1.5,liq=GN if t<k else None,frm=(212,150),seed=3);sto(c,TY+30);tanjir(c,360,TY+44,1.2,"pile");tanjir(c,860,TY+40,.95,"supa");L("GASP!",t,w_,YL,540,300,170);return D_()
@sh(T(9,"and"),(1.0,1.08,540,940))
def _(c,t,u,d):
    B(c,"dvor_");k=T(9,"finished",0,.0);b_=sk(t,k,.24,.10,.05);v=sm(dr(t,k+.34,.2));cu=cl(b_)*(1-v);pd=T(9,"dinner",0,-.02);g=max(0,t-pd)
    for x,j,fl in((170,0,1),(920,3,-1)):f=min(1,g/.45)**2 if j==0 else 0;P(c,x,GO[j],t,ex("shock",look=(.9,-.1),mo=.3) if f<=0 else ex("sleep",mo=.3),s=.92,y=1450+1000*f,fl=fl,lean=-.5*f,seed=j)
    P(c,540,dict(KRALJ1,lice=(1,)) if cu>.3 else KRALJ1,t,ex("calm",look=(.4,.2),mo=.6*cu,lid=.2) if v<.5 else ex("smile",look=(0,0),mo=.05+.16*abs(sin(t*11)),lid=.35),s=1.22,y=1600,ra=ap((206,196),(150,196),cu),rh="drz",held=drk_(1.15,.30-.95*cu,3 if v>.02 else 0),seed=3);sto(c,TY+40);tanjir(c,430,TY+54,1.2,"kosti");L("YUM.",t,k+.45,YL,540,300,200);return D_()
@sh(T(10),(1.0,1.05,540,980),"w")
def _(c,t,u,d):
    B(c,"dvorn");k=T(10,"even",0,-.1);a=T(10);X=lambda u_:((hod(u_,a-.2,.8,1240,955) if u_<k else hod(u_,k+.35,1.0,955,1330)),1440);tr=t>k+.35
    P(c,X,UB,t,ex("smug",look=(.9,0)) if t<k-.15 else ex("shock",look=(.9,.2),mo=.1),fl=1 if tr else -1,s=.98,walk=.7 if t<a+.6 else 1.1 if tr else 0.,sp=.8 if not tr else 1.4,ra=(176,300) if not tr else (150,330),rh="drz",held=drb(1.0,0,dy=-62),seed=5)
    P(c,290,KRALJ1,t,ex("smile",look=(.3,.7)),s=1.12,y=1530,ra=(206,226),rh="drz",held=u_ruci(lambda c,x,y:boca(c,x+16,y-8,1.15,1.95,.7,cep=0)),seed=3);sto(c,TY+20);tanjir(c,560,TY+34,1.45,"pile",GN if t>a+.35 else None);yy_=GY+80-(800-226)*1.12
    if t<k+.6:tap(c,[(290+1.12*206+82,yy_+12),(588,yy_+80),(582+4*sin(t*20),TY-90)],17,GN,.95,1,1)
    para(c,560,TY-110,t,1.5);return N_(520,1000,760)
@sh(T(11),(1.0,1.10,540,880),"w")
def _(c,t,u,d):
    B(c,"dvor_");q=sm((t-T(11)-.1)/max(.5,T(11,"he")-T(11)-.2));W_=dict(KRALJ1,hair=mix(KRALJ1["hair"],KRALJ2["hair"],q),beard=mix(KRALJ1["beard"],KRALJ2["beard"],q),bcol=mix(KRALJ1["bcol"],KRALJ2["bcol"],q),long=.4*q);P(c,540,W_,t,ex("smile",look=(.2,0),mo=.04+.14*abs(sin(t*10)),lid=.2+.15*q),s=1.40,y=1810,ra=(202,196),rh="drz",held=drk_(1.1,.2+.1*sin(t*4),2),seed=3);n=int(1+49*cl(q));L(f"{n} YEARS" if n>1 else "1 YEAR",t,T(11)+.02,YL,540,300,190);return D_(540,860,800)
@sh(T(11,"he"),(1.06,1.0,540,980))
def _(c,t,u,d):
    B(c,"dvor_");k=T(11,"any")
    for m,(x,j,fl) in enumerate(((120,0,1),(300,1,1),(790,2,-1),(965,3,-1))):P(c,x,GO[j],t,ex("worry",look=(.5,.9),mo=0) if t<k else ex("worry",look=(.95,-.1),mo=.1),s=.86,y=1420,fl=fl,seed=j,la=(-34,404),ra=(74,404),lh="mir",rh="mir",head=.05*sin(t*8+m))
    P(c,540,KRALJ2,t,ex("smile",look=(0,.2),mo=.05+.16*abs(sin(t*11)),lid=.35),s=1.14,y=1540,ra=(200,180),rh="drz",held=drk_(1.05,.2+.1*sin(t*4),3),seed=3);sto(c,TY+20);[tanjir(c,x,TY+30,.85,"supa") for x in(130,310,790,960)];tanjir(c,540,TY+44,1.2,"kosti");return D_()
# ---------------------------------------------------------------- his own son
@sh(T(12),(1.0,1.08,560,900),"w")
def _(c,t,u,d):
    B(c,"dvor_");k=T(12,"throne");presto(c,390,1290,1.10);P(c,390,KRALJ2,t,ex("smile",look=(-.3,.1),lid=.4),s=1.04,y=1490,sit=1,la=(-150,452),ra=(150,452),lh="mir",rh="mir",seed=3,shad=0);skut(c,390,1490,1.04,KRALJ2);q=sm(dr(t,T(12,"wanted"),.3));P(c,850,SIN,t,mixx(ex("calm",look=(.5,0)),ex("smug",look=(.95,-.75),lid=.3),q),fl=-1,s=1.10,y=1530,lean=.07*q,seed=6)
    v=cl((t-T(12,"wanted"))/.3);[krug(c,x,y,((t-T(12,"wanted"))*1.1+j*.4)%1,YL,8,8,44) for j,(x,y) in enumerate(((320,560),(470,540)))] if v>0 else 0;L("HIS SON",t,T(12,"son"),YL,540,290,180);return D_(560,950,860)
@sh(T(13),(1.0,1.06,540,960))
def _(c,t,u,d):
    B(c,"dvor_");k=T(13,"useless",0,-.05);v=t-k;kp=ap((178,290),(214,110),sk(t,k,.18,.2,.25));P(c,300,dict(KRALJ2,lice=(1,)),t,ex("calm",lid=.7,mo=0,smile=.4),s=1.06,y=1500,ra=(124,134+4*sin(t*9)),rh="drz",held=u_ruci(lambda c,x,y:boca(c,x+4,y-10,1.35,-1.35,.7,cep=0)),head=-.10,seed=3)
    if v>=.10:h=v-.10;boca(c,800-214*1.1+760*h,1530-690*1.1-1500*h+2300*h*h,1.15,h*11)
    P(c,800,SIN,t,ex("flat",look=(.9,0),brow=-.4) if v<0 else ex("smug",look=(0,0),lid=.45),fl=-1,s=1.10,y=1530,ra=kp,rh="drz" if v<.10 else "mah",held=drb(1.05,0,dy=-62) if v<.10 else None,seed=6)
    sto(c,TY+30);tanjir(c,300,TY+44,1.15,"pile",GN);L("GLUG GLUG",t,T(13)+.1,GR,330,330,110,k,-.06);L("USELESS.",t,k+.05,YL,540,300,180);return D_()
@sh(T(14),(1.0,1.05,540,960),"w")
def _(c,t,u,d):
    B(c,"dvor_");k=T(14,"army",0,-.08);e=M[14]["e"];r_=[sk(t,k+.07*j,.28,.05,.10) for j in range(5)]
    for m,(x,j) in enumerate(((255,1),(825,2),(60,0),(1020,3))):
        z=r_[m];kw=dict(ra=(204,300+14*sin(t*3+m)),rh="drz",held=u_ruci(lambda c,x,y:koplje(c,x,y,84,1.02))) if m>1 else dict(la=(-60,330),heldl=lik3.iza(lambda c,x,y,a,b:stit(c,x+50,y,128)))
        P(c,x,VOJ[j],t,ex("angry",look=(.8,0)),s=1.02,y=1440+900*(1-z),fl=1 if x<540 else -1,seed=j,shad=0,blink=False,**kw)
    P(c,840,SIN,t,ex("smug",look=(.6,0),lid=.4),fl=-1,s=.98,y=1500+900*(1-r_[4]),seed=6,shad=0) if 0 else 0
    lo=t-k;F=ex("smile",look=(.4,.3),mo=.05+.2*abs(sin(t*11)),lid=.3) if lo<.25 else ex("worry",look=(-.95,-.1),mo=0) if lo<.75 else ex("worry",look=(.95,-.1),mo=0) if lo<1.25 else ex("flat",look=(0,0),brow=-.5)
    P(c,540,KRALJ2,t,F,s=1.18,y=1650,ra=ap((204,190),(150,340),sm(dr(t,k+.25,.35))),rh="drz",held=drk_(1.1,.25,2),seed=3);sto(c,TY+40);tanjir(c,470,TY+54,1.2,"pile",GN);L("OH.",t,e+.02,YL,540,300,1,0);W3=(e+.12,e+.36,e+.60);lik.TX.append((lambda c,tt:lss(c,t,W3,M[15]["s"]-.34,540,140,.76,1,"FOLLOW"),0,0,0,t,0,0,0));return D_(540,980,860)
sh(T(15),(1.0,1.03,540,1000),"w")(lambda c,t,u,d:poc(c,t-END))
S=[(a,(lambda c,t,u,d,f=f:f(c,t)) if f is poc else f,cm,fl) for a,f,cm,fl in S]
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S];WHIP.update(j for j,q in enumerate(S) if q[3]=="w")
UD=[(T(0,"poisoned",0,-.02),16),(T(0,"poisoned",0,-.02)+1.68,8),(T(1,"mother")+.04,10),(T(7)+.08,14),(T(7,"years")+.08,22),(T(8,"locked")+.26,18),(T(8,"throne"),12),(T(9,"dinner",0,-.02)+.45,8),(T(14,"army",0,-.08)+.12,14)]
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return m[0]+(m[1]-m[0])*s,m[2],m[3],.0,j[0],j[1]
def scene(c,i,t):return FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i])
if __name__=="__main__":
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP],UD=UD),open("ev.json","w"));go(scene,SHT,cam)
