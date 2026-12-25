import sys;sys.path.insert(0,"../lik")
from lik3 import *
from town import tudor
LN=hx("211a29")
import lik3 as L3
_kos=L3.kos;RUKA=[((170,320),(272,262))]
def kos2(side,W_,tg):
    # the arm that carries the lantern: elbow low and close to the body, forearm forward, so the lantern hangs free
    if side<0 or tg!="fenjer":return _kos(side,W_,tg)
    (ex_,ey),(wx,wy)=RUKA[0];v=hyp(wx-ex_,wy-ey);return (100,204),(ex_,ey),(wx,wy),(wx+(wx-ex_)/v*30,wy+(wy-ey)/v*30)
L3.kos=kos2
def lampa(k=1):
    """old lantern, carried by the ring"""
    def fn(c,x,y,a,b):
        c.save();c.translate(x,y+2);c.rotate(-.03);c.scale(k,k);tap(c,[(0,2),(-19,22),(-24,46)],7,LN,1,1,1);tap(c,[(0,2),(19,22),(24,46)],7,LN,1,1,1);c.translate(0,24);g=hx("6a4a34");pass
        obj(c,lambda:(path(c,[(-34,44),(-22,18),(22,18),(34,44)]),c.close_path()),g,LN,5,lambda:soft(c,-14,26,20,10,lic(g,.6),.8))
        obj(c,lambda:c.rectangle(-32,44,64,82),hx("ffd878"),LN,5,lambda:(soft(c,0,92,40,50,(1,.98,.78),1),soft(c,-34,60,16,60,hx("e08a34"),.8),soft(c,34,60,16,60,hx("e08a34"),.8)))
        flame(c,0,120,.62,1.3);[crta(c,[(q*32,46),(q*32,124)],8,g) for q in(-1,1)]
        obj(c,lambda:c.rectangle(-40,122,80,18),g,LN,5,lambda:soft(c,20,138,40,10,shc(g,.6),.8));c.restore()
    return fn
def nebo(c,W_,H_,top="131a45",bot="5a68b4",n=150,mx_=0,my=0,mr=0,seed=5):
    grad(c,[(0,top),(1,bot)],(0,0,W_,H_));q=random.Random(seed)
    for _ in range(n):
        x,y,r=q.random()*W_,q.random()**1.3*H_*.62,q.uniform(1.2,3.4)*W_/1900
        c.new_path();c.arc(x,y,r,0,2*pi);c.set_source_rgba(1,1,.92,q.uniform(.35,.95));c.fill()
        if q.random()<.10:fillp(c,[(x,y-r*5),(x+r*.8,y-r*.8),(x+r*5,y),(x+r*.8,y+r*.8),(x,y+r*5),(x-r*.8,y+r*.8),(x-r*5,y),(x-r*.8,y-r*.8)],(1,1,.92),.85)
    if mr:
        soft(c,mx_,my,mr*4.4,mr*4.4,(1,.97,.80),.42);m=hx("fff4cc");obj(c,lambda:E(c,mx_,my,mr,mr),m,hx("8a7c5c"),4,lambda:(soft(c,mx_+mr*.5,my+mr*.5,mr*.9,mr*.9,hx("d8c088"),.75),[(c.new_path(),E(c,mx_+a*mr,my+b*mr,r*mr,r*mr*.92),c.set_source_rgba(*hx("e0cc98"),.9),c.fill()) for a,b,r in((-.35,-.25,.20),(.30,.28,.24),(.32,-.40,.12),(-.2,.42,.10))]))
def piramida(c,x,y,s):
    k=hx("e0b466");c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:(path(c,[(-130,4),(-10,-168),(130,4)]),c.close_path()),k,LN,5,lambda:(fillp(c,[(-10,-168),(130,4),(34,4)],shc(k,.42)),[crta(c,[(-10-j*17,-168+j*25),(-10+j*6.3,-168+j*25)],3,shc(k,.5),.55) for j in range(1,7)],[crta(c,[(-10+j*6.3,-168+j*25),(-10+j*20,-168+j*25)],3,shc(k,.7),.55) for j in range(1,7)],soft(c,-60,-40,50,60,lic(k,.7),.55)));c.restore()
def hram(c,x,y,s):
    k=hx("efe4cc");d=shc(k,.45);c.save();c.translate(x,y);c.scale(s,s)
    obj(c,lambda:c.rectangle(-104,-96,208,84),d,LN,4.5,lambda:soft(c,0,-20,120,50,(1,.78,.4),.55))
    for j in range(5):X=-92+j*42;obj(c,lambda:c.rectangle(X,-98,18,86),k,LN,4.5,lambda:(soft(c,X+20,-50,10,60,d,.9),crta(c,[(X+7,-94),(X+7,-14)],2.4,d,.7)))
    obj(c,lambda:c.rectangle(-120,-14,240,20),k,LN,5,lambda:soft(c,40,6,130,10,d,.8));obj(c,lambda:c.rectangle(-116,-116,232,20),k,LN,5,lambda:soft(c,40,-96,120,10,d,.7))
    obj(c,lambda:(path(c,[(-126,-114),(0,-174),(126,-114)]),c.close_path()),k,LN,5,lambda:(fillp(c,[(-82,-120),(0,-160),(82,-120)],d,.8),soft(c,-50,-140,50,16,(1,1,.95),.6)));c.restore()
