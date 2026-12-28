from rekviziti import *
from petlja import zaj
from math import atan2
M,END=zaj();GY=1455
PIL=folk(S3,hx("241c1e"),hx("8a6a42"),top="uniform",hat="coif",hcol=hx("7a4c2c"),trous=1,leg=hx("7a6040"),boot=hx("3a2a24"),iris=hx("4a2e1e"));PIL["bezkose"]=1
DR=[dict(KAPT,beard=None,must=hx("6a4a30"),hair=hx("6a4a30"),mw=1.6),dict(KAPT,beard=hx("b8b2ac"),hair=hx("b8b2ac"),skin=S2,fat=1.12)]
def naocare(c,x,y,s,dx=0):
    """goggles pushed up on the leather helmet"""
    c.save();c.translate(x,y);c.scale(s,s);tap(c,[(-96,-96),(0,-112),(98,-94)],20,hx("3a2618"),1,1,1)
    for q in(-26,48):obj(c,lambda:E(c,q+dx,-104,37,29),hx("bfe4f0"),hx("3a2618"),9,lambda:soft(c,q-10+dx,-114,14,10,(1,1,1),.95))
    c.restore()
def pilot(c,x,y,s,t,F,**k):
    """y = the ground line, like person()"""
    fl=k.get("fl",1);person(c,(x,y),s,PIL,t,F,shad=k.pop("shad",0),seed=4,**k);naocare(c,x+4*s*fl,y-800*s-abs(0)*s+3*s*sin(0),s,6*fl)
def trup(c,t):
    """the front of the plane that the pilot sits in"""
    g=hx("74946a");ln=hx("243022");dy=6*sin(t*3)-90
    c.save();c.translate(0,dy);q=abs(sin(t*37));obj(c,lambda:(path(c,[(-160,1010),(60,985,150,1000,200,1012),(640,1012),(760,990,930,1030,985,1100),(960,1190,800,1240,560,1244),(200,1244,0,1230,-160,1200)]),c.close_path()),g,ln,8,lambda:(soft(c,440,1240,700,70,shc(g,.7),.95),soft(c,560,1040,480,20,lic(g,.6),.8)))
    obj(c,lambda:(path(c,[(640,1012),(668,900),(760,1004)]),c.close_path()),hx("d4eef6"),ln,7,lambda:soft(c,676,960,10,40,(1,1,1),.9));obj(c,lambda:E(c,250,1122,62,62),hx("e0453a"),hx("5a1418"),6);obj(c,lambda:(path(c,[(330,1130),(620,1130),(560,1200),(180,1216)]),c.close_path()),mix(g,shc(g,.5),.35),ln,7);obj(c,lambda:E(c,992,1102,30,46),hx("d8c89a"),ln,7);c.new_path();E(c,1016,1102,15,230);c.set_source_rgba(1,1,1,.35);c.fill();tap(c,[(1016,1102-224*q-8),(1016,1102),(1016,1102+224*q+8)],13,hx("4a4a44"),1,1,1);c.restore()
def oblaci(c,t,v=260):[cloud(c,1300-((t*v*(1+.3*j)+j*520)%1700),y,s) for j,(y,s) in enumerate(((520,230),(760,180),(610,150)))]
def bomba(c,x,y,s=1,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);obj(c,lambda:(path(c,[(-14,-34),(-26,-58),(26,-58),(14,-34)]),c.close_path()),hx("6a7480"),SL,4);obj(c,lambda:E(c,0,0,22,40),hx("4a5462"),SL,4.5,lambda:soft(c,-8,-10,6,18,(1,1,1),.6));c.restore()
SX,SY,SS=540,1130,1.05
def kapkrov(c,t,q=1,F=None,ra=None,la=None):
    """the captain on the roof of the ship"""
    if q>.02:c.save();c.translate(SX+20,SY-238*SS);c.rotate(.012*sin(t*1.4));c.scale(1,q);person(c,(0,0),.42,KAPT,t,F or ex("shock" if int(t*1.6)%2 else "worry",mo=.6,look=(.9*sin(t*2.6),-.75)),ra=ra or(206,-20+40*sin(t*13)),la=la or(-206,-20+40*cos(t*13)),rh="mah",lh="mah",seed=3,shad=0);c.restore()
PL=((-60,470,.62,250),(330,410,.74,230),(760,520,.60,270))
def napad(c,t,a=1):
    """planes and bombs around the ship; works for t below 0 too (end of the video)"""
    for j,(x,y,s,v) in enumerate(PL):plane(c,x+v*t,y,s,t+j,.05*sin(t*2+j))
