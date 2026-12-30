"""people, things and places of the story about the king who ate poison"""
import os,sys,importlib.util;os.environ["USPRAVNO"]="1";sys.path[:0]=["../lik"]
_s=importlib.util.spec_from_file_location("krompir_stvari","../potato-thieves/stvari.py");_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m)
globals().update({k:v for k,v in vars(_m).items() if not k.startswith("__")})
import lik,lik3
GN=hx("6fe03a");GD=hx("2f8a24");GOL=hx("efc24e");GOD=hx("5a3a10");LJ=hx("6a3a86")
# ---------------------------------------------------------------- crown on any hair, Greek helmet with a crest
_h1=lik3.hat
def kruna(c,x=0,y=0,s=1,rot=0):
    """gold crown, its lower edge at y, about 200 wide"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);L=mx.LW
    obj(c,lambda:(path(c,[(-94,-4),(-104,-92),(-62,-46),(-40,-112),(2,-52),(44,-112),(64,-46),(106,-92),(96,-4),(40,14,-40,14,-94,-4)]),c.close_path()),GOL,GOD,L,lambda:(soft(c,-80,-20,46,70,hx("a87420"),.85),soft(c,50,-30,30,24,(1,1,.85),.8),tap(c,[(-90,-14),(0,4),(92,-14)],5,hx("a87420"),.8,1,1)))
    for a,b,k in((-104,-96,"d8483e"),(-40,-116,"4a8ad0"),(44,-116,"d8483e"),(106,-96,"4a8ad0")):obj(c,lambda:E(c,a,b,11,11),hx(k),GOD,L*.8)
    obj(c,lambda:E(c,2,-22,13,14),hx("d8483e"),GOD,L*.8,lambda:soft(c,-2,-27,5,5,(1,1,1),.9));c.restore()
def hat(c,P,a,b,layer):
    k=P.get("hat");L=mx.LW
    if k=="kacigaG":
        if layer==1:
            g=P.get("hcol",hx("c89a3c"));ln=hx("4a3010")
            obj(c,lambda:(path(c,[(-70,-150),(-120,-230,10,-276,60,-240),(120,-214,150,-130,140,-60),(110,-120,70,-160,10,-168)]),c.close_path()),hx("c8382e"),hx("4a1014"),L,lambda:[tap(c,[(-50+q*26,-160+q*6),(-46+q*30,-210+q*8),(-30+q*32,-246+q*14)],5,hx("7a1c1c"),.7) for q in range(6)])
            obj(c,lambda:(path(c,[(-100,40),(-122,-60,-90,-176,4,-176),(96,-176,122,-80,104,40),(84,60),(74,10,72,-20,64,-34),(30,-54),(20,10),(8,-54),(-40,-44),(-66,-20,-66,20,-72,64)]),c.close_path()),g,ln,L,lambda:(soft(c,-90,-60,46,110,shc(g,.55),.9),soft(c,50,-130,34,30,(1,1,.85),.8),tap(c,[(-96,-60),(0,-86),(100,-60)],6,shc(g,.5),.7,1,1)))
        return
    _h1(c,P,a,b,layer)
    if P.get("krn") and layer==1:kruna(c,2,-84,.92)
lik3.hat=hat
_o1=lik3.okovr;_p1=lik3.POSLE[0]
def _posle(c,P):
    """the cape also lies over the root of a sleeve that is raised in front of the face; the beard stays in front of the cape"""
    if P["top"]!="dress":return _p1(c,P)
    c.save();c.new_path();[c.line_to(*q) for q in((68,120),(68,165),(34,196),(34,320),(270,320),(270,120))];c.close_path();c.clip();_o1(c,P);c.restore()
lik3.POSLE[0]=_posle
def skut(c,x,y,s,P):
    """the long robe of a sitting king falls over his legs down to the feet"""
    k=P["col"];c.save();c.translate(x,y);c.scale(s,s);c.translate(0,-800);mx.LW=3.4/s;L=mx.LW
    def pp():
        path(c,[(-146,600),(-152,650,-140,700,-150,738)]);xs=[-150+60*i for i in range(6)]
        for a,b in zip(xs,xs[1:]):c.curve_to(a+18,752,b-18,752,b,738)
        c.curve_to(140,700,152,650,148,600);c.curve_to(118,626,62,622,30,602);c.curve_to(10,590,-10,590,-30,602);c.curve_to(-62,622,-116,626,-146,600);c.close_path()
    def sh():
        [tap(c,[(a,612),(a*.96,680),(b,752)],12,shc(k,.5),.7,0,1) for a,b in((-88,-96),(-30,-34),(34,38),(92,98))];soft(c,-140,680,40,90,shc(k,.5),.7);c.new_path();c.move_to(-156,722);[c.curve_to(a+18,736,b-18,736,b,722) for a,b in zip([-156,-93,-30,33,93],[-93,-30,33,93,156])];c.set_source_rgb(*P["trim"]);c.set_line_width(12);c.stroke()
    obj(c,pp,k,lin(k),L*1.05,sh);c.restore();mx.LW=3.4
# ---------------------------------------------------------------- people
TK=hx("d8a83a")
OTAC=folk(S2,hx("8a8078"),hx("9a3a34"),top="dress",sal=hx("e8cf9a"),hat="short",beard=hx("9a9088"),long=.5,krn=1,trim=TK,iris=hx("5a7a4a"),fat=1.15)
MAMA=folk(S1,hx("2a1c22"),LJ,top="dress",fem=1,hat="short",pletenice=1,sal=hx("e6d2f0"),trim=TK,iris=hx("4a9a4a"),w=.95)
KO=hx("2f7a78")
DEC=folk(S1,hx("3a2620"),KO,hat="curls",trim=TK,belt=hx("8a5a34"),iris=hx("7a4a24"),boot=hx("7a4e34"),es=1.18,chin=108,w=1.03,freck=1)
MLAD=dict(DEC,must=None,es=1,chin=122,w=1,freck=0,col=hx("4a7a70"),trim=hx("8a7a5a"))                       # in the mountains, grown up
BRAD=dict(MLAD,beard=hx("3a2620"))
KRALJ1=dict(MLAD,trim=TK,col=KO,top="dress",sal=hx("e8cf9a"),beard=hx("3a2620"),krn=1)
KRALJ2=dict(KRALJ1,hair=hx("a8a29c"),beard=hx("b4aea6"),bcol=hx("8a847e"),long=.4)
SIN=folk(S1,hx("6a3a20"),hx("c8583a"),hat="curls",trim=TK,belt=hx("5a3a26"),must=hx("6a3a20"),iris=hx("7a4a24"),mw=1.1)
GO=[folk((S3,S1,S4,S2)[j],hx(("c89a50","3a2a24","2a2020","b8b0a8")[j]),hx(("6a8ab8","d8a860","8aa85a","b87a9a")[j]),top="toga",sash=hx(("e8dcc4","a8483e","e0d0b0","5a6aa0")[j]),slv=hx(("6a8ab8","d8a860","8aa85a","b87a9a")[j]),hat=("laurel","curls","short","short")[j],beard=(None,hx("3a2a24"),None,hx("c4bcb4"))[j],must=(None,None,hx("2a2020"),None)[j],iris=hx(("5a88b0","5a3a22","5a3a22","6a8a9a")[j])) for j in range(4)]
UB=folk(S2,hx("2a2228"),hx("3a3448"),hat="hood",hcol=hx("3a3448"),mantle=hx("3a3448"),must=hx("2a2228"),mw=1.3,iris=hx("6a8a4a"))
VOJ=[folk((S1,S3,S2,S4)[j],hx("3a2a24"),hx("b8443a"),hat="kacigaG",beard=(hx("3a2a24"),None,hx("6a4a30"),None)[j],trim=TK,belt=hx("5a3a26"),iris=hx("5a3a22")) for j in range(4)]
# ---------------------------------------------------------------- things
def pehar(c,x,y,s=1,rot=0,liq=None,t=0):
    """gold cup, about 90 wide and 130 high; x,y is the middle of its stem"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);g=GOL;L=4.5
    obj(c,lambda:(path(c,[(-34,56),(-30,40,-10,38,-7,28),(-7,0),(7,0),(7,28),(10,38,30,40,34,56)]),c.close_path()),g,GOD,L,lambda:soft(c,-20,50,20,10,hx("a87420"),.8))
    if liq:obj(c,lambda:E(c,0,-70,45,13),liq,GOD,L)
    obj(c,lambda:(path(c,[(-46,-70),(-48,-20,-24,4,0,4),(24,4,48,-20,46,-70),(26,-58,-26,-58,-46,-70)]),c.close_path()),g,GOD,L,lambda:(soft(c,-34,-30,18,40,hx("a87420"),.85),soft(c,18,-44,10,18,(1,1,.85),.9),tap(c,[(-44,-46),(0,-34),(44,-46)],5,hx("a87420"),.8,1,1)))
    c.restore()
    if liq==GN:para(c,x,y-80*s,t,s)
