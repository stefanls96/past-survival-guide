from svet import *
from lss import lss
TXT=json.load(open("txt.json"));VO=json.load(open("vo.json"))
for q,m in enumerate(VO):
    if m["who"] in "KVGA":a=TXT[q].split();a[0]='"'+a[0];a[-1]+='"';TXT[q]=" ".join(a)
lik.setup(TXT);M=lik.G.M;lik.G.END=END=M[-1]["e"]+1.6;CH=lik.G.CH
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    e_=[m["e"] for m in M if m["s"]-.1<=CH[q][0]<m["e"]+.01];CH[q][1]=min(CH[q][1],(e_[0] if e_ else 1e9)+.22)
CH[-1][1]=M[-1]["e"]+.8
S=[];_c=re_=None
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
A=lambda c,x,t,F,who=AH,**k:P(c,x,who,t,F,**k)
talk=lambda i,t:M[i]["s"]<=t<=M[i]["e"]
L=lambda s,t,t0,col=YL,x=960,y=120,z=120,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
hod=lambda t,t0,d,x0,x1:x0+(x1-x0)*cl((t-t0)/d)
ide=lambda t,t0,d:1. if t0<t<t0+d else 0.
VX=(470,700,930,1160,1390,1620)
def sator(c,t,n=6,F=None,x0=0):
    [P(c,VX[j]+x0-105+(j>4)*20,dict(VK[(j*2+3)%6],col=hx(("5a6a5a","7a5a4a","4a5a6a","6a5a4a","5a5a6a","6a6a4a")[j])),t+j*.9+3,(F or(lambda j:ex("grin",look=(.8,.3))))(j+1),s=.66,y=842,seed=j+7) for j in range(6)]
    [P(c,VX[j]+x0,VK[j],t+j*.7,(F or(lambda j:ex("grin",look=(.8,.3))))(j),seed=j) for j in range(n)]
def zlo(c,t):logor(c,960,985,.0,t)
# ================================================================ 1 the bowl
def umiva(c,x,t,j,u,faza):
    """one Viking and what he does with the water: 0 face, 1 hair, 2 nose, 3 spit"""
    N=dict(VK[j],lice=(-1,1))
    if faza==0:q=.5+.5*sin(u*15);person(c,(x,GY),.92,N,t,ex("smile",lid=1),la=(-44,58-62*q),ra=(92,-4+62*q),lh="mah",rh="mah",lean=.05,seed=j,head=.06*sin(u*7.5))
    elif faza==1:person(c,(x,GY),.92,N,t,ex("grin",lid=.8),la=(-104,-34+34*sin(u*13)),ra=(122,-34+34*cos(u*13)),lh="mah",rh="mah",lean=.05,seed=j,head=.10*sin(u*13))
    elif faza==2:q=sm(u/.35);person(c,(x,GY),.92,dict(VK[j],lice=(1,)),t,ex("angry",lid=1,mo=0),ra=(74,64),rh="drz",la=(-120,430),lean=.12*q,head=.16*q,seed=j,sq=1-.04*sin(max(0,u-.35)*30)*(u<.8))
    else:q=dr(u,.0,.25);person(c,(x,GY),.92,VK[j],t,ex("wow",mo=.5) if u<.45 else ex("grin",look=(.8,0)),la=(-150,440),ra=(150,440),lean=.14*q-.10*dr(u,.5,.3),head=.18*q-.1*dr(u,.5,.3),seed=j)
def kapi(c,x,y,u,n,col,vx=300,vy=-300,seed=1):
    r_=random.Random(seed)
    for j in range(n):
        h=u-.03*j*.5
        if 0<h<.8:
            X=x+vx*(.4+.9*r_.random())*h;Y=y+vy*(.3+r_.random())*h+1500*h*h;c.new_path()
            if Y>806:continue                                             # it has reached the water
            E(c,X,Y,5+7*r_.random(),6+7*r_.random());c.set_source_rgba(*col,.9);c.fill()
@sh(0,(1.0,1.14,960,600))
def _(c,t,u,d):
    B(c,"vtent");sator(c,t,6,lambda j:ex("grin" if (int(t*2)+j)%3 else "laugh",look=(-.3,.5)));A(c,200,t,ex("shock",look=(.9,.5),mo=.1));k=dr(t,T(0,"one"),.25);BT[1]=.55;zdela(c,960,770-20*sin(pi*k)*(k<1),1.25,t,.55);L("12 VIKINGS",t,-1,YL,960,110,120,T(0,"and"));L("1 BOWL",t,T(0,"one"),RED,960,110,150);return TOP(960,700)
@sh(T(1),(1.25,1.32,1000,520),"w")
def _(c,t,u,d):B(c,"vtent");umiva(c,900,t,0,u,0);zdela(c,1010,800,1.3,t,.2);kapi(c,990,500,u%.45,12,hx("a8dcea"),200,-400,int(u/.45));[P(c,x,VK[j],t,ex("smile",look=(-.6,.4)),seed=j) for j,x in((1,1420),(2,1680))];return TOP(960,620)
@sh(T(1,"then"),(1.35,1.38,1000,480))
def _(c,t,u,d):B(c,"vtent");umiva(c,900,t,0,u,1);zdela(c,1010,800,1.3,t,.4);kapi(c,960,420,u%.3,10,hx("a8dcea"),500*(-1)**int(u/.3),-500,int(u/.3));return TOP(960,620)
@sh(T(1,"blows")-.35,(1.5,1.62,1000,480))
def _(c,t,u,d):B(c,"vtent");v=t-T(1,"blows");umiva(c,900,t,0,max(0,v),2);zdela(c,1040,800,1.3,t,.4+.3*dr(v,.3,.4));kapi(c,985,360,v-.3,16,hx("c8d468"),160,260,3);L("PFFFT!",t,T(1,"blows")+.25,GR,1430,300,130,1e9,.12);return TOP(960,620)
@sh(T(1,"and"),(1.5,1.6,1000,520))
def _(c,t,u,d):B(c,"vtent");v=t-T(1,"spits");umiva(c,900,t,0,max(0,v+.2),3);zdela(c,1040,800,1.3,t,.7);kapi(c,1000,380,v,9,(1,1,1),220,-100,5);A(c,1480,t,ex("yuck",look=(-.9,.3)),fl=-1);return TOP(960,620)
@sh(T(2),(1.1,1.16,960,600))
def _(c,t,u,d):
    B(c,"vtent");q=sm(dr(t,T(2,"passes",0,-.1),.7));x=815+275*q;P(c,620,VK[0],t,ex("grin",look=(.9,.1)),s=.84,ra=ap((230,300),(150,440),dr(q,.7,.3)),rh="mah",seed=0);P(c,1300,VK[1],t,ex("grin",look=(-.9,.1)),s=.84,fl=-1,ra=ap((150,440),(285,330),dr(q,.2,.5)),rh="mah",seed=1);zdela(c,x,560+60*sin(pi*q)-20,.95,t,.72);A(c,1700,t,ex("shock",look=(-.8,.2),mo=.2),fl=-1);return TOP(960,620)
@sh(T(3),(1.3,1.36,1000,520))
def _(c,t,u,d):B(c,"vtent");f_=int(u/.42)%4;umiva(c,900,t,1,u%.42+.12,f_);zdela(c,1030,800,1.3,t,.8);kapi(c,980,380,u%.42,10,hx(("a8dcea","a8dcea","c8d468","ffffff")[f_]),250,-200,f_);[P(c,x,VK[j],t,ex("grin",look=(-.7,.3)),seed=j) for j,x in((2,1480),(3,1720))];return TOP(960,620)
@sh(T(3,"in"),(1.9,2.2,960,770))
def _(c,t,u,d):B(c,"vtent");zdela(c,960,740,1.5,t,.9);BT[1]=.9;return TOP(960,700)
@sh(T(4),(1.0,1.0,960,560))
def _(c,t,u,d):
    B(c,"vtent");k=dr(t,T(4,"i'm"),.2);sator(c,t,6,lambda j:ex("smile",look=(-.8,.2)),60);A(c,230,t,ex("worry",look=(.9,.1)) if k<.5 else ex("flat",look=(0,0)),ra=(180,60+20*sin(t*8)) if k<.5 else (150,440),rh="pok");n_=min(6,1+int((t-T(4))/.17))
    if k<1:[L(str(2*j+2),t,T(4)+.17*j,CR,VX[j]+60,180,90) for j in range(n_)]
    L("13",t,T(4,"number",0,.12),RED,230,140,190);return TOP(500,620)
@sh(T(5),(1.5,1.75,700,400),"w")
def _(c,t,u,d):B(c,"vtent");A(c,640,t,ex("smile",look=(.2,0)) if t<T(5,"this") else ex("flat",look=(0,0)),ra=(80,250) if t<T(5,"i",0,.4) else (170,320),rh="mah",s=.9);L("AHMAD",t,T(5,"ahmad",0,0),YL,1300,330,150,T(5,"i"));L("BAGHDAD, 921",t,T(5,"baghdad"),CR,1300,460,76,T(5,"i"));k=T(5,"i");[L("WASH",t,k+.18*j,hx("a8dcea"),1300,170+j*125,90,T(5,"this")) for j in range(5)];L("WORST",t,T(5,"worst"),RED,1500,300,170);L("TRIP EVER",t,T(5,"worst",0,.25),RED,1500,470,120);return TOP(700,520,700)
@sh(T(6),(1.0,1.05,960,560))
def _(c,t,u,d):B(c,"vtent");sator(c,t,6,lambda j:ex("laugh" if j%2 else "grin",look=(-.6,.4)),40);zdela(c,1450,520,.9,t,.85);A(c,230,t,ex("worry",look=(0,0),mo=.2),ra=(190,160+10*sin(t*5)),rh="mah");L("WAIT.",t,T(6)+.05,YL,960,110,160,T(6,"because"));return TOP(500,600)
@sh(T(6,"because"),(1.0,1.08,960,540))
def _(c,t,u,d):
    B(c,"perg");k1,k2,k3=T(6,"wasn't"),T(6,"wasn't",1),T(6,"somebody");A(c,1500,t,ex("worry",look=(-.9,.0)),fl=-1,s=.82)
    for a,x,y,kk in((k1,420,300,0),(k2,820,300,1),(k3,620,720,2)):
        if t>a:
            q=bk((t-a)/.25);c.save();c.translate(x,y);c.scale(q,q)
            if kk==0:c.save();c.rectangle(-160,-190,320,330);c.clip();person(c,(0,560),.85,AH,1,ex("smile"),shad=0,nolegs=1,blink=False);c.restore();c.rectangle(-160,-190,320,330)
            if kk==1:c.save();c.rectangle(-160,-190,320,330);c.clip();c.scale(.34,.34);c.translate(-960,-560);B(c,"obala");c.restore();c.rectangle(-160,-190,320,330)
            if kk==2:c.save();c.translate(0,130);kovceg(c,0,0,1.0,1,0,t);c.restore()
            if kk<2:c.set_source_rgb(*INKK);c.set_line_width(10);c.stroke()
            c.restore()
            if kk<2:L("X",t,a+.25,RED,x,y-20,330)
    L("WHERE IS IT?",t,k3+.15,RED,620,960,0.1);L("?!",t,k3+.4,RED,900,600,190);return DAN(960,540,1300)
# ================================================================ 2 the letter
@sh(T(7),(1.0,1.12,1050,560),"f")
def _(c,t,u,d):B(c,"kralj");P(c,1080,KR,t,ex("smile",look=(-.4,.7)),s=.92,la=(-40,330),ra=(100,340),held=pero);desk2(c,1080,760);L("FAR NORTH",t,T(7,"far"),CR,480,240,110);return TOP(1050,560)
def desk2(c,x,y,w_=760):wood(c,x-w_/2,y,w_,40,hx("8a5a34"),0,3);c.rectangle(x-w_/2,y,w_,40);c.set_source_rgb(*LN);c.set_line_width(7);c.stroke();wood(c,x-w_/2+40,y+40,w_-80,320,hx("6e4628"),1,8);c.rectangle(x-w_/2+40,y+40,w_-80,320);c.set_source_rgb(*LN);c.stroke();c.save();c.translate(x,y-4);obj(c,lambda:(path(c,[(-90,0),(100,0),(80,-34),(-70,-34)]),c.close_path()),hx("f8ecca"),LN,4);c.restore()
@sh(T(7,"i'd"),(1.0,1.0,960,540))
def _(c,t,u,d):
    B(c,"perg");a,b,e=T(7,"teachers"),T(7,"mosque"),T(7,"money");P(c,330,KR,t,ex("grin",t,1,look=(.8,0)),ra=(190,200+20*sin(t*6)),rh="mah")
    if t>a-.2:c.save();c.translate(780,GY);q=bk((t-a+.2)/.25);c.scale(q,q);person(c,(0,0),.55,STAR,t,ex("calm"),ra=(150,330),held=knj,shad=0);c.restore()
    if t>b-.2:c.save();c.translate(1190,900);q=bk((t-b+.2)/.25);c.scale(q*1.6,q*1.6);dzamija(c);c.restore()
    if t>e-.2:q=bk((t-e+.2)/.25);kovceg(c,1620,900,.95*q,1,1,t)
    for x_,k_ in((780,a),(1190,b),(1620,e)):L("+",t,k_+.1,GR,x_,300,150)
    return DAN(960,540,1300)
def dzamija(c):
    k=hx("f0dcb0");obj(c,lambda:c.rectangle(-90,-100,180,100),k,LN,5,lambda:soft(c,-60,-40,50,60,shc(k,.5),.6));obj(c,lambda:(path(c,[(-80,-100),(-90,-170,-40,-190,0,-226),(40,-190,90,-170,80,-100)]),c.close_path()),hx("3a9a9a"),LN,5,lambda:soft(c,-40,-130,30,50,hx("1e5a64"),.7));obj(c,lambda:c.rectangle(104,-250,30,250),k,LN,5);obj(c,lambda:(path(c,[(98,-250),(119,-300),(140,-250)]),c.close_path()),hx("3a9a9a"),LN,5);obj(c,lambda:(path(c,[(-24,0),(-24,-50),(0,-72),(24,-50),(24,0)]),c.close_path()),hx("4a3224"),LN,5)