BO=((-.62,120),(-.25,960),(.10,300),(.55,890),(.95,60),(1.35,1010),(1.7,190))
def bombe(c,t):
    for j,(b,x) in enumerate(BO):
        u=(t-b)/.75
        if 0<u<1 and t>-1.0:bomba(c,x-60*(1-u),520+660*u*u,1.0,.3*(1-u))
        if u>=1:splash(c,x,1190,(t-b-.75)*1.2,.95)
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"so"),g(0,"sails",0,.03),M[1]["s"]-.06,M[2]["s"]-.06,M[3]["s"]-.06,M[4]["s"]-.06,g(4,"other",0,.20),g(4,"until"),M[5]["s"]-.06,g(5,"pilot",0,.18),M[6]["s"]-.06,M[7]["s"]-.06,M[8]["s"]-.06,g(8,"he's"),g(8,"but"),g(8,"because"),M[9]["s"]-.06,g(9,"two"),M[10]["s"]-.06,g(10,"and",1),M[11]["s"]-.06,M[12]["s"]-.06,g(12,"pulls",0,.3),M[13]["s"]-.06,M[14]["s"]-.06,M[15]["s"]-.06]
EV=dict(cov=SH[1]+.10,isl=g(0,"island",0,.1),night=SH[2],cut=M[1]["s"],which=M[2]["s"],all=M[3]["s"],leave=g(4,"leave",0,.5),axe=[SH[7]+.14+.26*q for q in range(3)],fall=SH[7]+.74,crash=SH[7]+1.12,bush=[SH[8]+.08+q*.17 for q in range(11)],still=g(5,"nobody"),look=g(5,"looks"),noth=M[6]["s"],engine=g(7,"starts"),gone=g(7,"disappears"),again=g(8,"island",0,.1),wasnt=g(8,"wasn"),dont=g(8,"don"),says=g(8,"says"),bel=g(8,"who"),stupid=g(9,"stupid"),sunk=g(9,"bottom"),out=g(10,"run"),open=g(10,"open"),worse=g(10,"worse",0,.5),throw=g(11,"throw"),run=M[11]["e"]-.40,day9=g(12,"nine",0,.05),aus=g(12,"australia"),half=g(12,"half"),mus=g(13,"museum"),walk=g(13,"walk"),notr=g(14,"no",0,.04),back=SH[26]+.55)
def cam(i,t,u,d):
    q=u/d;s=sm(q);j=(0,0)
    if i==0:z=[shake(t-b-.75,16,.3) for b,_ in BO];return 1.0+.05*s,540,960,0,sum(a for a,_ in z)*(t>.05),sum(b for _,b in z)*(t>.05)
    if i==1:return 1.02+.06*s,540,1000,0,0,0
    if i==2:return 1.05,540+20*sin(t),1000,.02*sin(t*1.6),0,0
    if i==3:return 1.03+.07*s,540,960,0,0,0
    if i==4:return 1.14,560,960,0,0,0
    if i==5:j=shake(t-SH[5],14,.3);return 1.05+.14*s,540,860,0,*j
    if i==6:return 1.02+.04*s,540,1000,0,0,0
    if i==7:z=[shake(t-a,10,.2) for a in EV["axe"]];k=shake(t-EV["crash"],24);return 1.03,540,960,0,sum(a for a,_ in z)+k[0],sum(b for _,b in z)+k[1]
    if i==8:return 1.02+.06*s,540,1000,0,0,0
    if i==9:return 1.0+.10*s,540,1040,0,0,0
    if i==10:return 1.02+.04*s,520,980,.012*sin(t*2),0,0
    if i==11:return 1.16+.05*s,500,860,.012*sin(t*2),0,0
    if i==12:j=(5*sin(t*70),4*cos(t*61)) if EV["engine"]<t<EV["gone"]+.4 else (0,0);return 1.03,540,1000,0,*j
    if i==13:return 1.02+.05*s,520,980,.012*sin(t*2),0,0
    if i==14:return 1.0+.04*s,540,960,0,0,0
    if i==15:return 1.10+.10*s,480,840,.010*sin(t*2),0,0
    if i==16:return 1.02+.05*s,540,960,0,0,0
    if i==17:return 1.02+.05*s,540,960,0,0,0
    if i==18:return 1.12-.10*s,540,1040,0,0,0
    if i==19:return 1.10-.10*s,540,1000,0,0,0
    if i==20:return 1.0+.12*sm(dr(t,EV["worse"],.5)),540,1060,0,0,0
    if i==21:return 1.03,540,1000,.02*sin(t*3),0,0
    if i==22:return 1.05,540,1000,.03*sin(t*4),0,0
    if i==23:return 1.03+.03*s,540,1000,0,0,0
    if i==24:return 1.0+.03*s,540,1000,0,0,0
    if i==25:return 1.0+.06*s,540,960,0,0,0
    return 1.0,540,960,0,0,0
