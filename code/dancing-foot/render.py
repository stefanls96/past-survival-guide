"""vertical short from the long video about the dancing plague; people, places and things come from ../dancing-plague"""
import os,sys,ast;os.environ["USPRAVNO"]="1";sys.path[:0]=["../lik","../dancing-plague"]
import siroko
from stvari import *
from stvari import _D
from lss import lss
lik.setup(json.load(open("txt.json")));M=lik.G.M;lik.G.END=END=json.load(open("kraj.json"));CH=lik.G.CH;S=[]
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    CH[q][1]=min(CH[q][1],[m["e"] for m in M if m["s"]-.1<=CH[q][0]<m["e"]+.01][0]+.22)
def iz(f,*n):                                                                  # take these functions from the long video
    s=open("../dancing-plague/"+f).read()
    for d in ast.parse(s).body:
        if isinstance(d,ast.FunctionDef) and d.name in n:exec(ast.get_source_segment(s,d),globals())
iz("r1.py","prah","prozor","trof")
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
Z_=lambda i:M[i]["e"]
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
L=lambda s,t,t0,col=YL,x=540,y=270,z=150,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
K=1.6;DNO=1420;LX=lambda x,cx=960,k=K:540+(x-cx)*k;LY=lambda y,k=K:DNO+(y-950)*k
def G(c,cx=960,k=K,y=DNO):c.translate(540,y);c.scale(k,k);c.translate(-cx,-950)            # coordinates of the wide video, cx in the middle of the phone
_V={}
def B(c,k,cx=960):
    """background, then everything after it is in the coordinates of the wide video"""
    if (k,cx) not in _V:
        def f(c):c.save();G(c,cx);_D[k][0](c);c.restore()
        _V[k,cx]=bg(paint(f,f"df_{k}_{cx}"),f"df_{k}_{cx}",_D[k][1]*1.4)[0]
    c.set_source_surface(_V[k,cx],-lik.M_,-lik.M_);c.paint();G(c,cx)
SV=lambda amb,lp,x=540,y=880,R=1150:LT(amb,[(x,y,R,lp,0)],.30)
DAN=lambda:SV((.86,.85,.90),(.20,.17,.10));JUT=lambda:SV((.88,.80,.84),(.26,.18,.08));VEC_=lambda:SV((.78,.68,.78),(.34,.20,.08));SOB=lambda:SV((.76,.70,.70),(.36,.26,.14))
UX=930
def prvi(c,t,u=0,d=1):
    """the neighbour; it runs over the seam of the loop, so t goes on through 0"""
    B(c,"ulJ",UX);q=t+46*BT                                                     # keep the clock positive
    P(c,UX-262,HANS,q,ex("shock",look=(.9,0),mo=.1),s=.58,y=890,seed=3);P(c,UX+272,MUZT,q,ex("worry",look=(.9,0)),s=.58,y=890,fl=-1,seed=4,la=(-30,300),ra=(50,300),lh="mah",rh="mah")
    trof(c,UX,q,s=.70,y=950);L("1518",t,T(0,"1518")-.05,YL,540,210,180,T(0,"and"));L("DAY 4",t,T(0,"four")-.05,RED,540,210,180);return JUT()
sh(0,(1.0,1.06,540,1000))(prvi)
@sh(T(1),(1.0,1.05,540,1000),"w")
def _(c,t,u,d):B(c,"ulJ",UX);trof(c,UX,t+46*BT,v=2,s=.74);L("NO MUSIC",t,T(1,"music"),YL,540,200,150,T(1,"party"));L("NO PARTY",t,T(1,"party"),YL,540,200,150);return JUT()
@sh(T(1,"she"),(1.5,1.75,540,560))
def _(c,t,u,d):B(c,"ulJ",UX);trof(c,UX,t+46*BT,v=3,s=.84,F=ex("flat",look=(0,0),mo=.18,lid=.45),amp=.7);return JUT()
@sh(T(2),(1.0,1.05,540,900),"w")
def _(c,t,u,d):
    k=T(2,"open",0,-.05);f=T(2,"footsteps",0,-.15);c.translate(540,800);c.scale(1.52,1.52);c.translate(-960,-470);prozor(c,t,sk(t,k,.3,.08,.10),HANS,ex("worry",look=(.3,.6),mo=0))
    for q in range(5):L("TAP",t,f+.17*q,(YL,(1,1,1))[q%2],(230,850,500,260,820)[q],(300,250,390,1290,1340)[q],120,1e9,(-.1,.12,.05,-.08,.1)[q])
    return JUT()