def zamak(c,x,y,s):
    k=hx("a9b0c8");c.save();c.translate(x,y);c.scale(s,s)
    obj(c,lambda:(path(c,[(-76,4),(-76,-84)]+[p for j in range(6) for p in((-76+j*27,-100),(-76+j*27+15,-100),(-76+j*27+15,-84),(-76+j*27+27,-84))][:-2]+[(76,-84),(76,4)]),c.close_path()),shc(k,.18),LN,5,lambda:(soft(c,40,-20,60,80,shc(k,.6),.6),[crta(c,[(a,b),(a+16,b)],3,shc(k,.6),.7) for a,b in((-50,-64),(30,-58),(-56,-30),(44,-30))]))
    obj(c,lambda:(path(c,[(-24,4),(-24,-34),(-24,-62,24,-62,24,-34),(24,4)]),c.close_path()),hx("4a3024"),LN,5,lambda:[crta(c,[(q*12,-60),(q*12,4)],3,hx("2e1c16"),.8) for q in(-1,0,1)])
    for q in(-1,1):
        X=q*96;obj(c,lambda:c.rectangle(X-28,-134,56,138),k,LN,5,lambda:(soft(c,X+28,-60,24,90,shc(k,.55),.85),soft(c,X-18,-110,14,40,lic(k,.7),.7)));obj(c,lambda:c.rectangle(X-9,-104,18,30),hx("ffd564"),LN,4);r=hx("cc5648");obj(c,lambda:(path(c,[(X-40,-132),(X,-204),(X+40,-132)]),c.close_path()),r,LN,5,lambda:(fillp(c,[(X,-204),(X+40,-132),(X+6,-132)],shc(r,.45)),soft(c,X-14,-150,16,18,lic(r,.6),.7)));crta(c,[(X,-204),(X,-232)],5,LN);fillp(c,[(X+2,-232),(X+30,-222),(X+2,-212)],hx("ffd564"))
    c.restore()
def dvokrilac(c,x,y,s,rot=-.08):
    k=hx("d8584a");g=hx("f0cc80");c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);[crta(c,[(a,-44),(a-6,40)],6,LN) for a in(-44,34)]
    obj(c,lambda:(path(c,[(74,-10),(112,-54),(130,-50),(118,2)]),c.close_path()),shc(k,.2),LN,5);obj(c,lambda:(path(c,[(-104,0),(-96,-34,-40,-30,20,-26),(70,-22,110,-14,126,-4),(110,10,40,26,-20,28),(-70,30,-100,26,-104,0)]),c.close_path()),k,LN,5,lambda:(soft(c,0,26,130,20,shc(k,.6),.95),soft(c,-30,-22,70,10,lic(k,.7),.8)))
    obj(c,lambda:(path(c,[(-70,-56),(48,-62),(60,-50),(48,-42),(-70,-36),(-82,-46)]),c.close_path()),g,LN,5,lambda:soft(c,0,-38,80,10,shc(g,.5),.8));obj(c,lambda:(path(c,[(-76,30),(42,26),(54,38),(42,48),(-76,52),(-88,42)]),c.close_path()),g,LN,5,lambda:soft(c,0,52,80,10,shc(g,.5),.8))
    obj(c,lambda:E(c,-106,-2,10,13),g,LN,4.5);c.new_path();E(c,-114,-2,7,58);c.set_source_rgba(1,1,1,.38);c.fill();crta(c,[(-114,-52),(-114,48)],6,LN);c.restore()
    [crta(c,[(x+s*(150+j*46),y-s*(16+j*4)),(x+s*(172+j*46),y-s*(18+j*4))],4*s,(1,1,1),.55-.1*j) for j in range(4)]
def sneg(c,W_,H_,y,am,seed=3,ln=1):
    a,b=hx("dfe6ff"),hx("8e9cd8");f=lambda x:y-am*sin(pi*x/W_)+am*.25*sin(x/W_*9);P=[(x,f(x)) for x in range(-20,int(W_)+40,20)]
    def pp():c.move_to(-20,H_+20);[c.line_to(*p) for p in P];c.line_to(W_+40,H_+20);c.close_path()
    g=C.LinearGradient(0,y-am,0,min(H_,y+420));g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.new_path();pp();c.set_source(g);c.fill();q=random.Random(seed)
    c.save();c.new_path();pp();c.clip()
    for _ in range(46):X=q.random()*W_;Y=y+20+q.random()*(H_-y);soft(c,X,Y,150,24,hx("7c8ccc") if _%2 else (1,1,1),.35)
    c.restore();c.new_path();[c.line_to(*p) for p in P];c.set_source_rgb(*(LN if ln else hx('8e9cd8')));c.set_line_width(5);c.stroke();return f
def pahulje(c,W_,H_,n,seed=9):
    q=random.Random(seed);[(c.new_path(),E(c,q.random()*W_,q.random()*H_,(r:=q.uniform(2,5.5)),r),c.set_source_rgba(1,1,1,q.uniform(.4,.9)),c.fill()) for _ in range(n)]
