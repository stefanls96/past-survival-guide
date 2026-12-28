"""people, things and places of the potato story"""
import os,sys;os.environ["USPRAVNO"]="1";sys.path[:0]=["../lik"]
from siroko import *
import lik,lik3
LN=hx("3a2618");GY=1452
# ---------------------------------------------------------------- hats: powdered wig, three-cornered hat, tall Prussian hat
_h0=lik3.hat
def _perika(c,P,layer):
    hc=P["hair"];ln=dkn(hc,.42);L=mx.LW;w=P.get("w",1)
    if layer==0:
        obj(c,lambda:(path(c,[(-60,40),(-104,70,-112,150,-92,206),(-78,214,-60,190,-52,150),(-44,110,-40,70,-60,40)]),c.close_path()),hc,ln,L,lambda:soft(c,-90,140,30,60,shc(hc,.4),.7))
        obj(c,lambda:(path(c,[(-104,92),(-134,76),(-136,120),(-100,106),(-64,122),(-62,82)]),c.close_path()),hx("2c2632"),hx("120e18"),L*.8)
    else:
        obj(c,lambda:(path(c,[(-94*w,-4),(-120*w,-86,-86,-172,4,-172),(88,-172,122*w,-100,96*w,-26),(86,-66),(44,-98,-30,-102,-66,-76),(-82,-56,-82,-30,-80,-2)]),c.close_path()),hc,ln,L,lambda:(soft(c,-90,-80,50,80,shc(hc,.4),.8),soft(c,40,-140,50,22,(1,1,1),.8),[tap(c,q,5,shc(hc,.45),.55) for q in([(-70,-90),(-20,-138),(40,-150)],[(-40,-96),(10,-124),(66,-122)],[(-90,-40),(-84,-90),(-50,-132)])]))
        for y in(4,32):obj(c,lambda:E(c,-90*w,y,27,15),hc,ln,L*.9,lambda:(soft(c,-100,y+6,20,10,shc(hc,.45),.7),soft(c,-84,y-6,10,5,(1,1,1),.9)));c.new_path();c.arc(-90*w,y,6,0,2*pi);c.set_source_rgb(*shc(hc,.35));c.set_line_width(3);c.stroke()
def hat(c,P,a,b,layer):
    k=P.get("hat");L=mx.LW
    if P.get("perika") and layer<2:_perika(c,P,layer)
    if k=="tricorn":
        if layer==1:
            col=P["hcol"];ln=lin(col);tr=P.get("trim",hx("f2ead8"))
            obj(c,lambda:(path(c,[(-70,-90),(-76,-170,-30,-196,4,-196),(44,-196,82,-168,78,-90)]),c.close_path()),shc(col,.2),ln,L)
            R=[(-158,-70),(-128,-108,-84,-166,-60,-172),(-20,-150,30,-150,66,-172),(94,-164,136,-108,164,-74),(120,-64,60,-72,8,-34),(-44,-72,-112,-62,-158,-70)]
            obj(c,lambda:(path(c,R),c.close_path()),col,ln,L,lambda:(soft(c,-110,-80,60,40,shc(col,.6),.8),soft(c,60,-130,60,20,lic(col,.5),.6),c.new_path(),path(c,R[:4]),c.set_source_rgb(*tr),c.set_line_width(17),c.stroke()))
            obj(c,lambda:E(c,-58,-128,17,17),hx("fbf8f0"),ln,L*.8,lambda:(c.new_path(),E(c,-58,-128,7,7),c.set_source_rgb(*P.get("kok",hx("d8b050"))),c.fill()))
        return
    if k=="mitra":
        if layer==1:
            col=P["hcol"];g=hx("e0b048");ln=hx("4a3010")
            obj(c,lambda:(path(c,[(-92,-50),(-90,-150,-40,-250,4,-306),(50,-250,98,-150,96,-52),(50,-74,-46,-74,-92,-50)]),c.close_path()),col,lin(col),L,lambda:(soft(c,-80,-130,40,90,shc(col,.6),.9),tap(c,[(-50,-80),(-34,-190),(4,-296)],7,(1,1,1),1,1,1),tap(c,[(56,-80),(42,-190),(4,-296)],7,(1,1,1),1,1,1)))
            obj(c,lambda:(path(c,[(-94,-46),(-88,-110,-30,-176,2,-196),(38,-176,96,-110,98,-48),(50,-72,-46,-72,-94,-46)]),c.close_path()),g,ln,L,lambda:(soft(c,-66,-80,40,50,hx("a87420"),.8),soft(c,30,-130,20,30,(1,1,.85),.8),E(c,2,-112,22,22),c.set_source_rgb(*hx("a87420")),c.set_line_width(5),c.stroke()));obj(c,lambda:E(c,4,-312,17,17),(1,1,1),lin(col),L)
        return
    _h0(c,P,a,b,layer)
lik3.hat=hat
_s0=lik3.sako
def sako(c,P,a=0):
    """uniform of 1750-1790: coloured lapels and white crossed belts instead of pockets and medals"""
    _s0(c,P,a)
    if P.get("rever"):_rever(c,P)