@sh(T(7,"because"),(1.0,1.1,960,560))
def _(c,t,u,d):
    B(c,"stepa");P(c,960,KR,t,ex("worry",t,1,look=(.8*sin(t*4),0)),s=.84)
    for j,(x,f) in enumerate(((330,1),(560,1),(1370,-1),(1610,-1))):P(c,x+f*30*sin(t*3+j),dict(NOM[j%3],hcol=hx("3a3a44")),t,ex("angry" if j%2 else "shout",look=(.9,0)),fl=f,ra=(190,120+40*sin(t*8+j)),held=mac if j%2 else sekira,seed=j)
    L("NEIGHBOURS",t,T(7,"neighbours"),RED,960,850,120);return DAN(960,600)
@sh(T(8),(1.05,1.12,960,540),"w")
def _(c,t,u,d):B(c,"dvor");P(c,960,HAL,t,ex("grin",look=(0,0)),s=.88,ra=(200,60+20*sin(t*7)),rh="pok");[P(c,x,DV[j],t,ex("smile",look=(.7 if x<960 else -.7,0)),fl=1 if x<960 else -1,seed=j) for j,x in enumerate((330,560,1360,1600))];L("YES. YES. YES!",t,T(8,"yes"),GR,960,850,130);return DAN(960,560)
@sh(T(8,"and",1),(1.0,1.03,960,540))
def _(c,t,u,d):
    B(c,"dvor");k=T(8,"looks");q=dr(t,k,.2);P(c,960,HAL,t,ex("calm",look=(.9*sin(t*2.2),0)),s=.88)
    for j,x in enumerate((230,440,650,1280,1490,1700)):P(c,x,AH if j==2 else DV[j%4],t,mixx(ex("smile",look=(0,0)),ex("flat",look=(0,1)),q),fl=1 if x<960 else -1,head=.14*q,seed=j)
    L("ANYBODY?",t,k+.3,YL,960,850,130);return DAN(960,560)
@sh(T(9),(1.3,1.6,650,440))
def _(c,t,u,d):B(c,"dvor");k=T(9,"just");q=dr(t,k,.15);[P(c,x,DV[j],t,ex("flat",look=(0,1)),head=.14,seed=j) for j,x in((0,380),(1,960))];A(c,670,t,mixx(ex("flat",look=(0,1)),ex("shock",look=(0,-.2),mo=0),q),head=.14*(1-q),s=.80);q>0 and tacka(c,t,k,1240,240,860,330);return DAN(660,480,700)
def tacka(c,t,k,x0,y0,x1,y1):
    c.save();c.translate(1330,470);c.rotate(-.06);q=sk(t,k,.2,.05,.1);c.translate(300*(1-q),0);obj(c,lambda:(path(c,[(500,-60),(120,-58),(100,-50),(90,40),(120,60),(500,70)]),c.close_path()),hx("7a2a3a"),LN,7);obj(c,lambda:(path(c,[(110,-46),(30,-44),(-150,-40),(-176,-22),(-150,-4),(-10,-2),(-6,40),(30,54),(110,48)]),c.close_path()),hx("d8a478"),LN,7,lambda:soft(c,40,40,80,24,shc(hx("d8a478"),.5),.8));c.restore()
@sh(T(10),(1.0,1.0,960,540))
def _(c,t,u,d):
    B(c,"perg");a,b,e=T(10,"read"),T(10,"hand"),T(10,"make");A(c,960,t,ex("smile",look=(0,0)) if t<e else ex("grin"),s=.84,ra=(150,300),held=pismo if t<b else None,la=(-190,240) if t>b else None,lh="mah")
    L("1. READ",t,a,CR,430,260,100);L("2. PRESENTS",t,b,CR,430,430,100);L("3. MONEY",t,e,YL,430,600,120);t>b and (poklon(c,1330,900,.9*bk((t-b)/.25)));k=T(10,"four");t>k and kovceg(c,1640,900,1.0*bk((t-k)/.25),1,1,t);L("4,000",t,k,YL,1600,430,170);return DAN(960,540,1300)
def poklon(c,x,y,s):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:c.rectangle(-90,-120,180,120),hx("7a4a8a"),LN,6,lambda:soft(c,-60,-40,50,60,hx("3a1e4a"),.7));obj(c,lambda:c.rectangle(-16,-120,32,120),hx("e8c050"),LN,5);obj(c,lambda:(path(c,[(0,-120),(-70,-190,-90,-130,0,-120),(90,-130,70,-190,0,-120)]),c.close_path()),hx("e8c050"),LN,5);c.restore()
@sh(T(11),(1.25,1.4,1040,560))
def _(c,t,u,d):B(c,"dvor");q=sk(t,T(11)+.25,.25,.05,.1);kovceg(c,1220,GY,1.25,max(0.02,q),0,t);A(c,800,t,ex("grin",look=(.8,.4)) if q<.5 else ex("shock",look=(.7,.7)),s=.84,lean=.08);L("EMPTY.",t,T(11,"have"),RED,1330,330,150,T(11,"somebody"));L("LATER...",t,T(11,"somebody",0,.2),CR,1330,330,130);return DAN(1000,600,800)
@sh(T(12),(1.7,1.8,960,400),"w")
def _(c,t,u,d):B(c,"dvor");P(c,960,STAR,t,ex("grin",t,talk(12,t),lid=.35,look=(0,0)),s=.92,ra=(190,190+20*sin(t*5)),rh="mah");return DAN(960,480,700)
@sh(T(13),(1.4,1.7,700,420))
def _(c,t,u,d):B(c,"dvor");A(c,700,t,ex("flat",look=(0,0),brow=-.5),s=.88);L("\"DON'T WORRY\"",t,T(13,"don't"),YL,1520,300,100,1e9,-.05);return DAN(700,480,700)
# ================================================================ 3 the cold
def karavan(c,t,y=GY,s=.62,v=60,n=3,who=AH,zimi=0,x0=300):
    for j in range(n):jahanje(c,x0+j*565,y,s*1.27,who if j==n-1 else VOD if j==0 else DV[j%4],t+j,seed=j+1)
def jahac(c,x,y,s,who,t,F=None,**k):
    c.save();c.rectangle(x-500,y-1000,1000,1012);c.clip();person(c,(x+6,y+330*s+8*sin(t*6)),s*.92,who,t,F or ex("calm"),shad=0,nolegs=1,**k);c.restore()
@sh(T(14),(1.0,1.0,960,560),"f")
def _(c,t,u,d):
    a=T(14,"months");B(c,"pust" if t<a else "stepa",int(u/1.1)%2);c.save();c.translate(-160+70*u,0);karavan(c,t);c.restore();n_=int(cl((u)/(a-T(14)+.6))*62);L("DAY "+str(max(1,n_)),t,-1,YL,960,130,150);return DAN()
@sh(T(14,"and",0,-.1),(1.1,1.2,900,560))
def _(c,t,u,d):
    B(c,"stepa");A(c,620,t,ex("worry",look=(.9,0)),ra=(110,20),rh="mah");P(c,340,DV[0],t,ex("flat",look=(.9,0)));P(c,980,VOD,t,ex("flat",look=(.9,0)));L("NO MONEY MAN.",t,T(14,"never"),RED,960,850,130);[tap(c,[(1400+j*60,800+j*20),(1440+j*60+20*sin(t*2),780+j*20),(1500+j*60,800+j*20)],6,hx("8a9a5a"),.7) for j in range(4)];return DAN()
@sh(T(15),(1.0,1.12,960,540),"f")
def _(c,t,u,d):B(c,"zima");A(c,960,t,ex("worry",look=(.5*sin(t*2),-.7)),s=.80,lean=-.04);sneg(c,t);L("OH NO.",t,T(15,"winter",0,.3),hx("bfe4ff"),960,120,140);return ZIM()
SNF=[(random.Random(j).random(),random.Random(j+500).random(),random.Random(j+900).random()**1.5*.9+.35,j*1.7) for j in range(170)]
def sneg(c,t,a=.9,v_=60):
    for x,y,v,p in SNF:c.new_path();c.arc((x*2100+sin(t*1.1+p)*26*v+t*v_*v)%2100-90,(y*1200+t*130*v)%1200-60,1.8+5.6*v*v,0,2*pi);c.set_source_rgba(1,1,1,a*(.55+.4*v));c.fill()
@sh(T(16),(1.15,1.2,960,520))
def _(c,t,u,d):
    k=T(16,"cold",1);B(c,"dvor");q=dr(t,T(16,"second"),.2);A(c,960,t,ex("smug",look=(.3,0)) if t<k else ex("smile",look=(0,0)),who=dict(AH,mantle=hx("4a6a9a"),clk=430) if q>.5 else AH,s=.86,la=(-190,320) if q<.5 else None,lh="mah");puff(c,960,560,t-T(16,"second"),260,12,(1,1,1),2,.4);L("COLD, IN BAGHDAD",t,k,hx("bfe4ff"),960,850,110);L("+1 SHIRT",t,T(16,"second"),CR,1420,420,120);return DAN(960,520)
@sh(T(17),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"grad");x=lambda t:(hod(t,T(17),2.4,360,900),GY);P(c,x,AHN,t,ex("smile",look=(.8,0)) if t<T(17,"and") else ex("wow",look=(.2,1)),walk=ide(t,T(17),2.4),ra=(90,150) if t>T(17,"touch") else None,rh="mah");sneg(c,t);dah(c,x(t)[0]+70,400,t);return ZIM()
def ledb(c,x,y,s):
    """beard frozen into a brick"""
    c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:(path(c,[(-84,20),(100,20),(104,190),(80,206),(-66,206),(-88,188)]),c.close_path()),hx("a8d8f0"),hx("2a5a7a"),6,lambda:(soft(c,-60,120,50,90,hx("5a9ac8"),.7),soft(c,50,60,30,30,(1,1,1),.95),[tap(c,Q,5,(1,1,1),.8,.4,.4) for Q in([(-60,50),(-20,90),(-40,150)],[(40,120),(70,90),(84,140)])]));c.new_path();path(c,[(4,62),(20,56,44,56,58,62)]);c.set_source_rgb(*hx("2a5a7a"));c.set_line_width(8);c.stroke();[obj(c,lambda:(path(c,[(q,204),(q+16,204),(q+8,204+l_)]),c.close_path()),hx("d0ecfa"),hx("2a5a7a"),4) for q,l_ in((-60,40),(-20,60),(26,46),(62,30))];c.restore()
@sh(T(17,"brick",0,-.75),(1.7,1.95,960,420))
def _(c,t,u,d):B(c,"grad");k=T(17,"brick");P(c,960,AHN,t,ex("shock",look=(.1,1),mo=0),s=.95,ra=(150,290) if t<k else (120,110+14*abs(sin((t-k)*9))),rh="drz");ledb(c,962,950-800*.95+2,.90);t>k and L("TOK TOK",t,k,hx("bfe4ff"),1520,260,110,1e9,.1);sneg(c,t);return ZIM(960,480)
@sh(T(17,"have",0,-.15),(1.25,1.35,900,600))
def _(c,t,u,d):B(c,"vtent");P(c,760,AHN,t,ex("sad",look=(.7,.5)),s=.84,la=(40,300),ra=(210,300),lh="mah",rh="mah",lean=.08);ledb(c,796,950-800*.84+4,.80*(1-.25*sm(u/d)));[(c.new_path(),E(c,770+(j*31%90)-40,500+280*((t*1.2+j/4)%1)**2,5,8),c.set_source_rgba(.6,.85,1,.9),c.fill()) for j in range(4)];logor(c,1180,920,1.1,t);return TOP(1150,760,900,.35)
@sh(T(18),(1.1,1.16,1000,540),"w")
def _(c,t,u,d):
    B(c,"grad");k=T(18,"die");A(c,560,t,ex("worry",look=(.9,0)) if t<k else ex("shock",look=(.9,0),mo=.1),who=AHN);[P(c,x,NOM[j],t,ex("smile",t,j==0,look=(-.9,0)) if t<k else ex("grin",look=(-.9,0)),fl=-1,seed=j,ra=(180,200+20*sin(t*5)) if j==0 else None,rh="mah") for j,x in enumerate((1000,1280,1540))];sneg(c,t);L("WAIT FOR SPRING",t,T(18,"wait"),CR,960,110,110,T(18,"if"));L("OR YOU'LL DIE :)",t,k,RED,960,110,120);return ZIM()
@sh(T(19),(1.0,1.0,960,560))
def _(c,t,u,d):B(c,"zima");c.save();c.translate(-300+230*u,0);karavan(c,t,who=AHW,x0=260);c.restore();sneg(c,t,.95,-500);L("SO WE GO.",t,T(19)+.1,YL,960,120,140);return ZIM()
@sh(T(20),(1.0,1.0,960,540))
def _(c,t,u,d):
    B(c,"vtent");W_=[T(20,"shirt"),T(20,"coat"),T(20,"another"),T(20,"sheepskin"),T(20,"cloak"),T(20,"trousers"),T(20,"boots"),T(20,"boots",1)];n_=sum(t>z for z in W_)
    who=dict(AHN,fat=1+.09*n_,col=(hx("f0e8d8"),hx("f0e8d8"),hx("8a5a4a"),hx("5a6a8a"),hx("d8ccb4"),hx("7a6a4a"),hx("7a6a4a"),hx("7a6a4a"),hx("7a6a4a"))[n_]);who=dict(who,mantle=hx("8a6a4a"),clk=430,hat="krzno",hcol=hx("9a6a44"),krzcol=hx("d8c4a4")) if n_>=5 else who;P(c,700,who,t,ex("smile" if n_<4 else "worry",look=(.6,0)),s=.84,la=None,ra=None)
    for j,nm in enumerate(("SHIRT","COAT","ANOTHER COAT","SHEEPSKIN","FELT CLOAK","2 x TROUSERS","BOOTS","MORE BOOTS")):L(nm,t,W_[j],YL if j%2 else CR,1370,130+j*98,74)
    [puff(c,700,560,t-z,300,10,(1,1,1),j,.35) for j,z in enumerate(W_)];return TOP(760,600)
