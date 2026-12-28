from rekviziti import *
from petlja import zaj
M,END=zaj()
GY=1452;BG_=hx("4a4654");INK2=hx("2a2430")
def london(c,x0=-150,x1=1230,y0=-170,y1=1215):
    """London painted on a big board"""
    c.save();c.rectangle(x0,y0,x1-x0,y1-y0);c.clip();grad(c,[(0,"8494aa"),(.75,"cdd2d2"),(1,"b4bcc0")],(x0,y0,x1-x0,y1-y0));q=random.Random(5);[soft(c,q.random()*1200,y0+q.random()*600,240,70,q.choice([hx("e4e8ea"),hx("7a8a9e")]),.5) for _ in range(14)]
    st=hx("b89a62");ln=hx("4a3a28");fillp(c,[(-100,980),(-100,800),(60,800),(60,740),(170,740),(170,830),(420,830),(420,770),(560,770),(560,860),(1200,860),(1200,980)],hx("8a8c94"));[(c.rectangle(x,y,16,26),c.set_source_rgb(*hx("f4dc90")),c.fill()) for x in range(-60,1160,52) for y in(880,926)]
    obj(c,lambda:c.rectangle(786,430,170,620),st,ln,6,lambda:(soft(c,800,760,60,400,hx("7a6238"),.6),[tap(c,[(786+k*34,560),(787+k*34,800),(786+k*34,1050)],4,hx("7a6238"),.7,1,1) for k in range(1,5)]));obj(c,lambda:c.rectangle(770,330,202,150),st,ln,6);obj(c,lambda:(path(c,[(774,330),(871,150),(968,330)]),c.close_path()),hx("6a7a74"),ln,6);obj(c,lambda:E(c,871,405,58,58),hx("fbf4e4"),ln,6);[tap(c,[(871+44*cos(k*pi/6),405+44*sin(k*pi/6)),(871+52*cos(k*pi/6),405+52*sin(k*pi/6))],5,ln,1,1,1) for k in range(12)];tap(c,[(871,405),(871,368)],6,ln,1,1,1);tap(c,[(871,405),(897,418)],7,ln,1,1,1)
    grad(c,[(0,"7a96a8"),(1,"52707e")],(x0,1010,x1-x0,240));obj(c,lambda:(path(c,[(-100,960),(1200,960),(1200,1002),(1010,1002),(970,1050,860,1050,820,1002),(640,1002),(600,1050,490,1050,450,1002),(270,1002),(230,1050,120,1050,80,1002),(-100,1002)]),c.close_path()),hx("a8a49c"),ln,5)
    rd=hx("c8362e");obj(c,lambda:c.rectangle(96,826,230,136),rd,hx("4a1014"),5,lambda:soft(c,110,950,120,50,hx("7a1c20"),.6));[(c.rectangle(112+k*52,y,40,34),c.set_source_rgb(*hx("dcecf0")),c.fill()) for k in range(4) for y in(842,898)];[obj(c,lambda:E(c,x,962,20,20),hx("33303a"),(0,0,0),3) for x in(140,284)];c.restore()
    c.rectangle(x0,y0,x1-x0,y1-y0);c.set_source_rgb(*hx("7a4c2c"));c.set_line_width(26);c.stroke()
def tabla(c,q):
    """q 0 standing, 1 on the floor behind the desk"""
    if q>=1:return
    c.save();c.translate(0,1215);c.scale(1+.06*q,max(.02,cos(q*q*pi/2)));c.translate(0,-1215);london(c);c.restore()
def lampa(c,x,y,t,s=1):
    q=bk(t/.25)*s
    if q>0:c.save();c.translate(x,y);c.scale(q,q);soft(c,0,-10,150,150,(1,.95,.5),.8);obj(c,lambda:(path(c,[(-26,40),(-30,10,-58,-8,-58,-46),(-58,-116,58,-116,58,-46),(58,-8,30,10,26,40)]),c.close_path()),hx("ffe98a"),hx("6a4a10"),6,lambda:soft(c,-18,-60,20,26,(1,1,1),.9));obj(c,lambda:c.rectangle(-24,40,48,34),hx("9aa2b0"),hx("33303a"),5);c.restore()
def slusalica(c,x,y,a,b):
    """old telephone handset in the hand"""
    c.save();c.translate(x-4,y-30);c.rotate(.25);obj(c,lambda:(path(c,[(-16,-86),(-50,-92,-50,-54,-26,-46),(-8,-20,-8,30,-26,54),(-52,62,-50,100,-14,94),(22,60,22,-50,-16,-86)]),c.close_path()),hx("33303c"),hx("100e16"),mx.LW,lambda:soft(c,4,0,10,60,hx("8a8698"),.7));c.restore()
def mastilo(c,x,y,s,t):
    """invisible ink: an empty bottle"""
    c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:(path(c,[(-46,60),(-52,-10,-40,-26,-20,-32),(-20,-58),(20,-58),(20,-32),(40,-26,52,-10,46,60)]),c.close_path()),hx("dff0f6"),hx("3a5a6a"),5,lambda:(soft(c,-26,10,12,40,(1,1,1),.95),soft(c,30,40,20,30,hx("8ab4c4"),.5)));obj(c,lambda:c.rectangle(-17,-82,34,28),hx("a06a42"),hx("3c2016"),5);txt(c,"INK?",0,16,38,hx("8ab0c8"));c.restore()
    for k in range(3):g_=(t*1.2+k/3)%1;z=18*sin(pi*g_);X,Y=x+(-70,60,10)[k]*s,y+(-40,-10,50)[k]*s;fillp(c,[(X,Y-z),(X+z*.2,Y-z*.2),(X+z,Y),(X+z*.2,Y+z*.2),(X,Y+z),(X-z*.2,Y+z*.2),(X-z,Y),(X-z*.2,Y-z*.2)],(1,1,1)) if z>1 else 0
