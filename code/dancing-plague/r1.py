"""the shots, part 1: tools, chapters 1-5"""
from stvari import *
from lss import lss
TXT=json.load(open("txt.json"));lik.setup(TXT);M=lik.G.M;lik.G.END=END=json.load(open("kraj.json"));CH=lik.G.CH
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    e_=[m["e"] for m in M if m["s"]-.1<=CH[q][0]<m["e"]+.01];CH[q][1]=min(CH[q][1],(e_[0] if e_ else 1e9)+.22)
S=[]
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
Z_=lambda i:M[i]["e"]
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
L=lambda s,t,t0,col=YL,x=960,y=130,z=130,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
hod=lambda t,t0,d,x0,x1:x0+(x1-x0)*cl((t-t0)/d)
ide=lambda t,t0,d:1. if t0<t<t0+d else 0.
talk=lambda i,t:M[i]["s"]<=t<=M[i]["e"]
BG=dict(ulD=lambda x=960:DAN(x),ulJ=lambda x=960:JUT(x),ulV=lambda x=960:VEC_(x),ulN=lambda x=960:NOC(x))
def pad(c,x,y,q,f,smer=1):
    """somebody who falls over: q 0 = stands, 1 = lies on the ground"""
    c.save();c.translate(x,y-30*q);c.rotate(smer*1.50*q);f(c);c.restore()
def zzz(c,x,y,t):
    for j in range(3):q=(t*.5+j/3)%1;txt(c,"Z",x+70*q+14*sin(q*6),y-130*q,34+36*q,(1,1,1),.2+.8*sin(pi*q))
def prah(c,x,y,t,s=1,bt=BT):
    for j in range(2):puff(c,x+(-1)**int(t/bt+j)*50*s,y,(t+j*bt/2)%bt,70*s,6,(.86,.80,.70),int(t/bt)+j,.38)
def stope(c,t,a,b,who=HANS,bg="trgD",x=960,s=1.25,dx=(0,0),hem=None,krv=0,red=0,y=900,pod="stone",dy=(0,0)):
    """close-up of two feet. a,b = how far up the toes are (back foot, front foot)"""
    c.save();c.translate(-1050,-760);c.scale(1.9,1.9);B(c,bg);c.restore()
    if pod=="wood":
        k=hx("d8a468");c.rectangle(-100,760,2200,500);c.set_source_rgb(*k);c.fill();[tap(c,[(960+(q-960)*.8,762),(960+(q-960)*1.7,1200)],8,shc(k,.55),.8,1,1) for q in range(-700,2700,190)];c.rectangle(-100,752,2200,16);c.set_source_rgb(*shc(k,.5));c.fill()
    for j,(X,Y,q) in enumerate(((x-190+dx[0],y-46+dy[0],a),(x+150+dx[1],y+dy[1],b))):
        soft(c,X+60,(y-46 if j==0 else y)+6,260*s*.8,26,(.1,.06,.12),.55);cip(c,X,Y,s,q,hx("d8302a") if red else who["boot"],who["leg"] if not hem else S3,krst=red,mrlje=krv*(2+j))
    if hem:
        k=hem;obj(c,lambda:(path(c,[(x-560,-120),(x-620,200,x-600,330,x-580,392),(x-480,440,x-400,380,x-300,420),(x-180,452,x-80,384,x+20,424),(x+140,452,x+260,386,x+360,420),(x+460,440,x+560,390,x+600,380),(x+620,200,x+560,0,x+540,-120)]),c.close_path()),k,lin(k),9,lambda:([tap(c,[(x+q*.9,-100),(x+q,160),(x+q*1.06,410)],26,shc(k,.5),.7,0,1) for q in(-420,-210,10,230,430)],soft(c,x-520,150,120,300,shc(k,.5),.8)))
def ST(c,t,k="trgD",n=17,ples=1,seed=1):B(c,k);gomila(c,t,(742,),n=n,s=.30,ples=ples,seed=seed);bina(c,850,260)
def red(c,t,Q,s=.64,y=832,F=None,bt=None):[igra(c,x,NAR[j],t,F(j) if F else None,v=v,s=s,y=y,seed=j+1,bt=bt) for x,j,v in Q]
# ================================================================ 1 the neighbour
def trof(c,x,t,s=.84,F=None,v=0,bt=.46,y=GY,**k):prah(c,x,y,t,s,bt);igra(c,x,TROF,t,F or ex("worry",look=(.2*sin(t*3),-.2),mo=.25+.15*sin(t*5),lid=.35),v=v,s=s,y=y,seed=1,bt=bt,**k)
@sh(0,(1.0,1.06,980,620))
def _(c,t,u,d):
    B(c,"ulJ");P(c,300,HANS,t,ex("shock",look=(.9,0),mo=.15),seed=3);P(c,1640,MUZT,t,ex("worry",look=(.9,0)),fl=-1,la=(-30,300),ra=(50,300),lh="mah",rh="mah",seed=4);P(c,520,NAR[5],t,ex("wow",look=(.9,0),mo=.1),s=.70,y=900,seed=5);P(c,1420,NAR[2],t,ex("worry",look=(.9,.1)),s=.70,y=900,fl=-1,seed=6)
    trof(c,980,t,s=.72);L("1518",t,T(0,"1518")-.05,YL,960,92,140,T(0,"and"));L("DAY 4",t,T(0,"four")-.05,RED,960,92,140);return JUT(980)
@sh(T(1),(1.25,1.32,960,520),"w")
def _(c,t,u,d):
    B(c,"ulJ");trof(c,960,t,v=2);L("NO MUSIC",t,T(1,"music"),YL,420,330,110,T(1,"party"));L("NO PARTY",t,T(1,"party"),YL,420,330,110,T(1,"she"));return JUT()
@sh(T(1,"she"),(1.7,2.0,960,330))
def _(c,t,u,d):B(c,"ulJ");trof(c,960,t,v=3,F=ex("flat",look=(0,0),mo=.18,lid=.45),amp=.7);znoj(c,905,255,t,1.);return JUT(960,400,700)
@sh(T(2),(1.15,1.22,700,520),"w")
def _(c,t,u,d):
    B(c,"ulD");k=T(2,"carpenter");P(c,640,HANS,t,ex("smile",look=(0,0)) if t<k else ex("smug",look=(.5,0)),s=.88,ra=ap((150,440),(206,170),sk(t,k-.1,.3,.1,.1)),rh="drz",held=drz_(lambda c,x,y:cekic(c,x,y-10,.25,1.0)),seed=3);L("HANS",t,T(2,"hans"),YL,1400,330,170);L("CARPENTER",t,k,hx("a8dcea"),1400,470,90);return DAN(640)
@sh(T(2,"and"),(1.0,1.05,960,560))
def _(c,t,u,d):
    B(c,"ulD");P(c,330,HANS,t,ex("worry",look=(.9,0),mo=0),seed=3,ra=(150,440));trof(c,1560,t,s=.76,v=1,amp=.8);L("YOU",t,T(2,"you",2,-.05),YL,330,160,90);L("HER",t,T(2,"frau"),RED,1590,140,90);return DAN()