DEB=dict(AHW,fat=2.05)
@sh(T(21),(1.2,1.3,960,520),"w")
def _(c,t,u,d):B(c,"zima");k=T(21,"can't");P(c,960,DEB,t,ex("grin",look=(0,0)) if t<k else ex("worry",look=(.9*sin(t*5),0)),s=.80,lean=.05*sin(t*7)*(t>k));sneg(c,t);L("WARM!",t,T(21,"warm"),YL,960,850,150,k);L("CAN'T MOVE.",t,k,RED,960,850,140);return ZIM()
@sh(T(21,"i",1,-.05),(1.0,1.05,960,560))
def _(c,t,u,d):
    B(c,"zima");k=T(21,"lift");q=sm(dr(t,k,.9));kamila(c,1220,GY,1.0,t,-1)
    if q<=0:P(c,690,DEB,t,ex("worry",look=(.9,-.5)),s=.72,la=(-190,330),ra=(210,140+10*sin(t*9)),lh="mah",rh="mah",lean=.07*sin(t*4))
    else:
        X,Y=700+470*q,760-330*q-60*sin(pi*q);c.save();c.translate(X,Y);c.rotate(1.35+.06*sin(t*9));c.translate(-X,-Y);person(c,(X,Y+300),.72,DEB,t,ex("flat",look=(0,0)),shad=0);c.restore()
        for j,(x,f) in enumerate(((X-210,1),(X+190,-1))):P(c,(x,GY),(VOD,NOM[0])[j],t,ex("angry",look=(.6,-.6),mo=.2),s=.72,fl=f,la=(60,-40),ra=(190,-60),lh="mah",rh="mah",seed=j)
    sneg(c,t);L("LIKE A CARPET",t,T(21,"carpet",0,-.2),CR,960,110,120);return ZIM()
# ================================================================ 4 people who don't wash
@sh(T(22),(1.0,1.06,960,560),"f")
def _(c,t,u,d):
    B(c,"stepa");[konj(c,150+j*175,640+(j%3)*26,.42,t+j,1 if j%2 else -1,j) for j in range(11)];[P(c,x,NOM[j],t,ex("flat",look=(.4,0)),seed=j) for j,x in enumerate((560,900,1240))];muve(c,t,((560,330),(900,330),(1240,330)));L("HORSES: 10,000",t,T(22,"thousands"),YL,960,110,110,T(22,"and",1));L("BATHS: 0",t,T(22,"not"),RED,960,110,140);return DAN()
def konj(c,x,y,s,t,fl=1,j=0):
    k=hx(("7a4a2a","4a3428","b08a5a","8a8078")[j%4]);ln=hx("241610");c.save();c.translate(x,y);c.scale(fl*s,s);[limb(c,[(q,-130),(q+4,-70),(q,-6)],26,shc(k,.3) if m%2 else k,ln,None,15) for m,q in enumerate((-90,-64,70,96))];tap(c,[(-120,-190),(-160,-150),(-156+10*sin(t*3+j),-70)],26,ln,1,1,.5);obj(c,lambda:(path(c,[(-130,-180),(-120,-240,60,-230,110,-240),(150,-190,120,-120,80,-120),(0,-110,-110,-100,-130,-180)]),c.close_path()),k,ln,6);n_=(sin(t*.8+j)>.3)*.9;c.save();c.translate(100,-200);c.rotate(n_);obj(c,lambda:(path(c,[(-30,20),(0,-80),(30,-130),(60,-136),(130,-86),(120,-60),(70,-70),(40,10)]),c.close_path()),k,ln,6);tap(c,[(-10,-30),(10,-90),(34,-136)],20,ln,1,1,.6);c.restore();c.restore()
def muve(c,t,Q):
    for j,(x,y) in enumerate(Q):
        for m in range(3):a=t*(5+m)+m*2+j;c.new_path();E(c,x+90*cos(a)+20*sin(a*2.3),y+46*sin(a*1.4),5,4);c.set_source_rgb(.1,.08,.1);c.fill();c.new_path();E(c,x+90*cos(a)+20*sin(a*2.3),y+46*sin(a*1.4)-5,7,3);c.set_source_rgba(1,1,1,.7);c.fill()
@sh(T(23),(1.05,1.12,960,580))
def _(c,t,u,d):
    B(c,"stepa");k=T(23,"grabs");q=sk(t,k,.2,.1,.15);x=lambda t:(hod(t,T(23),1.6,420,1050),GY);P(c,x,AHN,t,ex("smile",look=(.8,.2)) if t<k else ex("shock",look=(-.9,0),mo=.3),walk=ide(t,T(23),1.6),ra=(170,330),la=(-190,280) if t>k else None,lh="mah");xv=hod(t,k-.7,.7,200,760);t>k-.7 and P(c,(xv,GY),VOD,t,ex("shout",look=(.9,0)),walk=ide(t,k-.7,.6),ra=ap((150,440),(230,270),q),rh="drz",lean=.08*q);L("BATH TIME!",t,T(23,"wash"),hx("a8dcea"),960,850,130,k);return DAN()
@sh(T(24),(1.5,1.65,960,430),"w")
def _(c,t,u,d):B(c,"stepa");P(c,760,VOD,t,ex("shout",t,1,look=(.9,0)),s=.88,ra=(150,300+20*sin(t*8)),rh="mah");P(c,1190,AHN,t,ex("wow",look=(-.9,0),mo=.05),s=.88,fl=-1);return DAN(960,480,800)
@sh(T(24,"they"),(1.0,1.04,960,560))
def _(c,t,u,d):
    B(c,"stepa");a=T(24,"if");[P(c,x,NOM[j],t,ex("shock" if t<a else "angry",look=(.9,.1),mo=.4 if t<a else 0),ra=(236,300),rh="pok" if j==0 else "drz",held=sekira if t>a and j==1 else None,seed=j) for j,x in enumerate((260,510,760))];P(c,1420,AHN,t,ex("smile",look=(-.6,.4)) if t<a else ex("shock",look=(-.9,0)),fl=-1,la=(-60,230),ra=(110,230),lh="mah",rh="mah")
    for j in range(9):h=(t*.8+j/9)%1;zv(c,1420+130*cos(j*2.4+t),620-330*h,16*sin(pi*h),hx("c8a0ff") if t>a else hx("a8dcea"))
    L("MAGIC?!",t,T(24,"magic"),hx("d8b0ff"),960,110,140,a);L("A SPELL!",t,a,RED,960,110,140);return DAN()
def zv(c,x,y,z,col):fillp(c,[(x,y-z),(x+z*.25,y-z*.25),(x+z,y),(x+z*.25,y+z*.25),(x,y+z),(x-z*.25,y+z*.25),(x-z,y),(x-z*.25,y-z*.25)],col) if z>.5 else 0
@sh(T(25),(1.0,1.12,960,560),"f")
def _(c,t,u,d):B(c,"stepaN");P(c,820,AHN,t,ex("worry",look=(.95*sin(t*2.6),0)),la=(-60,240+40*sin(t*9)),ra=(110,240-40*sin(t*9)),lh="mah",rh="mah",lean=.05);[(c.new_path(),E(c,850+(j*37%110)-50,640+280*((t*1.4+j/5)%1),5,9),c.set_source_rgba(.75,.9,1,.8),c.fill()) for j in range(5)];kamila(c,1010,GY+20,1.25,t,1);L("PSST...",t,T(25,"secret"),hx("a8dcea"),1480,250,120);return NOC_(900,600)
@sh(T(25,"behind"),(1.5,1.6,1240,560))
def _(c,t,u,d):B(c,"stepaN");P(c,930,AHN,t,ex("shock",look=(.9,-.1),mo=0),la=(-60,240),ra=(110,240),lh="mah",rh="mah");kamila(c,1060,GY+20,1.25,t,1);L("GUILTY",t,T(25,"criminal",0,-.2),RED,1480,330,150,1e9,-.08);return NOC_(1200,560,600,(.34,.33,.26))
@sh(T(26),(1.0,1.0,960,540),"w")
def _(c,t,u,d):mapa(c,t,u,T(26));return DAN(960,540,1300)
def mapa(c,t,u,t0):
    B(c,"perg");R=[(1240,900),(1330,760),(1500,660),(1460,540),(1300,470),(1080,430),(900,330),(840,210)];sea_=hx("8ac0cc")
    for Q in([(560,760),(700,700),(820,760),(780,860),(620,860)],[(980,560),(1060,500),(1130,580),(1120,740),(1040,770),(990,680)],[(1330,520),(1400,500),(1420,570),(1360,590)]):obj(c,lambda:smooth(c,Q),sea_,hx("4a6a74"),6)
    tap(c,[(1040,520),(960,400),(870,320),(850,120)],14,sea_,1,1,.6)
    q=cl(u/3.4)*7;n_=int(q);pts=R[:n_+1]+([(R[n_][0]+(R[n_+1][0]-R[n_][0])*(q-n_),R[n_][1]+(R[n_+1][1]-R[n_][1])*(q-n_))] if n_<7 else []);c.new_path();[c.line_to(*p) for p in pts];c.set_source_rgb(*hx("b8322e"));c.set_line_width(12);c.set_dash([26,18]);c.stroke();c.set_dash([]);X,Y=pts[-1]
    for (x,y),nm,z in((R[0],"BAGHDAD",60),(R[-1],"THE KING",60)):obj(c,lambda:E(c,x,y,17,17),hx("b8322e"),LN,6);txt(c,nm,x+170,y,z,CR)
    kamila(c,X-30,Y+14,.34,t,-1,1);L("11 MONTHS",t,T(26,"eleven"),YL,400,330,120)
    for wd,x,y in(("rivers",300,470),("bandits",300,580),("ice",300,690)):L(wd.upper(),t,T(26,wd),CR,x,y,84)
@sh(T(26,"when"),(1.2,1.35,960,500))
def _(c,t,u,d):B(c,"stepa");A(c,960,t,ex("smile",look=(.3,-.6),lid=.2),s=.86,la=(-20,300),ra=(60,300),lh="mah",rh="mah");[zv(c,960+250*cos(j*1.05+t*.7),330+170*sin(j*1.05+t*.7),14+6*sin(t*5+j),YL) for j in range(6)];L("IT'LL BE FINE",t,T(26,"everything"),GR,960,850,120);return DAN(960,480)
@sh(T(27),(1.35,1.5,960,480))
def _(c,t,u,d):B(c,"vtent");k=T(27,"slap");q=sk(t,k,.12,.2,.35);b_=t>k+.05;P(c,1160,AH,t,ex("smile",look=(-.5,-.4),lid=.2) if not b_ else ex("shock",look=(.9,.3),mo=.2),s=.86,fl=-1,lean=-.12*math.exp(-max(0,t-k-.05)*4)*b_,head=-.3*math.exp(-max(0,t-k-.05)*4)*b_);A(c,760,t,ex("angry",look=(.9,0)),s=.86,ra=ap((150,440),(258,110),q),rh="mah",lean=.10*q);krug(c,1100,330,(t-k-.05)/.3,YL,12,50,170);L("SMACK!",t,k+.05,RED,960,850,170);return TOP(960,520)
# ================================================================ 5 the king
def kralj(c,x,t,F,s=.92,**k):P(c,x,dict(KR,mantle=None) if M[30]["s"]-.1<=t<M[38]["s"]-.1 else KR,t,F,s=s,**k)
@sh(T(28),(1.35,1.0,1150,480,960,560),"f")
def _(c,t,u,d):B(c,"kralj");kralj(c,1150,t,ex("laugh" if int(t*3)%2 else "grin",look=(-.6,.2)),la=(-230,150+20*sin(t*6)),ra=(230,150+20*cos(t*6)),lh="mah",rh="mah");A(c,520,t,ex("wow",look=(.9,-.2)));L("THE KING",t,T(28,"king"),YL,500,150,130);return TOP(1000,560)
@sh(T(28,"and",2),(1.1,1.16,880,560))
def _(c,t,u,d):
    B(c,"kralj");kralj(c,1250,t,ex("laugh",look=(-.8,.1)),fl=1,la=(-250,90+90*abs(sin(t*6))),ra=(160,300),lh="mah",rh="mah");A(c,560,t,ex("shock",look=(.7,-.4),mo=.2),la=(-90,20),ra=(100,0),lh="mah",rh="mah",lean=-.05);P(c,300,VOD,t,ex("grin",look=(.8,0)))
    for j in range(16):h=(t*1.3+j/16)%1;coin_(c,1090-(380+(j*53)%330)*h,430-330*sin(pi*h)*(.5+(j%4)*.18)+430*h*h,1.0,t,j,1)
    L("MONEY RAIN!",t,T(28,"throws"),YL,960,850,130);return TOP(900,560)