def brodic(c,x,y,s,rot=0):
    """paper boat"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:(path(c,[(0,-70),(-34,0),(34,0)]),c.close_path()),hx("fbf4e4"),hx("4a4454"),4,lambda:soft(c,16,-14,20,40,hx("b8b0c4"),.7));obj(c,lambda:(path(c,[(-80,-22),(80,-22),(48,26),(-48,26)]),c.close_path()),hx("f4ead6"),hx("4a4454"),4,lambda:soft(c,20,20,70,16,hx("b8a890"),.8));c.restore()
def rukavica(c,x,y,fl=1,col="6a7668"):
    """gloved hand and sleeve that come from outside the picture; x,y = finger tips"""
    c.save();c.translate(x,y);c.scale(fl,1);co=hx(col);limb(c,[(560,-120),(320,-70),(130,-20)],104,co,lin(co),shc(co),80);limb(c,[(170,-26),(140,-22),(112,-18)],92,hx("e8bd52"),hx("5a3a10"),hx("a87a2a"),88);obj(c,lambda:smooth(c,[(122,-58),(60,-62),(-6,-40),(-40,-14),(-30,4),(26,4),(40,30),(118,26)]),hx("efe8de"),hx("4a4048"),5,lambda:soft(c,60,24,80,24,hx("a89aa0"),.8));c.restore()
def sto(c,t,papir_=1,pis=0):
    desk(c,1210)
    if papir_:paperp(c,560,1206,230,60,0,2 if pis else 0)
def juan(c,x,t,F,s=1.08,**k):person(c,(x,1580),s,JUAN,t,F,seed=2,shad=0,nolegs=1,**k)
def pocetak(c,t,zn=0):
    """first picture: he "spies on London" and money falls on his desk"""
    rv=w(0,"never")-.12;q=cl((t-rv)/.50);ptw(c,LI);tabla(c,q)
    if q>=1 or t>rv:prah2(c,540,1190,t-rv-.42)
    wr=1 if t<rv else 0;F=ex("smug",look=(.7,.7)) if t<rv-.1 else mixx(ex("shock",look=(-.6,-.5)),ex("grin",look=(.2,.0)),dr(t,rv+.62,.2));juan(c,330,t,F,ra=(196+12*sin(t*15.7),414+6*sin(t*20.9)) if wr else (196,414),held=olovka,la=(-60,420) if t<rv+.6 else ap((-60,420),(-196,100+16*sin(t*12)),dr(t,rv+.6,.2)),lh="mah",lean=.05,head=.04*sin(t*3.14))
    sto(c,t,1,1)
    for k in range(4):
        a=((t+.25)*1.55+k*.25)%1
        if t<rv+.1:coin(c,820+30*sin(k*2.1)-26*a,840+350*a*a,1.4,t,k)
    [coin(c,770+(k%4)*52,1196-(k//4)*20,1.25,.45*(k%2)/7,0) for k in range(11)];rukavica(c,872,846+8*sin(t*9))
    return foc(540,900,640,(.80,.78,.84),(.32,.27,.16),.32)
def prah2(c,x,y,h):[puff(c,x+v*380,y,h,170,9,hx("e8d8bc"),2+v,.55) for v in(-1,0,1)]
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"he's",0,.10),M[1]["s"]-.06,g(1,"but"),M[2]["s"]-.06,g(2,"and"),M[3]["s"]-.06,g(3,"so",0,.10),M[4]["s"]-.06,M[5]["s"]-.06,M[6]["s"]-.06,M[7]["s"]-.06,g(7,"there",0,.08),M[8]["s"]-.06,M[10]["s"]-.06,M[11]["s"]-.06,g(11,"and"),M[12]["s"]-.06,g(12,"and",0,.08),M[13]["s"]-.06,M[16]["s"]-.06,g(16,"and"),M[17]["s"]-.06,M[18]["s"]-.06,M[19]["s"]-.06]
EV=dict(rev=w(0,"never")-.12,sun=g(0,"portugal",0,.15),book=g(0,"tourist",0,.15),hire=g(1,"spy",0,.1),no=[g(1,"turned",0,.05),g(1,"three",0,.55),g(1,"three",0,.02),g(1,"times",0,.02)],lon=g(2,"london",0,.2),ink=g(2,"invisible",0,.12),bag=g(2,"bag",0,.12),sweat=g(3,"secrets"),idea=g(3,"makes",0,.15),wine=g(4,"litre",0,.1),ber=g(5,"writes"),convoy=g(6,"huge",0,.12),hunt=g(7,"hunt"),none=g(7,"no",0,.10),who=M[9]["s"]-.05,hired=g(10,"hire",0,.12),cnt=[SH[15]+.12,g(11,"27")+.35],pay=g(11,"pays"),fleet=g(12,"fleet"),zzz=g(12,"forgets"),fur=g(12,"furious",0,.15),sick=M[13]["s"]-.04,how=M[14]["s"]-.04,dead=M[15]["s"]-.02,news=g(16,"newspaper",0,.55),cry=g(16,"bad",0,.2),give=g(16,"pay",0,.05),widow=g(16,"widow",0,.12),gone=g(17,"no",0,.08),m1=g(18,"medal",0,.12),m2=g(18,"medal",1,.12),same=g(18,"same",0,.12),photo=SH[24]+.05)
_n=EV["no"];EV["no"]=[_n[0],_n[2],_n[3]+.12]
DY=lambda x,y,R=560:foc(x,y,R,(.80,.77,.85),(.33,.28,.17))
def cam(i,t,u,d):
    q=u/d;s=sm(q);j=(0,0)
    if i==0:j=shake(t-EV["rev"]-.42,16,.3);return 1.0+.05*sm(dr(t,.0,2.2))-.05*sm(dr(t,EV["rev"],.3)),540,960,0,*j
    if i==1:a=sm(dr(t,EV["book"],.3));return 1.05+.10*a,540,900,0,0,0
    if i==2:return 1.02+.08*s,540,930,0,0,0
    if i==3:j=[shake(t-z,20,.25) for z in EV["no"]];return 1.04+.04*sum(t>z for z in EV["no"]),560,900,0,sum(a for a,_ in j),sum(b for _,b in j)
    if i==4:return 1.03+.05*s,540,920,0,0,0
    if i==5:return 1.08+.06*s,540,930,0,0,0
    if i==6:return 1.05+.15*s,440,900,0,0,0
    if i==7:return 1.12,460,900,0,0,0
    if i==8:return 1.04+.05*s,540,960,.018*sin(t*5),0,0
    if i==9:return 1.08+.16*s,520,880,0,0,0
    if i==10:return 1.06+.08*s,540,980,0,0,0
    if i==11:return 1.05,540+16*sin(t*2),980,.008*sin(t*2),0,0
    if i==12:return 1.12-.08*s,540,960,0,0,0
    if i==13:return 1.03+.16*sm(dr(t,EV["who"]-.1,.35)),560,900,0,0,0
    if i==14:j=shake(t-EV["hired"],12);return 1.06+.06*s,540,920,0,*j
    if i==15:a=sm(dr(t,EV["cnt"][0],EV["cnt"][1]-EV["cnt"][0]));return 1.20-.18*a,540,900+80*a,0,0,0
    if i==16:return 1.04+.04*s,540,960,0,0,0
    if i==17:return 1.05+.05*s,540,960,0,0,0
    if i==18:j=(6*sin(t*61)*s,5*cos(t*53)*s);return 1.08+.18*s,540,900,0,*j
    if i==19:return 1.0,540,960,0,0,0
    if i==20:j=shake(t-EV["news"],16,.3);return 1.04+.08*s,540,900,0,*j
    if i==21:return 1.04+.05*s,540,980,0,0,0
    if i==22:j=shake(t-EV["gone"],14,.3);return 1.09+.05*s,560,980,0,*j
    if i==23:j=shake(t-EV["m1"]-.06,8,.2);j2=shake(t-EV["m2"]-.06,8,.2);return 1.04+.09*sm(dr(t,EV["same"]-.1,.4)),540,860,0,j[0]+j2[0],j[1]+j2[1]
    return 1.0,540,960,0,0,0
WHIP.update({2,4,8,11,15,18})
def award(c,t,a,b,F,ta,tb):
    c.rectangle(-200,-200,1480,2320);c.set_source_rgb(*hx("34162e"));c.fill();rays(c,"8a3048","34162e",760,t);dn=lambda q:-420*(1-min(1.2,q))
    person(c,(540,2010-10*sin(pi*cl((t-ta)/.22))-10*sin(pi*cl((t-tb)/.22))),1.40,JUAN,t,F,seed=2,shad=0,lean=.03*sin(t*1.7),head=.05*sin(t*1.7+.5))
    for q,x,kd,t0,fl,co in((a,205,0,ta,-1,"6a7668"),(b,875,1,tb,1,"b8322e")):
        if q>.01:
            c.save();c.translate(x,520+dn(q));c.rotate(.34*math.exp(-max(0,t-t0)*2.2)*sin((t-t0)*8)+.04*sin(t*2+kd));medal(c,0,190,1.40,kd,0);c.restore();back=sm(dr(t,t0+.7,.4));rukavica(c,x+(20+520*back)*fl,506+dn(q)-60*back,fl,co) if back<1 else 0;krug(c,x,700,(t-t0-.12)/.3,(1,.96,.72),12,150,260)
def podela(c,t,k):
    """split screen: Juan on the phone on the left, Berlin on the right"""
    sg=lambda a:[(540+a,-150),(420+a,2100)]
    c.save();path(c,[(-150,-150),(560,-150),(500,2100),(-150,2100)]);c.close_path();c.clip();ptw(c,LI);F=ex("worry",t,t<M[13]["e"],look=(.9,.1)) if t<EV["how"] else ex("worry",mo=0,look=(.7*sin(t*4),-.6)) if t<EV["dead"] else ex("sad",mo=.35 if t<M[15]["e"] else 0,look=(.0,.3),lid=.5) if t<EV["dead"]+.75 else ex("smug",look=(.9,.1));person(c,(248,1690),1.05,JUAN,t,F,ra=(150,146),held=slusalica,seed=2,lean=.03,head=.06*sin(t*2)+.08*(t>EV["dead"]));c.restore()
    c.save();path(c,[(560,-150),(1230,-150),(1230,2100),(500,2100)]);c.close_path();c.clip();ptw(c,OG);G_=ex("angry",look=(.9,.1),mo=.1) if t<EV["how"] else ex("shout",t,t<M[14]["e"],look=(.9,.1)) if t<EV["dead"]+.12 else ex("shock",mo=.35,look=(.4,0)) if t<EV["dead"]+.55 else ex("sad",look=(.3,.6));person(c,(832,1690),1.08,GERM,t,G_,fl=-1,ra=(150,146),held=slusalica,la=(-120,300) if t<EV["dead"] else (-110,430),lh="mah",seed=5,lean=.03-.05*(t>EV["dead"]),head=.10*(t>EV["dead"]+.4));c.restore()
    tap(c,[(560,-150),(530,960),(500,2100)],26,INK2,1,1,1);tap(c,[(560,-150),(530,960),(500,2100)],12,(1,.97,.9),1,1,1)
def novine(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:c.rectangle(-330,-440,660,880),hx("efe6d0"),hx("4a4038"),6,lambda:(soft(c,300,400,300,260,hx("c4b494"),.6),));txt(c,"DAILY NEWS",0,-366,96,hx("e8dcc4"));tap(c,[(-300,-300),(0,-297),(300,-300)],8,hx("4a4038"),1,1,1);txt(c,"HE IS DEAD",0,-222,112,RED);obj(c,lambda:c.rectangle(-150,-130,300,330),hx("c8ccd8"),hx("4a4038"),5);c.save();c.rectangle(-147,-127,294,324);c.clip();ghost(c,0,350,.72,0,1,1);c.restore();txt(c,"\"REAL\" SPY",0,232,50,CR)
    for q in(-1,1):[tap(c,[(q*236-62,-110+k*34),(q*236,-111+k*34),(q*236+(62 if k%4 else 20),-110+k*34)],8,hx("8a8070"),.8,1,1) for k in range(10)]
    [tap(c,[(-300,290+k*34),(0,289+k*34),(300-(k==3)*220,290+k*34)],8,hx("8a8070"),.8,1,1) for k in range(4)];c.restore()
FR=(196,690,.235,-.0)                                # photo on Berlin's wall: x, y of its corner and its scale
def berlin(c,t):
    """last shot: the photo of the "spy in London" on the wall; we fly into it"""
    u=cl((t-SH[24]-.70)/(END-SH[24]-.70));e=u*u*(3-2*u);k=FR[2];Z=math.exp(e*math.log(1/k));X=FR[0]+540*k;Y=FR[1]+960*k
    a=(Z-1)/(1/k-1);ax,ay=540-(540-X)*(1-a)/Z*1.0,0
    # point that stays: interpolate so that the photo fills the picture exactly at the end
    cx_=X*Z;cy_=Y*Z;tx=(X*(1-a)+540*a)-cx_;ty=(Y*(1-a)+960*a)-cy_
    c.save();c.translate(tx,ty);c.scale(Z,Z);ptw(c,OG)
    c.save();c.translate(FR[0],FR[1]);obj(c,lambda:c.rectangle(-18,-18,1080*k+36,1920*k+36),hx("fbf6ea"),hx("4a4038"),4);c.rectangle(0,0,1080*k,1920*k);c.clip();c.scale(k,k);r_=pocetak(c,t-END);TX_=1;txt(c,"SPY IN LONDON",540,300,128,YL);c.restore()
    obj(c,lambda:E(c,X,FR[1]-16,11,11),RED,hx("5a1418"),3)
    F=ex("grin",look=(.95,-.15));person(c,(800,1500),1.0,GERM,t,F,fl=-1,ra=ap((140,450),(232,170),sk(t,EV["photo"],.25,.1,.12)),rh="pok",seed=5,head=.05*sin(t*6));c.restore();return e
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:
        Lb("SPY IN LONDON",540,300,128,t,-1,YL,EV["rev"]);Lb("NEVER BEEN THERE",540,300,112,t,EV["rev"]+.3,RED);return pocetak(c,t)
    if i==24:
        e=berlin(c,t);A_=(.80,.78,.84);return dict(foc(540,900,640,A_,(.32*e+.2*(1-e),.27*e+.18*(1-e),.16),.32))
    if i==1:
        ptw(c,LI);k=EV["book"];z=sk(t,k,.26,.08,.16);sn=EV["sun"];soft(c,300,510,300*bk((t-sn)/.4)+1,300,(1,.95,.6),.7 if t>sn else 0);juan(c,360,t,mixx(ex("grin",look=(.3,0)),ex("smug",look=(.8,.1)),dr(t,k,.2)),ra=ap((196,414),(236,268),z),held=None,rh="mah",la=(-196,110+14*sin(t*9)) if t<k else (-60,420),lh="mah",lean=.05,head=.05*sin(t*4));sto(c,t,0);z>.02 and (soft(c,740,850,420,420,(1,.96,.8),.5*cl(z)),bookp(c,740,850+560*(1-z),1.75,.06+.03*sin(t*3)));[coin(c,800+(q%4)*52,1196-(q//4)*20,1.25,.45*(q%2)/7,0) for q in range(11)]
        Lb("PORTUGAL",540,300,176,t,sn,OR,k);Lb("HIS ONLY SOURCE",540,300,116,t,k,YL);return DY(560,880,640)
    if i in(2,3):
        ptw(c,OB);n=EV["no"];k=sum(t>=q for q in n) if i==3 else 0;last=t-n[k-1] if k else 9;pun=sk(t,n[k-1],.10,.12,.2)*math.exp(-max(0,last-.18)*7) if k else 0
        person(c,(805,GY),.94,BRIT,t,ex("shout" if k and last<.30 else "angry",look=(.9,.1)),fl=-1,ra=ap((60,350),(262,196),pun) if i==3 else (-20,330),rh="mah" if pun>.3 else "drz",la=(36,330) if i==2 else None,lh="drz",lean=.07*pun,seed=3)
        hx_=lambda t:(300-46*sum(sk(t,q,.16,0,.3) for q in n)*(t>SH[3]) if t>SH[3] else kf(t,[(SH[2],-120),(SH[2]+.7,300,"out")]),GY);jm=sk(t,EV["hire"],.22,.14,.2)
        person(c,hx_,.86,JUAN,t,ex("grin",t,1,look=(.9,-.2)) if i==2 else mixx(mixx(ex("smile",look=(.9,-.2)),ex("worry",look=(.9,.1)),cl(k)),ex("sad",look=(.6,.8)),cl(k-2)),ra=ap((140,440),(214,84+18*sin(t*10)),jm) if i==2 and jm>.02 else None,rh="mah",walk=(1-dr(t,SH[2]+.58,.12)) if i==2 else 0,lean=-.10*pun,seed=2,head=-.10*pun+.08*cl(k-2))
        if i==2:Lb("\"HIRE ME!\"",540,300,150,t,EV["hire"],YL);0
        else:[stampno(c,220+q*320,320+(q%2)*40,t,n[q],(-.12,.05,-.06)[q]) for q in range(3)]
        return DY(800 if i==3 else 420,880)
    if i in(4,5):
        ptw(c,OG);k=EV["lon"];ik,bg=EV["ink"],EV["bag"];gi=sk(t,ik,.22,.1,.14) if i==5 else 0;gb=sk(t,bg,.22,.1,.14) if i==5 else 0;wl=lambda t:(kf(t,[(SH[4]-.05,-160),(SH[4]+.75,285,"out")]) if i==4 else 285,GY)
        person(c,(812,GY),.94,GERM,t,mixx(ex("flat",look=(.9,.1)),ex("grin",look=(.9,.1)),dr(t,k,.2)) if i==4 else ex("grin",look=(.9,.2)),fl=-1,ra=ap((140,450),(240,300),max(gi,gb)) if i==5 else (64,340),rh="mah" if i==5 else "drz",la=(-70,340) if i==4 else None,lh="drz",seed=5,lean=.04*max(gi,gb))
        sp_=sk(t,k,.22,.16,.2);person(c,wl,.86,JUAN,t,ex("grin",t,1,look=(.9,-.2)) if i==4 else ex("wow",look=(.9,.1)) if t<bg else ex("laugh" if int(t*3)%2 else "grin",look=(.9,.1)),ra=ap((140,440),(196,40+14*sin(t*11)),sp_) if i==4 and sp_>.02 else ap((140,440),(232,300),max(gi,gb)) if i==5 else None,rh="mah" if i==5 else "pok",walk=1-dr(t,SH[4]+.62,.12) if i==4 else 0,seed=2)
        if i==4 and t>k:bubble(c,430,420,720,170,310,620,["I'M MOVING TO LONDON!"],70,hx("c0392f"),cl((t-k)/.3))
        if i==5:
            if gi>.02:o=sm(dr(t,bg-.02,.2));mastilo(c,545-230*o,960-60*(1-gi)+150*o,1.25*max(.01,min(1.1,gi))*(1-.5*o),t)
            if gb>.02:sackm(c,560,1010-300*(1-min(1,gb)),1.15);[coin(c,560+(q-2)*50+20*sin(q*3),880-150*sin(pi*cl((t-bg-.1-.04*q)/.5)),1.2,t,q) for q in range(5) if 0<t-bg-.1-.04*q<.5]
            Lb("INVISIBLE INK",540,300,130,t,ik,hx("9fdcf5"),bg);Lb("AND CASH",540,300,176,t,bg,YL)
        return DY(310 if i==4 else 560,880)
    if i in(6,7):
        ptw(c,LI);k=EV["idea"];q=dr(t,k,.12) if i==7 else 0;sw_=t>EV["sweat"]-.4;juan(c,360,t,mixx(ex("worry",look=(.7,.7)),ex("worry",look=(.2,-.8),lid=.1),dr(t,EV["sweat"],.3)) if i==6 else mixx(ex("wow",look=(.2,-.7)),ex("smug",look=(.8,.7)),dr(t,k+.18,.12)),ra=(150,250) if i==6 else (196+14*sin(t*26)*(t>k+.2),414+6*sin(t*31)*(t>k+.2)),rh="mah",held=None if i==6 else olovka,la=ap((-60,420),(-60,120),sk(t,EV["sweat"]-.3,.25,.1,.1)) if i==6 else (-60,420),lh="mah",lean=.05,head=.06*sin(t*2.2));sto(c,t,1,i==7 and t>k+.2)
        if i==6:
            for m in range(3):z=(t*1.0+m/3)%1;c.new_path();E(c,430+m*20+26*z,760+160*z*z,9,14);c.set_source_rgba(.65,.88,1,.9*(1-z)*sw_);c.fill()
            [txt(c,"?",700+m*110+10*sin(t*2+m),(760,650,790)[m]-16*sin(t*3+m*2),(150,200,130)[m]*max(.01,bk((t-SH[6]-.3-.35*m)/.25)),CR) for m in range(3) if t>SH[6]+.3+.35*m];Lb("ZERO SECRETS",540,300,132,t,EV["sweat"],RED)
        else:lampa(c,430,560,t-k+.05);Lb("MAKE IT UP!",540,300,150,t,k,YL)
        return DY(500,860,640)
    if i==8:
        ptw(c,HI);wn=EV["wine"]
        def casa(c,x,y,a,b):
            c.save();c.translate(x+4,y-14);crta(c,[(0,-40),(0,22)],9,hx("5a6a80"));sl=5*sin(t*11);obj(c,lambda:(path(c,[(-30,-92),(-36,-20,36,-20,30,-92)]),c.close_path()),hx("eaf2f8"),hx("4a5a70"),mx.LW,lambda:(c.new_path(),path(c,[(-44,-66+sl),(44,-66-sl),(44,-10),(-44,-10)]),c.close_path(),c.set_source_rgb(*hx("a8283e")),c.fill(),soft(c,-14,-70,8,24,(1,1,1),.9)));c.restore()
        for j,x in enumerate((205,540,875)):
            hp=60*abs(sin(t*6.5+j*.9));person(c,lambda t,x=x,j=j:(x,1448-60*abs(sin(t*6.5+j*.9))),.76,SCOT[j],t,ex("laugh" if (int(t*3)+j)%2 else "grin",look=(.5,-.3)),fl=-1 if j==2 else 1,ra=(180,70),held=casa,la=(-172,90+34*sin(t*8+j)),lh="mah",seed=j+2,shad=1452,air=hp/70)
        Lb("SECRET NO. 1",540,300,132,t,SH[8]+.05,YL,wn);Lb("WINE?!",540,300,200,t,wn,RED);return DY(540,900,760)
    if i==9:
        ptw(c,OG);wr=t>EV["ber"]-.1;person(c,(430,1590),1.12,GERM,t,ex("flat",look=(.7,.7),brow=-.2,frown=.35),ra=(196+12*sin(t*17)*wr,414+6*sin(t*22)*wr),held=olovka,la=(-60,420),seed=5,shad=0,nolegs=1,lean=.05,head=.10*sin(t*5)*(t>EV["ber"]));desk(c,1210);paperp(c,680,1206,240,60,0,2);Lb("VERY IMPORTANT",540,300,120,t,EV["ber"],CR);return DY(500,860,600)
    if i==10:
        ptw(c,LI);k=EV["convoy"];juan(c,330,t,ex("grin",t,t<M[6]["e"],look=(.9,.4)),ra=ap((190,400),(230,366+18*sin(t*8)),1),rh="mah",la=(-60,420),lean=.10,head=.05*sin(t*5));desk(c,1210)
        bl=hx("8ab0c4");ln=hx("2c4454");obj(c,lambda:E(c,735,1080,290,62),hx("dfe8ec"),ln,5);c.save();c.new_path();E(c,735,1084,262,48);c.clip();c.rectangle(400,1000,700,200);c.set_source_rgb(*hx("4a9cc0"));c.fill();[tap(c,[(500+q*70+16*sin(t*2+q),1070+(q%3)*16),(530+q*70,1066+(q%3)*16),(560+q*70,1070+(q%3)*16)],5,(1,1,1),.7) for q in range(8)];c.restore()
        for j,(x,y,s_) in enumerate(((600,1066,.72),(735,1052,.80),(866,1070,.72))):brodic(c,x+16*sin(t*2.4+j),y+7*sin(t*4+j*2)-30*sin(pi*cl((t-k-.12*j)/.3))*(t>k),s_,.08*sin(t*3+j))
        obj(c,lambda:(path(c,[(446,1092),(470,1146,560,1180,735,1184),(910,1180,1000,1146,1024,1092),(960,1132,860,1142,735,1144),(600,1142,510,1132,446,1092)]),c.close_path()),bl,ln,5,lambda:soft(c,560,1160,200,30,(1,1,1),.4));Lb("\"HUGE CONVOY\"",540,300,132,t,k,YL);return DY(600,960,640)
    if i in(11,12):
        ptw(c,SE);nn=i==12
        if i==11:
            sl=1-sm(u/.5);[ship(c,x+sl*700+36*u,y+6*sin(t*2+j),s) for j,(x,y,s) in enumerate(((150,940,.55),(560,960,.60),(900,935,.52)))]
        else:[ship(c,x+8*sin(t*2+j),y+6*sin(t*2+j),s) for j,(x,y,s) in enumerate(((120,900,.40),(540,860,.36),(950,900,.40)))]
        yy_=1230 if not nn else 1250;c.save();person(c,(300,1700+8*sin(t*2)),.92,dict(GERM,lice=() if nn else (1,)),t,ex("angry",look=(.9*sin(t*3),-.1)) if not nn else ex("flat",look=(.1,0),lid=.3),ra=(150,60) if not nn else (214,300),rh="mah" if nn else "drz",la=None if not nn else (-214,300),lh="mah" if nn else "drz",held=(lambda c,x,y,a,b:[obj(c,lambda:c.rectangle(x-98,y-44,24,26),hx("2a2834"),hx("14121a"),mx.LW)]+[(obj(c,lambda:(path(c,[(x-170+q*76,y-52),(x-104+q*76,y-52),(x-98+q*76,y+22),(x-176+q*76,y+22)]),c.close_path()),hx("3a3844"),hx("14121a"),mx.LW),obj(c,lambda:E(c,x-137+q*76,y+2,29,24),hx("8fc0d8"),hx("14121a"),mx.LW*.8,lambda:soft(c,x-146+q*76,y-6,10,8,(1,1,1),.9))) for q in(0,1)]) if not nn else None,seed=5,shad=0,nolegs=1);c.restore()
        wood(c,-100,1395,1300,46,hx("98a6b8"),0,2);[obj(c,lambda:c.rectangle(x,1395,22,560),hx("8494a8"),hx("2a3444"),4) for x in range(-40,1200,190)];c.rectangle(-100,1560,1300,500);c.set_source_rgb(*hx("7a8a9e"));c.fill();tap(c,[(-100,1560),(540,1562),(1200,1560)],8,hx("2a3444"),1,1,1)
        if nn:
            b=t-EV["none"];brodic(c,770,1130+10*sin(t*3),1.25*max(.01,bk(b/.3)),.08*sin(t*3)) if b>0 else 0;[tap(c,[(680-m*30,1170+m*16),(770,1176+m*16),(860+m*30,1170+m*16)],6,(1,1,1),.6) for m in range(2)] if b>0 else 0
        Lb("THE GERMAN NAVY",540,300,116,t,SH[11]+.05,CR,EV["hunt"]);Lb("HUNTING...",540,300,150,t,EV["hunt"],YL) if not nn else Lb("NO CONVOY.",540,300,156,t,EV["none"],RED);return DY(540,1000,700)
    if i in(13,14):
        ptw(c,OB)
        if i==13:
            k=EV["who"];obj(c,lambda:c.rectangle(120,470,360,430),hx("c08a54"),hx("4a2a18"),6,lambda:soft(c,440,860,200,200,hx("8a5a34"),.6));c.save();c.translate(300,690);c.rotate(-.04+.01*sin(t*3));obj(c,lambda:c.rectangle(-116,-150,232,290),hx("fbf6ea"),hx("4a4038"),4);c.rectangle(-100,-134,200,210);c.set_source_rgb(*hx("c8d4dc"));c.fill();c.rectangle(-100,-134,200,210);c.clip();person(c,(0,430),.62,JUAN,1,ex("grin",look=(.3,0)),shad=0,nolegs=1,seed=2,blink=False);c.restore();txt(c,"???",300,802,56,RED);obj(c,lambda:E(c,300,540,11,11),RED,hx("5a1418"),3)
            pt_=sk(t,k-.1,.22,.1,.15);person(c,(760,1560),1.10,BRIT,t,ex("calm",look=(.9,.0)) if t<k else ex("wow",t,t<M[9]["e"],look=(.2,0)),fl=-1,ra=ap((140,450),(262,210),pt_),rh="pok",seed=3,head=.08*sin(t*3)*(t>k));Lb("WHO IS THIS?",540,300,144,t,k,YL)
        else:k=EV["hired"];g_=sk(t,k-.25,.2,.1,.12);s=20*sin((t-k)*16)*(t>k)*math.exp(-max(0,t-k-.5)*2);person(c,(775,GY),.94,BRIT,t,ex("grin",look=(.9,.2)),fl=-1,ra=ap((140,450),(248,330+s),g_),rh="drz",seed=3);person(c,(300,GY-26*abs(sin(max(0,t-k)*8))*(t>k)),.88,JUAN,t,ex("laugh" if int(t*3)%2 else "grin",look=(.9,-.2)),ra=ap((140,450),(262,292+s),g_),rh="drz",la=(-186,70) if t>k else None,lh="mah",seed=2);krug(c,540,1150,(t-k)/.3,YL,12,60,190);Lb("HIRED!",540,300,210,t,k,GR)
        return DY(560,880,640)
    if i==15:
        ptw(c,NI);c0,c1=EV["cnt"];m=27 if t>c1 else 1+int(cl((t-c0)/(c1-c0))**.8*26)
        for j in range(m):tj=c0+(c1-c0)*(j/26)**1.25;ghost(c,112+(j%6)*171 if j<24 else 370+(j-24)*171,690+(j//6)*184,.275*sk(t,tj,.16,0,.3),t,1,j%3)
        Lb(str(m)+(" SPIES" if t>c1 else ""),540,300,(180 if t>c1 else 250)*(1+.06*(t<c1)*(int(t*20)%2)),t,-1,YL);return foc(540,960,700,(.74,.74,.92),(.30,.27,.18),.32)
    if i==16:
        ptw(c,OG);th=sin(t*9);person(c,(245,GY),.90,GERM,t,ex("smile" if th<0 else "grin",look=(.9,.1)),ra=(196+26*th,250-60*th),rh="mah",seed=5,lean=.04*th);[ghost(c,x,y-14*abs(sin(t*7+j)),.60,t,1,j%3) for j,(x,y) in enumerate(((620,1120),(800,1100),(970,1120),(690,1440),(900,1440)))]
        for j in range(14):a=(t*1.15+j/14)%1;coin(c,430+a*(230+70*(j%4)),980-400*sin(pi*a)+a*(60+70*(j%3)),1.15,t,j)
        Lb("SALARY x 27",540,300,150,t,EV["pay"],YL);return DY(640,960,680)
    if i==17:
        ptw(c,SE);k=EV["zzz"];[ship(c,x+90*u-160,1000+6*sin(t*2+j),s) for j,(x,s) in enumerate(((40,.62),(330,.80),(660,.95),(1000,.76)))];[soft(c,x+90*u-160+26*sin(t+m),800-m*46-(t*40)%46,40+m*12,34+m*8,hx("8a90a4"),.5) for x in(40,330,660,1000) for m in range(3)];ghost(c,540,1480,1.0,t,1,1);[Lb("z",672+m*42+10*sin(t*2+m),1000-m*60-(t*40)%36,60+m*20,t,k,CR) for m in range(3)];Lb("AN ENTIRE FLEET",540,300,120,t,EV["fleet"]-.6,YL);return DY(540,1000,640)
    if i==18:
        ptw(c,OG);k=EV["fur"];q=sm(u/d);R=dict(GERM,skin=mix(GERM["skin"],(.85,.22,.18),.55*q));person(c,(540,1840),1.30,R,t,ex("angry",look=(0,.1),mo=.2) if t<k else ex("shout",mo=.95,look=(0,0)),ra=(214,150-30*abs(sin(t*14))),rh="fist" if 0 else "drz",la=(-214,150-30*abs(cos(t*14))),lh="drz",seed=5,shad=0,head=.05*sin(t*30)*q)
        for v in(-1,1):
            for m in range(4):h=(t*1.8+m/4)%1;soft(c,540+v*(130+190*h),960-120*h,30+60*h,26+46*h,(1,1,1),.75*(1-h)*q)
        Lb("BERLIN IS MAD",540,300,132,t,k-.15,RED);return LT((.84,.66,.66),[(540,900,600,(.40,.20,.14),0)],.36)
    if i==19:
        podela(c,t,0);Lb("LISBON",270,300,84,t,SH[19]+.02,CR,EV["how"]);Lb("BERLIN",810,300,84,t,SH[19]+.02,CR,EV["how"]);Lb("\"DEAD.\"",540,300,190,t,EV["dead"],RED);return foc(540,900,760,(.82,.80,.86),(.24,.22,.14),.32)
    if i==20:
        ptw(c,NI);k=EV["news"];h=(t-SH[20]-.05)/.50;q=bk(cl(h));novine(c,540,930,1.12*max(.02,q),(1-cl(h))*9-.04+.012*sin(t*2));return foc(540,900,640,(.78,.78,.90),(.36,.32,.20),.34)
    if i in(21,22):
        ptw(c,OG);k=EV["widow"];g0=EV["gone"];gv=sk(t,EV["give"],.26,.12,.14);cr=t>EV["cry"]-.1;gn=t>g0;person(c,(250,GY),.92,GERM,t,ex("sad",look=(.7,.3),lid=.45,mo=.12) if not gn else ex("wow",look=(.95,0)),ra=ap((60,150),(214,330),gv) if cr else (140,450),rh="mah",la=(-40,330) if not gn else (-170,250),lh="mir" if not gn else "mah",seed=5,head=.10*(not gn)+.03*sin(t*7)*cr*(not gn),lean=.04)
        if cr and t<EV["give"]+.6:[(c.new_path(),E(c,292+v*40+v*26*h,880+170*h*h,9,13),c.set_source_rgba(.62,.86,1,.95*(1-h)),c.fill()) for v in(-1,1) for m in range(2) for h in[(t*1.5+m/2+.2*v)%1]]
        if not gn:
            wk=t>k-.9;gq=sk(t,k-.85,.28,0,.2) if wk else 0;ghost(c,830,GY,1.22*max(0,gq),t,1,0,1);sackm(c,505+120*sm(dr(t,k,.5)),1110-60*sin(pi*cl((t-k)/.5)) if gv>.05 else 3000,1.0)
        else:
            h=t-g0;person(c,(815,GY),.90,JUAN,t,ex("grin",look=(.0,0)) if h>.25 else ex("smug",look=(-.2,0)),fl=-1,ra=(120,330),rh="mah",la=(-120,330),lh="mah",seed=2);sackm(c,812,1130,1.0);puff(c,830,1000,h,300,14,(.88,.88,1),4,.55);puff(c,830,1300,h,260,12,(.88,.88,1),7,.5)
        Lb("SO SORRY...",540,300,146,t,EV["cry"],hx("9fdcf5"),EV["give"]);Lb("A PENSION",540,300,170,t,EV["give"]+.05,YL,k);Lb("FOR HIS WIDOW",540,300,122,t,k,YL,SH[22]);Lb("NO WIDOW.",540,300,176,t,g0,RED);return DY(500 if i==21 else 800,1000,620)
    a,b=EV["m1"],EV["m2"];award(c,t,sk(t,a,.26,0,.18),sk(t,b,.26,0,.18),ex("smile",look=(.3,-.1)) if t<a else ex("smug",look=(-.7,-.2)) if t<b else ex("grin",look=(.9,-.2)) if t<EV["same"] else ex("grin",look=(.1,0)),a,b);Lb("FROM GERMANY",540,320,116,t,a+.05,YL,b);Lb("FROM BRITAIN",540,320,120,t,b+.05,YL,EV["same"]);Lb("SAME JOB",540,320,190,t,EV["same"],OR,M[18]["e"]+.14);return foc(540,820,640,(.68,.62,.70),(.42,.34,.18),.38)
# LIKE, SHARE, FOLLOW in the pause between the last line and the loop line (lik/pauza.py makes the pause)
import lik as lik_
from lss import lss
E3=M[-2]["e"];W3=(E3+.12,E3+.36,E3+.60);scene_=scene
def scene(c,i,t):
    if E3<t<M[-1]["s"]:lik_.TX.append((lambda c,tt:lss(c,t,W3,M[-1]["s"]-.34,540,190,.86,1,"FOLLOW"),0,0,0,t,0,0,0))
    return scene_(c,i,t)
if __name__=="__main__":
    json.dump(dict(EV,SH=SH),open("ev.json","w"));go(scene,SH,cam)