def para(c,x,y,t,s=1,n=4):
    """green fumes"""
    for j in range(n):z=(t*.7+j/n)%1;c.new_path();E(c,x+(-24+j*16)*s+14*sin(z*6+j)*s,y-120*z*s,(9+20*z)*s,(8+17*z)*s);c.set_source_rgba(*GN,.55*(1-z)*min(1,z*6));c.fill()
def u_ruci(f):
    """thing held in the hand: its middle on the palm, only the thumb over it"""
    def g(c,x,y,a,b):f(c,x,y)
    g.ravno=1;return g
def drp(s=1,rot=0,liq=hx("8a2438"),t=0,dy=-6):return u_ruci(lambda c,x,y:pehar(c,x,y+dy,s,rot,liq,t))
def lob(c,x,y,s,al=1,col=(1,1,1)):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();E(c,0,-4,20,18);c.rectangle(-11,8,22,14);c.set_source_rgba(*col,al);c.fill();c.set_source_rgba(*hx("1c4a18"),al)
    for d in(-1,1):c.new_path();E(c,d*8,-3,5.5,6.5);c.fill()
    for d in(-5,0,5):c.rectangle(d-1.2,14,2.4,8);c.fill()
    c.restore()
def boca(c,x,y,s=1,rot=0,pun=1.,t=0,cep=1):
    """green poison bottle, 70 wide and 130 high, x,y = its middle"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);L=4.5;ln=hx("173a14")
    cep and obj(c,lambda:c.rectangle(-13,-86,26,24),hx("b8824e"),LN,L)
    def bt():path(c,[(-14,-64),(14,-64),(14,-34),(36,-22,40,0,40,20),(40,52,30,60,0,60),(-30,60,-40,52,-40,20),(-40,0,-36,-22,-14,-34)]);c.close_path()
    obj(c,bt,hx("b8e0a8"),ln,L,lambda:(c.rectangle(-60,60-86*pun,120,120),c.set_source_rgb(*GN),c.fill(),soft(c,-28,30,16,40,GD,.8),soft(c,20,-6,9,16,(1,1,1),.8)))
    lob(c,0,18,1.0);c.restore()
def drb(s=1,rot=0,pun=1.,dy=-14):return u_ruci(lambda c,x,y:boca(c,x,y+dy,s,rot,pun))
def batak(c,x,y,s=1,rot=0,griz=0):
    """chicken leg; the hand holds its bone at x,y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);b=hx("f6ecd6");m=hx("c07a38")
    obj(c,lambda:(c.rectangle(-9,-46,18,70)),b,LN,4.5);[obj(c,lambda:E(c,d*9,28,12,11),b,LN,4.5) for d in(-1,1)];c.rectangle(-7,10,14,14);c.set_source_rgb(*b);c.fill()
    obj(c,lambda:(path(c,[(-16,-40),(-60,-70,-62,-140,-10,-160),(50,-168,66,-110,46,-76),(36,-56,24,-48,16,-40)]),c.close_path()),m,hx("4a2614"),5,lambda:(soft(c,-34,-80,26,50,shc(m,.5),.85),soft(c,16,-130,18,18,lic(m,.7),.8)))
    [(c.new_path(),E(c,34-q*20,-142+q*14-6*(q%2),20,18),c.set_source_rgb(*hx("f2dcb4")),c.fill()) for q in range(griz)];c.restore()
