"""people, places and things of the dancing plague (wide format)"""
import sys;sys.path.insert(0,"../lik")
from siroko import *
import lik,lik3
GY=950;INK=hx("2a2028");LN=hx("3a2618");BT=.40                       # BT = one beat of the band
hd=lambda x,s=.76,y=GY:(x,y-740*s)
_h0=lik3.hat
def hat(c,P,a,b,layer):
    """"bareta": the wide soft cap of 1518, P["pero"] a feather"""
    if P.get("hat")!="bareta":return _h0(c,P,a,b,layer)
    if layer!=1:return
    L=mx.LW;col=P["hcol"];ln=lin(col);sd=shc(col);lt=lic(col);h=P["hair"];w=P.get("w",1)
    obj(c,lambda:(path(c,[(-90*w,-62),(-95*w,-20,-90*w,8,-80*w,26),(-66,10,-64,-22,-50,-62)]),c.close_path()),h,dkn(h,.38),L)
    if P.get("pero"):obj(c,lambda:(path(c,[(60,-130),(120,-190,190,-190,214,-150),(190,-160,150,-130,84,-96)]),c.close_path()),P["pero"],lin(P["pero"]),L,lambda:tap(c,[(70,-112),(130,-160),(200,-158)],4,shc(P["pero"],.5),.9,1,1))
    obj(c,lambda:(path(c,[(-100,-70),(-150,-96,-140,-150,-80,-164),(-30,-178,50,-178,96,-160),(146,-140,140,-92,104,-70),(50,-90,-50,-90,-100,-70)]),c.close_path()),col,ln,L,lambda:(soft(c,-110,-100,70,50,sd,.95),soft(c,50,-148,60,18,lt,.8),[tap(c,q,5,sd,.7) for q in([(-70,-88),(-60,-120),(-30,-140)],[(20,-92),(30,-120),(60,-136)])]))
    obj(c,lambda:(path(c,[(-104,-78),(-50,-100,50,-100,108,-76),(116,-62,112,-46,100,-40),(50,-64,-46,-64,-98,-36),(-112,-46,-114,-64,-104,-78)]),c.close_path()),lic(col,.18),ln,L,lambda:soft(c,-90,-50,40,16,sd,.8))
lik3.hat=hat
# ---------------------------------------------------------------- people
def zn(skin,h,col,**k):return folk(skin,hx(h),hx(col),**{**dict(top="dress",fem=1,w=.94,hat="coif",hcol=hx("f6f0e2"),boot=hx("5a3a2a"),leg=hx("e8d8c4"),iris=hx("5a7a9a")),**k})
def mu(skin,h,col,**k):return folk(skin,hx(h),hx(col),**{**dict(top="tunic",hem=610,leg=hx("6a5648"),boot=hx("5a3a2a"),iris=hx("6a5030"),belt=hx("6a4128")),**k})
HANS=mu(S1,"8a4f28","3f7a6a",hat="short",top="apron",leg=hx("8a6a4a"),iris=hx("4a7a5a"),es=1.06)
HANS2=dict(HANS,beard=hx("8a5a38"),bcol=hx("7a4a2a"),skin=mix(S1,hx("c8a890"),.35))            # after days on the stage
ZENA=zn(S3,"6a3e28","4a6a9a",sal=hx("f0e4cc"),iris=hx("4a6a8a"))
TROF=zn(S1,"c8802e","b8483e",sal=hx("f2dfb8"),iris=hx("5a8a5a"),long_hair=1)
MUZT=mu(S2,"4a3628","7a6a9a",hat="bareta",hcol=hx("5a4a6a"),must=hx("4a3628"),mw=1.1)
OTTO=mu(S2,"5a3a24","a8583a",hat="short",top="tunic",fat=1.55,must=hx("5a3a24"),mw=1.9,leg=hx("4a4250"),hem=600,collar=hx("e8dcc0"))
DOK=[folk((S2,S1,S3)[j],hx(("c8c0b8","6a5a50","d8d2c8")[j]),hx(("3a3a52","5a2f3a","2f4a46")[j]),top="coat",hat="bareta",hcol=hx(("2a2a3a","3e1f28","1f3230")[j]),beard=(hx("d8d0c8"),None,hx("e4ded6"))[j],must=(None,hx("6a5a50"),None)[j],glass=j==1,iris=hx("5a6a7a"),boot=hx("2a2228"),leg=hx("3a3240"),long=(.9,.0,.5)[j]) for j in range(3)]
VEC=[folk((S1,S2,S3)[j],hx(("8a8078","5a4434","b8b0a8")[j]),hx(("7a2f36","4a3a62","6a5a2e")[j]),top="coat",hat="bareta",hcol=hx(("4a1a20","2e2440","3e3418")[j]),fat=(1.35,1.1,1.25)[j],beard=(None,hx("5a4434"),None)[j],must=(hx("8a8078"),None,hx("b8b0a8"))[j],mw=1.3,iris=hx("5a6a7a"),boot=hx("2a2228"),leg=hx("3a3240")) for j in range(3)]
SVES=folk(S2,hx("b8b0a8"),hx("e8e0d0"),top="dress",hat="short",sal=hx("7a4a9a"),beard=hx("c8c0b8"),iris=hx("6a7a8a"),boot=hx("3a2a28"),trim=GOLD)
SVIR=[mu((S1,S3,S2,S1)[j],("3a2a22","c89a50","6a3e24","2a2224")[j],("c8a030","b84038","3a78a8","6a8a3a")[j],hat="bareta",pero=hx(("f6f0e2","f2c840","e85a4a","f6f0e2")[j]),hcol=hx(("b84038","2f5a8a","c8902a","8a3040")[j]),must=(hx("3a2a22"),None,hx("6a3e24"),None)[j],leg=hx(("b84038","e0cfa0","b84038","e0cfa0")[j])) for j in range(4)]
PEK=mu(S3,"b8803e","d8c8a8",top="apron",hat="bareta",hcol=hx("f6f0e2"),fat=1.25,leg=hx("8a7a62"))
KRC=mu(S2,"4a3628","7a4a3a",top="apron",hat="bareta",hcol=hx("8a5a3a"),must=hx("4a3628"),mw=1.5,fat=1.2)
KOC=folk(S2,hx("5a4030"),hx("5a5040"),hat="hood",hcol=hx("5a5040"),mantle=hx("5a5040"),must=hx("5a4030"),iris=hx("5a6a4a"),leg=hx("4a4038"),boot=hx("3a2a22"))
MAJ=zn(S2,"3a2a22","6a8a4a",sal=hx("e8d8b0"))
# the town: many different people
NAR=[mu(S1,"3a2a22","8a5a3a",hat="curls"),zn(S3,"c8923e","a84a5a"),mu(S2,"6a4a30","4a6a8a",hat="bareta",hcol=hx("8a3a32"),beard=hx("6a4a30")),zn(S2,"4a3024","c89a3a",sal=hx("f2e6cc")),mu(S3,"c88a3e","6a8a4a",hat="short"),zn(S1,"7a3e22","5a8a82",hcol=hx("e8d0c8")),mu(S1,"b8b0a8","6a5a7a",hat="bareta",hcol=hx("4a4a5a"),beard=hx("c8c0b8"),fat=1.15),zn(S1,"2e2420","8a5a8a",hcol=hx("f0e0b8")),mu(S2,"2e2420","b8743a",hat="short",must=hx("2e2420")),zn(S3,"d8a850","4a7aa0",sal=hx("e8c8b0")),mu(S3,"8a5a34","9a3e36",hat="hood",hcol=hx("7a6a4a")),mu(S1,"5a3a28","5a7a6a",hat="krzno",hcol=hx("6a4a7a"),krzcol=hx("c8b89a"))]
def P(c,x,who,t,F,s=.76,y=GY,**k):
    for a,h in(("la","lh"),("ra","rh")):                                  # a hand that hangs down is relaxed, it never points at the floor
        if k.get(a) and k[a][1]>395 and k.get(h) in("pok","mah") and not k.get("held" if h=="rh" else "heldl"):k[h]="mir"
    person(c,x if callable(x) or isinstance(x,tuple) else (x,y),s,who,t,F,**k)