def _rever(c,P):
    col=P["rever"];L=mx.LW;W_=P.get("fat",1)
    for d in(-1,1):
        obj(c,lambda:(path(c,[(14+d*3,186),(14+d*30,172),(14+d*62,176),(14+d*74,196),(14+d*72,260,14+d*56,330,14+d*34,378),(14+d*4,384)]),c.close_path()),col,lin(col),L*.85,lambda:soft(c,14+d*60,300,24,90,shc(col,.5),.6));[(obj(c,lambda:E(c,14+d*(54-q*7),206+q*42,6,6),hx("f0cc60"),hx("4a3010"),L*.5)) for q in range(4)]
    w_=hx("f6f1e4")
    for d in(1,-1):obj(c,lambda:(path(c,[(14-d*72,162),(14-d*48,154),(14+d*98,372),(14+d*92,398)]),c.close_path()),w_,hx("5a5048"),L*.7)
    obj(c,lambda:c.rectangle(-4,254,36,32),hx("e0b254"),hx("4a3010"),L*.7)
lik3.sako=sako
_o0=lik3.okovr
def okovr(c,P,y0=120):
    """a vest goes OVER the root of the sleeve, so a raised arm grows out of the armhole"""
    if y0==120:_o0(c,P)
    L=mx.LW;W_=P.get("fat",1)
    if P["top"]=="shirt" and P.get("trous"):                              # braces lie over the sleeve too
        br=P.get("treg",hx("6a4430"));c.save();c.rectangle(-200,150,430,170);c.clip();[obj(c,lambda:(path(c,[(14+d*36,166),(14+d*50,164),(14+d*56,300,14+d*62,400,14+d*68,500),(14+d*53,504),(14+d*47,400,14+d*41,300,14+d*36,166)]),c.close_path()),br,lin(br),L*.75) for d in(-1,1)];c.restore()
    if P.get("rever"):c.save();c.rectangle(-52,y0+30,132,282-y0);c.clip();_rever(c,P);c.restore()
    if P["top"]!="vest":return
    vc=P["col"];vl=lin(vc)
    for d in(-1,1):
        c.save();c.rectangle(-200,y0,430,312-y0);c.clip()
        obj(c,lambda:(path(c,[(12+d*30,146),(12+d*52,154,12+d*66,160,12+d*70,170),(12+d*64*W_,214,12+d*70*W_,250,12+d*92*W_,276),(12+d*94*W_,420),(12+d*2,420),(12+d*2,300),(12+d*8,240,12+d*22,190,12+d*30,146)]),c.close_path()),vc,vl,L,lambda:senka(c,[(-120,140),(-60,140),(-60,500),(-120,520)],vc,.5) if d<0 else soft(c,80,330,26,110,lic(vc,.5),.4));c.restore()
