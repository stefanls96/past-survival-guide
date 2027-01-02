"""the shots, part 2: chapters 6-12"""
from r1 import *
UM=ex("worry",look=(.1,-.1),mo=.3,lid=.5)                                                                     # very tired
HX=966;SY=842                                                                                         # Hans on the stage
TOR=lambda:LT((.54,.56,.84),[(90,500,620,(.5,.32,.12),.35),(1830,500,620,(.5,.32,.12),.35),(960,600,760,(.30,.24,.16),0)],.34)
def noc_bina(c,t,n=17):
    ST(c,t,"trgN",n,1,2);[baklja(c,x,760,.85,t+x) for x in(90,1830)]
def suze(c,x,y,t,s=1):
    for d in(-1,1):
        for j in range(2):z=(t*.9+j/2+(d>0)*.25)%1;c.new_path();E(c,x+d*30*s,y+120*z*s,7*s,11*s);c.set_source_rgba(.62,.86,1,.95*min(1,(1-z)*3));c.fill()
# ================================================================ 6 on the stage
@sh(T(41),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    k=T(41,"wave");e=T(41,"she");ST(c,t);red(c,t,((200,4,2),(460,8,1),(1420,2,0),(1690,5,4)),.64,836);igra(c,960,HANS,t,ex("grin",look=(.5,.3)) if t<e else ex("worry",look=(.9,.5),mo=.05),v=1 if k<t<e else 0,s=.80,y=SY,seed=2);return DAN()
@sh(T(41,"she"),(1.08,1.15,960,500))
def _(c,t,u,d):B(c,"trgD",1);[P(c,x,NAR[j],t,ex("worry",look=(.2,-.5),mo=0),s=.78,y=960,seed=j,fl=f) for x,j,f in((420,10,1),(1500,7,-1))];P(c,960,ZENA,t,ex("flat",look=(.2,-.4),brow=-.5),s=.94,y=1030,seed=2);return DAN(960,480,760)
@sh(T(91),(1.1,1.14,960,560),"w")
def _(c,t,u,d):
    ST(c,t);a=T(91,"on",1);k=T(91,"you",2);igra(c,510,PEK,t,ex("worry",look=(.9,0),mo=.1),v=2,s=.72,y=SY,seed=3);igra(c,1410,MAJ,t,ex("worry",look=(.9,0),mo=.1),v=0,s=.72,y=SY,seed=4,fl=-1);lk_=-.6 if t<a else .9
    igra(c,960,HANS,t,ex("smile",look=(lk_ if t<k else .9*(-1)**int((t-k)/.6),0),mo=0),v=2,s=.74,y=SY,seed=2);L("THE BAKER",t,T(91,"baker"),YL,500,915,80,k);L("GAVE AWAY HER BABY",t,T(91,"gave"),YL,1380,915,74,k);return DAN()
@sh(T(42),(1.02,1.10,960,480),"w")
def _(c,t,u,d):
    noc_bina(c,t);q=sm(dr(t,T(42,"burn",0,-.05),.25));X=960;igra(c,X,HANS,t,ex("worry",look=(.1,.7),mo=.35),v=2,s=.84,y=SY,seed=2);znoj(c,990,280,t)
    if q>0:[flame(c,X+x,850,(1.5+.4*sin(t*9+x))*q,t+x*.1) for x in(-90,-34,30,88)]
    return TOR()
@sh(T(42,"by",1),(1.04,1.10,960,500))
def _(c,t,u,d):ST(c,t,"trgJ");igra(c,960,dict(HANS,leg=hx("b8b4c0")),t,ex("shock",look=(0,1),mo=.05),v=3,s=.86,y=SY,seed=2);L("HELLO?",t,T(42,"can't"),YL,1330,700,100,1e9,.08);return JUT()
@sh(T(43),(1.15,1.22,960,430),"w")
def _(c,t,u,d):
    ST(c,t);k=T(43,"hold",0,-.1);z=.14*sin(t*34)*(t<k);h=t-k
    igra(c,900,HANS2,t,ex("worry",look=(.9,-.1),mo=.45) if t<k else ex("sad",look=(.6,.9)),v=2,s=.86,y=880,seed=2,amp=.5,ra=(150+16*sin(t*31),196+12*sin(t*27)),rh="drz" if t<k else "mah",held=drz_(lambda c,x,y:casa(c,x+6,y-14,1.0,z-.2)) if t<k else None)
    if h>0:casa(c,1034+120*h,360-60*h+1300*h*h,.92,h*6)
    for j in range(12):r_=random.Random(j);g=(t*1.6+j/12)%1;c.new_path();E(c,1040+90*(r_.random()-.3)*g*2,320-60*g+340*g*g,7,10);c.set_source_rgba(.5,.78,.95,.9*(1-g)*(h<.3));c.fill()
    return DAN(960,480,800)
@sh(T(43,"you",2),(1.05,1.14,1000,500))
def _(c,t,u,d):
    k=T(43,"otto",0,-.05);noc_bina(c,t);q=sk(t,k,.25,.0,.25);lg=sm(dr(t,T(43,"sleep"),.5))*(t<k)
    otto(c,t,860,HANS2,F=ex("sleep",mo=.15) if lg>.3 else ex("worry",lid=.7) if t<k else ex("shock",look=(.9,0),mo=.1),gore=46*q*(t>k),amp=.45);lg>.5 and zzz(c,930,230,t);return TOR()
@sh(T(44),(1.30,1.45,1060,420))
def _(c,t,u,d):ST(c,t);otto(c,t,820,HANS2,F=UM,FO=ex("smug",look=(0,0)),gore=40,amp=.5);L("OTTO",t,T(44),YL,1480,180,0.1);return DAN(1150)
@sh(T(45),(1.0,1.05,960,540),"w")
def _(c,t,u,d):
    k=T(45,"rains",0,-.1);B(c,"trgK");gomila(c,t,(742,),n=15,s=.30);bina(c,850,260);red(c,t,((220,1,2),(500,4,3),(1420,2,2),(1700,5,3)),.64,838);igra(c,960,HANS2,t,UM if t<k+.3 else ex("grin",look=(.1,-.9),mo=.3),v=3 if t<k+.4 else 0,s=.68,y=SY,seed=2,amp=.7);t>k and kisa(c,t,.55*cl((t-k)/.3));L("WE CAN GO HOME!",t,T(45,"finally"),GR,960,100,110);return KIS()
def nadstr(c,x,y,w_,h_):
    """a small roof on posts"""
    for d_ in(-1,1):wood(c,x+d_*(w_/2-16)-13,y-h_,26,h_,hx("7a4e2e"),1,3);c.rectangle(x+d_*(w_/2-16)-13,y-h_,26,h_);c.set_source_rgb(*LN);c.set_line_width(5);c.stroke()
    k=hx("a8563a");obj(c,lambda:(path(c,[(x-w_/2-50,y-h_+30),(x-w_/2+40,y-h_-90),(x+w_/2-40,y-h_-90),(x+w_/2+50,y-h_+30)]),c.close_path()),k,LN,7,lambda:[tap(c,[(x-w_/2-50+q*22,y-h_+30-q*30),(x+w_/2+50-q*22,y-h_+30-q*30)],6,shc(k,.5),.8,1,1) for q in(1,2,3)])
@sh(T(46),(1.0,1.04,960,560),"w")
def _(c,t,u,d):
    B(c,"trgK");bina(c,850,260);k=T(46,"roof",0,-.1);kisa(c,t,.3);q=sm(dr(t,T(46,"moves"),.5));bend(c,1440+500*(1-q),838,t,.66,1,210,-1,ex("grin",look=(.8,0),mo=.2));nadstr(c,1440,850,760,640);igra(c,430,HANS2,t,ex("flat",look=(.9,-.1)) if t>T(46,"you") else ex("worry",look=(.9,0)),v=3,s=.82,y=SY,seed=2,amp=.7)
    for j in range(60):r_=random.Random(j);x=r_.random()*1040-60;y=(r_.random()*1200+t*1500)%1200-100;tap(c,[(x,y),(x-14,y+50)],4,(.8,.9,1),.5,.3,1)
    [(c.new_path(),E(c,x,842,60*(.4+.6*((t*1.6+j*.3)%1)),9*(.4+.6*((t*1.6+j*.3)%1))),c.set_source_rgba(1,1,1,.6*(1-(t*1.6+j*.3)%1)),c.set_line_width(4),c.stroke()) for j,x in enumerate((180,640,820,300))];L("NO.",t,T(46,"don't"),RED,430,130,0.1);return KIS(700)
def supa(c,t,xh,xz,kq,F,FZ,W_=HANS2,sz=.80,hod_=1,prs=0,pun=1):
    """she walks beside him and feeds him; kq = spoon at his mouth"""
    igra(c,xh,W_,t,F,v=3,s=.84,y=SY,seed=2,amp=.55)
    def zd(c,x,y,a,b):zdela_(c,x,y-44,.9,t=t)
    zd.iza=1
    P(c,lambda u_:(xz+14*sin(pi*u_/BT*.5),SY+6),ZENA,t,FZ,s=sz,y=SY+6,fl=-1,walk=.5*hod_,sp=pi/BT/10.5,ra=ap((190,250),(238,128),kq),rh="drz",held=drz_(lambda c,x,y:kasika(c,x,y,.10+.2*kq,pun,fl=-1)),la=(-84,330),lh="drz",heldl=zd,seed=4)
@sh(T(47),(1.05,1.1,960,560),"w")
def _(c,t,u,d):
    ST(c,t,"trgJ");xz=hod(t,T(47)-.1,T(47,"soup")-T(47)+.6,1900,1230)
    igra(c,760,HANS2,t,ex("worry",look=(.9,0),mo=.3),v=3,s=.84,y=SY,seed=2,amp=.6)
    def zd(c,x,y,a,b):zdela_(c,x,y-44,.95,t=t)
    zd.iza=1;P(c,lambda u_:(hod(u_,T(47)-.1,T(47,"soup")-T(47)+.6,1900,1230),SY+6),ZENA,t,ex("sad",look=(.9,.0)),s=.80,y=SY+6,fl=-1,walk=.9*(xz>1231),ra=(40,330),rh="mah",la=(-50,330),lh="mah",held=None,heldl=None,seed=4);X,Y=lok(xz,SY+6,.80,-4,300,-1);zdela_(c,X,Y,.95,t=t);return JUT()
@sh(T(47,"she"),(1.08,1.14,950,480))
def _(c,t,u,d):ST(c,t,"trgJ");supa(c,t,740,1110,0,ex("worry",look=(.9,.2),mo=.3),ex("worry",look=(.9,0),mo=.05));return JUT()
@sh(T(48),(1.12,1.18,950,460),"w")
def _(c,t,u,d):
    ks=(T(48,"spoon"),T(48,"spoon",1));e=T(48,"most");ST(c,t,"trgJ");kq=max(sk(t,k-.05,.18,.05,.1)*(1-sm(dr(t,k+.25,.2))) for k in ks)
    for n_,wd in enumerate(("left","right","left","right")):L(wd.upper(),t,T(48,wd,n_//2),(1,1,1),(330,1620)[n_%2],330,110,T(48,wd,n_//2)+.42)
    for n_,k in enumerate(ks):L("SPOON!",t,k,YL,950,80,110,k+.55)
    supa(c,t,760,1130,cl(kq),ex("wow",look=(.9,.1),mo=.5) if kq>.4 else ex("worry",look=(.9,.2),mo=.25),ex("angry",look=(.9,-.1),lid=.1),pun=kq<.9)
    for k in ks:
        h=t-k-.12
        if 0<h<.6:
            for j in range(12):r_=random.Random(j+int(k*9));X=880+(r_.random()*460-60)*h*2;Y=330-240*r_.random()*h*2+900*h*h;c.new_path();E(c,X,Y,10,9);c.set_source_rgba(*hx("d89a4a"),1-h/.62);c.fill()
    return JUT()
@sh(T(48,"most"),(1.35,1.42,960,400))
def _(c,t,u,d):
    ST(c,t,"trgJ");c.save();c.translate(0,140);P(c,960,OTTO,t,ex("flat",look=(0,0)),s=1.12,y=960,seed=5)
    o=hx("d89a4a")
    for x,y,a,b in((905,170,60,30),(1010,215,46,24),(960,300,50,26),(880,420,64,36),(1040,470,70,34),(930,560,50,26)):obj(c,lambda:E(c,x,y+4*sin(t*2),a,b),o,hx("7a4a14"),5,lambda:soft(c,x-10,y-8,a*.5,b*.3,(1,.95,.7),.9));tap(c,[(x+10,y),(x+10,y+b+26+10*sin(t*2+x))],13,o,1,1,.7)
    for d_,c_ in((0,"e87a3a"),(1,"7ab04a")):x,y=((1068,214),(905,168))[d_];obj(c,lambda:E(c,x,y,17,13),hx(c_),LN,4)
    c.restore()
    return JUT(960,420,800)
@sh(T(49),(1.08,1.15,950,470),"w")
def _(c,t,u,d):
    a,b=T(49,"nicely"),T(49,"then");ST(c,t,"trgV");igra(c,720,HANS2,t,ex("sad",look=(.9,.1),mo=.2),v=3,s=.86,y=SY,seed=2,amp=.6)
    F=ex("worry",t,1,look=(.9,0)) if t<a-.2 else ex("smile",t,1,look=(.9,0)) if t<b else ex("sad",look=(.6,.6),mo=.15)
    P(c,1160,ZENA,t,F,s=.84,y=SY+6,fl=-1,seed=4,ra=(120,250) if t<b else (50,296),la=(-10,300) if t<b else (-30,296),lh="mah",rh="mah",head=.10*(t>b));t>b and suze(c,1134,204,t)
    L("PLEASE?",t,a,(1,1,1),1560,300,110,b);return VEC_()
def dah_(c,t,u,d):
    k=T(50,"but");ST(c,t,"trgV");igra(c,960,HANS2,t,ex("sad",look=(.9,0),mo=.3+.25*abs(sin(t*7))) if t<k else ex("worry",look=(.7,0),mo=.45+.2*sin(t*8),lid=.3),v=3,s=.96,y=980,seed=2,amp=.35);znoj(c,900,215,t);t>k and [dah(c,1040,335,t,j) for j in range(3)];return VEC_(960,420,700)
sh(T(50),(1.35,1.45,960,390))(dah_)
sh(T(50,"but"),(1.5,1.75,960,370))(dah_)
@sh(T(50,"that",1),(1.0,1.06,960,580),"w")
def _(c,t,u,d):
    z=(t-T(50,"that",1))/.55;n_=int(z)%2;ST(c,t,("trgD","trgN")[n_],15);igra(c,960,HANS2,t,UM,v=3,s=.70,y=SY,seed=2,amp=.7);nn=min(2,int(z)//2+1);L(f"DAY {nn}",t,T(50,"that",1)+(nn-1)*1.1,YL,420,170,150);n_ and [baklja(c,x,760,.85,t+x) for x in(90,1830)];return NOC(960,560,800,(.34,.32,.26)) if n_ else DAN()
@sh(T(92),(1.0,1.04,960,640),"w")
def _(c,t,u,d):
    a,b,e=T(92,"baker"),T(92,"old"),T(92,"somebody");k=hx("d8a468");c.save();c.translate(-1050,-760);c.scale(1.9,1.9);B(c,"trgD");c.restore();c.rectangle(-100,700,2200,600);c.set_source_rgb(*k);c.fill();[tap(c,[(960+(q-960)*.8,702),(960+(q-960)*1.7,1200)],8,shc(k,.55),.8,1,1) for q in range(-700,2700,190)];c.rectangle(-100,690,2200,16);c.set_source_rgb(*shc(k,.5));c.fill()
    f=lambda o,bt=BT:max(0,sin(pi*(t/bt+o)));z=f(0)**.5
    cip(c,250,880-150*z,.95,.3*z,PEK["boot"],PEK["leg"],vis=1200);z2=f(1)**.5;cip(c,480,920-150*z2,.95,.3*z2,PEK["boot"],PEK["leg"],vis=1200);z<.2 and puff(c,300,880,(t/BT%2)*BT*.5,90,6,(.9,.8,.6),1,.4)
    s_=60*sin(pi*t/BT*.5);cip(c,850+s_,890,.85,0,hx("3a2a28"),hx("5a5668"),vis=1200);cip(c,1060-s_,925,.85,0,hx("3a2a28"),hx("5a5668"),vis=1200)
    q=f(.5);cip(c,1440,890-90*q,.9,.3*q,hx("5a3a2a"),hx("6a8a4a"),vis=1200);q=f(1.5);cip(c,1690,925-90*q,.9,.3*q,leg=hx("6a8a4a"),bos=S1,vis=1200)
    L("STAMP",t,a+.3,YL,360,560,0.1);L("THE BAKER",t,a,YL,390,470,70);L("THE OLD MAN",t,b,YL,980,470,70);L("ONE SHOE",t,e,YL,1590,470,70);return DAN(960,700,1000)
# ================================================================ 7 four hundred
def krupno(c,t,j,bgk,x=960,**k):B(c,bgk);gomila(c,t,(820,),n=12,s=.44,seed=j);igra(c,x,NAR[j],t,ex("shout",look=(.2*sin(t*5),-.4),mo=.7+.2*sin(t*13),frown=.2,sho=.7),v=k.get("v",0),s=1.10,y=1190,seed=j)
@sh(T(51),(1.1,1.2,960,500),"w")
def _(c,t,u,d):krupno(c,t,7,"trgV",620,v=0);igra(c,1330,NAR[2],t,ex("shout",look=(-.2,-.4),mo=.7+.2*sin(t*11),frown=.2,sho=.7),v=2,s=1.06,y=1190,seed=5,fl=-1);L("HELP!",t,T(51,"help"),RED,960,95,140,1e9,-.05);return VEC_()
@sh(T(51,"and"),(1.1,1.18,960,500))
def _(c,t,u,d):krupno(c,t,4,"trgV",560,v=4);igra(c,1340,NAR[9],t,ex("sad",look=(.3,-.4),mo=.6),v=0,s=1.06,y=1190,seed=6);suze(c,1340,300,t,1.2);return VEC_()
@sh(T(52),(1.2,1.0,960,600),"w")
def _(c,t,u,d):
    B(c,"trgV");gomila(c,t,(672,700,728),n=26,s=.22,seed=7,dy=14);bina(c,860,260,-120,2040,140);gomila(c,t,(770,808,846),n=19,s=.33,seed=8,dy=16);igra(c,960,HANS2,t,UM,v=0,s=.60,y=852,seed=2);n_=int(400*cl((t-T(52)+.1)/.9));L(str(n_),t,T(52),RED,960,120,200);return VEC_()
@sh(T(53),(1.0,1.1,960,700),"w")
def _(c,t,u,d):
    k=T(53,"strong",0,-.05);e=T(53,"you",1);q=abs(sin(pi*t/BT));c.save();c.translate(-960,-800);c.scale(2,2);B(c,"trgV");c.restore();bina(c,760,500,-300,2200,240)
    [cip(c,x,700+dy-90*max(0,sin(pi*(t/BT+o))),.82,.3*max(0,sin(pi*(t/BT+o))),HANS["boot"],HANS["leg"]) for x,dy,o in((800,-20,0),(1060,20,1))]
    for x in(400,960,1520):obj(c,lambda:c.rectangle(x-16,772,32,26),hx("8a8e9a"),INK,5)
    L("SOLID OAK",t,T(53,"good"),YL,500,620,90);L("NOT EVEN A CREAK",t,k,YL,960,905,90);return VEC_()
@sh(T(53,"you",1),(1.35,1.5,960,430))
def _(c,t,u,d):ST(c,t,"trgV");igra(c,960,HANS2,t,ex("flat",look=(0,0),mo=.15),v=3,s=.92,y=960,seed=2,amp=.45);return VEC_()
@sh(T(54),(1.0,1.05,960,540),"w")
def _(c,t,u,d):
    B(c,"perg");a,b,e=T(54,"fifteen",0),T(54,"city's"),T(54,"never");c.save();c.translate(500,560);c.rotate(-.03);g=hx("7a3a2a");obj(c,lambda:c.rectangle(-330,-300,660,560),g,LN,8);obj(c,lambda:(path(c,[(-300,-280),(-200,-310,-60,-300,0,-270),(60,-300,200,-310,300,-280),(300,230),(200,200,60,210,0,236),(-60,210,-200,200,-300,230)]),c.close_path()),hx("f8ecca"),LN,6,lambda:(soft(c,0,-20,30,260,hx("b89a6a"),.8),[tap(c,[(-260,-220+q*40),(-150,-236+q*40),(-50,-214+q*40)],5,hx("6a4a34"),.8,1,1) for q in range(10)]));c.restore()
    for j in range(15):
        k=a+.05*j
        if t>k:q=bk(cl((t-k)/.2));krstic(c,546+(j%5)*52,360+(j//5)*130,.55*q,"5a5a66")
    L("15 A DAY",t,a,RED,500,160,120)
    if t>b-.2:q=bk(cl((t-b+.2)/.3));c.save();c.translate(1400,560);c.scale(q,q);svitak(c,0,0,2.3,.02,0);c.restore();L("DEATHS: 0",t,e,hx("a8dcea"),1400,520,90);L("CITY RECORDS",t,b,hx("a8dcea"),1400,160,100)
    L("?",t,T(54,"mention"),YL,960,560,240);return DAN(960,540,1300)
@sh(T(55),(1.0,1.18,960,500),"w")
def _(c,t,u,d):
    k=T(55,"heat");B(c,"trgV");g=1+.05*sin(pi*t/BT)**2
    c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.9,.25,.05,.16+.10*sin(pi*t/BT)**2);c.fill();gomila(c,t,(880,980),n=10,s=.52,seed=9);soft(c,960,120,420*g,320*g,(1,.85,.4),.85);c.new_path();E(c,960,120,130*g,130*g);c.set_source_rgb(1,.95,.7);c.fill();return LT((.84,.62,.56),[(960,200,900,(.4,.24,.08),.2)],.34)
@sh(T(55,"with"),(1.2,1.5,960,420))
def _(c,t,u,d):
    k=T(55,"know");B(c,"trgV");c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.5,.05,.05,.28);c.fill();z=sin(pi*t/BT)**2
    for x in(330,1590):bubanj(c,x,620,2.1+.35*z,t,z);[krug(c,x,520,(t/BT)%1,YL,10,150,320)]
    igra(c,960,HANS2,t,ex("worry",look=(.9*sin(t*9),0),mo=.3) if t<k else ex("sad",look=(0,0),mo=.1),v=3,s=.98,y=1030,seed=2,amp=.3);znoj(c,900,265,t);return LT((.80,.58,.56),[(960,420,800,(.36,.22,.12),0)],.4)
# ================================================================ 8 the plan
@sh(T(56),(1.0,1.06,960,520),"w")
def _(c,t,u,d):
    k=T(56,"stop",0,-.05);on=t<k;B(c,"trgJ");bina(c,850,260);tt=t if on else k-(k%BT)
    svira(c,960,845,0,tt if on else BT,.80,on,1,ex("calm",look=(.6,0)) if on else ex("worry",look=(.9*sin(t*2),0),mo=0));svira(c,560,838,2,tt,.74,on,1,None if on else ex("worry",look=(.5,0),mo=0));svira(c,1360,838,1,tt,.74,on,-1,None if on else ex("worry",look=(.5,0),mo=0));L("...",t,k+.15,(1,1,1),960,130,0.1);return JUT()
@sh(T(57),(1.0,1.08,960,540),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(57,"something");e=T(57,"cure");[P(c,x,w_,t,ex("flat",look=(.8*sin(t+j),-.3)) if t<e else ex("shock",look=(.0,.5),mo=0),s=.68,y=1060,seed=j,fl=f,ra=(110,330),la=(-110,330) if j!=1 else None,rh="mah",lh="mah") for j,(x,w_,f) in enumerate(((560,VEC[0],1),(1360,VEC[2],-1)))]
    P(c,960,VEC[1],t,ex("calm",look=(-.3,.6)) if t<e else ex("shock",look=(0,0),mo=.1),s=.68,y=1060,seed=1,la=(-90,330),ra=(90,330),lh="mah",rh="mah");sto_v(c,960,800)
    if t>k-.2:
        q=bk(cl((t-k+.2)/.25));c.save();c.translate(960,215);c.scale(q*.92,q*.92);obj(c,lambda:c.rectangle(-330,-170,660,330),hx("f8ecca"),LN,7);tap(c,[(-280,120),(-280,-130)],8,INK,1,1,1);tap(c,[(-280,120),(290,120)],8,INK,1,1,1);z=cl((t-e)/.9);P_=[(-270,100),(-120,84),(0,40),(110,-30),(240,-136)];n=1+z*4;Q=[p for j,p in enumerate(P_) if j<=n];j=int(n);Q+=([ap(P_[j],P_[j+1],n-j)] if j<4 else []);len(Q)>1 and tap(c,[Q[0]]+[q for q in Q[1:]],15,RED,1,1,1);c.restore()
        L("DANCERS",t,k,INK if 0 else hx("c0302a"),830,125,60)
    L("WORSE!",t,T(57,"worse"),RED,1580,230,150,1e9,.06);return SOB()
@sh(T(58),(1.05,1.1,960,540),"w")
def _(c,t,u,d):B(c,"vece");z=abs(sin(t*6));[P(c,x,VEC[j],t,ex("grin",t,1,look=(.9*(-1)**int(t*2+j),0)),s=.78,y=1060,seed=j,fl=f,ra=(200,120+80*z),rh="pok") for x,j,f in((620,0,1),(1300,2,-1))];L("NEW PLAN!",t,T(58,"change"),YL,960,130,140);return SOB()
@sh(T(58,"they",1),(1.0,1.05,960,560))
def _(c,t,u,d):
    B(c,"trgJ");k=T(58,"tear");x0=-120+1100*sm(dr(t,k,1.6));bina(c,850,260,int(x0),2040)
    for j in range(9):
        h=t-k-.16*j
        if 0<h<1.1:c.save();c.translate(x0-100+j*20-500*h,780-900*h+1300*h*h);c.rotate(h*(5+j));wood(c,-110,-16,220,32,hx("d8a468"));c.rectangle(-110,-16,220,32);c.set_source_rgb(*LN);c.set_line_width(5);c.stroke();c.restore()
    P(c,max(160,x0-190),OTTO,t,ex("angry",look=(.9,0)),s=.86,y=930,ra=(226,240+60*sin(t*12)),rh="drz",seed=5,lean=.08*sin(t*12));igra(c,1560,HANS2,t,ex("worry",look=(-.9,0),mo=.1),v=3,s=.74,y=838,seed=2,amp=.7);return JUT()
@sh(T(58,"they",2),(1.0,1.03,960,560))
def _(c,t,u,d):
    B(c,"ulJ")
    for m,j in enumerate((0,2,1)):
        x=lambda u_,m=m:(hod(u_,T(58,"they",2)-.3,d+1.5,640+m*330,1040+m*330),GY);P(c,x,SVIR[j],t,ex("sad",look=(.3,.9)),walk=.7,sp=.7,s=.78,seed=j,ra=None,head=.08)
        if j==0:bubanj(c,x(t)[0]+4,GY-240,.8,t)
    L("BYE.",t,T(58,"home"),(1,1,1),420,300,130);return JUT()
@sh(T(59),(1.0,1.08,960,560),"w")
def _(c,t,u,d):
    B(c,"trgJ");k=T(59,"ban");q=bk(cl((t-T(59)+.1)/.3));c.save();c.translate(960,500);c.scale(q,q);svitak(c,0,0,3.3,0,0,1);c.restore();L("NO MUSIC",t,T(59,"music"),hx("c0302a"),960,330,94);L("NO DANCING",t,T(59,"dancing"),hx("c0302a"),960,460,94);L("UNTIL SEPTEMBER",t,T(59,"until"),hx("3a6a8a"),960,590,62)
    [P(c,x,NAR[j],t,ex("shock",look=(.9,-.2),mo=.1),fl=f,s=.76,y=1000,seed=j) for x,j,f in((260,8,1),(1660,5,-1))];return JUT()
def violina(c,x,y,t,who,fl=1,s=.80):
    """fiddler: the fiddle under the chin, the bow goes back and forth"""
    z=sin(t*4);P(c,x,who,t,ex("smug",look=(.5,.1),lid=.5),s=s,y=y,fl=fl,la=(-46,236),ra=(190+26*z,250+22*z),lh="mah",rh="drz",seed=3,head=.06)
    X,Y=lok(x,y,s,16,196,fl);c.save();c.translate(X,Y);c.scale(fl*s,s);c.rotate(.30);w=hx("a85a2a");tap(c,[(-60,0),(-190,-6)],20,LN,1,1,1);tap(c,[(-60,0),(-188,-6)],11,hx("3a2420"),1,1,1);obj(c,lambda:(path(c,[(84,0),(84,-44,30,-50,14,-28),(0,-40,-62,-42,-66,0),(-62,42,0,40,14,28),(30,50,84,44,84,0)]),c.close_path()),w,LN,6,lambda:(soft(c,-30,24,60,20,shc(w,.6),.8),[tap(c,[(-64,q),(60,q)],2.5,(1,1,.9),.9) for q in(-6,0,6)]));c.restore()
    hx_,hy=lok(x,y,s,190+26*z,250+22*z,fl);tap(c,[(hx_+fl*20,hy+20),(X-fl*40,Y-60)],12,LN,1,1,1);tap(c,[(hx_+fl*20,hy+20),(X-fl*40,Y-60)],6,hx("e8d0a0"),1,1,1)
@sh(T(60),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"hala");k=T(60,"violins",0,-.1);e=T(60,"no",0,-.1);N_=zn(S3,"c8923e","f4ecdc",sal=hx("f8e8d0"),hcol=hx("ffffff"));Z=dict(VEC[1],col=hx("2a4a7a"));sw_=.05*sin(t*2.6)
    P(c,780,Z,t,ex("flat",look=(.9,0)),s=.74,y=980,lean=sw_,ra=(200,300),rh="mah",seed=1,walk=.25,sp=.5);P(c,1035,N_,t,ex("smile",look=(.9,0),mo=0),fl=-1,s=.74,y=980,lean=-sw_,ra=(150,300),rh="mah",seed=2,walk=.25,sp=.5)
    if t>k-.3:violina(c,1560,980,t,mu(S2,"5a4434","6a3a5a",hat="bareta",hcol=hx("3a2438")),-1)
    if t>e-.15:
        X=hod(t,e-.15,.25,-200,300)-hod(t,e+.55,.4,0,700);svira(c,X,985,0,t,.80,t<e+.25,1,ex("grin",mo=.4) if t<e+.3 else ex("worry",look=(.9,0),mo=0));L("NO!",t,e+.25,RED,330,210,150)
    L("WEDDINGS: OK",t,T(60,"wedding"),GR,960,95,110,k);L("ONLY VIOLINS",t,k,YL,960,95,110);return SOB()
def pero_(c,x,y):c.save();c.translate(x-4,y-10);c.rotate(.5);obj(c,lambda:(path(c,[(-3,40),(-16,-20,-18,-90,6,-130),(22,-90,16,-20,3,40)]),c.close_path()),hx("f4f0e6"),hx("4a4454"),4,lambda:tap(c,[(0,38),(0,-40),(4,-122)],3,hx("8a8490"),.9,1,1));c.restore()
@sh(T(61),(1.1,1.2,960,540),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(61,"wrote");PI=folk(S1,hx("7a6a5a"),hx("4a4a5a"),top="coat",hat="bareta",hcol=hx("2a2a34"),glass=1,iris=hx("5a6a7a"),boot=hx("2a2228"),leg=hx("3a3240"))
    c.save();c.rectangle(1460,40,260,250);c.clip();[mali(c,x,300,j,t,.24) for x,j in((1500,1),(1590,4),(1680,5))];c.restore()
    P(c,960,PI,t,ex("smug",look=(.1,.8),lid=.3),s=.92,y=1090,seed=1,ra=(70+16*sin(t*13),322+4*sin(t*26)),la=(-100,340),lh="mah",rh="drz",held=drz_(pero_));sto_v(c,960,800);c.save();c.translate(960,780);obj(c,lambda:(path(c,[(-110,8),(120,8),(90,-36),(-86,-36)]),c.close_path()),hx("f8ecca"),LN,5);c.restore();svecica(c,1330,720,1.0,t);L("PROUD OF IT",t,k,YL,960,130,0.1);return SOB()
@sh(T(62),(1.0,1.05,960,540))
def _(c,t,u,d):
    B(c,"vece");k=T(62,"just",0,-.1);[P(c,x,VEC[j],t,ex("grin",look=(.9 if j!=1 else 0,0)) if t<k else ex("calm",look=(.6,-.1)),s=.76,y=1020,seed=j,fl=f,ra=(206,90+10*sin(t*8)) if t<k else None,rh="mah") for x,j,f in((480,0,1),(960,1,1),(1440,2,-1))];L("BRILLIANT!",t,T(62,"brilliant"),GR,960,105,140,k);L("UM...",t,k+.3,(1,1,1),960,130,0.1);return SOB()
@sh(T(63),(1.0,1.25,960,600),"w")
def _(c,t,u,d):B(c,"trgD");prah(c,960,920,t,.9);igra(c,960,HANS2,t,ex("flat",look=(0,0),mo=.12),v=2,s=.66,y=920,seed=2);return DAN()
STR=mu(S2,"3a2a22","6a3a42",hat="bareta",hcol=hx("3a2430"),must=hx("3a2a22"),mw=1.4,fat=1.15)
def koplje(c,x,y):tap(c,[(x,y+330),(x,y),(x,y-300)],22,LN,1,1,1);tap(c,[(x,y+328),(x,y),(x,y-298)],12,hx("9a6a3e"),1,1,1);obj(c,lambda:(path(c,[(x-20,y-290),(x-26,y-350),(x,y-410),(x+26,y-350),(x+20,y-290)]),c.close_path()),hx("c4ccd8"),hx("2e2a34"),5)
@sh(T(64),(1.0,1.06,1000,560))
def _(c,t,u,d):
    B(c,"trgD");k=T(64,"illegal",0,-.05);P(c,1330,STR,t,ex("angry",look=(.9,0),lid=.3),fl=-1,s=.78,y=970,seed=4,ra=(206,300),rh="drz",held=drz_(koplje));igra(c,800,HANS2,t,ex("worry",look=(.9,0),mo=.15) if t<Z_(64)+.1 else ex("smile",look=(.9,0),mo=.0,brow=.9),v=2,s=.76,y=970,seed=2);L("ILLEGAL",t,k,RED,960,105,150);return DAN()
# ================================================================ 9 the wagon
@sh(T(65),(1.0,1.5,960,420),"w")
def _(c,t,u,d):B(c,"kap");soft(c,960,240,200+20*sin(t*3),200,(1,.9,.5),.5);L("DOCTOR #3",t,T(65,"vitus"),YL,960,880,0.1);return KAP(960,400,800,.3)
@sh(T(66),(1.0,1.04,960,560),"w")
def _(c,t,u,d):
    B(c,"trgJ");k=T(66,"throw",0,.05);h=t-k;L_=((NAR[2],-300,"n"),(NAR[9],-40,"g"))+(((HANS2,230,"g"),) if h>.62 else ());vozi(c,1000,t,L_,1.0,960,None,0)
    for x,f,w_ in((230,1,OTTO),(480,1,STR)):P(c,x,w_,t,ex("angry",look=(.9,0),lid=.3),s=.84,y=985,fl=f,seed=3,ra=ap((226,330),(206,90),sk(t,k-.1,.25,.1,.1)),la=ap((-140,430),(-200,110),sk(t,k-.1,.25,.1,.1)),lh="mah",rh="mah")
    if h<0:c.save();c.translate(390,640);c.rotate(-1.3);P(c,0,HANS2,t,ex("shock",mo=.5),s=.66,y=300,shad=0,la=(-180,120),ra=(190,140),lh="mah",rh="mah",walk=1);c.restore()
    elif h<=.62:q=h/.62;c.save();c.translate(390+840*q,640-330*sin(pi*q)*1.0-60*q);c.rotate(-1.3+6.0*q);P(c,0,HANS2,t,ex("shock",mo=.9),s=.66,y=300,shad=0,la=(-190,110),ra=(190,110),lh="mah",rh="mah",walk=1);c.restore()
    return JUT()
@sh(T(66,"the",2),(1.0,1.04,960,560))
def _(c,t,u,d):
    B(c,"putD");vozi(c,lambda u_:hod(u_,T(66,"the",2)-.3,d+1,330,760),t,((NAR[2],-300,"n"),(NAR[9],-60,"g"),(HANS2,190,"g")));L("3 DAYS",t,T(66,"three"),RED,960,150,180);return DAN()
@sh(T(67),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"putN");vozi(c,760,t,((NAR[2],-330,"n"),(NAR[9],-170,"g"),(NAR[4],10,"n"),(HANS2,150,"g"),(NAR[7],320,"n")),F=lambda m:ex("flat",look=(0,0),mo=.1));L("NOBODY SLEEPS",t,T(67,"nobody"),YL,960,150,120);return NOC(760,600,800,(.34,.32,.26))
@sh(T(93),(1.15,1.25,900,500),"w")
def _(c,t,u,d):
    B(c,"putN");a=T(93,"kicks",0,-.02);b=T(93,"kick",1,-.02);later=t>T(93,"ten")
    ha=sk(t,a,.14,.16,.1)*(1-sm(dr(t,a+.35,.3)));hb=sk(t,b,.14,.16,.1)*(1-sm(dr(t,b+.35,.3)))
    HF=ex("flat",look=(0,0)) if t<a else ex("shock",look=(.9,0),mo=.5) if t<a+.9 else ex("smug",look=(.9,0),lid=.3) if later else ex("flat",look=(.9,0));NF=ex("shock",look=(.9,0),mo=.05) if a<t<T(93,"ten") else ex("calm",look=(-.3,0)) if t<b else ex("shock",look=(.9,0),mo=.5)
    bo=4*sin(t*13);P(c,620,HANS2,t,HF,s=1.0,y=1180+bo,seed=3,nolegs=1,shad=0,lean=-.12*(ha>.5)*math.exp(-max(0,t-a)*3),la=(-120,420),ra=(120,420));P(c,1290,NAR[8],t,NF,s=1.0,y=1180+bo,fl=-1,seed=4,nolegs=1,shad=0,lean=-.12*(hb>.5)*math.exp(-max(0,t-b)*3),la=(-120,420),ra=(120,420))
    for hq,x0,x1,w_ in((ha,1120,748,NAR[8]),(hb,790,1162,HANS2)):
        if hq>.02:X=x0+(x1-x0)*min(1.06,hq);Y=800-385*min(1,hq)+bo;d_=1 if x1>x0 else -1;limb(c,[(x0,840),(x0+(X-x0)*.35,700-60*hq),(X-d_*22,Y+66)],70,w_["leg"],lin(w_["leg"]),shc(w_["leg"],.5),54);c.save();c.translate(X,Y+30);c.scale(d_,1);c.rotate(-1.15);c.scale(.62,.62);c.translate(-70,0);obj(c,lambda:(path(c,[(-56,-130),(-74,-50,-70,-20,-70,0),(190,0),(216,-4,214,-44,180,-62),(120,-84,76,-96,56,-130)]),c.close_path()),w_["boot"],lin(w_["boot"]),8,lambda:soft(c,-40,-30,60,60,shc(w_["boot"],.5),.9));c.restore();hq>.8 and oblik(c,X+30*d_,Y-10,60)
    wd=hx("9a6238");obj(c,lambda:c.rectangle(-150,790+bo,2300,400),wd,LN,9,lambda:[tap(c,[(-140,890+bo+q*100),(960,896+bo+q*100),(2060,890+bo+q*100)],8,shc(wd,.6),.85,1,1) for q in(0,1)])
    L("SORRY.",t,T(93,"sorry"),(1,1,1),1330,190,100,T(93,"ten"));L("SORRY.",t,T(93,"sorry",1),(1,1,1),600,190,100);L("10 MINUTES LATER",t,T(93,"ten"),YL,960,110,100,b+.2);return NOC(960,500,900,(.40,.36,.28))
@sh(T(68),(1.0,1.05,960,560),"w")
def _(c,t,u,d):B(c,"krcma");vozi(c,lambda u_:hod(u_,T(68)-.4,1.5,-420,180),t,((NAR[2],-250,"n"),(HANS2,170,"g")),.84,960,None,1 if t<T(68)+1.1 else 0);return VEC_()
def vrata_(c,t,zatv,who,F):
    """the inn door close up"""
    wl=hx("e8d0a0");c.rectangle(-100,-100,2200,1300);c.set_source_rgb(*wl);c.fill();[soft(c,a,b,170,120,shc(wl,.3),.5) for a,b in((200,300),(1700,800),(300,900),(1500,200))]
    for a,b,w_,h_ in((240,-100,56,1300),(1624,-100,56,1300),(-100,40,2200,46)):wood(c,a,b,w_,h_,hx("5a3824"),h_>w_,4)
    X,Y,A,H_=690,130,540,1000;c.save();c.rectangle(X,Y,A,H_);c.clip();grad(c,[(0,"6a4028"),(1,"c88a48")],(X,Y,A,H_));person(c,(960,1120),1.12,who,t,F,shad=0,nolegs=1,seed=5,ra=(120,330),rh="mah",la=(-100,350),lh="mah");c.restore();k=hx("7a4a2e")
    if zatv>0:
        w_=A*cl(zatv);obj(c,lambda:c.rectangle(X,Y,w_,H_),k,LN,8,lambda:[tap(c,[(X+w_*q,Y),(X+w_*q,Y+H_)],7,shc(k,.6),.9,1,1) for q in(.25,.5,.75)]);obj(c,lambda:E(c,X+w_*.88,640,20,20),hx("c8a050"),LN,6) if zatv>.9 else 0;zatv>.9 and [obj(c,lambda:c.rectangle(X,yy_,w_*.7,34),hx("4a4a56"),INK,5) for yy_ in(260,940)]
    c.rectangle(X,Y,A,H_);c.set_source_rgb(*hx("5a3824"));c.set_line_width(40);c.stroke()
@sh(T(68,"the",1),(1.0,1.06,960,520))
def _(c,t,u,d):
    k=T(68,"locks",0,-.05);a=T(68,"looks",1,-.05);z=sm(dr(t,k,.14));vrata_(c,t,z,KRC,ex("smile",look=(-.3,.2)) if t<T(68,"looks") else ex("calm",look=(0,0)) if t<a else ex("flat",look=(0,1)) if t<a+.55 else ex("flat",look=(0,0)))
    if t>k+.25:L("CLOSED",t,k+.3,RED,960,430,140,1e9,-.05)
    return VEC_(960,520)
@sh(T(69),(1.25,1.0,960,420),"w")
def _(c,t,u,d):B(c,"plan");vozi(c,lambda u_:hod(u_,T(69)-.3,d+1,360,620),t,((NAR[2],-250,"n"),(HANS2,170,"g")),.42,985);L("DAY 3",t,T(69),YL,400,160,140);return VEC_(1061,300,800)
@sh(T(69,"and"),(1.3,1.45,800,430))
def _(c,t,u,d):
    B(c,"plan");q=cl(u/.6);c.push_group();igra(c,1240,TROF,t,ex("sad",look=(.3,0),mo=.1),v=0,s=.62,y=700,seed=1,bt=.5,shad=0);g=c.pop_group();c.set_source(g);c.paint_with_alpha(.55*q);P(c,640,HANS2,t,ex("worry",look=(.9,-.3),mo=0),s=1.0,y=1110,seed=3,nolegs=1,shad=0,lean=.02*sin(t*9));return VEC_(700,420,700)
@sh(T(70),(1.0,1.12,1061,420),"w")
def _(c,t,u,d):
    B(c,"plan");k=T(70,"nobody");P_=[(760,800),(1000,740),(1180,690),(1000,620),(880,570),(1000,500),(1110,450),(1040,390),(1010,330)];z=cl((t-T(70))/(k-T(70)+.5))*7.99;j=int(z);x,y=ap(P_[j],P_[j+1],z-j);c.save();c.translate(x,y);sc=.16*(1-.045*z);c.restore()
    if t<k+.5:igra(c,x,TROF,t,ex("sad"),v=0,s=sc,y=y,seed=1,bt=.46,shad=0)
    L("?",t,k+.4,YL,1061,300,0.1);L("DID SHE COME BACK?",t,T(70,"told"),YL,960,930-60,0.1);return VEC_(1061,300,800)
# ================================================================ 10 the chapel
def dim(c,t,n=7):
    for j in range(n):q=(t*.10+j/n)%1;soft(c,200+j*260+60*sin(t*.5+j),900-900*q,260,90,(.8,.78,.9),.20*sin(pi*q))
def svece(c,t):
    for x,y in((740,505),(800,505),(1120,505),(1180,505),(560,770),(1360,770)):
        h=70 if y<600 else 130;obj(c,lambda:c.rectangle(x-11,y-h+20,22,h),hx("f8f0dc"),LN,4);flame(c,x,y-h+14,.8,t+x)
SVL=lambda x=960,y=560:LT((.56,.52,.68),[(960,450,760,(.48,.32,.14),.18),(560,660,420,(.40,.26,.10),.2),(1360,660,420,(.40,.26,.10),.2),(x,y,520,(.14,.12,.08),0)],.38)
@sh(T(71),(1.0,1.16,960,500),"w")
def _(c,t,u,d):B(c,"kap");svece(c,t);dim(c,t);igra(c,hod(t,T(71)-.2,2.4,160,430),HANS2,t,ex("worry",look=(.9,-.3),mo=.15),v=2,s=.66,y=940,seed=2);return SVL()
@sh(T(72),(1.15,1.22,960,520),"w")
def _(c,t,u,d):
    k=T(72,"cross",0,-.1);a=T(72,"and",0);e=T(72,"shoes",0,-.1);B(c,"kap");svece(c,t);dim(c,t);q=sm(dr(t,T(72,"puts"),.4))
    igra(c,690,HANS2,t,ex("worry",look=(.9,.3),mo=.1),v=3,s=.84,y=980,seed=2,amp=.45,ra=(200,320),rh="mah")
    P(c,1230,SVES,t,ex("calm",look=(.9,.2)),fl=-1,s=.86,y=985,seed=5,ra=ap((120,380),(262,330),q) if t<a else (190,330),rh="mah",la=(-40,400) if t<e-.3 else (-40,360),lh="mah")
    if t<a:X=ap((1130,660),(860,640),q);krstic(c,X[0],X[1]-50,.9)
    else:krstic(c,862,588,.7);z=sk(t,e-.2,.3,.0,.1);cipele(c,1060,700+300*(1-cl(z)),.95)
    return SVL(960,560)
@sh(T(73),(1.0,1.1,960,560),"w")
def _(c,t,u,d):
    k=T(73,"cross",1,-.15);q=sm(dr(t,k-.25,.35));B(c,"kap");c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.06,.03,.10,.45);c.fill();soft(c,960,600,620,420,(1,.8,.4),.45+.1*sin(t*3))
    if q<.5:c.save();c.translate(880,780);c.scale(1,1-2*q if q<.48 else .04);cipele(c,0,0,3.0);c.restore()
    else:
        c.save();c.translate(960,600);c.scale(1,min(1,2*q-1)+.02)
        for d_ in(-1,1):
            x=d_*190;k_=hx("6a3a24");obj(c,lambda:(path(c,[(x-70,230),(x-100,120,x-70,40,x-86,-60),(x-110,-180,x-50,-280,x+d_*10,-290),(x+80,-280,x+110,-160,x+86,-50),(x+66,40,x+96,130,x+70,230),(x+40,270,x-40,270,x-70,230)]),c.close_path()),k_,hx("2a140c"),9,lambda:(soft(c,x-50,120,50,140,shc(k_,.5),.9),))
            for w_,cc in((42,hx("6a4a10")),(26,hx("f6d468"))):tap(c,[(x,-190),(x,110)],w_,cc,1,1,1);tap(c,[(x-54,-90),(x+54,-90)],w_,cc,1,1,1)
        c.restore()
    return KAP(960,600,900,.15)
@sh(T(74),(1.0,1.08,960,640),"w")
def _(c,t,u,d):
    k=T(74,"splashes",0,-.1);a=T(74,"pushes",0,-.05);b=BT;c.save();c.translate(-960,-820);c.scale(2,2);B(c,"kap");c.restore()
    if t<a-.1:
        soft(c,960,790,560,60,(.05,.03,.08),.6);cipele(c,900,820,2.5)
        for j in range(26):
            r_=random.Random(j);h=t-k-.02*j
            if 0<h<.9:X=360+(500+620*r_.random())*h/.5;Y=360-220*h*r_.random()*3+1150*h*h;Y<800 and (c.new_path(),E(c,X,Y,9+5*r_.random(),12+6*r_.random()),c.set_source_rgba(.66,.88,1,.95),c.fill())
    else:
        q=sk(t,a+.1,.2,.1,.08);z=sm(dr(t,a+.1,.25));f=lambda o:max(0,sin(pi*(t/b+o)))
        for X,Y,o,w_ in((770,854,0,0),(1110,900,1,1)):soft(c,X+60,Y+6,230,24,(.05,.03,.08),.6);cip(c,X,Y-60*f(o)-(1-z)*0,1.25,.3*f(o),hx("d8302a") if z>.5 else S1,HANS2["leg"],krst=z>.5,bos=None if z>.5 else S1)
        z>.5 and [oblik(c,0,0,0)];t-a-.1<.4 and krug(c,980,820,(t-a-.15)/.4,YL,14,200,420)
    return KAP(960,640,900,0.)
@sh(T(75),(1.05,1.15,960,540),"w")
def _(c,t,u,d):
    B(c,"kap");a,b=T(75,"once",0,-.1),T(75,"twice",0,-.1);HC=dict(HANS2,boot=hx("d8302a"),trim=hx("f6d468"));t0=T(75);an=-.6+(t-t0)/(b-t0+.9)*4*pi;x=960+560*sin(an);z=cos(an);y=890+80*z;s_=.66+.06*z;front=z>-.15
    def par():P(c,x+150*cos(an),SVES,t,ex("calm",look=(.8,.1)),s=s_,y=y+2,fl=1 if cos(an)>0 else -1,walk=.6,sp=.7,seed=5,ra=(150,340),rh="mah");igra(c,x,HC,t,ex("worry",look=(.5,0),mo=.1),v=3,s=s_,y=y,seed=2,amp=.6)
    if front:svece(c,t);par()
    else:
        c.save();c.rectangle(-100,-100,800,1300);c.rectangle(1220,-100,900,1300);c.clip();par();c.restore();svece(c,t)
    dim(c,t);L("1",t,a,YL,700,150,0.1);L("ONCE",t,a,YL,960,150,0.1);return SVL()
KP=lambda c:(c.save(),c.translate(-960,-820),c.scale(2,2),B(c,"kap"),c.restore())
def dve(c,t,a,b):
    """the two red shoes; a, b = how much each foot still moves"""
    f=lambda o:max(0,sin(pi*(t/BT+o)));KP(c);HL=HANS2["leg"]
    for X,Y,q in((790,856,a*f(0)),(1130,900,b*f(1))):soft(c,X+60,Y+6,230,24,(.05,.03,.08),.6);cip(c,X,Y-60*q,1.25,.35*q,hx("d8302a"),HL,krst=1)
@sh(T(76),(1.05,1.12,960,700))
def _(c,t,u,d):k=T(76,"stops",0,-.05);dve(c,t,1 if t<k-.2 else max(0,1-(t-k+.2)/.35),1);return KAP(960,700,900,0)
@sh(T(77),(1.12,1.25,1000,720))
def _(c,t,u,d):k=T(77,"right",0,0);dve(c,t,0,1 if t<k-.1 else .35*max(0,1-(t-k)/.6) if t<k+.6 else 0);return KAP(1000,700,900,0)
@sh(T(78),(1.0,1.5,960,470),"w")
def _(c,t,u,d):
    B(c,"kap");k=T(78,"most");svece(c,t);[fillp(c,[(330+q*16,300),(390+q*16,300),(900+q*90,1100),(700+q*90,1100)],(1,.92,.6),.10) for q in(0,1)];[fillp(c,[(1590-q*16,300),(1530-q*16,300),(1020-q*90,1100),(1220-q*90,1100)],(1,.92,.6),.10) for q in(0,1)];P(c,960,dict(HANS2,boot=hx("d8302a")),t,ex("shock",look=(0,.9),mo=0) if t<T(78,"you") else ex("calm",look=(0,-.2),lid=.3) if t<k else ex("smile",lid=.8,look=(0,0)),s=.84,y=960,seed=3);t>k and suze(c,972,295,t,.8);dim(c,t);return LT((.66,.60,.72),[(960,450,900,(.46,.34,.18),.15)],.34)
# ================================================================ 11 why
@sh(T(79),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(79,"nobody");
    def metla(c,x,y):tap(c,[(x-20,y-150),(x+30,y+280)],20,LN,1,1,1);tap(c,[(x-20,y-150),(x+30,y+278)],11,hx("b8824e"),1,1,1);obj(c,lambda:(path(c,[(x+18,y+270),(x+46,y+266),(x+96,y+380),(x-10,y+390)]),c.close_path()),hx("d8b050"),LN,5)
    P(c,420,NAR[8],t,ex("calm",look=(.4,.5)),s=.76,ra=(180+30*sin(t*4),280),rh="drz",held=drz_(metla),seed=3);q=sk(t,k,.25,.1,.08)
    for x,j,f in((1000,5,1),(1290,6,-1),(1580,1,-1)):P(c,x,NAR[j],t,ex("calm",look=(.8,0)) if t<k else ex("flat",brow=.7,look=(.6,-.1)),s=.76,fl=f,seed=j,la=ap((-140,430),(-214,250),q),ra=ap((140,430),(214,250),q),lh="mah",rh="mah")
    L("SEPTEMBER",t,T(79,"september"),YL,960,130,140,k);L("WHY?",t,k+.1,YL,960,130,160);return DAN()
@sh(T(80),(1.0,1.1,960,540),"w")
def _(c,t,u,d):
    k=T(80,"mold");B(c,"sobJ");sto(c,960,800,900,300);z=sm(dr(t,k,.4));hleb(c,960,690,2.6,0,0)
    if z>0:c.save();c.translate(960,690);c.scale(2.6,2.6);[(soft(c,a,b,20*z,15*z,hx("4a8a6a"),.95),soft(c,a,b,9*z,7*z,hx("c8f0c0"),.9)) for a,b in((-50,-10),(10,-34),(46,0),(-10,8),(64,-30),(-30,-40))];c.restore()
    L("THE BREAD?",t,T(80,"bread"),YL,960,130,140,k);L("MOLD",t,k,GR,960,130,150);return SOB()
@sh(T(80,"and"),(1.1,1.2,960,520))
def _(c,t,u,d):
    B(c,"sobN");k=T(80,"see");c.rectangle(-100,-100,2200,1300);c.set_source_rgba(*mix(hx("d85ac8"),hx("4ac8d8"),.5+.5*sin(t*3)),.28);c.fill()
    for j in range(5):a=t*1.6+j*1.26;x,y=960+620*cos(a),430+210*sin(a);c.save();c.translate(x,y);c.rotate(.3*sin(t*3+j));c.scale(.42 if cos(a+1.57)>0 else -.42,.42);riba(c,hx(("ff8a5a","8ae0ff","ffd94a","c8ff7a","ff9ad0")[j]));c.restore()
    P(c,960,NAR[4],t,ex("wow",look=(.9*cos(t*1.6),.9*sin(t*1.6)),mo=.3),s=.96,y=1090,seed=3,head=.1*sin(t*3));return LT((.80,.72,.90),[(960,500,900,(.2,.16,.2),0)],.3)
def riba(c,k):
    ln=lin(k);obj(c,lambda:(path(c,[(-90,0),(-150,-60),(-140,0),(-150,60),(-90,0)]),c.close_path()),k,ln,7);obj(c,lambda:(path(c,[(-100,0),(-50,-80,70,-80,120,0),(70,80,-50,80,-100,0)]),c.close_path()),k,ln,7,lambda:(soft(c,0,50,90,30,shc(k,.5),.8),[tap(c,[(q,-30),(q+16,0),(q,30)],6,shc(k,.5),.8,1,1) for q in(-40,-6,28)]));c.new_path();E(c,76,-14,15,15);c.set_source_rgb(1,1,1);c.fill();c.new_path();E(c,80,-14,7,7);c.set_source_rgb(0,0,0);c.fill()
@sh(T(81),(1.05,1.1,960,560),"w")
def _(c,t,u,d):
    B(c,"sobJ");k=T(81,"cramps",0,-.1);e=T(81,"you");q=sm(dr(t,k,.15));z=sin(t*50)*3*q;P(c,960+z,NAR[4],t,ex("worry",look=(.4,.3),mo=0) if q<.5 else ex("yuck",look=(.3,-.3),lid=.25,mo=.2,frown=1),s=.76,y=990,seed=3,la=ap((-140,430),(-60,210),q),ra=ap((140,430),(120,190),q),lh="drz",rh="drz",lean=.16*q,head=-.14*q);L("OW.",t,k+.1,RED,1400,420,140);L("NOT THE BREAD",t,e,RED,960,110,130);return SOB()
PAR=folk(S2,hx("8a6a4a"),hx("5a2a3a"),top="coat",hat="bareta",hcol=hx("8a2a2e"),pero=hx("f2ecd8"),beard=None,must=None,long=.9,fat=1.2,iris=hx("5a7a6a"),boot=hx("2a2228"),leg=hx("3a3240"))
@sh(T(94),(1.1,1.16,960,540),"w")
def _(c,t,u,d):
    B(c,"ulD");k=T(94,"own");x=lambda u_:(hod(u_,T(94)-.2,1.8,-200,820),GY+20);P(c,x,PAR,t,ex("smug",look=(.8,0)) if t<k else ex("smug",t,1,look=(0,0)),s=.88,y=GY+20,walk=ide(t,T(94)-.2,1.8)*.8,seed=2,ra=None if t<k else (206,90),rh="pok");L("1526",t,T(94,"eight"),YL,1400,200,150);L("PARACELSUS",t,T(94,"paracelsus"),YL,1360,350,110);return DAN()
@sh(T(95),(1.0,1.08,960,560))
def _(c,t,u,d):
    B(c,"ulD");k=T(95,"annoy",0,-.1);igra(c,700,TROF,t,ex("grin",look=(.9,0)) if t<k else ex("smug",look=(.9,0)),v=0,s=.74,y=960,seed=1);P(c,1260,MUZT,t,ex("worry",look=(.9,0),mo=.05) if t<k else ex("angry",look=(.9,0),lid=.2,mo=.2),fl=-1,s=.74,y=960,seed=4,ra=(130,20) if t>k else None,la=(-112,20) if t>k else None,lh="mah",rh="mah") if 0 else P(c,1260,MUZT,t,ex("worry",look=(.9,0),mo=.05) if t<k else ex("angry",look=(.9,0),lid=.2,mo=.25),fl=-1,s=.74,y=960,seed=4,ra=(206,250) if t>k else None,la=(-206,250) if t>k else None,lh="mah",rh="mah",lean=.02*sin(t*30)*(t>k))
    L("TO ANNOY HIM",t,k,YL,960,105,130);return DAN()
PROF=folk(S3,hx("7a6a5a"),hx("5a6a7a"),top="suit",hat="short",glass=1,trous=1,leg=hx("4a5260"),boot=hx("2a2228"),tie=hx("a83a3a"),iris=hx("5a7a8a"))
@sh(T(82),(1.0,1.12,960,540),"w")
def _(c,t,u,d):
    k=T(82,"fear",0,-.05);B(c,"perg");P(c,480,PROF,t,ex("calm",t,1,look=(.5,0)) if t<k else ex("flat",look=(0,0)),s=.92,y=1030,ra=(226,230),rh="pok",seed=3);obj(c,lambda:c.rectangle(840,160,920,640),hx("2e4a42"),hx("7a4e2e"),22);[(L(nm,t,T(82)+.5*m,(1,1,1),1300,290+m*170,110,k),T(82)+.5*m+.9<t<k and lik.TX.append((lambda c,tt,m=m:tap(c,[(1040,300+m*170),(1300,270+m*170),(1560,262+m*170)],17,RED,1,1,1),0,0,0,t,0,0,0))) for m,nm in enumerate(("DEMONS","THE STARS","THE BREAD"))];L("FEAR",t,k,RED,1300,540,330);return DAN(960,540,1300)
@sh(T(83),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    B(c,"trgK");a=T(83,"saint",0,-.1);q=cl((t-a)/.5)
    if q>0:c.push_group();sveti(c,960,1000,1.05,t,1);g=c.pop_group();c.set_source(g);c.paint_with_alpha(.75*q)
    [P(c,x,dict(NAR[j],skin=mix(NAR[j]["skin"],hx("c8c0b0"),.3)),t,ex("sad",look=(.3,.2)) if t<a else ex("shock",look=(.3,-.9),mo=.1),s=.76,y=1000,fl=f,seed=j) for x,j,f in((230,10,1),(520,7,1),(1400,4,-1),(1690,9,-1))];L("HUNGRY",t,T(83,"hungry"),YL,960,130,120,T(83,"exhausted"));L("EXHAUSTED",t,T(83,"exhausted"),YL,960,130,120,T(83,"believed"));return KIS()
@sh(T(83,"they"),(1.0,1.05,960,540))
def _(c,t,u,d):
    B(c,"trgK");k=T(83,"bodies",0,-.1);sveti(c,960,1010,1.10,t,1);c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.2,.24,.34,.35);c.fill()
    for x,j,f in((230,10,1),(520,7,1),(1400,4,-1),(1690,9,-1)):
        if t<k:P(c,x,NAR[j],t,ex("shock",look=(0,.9),mo=.05),s=.76,y=1000,fl=f,seed=j,ra=(160,300+10*sin(t*20)),rh="mah")
        else:igra(c,x,NAR[j],t,ex("shock",look=(0,.3),mo=.5),v=0,s=.76,y=1000,seed=j,fl=f)
    return KIS()
@sh(T(84),(1.0,1.03,960,560),"w")
def _(c,t,u,d):
    B(c,"perg");a,b,e=T(84,"stage",0,-.1),T(84,"band",0,-.1),T(84,"showed",0,-.1)
    def ok(x,k,nm,f):
        if t>k:q=bk(cl((t-k)/.3));c.save();c.translate(x,520);c.scale(q,q);c.save();c.rectangle(-250,-250,500,500);c.clip();c.save();c.translate(-1100,-640);B(c,"trgD");c.restore();f();c.restore();c.rectangle(-250,-250,500,500);c.set_source_rgb(*INK);c.set_line_width(14);c.stroke();c.restore();L(nm,t,k+.05,RED,x,870,90)
    ok(360,a,"1. STAGE",lambda:(c.translate(-420,-230),c.scale(.44,.44),bina(c,850,420),igra(c,960,HANS,t,ex("grin"),v=0,s=.9,y=842,seed=2)))
    ok(960,b,"2. BAND",lambda:svira(c,0,236,0,t,.50));ok(1560,e,"3. AUDIENCE",lambda:[P(c,-170+j*115,NAR[m],t,ex("wow",look=(.3,-.2),mo=.2),s=.46,y=250+(j%2)*26,seed=m) for j,m in enumerate((1,4,5,8))])
    L("HOW TO SPREAD FEAR",t,T(84),YL,960,130,120);return DAN(960,540,1400)
# ================================================================ 12 home
HANS3=dict(HANS,hair=hx("a89a8a"),beard=hx("b8aa9a"),bcol=hx("8a7a6a"))
@sh(T(85),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"ulJ");k=T(85,"your",0);z=T(85,"heal");P(c,lambda u_:(hod(u_,T(85)-.2,2.4,240,1020),GY),HANS2,t,ex("smile",look=(.8,0),lid=.2),s=.80,walk=ide(t,T(85)-.2,2.4)*.7,sp=.6,seed=3);P(c,1400,ZENA,t,ex("grin",look=(.9,0)) if t>T(85)+.8 else ex("shock",look=(.9,0),mo=.1),fl=-1,s=.78,seed=2,ra=(206,120) if t>T(85)+.9 else None,la=(-206,120) if t>T(85)+.9 else None,lh="mah",rh="mah");return JUT()
@sh(T(85,"you",2),(1.1,1.16,960,580))
def _(c,t,u,d):
    B(c,"sobJ");k=T(85,"nice");b=.62;h=abs(sin(pi*t/b)) if t<k else 1;sto(c,1050,760,620,270);P(c,600,HANS2,t,ex("smile",look=(.8,.6)) if t<k else ex("calm",look=(.9*sin(t*2),.1)),s=.90,y=1030,seed=3,ra=ap((206,150),(250,290),1-h) if t<k else (230,330),rh="drz" if t<k else "mah",held=drz_(lambda c,x,y:cekic(c,x,y-10,.2+1.0*(1-h),1.0)) if t<k else None);L("SHHH.",t,T(85,"quiet"),(1,1,1),1300,240,110);return SOB()
def prozorom(c,t,F,**k):B(c,"sobV");P(c,960,HANS3,t,F,s=.92,y=1030,sit=1,seed=3,shad=0,la=(-84,474),ra=(84,474),**k)
def stolica(c,x,y,s=1):
    w=hx("8a5a34");c.save();c.translate(x,y);c.scale(s,s);[obj(c,lambda:c.rectangle(q-15,-300,30,300),shc(w,.2),LN,6) for q in(-120,120)];obj(c,lambda:c.rectangle(-150,-330,300,44),w,LN,6);c.restore()
@sh(T(86),(1.0,1.12,960,540),"w")
def _(c,t,u,d):
    B(c,"sobV");k=T(86,"drum",0,.1);stolica(c,960,1030);P(c,960,HANS3,t,ex("calm",look=(.5,-.3),lid=.35,smile=.3) if t<T(86,"someone") else ex("worry",look=(.9,-.1),mo=0),s=.90,y=1030,sit=1,seed=3,shad=0);L("YEARS LATER",t,T(86,"years"),YL,960,110,0.1)
    for j in range(8):
        q=k+j*.8;v=(t-q)/.5
        if 0<v<1:krug(c,1180,330,v,YL,8,20,70)
    return VEC_(960,520,900)
@sh(T(87),(1.35,1.6,960,420))
def _(c,t,u,d):
    k=T(87,"look",0,-.05);B(c,"sobV");stolica(c,960,1030);P(c,960,HANS3,t,ex("worry",look=(.9,-.1),mo=0) if t<k else ex("shock",look=(0,1),mo=0),s=.90,y=1030,sit=1,seed=3,shad=0,head=.09*sm(dr(t,k,.4)));return VEC_(960,420,700)
TAP_=END-.62
@sh(Z_(87)+.25,(1.0,1.18,1080,730))
def _(c,t,u,d):q=sm(dr(t,TAP_,.10))*(1-sm(dr(t,TAP_+.20,.07)));stope(c,t,0,.95*q,bg="sobV",who=HANS3,pod="wood");return foc(1060,760,760,(.60,.54,.66),(.42,.27,.14),.42)
# ================================================================ extra lines of chapter 3 and 5
@sh(T(88),(1.0,1.05,960,580),"w")
def _(c,t,u,d):
    B(c,"putD");k=T(88,"fell",0,-.15);h=max(0,t-k);grad(c,[(0,"6ab0cc"),(1,"2e6a8a")],(-100,800,2200,400));q_=random.Random(5);[tap(c,[(x:=q_.random()*1950,y:=830+q_.random()*190),(x+50,y-4),(x+120,y)],6,(1,1,1),.4) for _ in range(30)];w=hx("b0a090")
    for m in range(6):
        x=270+m*276;dy=900*max(0,h-.05*abs(m-2.5))**2*1.3;rt=.5*max(0,h-.05*abs(m-2.5))*(1 if m%2 else -1)*(h>0);c.save();c.translate(x,680+dy);c.rotate(rt);obj(c,lambda:(path(c,[(-140,-30),(140,-30),(140,190),(100,190),(96,90,50,50,0,48),(-50,50,-96,90,-100,190),(-140,190)]),c.close_path()),w,LN,7,lambda:(soft(c,0,40,130,40,shc(w,.5),.7),[tap(c,[(-136,q),(136,q)],4,shc(w,.5),.6,1,1) for q in(0,34)]));c.restore()
        for z in range(4):
            if 680+dy<1000:mali(c,x-104+z*70,656+dy-20*(h>0)*min(1,h*5),(m*4+z)%12,t,.24)
    h>.25 and [puff(c,x,860,h-.25-.06*j,260,10,(.85,.95,1),j,.7) for j,x in enumerate((400,800,1200,1600))]
    for j in range(40):
        r_=random.Random(j);g=h-.3-.2*r_.random();0<g<.8 and (c.new_path(),E(c,200+1500*r_.random()+120*(r_.random()-.5)*g,850-700*g*r_.random()+1100*g*g,10,13),c.set_source_rgba(.75,.92,1,.9),c.fill())
    if h>.75:
        c.save();c.rectangle(-100,0,2200,905);c.clip();q=sm((h-.75)/.35);[mali(c,180+m*205+30*sin(m*3),905+150+(1-q)*170-14*abs(sin(t*4+m)),m%12,t,.34) for m in range(9)];c.restore();[tap(c,[(110+m*205+30*sin(m*3),908),(180+m*205+30*sin(m*3),900),(250+m*205+30*sin(m*3),908)],7,(.9,.97,1),.9,1,1) for m in range(9)]
    L("200 DANCERS",t,T(88,"two"),YL,960,130,130,T(88,"until"));L("CRACK",t,T(88,"until",0,.3),RED,960,130,150,k+.05,.04);L("SPLASH!",t,k+.35,hx("a8e4ff"),960,130,180);return DAN()
MON=folk(S2,hx("6a4a34"),hx("7a5a40"),top="dress",hat="short",sal=hx("6a4a34"),beard=hx("6a4a34"),iris=hx("5a4030"),boot=hx("4a3424"),trim=hx("7a5a40"),fat=1.15)
@sh(T(89),(1.1,1.2,960,540),"w")
def _(c,t,u,d):
    B(c,"kap");k=T(89,"died",0,-.1);q=sm(dr(t,k,.35));[flame(c,x,500,.8,t+x) for x in(740,1180)]
    if q<=0:igra(c,960,MON,t,ex("shock",look=(0,-.3),mo=.5),v=0,s=.84,y=950,seed=3)
    else:pad(c,860,950,q,lambda c:P(c,0,MON,t,ex("sleep"),s=.84,y=0,seed=3,la=(-60,300),ra=(60,300),lh="mah",rh="mah",shad=0,blink=False))
    L("SWITZERLAND",t,T(89,"switzerland"),YL,960,110,0.1);return KAP(960,520,900,.15)
@sh(T(90),(1.15,1.2,960,540),"w")
def _(c,t,u,d):
    a,b=T(90,"he"),T(90,"he",1);B(c,"trgD");bina(c,720,210);red(c,t,((200,4,2),(520,5,1),(1400,2,0),(1720,9,4)),.58,706);P(c,750,HANS,t,ex("calm",look=(.9,0)) if t<b else ex("worry",look=(.9,0),mo=0),s=.94,y=1110,seed=3);P(c,1180,MUZT,t,ex("sad",t,talk(90,t),look=(.5,.2)) if t<b else ex("sad",look=(0,.7)),fl=-1,s=.94,y=1110,seed=4,head=.05*(t>b));L("HER HUSBAND",t,T(90,"husband"),YL,1210,110,80,b);return DAN()

# ================================================================ lines that came later
@sh(T(96),(1.05,1.12,960,540),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(96,"they",0,-.1);e=T(96,"dance");q=sk(t,T(96,"raises",0,-.15),.3,.1,.1)-sm(dr(t,k+.5,.4));[P(c,x,DOK[j],t,ex("smug",look=(.6,0)) if t<k else ex("shout",t,1,look=(.9,0),frown=.2),s=.78,y=960,fl=-1,seed=j,ra=None if t<k or j else (232,190),rh="pok") for x,j in((1180,0),(1480,1))]
    if t<e+.25:P(c,640,NAR[6],t,ex("worry",look=(.9,-.1),mo=.08) if t<k else ex("shock",look=(.9,0),mo=0),s=.80,y=980,ra=ap((140,430),(206,50),cl(q)),rh="pok",seed=6)
    else:igra(c,640,NAR[6],t,ex("flat",look=(0,0)),v=1,s=.80,y=980,seed=3)
    return DAN()
def kobas(c,x,y):
    k=hx("a8482e")
    for w_,cc in((25,LN),(20,k)):[(c.new_path(),E(c,a,b,w_,w_),c.set_source_rgb(*cc),c.fill()) for a,b in((x-4,y+40),(x+8,y-130))]
    tap(c,[(x-4,y+40),(x-8,y-40),(x+8,y-130)],50,LN,1,1,1);tap(c,[(x-4,y+40),(x-8,y-40),(x+8,y-130)],40,k,1,1,1);tap(c,[(x-14,y+30),(x-18,y-40),(x-4,y-120)],8,lic(k,.5),.8,.4,.4);[(c.new_path(),E(c,a,b,20,20),c.set_source_rgb(*k),c.fill()) for a,b in((x-4,y+40),(x+8,y-130))]
@sh(T(97),(1.2,1.35,1060,430))
def _(c,t,u,d):
    k=T(97,"smell");b=abs(sin(t*3.2));ST(c,t);igra(c,800,HANS2,t,UM if t<k else ex("sad",look=(.9,0),mo=.2),v=3,s=.72,y=SY-36,seed=2,amp=.5);x=1070;P(c,x,dict(OTTO,lice=(-1,)),t,ex("calm",look=(.3,.2),lid=.4,mo=.10+.30*abs(sin(t*9))),s=.85,y=SY+8,fl=-1,ra=(258,402),rh="drz",la=(-150,190-40*b),lh="drz",heldl=drz_(kobas),seed=5)
    for j in range(3):q=(t*.5+j/3)%1;X=1200-330*q;tap(c,[(X+30,300-60*q),(X,290-60*q+12*sin(t*4+j)),(X-34,300-60*q)],9,(1,.95,.8),.6*sin(pi*q),.2,.2)
    return DAN(1000)
@sh(T(98),(1.5,1.0,960,560))
def _(c,t,u,d):B(c,"ulV");prah(c,960,930,t,.7);igra(c,960,HANS2,t,ex("sad",look=(.3,.2),mo=.1),v=3,s=.52,y=930,seed=2,amp=.8);return VEC_(960,700,500)
@sh(T(99),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    B(c,"kap");k=T(99,"even",0,-.1);svece(c,t);dim(c,t)
    for m in range(9):
        x=1820-m*205;w_=HANS2 if m==6 else NAR[(m*5+1)%12]
        if m==6:igra(c,x,w_,t,ex("worry",look=(.9,-.3),mo=.1),v=3,s=.60,y=950,seed=m,amp=.7)
        else:igra(c,x,w_,t,None if t>k else ex("flat",look=(.9,-.1)),v=3 if t<k else (0,4,2)[m%3],s=.60,y=950-(m%2)*16,seed=m,amp=.5 if t<k else 1.)
    return SVL()
@sh(T(100),(1.3,1.45,960,520))
def _(c,t,u,d):
    k=T(100,"underlined",0,-.05);B(c,"perg");svitak(c,960,560,4.2,-.02,0,0);[L(nm,t,0,hx("5a4434"),960,330+j*130,86) for j,nm in enumerate(("ONLY","VIOLINS"))] if 0 else None
    lik.TX.append(("ONLY VIOLINS",960,420,96,t,-1,hx("f6ecd2"),-.02));q=cl((t-k)/.35);q>.02 and lik.TX.append((lambda c,tt:[tap(c,[(600,520+z*34),(600+360*q,508+z*34),(600+720*q,514+z*34)],22,RED,1,1,1) for z in range(2 if t>k+.5 else 1)],0,0,0,t,0,0,0))
    c.save();c.translate(600+720*q,600);c.scale(1.6,1.6);pero_(c,0,-30);c.restore();return DAN(960,540,1200)

@sh(T(101),(1.2,1.45,960,500))
def _(c,t,u,d):
    B(c,"ulJ");b=.62;h=abs(sin(pi*t/b));sto(c,1120,760,700,300);P(c,640,HANS,t,ex("calm",look=(.8,.6)),s=.90,y=1030,seed=3,ra=ap((206,150),(250,290),1-h),rh="drz",held=drz_(lambda c,x,y:cekic(c,x,y-10,.2+1.0*(1-h),1.0)));[tap(c,[(930+40*cos(a),738+14*sin(a)),(930+90*cos(a),738+46*sin(a))],8,YL,1) for a in(-2.6,-2.0,-1.1,-.5)] if h<.22 else None;return JUT()
@sh(T(102),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"trgK");gomila(c,t,(742,),n=15,s=.30);bina(c,850,260);k=T(102,"slips",0,-.05);a=T(102,"pick",0,-.05);e=T(102,"turn",0,-.05);o=T(102,"off",0,-.05);f=-1 if t>e+.15 else 1;q=sk(t,k,.25,.05,.06)*(t<a)+(1-sm(dr(t,a,.35)))*(t>=a);X=900+(700*cl((t-o)/1.1)**1.5 if t>o else 0)
    m_=sm(dr(t,a-.5,.4))*(1-sm(dr(t,o,.4)))
    if q>.02:pad(c,X,SY-44*cl(q),cl(q),lambda c:P(c,0,NAR[8],t,ex("shock",mo=.5),s=.68,y=0,la=(-180,150),ra=(180,150),lh="mah",rh="mah",shad=0,seed=4),-1)
    else:igra(c,X,NAR[8],t,ex("flat",look=(.3,0)) if t>a else None,v=0 if t>o or t<k else 3,s=.68,y=SY-50*m_*(t>a),seed=4,fl=f,amp=1 if t>o or t<k else .4)
    for j,(x0,x1,fl,col) in enumerate(((-200,560,1,"5a7a4a"),(2100,1250,-1,"4a5a8a"))):P(c,x0+(x1-x0)*m_,dict(OTTO,col=hx(col)),t,ex("calm",look=(.9,.2),lid=.3),s=.80,y=SY+6,fl=fl,walk=(0<m_<1)*.8,ra=(262,350) if t>a-.1 else None,rh="drz",seed=j+3)
    kisa(c,t,.5);return KIS()
@sh(T(103),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    k=T(103,"change",0,-.1);e=T(103,"nobody",0,-.1);ST(c,t,"trgD");q=sm(dr(t,k,.9));A_=UM
    for m,j in enumerate((2,1,0)):
        x=1150+m*210
        if q<1:P(c,x+900*q,SVIR[j],t,ex("yuck",look=(.5,.5),lid=.6),s=.62,y=835,walk=.8,seed=j)
        c.save();c.translate(-1500*(1-q),0);svira(c,x,838,j,t,.62,q>=1,1,ex("grin",look=(.3,0),mo=.3 if j==0 else 0));c.restore()
    for m,(x,w_) in enumerate(((180,NAR[5]),(480,PEK),(790,HANS2))):igra(c,x,w_,t,ex("flat",look=(.9,0),mo=.1) if t<e else ex("flat",look=(0,0),mo=.1),v=3,s=.70,y=SY,seed=m+2,amp=.7)
    L("FRESH",t,T(103,"fresh"),GR,1360,130,110,e);L("NOT FRESH",t,e+.1,RED,480,915,90);return DAN()
@sh(T(104),(1.15,1.25,960,480))
def _(c,t,u,d):B(c,"vece");[P(c,x,VEC[j],t,ex("calm",look=((-.9,-.7),(.1,-.9),(-.9,-.7))[j],brow=.5),s=.80,y=1060,seed=j,fl=f,head=.03*sin(t*3+j)) for x,j,f in((560,0,1),(960,1,1),(1360,2,-1))];return SOB()
@sh(T(105),(1.1,1.2,960,540))
def _(c,t,u,d):
    k=T(105,"you",1,-.1);B(c,"krcma");vozi(c,760,t,((NAR[2],-300,"n"),(NAR[9],-60,"g"),(HANS2,200,"g")),1.05,965,None,0,F=lambda m:ex("flat",look=(.9,0),mo=.05) if t<k else ex("smile",look=(0,0),brow=.8,mo=0));return VEC_()
@sh(T(106),(1.0,1.10,960,560),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(106,"couldn't",0,-.1);[P(c,x,w_,t,ex("smug",look=(0,0)) if t<k else ex("worry",look=(.0,.0),mo=0) if t>Z_(106)-.3 else ex("smile",look=(.6,-.3)),s=.78,y=1030,fl=f,seed=j) for j,(x,w_,f) in enumerate(((330,VEC[0],1),(640,DOK[0],1),(960,VEC[1],1),(1280,DOK[1],-1),(1590,VEC[2],-1)))];L("TOP MARKS",t,k+.2,GR,960,120,120);return SOB()
@sh(T(107),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    B(c,"ulD");k=T(107,"whistles",0,-.1);e=T(107,"hums",0,-.1)
    P(c,420,HANS2,t,ex("calm",look=(.8,0)),s=.78,seed=3);P(c,820,NAR[9],t,ex("flat",look=(.5*sin(t*2),0)),s=.74,seed=2,fl=-1)
    P(c,1240,NAR[4],t,ex("wow",look=(.3,-.3),mo=.05) if k-.5<t<k+.3 else ex("worry",look=(-.9,0),mo=0) if t>k else ex("calm",look=(.4,0)),s=.74,seed=4);P(c,1600,MUZT,t,ex("angry",look=(.9,0),lid=.3) if t>k else ex("calm"),s=.78,fl=-1,seed=5,ra=(150,440) if t<k+.1 else (206,150),rh="pok")
    if k-.55<t<k+.15:nota(c,1330+60*(t-k+.5),300-40*(t-k+.5),1.0,YL)
    L("SHHH!",t,k+.15,RED,1480,130,120);return DAN()