IZM=lambda t,j=0:ex("worry",look=(.3*sin(t*2+j),-.3),mo=.22+.2*abs(sin(t*3.1+j)),lid=.35)                 # worn out, open mouth
def igra(c,x,who,t,F=None,v=0,s=.76,y=GY,seed=1,amp=1.,fl=1,bt=None,**k):
    """somebody who dances: v = way of moving, one step on every beat"""
    b=bt or BT;q=t/b+seed*.5;h=abs(sin(pi*q));sw=sin(pi*q/1.0);s2=sin(pi*q*.5+seed);A=amp
    X=lambda u_:(x+A*30*s*sin(pi*(u_/b+seed*.5)*.5+seed),y-A*34*s*abs(sin(pi*(u_/b+seed*.5))))
    if v==0:la,ra=(-196-16*s2,92+A*34*sw),(196-16*s2,92-A*34*sw)                                          # both arms up
    elif v==1:la,ra=(-206,120+A*40*sw),(150,392)                                                           # one up, one at the side
    elif v==2:la,ra=(-214+A*30*s2,300+A*30*sw),(214+A*30*s2,300-A*30*sw)                                    # swinging at the sides
    elif v==3:la,ra=(-176+A*30*s2,420),(176+A*30*s2,420)                                                  # arms hang, hardly any strength
    else:la,ra=(-150,392),(206,120-A*40*sw)
    kw=dict(la=la,ra=ra,lh="mah",rh="mah",lean=A*(.10 if v!=3 else .15)*s2,head=A*(.10*sin(pi*q*.5+seed+1) if v!=3 else .22*sin(pi*q*.5+seed+1)),walk=.95*A,sp=pi/b/10.5/1.0,seed=seed,fl=fl,shad=y+4*s);kw.update(k)
    P(c,X,who,t,F or IZM(t,seed),s=s,y=y,**kw)
def lok(x,y,s,lx,ly,fl=1):return x+fl*s*lx,y+s*(ly-800)                     # a point of the body on the screen
def svira(c,x,y,j,t,s=.72,on=1,fl=1,F=None):
    """musician: 0 drum, 1 pipe, 2 horn"""
    q=abs(sin(pi*t/BT))*on;F=F or (ex("grin",look=(.5,0),mo=.3) if j==0 else ex("smile",look=(.5,0),mo=0,lid=.3*q))
    if j==0:
        a,b_=sin(pi*t/BT),-sin(pi*t/BT);h=lambda z:332-54*max(0,z)*on
        P(c,x,SVIR[0],t,F,s=s,y=y,fl=fl,la=(-96,h(a)),ra=(104,h(b_)),lh="drz",rh="drz",heldl=drz_(lambda c,x,y:palica(c,x+2,y,pi-.55)),held=drz_(lambda c,x,y:palica(c,x-2,y,pi+.55)),head=.06*sin(pi*t/BT)*on,seed=j);X,Y=lok(x,y,s,4,505,fl);bubanj(c,X,Y,s*1.15,t,q*.3)
    else:
        rt=-.62-.06*sin(pi*t/BT*.5)*on;d=(-sin(rt),cos(rt));m=(31,96);hh=lambda u_:(m[0]+d[0]*u_,m[1]+d[1]*u_)
        P(c,x,SVIR[j],t,F,s=s,y=y,fl=fl,la=(hh(95)[0]-6,hh(95)[1]+22),ra=(hh(160)[0]+4,hh(160)[1]+14),lh="drz",rh="drz",seed=j);X,Y=lok(x,y,s,*m,fl);c.save();c.translate(X,Y);c.scale(fl,1);frula(c,0,0,rt,s*1.05,j==2);c.restore()
def bend(c,x,y,t,s=.66,on=1,d=190,fl=1,F=None):
    for m,j in enumerate((2,1,0)):svira(c,x+(m-1)*d*fl,y,j,t+j*.05,s,on,fl,F)
    if on:note_(c,x,y-800*s-10,t,5,s*1.3,520)
def znoj(c,x,y,t,s=1):
    for j in range(3):z=(t*1.1+j/3)%1;c.new_path();E(c,x+(j-1)*34*s+12*z*s,y+120*z*z*s,8*s,13*s);c.set_source_rgba(.65,.88,1,.95*(1-z));c.fill()
def baklja(c,x,y,s,t):
    """torch on a pole"""
    c.save();c.translate(x,y);c.scale(s,s);tap(c,[(0,0),(0,-300)],24,LN,1,1,1);tap(c,[(0,0),(0,-298)],14,hx("8a5a34"),1,1,1);obj(c,lambda:(path(c,[(-26,-340),(26,-340),(16,-290),(-16,-290)]),c.close_path()),hx("4a4a56"),LN,5);c.restore();flame(c,x,y-334*s,1.5*s,t)
# small people for crowds: drawn once in 8 steps of the dance, then only copied
_SP={}
def sprajt(j,f,s,ples=1):
    k=(j,f,s,ples)
    if k not in _SP:
        w_,h_=int(620*s),int(1130*s);S=C.ImageSurface(C.FORMAT_ARGB32,w_,h_);c=C.Context(S);t=f/8*4*BT
        if ples:igra(c,w_/2,NAR[j%12],t,ex(("worry","shock","shout","yuck")[j%4],mo=.4,lid=.2,look=(0,-.2)) if ples==1 else None,v=(0,2,4,1,0,3,2,1)[j%8],s=s,y=h_-34*s,seed=1+(j%4),blink=False)
        else:P(c,w_/2,NAR[j%12],f*.5,ex(("calm","worry","shock","wow")[j%4],look=(.5,-.3)),s=s,y=h_-34*s,seed=j,blink=False)
        S.flush();_SP[k]=S
    return _SP[k]
def mali(c,x,y,j,t,s=.34,ples=1,fl=1):
    f=int(((t+j*.37*BT*2)/(4*BT))%1*8) if ples else int(t*.8+j)%4;S=sprajt(j,f,s,ples);c.save();c.translate(x,y);c.scale(fl,1);c.set_source_surface(S,-S.get_width()/2,-S.get_height()+34*s);c.paint();c.restore()
def gomila(c,t,Y,X0=-40,X1=1960,n=14,s=.34,seed=1,ples=1,dy=26):
    """rows of small dancers"""
    q=random.Random(seed)
    for r_,y in enumerate(Y):
        for m in range(n):mali(c,X0+(m+.5+.35*(r_%2)+q.uniform(-.2,.2))*(X1-X0)/n,y+q.uniform(-dy/3,dy/3),q.randrange(12),t+q.random()*2,round(s*(1+.10*r_),3),ples,q.choice((1,-1)))