@sh(T(29),(1.05,1.12,960,540),"w")
def _(c,t,u,d):B(c,"kralj");A(c,640,t,ex("calm",t,1,look=(.3,.5)),s=.82,ra=(130,300),held=pismo);kralj(c,1230,t,ex("smile",look=(-.8,0)));[P(c,x,NOM[j],t,ex("calm",look=(-.8 if x>960 else .8,0)),fl=-1 if x>960 else 1,seed=j) for j,x in enumerate((330,1560,1770))];return TOP(960,560)
@sh(T(29,"perfume",0,-.6),(1.0,1.0,960,540))
def _(c,t,u,d):
    B(c,"perg");W_=[T(29,"perfume"),T(29,"pearls"),T(29,"beautiful")];q=[bk((t-z)/.25) if t>z else 0 for z in W_]
    if q[0]:c.save();c.translate(420,700);c.scale(q[0]*1.5,q[0]*1.5);obj(c,lambda:(path(c,[(-60,60),(-80,-20,-30,-60,-20,-80),(20,-80),(30,-60,80,-20,60,60)]),c.close_path()),hx("8a5ab8"),LN,6,lambda:soft(c,-30,0,20,40,(1,1,1),.7));obj(c,lambda:c.rectangle(-22,-110,44,32),hx("e8c050"),LN,5);[soft(c,60+30*m+20*sin(t*2+m),-120-40*m,40,30,hx("d8b0ff"),.5) for m in range(3)];c.restore()
    if q[1]:c.save();c.translate(960,640);c.scale(q[1]*1.4,q[1]*1.4);[obj(c,lambda:E(c,130*cos(a),100*sin(a),19,19),hx("f4f0ea"),hx("6a6470"),4,lambda:soft(c,130*cos(a)-6,100*sin(a)-6,8,8,(1,1,1),1)) for a in np.arange(.35,2*pi+.3,.32)];c.restore()
    if q[2]:c.save();c.translate(1500,900);c.scale(q[2],q[2]);person(c,(0,0),.7,dict(HAL,hat=None,mantle=hx("d8a030")),t,ex("grin"),shad=0);c.restore()
    L("GOING SO WELL",t,T(29,"going"),GR,960,130,130);return DAN(960,540,1300)
@sh(T(30),(1.0,1.1,1000,540),"f")
def _(c,t,u,d):B(c,"kralj");x=lambda t:(hod(t,T(30)+.2,1.7,120,560),GY);A(c,x,t,ex("smile",look=(.9,0)) if t<T(30,"isn't") else ex("worry",look=(.9,0)),walk=ide(t,T(30)+.2,1.7));kralj(c,1280,t,ex("flat",look=(-.9,.2),brow=-.4),la=(-190,300),heldl=pismo);L("ALONE?",t,T(30,"alone"),CR,960,850,130,T(30,"holding"));L("UH-OH.",t,T(30,"isn't"),RED,960,850,150);return TOP(1200,560,800)
@sh(T(31),(1.75,1.85,1130,390),"w")
def _(c,t,u,d):B(c,"kralj");kralj(c,1150,t,ex("flat",t,talk(31,t),look=(-.6,.6),brow=-.3),s=1.0,la=(-160,300),heldl=pismo);return TOP(1130,480,700)
@sh(T(32),(1.6,1.7,800,400))
def _(c,t,u,d):B(c,"kralj");A(c,800,t,ex("worry",look=(.9,0),mo=.3 if talk(32,t) else 0),s=.92,head=.08*sin(t*7));return TOP(800,480,600)
@sh(T(33),(1.9,2.1,1130,370))
def _(c,t,u,d):B(c,"kralj");kralj(c,1150,t,ex("angry",t,talk(33,t),look=(-.9,0)),s=1.0,lean=-.05);return TOP(1130,480,600)
@sh(T(34),(1.7,1.8,760,400))
def _(c,t,u,d):
    B(c,"kralj");k=T(34,"i",0,-.05);A(c,760,t,ex("worry",look=(.95*sin((t-T(34))*3.4),-.4*(t<k)+1.0*(t>k)*(sin(t*4)>0)),mo=0),s=.92);[(c.new_path(),E(c,700+j*62,250+190*((t*.8+j/3)%1),8,13),c.set_source_rgba(.65,.88,1,.9*(1-((t*.8+j/3)%1))),c.fill()) for j in range(3)];L("?",t,T(34,"ways"),CR,1420,240,150);L("?",t,T(34,"answer"),CR,1580,420,190);L("??",t,k,RED,1460,650,190);return TOP(760,480,600)
@sh(T(35),(1.1,1.2,900,560))
def _(c,t,u,d):B(c,"kralj");A(c,600,t,ex("sad",t,1,look=(.7,.2)),ra=(200,270+20*sin(t*7)),la=(-200,270+20*sin(t*7+1)),lh="mah",rh="mah",s=.72);kralj(c,1200,t,ex("angry",look=(-.9,.2)),s=1.0,lean=-.04-.02*u);L("LONG STORY...",t,T(35,"man"),CR,560,170,100);return TOP(1000,560,800)
@sh(T(36),(1.25,1.7,1130,460),"w")
def _(c,t,u,d):B(c,"kralj");k=T(36,"letter");q=sk(t,k,.2,.15,.2);kralj(c,1150,t,ex("shout",t,1,look=(-.8,.1)),s=1.0,lean=-.05,la=ap((-190,280),(-250,90),q),heldl=pismo if t<k+.1 else None,lh="mah",ra=(210,250+30*sin(t*9)),rh="drz")
@sh(T(36,"and"),(1.05,1.1,900,560))
def _(c,t,u,d):
    B(c,"kralj");k=T(36,"about");q=sk(t,k,.2,.2,.2);kralj(c,1200,t,ex("shout",t,talk(36,t),look=(-.8,.1)),s=1.0,la=ap((-190,280),(-250,90),q),heldl=pismo if t<k+.12 else None,lh="mah",lean=-.08*q);h=cl((t-k-.12)/.6)
    A(c,560,t,ex("shock",look=(.9,-.1),mo=.1) if h<1 else ex("flat",look=(0,0)),s=.74)
    if t>k+.12:c.save();c.translate(960-400*h,400-160*sin(pi*h)-60*h);c.rotate(-7*h if h<1 else -.3);pismo(c,0,106,0,0);c.restore()
    return TOP(1000,560,800)
@sh(T(37),(1.5,1.6,700,420))
def _(c,t,u,d):B(c,"kralj");A(c,700,t,ex("sad",look=(.1,.6)),s=.9);L("HE'S RIGHT",t,T(37,"right"),CR,1500,290,110,1e9,-.04);return TOP(700,480,600)
@sh(T(37,"i",1,-.05),(1.0,1.05,960,560))
def _(c,t,u,d):B(c,"stepa");svet_sator(c,1330,840,1.35,"b04a4a");x=lambda t:(1180-150*(t-T(37,"i",1)),GY);A(c,x,t,ex("shock",look=(.2,.2),mo=0),fl=-1,walk=1,lean=.10*sin(t*6),head=.12*sin(t*5));return DAN()
from svet import sator as svet_sator
@sh(T(38),(1.15,1.22,960,540),"w")
def _(c,t,u,d):B(c,"kralj");k=T(38,"the",0,.02);kralj(c,1180,t,ex("smug",t,t>k,look=(-.8,0)),ra=(150,440),la=(-240,230),lh="pok");A(c,600,t,ex("flat",look=(.8,0)) if t<k else ex("smile",look=(.7,0)));[P(c,x,NOM[j],t,ex("laugh" if t>k and int(t*3+j)%2 else "smile",look=(-.8,0)),fl=-1,seed=j) for j,x in((0,1500),(1,1720))];L("\"MR. HONEST\"",t,k+.2,YL,600,140,120,1e9,-.04);return TOP(960,560)
@sh(T(39),(1.6,1.9,700,400))
def _(c,t,u,d):B(c,"kralj");A(c,700,t,ex("smug",look=(0,0),smile=.4) if t<T(39,"compliment") else ex("worry",look=(.4,-.4),mo=0),s=.92);return TOP(700,480,600)
# ================================================================ 6 the perfect men
@sh(T(40),(1.0,1.0,960,540),"f")
def _(c,t,u,d):
    B(c,"stepa");A(c,560,t,ex("sad",look=(.1,.6)) if t<T(40,"and",1) else ex("wow",look=(.9,-.1)));L("MONEY: 0",t,T(40,"money"),RED,1350,230,110,T(40,"and",1));L("FRIENDS: 0",t,T(40,"friends"),RED,1350,390,110,T(40,"and",1));L("HIDING SPOTS: 0",t,T(40,"nowhere"),RED,1350,550,96,T(40,"and",1))
    if t>T(40,"and",1):P(c,(hod(t,T(40,"and",1),.8,1900,1180),GY),VOD,t,ex("grin",t,1,look=(-.9,0)),fl=-1,walk=ide(t,T(40,"and",1),.8),ra=(210,160+30*sin(t*8)),rh="mah")
    L("THE RUS ARE HERE!",t,T(40,"rus"),YL,960,110,120);return DAN()
@sh(T(41),(1.0,1.0,960,560),"w")
def _(c,t,u,d):B(c,"obala");brod(c,1250-60*sm(u/d),760,.78,t);brod(c,420+50*sm(u/d),700,.5,t+1);x=lambda t:(hod(t,T(41),1.5,150,480),GY);A(c,x,t,ex("wow",look=(.9,-.3)),walk=ide(t,T(41),1.5));L("SHIPS...",t,T(41,"ships"),CR,960,110,130);return DAN()
@sh(T(41,"and",1),(1.25,1.0,1200,430,1060,540))
def _(c,t,u,d):B(c,"obala");brod(c,960,760,.85,t);[P(c,x,VK[j],t,ex("smug",look=(-.5,0)),s=.98,y=990,seed=j,ra=(224,318),held=(sekira,mac,sekira,mac)[j]) for j,x in list(enumerate((470,850,1230,1610)))[::-1]];L("VIKINGS",t,T(41,"vikings"),YL,960,840,170);return DAN(1000,540)
@sh(T(42),(1.5,1.75,760,420),"w")
def _(c,t,u,d):B(c,"obala");A(c,760,t,ex("wow",look=(.9,-.4),mo=.5),s=.9,la=(-10,230),ra=(60,230),lh="mah",rh="mah");[zv(c,760+260*cos(j*1.05+t),330+190*sin(j*1.05+t),16+8*sin(t*5+j),YL) for j in range(6)];return DAN(760,480,700)
@sh(T(43),(1.0,1.05,960,540))
def _(c,t,u,d):B(c,"obala");palma(c,430,GY,1.55,t);P(c,960,VK[0],t,ex("smug",look=(.3,-.2)),s=1.08,y=1030,seed=0,ra=(200,120),rh="drz",la=(-200,120),lh="drz");A(c,1450,t,ex("wow",look=(-.9,-.7)),fl=-1,s=.62);L("= PALM TREE",t,T(43,"palm"),GR,1500,130,110);return DAN(960,540)
def palma(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);k=hx("a87a4a");obj(c,lambda:(path(c,[(-30,0),(-14,-200,-6,-380,10,-520),(36,-516),(28,-360,24,-180,34,0)]),c.close_path()),k,LN,6,lambda:[tap(c,[(-24+q*3,-30-q*56),(8,-22-q*56),(34,-32-q*56)],6,shc(k,.6),.8,1,1) for q in range(9)])
    for a in(-2.9,-2.4,-.25,-.75,-1.57,-3.25,.1):X=24+200*cos(a);Y=-520+110*sin(a)+70+8*sin(t*2+a);obj(c,lambda:(path(c,[(24,-520),((24+X)/2,-520+130*sin(a)-60,(24+X)/2,-520+130*sin(a)-60,X,Y),((24+X)/2,-500+120*sin(a)+20,(24+X)/2,-500+120*sin(a)+20,24,-520)]),c.close_path()),hx("5a9a4a"),hx("1e4028"),5)
    [obj(c,lambda:E(c,24+q*20,-500+abs(q)*4,14,16),hx("a8522a"),LN,4) for q in(-1.4,0,1.4)];c.restore()
@sh(T(43,"red"),(1.9,2.0,960,330))
def _(c,t,u,d):B(c,"obala");P(c,(960,1000),VK[0],t,ex("grin",look=(.4,-.1)),s=.98,y=1000,seed=0,head=.08*sin(t*3));[zv(c,960+x,300+y,18+8*sin(t*6+x),YL) for x,y in((-230,-60),(220,-90),(250,110))];return DAN(960,360,600)
@sh(T(43,"they've"),(1.1,1.3,960,540))
def _(c,t,u,d):ruka_t(c,t,u);return DAN(960,540,900)
def ruka_t(c,t,u):
    """a big arm with green pictures that draw themselves"""
    B(c,"obala");k=S3;c.save();c.translate(960,560);c.rotate(-.12+.015*sin(t*2));obj(c,lambda:(path(c,[(-1300,-190),(-900,-230,-500,-200,-160,-130),(60,-96,220,-84,330,-90),(430,-120,560,-130,640,-90),(720,-60,730,20,690,70),(620,130,470,130,330,96),(200,100,0,120,-200,170),(-560,250,-900,270,-1300,240)]),c.close_path()),k,hx("5a3226"),9,lambda:(soft(c,-300,190,700,90,shc(k,.5),.8),soft(c,-200,-110,500,40,lic(k,.5),.6)))
    obj(c,lambda:smooth(c,[(330,-84),(400,-150),(500,-176),(560,-150),(530,-116),(450,-96)]),k,hx("5a3226"),8);[tap(c,[(520,-60+q*44),(620,-62+q*44),(676,-54+q*40)],7,hx("5a3226"),.7) for q in range(1,4)];g_=hx("2e6a4a");q=cl(u/2.6)
    for j in range(5):
        x=230-j*250;v=cl(q*6-j)
        if v>0:
            s=v*(1+.12*j);tap(c,[(x,90*s),(x+4,0),(x,-70*s)],13,g_,1,1,.6)
            for m in range(3):[tap(c,[(x+2,60*s-m*44*s),(x+f*36*s,40*s-m*44*s),(x+f*62*s,6*s-m*40*s)],9,g_,1,1,.4) for f in(-1,1)]
            c.new_path();E(c,x+122,10,34*s,34*s);c.set_source_rgb(*g_);c.set_line_width(9);c.stroke();c.new_path();E(c,x+122,10,14*s,14*s);c.fill()
    c.restore();L("GREEN TATTOOS",t,T(43,"green"),GR,960,120,120)