def drk_(s=1,rot=0,griz=0):return u_ruci(lambda c,x,y:batak(c,x,y,s,rot,griz))
def tanjir(c,x,y,s=1,st="pile",liq=None,t=0):
    c.save();c.translate(x,y);c.scale(s,s);w=hx("e8dcc6")
    obj(c,lambda:E(c,0,0,124,26),w,LN,5,lambda:(soft(c,-60,14,80,14,shc(w,.4),.7),c.new_path(),E(c,0,-3,90,16),c.set_source_rgb(*shc(w,.18)),c.fill()))
    if st=="pile":
        m=hx("c88440");[batak(c,d*66,-20,.62,d*1.2) for d in(-1,1)];obj(c,lambda:(path(c,[(-84,-6),(-92,-66,-40,-100,6,-98),(60,-96,92,-60,84,-6),(40,6,-40,6,-84,-6)]),c.close_path()),m,hx("4a2614"),5,lambda:(soft(c,-60,-20,50,40,shc(m,.5),.85),soft(c,20,-76,34,16,lic(m,.7),.85),tap(c,[(-20,-94),(-10,-60),(-16,-20)],4,shc(m,.5),.6)))
        if liq:obj(c,lambda:(path(c,[(-70,-50),(-50,-106,50,-108,72,-52),(66,-20,56,-24,50,-46),(40,-12,28,-10,22,-50),(8,-16,-6,-20,-12,-50),(-28,-4,-42,-14,-44,-48),(-54,-22,-66,-26,-70,-50)]),c.close_path()),liq,GD,4.5,lambda:soft(c,10,-86,30,9,(1,1,1),.7))
    elif st=="supa":
        k=hx("b06a3a");obj(c,lambda:(path(c,[(-100,-52),(-92,0,-50,12,0,12),(50,12,92,0,100,-52),(60,-40,-60,-40,-100,-52)]),c.close_path()),k,LN,5,lambda:soft(c,-60,-10,50,30,shc(k,.5),.85));obj(c,lambda:E(c,0,-52,100,22),liq or hx("c88a3a"),LN,5,lambda:[(c.new_path(),E(c,a+6*sin(t*2+a),-52+b,9,5),c.set_source_rgb(*lic(liq or hx("c88a3a"),.5)),c.fill()) for a,b in((-50,-4),(-14,6),(30,-6),(58,4))])
    elif st=="kosti":
        for x0,y0,rt in((-34,-22,1.2),(30,-18,1.9),(0,-36,1.55)):
            c.save();c.translate(x0,y0);c.rotate(rt);b_=hx("f6ecd6");[obj(c,lambda:E(c,p*9,q*34,11,10),b_,LN,4) for p in(-1,1) for q in(-1,1)];obj(c,lambda:c.rectangle(-7,-32,14,64),b_,LN,4);c.rectangle(-5,-38,10,76);c.set_source_rgb(*b_);c.fill();c.restore()
    c.restore()