# ---------------------------------------------------------------- feet, close up
def cip(c,x,y,s,tap_=0,col=hx("7a4e34"),leg=hx("8a6a4a"),krst=0,mrlje=0,fl=1,nag=0,vis=900,kap=0,bos=None):
    """one foot from the side, sole at y, toe to the right; tap_ = how far the toe is up; nag = the leg leans"""
    c.save();c.translate(x,y);c.scale(fl*s,s);L=7/s**.5;ln=lin(col);ll=lin(leg)
    def nog():path(c,[(-46+nag,-vis),(-50+nag*.5,-vis*.55,-46,-260,-44,-120),(44,-120),(50,-260,60+nag*.5,-vis*.55,66+nag,-vis)]);c.close_path()
    obj(c,nog,leg,ll,L,lambda:(soft(c,-40,-300,34,260,shc(leg,.5),.8),[nabor(c,[(-44,-150-q*62),(0,-138-q*62),(44,-152-q*62)],16,leg) for q in(0,1)]))
    c.translate(-30,-10);c.rotate(-tap_*.42);c.translate(30,10)
    def cp():path(c,[(-56,-150),(-64,-90,-74,-50,-70,0),(190,0),(216,-4,214,-44,180,-62),(120,-84,76,-96,56,-152),(20,-136,-20,-136,-56,-150)]);c.close_path()
    sk_=bos or col;obj(c,cp,sk_,lin(sk_),L,lambda:(soft(c,-60,-30,60,70,shc(sk_,.55),.9),soft(c,120,-56,50,18,lic(sk_,.6),.8),[soft(c,a,b,r_,r_*.7,hx("8a1a20"),.8) for a,b,r_ in((60,-50,34),(130,-26,40),(-20,-30,30),(170,-30,22))[:mrlje]]))
    if krst:
        for w_,cc in((20,hx("6a4a10")),(12,hx("f6d468"))):tap(c,[(96,-92),(104,-56),(112,-20)],w_,cc,1,1,1);tap(c,[(72,-60),(102,-66),(132,-72)],w_,cc,1,1,1)
    obj(c,lambda:(path(c,[(-72,-12),(208,-12),(206,8),(-70,8)]),c.close_path()),dkn(sk_,.45),lin(sk_),L*.8) if not bos else 0
    if not bos:obj(c,lambda:(path(c,[(-60,-158),(-20,-140,20,-140,60,-160),(62,-136),(20,-116,-20,-116,-62,-134)]),c.close_path()),lic(col,.2),ln,L*.8)
    c.restore()
# ---------------------------------------------------------------- things
def drz_(f):
    def g(c,x,y,a,b):f(c,x,y)
    g.ravno=1;return g
def cekic(c,x,y,rot=0,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);tap(c,[(0,70),(0,0),(0,-120)],24,LN,1,1,1);tap(c,[(0,68),(0,0),(0,-118)],14,hx("b8824e"),1,1,1);obj(c,lambda:(path(c,[(-52,-150),(58,-150),(58,-104),(-52,-104)]),c.close_path()),hx("8a8e9a"),hx("2a2a34"),5,lambda:(soft(c,-30,-108,50,16,hx("4a4e5a"),.8),soft(c,20,-142,24,6,(1,1,1),.7)));c.restore()
def bubanj(c,x,y,s=1,t=0,u=0):
    """drum; u = struck now (0-1)"""
    c.save();c.translate(x,y);c.scale(s,s);r_=hx("b8402f");obj(c,lambda:(path(c,[(-92,-46),(-92,60),(-60,92,60,92,92,60),(92,-46)]),c.close_path()),r_,LN,6,lambda:(soft(c,-80,20,40,70,shc(r_,.6),.9),[tap(c,[(-92+q*46,-36),(-69+q*46,70),(-46+q*46,-36)],5,hx("f6e8c8"),.95,1,1) for q in range(4)]));obj(c,lambda:E(c,0,-48,94,28),hx("f6ecd2"),LN,6,lambda:soft(c,0,-44,50*(1+u),14,hx("c8b088"),.6));c.restore()
def palica(c,x,y,rot):
    c.save();c.translate(x,y);c.rotate(rot);tap(c,[(0,30),(0,-90)],13,LN,1,1,1);tap(c,[(0,28),(0,-88)],7,hx("d8a868"),1,1,1);obj(c,lambda:E(c,0,-96,13,15),hx("f0e0c0"),LN,4);c.restore()