@sh(T(44),(1.0,1.0,960,540),"w")
def _(c,t,u,d):
    B(c,"obala");a,b,e=T(44,"axe"),T(44,"sword"),T(44,"knife");P(c,960,VK[1],t,ex("smug",look=(0,0)),s=.92,y=980,seed=1,ra=(190,250) if t>a else None,held=sekira if t>a else None,la=(-190,250) if t>b else None,heldl=mac if t>b else None);t>e and noz(c,1004,980-800*.92+444*.92,.9*bk((t-e)/.2));L("AXE",t,a,CR,1470,330,130);L("SWORD",t,b,CR,450,330,130);L("KNIFE",t,e,CR,1470,650,130);return DAN(960,540)
def noz(c,x,y,s):c.save();c.translate(x,y);c.rotate(.5);c.scale(s,s);obj(c,lambda:(path(c,[(-10,0),(-8,90),(4,110),(12,0)]),c.close_path()),hx("c4ccd8"),hx("2e2a34"),4);obj(c,lambda:c.rectangle(-12,-50,24,52),hx("6a3a24"),LN,4);c.restore()
@sh(T(44,"when"),(1.2,1.25,960,560))
def _(c,t,u,d):
    k=T(44,"when",1);B(c,"vtent")
    if t<k:P(c,960,VK[1],t,ex("grin",t,1),s=.9,ra=(90,170+20*sin(t*9)),held=sekira,seed=1);desk2(c,960,760,700);c.save();c.translate(850,740);obj(c,lambda:smooth(c,[(-70,0),(-60,-50),(10,-64),(70,-40),(80,0)]),hx("a8643a"),LN,6);tap(c,[(70,-20),(110,-30),(140,-44)],16,hx("f0e4cc"),1,1,1);c.restore()
    else:c.save();c.translate(560,900);c.rotate(-pi/2);person(c,(0,760),.9,VK[1],t,ex("smile",lid=1),shad=0,la=(-60,300),ra=(70,300),held=sekira,seed=1);c.restore();[L("Z",t,k+.2*j,CR,520+j*70,520-j*90,80+j*20) for j in range(3)]
    return TOP(960,620)
@sh(T(44,"i"),(1.1,1.16,960,560))
def _(c,t,u,d):
    B(c,"obala");x=lambda t:(780+90*(t-T(44,"i")),GY);wood(c,1250,440,330,520,hx("9a6a3e"),1,6);c.rectangle(1250,440,330,520);c.set_source_rgb(*LN);c.set_line_width(8);c.stroke();fillp(c,[(1210,450),(1415,330),(1620,450)],hx("6e4628"));obj(c,lambda:E(c,1415,560,34,34),hx("3a2418"),LN,6);P(c,x,VK[2],t,ex("worry",look=(.9,0),frown=.4),walk=1,sp=1.6,ra=(180,230),held=sekira,seed=2);A(c,330,t,ex("wow",look=(.9,0)));L("WHY?!",t,T(44,"toilet",0,.0),YL,420,170,140);return DAN()
@sh(T(45),(1.45,1.6,960,430),"w")
def _(c,t,u,d):
    B(c,"obala");n_=1 if t<T(45,"two") else 2;P(c,960,ZEN,t,ex("smile",look=(.3,0)),s=.94,seed=1);prsten(c,960,GY,.94,n_);L("1 RING = 10,000",t,T(45,"one"),CR,960,770,84,T(45,"two"));L("2 RINGS = 20,000",t,T(45,"two"),YL,960,770,84);return DAN(960,480,700)
@sh(T(45,"so"),(1.0,1.05,960,540))
def _(c,t,u,d):B(c,"obala");P(c,620,VK[3],t,ex("smug",look=(.6,0)),s=.86,seed=3);P(c,900,ZEN,t,ex("smug",look=(-.2,-.1)),s=.80,seed=1);prsten(c,900,GY,.80,6);A(c,1430,t,ex("wow",look=(-.9,-.1)),fl=-1);L("RICH?",t,T(45,"rich"),CR,960,110,130,T(45,"you",1));L("VERY.",t,T(45,"wife"),YL,960,110,150);return DAN()
@sh(T(46),(1.0,1.35,960,540))
def _(c,t,u,d):
    B(c,"perg");c.save();c.translate(960,520);c.rotate(.04*sin(t));s=1.05;c.scale(s,s);obj(c,lambda:E(c,0,0,330,330),hx("ccd2dc"),hx("3a3c4a"),12,lambda:(soft(c,-120,-130,140,120,(1,1,1),.9),soft(c,140,160,200,140,hx("7a8094"),.8)));[(c.new_path(),E(c,0,0,r_,r_),c.set_source_rgb(*hx("5a5e70")),c.set_line_width(w_),c.stroke()) for r_,w_ in((296,8),(190,6))]
    for j in range(3):y=-90+j*90;tap(c,[(120,y),(60,y+22),(0,y-6),(-60,y+20),(-130,y-10)],16,hx("4a4e60"),1,.4,1);[(c.new_path(),E(c,80-q*70,y-36+(q%2)*70,8,8),c.fill()) for q in range(3)]
    for j in range(26):a=j*2*pi/26;tap(c,[(236*cos(a),236*sin(a)),(252*cos(a+.05),252*sin(a+.05)),(260*cos(a+.12),260*sin(a+.12))],10,hx("4a4e60"),1,.5,1)
    c.restore();L("THAT'S OURS!",t,T(46,"ours"),YL,960,860,120);return DAN(960,520,900)
@sh(T(46,"somebody"),(1.25,1.4,900,500))
def _(c,t,u,d):B(c,"obala");A(c,760,t,ex("wow",look=(.8,.1)),s=.88,ra=(170,200),rh="drz",held=lambda c,x,y,a,b:coin_(c,x+4,y-20,1.6,0,0,1));P(c,1250,ZEN,t,ex("smile",look=(-.7,0)),s=.84,fl=-1);prsten(c,1250,GY,.84,4);return DAN(900,480,800)
@sh(T(47),(1.6,1.75,760,400))
def _(c,t,u,d):B(c,"obala");A(c,760,t,ex("flat",look=(0,0),brow=-.5),s=.92);L("LUCKY SILVER",t,T(47,"arrived",0,-.1),CR,1560,290,90);return DAN(760,480,600)
@sh(T(48),(1.0,1.12,960,540),"w")
def _(c,t,u,d):B(c,"obala");brod(c,960,760,.85,t);[P(c,x,VK[j],t,ex("smug",look=(.3,-.2)),s=.94,y=985,seed=j,ra=(190,130),rh="drz",la=(-190,130),lh="drz") for j,x in enumerate((760,1080,1400,1710))];A(c,300,t,ex("smile",look=(.9,-.2)),la=(-10,230),ra=(60,230),lh="mah",rh="mah");[zv(c,400+j*170+20*sin(t+j),180+70*sin(j*2+t),20+8*sin(t*5+j),YL) for j in range(9)];L("PERFECT.",t,T(48,"perfect"),YL,960,840,160);return DAN()
@sh(T(49),(1.0,1.05,960,540),"f")
def _(c,t,u,d):B(c,"vtent");k=T(49,"morning");[P(c,VX[j]+40,VK[j],t+j,ex("sleep" if t<k else "yuck",mo=.5+.4*sin(t*2+j)) ,seed=j,la=(-190,-20),ra=(190,-30),lh="drz",rh="drz") for j in range(6)];A(c,220,t,ex("smile",look=(.9,0)) if t<k else ex("worry",look=(.9,0)));muve(c,t,((700,300),(1200,320),(1500,300)));return TOP(960,600)
# ================================================================ 7 the bowl again
@sh(T(50),(1.7,1.3,960,640),"w")
def _(c,t,u,d):B(c,"vtent");zdela(c,960,740,1.6,t,.95);L("THE BOWL",t,T(50,"bowl"),RED,960,420,130);return TOP(960,700)
@sh(T(51),(1.3,1.4,1000,520))
def _(c,t,u,d):
    B(c,"vtent");k=T(51,"cold");v=t-k;q=sm(v/.3);person(c,(900,GY),.92,dict(VK[5],lice=(1,) if v<.03 else ()),t,ex("sad",lid=.6,look=(.3,.5)) if v<0 else ex("shout",lid=1,mo=.9),la=(-150,440),ra=ap((76,66),(262,322),dr(v,-.02,.12)),rh="drz" if v<0 else "mah",lean=-.08*(v<0 and v>-.4)+.16*q,head=.2*q,seed=5);zdela(c,1040,800,1.3,t,.97);kapi(c,985,360,v-.02,30,hx("c8d468"),420,120,8);L("9",t,T(51,"nine"),YL,440,300,240);L("ACHOO!",t,k,GR,1430,260,150,1e9,.12);return TOP(960,620)
@sh(T(52),(1.2,1.25,960,520),"w")
def _(c,t,u,d):
    B(c,"vtent");k=T(52,"into")
    for j,x in((2,520),(4,960),(3,1400)):y=-20+130*((t*1.3+j*.3)%1);P(c,x,dict(VK[j],lice=(1,)),t,ex("smug",look=(.3,0),lid=.4),s=.88,seed=j,ra=(135,y),rh="drz",held=cesalj)
    if t>k-.3:zdela(c,960,790,1.35,t,1.0);[tap(c,[(900+j*22+20*sin(t*3+j),520+260*((t*1.1+j/7)%1)),(912+j*22,540+260*((t*1.1+j/7)%1)),(900+j*22,566+260*((t*1.1+j/7)%1))],4,hx("e0b458"),.9,1,1) for j in range(7)]
    L("NICE HAIR",t,T(52,"comb"),YL,960,840,120,k);L("...IN THE BOWL",t,k,RED,960,840,130);return TOP(960,600)
def cesalj(c,x,y,a,b):obj(c,lambda:c.rectangle(x-46,y-30,80,24),hx("f0e4cc"),LN,5);[tap(c,[(x-42+q*12,y-8),(x-42+q*12,y+8),(x-42+q*12,y+20)],6,hx("d8c8a8"),1,1,1) for q in range(7)]
@sh(T(53),(1.35,1.5,760,480))
def _(c,t,u,d):B(c,"vtent");e=T(53,"eleven",0,-.4);j=4 if t<e else 0;P(c,1180,VK[j],t,ex("grin",look=(-.7,.3)),s=.86,fl=-1,seed=j,la=(-96,372),ra=(96,372),lh="mah",rh="mah");zdela(c,1180,585,.62,t,1);A(c,640,t,ex("shock",look=(.9,.2),mo=0),s=.86,lean=-.04-.02*u);L("10" if t<e else "11",t,T(53) if t<e else e,YL,1180,170,190);return TOP(900,560,700)
@sh(T(54),(1.0,1.0,960,540))
def _(c,t,u,d):
    a,b=T(54,"i've",1),T(54,"i've",2);k=0 if t<a else 1 if t<b else 2;B(c,("pust","zima","kralj")[k])
    if k==0:c.save();c.translate(-40+60*u,0);karavan(c,t);c.restore()
    if k==1:c.save();c.translate(-60+60*(t-a),0);karavan(c,t,who=AHW,x0=260);c.restore();sneg(c,t,.95,-500)
    if k==2:kralj(c,1200,t,ex("shout",t,1,look=(-.8,.1)),s=1.0,lean=-.06);A(c,600,t,ex("worry",look=(.9,-.2)),s=.70)
    L(("DESERT","ICE","ANGRY KING")[k],t,(T(54),a,b)[k]+.05,CR,960,250 if k<2 else 850,130);return (DAN,ZIM,TOP)[k]()
@sh(T(54,"and"),(1.5,2.1,760,390),"w")
def _(c,t,u,d):B(c,"vtent");A(c,760,t,ex("shock",look=(.7,.4),mo=.05,sho=.8),s=.94,head=.02*sin(t*40));[(c.new_path(),E(c,690+j*48,240+190*((t*.9+j/4)%1),8,13),c.set_source_rgba(.65,.88,1,.9*(1-((t*.9+j/4)%1))),c.fill()) for j in range(4)];return TOP(760,460,560)
@sh(T(55),(1.2,1.3,960,540))
def _(c,t,u,d):B(c,"vtent");umiva(c,1100,t,3,u%.5+.2,2 if u<.8 else 3);zdela(c,1230,800,1.3,t,1);kapi(c,1190,360,u%.8,12,hx("c8d468"),120,250,int(u/.8));A(c,560,t,ex("yuck",look=(.9,.2)));L("12",t,T(55)+.1,RED,1500,220,220);return TOP(960,620)
@sh(T(56),(1.0,1.25,760,560),"w")
def _(c,t,u,d):
    B(c,"vtent");BT[0]=t;BT[1]=1.;x=lambda t:(hod(t,T(56),1.1,1300,870),GY);q=dr(t,T(56,"holds"),.4);P(c,x,ROB,t,ex("calm",look=(-.8,0)),fl=-1,walk=ide(t,T(56),1.1),s=.72,la=(-30,300),ra=(130,300),lh="mah",rh="mah");zdela(c,x(t)[0]-90-50*sm(q),640,.72,t,1);A(c,500,t,ex("shock",look=(.9,.4),mo=.1),s=.80,lean=-.10*sm(q));k=T(56,"and",1);[P(c,xx_,VK[j],t,ex("grin",look=(-.9,0)),fl=-1,seed=j) for j,xx_ in((0,1290),(1,1480),(2,1670),(5,1850))];L("13",t,T(56,"holds",0,.2),RED,500,130,190);return TOP(760,600,800)
@sh(T(56,"and",2,-.15),(1.15,1.3,1240,440))
def _(c,t,u,d):B(c,"vtent");[P(c,x,VK[j],t,ex("grin",look=(-.7,.1),mo=.5),s=.90,seed=j,fl=-1) for j,x in((0,800),(1,1030),(2,1260),(3,1490),(4,1720))];return TOP(1240,480,800)
@sh(T(57),(1.35,1.45,760,470),"w")
def _(c,t,u,d):B(c,"vtent");q=sm(u/.55);A(c,560,t,ex("worry",look=(.7,.5)),s=.86,la=ap((-60,330),(14,372),q),ra=ap((230,340),(282,366),q),lh="mah",rh="mah");P(c,1080,ROB,t,ex("flat",look=(-.8,0)),fl=-1,s=.76);zdela(c,890-200*q,600-22*q,.74,t,1);return TOP(760,520,700)
def pogled(c,t,x,yb,sb,sa,hy,F,la=(-322,352),ra=(326,352)):
    """Ahmad leans over the big bowl"""
    A(c,x,t,F,s=sa,y=hy+800*sa,lh="mah",rh="mah",la=la,ra=ra)
