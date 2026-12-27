import os,sys;os.environ["USPRAVNO"]="1";sys.path[:0]=["../lik","../viking-diary"]
import siroko
from svet import *
from svet import _sator_u
from lss import lss
from petlja import zaj
M,END=zaj();S=[]
def T(i,wd=None,n=0,dt=-.10):return (M[i]["s"]-.06) if wd is None else w(i,wd,n)+dt
def sh(t0,cm,fl=""):
    def de(f):S.append((max(0,t0),f,cm,fl));return f
    return de
A=lambda c,x,t,F,who=AH,**k:P(c,x,who,t,F,**k)
talk=lambda i,t:M[i]["s"]<=t<=M[i]["e"]
L=lambda s,t,t0,col=YL,x=540,y=300,z=150,t1=1e9,rot=0:lik.TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else 0
def G_(c,cx,cy,k,y=880):c.translate(540,y);c.scale(k,k);c.translate(-cx,-cy)   # the wide scene's coordinates, cx,cy in the middle of the phone
# ---------------------------------------------------------------- places
def pod(c,y,a,b):
    grad(c,[(0,a),(1,b)],(-100,y,1300,2100-y));q=random.Random(3);[soft(c,q.random()*1200-60,y+20+q.random()*(1950-y),150+q.random()*120,18+q.random()*20,q.choice([lic(hx(a),.4),shc(hx(b),.3)]),.5) for _ in range(46)]
def vt(c):
    k=hx("9a7450");grad(c,[(0,shc(k,.35)),(.6,k),(1,shc(k,.2))],(-100,-100,1300,1500))
    for j in range(16):x=-120+j*88;tap(c,[(540+(x-540)*.35,-100),(x-6,500),(x,1340)],22,shc(k,.45),.5,.5,1);tap(c,[(540+(x+34-540)*.35,-100),(x+28,500),(x+36,1340)],14,lic(k,.3),.35,.5,1)
    for x in(60,980):wood(c,x-24,-100,48,1450,hx("7a4e2e"),1,3)
    wood(c,-100,150,1300,44,hx("7a4e2e"),0,3);pod(c,1290,"7a5a3e","4a3426");[stit(c,x,y,s,j) for j,(x,y,s) in enumerate(((230,520,1.0),(850,500,1.0),(540,400,.85)))]
    for x,y,r_ in((180,1440,190),(920,1470,200),(540,1640,300)):c.new_path();E(c,x,y,r_*1.6,r_*.36);c.set_source_rgb(*hx("b89a78"));c.fill();[tap(c,[(x+r_*1.5*cos(a),y+r_*.33*sin(a)),(x+r_*1.6*cos(a),y+r_*.38*sin(a)),(x+r_*1.72*cos(a),y+r_*.42*sin(a))],9,hx("8a6a4a"),.9) for a in np.arange(0,2*pi,.22)]
def pus(c):nebo(c,[(0,"6ab4dc"),(1,"f4e4bc")],1000);[cloud(c,x,y,s) for x,y,s in((200,420,260),(860,300,300))];brda(c,1080,200,hx("e8c890"),3,7);brda(c,1150,150,hx("dcb474"),7,5);pod(c,1140,"dcb070","b07c44")
def zim(c):nebo(c,[(0,"8aa4c8"),(1,"e8ecf4")],1050);[cloud(c,x,y,s,hx("dfe6f0"),hx("a8b6cc")) for x,y,s in((160,360,340),(820,260,400))];brda(c,1060,190,hx("a8b8d4"),4,7);jele(c,1090,hx("4a6070"),5,34,180);pod(c,1080,"f2f6fc","b4c4dc")
_K={}
def B(c,k):
    if k not in _K:_K[k]=bg(paint(dict(vt=vt,pus=pus,zim=zim)[k],"vb_"+k),"vb_"+k,dict(vt=7).get(k,4))[0]
    c.set_source_surface(_K[k],-lik.M_,-lik.M_);c.paint()