def frula(c,x,y,rot=0,s=1,rog=0):
    """pipe (shawm) or a horn: its mouthpiece at 0,0, body goes down"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=hx("8a5a34") if not rog else hx("e0b048")
    obj(c,lambda:(path(c,[(-8,0),(8,0),(13,150),(20,190,40,214,52,226),(-52,226),(-40,214,-20,190,-13,150)]),c.close_path()),w,LN,5,lambda:(soft(c,-14,140,14,100,shc(w,.6),.9),[(c.new_path(),E(c,2,54+q*24,4.5,4.5),c.set_source_rgb(*LN),c.fill()) for q in range(4 if not rog else 0)]));obj(c,lambda:E(c,0,226,52,11),shc(w,.55),LN,5);c.restore()
def nota(c,x,y,s,col,al=1,dv=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.12)
    for w_,cc,a in((16,INK,al),(7,col,al)):
        for d in((0,54) if dv else (0,)):tap(c,[(d+12,0),(d+12,-78)],w_,cc,a,1,1)
        if dv:tap(c,[(12,-78),(66,-78)],w_+5,cc,a,1,1)
        else:tap(c,[(12,-78),(34,-60),(36,-36)],w_,cc,a,1,.5)
        for d in((0,54) if dv else (0,)):c.new_path();E(c,d,0,17+(w_==16)*5,13+(w_==16)*5,-.3);c.set_source_rgba(*cc,a);c.fill()
    c.restore()
NC=[hx(q) for q in("ffd94a","ff8a5a","8ae0ff","c8ff7a")]
def note_(c,x,y,t,n=5,s=1,R=220,seed=1):
    for j in range(n):
        q=(t*.55+j/n+seed*.13)%1;nota(c,x+(j-(n-1)/2)*R/n*1.6+26*sin(q*7+j),y-260*q*s,s*(.7+.3*(j%2)),NC[(j+seed)%4],min(1,q*6)*(1-q)**.7,j%3==1)
def zdela_(c,x,y,s=1,col="b8824e",liq="d89a4a",t=0):
    c.save();c.translate(x,y);c.scale(s,s);w=hx(col);obj(c,lambda:(path(c,[(-74,-6),(-70,44,-36,62,0,62),(36,62,70,44,74,-6)]),c.close_path()),w,LN,5,lambda:(soft(c,-50,30,40,30,shc(w,.6),.9),));obj(c,lambda:E(c,0,-6,75,18),lic(w,.3),LN,5);c.new_path();E(c,0,-5,63,13);c.set_source_rgb(*hx(liq));c.fill();soft(c,14,-8,26,5,(1,1,.9),.6)
    for j in range(2):z=(t*.6+j/2)%1;tap(c,[(-18+j*36,-20-60*z),(-8+j*36+10*sin(t*3+j),-44-60*z),(-20+j*36,-70-60*z)],8,(1,1,1),.35*sin(pi*z),.2,.2)
    c.restore()
def kasika(c,x,y,rot,pun=1,liq="d89a4a",fl=1):
    c.save();c.translate(x,y);c.scale(fl,1);c.rotate(rot);tap(c,[(20,0),(-60,0),(-100,-4)],15,LN,1,1,1);tap(c,[(20,0),(-60,0),(-100,-4)],8,hx("c89a62"),1,1,1);obj(c,lambda:E(c,-126,-4,34,17),hx("c89a62"),LN,5);pun and obj(c,lambda:E(c,-126,-9,25,10),hx(liq),hx("6a3a10"),3);c.restore()
def casa(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=hx("a8744a");obj(c,lambda:(path(c,[(-40,-52),(-36,50),(-20,60,20,60,36,50),(40,-52)]),c.close_path()),w,LN,5,lambda:(soft(c,-32,10,18,50,shc(w,.6),.9),[tap(c,[(-38,q),(0,q+8),(38,q)],6,hx("5a4434"),.9,1,1) for q in(-30,30)]));obj(c,lambda:E(c,0,-52,41,12),hx("7ab4d0"),LN,5,lambda:soft(c,8,-55,16,4,(1,1,1),.8));c.restore()
def svitak(c,x,y,s=1,rot=0,red=6,pec=1,kr=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:c.rectangle(-84,-110,168,220),hx("f8ecca"),hx("5a3a20"),5,lambda:(soft(c,-70,80,70,70,hx("d0b484"),.8),[tap(c,[(-62,-78+q*26),(0,-81+q*26),(62-(q%3)*26,-78+q*26)],6,hx("5a4434"),.85,1,1) for q in range(red)]))
    for d in(-1,1):obj(c,lambda:c.rectangle(-94,d*116-12,188,24),hx("e8d0a0"),hx("5a3a20"),5)
    if pec:obj(c,lambda:E(c,44,82,20,20),hx("c0302a"),hx("5a1010"),4,lambda:soft(c,38,76,8,8,(1,.7,.6),.9))
    c.restore()
def krstic(c,x,y,s=1,col="e8bd52"):
    g=hx(col);c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:(path(c,[(-11,70),(-11,-14),(-40,-14),(-40,-36),(-11,-36),(-11,-72),(11,-72),(11,-36),(40,-36),(40,-14),(11,-14),(11,70)]),c.close_path()),g,hx("4a3010"),5,lambda:soft(c,-4,-20,7,60,lic(g,.8),.8));c.restore()
def cipele(c,x,y,s=1,mok=0,t=0):
    """the pair of red shoes, seen from the side, side by side; y = soles"""
    for dx,dy in((-70,-22),(0,0)):
        c.save();c.translate(x+dx*s,y+dy*s);c.scale(s,s);k=hx("d8302a")
        obj(c,lambda:(path(c,[(-54,-104),(-64,-60,-72,-40,-68,0),(150,0),(180,-4,176,-40,146,-52),(96,-70,56,-74,44,-106),(14,-94,-20,-94,-54,-104)]),c.close_path()),k,hx("4a0c10"),6,lambda:(soft(c,-54,-20,50,50,hx("7a1018"),.9),soft(c,100,-48,40,14,hx("ff9a8a"),.8)));obj(c,lambda:E(c,-5,-103,49,12),hx("5a1014"),hx("4a0c10"),5)
        for w_,cc in((16,hx("6a4a10")),(9,hx("f6d468"))):tap(c,[(80,-72),(87,-42),(94,-14)],w_,cc,1,1,1);tap(c,[(58,-46),(85,-52),(114,-58)],w_,cc,1,1,1)
        obj(c,lambda:(path(c,[(-70,-8),(172,-8),(170,8),(-68,8)]),c.close_path()),hx("6a1418"),hx("3a080c"),4);c.restore()
def klupa(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=hx("a8703e");[obj(c,lambda:(path(c,[(q-16,-84),(q+16,-84),(q+26,0),(q-26,0)]),c.close_path()),shc(w,.25),LN,5) for q in(-130,130)];obj(c,lambda:c.rectangle(-190,-112,380,30),w,LN,6,lambda:soft(c,0,-84,190,8,shc(w,.6),.9));c.restore()
def bure(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);w=hx("9a6238");obj(c,lambda:(path(c,[(-70,0),(-94,-50,-94,-130,-70,-180),(70,-180),(94,-130,94,-50,70,0)]),c.close_path()),w,LN,6,lambda:(soft(c,-70,-80,40,100,shc(w,.6),.9),[tap(c,[(q,-176),(q*1.3,-90),(q,-4)],4,shc(w,.6),.8,1,1) for q in(-36,0,36)]));[tap(c,[(-86,q),(0,q+10),(86,q)],12,hx("5a5a66"),1,1,1) for q in(-146,-34)];obj(c,lambda:E(c,0,-180,70,16),lic(w,.2),LN,5);c.restore()
def sto(c,x,y,w_=560,h_=230,pun=0):
    w=hx("a8703e")
    for q in(-1,1):obj(c,lambda:c.rectangle(x+q*(w_/2-50)-18,y,36,h_),shc(w,.25),LN,6)
    obj(c,lambda:c.rectangle(x-w_/2,y-14,w_,40),w,LN,7,lambda:(soft(c,x,y+24,w_/2,10,shc(w,.6),.9),soft(c,x,y-8,w_/2.4,6,lic(w,.6),.7)))
def hleb(c,x,y,s=1,rot=0,pl=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);k=hx("c8863e" if not pl else "8a8a5a");obj(c,lambda:(path(c,[(-86,20),(-96,-30,-50,-60,0,-60),(50,-60,96,-30,86,20),(40,34,-40,34,-86,20)]),c.close_path()),k,LN,6,lambda:(soft(c,-50,10,60,24,shc(k,.6),.9),soft(c,20,-44,40,12,lic(k,.6),.8),[tap(c,[(-46+q*34,-46),(-34+q*34,-26),(-40+q*34,-4)],8,lic(k,.7),.9) for q in range(3)],[soft(c,a,b,16,12,hx("4a7a5a"),.9) for a,b in((-50,-10),(10,-30),(46,0),(-10,8))] if pl else 0));c.restore()
def beba(c,x,y,s=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.15*sin(t*3));k=hx("f2e8d4");obj(c,lambda:(path(c,[(-46,-60),(-70,0,-50,96,0,112),(50,96,70,0,46,-60)]),c.close_path()),k,LN,5,lambda:(soft(c,-40,40,40,60,hx("c8b898"),.8),[tap(c,[(-50,q),(0,q+22),(50,q-4)],6,hx("c8b090"),.9,1,1) for q in(0,40,76)]));obj(c,lambda:E(c,0,-58,46,46),k,LN,5);sk=S1;obj(c,lambda:E(c,2,-54,34,34),sk,dkn(sk,.4),4,lambda:soft(c,18,-44,10,7,hx("f08a7a"),.6))
    for d in(-1,1):c.new_path();E(c,3+d*13,-58,5,6.5);c.set_source_rgb(*INK);c.fill()
    c.new_path();E(c,3,-40,6,4+3*abs(sin(t*2)));c.set_source_rgb(*hx("8a2a2a"));c.fill();c.restore()
def motka(c,x,y,x1,y1,w_=18,col="a8743e"):tap(c,[(x,y),(x1,y1)],w_+9,LN,1,1,1);tap(c,[(x,y),(x1,y1)],w_,hx(col),1,1,1)
def konj(c,x,y,s,t,fl=1,hod=1,col="8a5a34"):
    """horse from the side, y = ground"""
    k=hx(col);ln=hx("241610");dk=shc(k,.45);c.save();c.translate(x,y);c.scale(fl*s,s);ph=t*7*hod
    for m,q in enumerate((-150,-110,110,150)):sw_=34*sin(ph+m*1.9)*(hod>0);limb(c,[(q,-230),(q+sw_*.4,-120),(q+sw_,-16)],40,dk if m%2 else k,ln,None,24);obj(c,lambda:(path(c,[(q+sw_-18,-22),(q+sw_+16,-22),(q+sw_+28,0),(q+sw_-20,0)]),c.close_path()),hx("3a2a24"),ln,4)
    tap(c,[(-150,-330),(-222,-330),(-246,-250),(-236+16*sin(t*2.4),-110)],46,ln,1,1,.4)
    obj(c,lambda:(path(c,[(-196,-280),(-204,-380,-120,-384,0,-362),(100,-356,150,-390,190,-400),(226,-330,200,-220,130,-206),(20,-186,-90,-186,-150,-206),(-186,-220,-194,-250,-196,-280)]),c.close_path()),k,ln,6,lambda:(soft(c,-20,-206,190,40,dk,.95),soft(c,10,-350,120,18,lic(k,.5),.6)))
    n_=.05*sin(ph);c.save();c.translate(160,-340);c.rotate(n_);obj(c,lambda:(path(c,[(-50,40),(-30,-60,10,-150,60,-196),(76,-236),(96,-206),(150,-186,190,-140,214,-100),(214,-70,186,-62,160,-74),(120,-90,104,-94,92,-86),(84,-30,70,20,40,70),(0,90,-40,80,-50,40)]),c.close_path()),k,ln,6,lambda:(soft(c,0,10,50,60,dk,.6),soft(c,190,-84,30,24,dk,.9)));c.new_path();E(c,110,-158,8,9);c.set_source_rgb(*ln);c.fill();c.new_path();E(c,196,-96,5,4);c.fill();tap(c,[(56,-206),(8,-140),(-34,-30)],40,ln,1,.7,.5);tap(c,[(120,-180),(138,-120),(132,-82)],8,hx("5a2f1e"),1,1,1);tap(c,[(132,-100),(40,-40),(-120,-20)],7,hx("5a2f1e"),1,1,1);c.restore();c.restore()
def kola_(c,x,y,s,t,v=1,iza=None):
    """wagon from the side, y = ground. iza(c) draws what is inside, the side board comes in front of it. Inside floor is 190 above the ground, board top at 330"""
    wd=hx("9a6238");c.save();c.translate(x,y+4*sin(t*13)*(v>0));c.scale(s,s)
    obj(c,lambda:c.rectangle(-430,-330,860,20),shc(wd,.4),LN,5)
    if iza:c.save();c.rectangle(-900,-1400,1800,1215);c.clip();iza(c);c.restore()
    tap(c,[(430,-200),(560,-190),(660,-210)],24,LN,1,1,1);tap(c,[(430,-200),(560,-190),(660,-210)],14,wd,1,1,1)
    obj(c,lambda:(path(c,[(-446,-330),(446,-330),(430,-170),(-430,-170)]),c.close_path()),wd,LN,7,lambda:([tap(c,[(-440,-278+q*52),(0,-275+q*52),(440,-278+q*52)],6,shc(wd,.6),.85,1,1) for q in(0,1)],soft(c,-300,-190,300,40,shc(wd,.6),.8),soft(c,120,-320,300,10,lic(wd,.6),.7)));[obj(c,lambda:c.rectangle(q-13,-346,26,182),lic(wd,.1),LN,5) for q in(-400,-134,134,400)]
    for q in(-270,270):
        c.save();c.translate(q,-100);c.rotate(t*2.6*v);c.new_path();E(c,0,0,92,92);c.set_source_rgb(*LN);c.set_line_width(26);c.stroke();c.new_path();E(c,0,0,92,92);c.set_source_rgb(*hx("b8824e"));c.set_line_width(14);c.stroke();[(c.rotate(pi/4),tap(c,[(-86,0),(86,0)],16,LN,1,1,1),tap(c,[(-86,0),(86,0)],8,hx("b8824e"),1,1,1)) for _ in range(4)];obj(c,lambda:E(c,0,0,21,21),hx("8a8a94"),LN,5);c.restore()
    c.restore()
def nogor(c,x,y,s,t,j,leg,boot,hem=None):
    """two legs that stick up and kick, from a person who lies in the wagon"""
    for d in(-1,1):
        q=sin(t*pi/BT*.5+j*1.3+(d>0)*pi);kx,ky=x+d*26*s+40*s*q,y-150*s-16*s*abs(q);fx,fy=x+d*40*s+110*s*q,y-300*s-46*s*q*d;limb(c,[(x+d*24*s,y),(kx,ky),(fx,fy)],52*s,leg,lin(leg),shc(leg,.5),40*s);a=atan2(fy-ky,fx-kx)+pi/2;c.save();c.translate(fx,fy);c.rotate(a);c.scale(s*d,s);obj(c,lambda:(path(c,[(-28,16),(-32,-22,-30,-36,-24,-42),(56,-42),(74,-40,70,-20,54,-14),(34,-8,30,0,28,16)]),c.close_path()),boot,lin(boot),5,lambda:soft(c,-14,-30,40,12,shc(boot,.6),.8));c.restore()
def kisa(c,t,a=.5,n=110):
    for j in range(n):r_=random.Random(j);x=(r_.random()*2300-60*t*1.0)%2200-120;y=(r_.random()*1300+t*1500*(.8+.4*r_.random()))%1300-120;tap(c,[(x,y),(x-16,y+52)],4,(.80,.90,1),a*(.4+.6*r_.random()),.3,1)
def zastor(c,x,y,w_,h_,col,t=0):
    """banner that hangs down"""
    k=hx(col);obj(c,lambda:(path(c,[(x,y),(x+w_,y),(x+w_+5*sin(t*1.6),y+h_),(x+w_/2+5*sin(t*1.6),y+h_-46),(x+5*sin(t*1.6),y+h_)]),c.close_path()),k,lin(k),5,lambda:(soft(c,x+10,y+h_/2,26,h_/2,shc(k,.5),.7),))
# ---------------------------------------------------------------- places
def fah(c,x,w_,top,fl,wall,seed,krov="a8563a",noc=0,vr=1,ns=0):
    """half-timbered house of Strasbourg with a steep red roof"""
    q=random.Random(seed);wl=hx(wall);r_=hx(krov);bm=hx("6a4028");c.rectangle(x,top,w_,fl-top);c.set_source_rgb(*wl);c.fill();soft(c,x+w_*.1,(top+fl)/2,w_*.3,(fl-top)*.6,shc(wl,.4),.5)
    c.new_path();c.move_to(x-34,top+12);c.line_to(x+w_/2,top-w_*.62);c.line_to(x+w_+34,top+12);c.close_path();c.save();c.clip();c.set_source_rgb(*r_);c.paint()
    for k in range(int(w_*.66/26)+1):[fillp(c,[(a,top+14-k*26),(a+6,top+2-k*26,a+28,top+2-k*26,a+34,top+14-k*26)],q.choice([lic(r_,.14),shc(r_,.18),shc(r_,.08)])) for a in range(int(x-60+(k%2)*17),int(x+w_+60),34)]
    c.restore();c.new_path();c.move_to(x-34,top+12);c.line_to(x+w_/2,top-w_*.62);c.line_to(x+w_+34,top+12);c.close_path();c.set_source_rgb(*shc(r_,.7));c.set_line_width(7);c.stroke()
    G=lambda X,Y,a,b:(c.rectangle(X-a/2,Y,a,b),c.set_source_rgb(*(hx("ffd27a") if noc and q.random()<.45 else hx("3a4468") if noc else hx("6a88a8"))),c.fill(),tap(c,[(X,Y),(X,Y+b)],6,lic(wl,.3),1,1,1),tap(c,[(X-a/2,Y+b/2),(X+a/2,Y+b/2)],6,lic(wl,.3),1,1,1),c.rectangle(X-a/2,Y,a,b),c.set_source_rgb(*bm),c.set_line_width(11),c.stroke())
    G(x+w_/2,top-w_*.28,w_*.13,w_*.15);H=(fl-top);ns=ns or max(1,round(H/210));h_=H/ns
    for m in range(ns):
        y0=top+m*h_;tap(c,[(x-4,y0),(x+w_+4,y0)],20,bm,1,1,1)
        for u_ in(0,.25,.5,.75,1):tap(c,[(x+w_*u_,y0),(x+w_*u_,y0+h_)],15,bm,1,1,1)
        if m<ns-1 or not vr:
            for u_ in(.25,.75):G(x+w_*(u_+(.125 if u_<.5 else -.125)),y0+h_*.20,w_*.15,h_*.46)
            tap(c,[(x,y0+h_),(x+w_*.25*.9,y0+10)],11,bm,.0);tap(c,[(x+4,y0+h_-6),(x+w_*.12,y0+h_*.72)],11,bm,1);tap(c,[(x+w_-4,y0+h_-6),(x+w_*.88,y0+h_*.72)],11,bm,1);tap(c,[(x+w_*.38,y0+10),(x+w_*.62,y0+h_-10)],11,bm,1);tap(c,[(x+w_*.62,y0+10),(x+w_*.38,y0+h_-10)],11,bm,1)
        else:
            a=x+w_*.5;dw=w_*.24;c.rectangle(a-dw/2,y0+h_*.14,dw,h_*.86);c.set_source_rgb(*shc(hx("7a4a30"),.1));c.fill_preserve();c.set_source_rgb(*bm);c.set_line_width(13);c.stroke();[tap(c,[(a-dw/2+dw*z,y0+h_*.18),(a-dw/2+dw*z,fl)],4,shc(hx("7a4a30"),.6),.8,1,1) for z in(.33,.66)];c.new_path();E(c,a+dw*.32,y0+h_*.58,6,6);c.set_source_rgb(*hx("e8c050"));c.fill();[G(x+w_*u_,y0+h_*.24,w_*.14,h_*.38) for u_ in(.17,.83)]
def kaldr(c,y,a="c8b49a",b="8a7460",seed=4):
    grad(c,[(0,a),(1,b)],(-100,y,2200,1300-y));q=random.Random(seed);yy_=y+10;r_=12
    while yy_<1180:
        x=-90+q.random()*40
        while x<2020:w_=r_*(2.4+q.random()*1.2);k=q.choice([lic(hx(a),.3),shc(hx(b),.14),mix(hx(a),hx(b),.5)]);c.new_path();E(c,x+w_/2,yy_,w_/2-2,r_*.62);c.set_source_rgba(*k,.55);c.fill();x+=w_
        yy_+=r_*1.25;r_*=1.13
def katedrala(c,x,y,s,col="c89a8a"):
    """Strasbourg cathedral: only one tower has a spire"""
    k=hx(col);d=shc(k,.4);c.save();c.translate(x,y);c.scale(s,s)
    fillp(c,[(-130,0),(-130,-330),(130,-330),(130,0)],k);fillp(c,[(-130,-330),(-130,-470),(-20,-470),(-20,-330)],k);fillp(c,[(-130,-470),(-112,-500),(-90,-620),(-75,-760),(-60,-620),(-38,-500),(-20,-470)],k)
    for q in(-100,-76,-50):fillp(c,[(q-6,-340),(q-6,-440),(q,-456),(q+6,-440),(q+6,-340)],d)
    c.new_path();E(c,0,-230,44,44);c.set_source_rgb(*d);c.fill();[tap(c,[(-40*cos(a),-230-40*sin(a)),(40*cos(a),-230+40*sin(a))],5,k,1,1,1) for a in(0,pi/4,pi/2,3*pi/4)]
    for q in(-88,0,88):fillp(c,[(q-26,0),(q-26,-90),(q,-140),(q+26,-90),(q+26,0)],d)
    [tap(c,[(q,-6),(q,-326)],6,d,.6,1,1) for q in(-128,-46,46,128)];tap(c,[(-130,-330),(130,-330)],9,d,1,1,1);c.restore()
NEB=dict(d=[(0,"74b4e0"),(1,"f4e8c8")],j=[(0,"8a9ad0"),(.6,"f0b898"),(1,"fce0a8")],n=[(0,"0e1540"),(1,"3a4684")],v=[(0,"5a4a88"),(.6,"d87a6a"),(1,"fac078")],k=[(0,"4a5268"),(1,"8a94a4")])
def ulica(c,d="d"):
    n=d=="n";nebo(c,NEB[d],760)
    if n:zvezde(c,120,5,420);mesec(c,1180,150,52)
    else:[cloud(c,x,y,s,*((hx("f8d0b8"),hx("c89a9a")) if d in"jv" else ((1,1,1),hx("b8c8e4")))) for x,y,s in((820,140,260),(1180,90,300),(1000,250,200))]
    z=lambda k:k if not n else "%02x%02x%02x"%tuple(int(255*q) for q in mix(hx(k),hx("2a3468"),.55))
    katedrala(c,1010,690,.62,z("d0a898"));fah(c,790,170,470,716,z("e0d0a8"),7,z("8a5a4a"),n,1,2);fah(c,1090,180,450,720,z("d8b8a0"),8,z("9a5240"),n,1,2);fah(c,560,270,400,745,z("ecdcb4"),2,z("a8563a"),n);fah(c,1240,290,390,745,z("c8d4b8"),3,z("8a4a3a"),n)
    fah(c,-60,640,330,800,z("f2e2bc"),5,z("b05c3c"),n);fah(c,1480,560,330,800,z("f0c8a0"),6,z("9a4a34"),n);kaldr(c,742,*((z("c8b49a"),z("8a7460"))))
def hala(c):
    grad(c,[(0,"8a5a3a"),(1,"c08a58")],(-100,-100,2200,880))
    for x in range(-90,2000,62):tap(c,[(x,-100),(x,760)],4,hx("6a4028"),.5,1,1)
    for x in(300,760,1220,1680):
        c.save();c.new_path();path(c,[(x-80,560),(x-80,250),(x-70,170,x-30,140,x,126),(x+30,140,x+70,170,x+80,250),(x+80,560)]);c.close_path();c.clip();grad(c,[(0,"bfe0f4"),(1,"f8f0d0")],(x-90,110,180,460));[tap(c,[(x-90+m*36,110),(x-90+m*36,570)],4,hx("6a5a50"),.9,1,1) for m in range(6)];[tap(c,[(x-90,140+m*48),(x+90,140+m*48)],4,hx("6a5a50"),.9,1,1) for m in range(10)];c.restore();c.new_path();path(c,[(x-80,560),(x-80,250),(x-70,170,x-30,140,x,126),(x+30,140,x+70,170,x+80,250),(x+80,560)]);c.close_path();c.set_source_rgb(*hx("5a3420"));c.set_line_width(18);c.stroke()
    for x,k in((530,"b8403a"),(990,"3a6a9a"),(1450,"b8403a")):zastor(c,x-62,150,124,330,k);cekic(c,x-4,320,.5,.62);cekic(c,x+4,320,-.5,.62)
    for y in(30,96):wood(c,-100,y,2200,34,hx("6a4028"),0,3)
    for x in(70,1850):wood(c,x-32,-100,64,880,hx("6a4028"),1,3)
    tlo(c,755,"b8804e","7a4e30");[tap(c,[(960+(x-960)*.8,760),(960+(x-960)*1.9,1200)],6,hx("6a4028"),.55,1,1) for x in range(-300,2300,120)]
def trg(c,d="d"):
    n=d=="n";nebo(c,NEB[d],700)
    if n:zvezde(c,120,5,420);mesec(c,1560,150,54)
    else:[cloud(c,x,y,s,*((hx("f8d0b8"),hx("c89a9a")) if d in"jv" else (hx("a8b0bc"),hx("5a6274")) if d=="k" else ((1,1,1),hx("b8c8e4")))) for x,y,s in((300,150,330),(960,110,300),(1560,190,340))]
    f_={"n":.55,"k":.25}.get(d,0);z=lambda k:"%02x%02x%02x"%tuple(int(255*q) for q in mix(hx(k),hx("2a3468") if n else hx("5a6478"),f_))
    katedrala(c,1210,640,.84,z("d0a090"))
    for x,w_,top,wl,sd,kr in((-70,250,360,"f2e2bc",1,"a8563a"),(190,230,390,"d8b8a0",2,"8a4a3a"),(430,260,350,"c8d4b8",3,"b05c3c"),(700,220,400,"ecdcb4",4,"9a5240"),(930,150,420,"e8c8a8",9,"a8563a"),(1370,230,380,"f0d8a8",5,"a8563a"),(1610,240,350,"d8c0b0",6,"8a4a3a"),(1860,230,390,"f2e2bc",7,"b05c3c")):fah(c,x,w_,top,660,z(wl),sd,z(kr),n,1,2)
    kaldr(c,650,z("c8b49a"),z("8a7460"))
def bina(c,y=800,h_=200,x0=-120,x1=2040,dub=150):
    """the stage: deck from y-dub to y, its front below. Hans built it"""
    w=hx("d8a468");c.new_path();path(c,[(x0+90,y-dub),(x1-90,y-dub),(x1,y),(x0,y)]);c.close_path();c.set_source_rgb(*w);c.fill_preserve();c.set_source_rgb(*LN);c.set_line_width(7);c.stroke()
    m=(x0+x1)/2;[tap(c,[(m+(x-m)*(x1-x0-180)/(x1-x0),y-dub+3),(x,y-2)],5,shc(w,.55),.7,1,1) for x in np.arange(x0+90,x1,96)]
    obj(c,lambda:c.rectangle(x0,y,x1-x0,46),hx("b87e48"),LN,7,lambda:(soft(c,m,y+44,(x1-x0)/2,12,shc(w,.7),.8),[(c.new_path(),E(c,x,y+22,5,5),c.set_source_rgb(*hx("5a4a44")),c.fill()) for x in np.arange(x0+60,x1,96)]))
    c.rectangle(x0+30,y+50,x1-x0-60,h_);c.set_source_rgb(*hx("3a2820"));c.fill();[obj(c,lambda:c.rectangle(x-17,y+46,34,h_),hx("a06a3c"),LN,6) for x in np.arange(x0+60,x1,288)]
def put(c,d="d"):
    n=d=="n";nebo(c,NEB[d],640)
    if n:zvezde(c);mesec(c,420,170,56)
    else:[cloud(c,x,y,s,*((hx("f8d0b8"),hx("c89a9a")) if d in"jv" else ((1,1,1),hx("b8c8e4")))) for x,y,s in((300,170,330),(980,110,280),(1680,120,300))]
    a=dict(d=("8ab0b0","7aa070","98b868","6a8a44"),j=("b898a8","a89878","c0a868","7a7a40"),v=("a87888","8a7068","a88a58","5a5a38"),n=("2a3a6a","22305a","2e4260","182840"))[d]
    brda(c,600,150,hx(a[0]),4,7);brda(c,640,110,hx(a[1]),9,6);jele(c,650,shc(hx(a[1]),.4),5,40,80);tlo(c,640,a[2],a[3]);fillp(c,[(-120,800),(600,770),(1300,800),(2100,770),(2100,1010),(1300,1030),(600,1000),(-120,1030)],mix(hx("c8a878"),hx("2a3458"),.6*n));q=random.Random(3);[tap(c,[(x:=q.random()*1950,y:=815+q.random()*160),(x+40,y-3),(x+100,y)],6,shc(hx("c8a878"),.3+.4*n),.5) for _ in range(40)]
def planina(c,d="v"):
    nebo(c,NEB[d],700);[cloud(c,x,y,s,hx("f8d0b8"),hx("c89a9a")) for x,y,s in((260,220,330),(1700,160,320))]
    brda(c,700,140,hx("a87888"),4,7);c.rectangle(-100,690,2200,140);c.set_source_rgb(*hx("6a5260"));c.fill();k=hx("7a5a6a");c.new_path();path(c,[(420,800),(600,640,760,520,900,360),(950,300,990,250,1060,240),(1140,236,1180,330,1240,420),(1340,560,1500,700,1640,800)]);c.close_path();c.set_source_rgb(*k);c.fill();soft(c,760,640,160,160,shc(k,.5),.6);soft(c,1180,460,90,150,lic(k,.5),.6)
    [tap(c,[(a,b),(a2,b2),(a3,b3)],12,hx("d8b898"),.8,1,1) for a,b,a2,b2,a3,b3 in((760,800,1000,740,1180,690),(1180,690,1000,620,880,570),(880,570,1000,500,1110,450),(1110,450,1040,390,1010,330),(1010,330,1030,290,1060,262))]
    w=hx("e8d8b8");fillp(c,[(1016,246),(1016,186),(1106,186),(1106,246)],w);fillp(c,[(1004,190),(1061,140),(1118,190)],hx("7a3a34"));fillp(c,[(1046,160),(1046,96),(1061,60),(1076,96),(1076,160)],hx("7a3a34"));tap(c,[(1061,64),(1061,34)],6,INK);tap(c,[(1051,46),(1071,46)],6,INK);fillp(c,[(1050,246),(1050,214),(1061,202),(1072,214),(1072,246)],hx("ffc85a"));soft(c,1061,226,60,50,(1,.8,.4),.7)
    jele(c,800,hx("4a3a4a"),5,46,120);tlo(c,790,"8a7058","4a4038");fillp(c,[(-120,880),(600,850),(1300,880),(2100,850),(2100,1060),(1300,1080),(600,1050),(-120,1080)],hx("b89878"))
def kapela(c):
    grad(c,[(0,"3a3448"),(1,"6a5a60")],(-100,-100,2200,900));q=random.Random(2)
    for j in range(10):
        y=-90+j*88;x=-120-(j%2)*80
        while x<2050:w_=140+q.random()*70;c.new_path();c.rectangle(x+4,y+4,w_-8,80);c.set_source_rgb(*mix(hx("4e465a"),hx("6e6270"),q.random()));c.fill();soft(c,x+w_*.5,y+78,w_*.5,12,(.1,.08,.16),.4);x+=w_
    for x in(330,1590):
        c.save();c.new_path();path(c,[(x-70,470),(x-70,230),(x-60,160,x-30,120,x,100),(x+30,120,x+60,160,x+70,230),(x+70,470)]);c.close_path();c.clip();[fillp(c,[(x-70+a*47,90+b*64),(x-23+a*47,90+b*64),(x-23+a*47,154+b*64),(x-70+a*47,154+b*64)],hx(q.choice(("c84a4a","4a7ac8","e8c050","5aa06a","8a5ab0","e88a4a")))) for a in range(3) for b in range(6)];[tap(c,[(x-70+a*47,90),(x-70+a*47,480)],6,INK,1,1,1) for a in range(4)];[tap(c,[(x-80,90+b*64),(x+80,90+b*64)],6,INK,1,1,1) for b in range(7)];c.restore();c.new_path();path(c,[(x-70,470),(x-70,230),(x-60,160,x-30,120,x,100),(x+30,120,x+60,160,x+70,230),(x+70,470)]);c.close_path();c.set_source_rgb(*hx("2e2838"));c.set_line_width(18);c.stroke()
    c.new_path();path(c,[(720,760),(720,260),(730,120,860,40,960,10),(1060,40,1190,120,1200,260),(1200,760)]);c.close_path();c.set_source_rgb(*hx("2c2638"));c.fill();soft(c,960,420,230,300,(1,.75,.4),.45)
    # the saint
    g=hx("c8a050");c.save();c.translate(960,540);soft(c,0,-330,90,90,(1,.9,.5),.9);obj(c,lambda:(path(c,[(-70,0),(-84,-120,-80,-220,-40,-262),(40,-262),(80,-220,84,-120,70,0)]),c.close_path()),g,hx("4a3010"),6,lambda:(soft(c,-60,-90,40,130,shc(g,.6),.9),[tap(c,[(q,-230),(q*1.3,-110),(q*1.2,-6)],6,shc(g,.5),.8) for q in(-26,6,38)]));obj(c,lambda:E(c,0,-304,40,48),g,hx("4a3010"),6,lambda:soft(c,-24,-290,20,36,shc(g,.6),.9));[(c.new_path(),E(c,q,-306,5,6),c.set_source_rgb(*hx("4a3010")),c.fill()) for q in(-13,14)];tap(c,[(-10,-280),(2,-277),(13,-281)],5,hx("4a3010"),1,1,1);c.new_path();E(c,0,-312,62,62);c.set_source_rgb(*hx("f4d878"));c.set_line_width(9);c.stroke();c.restore()
    obj(c,lambda:c.rectangle(700,540,520,210),hx("7a6a72"),hx("2a2434"),8,lambda:(soft(c,740,650,80,120,hx("3a3244"),.9),));obj(c,lambda:c.rectangle(672,520,576,36),hx("9a8a90"),hx("2a2434"),8);obj(c,lambda:(path(c,[(800,548),(1120,548),(1120,690),(1040,664),(960,700),(880,664),(800,690)]),c.close_path()),hx("a83038"),hx("4a1018"),6);krstic(c,960,620,.9)
    grad(c,[(0,"7a6c70"),(1,"3a3444")],(-100,745,2200,500));[tap(c,[(960+(x-960)*.8,750),(960+(x-960)*2,1200)],6,hx("2e2838"),.6,1,1) for x in range(-300,2300,170)];[tap(c,[(-100,y),(2100,y)],6,hx("2e2838"),.5,1,1) for y in(800,870,970)]
def soba(c,d="v"):
    """Hans's room with the window to the street"""
    grad(c,[(0,"b89468"),(1,"d8b486")],(-100,-100,2200,900));[soft(c,x,y,130,100,hx("a88458"),.4) for x,y in((200,200),(1700,300),(500,600),(1400,620))]
    for x in(-40,560,1360,1900):wood(c,x-26,-100,52,880,hx("6a4028"),1,3)
    wood(c,-100,60,2200,46,hx("6a4028"),0,3);X,Y,A,H_=660,180,600,420;c.save();c.rectangle(X,Y,A,H_);c.clip();nebo(c,NEB[d],500)
    n=d=="n";z=lambda k:"%02x%02x%02x"%tuple(int(255*q) for q in mix(hx(k),hx("2a3468"),.5*n))
    if n:zvezde(c,90,5,400);mesec(c,1150,260,34)
    fah(c,640,200,420,640,z("ecdcb4"),2,z("a8563a"),n,0);fah(c,860,190,440,640,z("c8d4b8"),3,z("8a4a3a"),n,0);fah(c,1070,240,410,640,z("f0c8a0"),6,z("9a4a34"),n,0);c.restore()
    c.rectangle(X,Y,A,H_);c.set_source_rgb(*hx("6a4028"));c.set_line_width(34);c.stroke();wood(c,X-46,Y+H_,A+92,34,hx("8a5a34"),0,3)
    for d_ in(-1,1):xx_=X-118 if d_<0 else X+A+20;obj(c,lambda:c.rectangle(xx_,Y-10,98,H_+20),hx("4a7a6a"),LN,7,lambda:[tap(c,[(xx_+12,Y+30+q*50),(xx_+86,Y+30+q*50)],6,shc(hx("4a7a6a"),.5),.8,1,1) for q in range(8)])
    tlo(c,770,"a8764a","6a4630");[tap(c,[(960+(x-960)*.8,772),(960+(x-960)*1.9,1200)],6,hx("5a3824"),.55,1,1) for x in range(-300,2300,130)]