def sto(c,y=1190,col="7a2f4a"):
    """long table seen from the front: cloth down to the bottom of the picture"""
    k=hx(col);obj(c,lambda:c.rectangle(-140,y,1360,900),k,LN,6,lambda:([tap(c,[(x,y+30),(x+10*sin(x),y+300),(x+24*sin(x*3),y+860)],26,shc(k,.45),.6,1,1) for x in range(-90,1200,118)],c.rectangle(-140,y+112,1360,26),c.set_source_rgb(*TK),c.fill(),c.rectangle(-140,y+150,1360,8),c.fill()))
    w=hx("f0e2cc");obj(c,lambda:c.rectangle(-140,y-22,1360,66),w,LN,6,lambda:(soft(c,540,y+40,900,20,shc(w,.4),.6)))
def presto(c,x,y,s=1):
    """throne; seat top at y"""
    g=hx("c89a3c");r_=hx("8a2f3a");c.save();c.translate(x,y);c.scale(s,s)
    obj(c,lambda:(path(c,[(-190,240),(-190,-420),(-190,-560,-60,-600,0,-640),(60,-600,190,-560,190,-420),(190,240)]),c.close_path()),g,GOD,7,lambda:soft(c,-150,-200,60,400,hx("8a6420"),.8))
    obj(c,lambda:(path(c,[(-140,40),(-140,-400),(-140,-500,-50,-530,0,-560),(50,-530,140,-500,140,-400),(140,40)]),c.close_path()),r_,GOD,6,lambda:(soft(c,-110,-200,50,300,shc(r_,.5),.8),[(c.new_path(),E(c,a,b,9,9),c.set_source_rgb(*GOL),c.fill()) for a in(-70,0,70) for b in(-380,-250,-120)]))
    [obj(c,lambda:E(c,a,b,26,26),hx("d8483e"),GOD,6) for a,b in((0,-640),(-190,-440),(190,-440))]
    obj(c,lambda:c.rectangle(-220,30,440,70),g,GOD,7);obj(c,lambda:c.rectangle(-200,100,400,170),shc(g,.2),GOD,7);c.restore()