lik3.okovr=okovr;lik3.POSLE[0]=lambda c,P:okovr(c,P,178)
# ---------------------------------------------------------------- people
PAR=folk(S1,hx("efe9df"),hx("8a5a3c"),top="suit",perika=1,tie=hx("fbf6ea"),trous=1,leg=hx("6a5040"),boot=hx("2e2630"),iris=hx("5a7a9a"))
PARZ=dict(PAR,col=hx("d8ccb0"),top="shirt",perika=0,hair=hx("8a6a4a"),hat="short",leg=hx("8a7a64"),boot=hx("6a5040"))   # in prison
PARB=dict(PARZ,beard=hx("8a6a4a"))
FR=[folk((S1,S3,S2)[j],hx("ece6dc"),hx("3f62a8"),top="uniform",perika=1,hat="tricorn",hcol=hx("2e2a38"),must=hx(("4a3226","a8602a","2a2024")[j]),mw=1.4,trous=1,leg=hx("f0ebe0"),boot=hx("2a2630"),rever=hx("c8443c"),cuff=hx("c8443c"),collar=hx("c8443c"),ep=hx("e8c25a"),belt=hx("f4efe4"),iris=hx(("5a88b0","6a8a5a","5a3a22")[j])) for j in range(3)]
PRU=[folk((S3,S1)[j],hx(("d8b070","6a4a2f")[j]),hx("34406e"),top="uniform",hat="mitra",hcol=hx("b83a3a"),must=hx(("d8b070","6a4a2f")[j]),mw=1.6,trous=1,leg=hx("e8dcc0"),boot=hx("2a2630"),rever=hx("c8443c"),cuff=hx("c8443c"),collar=hx("c8443c"),iris=hx("5a88b0")) for j in range(2)]
SEL=[folk(S1,hx("6a4a2f"),hx("7a8a5a"),top="vest",shirt=hx("efe4cc"),hat="cap",hcol=hx("c04a3e"),beard=hx("7a5236"),trous=1,leg=hx("7a6a5a"),boot=hx("5a4030"),iris=hx("5a7a4a")),
folk(S3,hx("c07a34"),hx("5a86a0"),top="dress",fem=1,hat="coif",hcol=hx("f3ead6"),w=.93,fr=FR2,iris=hx("5f8a46")),
folk(S2,hx("b8b2aa"),hx("a8784a"),top="vest",shirt=hx("e4d8c0"),hat="short",must=hx("c4beb6"),mw=1.7,trous=1,leg=hx("6a5a50"),boot=hx("4a382c"),iris=hx("6a8a9a")),
folk(S4,hx("2a2020"),hx("c0703e"),top="dress",fem=1,hat="coif",hcol=hx("dfe6f0"),w=.93,fr=FR2,iris=hx("5a3a22")),
folk(S3,hx("d8a850"),hx("8a6298"),top="vest",shirt=hx("f3ead8"),hat="cap",hcol=hx("5a7a9a"),freck=1,trous=1,leg=hx("5a5a6a"),boot=hx("4a382c"),iris=hx("5a88b0"))]
KRALJ=folk(S3,hx("f4f0e8"),hx("8a3a6a"),top="suit",perika=1,hat="krzno",kruna=1,hcol=hx("c04a5a"),krzcol=hx("f0e8dc"),tie=hx("fbf6ea"),trous=1,leg=hx("f0ebe0"),boot=hx("2e2630"),fat=1.15,iris=hx("5a88b0"))
# ---------------------------------------------------------------- things
KC,KL=hx("c99a5a"),hx("4a2e18")
def krompir(c,x,y,s=1,rot=0,j=0,col=None):
    """a potato, about 90 wide"""
    q=random.Random(j+11);k=col or mix(KC,hx("b8804a"),q.random()*.5);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);L=4/max(.5,s**.5)
    obj(c,lambda:(path(c,[(-46,4),(-48,-22,-24,-36,2,-33),(26,-36,48,-20,47,4),(48,26,24,35,0,32),(-24,36,-46,26,-46,4)]),c.close_path()),k,KL,L,lambda:(soft(c,-14,30,46,22,shc(k,.5),.85),soft(c,14,-20,22,9,lic(k,.7),.9),[(tap(c,[(a-7,b),(a,b+4),(a+7,b)],4,shc(k,.75),.8)) for a,b in((-24,-8),(8,6),(28,-6),(-8,20),(-2,-22))]));c.restore()
def drk(s=1,rot=.3,j=0,griz=None):
    """potato held up in the hand: it sits ON the palm, behind it only the fingers, in front only the thumb over its lower edge. griz(c): bites"""
    def f(c,x,y,a,b):
        hx_,hy,r=T2.GDE[0][:3];d=20+33*s;px,py=hx_-sin(r)*d,hy+cos(r)*d;krompir(c,px,py,s,r+.10,j)
        if griz:griz(c,px,py)
    f.ravno=1;return f
def gomilak(c,x,y,n,s=1,seed=1,w=46):
    """pile of potatoes, its bottom at y"""
    r_=0;k=0;m=max(1,math.ceil((math.sqrt(8*n+1)-1)/2-1e-6))
    while k<n:
        for q in range(max(1,m-r_)):
            if k>=n:break
            krompir(c,x+(q-(max(1,m-r_)-1)/2)*w*1.75*s+6*sin(k*3),y-26*s-r_*44*s,s,sin(k*5+seed)*.6,k+seed);k+=1
        r_+=1
def cinija(c,x,y,s,n=3,w="a8703c"):
    c.save();c.translate(x,y);c.scale(s,s);k=hx(w);gomilak(c,0,20,n,.95,3) if n else 0
    obj(c,lambda:(path(c,[(-130,-4),(-120,60,-70,92,0,92),(70,92,120,60,130,-4),(80,14,-80,14,-130,-4)]),c.close_path()),k,LN,6,lambda:(soft(c,-80,60,80,40,shc(k,.6),.9),soft(c,60,30,50,16,lic(k,.6),.7),tap(c,[(-118,28),(0,50),(118,28)],6,shc(k,.6),.7,1,1)))
    if not n:obj(c,lambda:E(c,0,-4,130,30),shc(k,.35),LN,6,lambda:soft(c,0,8,90,14,shc(k,.7),.8))
    c.restore()
def zdr(n=0,s=.62):
    return lik3.iza(lambda c,x,y,a,b:cinija(c,x-6,y-78*s,s,n))          # it stands on the palm
def zdr2(n=0,s=.62):
    """bowl held with both hands, hands behind its sides"""
    return lik3.iza(lambda c,x,y,a,b:cinija(c,x-62,y-22*s,s,n))