def vece(c):
    """the council room"""
    grad(c,[(0,"4a3a3e"),(1,"7a5a4e")],(-100,-100,2200,900))
    for x in range(-60,2000,168):obj(c,lambda:c.rectangle(x,330,150,430),hx("7a4e34"),hx("3a2218"),6,lambda:(c.rectangle(x+22,356,106,376),c.set_source_rgb(*shc(hx("7a4e34"),.2)),c.fill()))
    for x in(330,1590):
        c.save();c.rectangle(x-130,40,260,250);c.clip();grad(c,[(0,"9ac8e8"),(1,"f4ecd0")],(x-130,40,260,250));katedrala(c,x+30,330,.36);[tap(c,[(x-130+m*65,40),(x-130+m*65,290)],5,INK,.8,1,1) for m in range(5)];[tap(c,[(x-130,40+m*62),(x+130,40+m*62)],5,INK,.8,1,1) for m in range(5)];c.restore();c.rectangle(x-130,40,260,250);c.set_source_rgb(*hx("3a2218"));c.set_line_width(18);c.stroke()
    zastor(c,860,20,200,290,"b8303a");zastor(c,620,20,130,230,"e8dcc0");zastor(c,1170,20,130,230,"e8dcc0");tap(c,[(900,60),(1030,250)],34,hx("f4ecd8"),1,1,1);tlo(c,755,"8a6248","4a3228")