LTT=lambda x=540,y=1000,R=950:LT((.76,.66,.64),[(x,y,R,(.42,.29,.14),0)],.30)
# ---------------------------------------------------------------- the crowd: twelve Vikings, one bowl
RED_=[(j,70+j*235,1130,.62) for j in range(5)]+[(j+5,180+j*240,1290,.70) for j in range(4)]+[(j+9,185+j*355,1480,.82) for j in range(3)]
BO=("5a6a5a","7a5a4a","4a5a6a","6a5a4a","5a5a6a","6a6a4a")
def gomila(c,t,F):
    for j,x,y,s in RED_:P(c,x,dict(VK[(j*5+j//6)%6],col=hx(BO[(j*2+1)%6])) if j<9 else VK[(0,1,3)[j-9]],t+j*.7,F(j),s=s,y=y,seed=j)
def prvi(c,t,u=0,d=1):
    B(c,"vt");gomila(c,t+40,lambda j:ex("grin" if (int((t+40)*2)+j)%3 else "laugh",look=(.6*(540-RED_[j][1])/420,.7)));k=dr(t,T(0,"one"),.25);zdela(c,540,1390-34*sin(pi*k)*(k<1),1.75,t+40,.75);L("12 VIKINGS",t+40,39,YL,540,250,150,40+T(0,"and"));L("1 BOWL",t+40,40+T(0,"one"),RED,540,250,190);return LTT()
sh(0,(1.0,1.05,540,1040))(prvi)
exec(open("umivanje.py").read())
@sh(T(1),(1.0,1.06,540,960),"w")
def _(c,t,u,d):B(c,"vt");G_(c,960,560,1.62);umiva(c,900,t,0,u,0);zdela(c,1010,800,1.3,t,.2);kapi(c,990,500,u%.45,12,hx("a8dcea"),200,-400,int(u/.45));return LTT()
@sh(T(1,"then"),(1.04,1.07,540,900))
def _(c,t,u,d):B(c,"vt");G_(c,960,560,1.62);umiva(c,900,t,0,u,1);zdela(c,1010,800,1.3,t,.4);kapi(c,960,420,u%.3,10,hx("a8dcea"),500*(-1)**int(u/.3),-500,int(u/.3));return LTT()
@sh(T(1,"blows")-.35,(1.08,1.16,560,900))
def _(c,t,u,d):B(c,"vt");G_(c,960,560,1.62);v=t-T(1,"blows");umiva(c,900,t,0,max(0,v),2);zdela(c,1040,800,1.3,t,.4+.3*dr(v,.3,.4));kapi(c,985,360,v-.3,16,hx("c8d468"),160,260,3);L("PFFFT!",t,T(1,"blows")+.25,GR,850,180,125,1e9,.10);return LTT()
@sh(T(1,"and"),(1.0,1.05,540,920))
def _(c,t,u,d):B(c,"vt");G_(c,1060,560,1.36);v=t-T(1,"spits");umiva(c,900,t,0,max(0,v+.2),3);zdela(c,1040,800,1.3,t,.7);kapi(c,1000,380,v,9,(1,1,1),220,-100,5);A(c,1335,t,ex("yuck",look=(-.9,.3)),fl=-1,s=.80);return LTT()
@sh(T(2),(1.0,1.04,540,960))
def _(c,t,u,d):
    B(c,"vt");G_(c,960,560,1.22);q=sm(dr(t,T(2,"passes",0,-.1),.6));x=890+120*q;P(c,700,VK[0],t,ex("grin",look=(.9,.1)),s=.84,ra=ap((230,300),(150,440),dr(q,.7,.3)),rh="mah",seed=0);P(c,1220,VK[1],t,ex("grin",look=(-.9,.1)),s=.84,fl=-1,ra=ap((150,440),(285,330),dr(q,.2,.5)),rh="mah",seed=1);zdela(c,x,560+50*sin(pi*q)-20,.95,t,.72);return LTT()
@sh(T(3),(1.0,1.05,540,940))
def _(c,t,u,d):B(c,"vt");G_(c,960,560,1.62);f_=int(u/.42)%4;umiva(c,900,t,1,u%.42+.12,f_);zdela(c,1030,800,1.3,t,.8);kapi(c,980,380,u%.42,10,hx(("a8dcea","a8dcea","c8d468","ffffff")[f_]),250,-200,f_);return LTT()
@sh(T(3,"in"),(1.0,1.12,540,960))
def _(c,t,u,d):B(c,"vt");zdela(c,540,900,3.0,t,.95);L("SAME WATER.",t,T(3,"same"),RED,540,420,150);return LTT(540,900)
@sh(T(4),(1.0,1.03,540,1000))
def _(c,t,u,d):
    B(c,"vt");k=T(4,"i'm");gomila(c,t,lambda j:ex("smile",look=(.5*(540-RED_[j][1])/420,.4)));q=bk(dr(t,k-.06,.25))
    [L(str(j+1),t,T(4)+.075*j,CR,x,y-800*s-10,96,k) for j,x,y,s in RED_ if t<k]
    if t>k-.06:P(c,540,AH,t,ex("flat",look=(0,0)),s=1.22,y=1900+700*(1-min(1,q)),head=.02*sin(t*3));L("13",t,T(4,"number",0,.12),RED,540,330,300)
    return LTT()
@sh(T(5),(1.0,1.05,540,940))
def _(c,t,u,d):
    B(c,"vt");G_(c,970,560,1.56);k=T(5,"cold");v=t-k;q=sm(v/.3);person(c,(900,GY),.92,dict(VK[5],lice=(1,) if v<.03 else ()),t,ex("sad",lid=.6,look=(.3,.5)) if v<0 else ex("shout",lid=1,mo=.9),la=(-150,440),ra=ap((76,66),(262,322),dr(v,-.02,.12)),rh="drz" if v<0 else "mah",lean=-.08*(v<0 and v>-.4)+.16*q,head=.2*q,seed=5);zdela(c,1040,800,1.3,t,.97);kapi(c,985,360,v-.02,30,hx("c8d468"),420,120,8);L("9",t,T(5,"nine"),YL,190,420,320);L("ACHOO!",t,k,GR,850,180,125,1e9,.10);return LTT()
@sh(T(6),(1.0,1.08,540,940))
def _(c,t,u,d):
    B(c,"vt");G_(c,900,560,1.34);e=T(6,"eleven",0,-.35);j=4 if t<e else 0;P(c,1110,VK[j],t,ex("grin",look=(-.7,.3)),s=.86,fl=-1,seed=j,la=(-96,372),ra=(96,372),lh="mah",rh="mah");zdela(c,1110,585,.62,t,1);A(c,690,t,ex("shock",look=(.9,.2),mo=0),s=.86,lean=-.04-.02*u);L("10" if t<e else "11",t,T(6) if t<e else e,YL,820,235,220);return LTT()
def kam(c,t,x,who,F):kamila(c,x,GY,.95,t,1,1);c.save();c.rectangle(x-500,GY-330*.95-1000,1000,1012);c.clip();person(c,(x+6,GY+8*sin(t*6)),.70,who,t,F,shad=0,nolegs=1);c.restore()
@sh(T(7),(1.0,1.04,540,960))
def _(c,t,u,d):
    k=t>T(7,"i've",1);B(c,"zim" if k else "pus");c.save();G_(c,960,560,1.30,960);jahanje(c,858+24*u,GY+20,1.0,AHW if k else AH,t,ex("worry" if k else "calm",look=(.8,0)));c.restore()
    if k:[(c.new_path(),c.arc((x_*1300+sin(t*1.1+p_)*30*v_-t*500*v_)%1300-90,(y_*2100+t*200*v_)%2100-60,3+8*v_*v_,0,2*pi),c.set_source_rgba(1,1,1,.55+.4*v_),c.fill()) for x_,y_,v_,p_ in SNF]
    L("ICE" if k else "DESERT",t,(T(7,"i've",1) if k else T(7))+.05,CR,540,300,170);return foc(540,960,900,(.82,.86,.96) if k else (.88,.86,.88),(.16,.13,.08),.26)
SNF=[(random.Random(j).random(),random.Random(j+500).random(),random.Random(j+900).random()**1.5*.9+.35,j*1.7) for j in range(130)]
@sh(T(7,"and"),(1.0,1.30,540,760),"w")
def _(c,t,u,d):B(c,"vt");P(c,540,AH,t,ex("shock",look=(.7,.4),mo=.05,sho=.8),s=1.45,y=1930,head=.02*sin(t*40));[(c.new_path(),E(c,430+j*76,600+300*((t*.9+j/4)%1),13,20),c.set_source_rgba(.65,.88,1,.9*(1-((t*.9+j/4)%1))),c.fill()) for j in range(4)];return LTT(540,800,800)
@sh(T(8),(1.0,1.05,540,940))
def _(c,t,u,d):B(c,"vt");G_(c,970,560,1.50);umiva(c,900,t,3,u%.5+.2,2 if u<.7 else 3);zdela(c,1040,800,1.3,t,1);kapi(c,990,360,u%.7,12,hx("c8d468"),120,250,int(u/.7));L("12",t,T(8)+.1,RED,190,430,280);return LTT()
@sh(T(9),(1.0,1.05,540,960))
def _(c,t,u,d):
    B(c,"vt");[P(c,x,VK[j],t,ex("grin",look=(-.5,.2)),s=.74,y=1330,seed=j,fl=-1) for j,x in((3,430),(4,700),(2,960))];G_(c,740,560,1.36);x=lambda t:(hod(t,T(9),1.0,1250,925),GY);q=dr(t,T(9,"holds"),.4);P(c,x,ROB,t,ex("calm",look=(-.8,0)),fl=-1,walk=1. if T(9)<t<T(9)+1. else 0.,s=.76,la=(-20,360),ra=(200-20*q,360),lh="mah",rh="mah");zdela(c,x(t)[0]-85-40*sm(q),612,.74,t,1);A(c,545,t,ex("shock",look=(.9,.4),mo=.1),s=.86,lean=-.10*sm(q));L("13",t,T(9,"holds",0,.2),RED,740,250,240);return LTT()
hod=lambda t,t0,d,x0,x1:x0+(x1-x0)*cl((t-t0)/d)
@sh(T(9,"and",2,-.15),(1.0,1.12,540,900))
def _(c,t,u,d):B(c,"vt");[P(c,x,VK[j],t,ex("grin",look=(-.2+(540-x)/900,.1),mo=.5),s=s,y=y,seed=j) for j,x,y,s in((3,330,1500,1.0),(4,760,1500,1.0),(0,130,1820,1.2),(1,540,1850,1.25),(2,960,1820,1.2))];return LTT(540,800)
@sh(T(10),(1.0,1.05,540,960),"w")
def _(c,t,u,d):B(c,"vt");G_(c,750,560,1.40);q=sm(u/.55);P(c,1010,ROB,t,ex("flat",look=(-.8,0)),fl=-1,s=.76);A(c,560,t,ex("worry",look=(.7,.5)),s=.86,la=ap((-60,330),(14,372),q),ra=ap((230,340),(282,366),q),lh="mah",rh="mah");zdela(c,870-180*q,600-22*q,.74,t,1);return LTT()
def nad(c,t,hy,F):P(c,540,AH,t,F,s=1.62,y=hy+800*1.62,lh="mah",rh="mah",la=(-276,352),ra=(280,352))
@sh(T(10,"and"),(1.0,1.10,540,980))
def _(c,t,u,d):B(c,"vt");nad(c,t,590-18*sm(u/d),ex("worry",look=(0,1),mo=.05));zdela(c,540,1150,3.1,t,1);return LTT(540,980)
@sh(T(10,"and",1),(1.10,1.24,540,1000))
def _(c,t,u,d):
    B(c,"vt");k=T(10,"something");m=T(10,"looks");z=M[10]["e"];q=.42*sm((t-k)/.5)+.58*sm((t-m)/.45);v=dr(t,z-.05,.18);bl=max(math.exp(-((t-z-.38)/.07)**2),math.exp(-((t-z-.66)/.07)**2));lx=0 if t<k+.45 else -.9 if t<k+.8 else .9 if t<m+.15 else 0;ly=.1 if t<m+.35 else -.75
    nad(c,t,572-24*v,mixx(ex("worry",look=(0,1),mo=.05),ex("shock",look=(0,1),mo=.12),v));zdela(c,540,1150,3.1,t,1);oci(c,540,1150,3.1,q,t,lx,ly,bl);return LTT(540,980)
@sh(T(11),(1.0,1.04,540,1000),"w")
def _(c,t,u,d):
    B(c,"vt");k=T(11,"like");o=T(11,"and");p=dr(t,o,.2);bl=math.exp(-(((t+.4)%1.3-.6)/.07)**2)
    P(c,540,AH,t,ex("smile",t,talk(11,t),look=(0,0)) if t<o else ex("worry",t,talk(11,t),look=(0,.2)),s=1.12,y=1690,la=(-186,424),ra=(186,424),lh="mah",rh="mah");zdela(c,540,1270,1.42,t,1);oci(c,540,1270,1.42,1,t,0,-.75 if t<k else -.1,bl)
    L("FULL STORY",t,T(11,"whole"),YL,540,250,150,k);L("ON YOUTUBE",t,T(11,"youtube"),RED,540,400,150,k);W3=(k,T(11,"share"),T(11,"subscribe"));lik.TX.append((lambda c,tt:lss(c,t,W3,M[11]["e"]-.12,540,235,1.0,1),0,0,0,t,0,0,0));return LTT()
sh(M[12]["s"]-.10,(1.0,1.0,540,1040))(lambda c,t,u,d:prvi(c,t-END))
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S];WHIP.update(j for j,q in enumerate(S) if q[3]=="w")
UD=[(T(4,"number",0,.12),16),(T(5,"cold"),26),(T(8)+.1,12)]
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return m[0]+(m[1]-m[0])*s,m[2],m[3],.0,j[0],j[1]
def scene(c,i,t):return FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i])
if __name__=="__main__":
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP]),open("ev.json","w"));go(scene,SHT,cam)