WHIP.update({3,6,9,13,17,19,24})
def dan(c,t,k="day"):back(c,t,k)
def pecina(c):pass
def ribe(c,t):
    for j,(x,y,s_,cc,v) in enumerate(((100,700,1.0,"f0a03a",120),(700,560,.8,"e86a5a",-90),(400,1000,.9,"f4d25a",100),(900,860,1.2,"6ac0b0",-130),(250,1330,.7,"f0a03a",-80))):
        X=(x+v*t)%1300-110;f=1 if v>0 else -1;c.save();c.translate(X,y+12*sin(t*3+j));c.scale(s_*f,s_);k=hx(cc);wg=10*sin(t*12+j);obj(c,lambda:(path(c,[(-36,0),(-78,-30+wg),(-70,0),(-78,30+wg)]),c.close_path()),k,shc(k,.7),4);obj(c,lambda:E(c,0,0,48,28),k,shc(k,.7),4,lambda:soft(c,0,-12,30,8,lic(k,.7),.8));c.new_path();E(c,24,-6,7,7);c.set_source_rgb(1,1,1);c.fill();c.new_path();E(c,26,-6,3.5,3.5);c.set_source_rgb(.1,.1,.15);c.fill();c.restore()
def dno(c,t):
    grad(c,[(0,"3a9ab4"),(.5,"1c5c86"),(1,"0c2a52")],(-100,-100,1300,2200))
    for j in range(5):x=80+j*230+30*sin(t*.7+j);fillp(c,[(x,-100),(x+90,-100),(x+330,1500),(x+60,1500)],(1,1,1),.07)
    c.new_path();path(c,[(-100,1330),(200,1270,420,1330,600,1310),(860,1280,1000,1330,1200,1290),(1200,2000),(-100,2000)]);c.close_path();c.set_source_rgb(*hx("8a8a6a"));c.fill();soft(c,540,1500,800,200,hx("4a5a5a"),.7)
    ship(c,300,1240,.62,0,0,0,.30,0,seed=1);ship(c,800,1150,.56,0,0,0,-.42,0,seed=2)
    for x,h in((60,150),(520,120),(560,180),(1010,160)):tap(c,[(x,1420),(x+24*sin(t*2+x),1420-h*.6),(x-16+30*sin(t*2+x+1),1420-h)],18,hx("2f7a5a"),1,1,.3)
    for j in range(16):h=(t*.45+j/16)%1;c.new_path();c.arc((330 if j%2 else 780)+40*sin(j*3+t*2),1130-900*h,6+j%4*4,0,2*pi);c.set_source_rgba(.8,.95,1,.6*(1-h));c.set_line_width(4);c.stroke()
    ribe(c,t)
def mol(c,x=0,y=0,natpis=1):
    """the pier in front of the museum ship"""
    c.save();c.translate(x,y);[obj(c,lambda:c.rectangle(q,1400,44,560),hx("7a5434"),hx("33200f"),6) for q in(60,350,690,980)];wood(c,-140,1340,1360,74,hx("b8875a"),0,2);c.restore()