def biljka(c,x,y,s,t,j=0,cv=1):
    if s<=.02:return
    c.save();c.translate(x,y);c.rotate(.05*sin(t*1.7+j*1.3));c.scale(s,s);g=hx(("5f9a48","6ba852","558c44")[j%3]);d=hx("2a4a22")
    tap(c,[(0,4),(2,-40),(0,-78)],12,d,1,.6,.6)
    for a,l,y_ in((-1.15,64,-14),(1.15,64,-14),(-.75,70,-38),(.8,70,-38),(-.25,62,-58),(.3,60,-60)):
        c.save();c.translate(0,y_);c.rotate(a);obj(c,lambda:(path(c,[(0,0),(-22,-14,-24,-46,0,-l),(24,-46,22,-14,0,0)]),c.close_path()),mix(g,(1,1,.6),.12*(abs(a)<.6)),d,4.5,lambda:(soft(c,-12,-18,14,30,shc(g,.45),.7),tap(c,[(0,-4),(0,-l*.5),(0,-l*.9)],3,d,.6)));c.restore()
    if cv:[(obj(c,lambda:E(c,a,b,11,11),(1,.98,1),hx("6a4a7a"),3.4),c.new_path(),E(c,a,b,4,4),c.set_source_rgb(*hx("f0c040")),c.fill()) for a,b in((-14,-110),(12,-118),(2,-96))]
    c.restore()