def koplje(c,x,y,h=900,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);tap(c,[(0,120),(0,-h*.4),(0,-h)],17,LN,1,1,1);tap(c,[(0,120),(0,-h*.4),(0,-h)],9,hx("a87a4a"),1,1,1);obj(c,lambda:(c.move_to(0,-h-104),c.line_to(30,-h-26),c.line_to(9,-h+8),c.line_to(-9,-h+8),c.line_to(-30,-h-26),c.close_path()),hx("d4dae6"),hx("2e2a34"),5,lambda:fillp(c,[(0,-h-104),(0,-h+8),(-9,-h+8),(-30,-h-26)],hx("9aa2b8"),.9));c.restore()
def stit(c,x,y,r=130,col="c8443c"):
    k=hx(col);obj(c,lambda:E(c,x,y,r,r),hx("d8a84a"),GOD,6);obj(c,lambda:E(c,x,y,r*.80,r*.80),k,GOD,5,lambda:(soft(c,x-r*.4,y+r*.3,r*.5,r*.6,shc(k,.5),.8),soft(c,x+r*.3,y-r*.4,r*.3,r*.2,lic(k,.6),.7)));fillp(c,[(x+r*.55*(1 if j%2==0 else .42)*cos(j*pi/8-pi/2),y+r*.55*(1 if j%2==0 else .42)*sin(j*pi/8-pi/2)) for j in range(16)],hx("e8bd52"))
def kamen(c,x,y,w,h,seed=1,col="8a8078"):
    k=hx(col);q=random.Random(seed);obj(c,lambda:(path(c,[(x-w/2,y),(x-w*.56,y-h*.5,x-w*.40,y-h*.86,x-w*.14,y-h*.96),(x+w*.10,y-h*1.06,x+w*.38,y-h*.86,x+w*.46,y-h*.5),(x+w*.54,y-h*.2,x+w*.52,y,x+w/2,y),(x+w*.2,y+16,x-w*.2,y+16,x-w/2,y)]),c.close_path()),k,LN,6,lambda:(soft(c,x-w*.36,y-h*.2,w*.3,h*.6,shc(k,.5),.9),soft(c,x+w*.14,y-h*.8,w*.24,h*.14,lic(k,.6),.8),[tap(c,[(x+w*a,y-h*b),(x+w*a+20,y-h*b+30),(x+w*a+10,y-h*b+70)],5,shc(k,.6),.6) for a,b in((-.1,.7),(.2,.5))]))
def znak(c,x,y,s,q):
    """little wooden sign DON'T TRY THIS"""
    if q<=0:return
    c.save();c.translate(x,y);c.scale(s*q,s*q);c.rotate(-.05);w=hx("f4e2b0");obj(c,lambda:c.rectangle(-190,-46,380,92),w,hx("4a2a14"),7);c.select_font_face("Lilita One");c.set_font_size(48);q_=c.text_extents("DON'T TRY THIS");c.move_to(-q_[4]/2,17);c.set_source_rgb(*hx("b02a22"));c.show_text("DON'T TRY THIS");c.restore()
def misao(c,x,y,q,w=1.,tail=1):
    """thought bubble; draw the content after it at x,y"""
    if q<=0:return
    c.save();c.translate(x,y);c.scale(q*w,q*w);WL=hx("2a1a22");obj(c,lambda:smooth(c,[(-300,-70),(-210,-210),(0,-226),(210,-212),(310,-70),(290,90),(180,190),(-10,204),(-200,190),(-300,80)]),hx("fffaf0"),WL,7);c.restore()
    if tail:[obj(c,lambda:E(c,x+tail*(120-m*46)*q,y+(232+m*52)*q,30-m*9,24-m*7),hx("fffaf0"),WL,6) for m in(0,1)]