def polje(c):
    """the harvest that failed"""
    nebo(c,[(0,"6a6e80"),(1,"c8b89a")],640);[cloud(c,x,y,s,hx("8a8a94"),hx("5a5a6a")) for x,y,s in((260,150,380),(900,110,420),(1600,190,400))];brda(c,620,120,hx("8a8468"),4);tlo(c,610,"a88e5c","6a5238");q=random.Random(5)
    for _ in range(420):x=q.random()*2050-70;y=640+q.random()**1.3*480;h_=(20+50*(y-600)/500)*q.uniform(.6,1.2);k=hx(q.choice(("7a6238","8a7040","5e4a2e")));b_=q.uniform(-1,1)*h_*.6;tap(c,[(x,y),(x+b_*.3,y-h_*.7),(x+b_,y-h_*q.uniform(.5,1))],6,k,.9,1,.4)
def krcma(c):
    """the inn at the road, in the evening"""
    put(c,"v");w=hx("e8d0a0");fah(c,980,760,330,860,"e8d0a0",3,"8a4a34",0);c.save();wood(c,900,420,150,18,hx("5a3824"),0,2);obj(c,lambda:c.rectangle(830,440,130,110),hx("b8403a"),LN,6);c.restore();casa(c,895,498,.62);soft(c,1360,790,160,100,(1,.8,.4),.35)