def puska(c,x,y,a=0,b=0,rot=0,s=1):
    """musket held upright; x,y = the hand on its neck"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=hx("8a5430");st=hx("aeb4c4");k=hx("2a2028")
    tap(c,[(0,60),(0,-200),(0,-452)],17,k,1,1,1);tap(c,[(0,60),(0,-200),(0,-450)],9,st,1,1,1)
    obj(c,lambda:(path(c,[(-6,-452),(6,-452),(4,-560),(0,-590),(-4,-560)]),c.close_path()),hx("d8dce8"),k,3.4)
    obj(c,lambda:(path(c,[(-12,-300),(8,-300),(12,20),(26,70),(40,176),(-18,190),(-18,80),(-14,20)]),c.close_path()),w,hx("3a2014"),4.4,lambda:(soft(c,-14,60,14,130,shc(w,.6),.8),tap(c,[(-2,-290),(0,-100),(4,30)],3,lic(w,.6),.6)))
    [obj(c,lambda:c.rectangle(-13,z,24,14),hx("e0b254"),hx("4a3010"),3) for z in(-290,-170)];obj(c,lambda:(path(c,[(8,0),(30,-8),(34,-34),(18,-30),(8,-16)]),c.close_path()),st,k,3.4);c.restore()
def dzak(c,x,y,s=1,rot=0,n=5):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);k=hx("d0ac78");ln=hx("5a3e26")
    [krompir(c,-44+q*24,-86-10*(q%2),.72,q,q) for q in range(n)]
    obj(c,lambda:(path(c,[(-66,-80),(-90,-30,-110,40,-84,86),(-40,104,50,104,88,84),(112,30,86,-30,66,-80),(30,-66,-30,-66,-66,-80)]),c.close_path()),k,ln,5.5,lambda:(soft(c,-70,50,60,70,shc(k,.55),.85),soft(c,40,-10,30,40,lic(k,.5),.6),[tap(c,q,7,shc(k,.5),.6) for q in([(-30,-66),(-36,0),(-50,80)],[(34,-66),(44,10),(40,84)])]));c.restore()
def svinja(c,x,y,s,t,jede=1,fl=1,F=0):
    """pig from the side, feet at y; it chews"""
    c.save();c.translate(x,y);c.scale(fl*s,s);p=hx("f0a8a0");ln=hx("6a2f38");L=5.5;q=6*sin(t*9)*jede
    for a in(-120,70):obj(c,lambda:c.rectangle(a,-90,42,84),shc(p,.28),ln,L)
    obj(c,lambda:(path(c,[(-190,-190),(-236,-196,-240,-236,-214,-240),(-196,-240,-200,-216,-214,-214)]),),p,ln,1) if 0 else tap(c,[(-184,-200),(-226,-226+4*sin(t*7)),(-214,-256),(-196,-236),(-222,-214)],13,ln,1,.6,.4);tap(c,[(-184,-200),(-226,-226+4*sin(t*7)),(-214,-256),(-196,-236),(-222,-214)],6,p,1,.6,.4)
    obj(c,lambda:(path(c,[(-190,-170),(-196,-270,-80,-300,10,-296),(120,-292,180,-240,180,-170),(180,-90,110,-56,0,-56),(-110,-56,-186,-90,-190,-170)]),c.close_path()),p,ln,L,lambda:(soft(c,-60,-70,180,46,shc(p,.42),.85),soft(c,-30,-262,110,24,lic(p,.7),.8),soft(c,-130,-130,30,22,hx("8a5a4a"),.35)))
    for a in(-86,106):
        obj(c,lambda:c.rectangle(a,-94,46,94),p,ln,L,lambda:soft(c,a,-40,16,60,shc(p,.4),.7));obj(c,lambda:c.rectangle(a-2,-18,50,20),hx("6a3a3e"),ln,L)
    c.save();c.translate(170,-196+q);c.rotate(.10*sin(t*9)*jede+F)
    for a,r_ in((-46,-.5),(26,.25)):c.save();c.translate(a,-76);c.rotate(r_+.06*sin(t*5));obj(c,lambda:(path(c,[(-24,14),(-30,-40,-6,-58,4,-60),(26,-40,30,-8,24,14)]),c.close_path()),shc(p,.15),ln,L);c.restore()
    obj(c,lambda:E(c,0,0,96,88),p,ln,L,lambda:(soft(c,-50,50,60,40,shc(p,.4),.7),soft(c,20,-50,40,20,lic(p,.7),.7),soft(c,-6,34,24,16,hx("e86a70"),.6)))
    m=(.5+.5*sin(t*9))*jede;obj(c,lambda:E(c,46,56,30,8+15*m),hx("7a2a38"),ln,L*.8)
    obj(c,lambda:E(c,68,16,40,31),lic(p,.15),ln,L,lambda:soft(c,60,34,30,12,shc(p,.4),.6));[(c.new_path(),E(c,a,14,6,9),c.set_source_rgb(*hx("7a2a38")),c.fill()) for a in(56,82)]
    bl=1 if (t%2.7)>.14 else .1
    for a in(-14,40):c.new_path();E(c,a,-28,13,16*bl);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ln);c.set_line_width(4);c.stroke();c.new_path();E(c,a+4,-26,6.5,8.5*bl);c.set_source_rgb(*hx("2a1a20"));c.fill()
    c.restore();c.restore()
def korito(c,x,y,n=9):
    w=hx("a06c42");[krompir(c,x-180+q*46,y-96-14*(q%2),.95,q*1.3,q) for q in range(n)];obj(c,lambda:(path(c,[(x-250,y-86),(x+250,y-86),(x+214,y),(x-214,y)]),c.close_path()),w,LN,6,lambda:wood(c,x-250,y-86,500,90,w,0,4))
def ograda(c,y,x0=-60,x1=1140,rupa=None,h=230,col="a8764a"):
    w=hx(col)
    for z in(.30,.70):
        for a,b in(((x0,rupa[0]),(rupa[1],x1)) if rupa else ((x0,x1),)):obj(c,lambda:c.rectangle(a,y-h*z-16,b-a,30),shc(w,.15),LN,5,lambda:tap(c,[(a,y-h*z+4),((a+b)/2,y-h*z+7),(b,y-h*z+3)],4,shc(w,.6),.6,1,1))
    x=x0
    while x<x1:
        if not rupa or not(rupa[0]-20<x+27<rupa[1]+20):obj(c,lambda:(path(c,[(x,y),(x,y-h+18),(x+27,y-h-14),(x+54,y-h+18),(x+54,y)]),c.close_path()),mix(w,hx("c08c5a"),(x*.37)%1*.5),LN,5,lambda:(soft(c,x+6,y-h/2,14,h*.5,shc(w,.5),.7),tap(c,[(x+34,y-h+30),(x+31,y-h*.5),(x+35,y-8)],3,shc(w,.6),.6)))
        x+=84
def kapija(c,x,y,otv,w_=330,h=250):
    """gate, hinge at x; otv 0 closed, 1 open (turned towards us)"""
    k=max(.16,cos(otv*1.35));w=hx("8a5a36");c.save();c.translate(x,y);c.scale(k,1)
    for z in(.22,.74):obj(c,lambda:c.rectangle(0,-h*z-16,w_,34),w,LN,5)
    for q in range(4):a=8+q*(w_-66)/3;obj(c,lambda:(path(c,[(a,8),(a,-h+14),(a+25,-h-16),(a+50,-h+14),(a+50,8)]),c.close_path()),w,LN,5,lambda:soft(c,a+6,-h/2,14,h*.5,shc(w,.5),.7))
    c.restore();obj(c,lambda:c.rectangle(x-30,y-h-50,46,h+62),shc(w,.2),LN,6,lambda:soft(c,x-24,y-h/2,16,h*.6,shc(w,.6),.7))
def resetke(c,x0,x1,y0,y1,n=7):
    for q in range(n):a=x0+(x1-x0)*q/(n-1);obj(c,lambda:c.rectangle(a-14,y0,28,y1-y0),hx("5a5a6a"),hx("17141e"),5,lambda:(c.rectangle(a-8,y0,6,y1-y0),c.set_source_rgba(1,1,1,.28),c.fill()))
    for y in(y0+60,y1-90):obj(c,lambda:c.rectangle(x0-30,y,x1-x0+60,34),hx("4a4a58"),hx("17141e"),5)
def pecat(c,x,y,u,s="ILLEGAL",z=150,rot=-.14):
    """red stamp that lands at u=0"""
    if u<-.12:return
    k=cl((u+.12)/.12)**2;q=2.2-1.2*k;c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q);c.select_font_face("Lilita One");c.set_font_size(z);w=c.text_extents(s)[4]
    c.new_path();c.rectangle(-w/2-40,-z*.62,w+80,z*1.24);c.set_source_rgba(1,.97,.90,.94*k);c.fill_preserve();c.set_source_rgba(*hx("c8322a"),k);c.set_line_width(15);c.stroke();c.rectangle(-w/2-24,-z*.62+16,w+48,z*1.24-32);c.set_line_width(5);c.stroke();c.move_to(-w/2,z*.36);c.set_source_rgba(*hx("c8322a"),k);c.show_text(s);c.restore()
def sjaj(c,x,y,t,q,r=900,n=14,col=(1,.95,.62),al=.26):
    if q>0:c.save();c.translate(x,y);c.rotate(t*.25);[(c.rotate(2*pi/n),fillp(c,[(0,0),(-r*.085,-r),(r*.085,-r)],col,al*q)) for _ in range(n)];c.restore();soft(c,x,y,r*.34,r*.34,(1,.95,.7),.55*q)
def lonac(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);k=hx("4a4656")
    for j in range(5):h=70+22*sin(t*9+j*2);X=-110+j*55;fillp(c,[(X-34,130),(X-30,80,X-14,70,X,130-h*1.5),(X+16,70,X+32,84,X+34,130)],hx(("f08030","f8b040")[j%2]),.95)
    [tap(c,[(-140+j*30,140),(-20+j*10,128),(110+j*12,142)],26,hx("6a4028"),1,1,1) for j in range(3)]
    [krompir(c,-80+q*42,-66-8*(q%2)+5*sin(t*6+q),.85,q+.2*sin(t*5+q),q) for q in range(5)]
    obj(c,lambda:(path(c,[(-150,-60),(-180,40,-120,96,0,96),(120,96,180,40,150,-60),(90,-36,-90,-36,-150,-60)]),c.close_path()),k,hx("17141e"),6,lambda:(soft(c,-110,40,70,70,shc(k,.6),.9),soft(c,80,0,24,50,(1,.8,.5),.5)))
    for j in range(4):z=(t*.55+j/4)%1;c.new_path();E(c,-60+j*40+24*sin(z*6+j),-110-230*z,30+34*z,24+30*z);c.set_source_rgba(1,1,1,.42*(1-z)*min(1,z*5));c.fill()
    c.restore()
# ---------------------------------------------------------------- places
def kuca(c,x,w,top,fl,wall,seed,krov="5a6480",noc=0):
    """tall French house with shutters and a grey roof"""
    q=random.Random(seed);wl=hx(wall);r_=hx(krov);c.rectangle(x,top,w,fl-top);c.set_source_rgb(*wl);c.fill();soft(c,x+w*.08,(top+fl)/2,w*.35,(fl-top)*.7,shc(wl,.45),.55);[soft(c,x+q.random()*w,top+q.random()*(fl-top),80,90,q.choice([lic(wl,.5),shc(wl,.25)]),.4) for _ in range(6)]
    fillp(c,[(x-24,top+10),(x+34,top-190),(x+w-34,top-190),(x+w+24,top+10)],r_);[tap(c,[(x+10+34*k,top-40*k),(x+w/2,top-40*k+3),(x+w-10-34*k,top-40*k)],5,shc(r_,.5),.6,1,1) for k in(1,2,3,4)]
    n=max(2,int(w/170))
    for k in range(n):
        a=x+w*(k+.5)/n;fillp(c,[(a-40,top-30),(a-40,top-120),(a,top-160),(a+40,top-120),(a+40,top-30)],lic(wl,.3));c.rectangle(a-24,top-112,48,76);c.set_source_rgb(*hx("ffd27a" if noc else "7a94b8"));c.fill()
        for m in range(int((fl-top-190)/230)+0):
            y=top+50+m*225;c.rectangle(a-38,y,76,130);c.set_source_rgb(*hx("ffd27a" if noc and q.random()<.5 else "7a94b8" if not noc else "3a4468"));c.fill();tap(c,[(a,y),(a,y+130)],6,lic(wl,.7),1,1,1);tap(c,[(a-38,y+62),(a+38,y+62)],6,lic(wl,.7),1,1,1);sc=hx(("5a8a7a","8a5a5a","5a6a9a")[seed%3])
            for d in(-1,1):c.rectangle(a+d*58-19,y-4,38,138);c.set_source_rgb(*sc);c.fill();[tap(c,[(a+d*58-15,y+14+z*22),(a+d*58+15,y+14+z*22)],4,shc(sc,.5),.6,1,1) for z in range(6)]
            wood(c,a-86,y+134,172,14,lic(wl,.5))
    a=x+w*.5;c.rectangle(a-60,fl-220,120,222);c.set_source_rgb(*hx("7a4a30"));c.fill();c.set_source_rgb(*shc(wl,.6));c.rectangle(a-60,fl-220,120,222);c.set_line_width(14);c.stroke()
def kaldrma(c,y,a="c0ac94",b="84705e"):
    grad(c,[(0,a),(1,b)],(-100,y,1300,2100-y));q=random.Random(4);j=0;yy_=y+16
    while yy_<2000:
        h=22+(yy_-y)*.075;x=-110-(j%2)*h
        while x<1200:c.new_path();E(c,x+h*1.3,yy_+h*.5,h*1.22,h*.46);c.set_source_rgba(*q.choice([lic(hx(a),.35),shc(hx(b),.15),hx("a8927a")]),.55);c.fill();x+=h*2.7
        yy_+=h*1.02;j+=1
def ulica(c):
    grad(c,[(0,"74b0dc"),(1,"f6e6c4")],(-100,-100,1300,1300));[cloud(c,x,y,s) for x,y,s in((220,240,260),(840,150,320),(560,400,200))]
    kuca(c,-150,410,560,1150,"e6cfa4",0);kuca(c,820,420,520,1150,"d8b8a0",1);kuca(c,300,250,700,1150,"c8d0c0",2,"6a5a6a");kuca(c,560,250,650,1150,"ecdcc0",3);kaldrma(c,1140)
def tamnica(c):
    grad(c,[(0,"4a4a60"),(1,"6a6474")],(-100,-100,1300,1260));q=random.Random(2)
    for j in range(13):
        y=-90+j*96;x=-120-(j%2)*70
        while x<1200:w=130+q.random()*50;c.new_path();c.rectangle(x+4,y+4,w-8,88);c.set_source_rgb(*mix(hx("6e6a80"),hx("88829a"),q.random()));c.fill();soft(c,x+w*.5,y+84,w*.5,14,(.12,.1,.2),.4);x+=w
    c.rectangle(660,330,240,260);c.set_source_rgb(*hx("26283c"));c.fill();grad(c,[(0,"8ab8e0"),(1,"dcecf4")],(680,350,200,220));[tap(c,[(a,340),(a,460),(a,580)],15,hx("2a2a38"),1,1,1) for a in(720,780,840)]
    grad(c,[(0,"6a5e58"),(1,"3a3238")],(-100,1150,1300,1000));[tap(c,[(x:=q.random()*1200-60,y:=1180+q.random()*760),(x+40,y+q.uniform(-14,14)),(x+90,y+q.uniform(-20,20))],6,hx(q.choice(["d8b860","b89440","e8cc80"])),.8) for _ in range(170)]
def bojiste(c):
    grad(c,[(0,"8a7a98"),(.5,"e8a070"),(1,"f8d8a0")],(-100,-100,1300,1300));[cloud(c,x,y,s,hx("e0c8c0"),hx("9a8494")) for x,y,s in((160,330,360),(800,200,420),(560,560,300))];brda(c,1070,170,hx("a88a7a"),3,6);brda(c,1140,120,hx("8a7a5a"),8,5)
    for x,y,s in((150,1010,1.),(930,1000,1.1)):[soft(c,x+q*46*s,y-q*52*s,90*s,70*s,(.86,.82,.80),.55) for q in range(5)]
    grad(c,[(0,"9a9458"),(1,"5a5030")],(-100,1120,1300,1000));q=random.Random(6);[tap(c,[(x:=q.random()*1200-50,y:=1130+q.random()*800),(x+4,y-16),(x+14,y-30)],6,hx(q.choice(["b0a868","6a6438"])),.8) for _ in range(200)]
    c.save();c.translate(900,1190);c.rotate(-.3);wood(c,-10,-26,230,44,hx("4a4a56"));c.restore();c.new_path();E(c,940,1210,64,64);c.set_source_rgb(*hx("5a3a24"));c.set_line_width(16);c.stroke();[tap(c,[(940-58*cos(a),1210-58*sin(a)),(940+58*cos(a),1210+58*sin(a))],9,hx("5a3a24"),1,1,1) for a in(0,pi/3,2*pi/3)]
def stala(c):
    planks(c,[hx("9a6a48"),hx("8a5c3e"),hx("a87650")],1150);wood(c,-100,170,1300,70,hx("6a442c"));[wood(c,x,-100,70,1260,hx("6a442c"),1) for x in(60,950)]
    grad(c,[(0,"c8a050"),(1,"7a5a30")],(-100,1140,1300,1000));q=random.Random(9);[tap(c,[(x:=q.random()*1200-60,y:=1150+q.random()*800),(x+40,y+q.uniform(-16,16)),(x+90,y+q.uniform(-24,24))],7,hx(q.choice(["e8c870","b08a3c","f4dc90"])),.8) for _ in range(260)]
YH=1010                                                                 # horizon of the field
def _polje(c,noc=0):
    if noc:grad(c,[(0,"10163a"),(.6,"2c3a74"),(1,"5a6aa0")],(-100,-100,1300,1250));zvezde(c,110,5,760);mesec(c,850,300,70)
    else:grad(c,[(0,"62acdc"),(1,"f4eccc")],(-100,-100,1300,1250));[cloud(c,x,y,s) for x,y,s in((190,300,280),(860,200,340),(560,470,220))]
    q=random.Random(8);k=hx("8a9ab8") if not noc else hx("2c3660")
    x=-90
    while x<1180:w=60+q.random()*110;h=40+q.random()*80;c.rectangle(x,YH-30-h,w,h+60);c.set_source_rgb(*mix(k,(1,1,1) if not noc else (0,0,.1),q.random()*.2));c.fill();fillp(c,[(x-6,YH-30-h),(x+w*.2,YH-66-h),(x+w*.8,YH-66-h),(x+w+6,YH-30-h)],shc(k,.2));x+=w-4
    for x in(560,628):c.rectangle(x,YH-300,50,300);c.set_source_rgb(*shc(k,.1));c.fill()
    brda(c,YH+20,60,hx("88b070") if not noc else hx("28406a"),4,7);grad(c,[(0,"a87c50" if not noc else "3a3a5c"),(1,"6a452c" if not noc else "1c1c34")],(-100,YH,1300,1100));d=hx("5a3a24") if not noc else hx("14142a")
    for j in range(-9,10):x0=540+j*46;x1=540+j*330;fillp(c,[(x0-4,YH),(x0+4,YH),(x1+52,2050),(x1-52,2050)],d,.45);fillp(c,[(x0+5,YH),(x0+10,YH),(x1+130,2050),(x1+62,2050)],lic(hx("a87c50"),.3) if not noc else hx("4a4c74"),.35)
def polje(c):_polje(c)
def poljen(c):_polje(c,1)
def koliba(c):
    planks(c,[hx("a8785a"),hx("96684c"),hx("b48466")],1150);wood(c,-100,120,1300,90,hx("7a4e34"))
    c.rectangle(560,430,470,730);c.set_source_rgb(*hx("8a7a74"));c.fill();q=random.Random(5);[(c.new_path(),c.rectangle(566+(m%4)*116-(m//4%2)*30,440+(m//4)*90,108,82),c.set_source_rgb(*mix(hx("9a8a84"),hx("7a6a68"),q.random())),c.fill()) for m in range(32)];fillp(c,[(640,1160),(640,860),(680,780,910,780,950,860),(950,1160)],hx("241a20"));wood(c,530,690,530,54,hx("6a4430"))
    window(c,120,420,240,250,("1a2250","3a4a8a","5a6aa0"));grad(c,[(0,"8a6248"),(1,"4a3226")],(-100,1150,1300,1000));[tap(c,[(-100,1150+j*j*16),(540,1154+j*j*16),(1180,1150+j*j*16)],6,hx("3a261c"),.6,1,1) for j in range(1,8)]
_K={}
def B(c,k):
    if k not in _K:_K[k]=bg(paint(globals()[k],"kr_"+k),"kr_"+k,5)[0]
    c.set_source_surface(_K[k],-lik.M_,-lik.M_);c.paint()
def redovi(c,t,q=lambda r,k:1,r0=0,r1=6):
    """rows of plants from the horizon to the camera; q(row,column) = how much each one has grown"""
    for r in range(r0,r1):
        v=(r+1)/6;y=YH+30+430*v**1.7;s=.22+.62*v**1.4
        for k in range(-7,8):
            x=540+(k+.5*(r%2)*0)*(60+190*v**1.35)
            if -120<x<1200:biljka(c,x,y,s*q(r,k),t,r*3+k)
if __name__=="__main__":
    F=[]
    def sl(fn):
        c=cx;c.identity_matrix();lik.TX.clear();fn(c);sf.flush();F.append(cv2.resize(arr(sf)[:,:,:3].copy(),(432,768),interpolation=3))
    P=lambda c,x,who,F_,s=.92,**k:person(c,(x,GY),s,who,1.0,F_,**k)
    sl(lambda c:(B(c,"ulica"),P(c,300,PAR,ex("smile"),ra=(200,200),rh="mah",held=drk(1.1)),P(c,780,FR[0],ex("angry"),fl=-1,ra=(150,330),held=puska)))
    sl(lambda c:(B(c,"bojiste"),P(c,300,PRU[0],ex("angry"),ra=(150,330),held=puska),P(c,780,PRU[1],ex("grin"),fl=-1)))
    sl(lambda c:(B(c,"tamnica"),P(c,300,PARZ,ex("worry")),P(c,760,PARB,ex("grin")),cinija(c,540,1500,1,6)))
    sl(lambda c:(B(c,"stala"),svinja(c,480,1440,1.6,1.05),korito(c,760,1500)))
    sl(lambda c:(B(c,"polje"),redovi(c,1),P(c,540,FR[1],ex("calm"),ra=(150,330),held=puska)))
    sl(lambda c:(B(c,"poljen"),redovi(c,1),ograda(c,1480,rupa=(330,700)),kapija(c,330,1480,.0),dzak(c,860,1420,1.3)))
    sl(lambda c:(B(c,"koliba"),lonac(c,795,1080,.8,1),P(c,300,SEL[0],ex("wow"),la=(-60,330),heldl=zdr(3))))
    sl(lambda c:(B(c,"ulica"),[P(c,120+j*210,SEL[j],ex("sad"),s=.7) for j in range(5)],pecat(c,540,500,1),P(c,900,KRALJ,ex("smile"),s=.6)))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]),[1,88])