# ---------------------------------------------------------------- places
def _dv(c,noc=0):
    sk=[(0,"62acdc"),(1,"f4e6c4")] if not noc else [(0,"10163a"),(1,"4a5aa0")]
    w=hx("ecd6b4") if not noc else hx("6a6490");grad(c,[(0,w),(1,shc(w,.25))],(-100,-100,1300,1340));q=random.Random(3);[soft(c,q.random()*1200-60,q.random()*1100,150,120,q.choice([lic(w,.5),shc(w,.2)]),.4) for _ in range(20)]
    for x in(90,770):
        c.new_path();c.rectangle(x,430,220,520);c.arc(x+110,430,110,pi,0);c.set_source_rgb(*shc(w,.35));c.fill();c.save();c.new_path();c.rectangle(x+22,430,176,500);c.arc(x+110,430,88,pi,0);c.clip();grad(c,sk,(x,300,220,460));grad(c,[(0,"3a8ab8" if not noc else "1c2c5c"),(1,"2a6a98" if not noc else "141c40")],(x,740,220,240));[tap(c,[(x+20+j*50,780+j*30),(x+50+j*50,774+j*30),(x+80+j*50,780+j*30)],5,(1,1,1),.6) for j in range(4)]
        if noc and x>500:mesec(c,x+120,470,34)
        c.restore()
    for x in(-60,400,560,1020):
        k=hx("f6ead2") if not noc else hx("8a84ac");c.rectangle(x,170,120,1030);c.set_source_rgb(*k);c.fill();[tap(c,[(x+a,190),(x+a,1180)],9,shc(k,.3),.6,1,1) for a in(16,42,68,94)];soft(c,x+100,700,34,520,shc(k,.5),.7);wood(c,x-24,130,168,46,lic(k,.3));wood(c,x-18,1150,156,50,lic(k,.2))
    r_=hx("8a2f4a") if not noc else hx("4a2448");fillp(c,[(-100,-100),(1180,-100),(1180,120),(-100,120)],shc(w,.3));[(c.new_path(),path(c,[(x,90),(x+80,280+30*(j%2),x+190,280+30*(j%2),x+270,90)]),c.close_path(),c.set_source_rgb(*r_),c.fill(),[tap(c,[(x+20+z*16,100),(x+135,170+z*30),(x+250-z*16,100)],6,shc(r_,.5),.6,1,1) for z in range(3)]) for j,x in enumerate(range(-140,1200,268))];c.rectangle(-100,66,1300,30);c.set_source_rgb(*(TK if not noc else hx("7a6448")));c.fill()
    f=hx("c89a78") if not noc else hx("4a4470");grad(c,[(0,lic(f,.2)),(1,shc(f,.5))],(-100,1200,1300,900));[tap(c,[(540+(j*150-540)*.9,1200),(540+(j*150-540)*2.3,2100)],6,shc(f,.5),.5,1,1) for j in range(-3,11)];[tap(c,[(-100,1200+j*j*20),(540,1202+j*j*20),(1200,1200+j*j*20)],6,shc(f,.5),.5,1,1) for j in range(1,7)]
def dvor_(c):_dv(c)
def dvorn(c):_dv(c,1)
def _pl(c,st,m1,m2,g1,g2,noc=0):
    grad(c,st,(-100,-100,1300,1400));zvezde(c,130,6,800) if noc else [cloud(c,x,y,s) for x,y,s in((200,260,260),(850,180,320))]
    for y,h,k,sd in((1080,560,m1,4),(1160,380,m2,9)):
        q=random.Random(sd);P=[(-120,y)]
        for j in range(7):P+=[(-120+j*220+60*q.random(),y-h*(.45+.55*q.random())),(-20+j*220+40*q.random(),y-h*(.15+.25*q.random()))]
        fillp(c,P+[(1300,y),(1300,y+200),(-120,y+200)],hx(k))
        for a,b in P[1::2]:
            if y-b>h*.6:fillp(c,[(a,b),(a+46,b+80),(a+16,b+66),(a-8,b+96),(a-34,b+70),(a-52,b+84)],(1,1,1) if not noc else hx("a8b4e0"),.9)
    grad(c,[(0,g1),(1,g2)],(-100,1150,1300,1000));q=random.Random(6);[tap(c,[(x:=q.random()*1200-50,y:=1160+q.random()*800),(x+4,y-18),(x+14,y-32)],7,lic(hx(g1),.3),.7) for _ in range(150)]