def tabla2(c,x,y,q,a,b):
    if q>.02:c.save();c.translate(x,y);c.scale(q,q);tap(c,[(0,0),(0,130),(0,250)],22,hx("5a3a20"),1,1,1);obj(c,lambda:c.rectangle(-190,-120,380,190),hx("f4ead2"),hx("4a3018"),9);txt(c,a,0,-54,70,hx("c0392f"));txt(c,b,0,22,62,CR);c.restore()
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:
        back(c,t,"war");napad(c,t);ship(c,SX,SY,SS,t,0,0);kapkrov(c,t);sea(c,t,"war");bombe(c,t);Lb("NOWHERE TO HIDE",540,290,118,t,-1,YL);return WR()
    if i==1:
        back(c,t,"day");k=EV["cov"];cv=cl((t-k)/1.15);pa=sm(dr(t,k+.3,.9));bo=-26*abs(sin((t-EV["isl"])*9))*math.exp(-max(0,t-EV["isl"])*5)*(t>EV["isl"]);ship(c,SX,SY+bo,SS,t,cv,pa);sea(c,t,"day");[list_(c,SX+x,SY-120,t-k-.18*j,9,j,.8) for j,x in enumerate((-280,0,260,-120,150))];Lb("...AN ISLAND?!",540,290,138,t,EV["isl"],GR);return DA()
    if i==2:
        back(c,t,"night");x=250+330*u;ostrvo(c,t,x,1130-14*abs(sin(t*5)),.95,rot=-.04+.05*sin(t*5));eyes(c,x+20,1000-14*abs(sin(t*5)),.62,t,.9);sea(c,t,"night");[puff(c,x-400-60*q,1200,(t*1.2+q/3)%1*.6,70,6,(.8,.88,1),q) for q in range(3)];Lb("SHHH...",540,290,170,t,EV["night"]+.05,hx("9fdcf5"));return foc(540,900,760,(.66,.70,.94),(.30,.28,.18),.34)
    if i in(3,4,5):
        ptw(c,B["beach"]);palm(c,900,1150,2.1,t,3);palm(c,90,1130,1.8,t,2);palm(c,560,1110,1.3,t,1) if i!=5 else 0
        if i==3:
            q=sk(t,SH[3]+.10,.22,.12,.15);person(c,(330,GY),.98,KAPT,t,ex("shout",t,t<M[1]["e"],look=(.9,-.3)),ra=ap((140,440),(262,60),q),rh="pok",seed=3,lean=.06*q);person(c,(800,GY),.86,MORN[1],t,ex("wow",look=(-.9,-.3) if u<.8 else (.6,-.9)),fl=-1 if u<.8 else 1,seed=3);Lb("NEW ORDER",540,290,160,t,SH[3]+.05,YL)
        elif i==4:person(c,(560,1500),1.12,MORN[1],t,ex("worry",t,1,look=(-.9,-.2)),fl=-1,ra=(190,250),rh="mah",la=(-190,250),lh="mah",seed=3);Lb("?",850,560,260,t,SH[4]+.05,CR)
        else:person(c,(540,1640),1.36,KAPT,t,ex("angry",t,1,look=(.35,0),mo=.4),seed=3,shad=0,lean=.04);Lb("EVERY TREE.",540,290,156,t,EV["all"]+.45,GR)
        return DA(540,900,660)
    if i==6:
        back(c,t,"day");c.save();ship(c,250,1090,.92,t,0,0);person(c,(330,1052),.40,KAPT,t,ex("angry",look=(.9,0)),ra=(206,60+30*sin(t*12)),rh="mah",seed=3,shad=0);c.restore();sea(c,t,"day",1160);camac(c,560+210*u,1290,1.30,t,1);Lb("HE'S CRAZY",540,290,160,t,SH[6]+.55,RED,EV["leave"]);Lb("WE QUIT!",540,290,176,t,EV["leave"],RED);return DA(600,1100,700)
    if i==7:
        ptw(c,B["beach"]);ax=EV["axe"];fl_=EV["fall"];last=max([z for z in ax if z<=t],default=-9);nx=min([z for z in ax if z>t],default=99);up=(sm((nx-t)/.09) if nx-t<.09 else sm(1-(nx-t-.09)/.15) if nx-t<.24 else 0) if nx<99 else 0;im=math.exp(-(t-last)*12) if last>0 else 0;q=cl((t-fl_)/(EV["crash"]-fl_));fall=1.38*q*q*q
        palm(c,930,1150,2.0,t,3);palm(c,70,1130,1.6,t,2);soft(c,640,1404,150,22,(.1,.07,.1),.5);c.save();c.translate(640,1400);c.rotate(fall+.05*im*sin(t*60));palm(c,-20,0,3.1,t if q==0 else fl_,1);c.restore()
        sek=lambda c,x,y,a,b:(c.save(),c.translate(x,y),c.rotate(1.55-1.75*up),tap(c,[(0,46),(0,-30),(0,-112)],20,hx("3a2214"),1,1,1),tap(c,[(0,46),(0,-30),(0,-108)],12,hx("c08a54"),1,1,1),obj(c,lambda:(path(c,[(-12,-118),(30,-124,54,-132,70,-142),(82,-112,82,-86,70,-58),(50,-72,30,-78,-12,-80)]),c.close_path()),hx("bcc6d4"),SL,4,lambda:soft(c,10,-82,40,16,hx("6a7688"),.8)),c.restore())
        for z in ax:shard(c,640,1060,t-z,9,hx("d8a868"),hx("4a2e1a"),520,1700,.5,int(z*10)) if 0<t-z<.5 else 0
        dn=t>fl_+.05;person(c,(372-24*sm((t-fl_)/.2)*dn,1455),.92,MORN[0],t,ex("angry",mo=.3,look=(.9,.2)) if not dn else ex("grin",look=(.9,-.2)),ra=(196,306-210*up) if not dn else (150,380),held=sek if not dn else None,la=(-30,340) if not dn else (-186,60),lh="drz" if not dn else "mah",seed=4,lean=.10*im-.10*up);[puff(c,x,1400,t-EV["crash"],120,8,hx("f0dcb0"),j,.5) for j,x in enumerate((820,960))];list_(c,1010,1330,t-EV["crash"],16,5,.9);Lb("CHOP CHOP",540,290,160,t,SH[7]+.12,GR);return DA(560,1150,640)
    if i==8:
        ptw(c,B["deck"]);bu=EV["bush"];nb=sum(t>z for z in bu);palm(c,870,1160,2.3*bk(dr(t,bu[2],.25)),t,1);palm(c,230,1170,1.9*bk(dr(t,bu[4],.25)),t,2)
        P=[(150,1420,2.0),(930,1420,2.0),(360,1520,2.2),(720,1520,2.2),(60,1280,1.7),(1010,1270,1.8),(540,1600,2.4),(230,1330,1.6),(860,1330,1.6),(770,1390,1.7),(270,1130,2.5)]
        person(c,(300,1400),.80,MORN[1],t,ex("wow",look=(.8,-.3)),seed=3,ra=(170,300),rh="mah");person(c,(560,1450),.95,KAPT,t,ex("smug" if nb<8 else "grin",look=(.7*sin(t*3),-.2)),seed=3)
        for j in sorted(range(11),key=lambda j:P[j][1]):bush(c,P[j][0],P[j][1],P[j][2]*bk(dr(t,bu[j],.24)),j,t);list_(c,P[j][0],P[j][1]-90,t-bu[j]-.06,6,j,.7)
        Lb("MORE.",540,290,190,t,SH[8]+.10,GR,bu[5]);Lb("MORE!!",540,290,230,t,bu[5],GR);return DA(560,1100,660)
    if i==9:
        back(c,t,"day");k=EV["still"]
        fillp(c,[(560,1130),(660,1060),(820,1020),(1010,1030),(1200,1010),(1200,1220),(560,1220)],hx("f2dca4"));palm(c,800,1040,1.25,t,1);palm(c,980,1050,1.5,t,2);[bush(c,x,y,s,j,t) for j,(x,y,s) in enumerate(((880,1050,.9),(1040,1060,1.1),(740,1060,.7)))]
        x=kf(t,[(SH[9]-.05,40),(SH[9]+1.25,330,"out")]);tt=t if t<k else k;ostrvo(c,tt,x,1130,.86);sea(c,t,"day",1170);t>k-.05 and eyes(c,x+30,1010,.95*bk(dr(t,k-.05,.2)),t,sin((t-k)*4)*.95);galeb(c,x-190,950+(0 if t>k+.4 else -400*(1-dr(t,k,.4))),.9,t,0 if t>k+.4 else 1) if t>k else 0
        Lb("PARKING...",540,290,156,t,SH[9]+.12,YL,k);Lb("DON'T MOVE",540,290,156,t,k,RED);return DA(420,1050,660)
    if i in(10,11,13,15):
        back(c,t,"day");oblaci(c,t);k=EV["look"]
        F,ra,fl=ex("calm",look=(.9,0)),(150,380),1
        if i==10:dn=dr(t,k,.2);F=mixx(ex("calm",look=(.9,-.1)),ex("flat",look=(-.2,1)),dn)
        elif i==11:F=ex("smug",t,t<M[6]["e"],look=(.8,.0))
        elif i==13:F=mixx(ex("smile",look=(.9,0)),ex("shock",look=(-.2,1),mo=.4),dr(t,EV["again"],.15))
        else:F=ex("worry",look=(.5*sin(t*2.4),-.5) if t<EV["says"]-.3 else (.9,0),mo=0,lid=0 if t<EV["says"]-.3 else .35)
        if i!=15:
            X=(700-150*u) if i==10 else (330+30*u) if i==11 else (620-60*u);xx=X if i!=11 else 240;ostrvo(c,t,xx,1410,.46);sea(c,t,"day",1432)
        else:sea(c,t,"day",1390)
        sg=sk(t,EV["dont"]-.1,.22,.12,.14) if i==15 else 0;wv=i==11
        pilot(c,400,1310+6*sin(t*3),.94,t,F,nolegs=1,ra=ap((140,430),(70,150),sg) if i==15 else (196,120+20*sin(t*10)) if wv else (150,400),rh="mir" if i==15 else "mah",la=(-120,430));trup(c,t)
        if i==10:Lb("JUST AN ISLAND",540,290,132,t,g(5,"sees"),GR);t>k and t<g(5,"sees")+3 and krug(c,700-150*u,1370,(t-k-.35)/.35,(1,1,1),12,120,220)
        if i==11:Lb("BYE ISLAND!",540,290,150,t,SH[11]+.05,YL)
        if i==13:Lb("WAIT.",540,290,220,t,EV["again"]+.12,RED)
        if i==15:
            if t<EV["says"]-.25:[(c.new_path(),E(c,560+m*46,420-m*26,13+m*5,13+m*5),c.set_source_rgb(1,1,1),c.fill_preserve(),c.set_source_rgb(*SL),c.set_line_width(5),c.stroke()) for m in range(3) if t>SH[15]+.2*m]
            Lb("...RIGHT?",540,290,170,t,EV["dont"]+.35,YL,EV["says"]-.2);Lb("SAY NOTHING.",540,290,140,t,EV["says"]-.1,CR)
        return DA(440,860,640)
    if i==12:
        back(c,t,"night");k=EV["engine"];go=max(0,t-k-.55);x=430+900*go*go;b=min(1,max(0,t-k)*3)
        if t<EV["gone"]+1.2:ostrvo(c,t,x-20*sm(dr(t,k+.2,.3)),1130+4*sin(t*50)*b*(go<.1),1.0,rot=-.07*sm(dr(t,k+.4,.3)));eyes(c,x+20,990,.62,t,.9) if go<.9 else 0
        sea(c,t,"night");[puff(c,x-430-80*q,1190,((t-k)*1.6+q/3)%1*.6,110,8,(.8,.88,1),q) for q in range(3)] if t>k+.3 else 0;[soft(c,x-430-j*34,1060-j*40-(t*70)%40,40+j*14,34+j*10,hx("8a90b0"),.55) for j in range(4)] if t>k else 0
        Lb("GOOD NIGHT",540,290,150,t,SH[12]+.06,hx("9fdcf5"),k);Lb("BRRRUM!",540,290,200,t,k,YL);return foc(540,900,760,(.66,.70,.94),(.30,.28,.18),.34)
    if i==14:
        k=EV["wasnt"];c.save();c.rectangle(-200,-200,1480,1150);c.clip();c.save();c.translate(0,-250);back(c,t,"day");ostrvo(c,t,540,1040,.66);sea(c,t,"day",1075);c.restore();c.restore()
        c.save();c.rectangle(-200,950,1480,1200);c.clip();c.save();c.translate(0,200);back(c,t,"day");sea(c,t,"day",1075);c.restore();c.restore();c.rectangle(-200,936,1480,28);c.set_source_rgb(*hx("fff6e4"));c.fill();c.rectangle(-200,936,1480,28);c.set_source_rgb(*SL);c.set_line_width(7);c.stroke()
        Lb("TODAY",540,260,150,t,SH[14]+.04,YL);Lb("YESTERDAY",540,1070,150,t,k-.15,CR);[Lb("?",x,1330,170,t,k+.25+.1*j,RED) for j,x in enumerate((320,540,760))];return DA(540,900,900)
    if i==16:
        ptw(c,B["beach"]);palm(c,960,1120,1.6,t,2);k=EV["bel"];pilot(c,205,GY,.90,t,ex("worry",t,1,look=(.9,-.1)) if t<k+.1 else ex("sad",look=(.3,.7)),shad=1,ra=(190,300+14*sin(t*14)) if t<k+.1 else None,rh="mah")
        [pilot(c,x,GY-22*abs(sin(t*9+j)),.86,t+j*.7,ex("laugh",look=(-.6,0)),fl=-1,shad=GY,ra=(120,330) if j else (232,120),rh="mah" if j else "pok",la=(-120,340),lh="mah",lean=-.10+.05*sin(t*18+j)) for j,x in enumerate((610,890))]
        bubble(c,380,480,640,190,220,680,["THE ISLAND","FOLLOWED ME!"],70,hx("c0392f"),cl((t-SH[16]-.02)/.25)) if t<k+.25 else 0;Lb("HA HA HA!",540,330,190,t,k+.25,YL);return DA(560,950,680)
    if i==17:
        ptw(c,B["deck"]);k=EV["stupid"];[person(c,(x,GY-18*abs(sin(t*9+j))),.92,DR[j],t+j*.6,ex("laugh",look=(.6*(-1)**j,0)) if t>SH[17]+.5 else ex("grin",look=(.9*(-1)**j,0)),fl=1-2*j,ra=(120,330) if j else (236,130+20*sin(t*9)),rh="mah" if j else "pok",la=(-120,340) if j else None,lh="mah",seed=j+5,lean=-.05+.05*sin(t*17+j),shad=GY) for j,x in enumerate((310,770))]
        bubble(c,540,440,860,180,330,650,["TREES? ON A SHIP?!"],74,hx("c0392f"),cl((t-k+.3)/.25));return WR(540,950,640)
    if i==18:
        dno(c,t);Lb("2 DAYS LATER",540,290,144,t,SH[18]+.05,YL,EV["sunk"]);Lb("OOPS.",540,290,220,t,EV["sunk"],RED);return foc(540,1000,800,(.66,.78,.90),(.14,.20,.18),.42)
    if i in(19,20):
        back(c,t,"day");k=EV["out"]
        if i==19:
            X=330-190*u;c.save();c.translate(X,1140);fillp(c,[(-210,20),(-120,-50),(20,-70),(140,-40),(220,20)],hx("f2dca4"));palm(c,0,-60,1.1,t,1);bush(c,-70,-40,.8,1,t);c.restore();x=640-20*u;q=sm(dr(t,EV["open"]-.2,.4));ostrvo(c,t,x,1130,.80);eyes(c,x+20,1010,.80,t,-.9 if t<EV["open"] else .9*sin(t*4),ex("worry",mo=0,look=(-.9,0)) if t<EV["open"] else ex("shock",mo=.4,look=(.9*sin(t*4),0)));sea(c,t,"day",1175);Lb("LAST ISLAND",540,290,144,t,k-.3,YL,EV["open"]);Lb("UH-OH.",540,290,210,t,EV["open"],RED)
        else:
            z=EV["worse"];ostrvo(c,t,540,1130,.74);eyes(c,560,1016,.74,t,.9*sin(t*3),ex("worry",mo=0,look=(.9*sin(t*3),-.7)));sea(c,t,"day",1170)
            for j,(a,b) in enumerate(((-1,150),(1,930),(-1,170),(1,910))):
                y=(700,700,1360,1360)[j];q=sk(t,SH[20]+.45+.22*j,.2,.1,.2);h=16*sin(t*9+j)
                if q>.03:c.save();c.translate(b,y);c.rotate(atan2(1090-y,540-b));c.scale(1.3*q,1.3*q);fillp(c,[(-90+h,-28),(20+h,-28),(20+h,-62),(100+h,0),(20+h,62),(20+h,28),(-90+h,28)],RED);c.set_line_width(8);c.new_path();path(c,[(-90+h,-28),(20+h,-28),(20+h,-62),(100+h,0),(20+h,62),(20+h,28),(-90+h,28)]);c.close_path();c.set_source_rgb(*hx("3a0e12"));c.stroke();c.restore()
            Lb("TOTALLY NORMAL",540,290,124,t,SH[20]+.12,GR,z);Lb("WORST HIDING SPOT",540,290,106,t,z,RED)
        return DA(540,1050,700)
    if i==21:
        back(c,t,"war");k=EV["throw"];cv=1-cl((t-k-.05)/.95);r=EV["run"];go=max(0,t-r);x=500-24*sm(dr(t,r-.2,.2))+700*go*go;bo=-26*abs(sin(t*6));ship(c,x,1130+bo,1.0,t,cv,cv,rot=-.05*sm(dr(t,r-.1,.3)));sea(c,t,"war")
        n=18
        for j,(a,b,kk) in enumerate(GREEN+PALM):
            z=k+.05+.95*(1-(j if j<14 else (j-14)*4+1.5)/(n*1.15));h=t-z
            if 0<h<.62:
                v=-1 if j%2 else 1;X=x+a+v*430*h;Y=1130+b-520*h+1150*h*h;c.save();c.translate(X,Y);c.rotate(v*6*h);(palm(c,-20,60,kk*.95,t,j) if j>=14 else bush(c,0,20,kk,j,t));c.restore();0
        for j,(a,b,kk) in enumerate(GREEN+PALM):
            h=t-(k+.05+.95*(1-(j if j<14 else (j-14)*4+1.5)/(n*1.15)));splash(c,500+a+(-1 if j%2 else 1)*260,1210,h-.58,.42) if h>.58 else 0
        [puff(c,x-420-80*q,1190,((t-r)*1.8+q/3)%1*.6,110,8,(1,1,1),q) for q in range(3)] if t>r else 0;Lb("PLAN B:",540,290,170,t,SH[21]+.05,YL,r-.1);Lb("RUN!!!",540,290,240,t,r-.1,RED);return WR()
    if i==22:
        n=1+int(cl(u/(d*.72))*8);kk="night" if (int(u/(d*.72)*16)%2 and n<9) else "day";back(c,t,kk);ship(c,SX,SY-34*abs(sin(t*7)),.92,t,0,0,rot=.09*sin(t*7));sea(c,t*3,kk);[puff(c,150-60*q,1190,(t*2+q/3)%1*.6,90,8,(1,1,1),q) for q in range(3)];Lb("DAY "+str(n),540,290,220,t,-1,YL);return DA() if kk=="day" else foc(540,900,760,(.66,.70,.94),(.30,.28,.18),.34)
    if i==23:
        back(c,t,"day");x=kf(t,[(SH[23]-.05,-120),(SH[23]+1.1,330,"out")]);ship(c,x,1120,.88,t,0,0,rot=.02);k=EV["half"]
        [person(c,(x+q*92+150,1086),.36,P_,t,ex("laugh" if int(t*3+q)%2 else "grin",look=(.8,0)),ra=(206,-30+40*sin(t*12+q)),la=(-206,-30+40*cos(t*12+q)),rh="mah",lh="mah",seed=q+3,shad=0) for q,P_ in enumerate((KAPT,MORN[0],MORN[1]))];sea(c,t,"day",1165)
        c.new_path();path(c,[(380,2050),(470,1650,560,1420,720,1310),(860,1230,1040,1240,1260,1235),(1260,2050)]);c.close_path();c.set_source_rgb(*hx("e8a868"));c.fill_preserve();c.set_source_rgba(1,1,1,.8);c.set_line_width(14);c.stroke();soft(c,1000,1500,320,160,hx("c07a48"),.6);roo(c,890,1210,.95,t);Lb("AUSTRALIA!",540,290,170,t,EV["aus"]-.3,YL,k);Lb("WE MADE IT",540,290,160,t,k,GR);return DA(560,1000,680)
    # museum, and the way back to the first picture; everything on t-END so the last picture is the first one
    T=t-END
    if i in(24,25):
        back(c,T,"day");ship(c,SX,SY,SS,T,0,0);sea(c,T,"day");mol(c)
        if i==24:
            person(c,lambda t:(kf(t,[(SH[24],-140),(SH[24]+1.5,150,"out")]),1400),.62,DIGGER,t,ex("smile",look=(.9,-.2)),walk=1-dr(t,SH[24]+1.3,.2),seed=2);person(c,(SX+190*SS,SY-40*SS),.36,RADN[2],t,ex("grin",look=(.5*sin(t*2),0)),ra=(206,-20+30*sin(t*11)),rh="mah",seed=4,shad=0) if t>EV["walk"]-.1 else 0
            [person(c,(x,1400-30*abs(sin(t*7+j))),.44,KID[j],t,ex("laugh",look=(.6,-.6)),ra=(196,-10),la=(-196,-10),rh="mah",lh="mah",seed=j+2,shad=1400) for j,x in enumerate((330,860))];tabla2(c,620,1180,bk(dr(t,EV["mus"],.25))*.9,"MUSEUM","OPEN TODAY");Lb("REAL SHIP",540,290,170,t,EV["mus"]+.2,YL)
        else:
            tabla2(c,300,1150,1.25,"NO TREES","SINCE 1942") if 0 else 0;person(c,(790,1400),.80,DIGGER,t,ex("sad",look=(-.8,-.3)),fl=-1,ra=(180,300),la=(-180,300),rh="mah",lh="mah",seed=2);tabla2(c,300,1130,bk(dr(t,EV["notr"],.2))*1.25,"TREES","NOT INCLUDED");Lb("0 TREES",540,290,190,t,EV["notr"]+.1,RED,M[14]["e"]+.14)
        return DA()
    e=sm(cl((T+1.05)/.80));back(c,T,"day")
    if e>0:c.push_group();back(c,T,"war");c.pop_group_to_source();c.paint_with_alpha(e)
    c.save();c.translate(-900*(1-sm(cl((T+1.4)/.85))),0);napad(c,T);c.restore();ship(c,SX,SY,SS,T,0,0);kapkrov(c,T,bk(dr(T,-.75,.3)));sea(c,T,"day")
    if e>0:c.push_group();sea(c,T,"war");c.pop_group_to_source();c.paint_with_alpha(e)
    bombe(c,T);oy=760*sm(cl(u/.45))
    if oy<750:mol(c,0,oy);tabla2(c,300,1130+oy,1.25,"TREES","NOT INCLUDED");person(c,(790,1400+oy),.80,DIGGER,t,ex("wow",look=(-.5,-.8)),fl=-1,seed=2)
    Lb("NOWHERE TO HIDE",540,290,118,t,END-.62,YL);l=lambda a,b:a+(b-a)*e;return foc(540,1060,680,(l(.84,.78),l(.84,.70),l(.90,.82)),(l(.26,.34),l(.21,.24),.12),l(.28,.32))
# LIKE, SHARE, FOLLOW in the pause between the last line and the loop line (lik/pauza.py makes the pause)
import lik as lik_
from lss import lss
E3=M[-2]["e"];W3=(E3+.12,E3+.36,E3+.60);scene_=scene
def scene(c,i,t):
    if E3<t<M[-1]["s"]:lik_.TX.append((lambda c,tt:lss(c,t,W3,M[-1]["s"]-.34,540,190,.86,1,"FOLLOW"),0,0,0,t,0,0,0))
    return scene_(c,i,t)
if __name__=="__main__":
    json.dump(dict(EV,SH=SH,BO=BO),open("ev.json","w"));go(scene,SH,cam)