def perg(c):grad(c,[(0,"f0dcae"),(1,"dcbc84")],(-100,-100,2200,1300));q=random.Random(7);[soft(c,q.random()*2000,q.random()*1100,180+q.random()*200,120+q.random()*150,hx(q.choice(("f8ecc8","c8a068","e8cc98"))),.45) for _ in range(40)]
def reka(c):
    """map: the river with its towns"""
    perg(c);[tap(c,Q,w_,hx(k),al,1,1) for w_,k,al in((70,"5a7a8a",1),(54,"7ab4cc",1),(12,"c8e4ec",.7)) for Q in([(1500,-120),(1300,140),(1420,360),(1100,520),(880,600),(760,800),(420,1000),(300,1250)],)]
    q=random.Random(6)
    for _ in range(26):
        x=q.random()*1900;y=q.random()*1000
        if abs(y-(1000-.72*x+120))>200:[fillp(c,[(x+a-26,y),(x+a,y-52),(x+a+26,y)],shc(hx("a88a58"),.15*b)) for b,a in enumerate((0,34))]
    c.rectangle(40,36,1840,1010);c.set_source_rgb(*hx("8a6234"));c.set_line_width(10);c.stroke();c.rectangle(60,56,1800,970);c.set_line_width(4);c.stroke()