@sh(T(3),(1.22,1.0,540,1060))
def _(c,t,u,d):
    B(c,"ulJ",UX);gomila(c,t,(800,850),n=6,s=.36,seed=3,X0=UX-380,X1=UX+380)
    for x,j,v,s_,y in((-235,7,0,.56,925),(0,4,4,.56,930),(235,1,1,.56,925),(-120,2,0,.66,985),(130,5,2,.66,985)):igra(c,UX+x,NAR[j],t,v=v,s=s_,y=y,seed=j+1,bt=.46)
    L("30",t,T(3,"thirty"),RED,540,240,260);return JUT()
@sh(Z_(3)+.16,(1.1,1.16,540,860))
def _(c,t,u,d):c.translate(540,800);c.scale(1.52,1.52);c.translate(-960,-470);prozor(c,t,1-sm(dr(u,.30,.25)),HANS,ex("shock",look=(0,.3),mo=0));return JUT()
@sh(T(4),(1.0,1.06,540,1000),"w")
def _(c,t,u,d):
    B(c,"vece");[P(c,960+x,dict(DOK[j],lice=(1,)) if j==1 else DOK[j],t,ex("flat",look=(.8*sin(t*1.7+j),-.5)),s=s_,y=y,seed=j,ra=(52,178+1.5*sin(t*3)) if j==1 else None,rh="mah",head=.05*sin(t*1.4+j*2)) for x,j,s_,y in((-205,0,.66,915),(205,2,.66,915),(0,1,.74,965))]
    [L("HMM...",t,T(4,"think")+.4*j,(1,1,1),x,y,100) for j,(x,y) in enumerate(((230,230),(850,230),(540,130)))];return SOB()
@sh(T(5),(1.0,1.06,540,1000),"w")
def _(c,t,u,d):
    n=T(5,"night");k=T(5,"day");e=T(5,"until");B(c,"trgD" if t<n else "trgN");gomila(c,t,(790,),n=6,s=.34,ples=0,seed=4,X0=600,X1=1320)
    [P(c,960+x,NAR[j],t,ex("shock",look=(.9,-.2),mo=.1),s=.58,y=905,fl=f,seed=j) for x,j,f in((-245,6,1),(240,8,-1))];P(c,960,DOK[0],t,ex("shout",t,1,look=(0,0),frown=0),s=.68,y=960,ra=(206,80+16*sin(t*8)),la=(-206,80-16*sin(t*8)),lh="mah",rh="mah",seed=0)
    L("DANCE",t,T(5,"dance"),YL,540,140,150,k);L("IT OUT!",t,T(5,"dance")+.15,YL,540,290,150,k);L("DAY",t,k,YL,540,140,150,e);L("+ NIGHT",t,n,(.7,.82,1),540,290,150,e);L("UNTIL CURED",t,e,GR,540,200,150);return DAN() if t<n else SV((.62,.68,.96),(.34,.32,.26))
@sh(T(6),(1.0,1.04,540,1000),"w")
def _(c,t,u,d):
    k=T(6,"band",0,-.12);B(c,"trgD");bina(c,850,420)
    if t<k:[P(c,960+x,NAR[j],t,ex("worry",look=(.6,-.1)),s=.60,y=835,seed=j) for x,j in((-180,9),(150,4))]
    else:c.save();c.rectangle(-100,-400,2200,1250);c.clip();bend(c,945,842+700*(1-sk(t,k,.30,.0,.12)),t,.58,1,205);c.restore();[puff(c,x,850,t-k,160,8,(.9,.85,.75),x,.5) for x in(742,960,1178)]
    L("A BAND?!",t,k+.1,YL,540,200,160);return DAN()