def svetlo(s,W_,H_,amb,lamps,vig=.2):
    """same light as in the videos: ambient, warm lamps, glow, paper"""
    s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(H_,s.get_stride()//4,4)[:,:W_,:3].astype(np.float32);Y,X=np.mgrid[0:H_,0:W_].astype(np.float32);m=np.empty((H_,W_,3),np.float32);m[:]=amb[::-1]
    gl=np.zeros((H_,W_,3),np.float32)
    for x,y,R,col,g in lamps:d=np.sqrt((X-x)**2+(Y-y)**2);k=np.exp(-(d/R)**1.9)[...,None];m+=k*np.array(col[::-1],np.float32);gl+=g*np.exp(-(d/(R*.5))**1.3)[...,None]*np.array([10,42,80],np.float32)
    m*=(1-vig*np.clip(((X/W_-.5)**2+(Y/H_-.5)**2)*2-.15,0,1))[...,None];n=np.random.default_rng(2).normal(size=(H_//2,W_//2)).astype(np.float32);n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.1),(W_,H_));return np.clip(a*m*(1+.022*n[...,None]/n.std())+gl,0,255).astype(np.uint8)
def naslov(c,x,y,z,z2,dy):txt(c,"PAST SURVIVAL GUIDE",x,y,z,YL);txt(c,"They really did this.",x,y+dy,z2,CR)
def platno(W_,H_):s=C.ImageSurface(C.FORMAT_RGB24,W_,H_);return s,C.Context(s)
def kraj(img,W_,H_,fn,out):
    s=C.ImageSurface.create_for_data(bytearray(np.dstack([img,np.full((H_,W_),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,W_,H_);c=C.Context(s);fn(c);s.flush();cv2.imwrite(out,np.frombuffer(s.get_data(),np.uint8).reshape(H_,W_,4)[:,:,:3])
def covek(c,x,y,s,F,lamp=1.35):person(c,(x,y),s,MAN,.4,F,ra="fenjer",rh="drz",held=lampa(lamp),seed=2,blink=False,shad=0)
F0=ex("worry",look=(.75,-.05),mo=.16)
def yt():
    W_,H_=2560,1440;s,c=platno(W_,H_);nebo(c,W_,H_,n=260,mx_=2250,my=300,mr=100);f=sneg(c,W_,H_,870,18,ln=0)
    for x,w_,sd in((-150,360,1),(235,290,2),(2130,300,4),(2440,330,3)):tudor(c,x,w_,f(x+150)-330+30*(sd%2),f(x+150)+6,[hx("ead9b6"),hx("dcbf96"),hx("e6d0aa"),hx("d9b48c")][sd-1],sd,1,1)
    f=sneg(c,W_,H_,882,14,4);gy=886
    piramida(c,1130,gy-12,.86);hram(c,1400,gy-12,.80);zamak(c,1665,gy-10,.72);dvokrilac(c,1935,792,.78)
    pahulje(c,W_,H_,170);soft(c,690,1080,150,22,(.12,.10,.28),.55);covek(c,680,1078,.555,F0)
    img=svetlo(s,W_,H_,(.86,.86,1.0),[(852,850,400,(.34,.20,.02),.8)]);kraj(img,W_,H_,lambda c:naslov(c,1425,588,112,56,88),"yt.png")
def fb():
    W_,H_=1640,624;s,c=platno(W_,H_);nebo(c,W_,H_,n=190,mx_=1490,my=108,mr=58);f=sneg(c,W_,H_,474,16,ln=0);tudor(c,-120,270,190,480,hx("ead9b6"),1,1,1);f=sneg(c,W_,H_,482,12,4)
    piramida(c,688,476,.72);hram(c,880,474,.70);zamak(c,1085,474,.62);dvokrilac(c,1280,398,.54)
    pahulje(c,W_,H_,90);soft(c,380,600,140,18,(.12,.10,.28),.55);covek(c,372,598,.56,F0,1.35)
    img=svetlo(s,W_,H_,(.86,.86,1.0),[(532,372,340,(.34,.20,.02),.8)]);kraj(img,W_,H_,lambda c:naslov(c,948,190,79,46,74),"fb.png")
def logo():
    N=1080;s,c=platno(N,N);g=C.RadialGradient(540,500,40,540,540,760);[g.add_color_stop_rgb(p,*hx(q)) for p,q in((0,"ffe08a"),(.45,"f8b44c"),(1,"d9702c"))];c.set_source(g);c.paint()
    c.save();c.translate(540,470);c.rotate(.12);[(c.rotate(2*pi/16),fillp(c,[(0,0),(-96,-1100),(96,-1100)],(1,.95,.7),.20)) for _ in range(16)];c.restore()
    person(c,(540,2150),2.05,MAN,.4,F0,seed=2,blink=False,shad=0,nolegs=1);img=svetlo(s,N,N,(.98,.96,.96),[(620,420,700,(.10,.08,.02),0)],.18);cv2.imwrite("logo.png",img)
if __name__=="__main__":yt();fb();logo()