@sh(T(57,"and"),(1.0,1.14,960,590))
def _(c,t,u,d):B(c,"vtent");pogled(c,t,960,0,0,1.05,410-16*sm(u/d),ex("worry",look=(0,1),mo=.05));zdela(c,960,790,2.6,t,1);return TOP(960,600,760)
@sh(T(57,"and",1),(1.14,1.34,960,610))
def _(c,t,u,d):
    B(c,"vtent");k=T(57,"something");m=T(57,"looks");z=M[57]["e"];q=.42*sm((t-k)/.5)+.58*sm((t-m)/.45);v=dr(t,z-.05,.18);bl=max(math.exp(-((t-z-.42)/.07)**2),math.exp(-((t-z-.72)/.07)**2))
    lx=0 if t<k+.45 else -.9 if t<k+.8 else .9 if t<m+.15 else 0;ly=.1 if t<m+.35 else -.75
    pogled(c,t,960,0,0,1.05,394-24*v,mixx(ex("worry",look=(0,1),mo=.05),ex("shock",look=(0,1),mo=.12),v));zdela(c,960,790,2.6,t,1);oci(c,960,790,2.6,q,t,lx,ly,bl);return TOP(960,640,760)
@sh(T(58),(1.05,1.15,900,560),"f")
def _(c,t,u,d):pisanje(c,t,ex("angry",look=(.2,.9),mo=0) if t<T(58,"underlined") else ex("smug",look=(.2,.7)),1);L("\"DIRTIEST. EVER.\"",t,T(58,"dirtiest"),CR,1350,300,110);t>T(58,"underlined") and lik.TX.append((lambda c,tt:tap(c,[(970,368),(970+380*cl((t-T(58,"underlined"))/.3),372),(970+760*cl((t-T(58,"underlined"))/.3),366)],12,RED,1,1,1),0,0,0,t,0,0,0));return TOP(760,560,650,.25)
def pisanje(c,t,F,pis=1,bk_="vtent"):
    B(c,bk_);A(c,640,t,F,s=.92,la=(-90,420),ra=(140+14*sin(t*17)*pis,410+7*sin(t*22)*pis),held=pero,lean=.05);desk2(c,700,745,900);sveca(c,1010,745,t)
def sveca(c,x,y,t):soft(c,x,y-90,150,150,(1,.8,.4),.5);obj(c,lambda:c.rectangle(x-14,y-80,28,80),hx("f0e4cc"),LN,5);flame(c,x,y-78,.55,t)
# ================================================================ 8 the wooden god
@sh(T(59),(1.0,1.08,960,540),"f")
def _(c,t,u,d):B(c,"obala");brod(c,1300,760,.8,t);A(c,520,t,ex("calm",look=(.8,-.1),brow=.4),la=(-60,360),ra=(60,360),held=knj);[P(c,x,VK[j],t,ex("laugh" if int(t*3+j)%2 else "grin",look=(.5*(-1)**j,0)),fl=(-1)**j,seed=j,ra=(150,230),held=rog) for j,x in((0,1080),(1,1340),(4,1620))];L("I STAYED.",t,T(59,"stayed"),YL,960,110,130);return DAN()
@sh(T(60),(1.0,1.05,960,540),"w")
def _(c,t,u,d):
    B(c,"obala");k=T(60,"bows");a=T(60,"big");idol(c,1330,GY+10,1.15,t);x=lambda t:(hod(t,T(60)+.4,2.2,250,900),GY);q=dr(t,k,.4);P(c,x,VK[1],t,ex("smile",look=(.8,-.3)),walk=ide(t,T(60)+.4,2.2),lean=.35*sm(q),head=.12*q,la=(-40,320),ra=(110,320),lh="mah",rh="mah",seed=1);q<.4 and hrana(c,x(t)[0]+60,GY-800*.76+300*.76,.8,t);q>=.4 and hrana(c,1120,GY-10,.9,t);brod(c,330,700,.45,t);L("BREAD, MEAT, ONIONS",t,T(60,"bread"),CR,960,110,96,a);L("THE BOSS",t,a+.2,YL,1330,170,110);return DAN()
def hrana(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:smooth(c,[(-80,0),(-70,-50),(-10,-66),(40,-40),(46,0)]),hx("c88a4a"),LN,5,lambda:[tap(c,[(-50+q*26,-46),(-42+q*26,-30),(-46+q*26,-14)],5,hx("7a4a24"),.8) for q in range(3)]);obj(c,lambda:smooth(c,[(20,0),(30,-44),(84,-50),(106,-20),(96,0)]),hx("a8443a"),LN,5);tap(c,[(100,-24),(130,-36),(150,-48)],14,hx("f0e4cc"),1,1,1);[obj(c,lambda:E(c,-30+q*36,-6,19,18),hx("e8d0a8"),LN,4) for q in range(3)];c.restore()
@sh(T(61),(1.3,1.4,1080,500))
def _(c,t,u,d):
    B(c,"obala");idol(c,1350,GY+10,1.25,t);k=T(61,"please");P(c,900,VK[1],t,ex("sad",t,1,look=(.8,-.5)) if t<k else ex("smile",t,1,look=(.8,-.5)),la=(-10,240),ra=(70,240),lh="mah",rh="mah",lean=.10,s=.84,seed=1);hrana(c,1130,GY-10,.9,t);bubble(c,580,210,320,190,810,330,["PLEASE, NO","HAGGLING!"],54,hx("7a3a2a"),dr(t,T(61,"doesn't"),.25));return DAN(1080,520,800)