@sh(T(7),(1.0,1.04,540,1000),"w")
def _(c,t,u,d):
    B(c,"trgD");k=T(7,"drops",0,-.05);z=T(7,"climbs");h=t-k;bina(c,850,420,900,2040);igra(c,1200,NAR[1],t,v=1,s=.62,y=835,seed=2)
    if h>0:hleb(c,880+40*min(h,.6),min(935,660-60*h+1500*h*h),.58,min(h,.5)*4)
    if t<z:P(c,760,PEK,t,ex("calm",look=(.8,0)) if h<-.1 else ex("wow",look=(.9,-.3),mo=.15),s=.66,y=945,ra=(216,270) if h<0 else (200,330),rh="mah",held=lik3.iza(lambda c,x,y,a,b:hleb(c,x+20,y-38,.72)) if h<0 else None,seed=2)
    else:q=sm(dr(t,z,.45));igra(c,760+215*q,PEK,t,ex("wow",look=(.3,-.4),mo=.2),v=0,s=.66-.04*q,y=945-108*q-170*sin(pi*q),seed=2)
    return DAN()
@sh(T(7,"mother"),(1.0,1.05,540,1000))
def _(c,t,u,d):
    B(c,"trgD");k=T(7,"stranger",0,-.35);q=sm(dr(t,T(7,"hands"),.45));e=T(7,"nobody");s_=.70;xm,xs=790,1130
    if t<k+.5:P(c,xm,MAJ,t,ex("wow",look=(.9,-.3),mo=.12),s=s_,y=960,ra=(180+30*q,320) if q<1 else (190,300),la=(40+120*q,350) if q<1 else (-60,330),lh="mah",rh="mah",seed=2)
    else:igra(c,xm-70*cl((t-k-.5)/1.2),MAJ,t,ex("wow",look=(0,-.4),mo=.2),v=0,s=s_,y=960,seed=2)
    P(c,xs,MUZT,t,ex("calm",look=(.9,0)) if q<.3 else ex("shock",look=(.5,.5),mo=0) if t<e else ex("worry",look=(0,0),mo=0),fl=-1,s=s_,y=960,seed=4,ra=(150,340),la=(40,380),lh="mah",rh="mah");a=lok(xm,960,s_,205,330);b=lok(xs,960,s_,86,330,-1);beba(c,a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q-34*sin(pi*q)+14,.80,t);L("?",t,k+.2,YL,800,210,200);return DAN()
@sh(T(8),(1.0,1.35,540,760),"w")
def _(c,t,u,d):
    k=T(8,"look");g=1+.3*sin(pi*t/BT)**2;B(c,"trgV");bina(c,760,400);[igra(c,960+x,NAR[j],t,v=v,s=.52,y=752,seed=j+1) for x,j,v in((-240,4,0),(240,2,4))];[nota(c,960+x+12*sin(t*4+j),y+10*sin(t*5+j),1.0*g,NC[j%4],.95,j%2) for j,(x,y) in enumerate(((-250,250),(-130,190),(120,180),(260,260)))]
    P(c,960,HANS,t,ex("worry",look=(.5*sin(t*4),-.2),mo=0) if t<k else ex("shock",look=(0,1),mo=0),s=.84,y=1050,seed=3,head=.10*sm(dr(t,k,.25)));return VEC_()