@sh(T(3),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    B(c,"ulD");k=T(3,"started");a=T(3,"walked");x=lambda u_:(hod(u_,a-.2,k-a,240,900),GY)
    P(c,1560,NAR[4],t,ex("smile",look=(.8,0)) if t<k else ex("shock",look=(.9,0),mo=.1),fl=-1,seed=3)
    if t<k:P(c,x,TROF,t,ex("calm",look=(.8,0)),walk=ide(t,a-.2,k-a),seed=1)
    else:trof(c,900,t,s=.76,F=ex("shock",look=(0,.8),mo=.2) if t<k+.8 else None,v=0)
    L("WEDNESDAY",t,T(3,"wednesday"),YL,960,130,120,k);return DAN(900)
@sh(T(3,"her",1),(1.15,1.2,960,580))
def _(c,t,u,d):
    B(c,"ulD");k=T(3,"she",1,-.05);trof(c,1120,t,s=.80,v=2);P(c,680,MUZT,t,ex("shout",t,1,look=(.9,-.2),frown=0,sho=.5) if t<k else ex("sad",look=(.6,.5)),s=.80,y=1080,sit=0,ra=(50,290+12*sin(t*9)),la=(-30,290+12*sin(t*9)),lh="mah",rh="mah",seed=4,nolegs=0);L("PLEASE STOP!",t,T(3,"begged"),YL,480,150,100,k);L("NO.",t,k+.1,RED,1560,300,150);return DAN()
@sh(T(4),(1.1,1.16,960,620),"w")
def _(c,t,u,d):
    B(c,"ulV");k=T(4,"collapsed",0,-.05);a=T(4,"woke",0,-.05);q=sk(t,k,.28,.10,.06)*(t<a)+(1-sm(dr(t,a,.18)))*(t>=a)
    if q<.02 and t>a:trof(c,760+120*cl(t-a),t,s=.84,v=0,F=ex("sleep",mo=.3) if t<T(4,"and") else None)
    else:puff(c,1100,GY,t-k-.22,260,10,(.86,.80,.70),2,.6);pad(c,800,GY,cl(q),lambda c:P(c,0,TROF,t,(ex("worry",lid=.6) if t<k else ex("sleep",mo=.15) if t<a-.2 else ex("shock",mo=.2)),s=.84,y=0,seed=1,la=(-150,300),ra=(150,300),lh="mah",rh="mah",shad=0,blink=False))
    k+.4<t<a and zzz(c,1540,700,t)
    return VEC_(900)
@sh(T(5),(1.0,1.1,960,640),"w")
def _(c,t,u,d):b=.46;f=lambda o:max(0,sin(pi*(t/b+o)));stope(c,t,.9*f(0),.9*f(1),TROF,"ulJ",hem=TROF["col"],krv=1,dy=(-70*f(0),-70*f(1)),dx=(30*sin(pi*t/b*.5),-30*sin(pi*t/b*.5)));prah(c,960,900,t,1.6,b);return JUT(960,760,900)
def vozi(c,X,t,ljudi,s=1.0,y=930,vozac=KOC,h_=1,F=None,noge_=1):
    """wagon with people in it; X = its middle"""
    X=X(t) if callable(X) else X
    def u(c):
        for m,(who,x_,f) in enumerate(ljudi):
            q=sin(t*pi/BT*.5+m*1.7)
            if f=="n":nogor(c,x_,-318,.60,t,m,who["leg"],who["boot"])
            else:person(c,(x_,-90-10*abs(q)),.60,who,t,F(m) if F else IZM(t,m),la=(-190,120+46*q),ra=(190,120-46*q),lh="mah",rh="mah",lean=.12*q,head=.12*q,shad=0,nolegs=1,seed=m)
    konj(c,X+790*s,y+10,.86*s,t,1,h_);kola_(c,X,y,s,t,h_,u)
    if vozac:P(c,(X+470*s,y-10*s),vozac,t,ex("flat",look=(.9,0)),s=.60*s,y=y-128*s,sit=1,shad=0,seed=8) if 0 else 0
@sh(T(6),(1.0,1.04,960,560),"w")
def _(c,t,u,d):
    B(c,"putJ");vozi(c,lambda u_:hod(u_,T(6)-.3,d+1.2,420,1000),t,((TROF,-200,"g"),(TROF,120,"n")));k=T(6,"thirty");L("30 MILES",t,k,YL,960,160,150);P(c,160,VEC[0],t,ex("smile",look=(.9,0)),ra=(206,90+20*sin(t*9)),rh="mah",seed=2,s=.70);return JUT()
@sh(T(7),(1.0,1.05,960,540),"w")
def _(c,t,u,d):
    B(c,"ulN");x=hod(t,T(7),d+.5,500,760);c.save();c.translate(x,930);macka(c,0,0,.8,t);c.restore();return NOC(900)
def macka(c,x,y,s,t):
    """a cat that walks past"""
    k=hx("3a3444");ln=hx("14101c");c.save();c.translate(x,y);c.scale(s,s);[limb(c,[(q,-60),(q+10*sin(t*7+m*1.6),-30),(q+18*sin(t*7+m*1.6),-3)],16,k,ln,None,11) for m,q in enumerate((-56,-40,40,56))];tap(c,[(-66,-84),(-110,-110),(-118,-170+8*sin(t*3))],18,ln,1,1,.6);tap(c,[(-66,-84),(-110,-110),(-117,-168+8*sin(t*3))],11,k,1,1,.6);obj(c,lambda:(path(c,[(-76,-74),(-66,-112,40,-106,70,-104),(84,-80,70,-50,40,-50),(-10,-44,-70,-46,-76,-74)]),c.close_path()),k,ln,5);obj(c,lambda:(path(c,[(46,-104),(40,-140),(44,-166),(62,-150),(90,-150),(108,-166),(112,-136),(114,-100,96,-90,78,-90),(60,-92,50,-96,46,-104)]),c.close_path()),k,ln,5)
    for q in(68,94):c.new_path();E(c,q,-126,7,8);c.set_source_rgb(1,.9,.4);c.fill();c.new_path();E(c,q+1,-126,2.4,7);c.set_source_rgb(0,0,0);c.fill()
    c.restore()
def krevet(c,x,y,s,who,t,F,ust=0):
    """bed from the side; the head is on the left"""
    c.save();c.translate(x,y);c.scale(s,s);w=hx("8a5a34");obj(c,lambda:c.rectangle(-520,-330,46,330),w,LN,7);obj(c,lambda:c.rectangle(480,-230,46,230),w,LN,7);obj(c,lambda:c.rectangle(-480,-110,970,60),w,LN,7)
    obj(c,lambda:(path(c,[(-474,-110),(-474,-170),(480,-170),(480,-110)]),c.close_path()),hx("e8dcc4"),LN,6);obj(c,lambda:(path(c,[(-466,-166),(-476,-240,-400,-252,-330,-240),(-250,-250,-214,-230,-226,-164)]),c.close_path()),hx("f8f2e4"),LN,6,lambda:soft(c,-340,-176,110,22,hx("c8b8a8"),.8))
    c.save();c.translate(320,-190);c.rotate(-pi/2);person(c,(0,0),.80,who,t,F,shad=0,nolegs=1,seed=3,blink=False,la=(-60,380),ra=(60,380));c.restore()
    k=hx("a8483e");b=6*sin(t*1.8);obj(c,lambda:(path(c,[(-150,-120),(-176,-200-b,-150,-290-b,-60,-300-b),(80,-312-b,300,-290-b*.5,480,-250),(496,-180,494,-120,486,-90),(300,-76,40,-76,-150,-120)]),c.close_path()),k,lin(k),7,lambda:(soft(c,100,-100,380,40,shc(k,.5),.9),[tap(c,[(q,-290),(q+14,-200),(q-4,-96)],12,shc(k,.5),.6,.3,1) for q in(0,150,310)],[tap(c,[(-140+r_*22,-250+r_*44),(120,-262+r_*44),(470,-226+r_*40)],7,hx("e8c080"),.8,1,1) for r_ in(0,3)]));c.restore()
@sh(T(7,"you"),(1.05,1.14,860,620))
def _(c,t,u,d):B(c,"sobN");krevet(c,900,960,1.12,HANS,t,ex("sleep",smile=.9));zzz(c,600,560,t);return NOC(700,700,600)
@sh(T(8),(1.1,1.16,860,620),"w")
def _(c,t,u,d):
    B(c,"sobJ");k=T(8,"footsteps",0,-.15);krevet(c,900,960,1.12,HANS,t,ex("sleep",smile=.5) if t<k+.12 else ex("shock",look=(0,-.6),mo=0))
    for q in range(5):L("TAP",t,k+.17*q,(YL,(1,1,1))[q%2],(1240,1480,1660,1320,1560)[q],(330,240,400,480,570)[q],90,1e9,(-.1,.12,.05,-.08,.1)[q])
    return SOB(800)
def prozor(c,t,q,who,F,x=960,y=470,**k):
    """the house wall close up, shutters open with q, somebody looks out"""
    wl=hx("f2e2bc");c.rectangle(-100,-100,2200,1300);c.set_source_rgb(*wl);c.fill();[soft(c,a,b,160,120,shc(wl,.25),.5) for a,b in((200,300),(1700,800),(300,900),(1500,200))]
    for a,b,w_,h_ in((300,-100,56,1300),(1564,-100,56,1300),(-100,100,2200,50),(-100,830,2200,50)):wood(c,a,b,w_,h_,hx("6a4028"),h_>w_,4)
    c.save();c.rectangle(x-250,y-270,500,540);c.clip();grad(c,[(0,"3a2a2a"),(1,"5a4034")],(x-260,y-280,520,560));person(c,(x,y+930),1.10,who,t,F,shad=0,nolegs=1,seed=3,**k);c.restore();c.rectangle(x-250,y-270,500,540);c.set_source_rgb(*hx("6a4028"));c.set_line_width(36);c.stroke();wood(c,x-300,y+262,600,46,hx("8a5a34"),0,4)
    g=hx("4a7a6a")
    for d_ in(-1,1):
        a=cos(pi*.86*cl(q));c.save();c.translate(x+d_*250,y-270);c.scale(-d_*(a if abs(a)>.06 else .06),1);obj(c,lambda:c.rectangle(0,0,250,540),g,LN,8,lambda:[tap(c,[(24,40+j*48),(226,40+j*48)],8,shc(g,.5),.8,1,1) for j in range(10)]);c.restore()
@sh(T(8,"you",1),(1.0,1.05,960,500))
def _(c,t,u,d):k=T(8,"open",0,-.05);prozor(c,t,sk(t,k,.3,.08,.10),HANS,ex("worry",look=(.3,.6),mo=0));return JUT(960,520)
@sh(T(9),(1.25,1.0,960,560))
def _(c,t,u,d):
    B(c,"ulJ");gomila(c,t,(800,850),n=9,s=.38,seed=3,X0=420,X1=1500);red(c,t,((240,7,0),(560,4,4),(880,1,1),(1200,2,0),(1500,5,2),(1780,8,4)),.66,960,bt=.46);L("30",t,T(9,"thirty"),RED,960,170,250);return JUT()
@sh(Z_(9)+.16,(1.25,1.3,960,480))
def _(c,t,u,d):q=1-sm(dr(u,.45,.35));prozor(c,t,q,HANS,ex("shock",look=(0,.3),mo=0));return JUT(960,520)
# ================================================================ 2 the doctors
@sh(T(10),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    B(c,"ulD");P(c,420,HANS,t,ex("worry",t,1,look=(.3,0)),s=.84,ra=(170,240+14*sin(t*6)),rh="mah",seed=3);[P(c,x,NAR[j],t,ex("sad",look=(.3,.7)),s=.72,seed=j,fl=-1,head=.06) for x,j in((1000,2),(1300,7),(1600,10))];L("1518",t,T(10,"year"),YL,1300,125,170);return DAN()
@sh(T(10,"the"),(1.0,1.08,900,580))
def _(c,t,u,d):
    B(c,"polje");k=T(10,"then");
    def kl(c,x,y):tap(c,[(x,y+60),(x+4,y-60),(x+46,y-150)],13,LN,1,1,.5);tap(c,[(x,y+60),(x+4,y-60),(x+46,y-150)],7,hx("8a7040"),1,1,.5);obj(c,lambda:E(c,x+58,y-146,14,26,.9),hx("7a5a30"),LN,4)
    P(c,760,NAR[11],t,ex("sad",look=(.9,-.1)) if t<k else ex("sad",look=(.2,.9),lid=.5),s=.90,ra=(200,230),rh="drz",held=drz_(kl),seed=4);t>k and kisa(c,t,.5);L("FAILED",t,T(10,"failed"),RED,1380,300,150);L("FAILED AGAIN",t,T(10,"failed",1),RED,1380,480,130);return KIS(800) if t>k else foc(800,560,900,(.84,.80,.80),(.18,.14,.08),.30)
@sh(T(11),(1.05,1.1,960,560),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(11,"fortune")
    P(c,620,PEK,t,ex("smug",look=(.9,0)),s=.74,ra=(216,270),rh="drz",held=lik3.iza(lambda c,x,y,a,b:hleb(c,x+20,y-38,.72)),seed=2)
    def kesa(c,x,y):g=hx("8a5a34");obj(c,lambda:(path(c,[(x-20,y-34),(x-60,y+10,x-50,y+62,x,y+64),(x+50,y+62,x+60,y+10,x+20,y-34)]),c.close_path()),g,LN,5,lambda:soft(c,x-30,y+30,26,36,shc(g,.6),.9));tap(c,[(x-22,y-30),(x,y-26),(x+22,y-30)],9,hx("e8c050"),1,1,1)
    P(c,1240,NAR[4],t,ex("shock",look=(.9,0),mo=.3),fl=-1,s=.72,ra=(200,300),rh="drz",held=drz_(kesa),seed=3);L("1 LOAF",t,T(11,"bread"),YL,360,120,100);L("= ALL YOUR MONEY",t,k,RED,1120,120,100);return DAN()
@sh(T(11,"people"),(1.1,1.14,960,560))
def _(c,t,u,d):B(c,"trgK");[P(c,x,dict(NAR[j],skin=mix(NAR[j]["skin"],hx("a8c87a"),.45)),t,ex("yuck",look=(.2,.5),lid=.6),s=.82,seed=j,ra=(44,190+10*abs(sin(t*6+j))) if m%2 else None,rh="mah",lean=.07*sin(t*5+j),head=.08) for m,(x,j) in enumerate(((520,8),(960,3),(1400,2)))];return KIS()
@sh(T(11,"and"),(1.25,1.35,960,480))
def _(c,t,u,d):B(c,"ulV");P(c,1130,MAJ if 0 else dict(NAR[7],hair=hx("b8b0a8"),skin=mix(S1,hx("c8b0a0"),.4)),t,ex("worry",t,1,look=(.9,0)),fl=-1,s=.90,ra=(120,190),rh="mah",seed=7,lean=.08);P(c,790,HANS,t,ex("shock",look=(.9,0),mo=0),s=.92,seed=3);L("PSST...",t,T(11,"everyone"),YL,1400,300,110,1e9,.1);return VEC_()
def sveti(c,x,y,s,t,ljut=0,ruka_=1):
    """Saint Vitus himself, golden, with a hand that holds the strings"""
    G=folk(hx("e8c470"),hx("c8943a"),hx("d8a840"),top="dress",hat="curls",sal=hx("f4dc98"),iris=hx("8a3a2a"),boot=hx("8a5a20"),trim=hx("f8ecc0"));soft(c,x,y-660*s,260*s,260*s,(1,.9,.5),.75)
    c.new_path();E(c,x+4*s,y-720*s,150*s,150*s);c.set_source_rgba(1,.92,.55,.95);c.set_line_width(13);c.stroke()
    P(c,x,G,t,ex("angry",look=(.6,.7),lid=.2) if ljut else ex("calm",look=(.4,.4)),s=s,y=y,seed=5,ra=(214,200+16*sin(t*pi/BT)),la=(-214,200-16*sin(t*pi/BT)),lh="drz",rh="drz",shad=0)
@sh(T(12),(1.0,1.12,960,420),"w")
def _(c,t,u,d):B(c,"kap");sveti(c,960,1230,1.22,t,1);L("SAINT VITUS",t,T(12,"saint"),YL,960,900,110);return KAP(960,420,900,.3)
def lutak(c,t,X=960,who=NAR[4],s=.62):
    q=t/BT;Y=900-34*s*abs(sin(pi*q));l=(-196,92+34*sin(pi*q));r=(196,92-34*sin(pi*q));return X,Y,l,r
@sh(T(12,"he"),(1.0,1.08,960,560))
def _(c,t,u,d):
    B(c,"kap");c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.08,.04,.14,.35);c.fill();sveti(c,960,1110,1.18,t,1)
    for m,(x,j) in enumerate(((470,4),(1450,1))):
        q=t/BT+m*.5;l_,r_=(-180,70+36*sin(pi*q)),(180,70-36*sin(pi*q));y=930-20*abs(sin(pi*q));X,Y=lok(960,1110,1.18,(-214,214)[m],200)
        for p in(l_,r_):A,B_=lok(x,y,.62,*p);tap(c,[(X,Y+10),((X+A)/2,(Y+B_)/2+6),(A,B_)],4,(1,.95,.8),.95,1,1)
        P(c,x,NAR[j],t,ex("shock",mo=.6,look=(.9 if m==0 else .9,-.6)),fl=1 if m==0 else -1,s=.62,y=y,la=l_,ra=r_,lh="mah",rh="mah",walk=1,sp=pi/BT/10.5,seed=j,lean=.1*sin(pi*q))
    L("FOREVER.",t,T(12,"forever"),RED,960,860,170);return KAP(960,420,1000,.2)
@sh(T(13),(1.1,1.2,960,560),"w")
def _(c,t,u,d):B(c,"trgV");[P(c,x,NAR[j],t,ex("shock",look=(.3,-.5),mo=.3+.2*sin(t*9+j)),s=.82,seed=j,la=(-206,120-30*(j%2)),ra=(206,120+30*(j%2)),lh="mah",rh="mah",fl=f,lean=.03*sin(t*20+j)) for x,j,f in((330,6,1),(700,9,1),(1130,10,-1),(1540,3,-1))];return VEC_()
def sto_v(c,x=960,y=720,w_=1100):
    k=hx("6a3a28");obj(c,lambda:c.rectangle(x-w_/2+30,y,w_-60,300),shc(k,.2),hx("2e1810"),7,lambda:[c.rectangle(x-w_/2+70+q*w_/5,y+50,w_/5-50,180) or (c.set_source_rgb(*shc(k,.45)),c.fill()) for q in range(5)]);obj(c,lambda:c.rectangle(x-w_/2,y-16,w_,42),k,hx("2e1810"),7,lambda:soft(c,x,y-8,w_/2,8,lic(k,.5),.7))
@sh(T(13,"but"),(1.0,1.06,960,540))
def _(c,t,u,d):
    B(c,"vece");k=T(13,"it");[P(c,x,VEC[j],t,(ex("angry",look=(0,0),lid=.3) if t<k else ex("smug",look=(.8,-.1))),s=.80,y=1060,seed=j,fl=f,ra=(110,330) if j!=1 else ap((110,330),(206,120),sm(dr(t,T(13,"doesn't"),.25))),rh="mah" if j!=1 else "pok",head=.05*sin(t*12)*(t<k and t>T(13,"doesn't"))) for x,j,f in((620,0,1),(960,1,1),(1300,2,-1))];sto_v(c,960,760)
    L("SAINT",t,T(13,"saint"),YL,620,175,120);
    if t>T(13,"saint")+.25:lik.TX.append((lambda c,tt:tap(c,[(440,190),(620,172),(810,166)],20,RED,1,1,1),0,0,0,t,0,0,0))
    L("DOCTOR!",t,T(13,"doctor"),GR,1320,175,130);return SOB()
@sh(T(14),(1.0,1.07,960,520),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(14,"and");[P(c,x,DOK[j],t,ex("flat",look=(.8*sin(t*1.7+j),-.5)),s=.90,y=1000,seed=j,ra=(52,178+4*sin(t*3+j)) if j!=2 else None,rh="mah",head=.05*sin(t*1.4+j*2)) for x,j in((520,0),(960,1),(1400,2))];[L("HMM...",t,T(14,"think")+.5*j,(1,1,1),x,y,80) for j,(x,y) in enumerate(((740,190),(1180,230),(1700,190)))];return SOB()
@sh(T(14,"and"),(1.2,1.35,960,430))
def _(c,t,u,d):
    B(c,"vece");k=T(14,"hot",0,-.05);q=sk(t,k,.25,.1,.12)
    if t>k:[flame(c,960+x,760-abs(x)*.25,3.2+.5*sin(t*9+x),t+x) for x in(-330,-220,-110,0,110,220,330)]
    P(c,960,DOK[1],t,ex("smug",look=(0,0)) if t<k else ex("shout",look=(0,0),mo=.5,frown=.3),s=1.0,y=1060,ra=ap((60,200),(206,70),cl(q)),rh="pok",seed=1);L("HOT BLOOD",t,k,RED,960,830,150);return SOB() if t<k else LT((.72,.56,.56),[(960,560,900,(.5,.24,.10),.2)],.3)
def nozic(c,x,y):c.save();c.translate(x,y);c.rotate(1.15);obj(c,lambda:(path(c,[(-9,-14),(-13,-96),(4,-130),(13,-90),(11,-14)]),c.close_path()),hx("c4ccd8"),hx("2e2a34"),5,lambda:soft(c,-5,-70,5,50,(1,1,1),.8));obj(c,lambda:c.rectangle(-10,-16,20,58),hx("6a3a24"),hx("2e1c12"),5);c.restore()
@sh(T(15),(1.0,1.03,960,560),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(15,"cut");P(c,1230,DOK[0],t,ex("smile",look=(.9,.3)),fl=-1,s=.88,y=980,ra=ap((206,180),(232,300),sm(dr(t,k-.3,.4))),rh="drz",held=drz_(nozic),seed=0);klupa(c,640,960,1.25);P(c,640,NAR[4],t,ex("worry",look=(.9,.1),mo=0) if t<k else ex("shock",look=(.9,.2),mo=.8),s=.84,y=1010,sit=1,seed=3,ra=(200,330),rh="mah",la=(-120,420));zdela_(c,940,900,1.0,liq="a81e26") if t>T(15,"let") else zdela_(c,940,900,1.0,liq="e8e0d0")
    L("THE USUAL CURE",t,T(15,"usually"),YL,960,80,100);return SOB()
def svecica(c,x,y,s,t,q=1):
    c.save();c.translate(x,y);c.scale(s*q,s*q);obj(c,lambda:c.rectangle(-20,-40,40,110),hx("f8f0dc"),LN,6,lambda:soft(c,-16,20,16,60,hx("c8b898"),.8));obj(c,lambda:E(c,0,72,52,15),hx("c89a3c"),LN,6);c.restore();soft(c,x,y-90*s,170*s*q,170*s*q,(1,.9,.5),.8);flame(c,x,y-44*s,1.1*s*q,t)
@sh(T(16),(1.0,1.05,960,540))
def _(c,t,u,d):
    B(c,"vece");k=T(16,"better",0,-.05);q=bk(cl((t-k)/.3))
    P(c,960,DOK[0],t,ex("flat",look=(0,0)) if t<k-.5 else ex("wow",look=(.3,-.9),mo=.15),s=.78,y=1020,seed=0,head=.10*sin(t*9)*(t<T(16,"this",1)),ra=(150,440) if t<k else (206,90),rh="pok");[P(c,x,DOK[j],t,ex("smug",look=(.9,-.2)),s=.76,y=980,fl=f,seed=j) for x,j,f in((470,1,1),(1450,2,-1))];q>0 and svecica(c,960,170,1.0,t,q);return SOB(960,400)
@sh(T(17),(1.0,1.06,960,540),"w")
def _(c,t,u,d):
    k=T(17,"day");B(c,"trgD" if t<k or t<T(17,"night") else "trgN");gomila(c,t,(780,),n=14,s=.34,ples=0,seed=4)
    P(c,960,DOK[0],t,ex("shout",t,1,look=(0,0),frown=0),s=.78,y=980,ra=(206,80+16*sin(t*8)),la=(-206,80-16*sin(t*8)),lh="mah",rh="mah",seed=0);[P(c,x,NAR[j],t,ex("shock",look=(.9,-.2),mo=.1),s=.72,y=1060,fl=f,seed=j) for x,j,f in((300,6,1),(560,3,1),(1380,8,-1),(1650,9,-1))];L("DANCE IT OUT!",t,T(17,"dance"),YL,960,130,150,k);L("DAY",t,k,YL,760,130,150,T(17,"until"));L("+ NIGHT",t,T(17,"night"),(.7,.82,1),1160,130,150,T(17,"until"));L("UNTIL CURED",t,T(17,"until"),GR,960,130,140);return DAN() if t<T(17,"night") else NOC(960,560,900,(.34,.32,.26))
# ================================================================ 3 it happened before
@sh(T(18),(1.1,1.2,960,500),"w")
def _(c,t,u,d):B(c,"sobN");BK=dict(NAR[7],hair=hx("c8c0b8"),col=hx("5a4a5a"),sal=hx("a89a8a"),skin=mix(S1,hx("c8b0a0"),.4));P(c,1160,BK,t,ex("worry",t,1,look=(.9,0),brow=-.2),fl=-1,s=.94,y=1040,ra=(190,230+16*sin(t*4)),rh="pok",seed=7);P(c,720,HANS,t,ex("worry",look=(.9,0),mo=0),s=.94,y=1040,seed=3);svecica(c,960,760,1.2,t);sto(c,960,850,460,300);L("BEFORE?!",t,T(18,"before"),RED,330,330,110);return LT((.50,.50,.74),[(960,700,800,(.55,.36,.14),.3)],.36)
GRAD=((1330,190),(1400,330),(1240,440),(1080,560),(900,560),(960,690),(770,740),(640,890),(560,960),(1250,300),(1160,430))
@sh(T(19),(1.0,1.10,1000,560),"w")
def _(c,t,u,d):
    B(c,"reka");k=T(19,"times");a=T(19);n=min(11,int((t-a-.1)/.16))
    for j in range(max(0,n)):x,y=GRAD[j];x+=(-120 if j%2 else 120);q=bk(cl((t-a-.1-.16*j)/.25));obj(c,lambda:E(c,x,y+8,22*q,12*q),hx("c0302a"),hx("5a1010"),5);c.save();c.translate(x,y);c.scale(q,q);mali(c,0,10,j,t,.18);c.restore()
    L("10+ TIMES",t,T(19,"ten"),RED,480,200,140);L("THE RHINE",t,T(19,"river"),hx("a8dcea"),1500,760,80,1e9,0);return DAN(960,540,1400)
@sh(T(19,"whole"),(1.0,1.08,960,560))
def _(c,t,u,d):
    B(c,"ulV");k=T(19,"fell",0,-.1)
    for m,(x,j) in enumerate(((150,4),(560,1),(900,8),(1400,5),(1790,2))):
        q=sm(dr(t,k+.08*m,.30));y=(890,1010,930,1020,900)[m]
        if q<=0:igra(c,x,NAR[j],t,v=(0,1,4,2,0)[m],s=.68,y=y,seed=j)
        else:pad(c,x,y,q,lambda c:P(c,0,NAR[j],t,ex("sleep",mo=.2),s=.68,y=0,la=(-170,260),ra=(170,260),lh="mah",rh="mah",shad=0,seed=j,blink=False),1 if m<3 else -1)
    return VEC_()
@sh(T(20),(1.05,1.12,960,540),"w")
def _(c,t,u,d):
    B(c,"ulV");k=T(20,"nobody");q=sk(t,k,.25,.08,.1)
    for x,who,f,s_ in((560,SVES,1,.76),(960,DOK[2],1,.76),(1360,VEC[0],-1,.76)):P(c,x,who,t,ex("worry",look=(.5*sin(t*2),0),mo=0) if t<k else ex("flat",look=(0,-.3),brow=.6),s=s_,y=980,fl=f,la=ap((-140,430),(-214,250),q),ra=ap((140,430),(214,250),q),lh="mah",rh="mah",sq=1-.02*q)
    [L("?",t,k+.12*j,YL,x,130,150) for j,x in enumerate((560,960,1360))];return VEC_()
@sh(T(21),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"trgD");P(c,960,DOK[1],t,ex("smug",look=(0,0)),s=.74,y=900,seed=1,ra=(190,210),la=(-190,210),lh="mah",rh="mah");[P(c,lambda u_,x=x,j=j:(x,1010-40*abs(sin(u_*6+j))),NAR[j],t,ex("laugh" if j%2 else "grin",look=(.9,-.2)),s=.74,fl=f,la=(-200,80),ra=(200,80),lh="mah",rh="mah",seed=j,shad=1014) for x,j,f in((240,1,1),(540,4,1),(1380,5,-1),(1690,8,-1))];L("HOORAY!",t,T(21,"cure"),GR,960,100,140);return DAN()
@sh(T(21,"nobody"),(1.15,1.2,960,540))
def _(c,t,u,d):
    B(c,"trgD");k=T(21,"obvious");q=sk(t,T(21,"nobody"),.4,.1,.08)-sm(dr(t,T(21,"question",0,.25),.5));[P(c,x,NAR[j],t,ex("grin",look=(.8,-.3)),s=.78,y=960,fl=f,seed=j) for x,j,f in((420,1,1),(1500,8,-1))];P(c,960,HANS,t,ex("worry",look=(.4,-.3),mo=.12),s=.88,y=1000,ra=ap((140,430),(206,40),cl(q)),rh="pok",seed=3);return DAN()
@sh(T(22),(1.35,1.5,960,420))
def _(c,t,u,d):
    B(c,"trgD");[P(c,x,DOK[j],t,ex("smile",look=((-.9,-.8) if j else (.9,-.8)),mo=0),s=.92,y=1000,fl=f,seed=j,head=.05*sin(t*3+j)) for x,j,f in((600,0,-1),(1320,2,1))];P(c,960,DOK[1],t,ex("flat",look=(0,0)) if t<Z_(22) else ex("grin",look=(.9*sin(t*6),0),lid=.1),s=.96,y=1040,seed=1);znoj(c,1010,250,t,1.1) if t>Z_(22) else 0;return DAN(960,420,700)
@sh(T(23),(1.0,1.05,960,560),"w")
def _(c,t,u,d):
    B(c,"vece");k=T(23,"dance")
    def plan(c,x,y):
        svitak(c,x,y,1.25,0,0,0);tap(c,[(x-70,y+50),(x,y+50),(x+70,y+50)],10,hx("5a4434"),1,1,1);[tap(c,[(x+q,y+50),(x+q,y+100)],8,hx("5a4434"),1,1,1) for q in(-60,0,60)];[(c.new_path(),E(c,x+q,y-30,10,11),c.set_source_rgb(*hx("a8302a")),c.fill(),tap(c,[(x+q,y-20),(x+q,y+16)],6,hx("a8302a")),tap(c,[(x+q-22,y-24),(x+q,y-8),(x+q+22,y-24)],5,hx("a8302a"),1,1,1),tap(c,[(x+q-14,y+44),(x+q,y+14),(x+q+14,y+44)],5,hx("a8302a"),1,1,1)) for q in(-44,0,44)]
    P(c,960,VEC[0],t,ex("smug",t,1,look=(0,0)),s=.92,y=1030,seed=0,ra=(206,210),la=None,rh="drz",held=drz_(lambda c,x,y:plan(c,x+70,y-110)));[P(c,x,w_,t,ex("smile",look=(.9,0)),s=.84,y=980,fl=f,seed=j) for j,(x,w_,f) in enumerate(((440,VEC[1],1),(1560,DOK[0],-1)))];L("DANCE FLOOR",t,k,YL,960,890,110);return SOB()
@sh(T(24),(1.0,1.5,960,470))
def _(c,t,u,d):
    B(c,"trgD");k=T(24,"carpenter",0,-.1)
    for x,who,f in((180,NAR[2],1),(390,VEC[1],1),(600,NAR[9],1),(1320,DOK[0],-1),(1530,NAR[8],-1),(1740,VEC[2],-1)):q=sm(dr(t,T(24,"looks")+.0004*abs(x-960),.15));P(c,x,who,t,mixx(ex("calm",look=(-.6,0)),ex("smug",look=(.95,0)),q),fl=f,s=.78,y=960)
    P(c,960,HANS,t,ex("smile",look=(.8*sin(t*2.5),0)) if t<k else ex("shock",look=(0,0),mo=0),s=.88,y=990,seed=3,ra=(120,300),rh="drz",held=drz_(lambda c,x,y:cekic(c,x,y-10,.1,.9)));return DAN(960,480,800)
# ================================================================ 4 the stage and the band
def para_(c,x,y,n,t):[novcic(c,x+(j%5)*34-68+(j//5)*12,y-(j//5)*16,1.0,t,j) for j in range(n)]
def novcic(c,x,y,s,t,j=0):c.save();c.translate(x,y);c.scale(s,s*.55);obj(c,lambda:E(c,0,0,26,26),hx("f0c040"),hx("7a4e10"),5,lambda:soft(c,-6,-8,10,8,(1,1,1),.9));c.restore()
@sh(T(25),(1.1,1.16,960,560),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(25,"pays",0,-.1);P(c,1250,VEC[0],t,ex("smile",look=(.9,.2)),fl=-1,s=.86,y=980,ra=ap((150,430),(230,280),sm(dr(t,k-.5,.3))),rh="mah",seed=0);P(c,730,HANS,t,ex("worry",look=(.2,0),mo=0) if t<k else ex("grin",look=(.9,.4)),s=.88,y=990,seed=3,ra=(206,330),rh="mah",la=None)
    if t>k-.3:
        for j in range(9):h=t-k+.2-.05*j;X=1020-90*min(1,max(0,h)/.35);Y=690-180*max(0,h)*1.2+900*max(0,h)**2;h>0 and novcic(c,X+(j%3)*16-16,min(Y,712-(j//3)*12),.9,t,j)
    L("$$$",t,k,YL,960,190,0.1);return DAN()
@sh(T(26),(1.0,1.04,960,560),"w")
def _(c,t,u,d):
    B(c,"hala");k=T(26,"out",0,-.05);e=T(26,"in")
    for j in range(5):
        h=t-k-.11*j;x0=(360,760,1180,560,1000)[j];y0=(860,860,860,980,980)[j]
        if h<0:klupa(c,x0,y0,1.)
        else:klupa(c,x0+2600*h,y0-700*h+600*h*h,1.,h*3)
    P(c,lambda u_:(1640,1000),HANS,t,ex("shout",look=(-.9,0),mo=.3),s=.82,y=1000,fl=-1,ra=(200,200),rh="mah",seed=3) if t<e else 0
    if t>e-.3:
        for m,(j,v) in enumerate(((1,0),(4,4),(3,1),(8,0),(5,2),(2,0))):X=hod(t,e-.3+.10*m,.9,-260,1600-m*270);igra(c,X,NAR[j],t,v=v,s=.70,y=960+(m%2)*40,seed=j)
    return SOB()
@sh(T(27),(1.0,1.12,960,560),"w")
def _(c,t,u,d):B(c,"hala");k=T(27,"day");gomila(c,t,(850,905),n=13,s=.42,seed=5);red(c,t,((130,6,2),(420,3,0),(720,10,1),(1010,9,4),(1300,0,0),(1580,5,2),(1830,8,1)),.68,1010);L("FULL",t,T(27,"fills"),RED,960,140,190);return SOB()
def gradi(c,t,t0,ime,d_,pl,bgk="trgD",F=None):
    """the stage grows board by board while Hans hammers"""
    B(c,bgk);q=cl((t-t0)/max(.4,d_));x1=420+1500*q;c.save();c.rectangle(-200,-200,x1+200,1500);c.clip();bina(c,850,260);c.restore();bt=.24;h=abs(sin(pi*t/bt));P(c,min(1640,x1+30),HANS,t,ex("angry",look=(-.2,.7),lid=.2),s=.80,y=980,fl=-1,ra=ap((206,110),(226,300),1-h),rh="drz",held=drz_(lambda c,x,y:cekic(c,x,y-10,.2+1.2*(1-h),1.1)),seed=3,lean=.10*(1-h));h<.3 and [tap(c,[(min(1640,x1+30)-250+30*cos(a),800+30*sin(a)),(min(1640,x1+30)-250+70*cos(a),800+70*sin(a))],8,YL,1) for a in np.arange(0,6.2,.9)];L(ime,t,t0+.1,YL,960,130,130)
@sh(T(27,"so"),(1.0,1.04,960,560))
def _(c,t,u,d):gradi(c,t,T(27,"so"),"HORSE MARKET",d,1);konj(c,260,830,.55,t,1,0);return DAN()
@sh(T(27,"then"),(1.04,1.0,960,560))
def _(c,t,u,d):
    gradi(c,t,T(27,"then"),"GRAIN MARKET",d,1,"trgV")
    for x,y in((120,840),(230,845),(175,760)):k=hx("d8c090");obj(c,lambda:(path(c,[(x-60,y),(x-76,y-70,x-40,y-106,x-20,y-112),(x+20,y-112),(x+40,y-106,x+76,y-70,x+60,y)]),c.close_path()),k,LN,6,lambda:soft(c,x-44,y-30,30,50,shc(k,.5),.9))
    return VEC_()
@sh(T(28),(1.0,1.03,960,560),"w")
def _(c,t,u,d):
    k=T(28,"band",0,-.12);B(c,"trgD");bina(c,850,260);P(c,250,HANS,t,ex("smile",look=(.9,0)) if t<k else ex("shock",look=(.9,0),mo=.2),s=.74,y=835,seed=3);q=sk(t,k,.30,.0,.12)
    if t>k:c.save();c.rectangle(-100,-400,2200,1250);c.clip();bend(c,1060,850+900*(1-q),t,.70,1,290);c.restore();oblik_=0;[puff(c,x,850,t-k,160,8,(.9,.85,.75),x,.5) for x in(770,1060,1350)]
    L("A BAND?!",t,k+.1,YL,960,100,140);return DAN(1060)
@sh(T(29),(1.0,1.06,960,560),"w")
def _(c,t,u,d):
    k=T(29,"city",0,-.1);ST(c,t);bend(c,1560,760,t,.52,1,150,-1);red(c,t,((170,1,0),(440,4,2),(720,5,1),(1000,2,0),(1260,9,4)),.64,838);L("HALF TO DEATH",t,T(29,"half"),RED,960,105,120,k);return DAN()
@sh(T(29,"city",0,-.1),(1.02,1.06,1000,540))
def _(c,t,u,d):
    B(c,"trgD");bina(c,850,260);k=T(29,"pays");bend(c,1240,835,t,.70,1,270,-1)
    P(c,500,VEC[0],t,ex("smug",look=(.9,0)),s=.74,y=845,seed=0,ra=ap((150,430),(236,260),sm(dr(t,k-.3,.3))),rh="mah")
    for j in range(8):h=t-k-.12*j;0<h<.5 and novcic(c,700+560*h,600-500*h+1300*h*h,1.,t,j)
    L("PAID BY THE CITY",t,k,YL,960,100,110);return DAN()
for m_,(wd_,nm_) in enumerate((("pipes","PIPES!"),("drums","DRUMS!"),("horns","HORNS!"))):
    def f_(c,t,u,d,m=m_,nm=nm_,wd=wd_):B(c,"trgD",m%2);svira(c,960+(40,0,40)[m],1230,(1,0,2)[m],t,1.26,1,1 if m<2 else -1);note_(c,(1380,1480,560)[m],640,t,4,1.3,380,m);L(nm,t,T(30,wd,0,-.02),YL,(520,480,1400)[m],200,170,1e9,(-.06,.05,-.05)[m]);return DAN(960,500)
    sh(T(30,wd_),(1.0,1.06,960,540))(f_)
@sh(T(30,"the"),(1.0,1.12,960,580))
def _(c,t,u,d):q=cl(u/d);tt=t+.9*u*q;ST(c,tt,n=19);bend(c,960,770,tt,.58,1,160);red(c,tt,((170,1,0),(430,4,2),(690,5,1),(1240,2,0),(1500,9,4),(1760,8,0)),.64,840);L("FASTER!",t,T(30,"faster"),YL,560,105,130);L("FASTER!",t,T(30,"faster",1),RED,1360,110,160,1e9,.05);return DAN()
@sh(T(31),(1.1,1.16,960,580),"w")
def _(c,t,u,d):
    ST(c,t);k=T(31,"falling",0,-.05);q=sm(dr(t,k,.35));red(c,t,((200,1,0),(1720,5,4)),.64,838)
    if q<=0:igra(c,960,NAR[4],t,v=3,s=.76,y=842,seed=4)
    else:pad(c,960,842-46*q,q,lambda c:P(c,0,NAR[4],t,ex("sleep",mo=.3),s=.76,y=0,la=(-170,250),ra=(170,250),lh="mah",rh="mah",shad=0,seed=4,blink=False));puff(c,1300,840,t-k-.28,220,9,(.9,.84,.72),3,.5)
    return DAN()
@sh(T(31,"so",1),(1.0,1.04,960,540))
def _(c,t,u,d):
    ST(c,t);JAK=[dict(OTTO,col=hx(k),hair=hx(h),must=hx(h) if m else None,beard=None if m else hx(h)) for m,(k,h) in enumerate((("5a7a4a","3a2a22"),("4a5a8a","c8923e")))]
    for m,(x,w_,f) in enumerate(((470,JAK[0],1),(1450,JAK[1],-1))):q=sm(dr(t,T(31,"so",1)+.1+.15*m,.35));P(c,x-f*700*(1-q),w_,t,ex("angry",look=(.8,0),lid=.3),s=.80,y=842,fl=f,la=(-206,110),ra=(206,110),lh="drz",rh="drz",walk=(q<1)*1.,seed=m)
    k=T(31,"hold");P(c,960,OTTO,t,ex("calm",look=(0,0)),s=.84,y=846,seed=5,la=(-200,120),ra=(200,120),lh="drz",rh="drz");L("STRONG MEN",t,T(31,"strong"),YL,960,915,90);return DAN()
def otto(c,t,x,who,y=842,s=.72,F=None,FO=None,v=3,amp=.8,gore=0,so=.85,**k):
    """Otto holds a dancer by the belt"""
    igra(c,x,who,t,F,v=v,s=s,y=y-gore,seed=2,amp=amp,**k);P(c,x+318*so,OTTO,t,FO or ex("calm",look=(.5,.2)),s=so,y=y+8,fl=-1,ra=(258,440-gore*1.15-8*abs(sin(pi*t/BT))),rh="drz",seed=5,lean=.02*sin(pi*t/BT))
@sh(T(32),(1.0,1.06,1000,520),"w")
def _(c,t,u,d):
    ST(c,t);k=T(32,"large",0,-.1);g=sm(dr(t,T(32,"moves"),.3))*90
    if t<k:igra(c,820,NAR[4],t,ex("sleep",mo=.3),v=3,s=.72,y=842,seed=2,amp=.35,la=(-130,440),ra=(130,440))
    else:otto(c,t,820,NAR[4],F=ex("sleep",mo=.25),gore=g,amp=.5+g/110);L("OTTO",t,T(32,"otto"),YL,1500,250,190)
    return DAN()
@sh(T(33),(1.12,1.0,960,560),"w")
def _(c,t,u,d):
    B(c,"trgN");gomila(c,t,(700,744),n=18,s=.28,seed=2);bina(c,850,260);[baklja(c,x,760,.85,t+x) for x in(90,1830)];bend(c,960,770,t,.54,1,150);red(c,t,((240,1,0),(520,4,3),(1180+220,2,0),(1680,5,1)),.64,842);k=T(33,"and");L("WORST PARTY EVER",t,T(33,"worst"),YL,960,100,120,k);L("NOBODY LEAVES",t,T(33,"nobody"),RED,960,100,130);return LT((.56,.58,.86),[(90,500,620,(.5,.32,.12),.35),(1830,500,620,(.5,.32,.12),.35),(960,620,700,(.24,.18,.12),0)],.34)
# ================================================================ 5 the foot
def pored(c,t,F,n=14,k="trgD",**kw):
    """Hans on the ground in front of the stage"""
    B(c,k);bina(c,690,210);bend(c,1560,650,t,.50,1,150,-1);red(c,t,((140,1,0),(360,4,2),(600,5,1),(820,2,0),(1040,9,4),(1240,7,0))[:kw.pop("nd",6)],.58,676);P(c,kw.pop("x",960),HANS,t,F,s=.92,y=kw.pop("y",1080),seed=3,**kw)
@sh(T(34),(1.0,1.06,960,560),"w")
def _(c,t,u,d):pored(c,t,ex("smile",look=(.5*sin(t*1.5),-.3)),x=480,nd=3);return DAN()
@sh(T(35),(1.0,1.05,960,560))
def _(c,t,u,d):
    a,b,e=T(35,"fifty"),T(35,"hundred"),T(35,"the",0);B(c,"trgD");gomila(c,t,(742,) if t<b else (700,742),n=10 if t<b else 19,s=.30,seed=6);bina(c,850,260);red(c,t,((240,1,0),(620,4,2),(1300,2,0),(1680,5,1)) if t<b else ((120,1,0),(370,4,2),(620,8,1),(870,3,0),(1120,0,4),(1370,2,0),(1620,5,1),(1830,10,0)),.64,842);L("50",t,a,YL,960,115,190,b);L("100",t,b,RED,960,115,200);return DAN()
@sh(T(35,"crowd"),(1.05,1.12,960,580))
def _(c,t,u,d):
    k=T(35,"sway");A=sm(dr(t,T(35,"crowd",1),.8));B(c,"trgV");[P(c,x,NAR[j],t,ex("worry",look=(.5,-.3),mo=0) if A<.3 else ex("wow",look=(.3*sin(t*2+j),-.4),mo=.1,lid=.3),s=.76,y=940+(m%2)*60,fl=1,seed=j,lean=.14*A*sin(pi*t/BT*.5),head=.14*A*sin(pi*t/BT*.5+.5)) for m,(x,j) in enumerate(((180,10),(460,7),(740,8),(1020,1),(1300,6),(1580,9),(1800,4)))];return VEC_()
@sh(T(36),(1.08,1.12,960,570),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(36,"drops",0,-.05);z=T(36,"climbs");h=t-k;bina(c,850,260,700,2040);red(c,t,((1400,1,0),(1700,8,2)),.64,842)
    if h>0:hleb(c,640+60*min(h,.6),min(930,620-60*h+1500*h*h),.72,min(h,.5)*4)
    if t<z:P(c,470,PEK,t,ex("calm",look=(.8,0)) if h<-.1 else ex("wow",look=(.9,-.3),mo=.15),s=.80,y=950,ra=(216,270) if h<0 else (200,330),rh="mah",held=lik3.iza(lambda c,x,y,a,b:hleb(c,x+20,y-38,.72)) if h<0 else None,seed=2)
    else:q=sm(dr(t,z,.45));igra(c,470+560*q,PEK,t,ex("wow",look=(.3,-.4),mo=.2),v=0,s=.80-.06*q,y=950-108*q-170*sin(pi*q),seed=2)
    return DAN()
@sh(T(36,"mother"),(1.15,1.2,960,540))
def _(c,t,u,d):
    B(c,"trgD");k=T(36,"stranger",0,-.35);q=sm(dr(t,T(36,"hands"),.45));e=T(36,"nobody");bx=790+370*q;by=560-40*sin(pi*q)
    if t<k+.5:P(c,620,MAJ,t,ex("wow",look=(.9,-.3),mo=.12),s=.86,y=990,ra=(180+40*q,320) if q<1 else (190,300),la=(40+120*q,350) if q<1 else (-60,330),lh="mah",rh="mah",seed=2)
    else:igra(c,620-300*cl((t-k-.5)/1.2),MAJ,t,ex("wow",look=(0,-.4),mo=.2),v=0,s=.84,y=990,seed=2)
    P(c,1270,MUZT,t,ex("calm",look=(.9,0)) if q<.3 else ex("shock",look=(.5,.5),mo=0) if t<e else ex("worry",look=(0,0),mo=0),fl=-1,s=.86,y=990,seed=4,ra=(150,340),la=(40,380),lh="mah",rh="mah");beba(c,bx,by+30,1.0,t);L("?",t,k+.2,YL,1560,260,170);return DAN()
@sh(T(37),(1.1,1.5,960,470),"w")
def _(c,t,u,d):
    k=T(37,"look");g=1+.3*sin(pi*t/BT)**2;B(c,"trgV");bina(c,760,260);red(c,t,((120,1,0),(420,4,2),(1500,2,0),(1800,5,1)),.62,750);[nota(c,x+20*sin(t*4+j),y+14*sin(t*5+j),1.5*g,NC[j%4],.95,j%2) for j,(x,y) in enumerate(((430,300),(620,180),(1320,190),(1510,330),(1420,520),(480,520)))]
    P(c,960,HANS,t,ex("worry",look=(.5*sin(t*4),-.2),mo=0) if t<k else ex("shock",look=(0,1),mo=0),s=1.02,y=1130,seed=3,head=.10*sm(dr(t,k,.25)));return VEC_()
@sh(T(38),(1.0,1.12,1060,700))
def _(c,t,u,d):
    k=T(38,"tapping");b=BT;q=abs(sin(pi*t/b));stope(c,t,0,.95*q,bg="trgV");q<.25 and [tap(c,[(1370+40*cos(a),890+14*sin(a)),(1370+100*cos(a),890+50*sin(a))],11,YL,1) for a in(-2.6,-2.0,-1.1,-.5)];return VEC_(1000,700)
K0=Z_(39);RIB=(K0+.35,K0+.75,K0+1.15);ROUT=K0+3.0
@sh(T(39),(1.25,1.32,960,430),"w")
def _(c,t,u,d):B(c,"trgV");P(c,960,HANS,t,ex("shout",t,1,look=(0,1)),s=1.0,y=1110,seed=3,ra=(130,330),rh="pok",head=.11);L("STOP IT.",t,T(39,"stop"),RED,1420,260,130);return VEC_()
@sh(Z_(39)+.05,(1.0,1.20,1060,720))
def _(c,t,u,d):
    v=t-K0;q=.05*sin(v*46)*(2.2<v)+.10*(sin(v*30)>.75)*(1.4<v<1.7);stope(c,t,0,max(0,q),bg="trgV");lik.TX.append((lambda c,tt:lss(c,t,RIB,ROUT,960,170,.95,0,"SUBSCRIBE"),0,0,0,t,0,0,0));return foc(1000,760,800,(.62,.56,.70),(.40,.26,.14),.38)
@sh(T(40),(1.15,1.05,1060,720))
def _(c,t,u,d):f=lambda o:max(0,sin(pi*(t/BT+o)));stope(c,t,f(0),f(1),bg="trgV",dy=(-90*f(0),-90*f(1)));prah(c,1000,900,t,1.6);return VEC_(1000,700)
@sh(Z_(40)+.10,(1.3,1.06,960,430))
def _(c,t,u,d):ST(c,t,"trgV");red(c,t,((420,4,2),(1500,2,0)),.64,842);igra(c,960,HANS,t,ex("shock",look=(0,0),mo=.9),v=0,s=.84,y=846,seed=2);return VEC_()