_D=dict(ulD=(ulica,2.5),ulJ=(lambda c:ulica(c,"j"),2.5),ulN=(lambda c:ulica(c,"n"),2.5),ulV=(lambda c:ulica(c,"v"),2.5),hala=(hala,2.5),trgD=(trg,2.5),trgN=(lambda c:trg(c,"n"),2.5),trgJ=(lambda c:trg(c,"j"),2.5),trgV=(lambda c:trg(c,"v"),2.5),trgK=(lambda c:trg(c,"k"),2.5),putD=(put,2),putN=(lambda c:put(c,"n"),2),putJ=(lambda c:put(c,"j"),2),putV=(lambda c:put(c,"v"),2),plan=(planina,1),kap=(kapela,2.5),sobV=(soba,2),sobJ=(lambda c:soba(c,"j"),2),sobN=(lambda c:soba(c,"n"),2),vece=(vece,2.5),polje=(polje,2),krcma=(krcma,2),perg=(perg,0),reka=(reka,0))
_B={}
def B(c,k,fl=0):
    if k not in _B:_B[k]=bg(paint(_D[k][0],"dp_"+k),"dp_"+k,_D[k][1])
    c.set_source_surface(_B[k][fl],-lik.M_,-lik.M_);c.paint()
# ---------------------------------------------------------------- light
DAN=lambda x=960,y=560,R=900:foc(x,y,R,(.86,.85,.90),(.20,.17,.10),.26)
JUT=lambda x=960,y=560,R=900:foc(x,y,R,(.88,.80,.84),(.26,.18,.08),.28)
VEC_=lambda x=960,y=600,R=850:foc(x,y,R,(.78,.68,.78),(.34,.20,.08),.34)
NOC=lambda x=960,y=600,R=700,k=(.28,.26,.20):foc(x,y,R,(.62,.68,.96),k,.36)
SOB=lambda x=960,y=560,R=900:foc(x,y,R,(.76,.70,.70),(.36,.26,.14),.34)
KAP=lambda x=960,y=560,R=800,g=.25:LT((.62,.56,.70),[(x,y,R,(.52,.34,.14),g)],.36)
KIS=lambda x=960,y=600,R=800:foc(x,y,R,(.66,.72,.88),(.16,.14,.10),.34)