def plan_(c):_pl(c,[(0,"62acdc"),(1,"f6e8c8")],"8a9ac0","7a86a0","8aa860","4a6038")
def plann(c):_pl(c,[(0,"0e1434"),(1,"4a5a98")],"2c3868","222c54","2e4058","141e30",1)
def planz(c):_pl(c,[(0,"5a6ab0"),(.6,"f09a6a"),(1,"ffe0a0")],"a87a9a","8a6a80","8a8a58","4a4a34")
tamnica_=_m.tamnica
def pecina(c):
    """mouth of a cave: dark frame around the night"""
    plann(c);k=hx("3a3444");c.new_path();c.rectangle(-200,-200,1500,2400);path(c,[(120,1300),(60,900,130,420,380,300),(620,210,930,380,980,760),(1010,980,990,1160,960,1300)]);c.close_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(*k);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);q=random.Random(4);[soft(c,q.random()*1200-60,q.random()*300,110,80,q.choice([lic(k,.3),shc(k,.4)]),.6) for _ in range(20)];grad(c,[(0,"5a5060"),(1,"2a2430")],(-100,1250,1300,900));[soft(c,q.random()*1200-60,1290+q.random()*600,90,30,q.choice([lic(k,.4),shc(k,.4)]),.6) for _ in range(30)]
_K2={}
def B(c,k):
    if k not in _K2:_K2[k]=bg(paint(globals()[k],"ot_"+k),"ot_"+k,5)[0]
    c.set_source_surface(_K2[k],-lik.M_,-lik.M_);c.paint()
if __name__=="__main__":
    F=[]
    def sl(fn):
        c=cx;c.identity_matrix();lik.TX.clear();fn(c);sf.flush();F.append(cv2.resize(arr(sf)[:,:,:3].copy(),(432,768),interpolation=3))
    P=lambda c,x,who,F_,s=.92,y=GY,**k:person(c,(x,y),s,who,1.0,F_,**k)
    sl(lambda c:(B(c,"dvor_"),P(c,540,OTAC,ex("grin"),ra=(200,150),rh="drz",held=drp(1.25)),P(c,180,GO[0],ex("smile")),P(c,900,MAMA,ex("smug"),fl=-1,ra=(190,250),rh="drz",held=drb(1.1)),sto(c),tanjir(c,540,1190,1.1),pehar(c,250,1120,1)))
    sl(lambda c:(B(c,"dvorn"),P(c,300,DEC,ex("worry"),s=.66),P(c,760,dict(MAMA,krn=1),ex("smug"),ra=(120,400),held=lik3.iza(lambda c,x,y,a,b:tanjir(c,x-20,y-20,.9,"supa",GN,1)),la=(-20,400))))
    sl(lambda c:(B(c,"plan_"),P(c,300,MLAD,ex("worry"),ra=(180,300),held=drb()),P(c,760,BRAD,ex("grin"),ra=(200,160),held=drp(1.3,0,GN,1)),kamen(c,560,1500,420,190)))
    sl(lambda c:(B(c,"pecina"),P(c,320,KRALJ1,ex("smile")),P(c,780,KRALJ2,ex("flat"),ra=(200,190),held=drk_(1,.2))))
    sl(lambda c:(B(c,"planz"),[P(c,130+j*270,GO[j],ex("wow"),s=.8) for j in range(4)],znak(c,540,500,1,1)))
    sl(lambda c:(B(c,"dvor_"),presto(c,540,1150),P(c,220,SIN,ex("smug")),P(c,860,UB,ex("angry"),ra=(180,300),held=drb(1,.2))))
    sl(lambda c:(B(c,"dvor_"),[P(c,150+j*260,VOJ[j],ex("angry"),ra=(200,300),held=lambda c,x,y,a,b:koplje(c,x,y,620)) for j in range(4)],stit(c,540,1200)))
    sl(lambda c:(B(c,"dvor_"),misao(c,540,600,1),tanjir(c,540,640,1.4,"pile",GN),kruna(c,540,1000,2),lob(c,200,1300,4,1),tanjir(c,800,1400,1.3,"supa",GN,1)))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]),[1,88])