@sh(T(62),(1.0,1.03,960,560),"w")
def _(c,t,u,d):
    a,b=T(62,"at"),T(62,"and",2);noc=a<t<b;B(c,"stepaN" if noc else "obala");idol(c,1230,GY+10,1.15,t);jede=noc
    if t<a:P(c,840,VK[1],t,ex("grin",look=(.8,-.2)),la=(-40,320),ra=(130,320),lh="mah",rh="mah",seed=1);[hrana(c,960+(j%3)*70,GY-(j//3)*46,.9,t) for j in range(5)];hrana(c,910,620,.9,t)
    elif noc:[pas(c,x,GY+10+j*12,1.05,t+j,f,1,cc) for j,(x,f,cc) in enumerate(((880,1,"6a6470"),(1010,1,"a87c4a"),(1470,-1,"4a4450")))];n_=max(0,5-int((t-a)/(b-a)*6));[hrana(c,1080+(j%3)*50,GY-(j//3)*40,.75,t) for j in range(n_)];L("NOM NOM NOM",t,T(62,"dogs"),CR,960,120,130)
    else:P(c,820,VK[1],t,ex("grin" if int(t*3)%2 else "laugh",look=(.8,.3)),la=(-200,60),ra=(200,40),lh="mah",rh="mah",y=GY-40*abs(sin(t*7)),shad=GY,seed=1)
    return NOC_(1100,700,700) if noc else DAN()
@sh(T(63),(1.4,1.5,900,480))
def _(c,t,u,d):B(c,"obala");idol(c,1300,GY+10,1.25,t);P(c,840,VK[1],t,ex("laugh",t,1,look=(.4,0)),s=.88,la=(-220,40+20*sin(t*9)),ra=(220,40+20*cos(t*9)),lh="mah",rh="mah",y=GY-30*abs(sin(t*8)),shad=GY,seed=1);L("HE LIKED IT!",t,T(63)+.05,YL,960,850,130);return DAN(900,500,800)
@sh(T(64),(1.25,1.35,900,520),"w")
def _(c,t,u,d):
    B(c,"obala");k,e=T(64,"and",1),T(64,"and",2);idol(c,1600,GY+10,.8,t);P(c,1340,VK[1],t,ex("grin",look=(.8,.1)),s=.62,seed=1);pas(c,1480,GY+20,.7,t,-1);A(c,480,t,ex("wow",look=(.8,0),mo=.4*(t<k)) if t<k else ex("flat",look=(0,-.5),mo=0),s=.86,ra=(200,150) if t<k else (90,220) if t>e else (150,440),rh="pok" if t<k else "mah")
    if k<t<e:c.save();c.translate(990,330);q=bk((t-k)/.3);c.scale(q*.72,q*.72);cloud(c,0,0,330);kovceg(c,-80,80,.55,1,0,t);c.save();c.rectangle(20,-150,200,240);c.clip();person(c,(120,400),.55,STAR,t,ex("grin",lid=.35),shad=0,nolegs=1);c.restore();c.restore();[(c.new_path(),E(c,640+j*40,330-j*10,9+j*5,8+j*4),c.set_source_rgb(1,1,1),c.fill()) for j in range(3)]
    return DAN(900,520,800)
# ================================================================ 9 the chief
@sh(T(65),(1.0,1.08,960,540),"f")
def _(c,t,u,d):B(c,"sum");brod(c,1250,730,.62,t,0);svet_sator(c,520,860,.95,"8a7460");[P(c,x,VK[j],t,ex("sad",look=(-.4,.9)),s=.66,head=.16,seed=j,fl=-1 if x>520 else 1) for j,x in((0,900),(1,1100),(2,1320),(3,1540))];return SUM(700,640,700,.86)
@sh(T(66),(1.1,1.2,840,520))
def _(c,t,u,d):B(c,"sum");A(c,620,t,ex("calm",look=(.8,-.1)),la=(-60,360),ra=(60,360),held=knj,s=.82);P(c,1120,VK[3],t,ex("flat",look=(-.8,.1)),s=.92,y=980,fl=-1,seed=3);P(c,1420,VOD,t,ex("worry",look=(-.8,0)),fl=-1);return SUM(840,560,800,.9)
@sh(T(67),(1.6,1.75,760,400))
def _(c,t,u,d):B(c,"sum");A(c,760,t,ex("sad",look=(0,.1),lid=.25,mo=0),s=.94);return SUM(760,440,560,.82)
@sh(T(68),(1.0,1.04,960,560),"f")
def _(c,t,u,d):
    k=T(68,"while");B(c,"sum" if t<k else "noc")
    if t<k:humkica(c,960,900);[P(c,x,VK[j],t,ex("sad",look=(.5 if x<960 else -.5,.9)),s=.70,head=.14,fl=1 if x<960 else -1,seed=j) for j,x in((0,380),(4,610),(1,1310),(3,1550))];return SUM(960,700,800,.9)
    logor(c,960,960,1.5,t);[P(c,x,VK[j],t+j,ex("laugh" if int(t*2+j)%2 else "grin",lid=.5,look=(.4 if x<960 else -.4,0)),fl=1 if x<960 else -1,seed=j,ra=(130,150+60*sin(t*3+j)),held=rog,lean=.06*sin(t*2+j)) for j,x in((0,330),(1,560),(2,1360),(5,1600))];L("10 DAYS",t,T(68,"drink"),CR,960,120,120);return VAT(960,760,900,.4)
def humkica(c,x,y):obj(c,lambda:smooth(c,[(x-260,y),(x-180,y-60),(x,y-86),(x+180,y-60),(x+260,y),(x,y+16)]),hx("5a4636"),hx("221812"),7,lambda:soft(c,x-90,y-10,160,40,hx("2e2218"),.8));stit(c,x,y-110,.6,0)
def devojke(c,t,mir=0,kor=0):
    for j,(x,who) in enumerate(((820,ROB),(1010,DEV),(1200,dict(ROB,col=hx("7a7a8a"),hair=hx("4a3428"))))):P(c,(x+kor*j%2*0,GY),who,t,ex("worry",look=(-.7,.2),mo=0) if j!=1 else ex("sad",look=(-.6,.3),mo=0),s=.70,seed=j+2)
@sh(T(69),(1.05,1.1,960,560),"f")
def _(c,t,u,d):B(c,"vtent");devojke(c,t);P(c,460,BAB,t,ex("flat",look=(.8,0)),s=.74);P(c,240,VK[3],t,ex("flat",look=(.8,0)),seed=3);k=T(69,"who");P(c,1560,VK[4],t,ex("flat",look=(-.8,0),mo=.3 if t>k and talk(69,t) and sin(t*13)>0 else 0),s=.82,fl=-1,seed=4);return TOP(1000,600,700)
@sh(T(70),(1.6,1.9,1010,430))
def _(c,t,u,d):B(c,"vtent");devojke(c,t);return LT((.52,.46,.48),[(1010,500,420,(.50,.40,.28),0)],.42)
@sh(T(71),(1.2,1.0,1010,520,960,560))
def _(c,t,u,d):B(c,"vtent");P(c,960,DEV,t,ex("worry",look=(.6*sin(t*1.4),.2),mo=0),s=.72,seed=3);[P(c,x,dict(ROB,col=cc),t,ex("calm",look=(.8 if x<960 else -.8,.1)),fl=1 if x<960 else -1,s=.74,seed=j) for j,(x,cc) in enumerate(((720,hx("6a5a6a")),(1200,hx("5a6a5a"))))];P(c,1500,BAB,t,ex("flat",look=(-.8,0)),fl=-1,s=.78);return LT((.58,.50,.50),[(960,560,520,(.42,.32,.20),0)],.40)
@sh(T(72),(1.0,1.06,960,560),"f")
def _(c,t,u,d):B(c,"noc");logor(c,1330,960,1.2,t);P(c,960,DEV,t,ex("smile",t,1,lid=.4,look=(.2,-.4)) if t<T(72,"she",1) else ex("smile",lid=.3),s=.76,ra=(170,200+30*sin(t*2.4)),rh="mah",held=None if t<T(72,"she",1) else rog,la=(-170,300),lh="mah",lean=.05*sin(t*2.2),seed=3);[P(c,x,VK[j],t,ex("smile",look=(.8 if x<960 else -.8,0)),fl=1 if x<960 else -1,seed=j,s=.74) for j,x in((0,480),(1,1640))];return VAT(1200,760,900,.3)
@sh(T(72,"and"),(1.4,1.55,1240,440))
def _(c,t,u,d):B(c,"noc");P(c,1330,DEV,t,ex("smile",look=(.3,.2),smile=.3,sho=.15),s=.80,seed=3);A(c,700,t,ex("sad",look=(.9,.1),mo=0),s=.86);return VAT(1300,560,620,0)
# ================================================================ 10 the ship
def lomaca(c,x,y,s,t,senka_=1):
    """the ship on land on birch posts with wood under it"""
    for j in range(9):obj(c,lambda:(c.save(),c.translate(x-360*s+j*90*s,y-20*s-(j%2)*26*s),c.rotate((-1)**j*.12),c.rectangle(-90*s,-15*s,180*s,30*s),c.restore()),hx("7a5234"),hx("2a180e"),4)
    [breza2(c,x+q*s,y,150*s) for q in(-380,-130,130,380)];brod(c,x,y-150*s,s*.92,0,0,1)
def breza2(c,x,y,h):obj(c,lambda:c.rectangle(x-13,y-h,26,h),hx("e4dccc"),hx("3a3430"),4,lambda:[tap(c,[(x-10,y-14-q*30),(x-1,y-12-q*30),(x+6,y-15-q*30)],5,hx("4a4440"),.8) for q in range(int(h/30))])
@sh(T(73),(1.0,1.05,960,560),"f")
def _(c,t,u,d):
    B(c,"sum");k=T(73,"they",1);q=sm(dr(t,T(73)+.3,2.6))
    brod(c,1100-150*q,850-60*q,.80,0,0,1,1,-.05*(1-q));[P(c,(330+j*150-90*q,GY+20),VK[j],t+j*.3,ex("angry",look=(-.6,.2),mo=.2),fl=-1,s=.66,walk=.7 if q<1 else 0,ra=(-190,300),la=(-220,300),rh="drz",lh="drz",lean=-.22,seed=j) for j in range(3)];tap(c,[(250-90*q,740),(480-110*q,700),(640-150*q,560-60*q)],12,hx("3a2a1c"),1,1,1);tap(c,[(250-90*q,740),(480-110*q,700),(640-150*q,560-60*q)],7,hx("c8a878"),1,1,1);return SUM(960,620,900,.92)
@sh(T(73,"and",0),(1.15,1.3,960,470))
def _(c,t,u,d):
    B(c,"sum");lomaca(c,960,960,1.05,t);person(c,(960,1010),.60,dict(VK[4],beard=hx("c8c0b8"),hair=hx("c8c0b8"),must=hx("c8c0b8"),skin=hx("d8ccc0"),mantle=hx("7a3a6a"),clk=430,hat="krzno",pletenice=0,hcol=hx("c8a040"),krzcol=hx("5a4030")),t,ex("sleep",mo=0),shad=0,nolegs=1,blink=False);c.save();c.rectangle(0,745,1920,300);c.clip();c.new_path();lomaca(c,960,960,1.05,t);c.restore();return SUM(960,520,650,.92)
@sh(T(74),(1.0,1.03,960,540))
def _(c,t,u,d):
    B(c,"sum");a,b,e=T(74,"bread"),T(74,"sword"),T(74,"dog");wood(c,200,760,1520,60,hx("8a5a34"),0,3);c.rectangle(200,760,1520,60);c.set_source_rgb(*LN);c.set_line_width(7);c.stroke();t>a and hrana(c,480,758,1.5*bk((t-a)/.3),t)
    if t>b:c.save();c.translate(860,728);c.rotate(1.47);c.scale(1.15,1.15);mac(c,0,100,0,0);c.restore()
    t>e and pas(c,1430,762,1.25,0,-1);return SUM(960,640,900,.86)
@sh(T(75),(1.25,1.7,960,420),"f")
def _(c,t,u,d):B(c,"noc");k=T(75,"angel");P(c,960,BAB,t,ex("flat",look=(0,0),brow=-.2),s=.92);L("THE ANGEL OF DEATH",t,k,CR,960,800,96);return VAT(960,520,620,0)
@sh(T(76),(1.0,1.08,960,540),"f")
def _(c,t,u,d):B(c,"sum");vrata_(c,1000,950,1.25);A(c,370,t,ex("worry",look=(.9,-.1),mo=0),s=.70);[P(c,x,VK[j],t,ex("flat",look=(-.6,.2)),fl=-1,s=.70,seed=j) for j,x in((0,1400),(2,1600))];return SUM(1000,560,800,.92)
def digni(c,t,t0,F,q=None,s=.60):
    """lifted over the door"""
    q=(sm(dr(t,t0-.1,.8)) if q is None else q);vrata_(c,960,950,1.25);y=GY-70-330*q
    [P(c,(x,GY+10),VK[j],t,ex("flat",look=(.4*f,-.9)),fl=f,s=.70,la=(40,-60),ra=(170,-90),lh="mah",rh="mah",seed=j) for j,(x,f) in enumerate(((700,1),(1220,-1)))];person(c,(960,y+80),s,DEV,t,F,shad=0,seed=3,la=(-60,380),ra=(70,380));return y
@sh(T(76,"and"),(1.05,1.15,960,460))
def _(c,t,u,d):B(c,"sum");digni(c,t,T(76,"lift"),ex("worry",look=(0,-.3),mo=0));return SUM(960,420,700,.92)
def videla(c,t,u,who,i,boja):
    B(c,"sum");soft(c,960,330,900*sm(u/1.4)+1,420*sm(u/1.4)+1,boja,.85)
    for j,(x,p,s) in enumerate(who):
        c.push_group();person(c,(x,760),s,p,t,ex("smile",look=(.3 if x<960 else -.3,.4)),shad=0,fl=1 if x<960 else -1,seed=j+2,nolegs=1);c.pop_group_to_source();c.paint_with_alpha(.80*sm((u-.25-.12*j)/.9))
    person(c,(960,1290),.92,DEV,t,ex("wow",t,talk(i,t) and t>w(i,"i",0)-.05,look=(0,-.9),mo=.1),shad=0,seed=3);return SUM(960,420,900,.95)
@sh(T(77),(1.0,1.08,960,500),"f")
def _(c,t,u,d):return videla(c,t,u,((640,dict(VOD,hat="short",pletenice=0,beard=hx("8a6a4a"),must=hx("8a6a4a"),hair=hx("8a6a4a"),skin=S3,col=hx("d8d0c0")),.52),(1280,dict(ROB,col=hx("d8c8b8"),hat="coif",hcol=hx("f0e8dc")),.50)),77,(1,.90,.70))
@sh(T(78),(1.0,1.08,960,500),"f")
def _(c,t,u,d):return videla(c,t,u,[(300+j*265,dict(ROB,col=hx(("d8c8b8","c8d0d8","d8d0c0","d0c0c8","c8d8c8","d8c8a8")[j]),hair=hx(("8a6a4a","c8a060","a8a09a","6a4a34","d8b070","8a5a34")[j])),.44+.05*(j%2)) for j in range(6)],78,(1,.92,.76))
@sh(T(79),(1.0,1.12,960,480),"f")
def _(c,t,u,d):
    g=sm(u/2.2);B(c,"sum");c.push_group();B(c,"stepa");c.pop_group_to_source();c.paint_with_alpha(.85*g);soft(c,960,330,900,460,(.95,1,.75),.55*g);person(c,(960,1290),.92,DEV,t,ex("smile",t,talk(79,t) and t>w(79,"i",0)-.05,look=(0,-.8),smile=.3+.3*g),shad=0,seed=3);l=lambda a,b:a+(b-a)*g;return LT((l(.74,.9),l(.67,.92),l(.76,.84)),[(960,420,900,(.24,.20,.10),0)],.30)
@sh(T(80),(1.35,1.45,960,470),"f")
def _(c,t,u,d):
    B(c,"noc");k=T(80,"gives");q=sm(dr(t,k,.6));P(c,820,DEV,t,ex("calm",look=(.6,.4),mo=0),s=.82,la=(-30,320),ra=ap((60,310),(230,310),q),rh="mah",lh="mah",seed=3);P(c,1200,BAB,t,ex("flat",look=(-.7,.3)),s=.84,fl=-1)
    x,y=(870+140*q,950-800*.82+300*.82);[(c.new_path(),c.save(),c.translate(x+m*22,y),c.scale(1,.55),c.arc(0,0,26,0,2*pi),c.restore(),c.set_source_rgb(*hx("4a3010")),c.set_line_width(11),c.stroke_preserve(),c.set_source_rgb(*hx("e8c860")),c.set_line_width(6),c.stroke()) for m in(0,1)];return VAT(960,560,640,0)
@sh(T(80,"and"),(1.0,1.1,1000,560))
def _(c,t,u,d):B(c,"noc");lomaca(c,1260,950,.86,t);x=lambda t:(420+130*(t-T(80,"and")),GY-20*0);P(c,x,DEV,t,ex("calm",look=(.8,-.2),mo=0),walk=.6,s=.62,seed=3,sp=.7);return VAT(1100,560,900,0)
@sh(T(81),(1.0,1.12,960,540))
def _(c,t,u,d):
    B(c,"noc")
    for j,x in enumerate((250,560,870,1180,1490,1760)):q=abs(sin(t*6.2+.25*(j%2)));P(c,x,VK[j],t,ex("shout",look=(0,0),mo=.5),s=.80,seed=j,ra=(40,300-60*q),rh="drz",held=mac if 0 else None);stit(c,x-6,950-800*.80+360*.80,.92,j);limb(c,[(x+90,540),(x+110,600-40*q),(x+30,640-50*q)],34,VK[j]["col"],LN)
    return VAT(960,620,900,0)
@sh(T(82),(1.8,2.15,760,390),"f")
def _(c,t,u,d):B(c,"noc");A(c,760,t,ex("shock",look=(0,.2),mo=0,lid=.12),s=.94,blink=False);return LT((.42,.36,.42),[(760,440,430,(.44,.28,.16),0)],.46)
# ================================================================ 11 the fire
@sh(T(83),(1.0,1.05,960,540),"f")
def _(c,t,u,d):BT[0]=t;B(c,"noc");lomaca(c,1330,950,.86,t);x=lambda t:(360+110*(t-T(83)),GY);P(c,x,VK[4],t,ex("flat",look=(-.8,0),mo=0),fl=-1,walk=.8,ra=(-190,230),la=(210,200),heldl=baklja,s=.76,seed=4);return VAT(x(t)[0]+130,480,700,.3)
@sh(T(83,"and",1),(1.0,1.0,960,540))
def _(c,t,u,d):
    BT[0]=t;B(c,"noc");k=T(83,"wind");lomaca(c,1100,950,.95,t)
    for j in range(5):
        h=cl((t-T(83,"and",1)-.18*j)/.6);x0=(150,330,520,1750,1600)[j];X=x0+(1100+(j-2)*120-x0)*h;Y=620-420*sin(pi*h)+190*h
        if 0<h<1:c.save();c.translate(X,Y);c.rotate(h*9*(1 if x0<900 else -1));baklja(c,0,0,0,0);c.restore()
        if h>=1:vatra(c,1100+(j-2)*120,900,.7+.9*sm((t-k+1)/2),t+j,3)
    return VAT(1100,700,900,.35)
@sh(T(83,"and",2),(1.0,1.12,960,520))
def _(c,t,u,d):pozar(c,t,sm(u/2.2),1);return VAT(960,620,1200,.75)
def pozar(c,t,g,vet=0,x=960):
    B(c,"noc");lomaca(c,x,950,1.0,t);n_=9
    for j in range(n_):q=(j-(n_-1)/2);c.save();c.translate(x+q*110,900-60*(j%2)-120*(j%3==1));c.transform(C.Matrix(1,0,-.38*vet*(.6+.4*sin(t*5+j)),1,0,0));vatra(c,0,0,(1.1+1.7*g)*(1.25-.12*abs(q)),t+j,3);c.restore()
    r_=random.Random(5)
    for j in range(60):h=(t*(.35+.5*r_.random())+r_.random())%1;X=x+(r_.random()-.5)*900+420*vet*h+30*sin(t*4+j);c.new_path();E(c,X,880-900*h,3+4*r_.random(),3+3*r_.random());c.set_source_rgba(1,.75,.3,(1-h)*g);c.fill()
@sh(T(84),(1.2,1.35,800,500),"f")
def _(c,t,u,d):B(c,"noc");A(c,760,t,ex("sad",look=(.8,-.1),mo=0),la=(-60,360),ra=(60,360),held=lambda c,x,y,a,b:prazna(c,x,y),s=.86);iskre(c,t);return VAT(1300,560,1100,0)
def prazna(c,x,y):c.save();c.translate(x,y-46);c.rotate(-.1);obj(c,lambda:(path(c,[(-110,-50),(-60,-76,-20,-66,0,-46),(20,-66,60,-76,110,-50),(110,46),(60,24,20,30,0,50),(-20,30,-60,24,-110,46)]),c.close_path()),hx("f6ecd0"),hx("4a3020"),6,lambda:soft(c,0,0,18,70,hx("b89a6a"),.8));c.restore()
def iskre(c,t):
    r_=random.Random(7)
    for j in range(40):h=(t*(.2+.3*r_.random())+r_.random())%1;c.new_path();E(c,1900-2000*h*(.4+.6*r_.random()),900-800*r_.random()-160*h,3,3);c.set_source_rgba(1,.72,.3,.8*(1-h));c.fill()
def dvojica(c,t,F1,F2,F3,**k):
    B(c,"noc");iskre(c,t);P(c,1100,VK[1],t,F2,s=1.0,y=1010,fl=-1,seed=1,**k);A(c,700,t,F1,s=.80);P(c,390,VOD,t,F3,s=.76)
@sh(T(85),(1.05,1.12,820,520))
def _(c,t,u,d):dvojica(c,t,ex("calm",look=(.9,-.3),mo=0),ex("flat",t,t<T(85,"and"),look=(-.8,.2)),ex("worry",look=(.8,0)));return VAT(1500,600,1200,0)
@sh(T(86),(1.6,1.7,470,440))
def _(c,t,u,d):dvojica(c,t,ex("calm",look=(-.8,0)),ex("smug",look=(-.8,.2)),ex("worry",t,talk(86,t),look=(.7,0)));return VAT(900,560,900,0)
@sh(T(87),(1.8,1.8,700,400))
def _(c,t,u,d):dvojica(c,t,ex("wow",look=(-.5,0),mo=.3 if talk(87,t) else .1),ex("smug",look=(-.8,.2)),ex("worry",look=(.7,0)),);return VAT(900,560,900,0)
@sh(T(88),(1.25,1.3,560,500))
def _(c,t,u,d):dvojica(c,t,ex("worry",look=(-.7,0),mo=0),ex("flat",look=(-.8,.2)),ex("calm",t,1,look=(.8,0)));return VAT(900,560,900,0)
@sh(T(88,"and"),(1.0,1.1,960,560))
def _(c,t,u,d):
    B(c,"sum");k=T(88,"worms");c.rectangle(-100,700,2200,500);c.set_source_rgb(*hx("5a4030"));c.fill();[soft(c,random.Random(j).random()*1920,720+random.Random(j+9).random()*360,60,24,hx("3a281c"),.7) for j in range(30)];tap(c,[(-100,700),(960,706),(2100,700)],16,hx("5a6a3a"),1,1,1);c.rectangle(640,700,640,300);c.set_source_rgb(*hx("2a1c14"));c.fill();obj(c,lambda:c.rectangle(720,860,480,100),hx("e4dccb"),LN,7,lambda:soft(c,900,940,260,30,hx("a89c88"),.8))
    [crv(c,680+j*150,800+40*sin(j*2),t+j,(t-k+.3)/.3) for j in range(4)];return SUM(960,640,900,1.)
def crv(c,x,y,t,q):
    if q>0:s=bk(q);P_=[(x+m*12*s,y+10*sin(t*6+m*.7)*s) for m in range(9)];tap(c,P_,24*s,hx("4a1e24"),1,.8,.8);tap(c,P_,15*s,hx("e08a90"),1,.8,.8);c.new_path();E(c,P_[-1][0],P_[-1][1]-3,3,4);c.set_source_rgb(.1,.05,.1);c.fill()
@sh(T(89),(1.6,1.75,1090,380),"w")
def _(c,t,u,d):dvojica(c,t,ex("calm",look=(.8,0)),ex("smile",t,1,look=(-.6,0),smile=.3),ex("calm"));return VAT(1300,520,900,0)
@sh(T(90),(1.0,1.06,960,540))
def _(c,t,u,d):pozar(c,t,1,1.0,1250);P(c,600,VK[1],t,ex("laugh",look=(.8,-.5)),s=.80,ra=(200,60),rh="pok",seed=1);A(c,300,t,ex("wow",look=(.9,-.4),mo=0),s=.66);return VAT(1100,600,1200,.6)
@sh(T(91),(1.12,1.0,960,560),"f")
def _(c,t,u,d):
    B(c,"noc");obj(c,lambda:smooth(c,[(500,930),(660,880),(960,862),(1260,880),(1420,930),(960,956)]),hx("2a2428"),hx("0e0c10"),6);[soft(c,560+random.Random(j).random()*800,890+random.Random(j+3).random()*40,26+8*sin(t*3+j),12,(1,.42,.12),.7+.3*sin(t*2+j)) for j in range(16)];[soft(c,700+j*90+20*sin(t+j),760-70*j%200-60*((t*.2+j*.2)%1),70,60,hx("6a6470"),.32) for j in range(6)];A(c,330,t,ex("sad",look=(.8,.6),mo=0),s=.62);return LT((.46,.40,.52),[(960,880,600,(.40,.20,.08),0)],.42)
@sh(T(92),(1.0,1.05,960,560),"f")
def _(c,t,u,d):B(c,"sum");humka(c,1100,930,1.35);[P(c,x,VK[j],t,ex("sad",look=(.6 if x<1100 else -.6,.5),mo=0),s=.62,fl=1 if x<1100 else -1,seed=j) for j,x in((0,430),(4,560),(2,1700))];return SUM(1100,520,900,1.)
@sh(T(93),(1.05,1.0,900,540))
def _(c,t,u,d):B(c,"sum");humka(c,1220,930,1.35);k=T(93,"nobody",1);A(c,560,t,ex("sad",look=(.5,.2) if t<k else (0,.8),lid=.2 if t<k else .4,mo=0),s=.80,la=(-50,370),ra=(50,370));return SUM(800,560,800,.95-.12*cl(u/d))
# ================================================================ 12 the book
@sh(T(94),(1.0,1.1,900,560),"f")
def _(c,t,u,d):pisanje(c,t,ex("calm",look=(0,-.2)) if t<T(94,"and") else ex("smile",look=(.2,.1),smile=.3),0);return TOP(760,560,650,.25)
@sh(T(94,"i'd"),(1.0,1.0,960,540))
def _(c,t,u,d):
    B(c,"obala");k=T(94,"and");A(c,620,t,ex("calm",look=(.9,-.1)),s=.80);P(c,1290,VK[1],t,ex("calm",look=(-.9,.1)),s=.90,y=970,fl=-1,seed=1);q1,q2=dr(t,T(94,"wild"),.25),dr(t,k,.25)
    q1>0 and bubble(c,290,200,440,130,540,300,["WILD PEOPLE"],60,hx("7a3a2a"),q1);q2>0 and bubble(c,1660,200,440,130,1400,280,["WILD PEOPLE"],60,hx("7a3a2a"),q2);return DAN()
@sh(T(95),(1.0,1.0,960,540),"w")
def _(c,t,u,d):
    B(c,"perg");W_=[T(95,"faces"),T(95,"silver"),T(95,"door"),T(95,"bowl")];c.save();c.translate(960,560);obj(c,lambda:(path(c,[(-760,-380),(-420,-460,-160,-430,0,-350),(160,-430,420,-460,760,-380),(760,380),(420,310,160,330,0,420),(-160,330,-420,310,-760,380)]),c.close_path()),hx("fbf4de"),LN,9,lambda:soft(c,0,0,60,460,hx("c8a878"),.7));c.restore()
    q=[bk((t-z)/.3) if t>z else 0 for z in W_]
    if q[0]:c.save();c.rectangle(300,200,520,270);c.clip();person(c,(480,860),.80*q[0],VK[0],1,ex("grin"),shad=0,nolegs=1,blink=False);person(c,(690,860),.80*q[0],VK[1],1,ex("smug"),shad=0,nolegs=1,blink=False);c.restore()
    if q[1]:[coin_(c,390+j*95,640+20*(j%2),2.0*q[1],0,j,1) for j in range(4)]
    if q[2]:vrata_(c,1360,560,.60*q[2])
    if q[3]:zdela(c,1360,700,1.0*q[3],t,1)
    if t<W_[0]:[tap(c,[(280,260+j*60),(280+260*cl(u*2-j*.3),258+j*60),(280+520*cl(u*2-j*.3),262+j*60)],9,hx("6a5444"),.8,1,1) for j in range(6)]
    return DAN(960,540,1300)
@sh(T(96),(1.0,1.05,960,540),"f")
def _(c,t,u,d):
    B(c,"perg");k=T(96,"little")
    for j in range(9):q=sm(dr(t,k-.6+.05*j,.7));a=j*2*pi/9;x=960+520*q*cos(a)*(1+.1*(j%3));y=520+290*q*sin(a);c.save();c.translate(x,y);c.rotate(q*(j-4)*.3+.05*sin(t+j));obj(c,lambda:(path(c,[(-80,-60),(-20,-70),(70,-56),(84,10),(60,66),(-30,58),(-86,40)]),c.close_path()),hx("f8ecca"),LN,6,lambda:[tap(c,[(-60,-36+m*22),(0,-38+m*22),(54-(m%2)*30,-34+m*22)],5,hx("6a5444"),.8,1,1) for m in range(4)]);c.restore()
    L("LOST.",t,T(96,"lost"),RED,960,520,170);return DAN(960,540,1300)
@sh(T(96,"until"),(1.0,1.2,960,540),"f")
def _(c,t,u,d):
    B(c,"bibl");k=T(96,"opened");x=lambda t:(hod(t,T(96,"until"),1.5,300,820),GY);P(c,x,IRA,t,ex("calm",look=(.8,.1)) if t<k else ex("wow",look=(.4,.6)),walk=ide(t,T(96,"until"),1.5),s=.84,la=(-60,360) if t>k else None,ra=(60,360) if t>k else None,held=knj if t>k else None);desk2(c,1420,770,560);[obj(c,lambda:c.rectangle(1240+j*12,730-j*30,320-j*20,28),hx(("8a3a2e","c8b088","5a6a3e","b8863a")[j]),LN,5) for j in range(4)];puff(c,x(t)[0]+60,560,t-k,260,12,hx("d8c8a8"),2,.8);L("IRAN, 1923",t,T(96,"library"),CR,960,110,110);return TOP(900,540,900)
@sh(T(96,"and",2),(1.5,1.65,960,440))
def _(c,t,u,d):
    B(c,"perg");c.save();c.translate(960,560);obj(c,lambda:c.rectangle(-560,-430,1120,900),hx("fbf4de"),LN,10);[tap(c,[(-520,-380+j*56),(-420,-384+j*56),(-300,-380+j*56)],8,hx("8a7460"),.7,1,1) for j in range(13)];c.restore();c.save();c.rectangle(700,150,760,640);c.clip();A(c,1060,t,ex("shout",t,1,look=(0,0),lid=.1),s=.86,ra=(190,140+30*sin(t*9)),rh="pok");c.restore();return DAN(960,480,800)
@sh(T(97),(1.0,1.05,960,540),"f")
def _(c,t,u,d):B(c,"zimaN");c.save();c.translate(-60*u,0);jahanje(c,1000,GY,1.0,AH,t,ex("calm",look=(.8,0)));c.restore();sneg(c,t,.8);L("THE END?",t,T(97,"nobody"),CR,960,130,130);return NOC_(960,640,800)
@sh(T(98),(1.0,1.08,960,540),"f")
def _(c,t,u,d):B(c,"noc");pozar(c,t,.7,.4,1330) ;A(c,480,t,ex("calm",look=(.8,.2),mo=0),la=(-60,360),ra=(80+8*sin(t*15),340+5*sin(t*19)),held=lambda c,x,y,a,b:(knj(c,x-60,y+20,0,0),pero(c,x,y,0,0)),s=.84);k=T(98,"i'm");L("1 WITNESS.",t,T(98,"only"),YL,1330,150,140);L("1 PEN.",t,T(98,"pen",0,-.2),YL,1330,300,130);return VAT(1100,600,1100,.4)
@sh(T(99),(1.2,1.0,960,560,960,560),"w")
def _(c,t,u,d):B(c,"vtent");sator(c,t,6,lambda j:ex("grin",look=(-.3,.5)));zdela(c,960,790,1.4,t,1);A(c,210,t,ex("flat",look=(.9,.3)));return TOP(960,700)
@sh(T(100),(1.35,1.5,800,480))
def _(c,t,u,d):
    B(c,"vtent");BT[0]=t;k=T(100,"too",0,-.05);P(c,1290,VK[0],t,ex("grin",look=(-.8,.1),mo=.5),s=.88,fl=-1,seed=0,la=(20,300),ra=(230,290),lh="mah",rh="mah");zdela(c,1040,620,.85,t,1);A(c,660,t,ex("flat",look=(0,0),mo=.25 if talk(100,t) and sin(t*13)>0 else 0) if t<k+.5 else ex("smug",look=(0,0),lid=.4),s=.88,head=.04*sin(t*2));lik.pil=0;return TOP(860,540,700)
@sh(T(101),(1.0,1.04,960,560),"w")
def _(c,t,u,d):
    B(c,"vtent");k=T(101,"and",1);q=dr(t,k,.25);[P(c,x,VK[j],t,ex("grin",look=(-.7,.1)) if t<k else ex("sad",look=(-.8,.3)),s=.80,seed=j,fl=-1) for j,x in((0,1330),(2,1560),(3,1770))]
    A(c,560,t,ex("smile",t,talk(101,t),look=(.1,0)) if t<k else ex("smug",t,talk(101,t),look=(.5,0)),s=.88,la=ap((-120,430),(-86,372),q),ra=ap((190,170+12*sin(t*6)),(122,366),q),lh="mah",rh="mah")
    if q>0:zdela(c,576,574+60*(1-bk(q)),.62*bk(q),t,0,0)
    W3=(T(101,"like"),T(101,"share"),T(101,"subscribe"));lik.TX.append((lambda c,tt:lss(c,t,W3,k+.15,960,840,.95,0),0,0,0,t,0,0,0));return TOP(860,560,900)
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S]
import lik3
for j,q in enumerate(S):
    if q[3]=="w":WHIP.add(j)
    if q[3]=="f":FADE.add(j)
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);x0,y0=m[2],m[3];x1,y1=(m[4],m[5]) if len(m)>4 else (x0,y0);z=m[0]+(m[1]-m[0])*s;j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return z,x0+(x1-x0)*s,y0+(y1-y0)*s,.0,j[0],j[1]
UD=[(T(4,"number",0,.12),14),(T(11,"have"),10),(T(17,"brick"),10),(T(27,"slap",0,-.05),24),(T(36,"about",0,.1),12),(T(51,"cold"),26),(T(55)+.1,10)]
def scene(c,i,t):
    r_=FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i]);return r_ if isinstance(r_,dict) else TOP()
if __name__=="__main__":
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP],F=[SHT[j] for j in FADE]),open("ev.json","w"));go(scene,SHT,cam)