def stope(c,t,a,b,dx=(0,0),dy=(0,0)):
    """Hans's feet, close up. a,b = how far up the toes are (back foot, front foot)"""

    c.set_source_surface(_VB(),-lik.M_,-lik.M_);c.paint()
    for X,Y,q,o in((330,1250,a,0),(590,1310,b,1)):X+=dx[o];soft(c,X+60,(1250,1310)[o]+6,230,26,(.1,.06,.12),.55);cip(c,X,Y+dy[o],1.32,q,HANS["boot"],HANS["leg"],vis=1200)
def _VB():
    if "st" not in _V:
        def f(c):c.save();c.translate(540,1150);c.scale(2.8,2.8);c.translate(-960,-730);_D["trgV"][0](c);c.restore();kaldr_(c)
        _V["st"]=bg(paint(f,"df_st"),"df_st",5)[0]
    return _V["st"]
def kaldr_(c):
    """big cobbles under the feet"""
    grad(c,[(0,"b89a88"),(1,"6a5248")],(-100,1010,1300,1100));q=random.Random(4);y=1030;r_=26
    while y<2000:
        x=-120+q.random()*70
        while x<1200:w_=r_*(2.6+q.random()*1.2);k=q.choice([lic(hx("b89a88"),.25),shc(hx("8a7460"),.14),mix(hx("b89a88"),hx("8a7460"),.5)]);c.new_path();E(c,x+w_/2,y,w_/2-4,r_*.66);c.set_source_rgba(*k,.7);c.fill();x+=w_
        y+=r_*1.4;r_*=1.12
@sh(T(9),(1.0,1.10,560,1150))
def _(c,t,u,d):
    q=abs(sin(pi*t/BT));stope(c,t,0,.95*q);q<.25 and [tap(c,[(845+40*cos(a),1296+14*sin(a)),(845+110*cos(a),1296+60*sin(a))],13,YL,1) for a in(-2.6,-2.0,-1.1,-.5)];return VEC_()
@sh(T(10),(1.05,1.10,540,800),"w")
def _(c,t,u,d):B(c,"trgV");P(c,960,HANS,t,ex("shout",t,1,look=(0,1)),s=.86,y=1060,seed=3,ra=(130,330),rh="pok",head=.11);L("STOP IT.",t,T(10,"stop"),RED,540,250,170);return VEC_()
K0=Z_(10);RIB=(K0+.30,K0+.68,K0+1.06);ROUT=K0+2.55
@sh(K0+.05,(1.0,1.16,560,1180))
def _(c,t,u,d):
    v=t-K0;q=.05*sin(v*46)*(2.0<v)+.10*(sin(v*30)>.75)*(1.3<v<1.6);stope(c,t,0,max(0,q));lik.TX.append((lambda c,tt:lss(c,t,RIB,ROUT,540,300,1.05,1,"FOLLOW"),0,0,0,t,0,0,0))
    L("FULL STORY",t,K0+1.3,YL,540,1490,100,ROUT+.1);L("ON OUR YOUTUBE",t,K0+1.45,(1,1,1),540,1600,90,ROUT+.1);return SV((.62,.56,.70),(.40,.26,.14),560,1150,900)
PR=END-.50
@sh(T(11),(1.16,1.0,560,1150))
def _(c,t,u,d):f=lambda o:max(0,sin(pi*(t/BT+o)));stope(c,t,f(0),f(1),dy=(-110*f(0),-110*f(1)),dx=(24*sin(pi*t/BT*.5),-24*sin(pi*t/BT*.5)));prah(c,540,1310,t,1.5);return VEC_()
sh(PR,(1.0,1.0,540,1000))(lambda c,t,u,d:prvi(c,t-END))
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S];WHIP.update(j for j,q in enumerate(S) if q[3]=="w")
UD=[(T(3,"thirty"),12),(T(6,"band",0,-.12)+.05,16),(T(11),16)]
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return m[0]+(m[1]-m[0])*s,m[2],m[3],.0,j[0],j[1]
def scene(c,i,t):return FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i])
if __name__=="__main__":
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP],RIB=RIB,PR=PR),open("ev.json","w"));go(scene,SHT,cam)
