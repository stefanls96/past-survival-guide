import sys,os,math,random,json,subprocess,hashlib,cv2,numpy as np,cairocffi as C
import film as f,mx,an
from film import hx,cl,ez,sm,bk,txt
from ch import path,smooth,tap,soft,lock,mass,obj,mix,dkn
from mx import E,limb,face,fringe,FR1,FR2,HERO,OLD,YOU,A,PAPER
from r import kf
W,H=1080,1920;f.W,f.H=W,H;pi=math.pi;sin=math.sin;cos=math.cos
YL=hx("ffe08a");OR=(1,.84,.50);RED=hx("ef5b43");GR=hx("8fd67f");CR=(1,.95,.84)
hyp=math.hypot
def lin(c):return tuple(v*.30 for v in mix(c,(.5,.3,.3),.25))
def shc(c,k=.44):return mix(c,(.22,.10,.32),k)
def lic(c,k=.30):return mix(c,(1,.95,.82),k)
def LWs(s):mx.LW=3.4*min(2.2,max(.8,s**-.5))
# ---------------------------------------------------------------- expressions
Z=dict(sho=0,smile=0,mo=0,lid=0,look=(.3,0),brow=0,frown=0,turn=.2)
EX=dict(calm={},smile=dict(smile=.7,brow=.4),grin=dict(smile=1,mo=.45,brow=.9),laugh=dict(smile=1,mo=.85,brow=1,lid=.55),shock=dict(sho=1,mo=.9,brow=.5),wow=dict(sho=.55,mo=.35,brow=.6),angry=dict(frown=1,mo=.0,lid=.18),shout=dict(frown=1,mo=.8,lid=.05),sad=dict(sho=.12,lid=.30,brow=-.2,look=(.1,.7)),yuck=dict(frown=.5,lid=.45,mo=.0,smile=-.7),sleep=dict(lid=1),smug=dict(smile=.85,lid=.42,brow=.8),worry=dict(sho=.38,mo=.10,brow=.2,smile=-.4),flat=dict(lid=.32,brow=-.3))
def ex(n,t=0,talk=0,**k):
    d={**Z,**EX[n],**k}
    if talk:d["mo"]=max(.08,d["mo"]*.4)+.42*abs(sin(t*10.3)*sin(t*6.1+1))
    return d
def mixx(a,b,k):
    k=cl(k);o={}
    for q in Z:
        u,v=a.get(q,Z[q]),b.get(q,Z[q]);o[q]=tuple(p+(w_-p)*k for p,w_ in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*k
    return o
def lag(fn,t,k=190,d=11,g=.28):
    if not callable(fn):return 0.,0.
    h=1/60;px=py=vx=vy=0.
    for i in range(48,-1,-1):
        u=t-i*h;a=fn(u+.02);b=fn(u);e=fn(u-.02);ax=(a[0]-2*b[0]+e[0])/4e-4*g;ay=(a[1]-2*b[1]+e[1])/4e-4*g
        for _ in range(2):vx+=(-k*px-d*vx-ax)*h/2;vy+=(-k*py-d*vy-ay)*h/2;px+=vx*h/2;py+=vy*h/2
    return max(-60,min(60,px)),max(-60,min(60,py))
# ---------------------------------------------------------------- hands
def hand(c,x,y,kind,rot,sk,s=1,fl=1):
    sd=mix(sk,(.70,.32,.34),.36);ln=dkn(mix(sk,(.6,.3,.2),.4),.38);L=mx.LW;c.save();c.translate(x,y);c.rotate(rot);c.scale(s*fl,s)
    if kind=="fist":
        obj(c,lambda:path(c,[(-20,-24),(-4,-34,18,-28,22,-12),(28,8,20,30,2,32),(-18,34,-30,20,-28,2),(-28,-10,-26,-18,-20,-24)]),sk,ln,L,lambda:soft(c,-26,14,30,34,sd,.95))
        for i in range(4):obj(c,lambda:E(c,13+3*sin(i*1.05),-19+i*13.5,16.5,7.6,.10),sk,ln,L*.8)
        obj(c,lambda:E(c,4,-30,8.5,17,1.05),sk,ln,L*.8)
    else:                                              # open hand, fingers up at rot=0
        for a,l,w in((-.42,34,8.5),(-.13,42,9),(.14,41,9),(.42,33,8.2)):
            c.save();c.translate(sin(a)*16,-10);c.rotate(a);obj(c,lambda:(c.new_sub_path(),c.arc(0,-l,w,pi,0),c.line_to(w,4),c.line_to(-w,4),c.close_path()),sk,ln,L*.85);c.restore()
        c.save();c.translate(20,6);c.rotate(1.0);obj(c,lambda:(c.new_sub_path(),c.arc(0,-26,8.5,pi,0),c.line_to(8.5,4),c.line_to(-8.5,4),c.close_path()),sk,ln,L*.85);c.restore()
        obj(c,lambda:path(c,[(-23,-10),(-20,-20,20,-20,24,-8),(28,10,20,30,0,32),(-20,30,-27,10,-23,-10)]),sk,ln,L,lambda:soft(c,-20,16,24,30,sd,.8));c.new_path();c.rectangle(-17,-20,34,14);c.set_source_rgb(*sk);c.fill()
    c.restore()
def arm(c,side,tg,kind,P,rot=None,bend=1,w=68):
    """shoulder -> elbow -> hand; tg in body units"""
    sx,sy=side*92*P.get('fat',1),226;x,y=tg;dx,dy=x-sx,y-sy;l=hyp(dx,dy) or 1;full=330;m=max(0,full*full/4-(min(l,full-4)/2)**2)**.5*.85;ex_,ey=(sx+x)/2-dy/l*m*side*bend*(1 if dy>0 or 1 else -1),(sy+y)/2+dx/l*m*side*bend
    col=P["col"] if "slv" not in P else P["slv"];qx,qy=ex_,ey;L=mx.LW;sk=P["skin"];bare=P.get("bare")
    if bare:col=sk;w=50
    m0=((sx+ex_)/2,(sy+ey)/2);m1=((x+ex_)/2,(y+ey)/2);k_=.86;wx,wy=ex_+(x-ex_)*k_,ey+(y-ey)*k_
    def pa(dx=0,dy=0):c.new_path();c.move_to(sx+dx,sy+dy);c.line_to(sx+(ex_-sx)*.55+dx,sy+(ey-sy)*.55+dy);c.curve_to(ex_+dx,ey+dy,ex_+dx,ey+dy,ex_+(x-ex_)*.4+dx,ey+(y-ey)*.4+dy);c.line_to(wx+dx,wy+dy)
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc,dx,dy in((w+L*2,lin(col) if not bare else dkn(sk,.36),0,0),(w,shc(col,.40) if not bare else mix(sk,(.70,.32,.34),.30),0,0),(w*.66,col,w*.13*(1 if side>0 else 1),-w*.13)):pa(dx,dy);c.set_source_rgb(*cc);c.set_line_width(ww);c.stroke()
    if P.get("cuff") and not bare:
        for ww,cc in((58+L*2,lin(P["cuff"])),(58,P["cuff"])):c.new_path();c.move_to(ex_+(x-ex_)*.70,ey+(y-ey)*.70);c.line_to(ex_+(x-ex_)*.86,ey+(y-ey)*.86);c.set_line_cap(C.LINE_CAP_BUTT if ww==58 else C.LINE_CAP_SQUARE);c.set_source_rgb(*cc);c.set_line_width(ww);c.stroke()
    an_=math.atan2(y-qy,x-qx);return (x,y,kind,(an_+pi/2 if kind=="open" else an_*.6) if rot is None else rot)
# ---------------------------------------------------------------- clothes
def folds(c,Q,col,w=12,a=.85):
    for q in Q:tap(c,q,w,shc(col,.5),a,0,1)
def torso(c,P,a,b,part=0):
    k=P["top"];col=P["col"];L=mx.LW;ln=lin(col);sd=shc(col);hem=P.get("hem",dict(tunic=640,dress=770,coat=690,toga=690,suit=520,uniform=500,vest=470,shirt=480).get(k,640));wd=P.get("fat",1)
    def base(y0=228,w0=112,w1=128,w2=None):
        w2=w2 or 128+max(0,hem-440)*.16
        w0,w1,w2=w0*wd,w1*wd,w2*wd;path(c,[(-w0,y0),(-w1-2,330,-w1,400,-w1+4,440),(-w1-8+a*.4,(440+hem)/2-20,-w2+a*.8,hem-60,-w2+a,hem+b*.4),(-w2*.75+a,hem+18+b,-w2*.55+a,hem+2+b,-w2*.36+a,hem+12+b),(-w2*.1+a,hem+24+b,w2*.14+a,hem+4+b,w2*.36+a,hem+14+b),(w2*.6+a,hem+24+b,w2*.8+a,hem+6+b,w2+a,hem-2+b*.4),(w2-10+a*.8,hem-70,w1+6+a*.4,(440+hem)/2-20,w1-6,440),(w1,390,w0+12,310,w0,y0)]);c.close_path()
    def shade():
        c.new_path();path(c,[(-260,hem+90),(-260,200),(-60*wd,200),(-74*wd,400,-86*wd,500,-94*wd+a,hem+90)]);c.close_path();c.set_source_rgb(*sd);c.fill();soft(c,118*wd,450,56,190,lic(col,.5),.45)
        if hem>560:folds(c,[[(-26,466),(-34+a*.5,560),(-28+a,hem+20)],[(44,466),(58+a*.5,560),(62+a,hem+20)],[(92*wd,470),(108*wd+a*.5,550),(118*wd+a,hem+10)]],col)
    yoke=lambda:path(c,[(-66,146),(-104*wd,166,-122*wd,196,-126*wd,236),(-60,262,60,262,126*wd,236),(122*wd,196,104*wd,166,72,146)])
    if k in("tunic","dress","shirt","apron","toga"):
        obj(c,lambda:(base(),yoke(),c.close_path()),col,ln,L);c.new_path();c.save();c.new_path();base();c.close_path();yoke();c.close_path();c.clip();c.set_source_rgb(*col);c.paint();shade();c.restore()
        if k!="toga" and hem>560 or k=="apron":
            bt=P.get("belt",hx("6a4128"));obj(c,lambda:(path(c,[(-126*wd,432),(-60,456,60,456,124*wd,430),(124*wd,462),(60,488,-60,488,-126*wd,464)]),c.close_path()),bt,lin(bt),L);obj(c,lambda:c.rectangle(-16,444,34,38),hx("dcaa48"),hx("4a3010"),L*.8)
        cw=P.get("collar",lic(col,.35));obj(c,lambda:smooth(c,[(-72,142),(-30,182),(20,190),(70,172),(84,140),(64,150),(18,168),(-28,162)]),cw,lin(cw),L*.9)
        if k=="apron":
            w_=hx("f3ead6");obj(c,lambda:(path(c,[(-62,300),(-70,420,-92,520,-100+a,630+b),(-40+a,650+b,40+a,650+b,104+a,628+b),(96,520,74,420,66,300),(20,312,-20,312,-62,300)]),c.close_path()),w_,lin(w_),L,lambda:(soft(c,-90,520,80,200,hx("bfae9e"),.9),folds(c,[[(-10,340),(-16,480),(-10+a,640)],[(48,340),(56,480),(64+a,630)]],hx("d8cab6"),9)));tap(c,[(-60,302),(-40,220),(-30,170)],10,w_,1,1,1);tap(c,[(64,302),(48,230),(44,176)],10,w_,1,1,1)
        if k=="toga":
            cc=P.get("sash",hx("b5434a"))
            for q in range(1):
                obj(c,lambda:(path(c,[(56,150),(110,170,132,210,130,270),(120,380,30,470,-90,520),(-118,524,-136,500,-134,470),(-60,430,10,340,20,250),(24,210,30,180,56,150)]),c.close_path()),cc,lin(cc),L,lambda:(soft(c,-90,500,120,90,shc(cc,.55),.95),folds(c,[[(70,170),(84,270),(-40,430),(-120,490)],[(100,190),(112,290),(10,430),(-80,506)]],cc,9)))
    elif k=="coat":                                    # long dark coat, white collar
        obj(c,lambda:(base(w2=172),yoke(),c.close_path()),col,ln,L);c.save();c.new_path();base(w2=172);c.close_path();yoke();c.close_path();c.clip();c.set_source_rgb(*col);c.paint();shade();c.restore()
        tap(c,[(14,190),(18,400),(16+a,hem+10)],5,ln,1,1,1);[obj(c,lambda:E(c,30,250+q*52,6.5,6.5),hx("d8b45a"),hx("4a3010"),L*.6) for q in range(5)]
        if P.get("chain"):
            for w_,cc in((15,hx("6a4310")),(9,hx("e8bd52"))):c.new_path();path(c,[(-86,196),(-70,330,60,350,96,196)]);c.set_source_rgb(*cc);c.set_line_width(w_);c.set_dash([13,5]);c.stroke();c.set_dash([])
            obj(c,lambda:E(c,8,318,24,24),hx("e8bd52"),hx("5a3a10"),L,lambda:soft(c,16,310,10,10,(1,1,.9),.9))
        w_=P.get("collar",hx("f6f0e2"));obj(c,lambda:(path(c,[(-84,136),(-104,170,-104,196,-96,222),(-60,226,-20,214,6,196),(36,214,72,222,104,214),(110,186,104,160,88,136),(40,168,-30,170,-84,136)]),c.close_path()),w_,lin(w_),L,lambda:soft(c,-90,200,50,50,hx("b8aca4"),.9))
    else:                                              # jackets, vests
        sh=P.get("shirt",hx("f3ead6"))
        if k=="vest":
            obj(c,lambda:(base(),yoke(),c.close_path()),sh,lin(sh),L);c.save();c.new_path();base();c.close_path();yoke();c.close_path();c.clip();c.set_source_rgb(*sh);c.paint();c.new_path();c.rectangle(-240,130,150,500);c.set_source_rgb(*shc(sh,.32));c.fill();c.restore()
            for d in(-1,1):obj(c,lambda:(path(c,[(d*40,160),(d*70,170,d*104*wd,190,d*110*wd,236),(d*118*wd,320,d*122*wd,400,d*122*wd,hem),(d*80,hem+22,d*40,hem+16,d*8+6,hem+4),(d*10+6,360),(d*22,280,d*34,210,d*40,160)]),c.close_path()),col,ln,L,lambda:soft(c,-110,340,60 if d<0 else 20,200,sd,.95));
            [obj(c,lambda:E(c,18,372+q*34,5,5),hx("d8b45a"),hx("4a3010"),L*.6) for q in range(3)]
        else:
            obj(c,lambda:(base(),yoke(),c.close_path()),col,ln,L);c.save();c.new_path();base();c.close_path();yoke();c.close_path();c.clip();c.set_source_rgb(*col);c.paint();shade()
            if k=="suit":c.new_path();path(c,[(-30,150),(56,150),(16,330)]);c.close_path();c.set_source_rgb(*sh);c.fill()
            c.restore()
            if k=="suit":
                tc=P.get("tie",hx("b8322e"));obj(c,lambda:(path(c,[(2,178),(26,178),(24,196),(34,290),(17,318),(0,290),(6,196)]),c.close_path()),tc,lin(tc),L*.8)
                for d in(-1,1):obj(c,lambda:(path(c,[(12+d*28,142),(12+d*62,170),(12+d*56,206),(12+d*70,214),(12+d*4,334),(12+d*10,240)]),c.close_path()),lic(col,.12),ln,L*.9)
                tap(c,[(16,330),(20,430),(22+a,hem+14)],5,ln,1,1,1);[obj(c,lambda:E(c,36,362+q*52,7,7),dkn(col,.6),ln,L*.6) for q in range(2)];obj(c,lambda:path(c,[(56,262),(96,256),(94,276),(58,280),(56,262)]),hx("f3ead6"),ln,L*.6)
            else:                                      # uniform
                tap(c,[(16,186),(18,340),(18+a,hem+12)],5,ln,1,1,1);[obj(c,lambda:E(c,17,226+q*50,7,7),P.get("btn",hx("e3c06a")),hx("4a3010"),L*.6) for q in range(4 if hem<560 else 5)]
                for d in(-1,1):
                    if P.get("pock",1):obj(c,lambda:(c.rectangle(14+d*56-26,270,52,46)),lic(col,.08),ln,L*.7);obj(c,lambda:(path(c,[(14+d*56-29,266),(14+d*56+29,266),(14+d*56+27,284),(14+d*56,292),(14+d*56-27,284)]),c.close_path()),lic(col,.14),ln,L*.7)
                    ep=P.get("ep",dkn(col,.7));obj(c,lambda:(path(c,[(d*66+6,150),(d*118*wd,184),(d*122*wd,206),(d*62+6,168)]),c.close_path()),ep,ln,L*.7)
                bt=P.get("belt",hx("4a3020"));obj(c,lambda:(path(c,[(-126*wd,420),(-60,442,60,442,124*wd,418),(124*wd,448),(60,472,-60,472,-126*wd,450)]),c.close_path()),bt,lin(bt),L);obj(c,lambda:c.rectangle(-2,430,38,38),hx("dcaa48"),hx("4a3010"),L*.7)
                obj(c,lambda:smooth(c,[(-66,138),(-34,178),(14,186),(66,172),(82,136),(60,150),(16,164),(-28,158)]),P.get("collar",lic(col,.16)),ln,L)
def legs(c,P,wk,ph,a,air=0):
    lc=P.get("leg",hx("7a6454"));tr=P.get("trous",0);bc=P.get("boot",hx("7e5438"));L=mx.LW;top=P.get("hip",500)
    for k in(-1,1):
        st=sin(ph+(k>0)*pi)*wk;fx=k*(48 if not tr else 54)+st*78-air*40;fy=782-max(0,cos(ph+(k>0)*pi))*30*abs(wk)-air*(40 if k>0 else 10)
        limb(c,[(k*50,top),(k*56+st*40+air*k*18,(top+fy)/2),(fx,fy-14)],56 if not tr else 86,lc,lin(lc),shc(lc),42 if not tr else 66)
        def p():path(c,[(fx-26,fy-(46 if not tr else 20)),(fx+24,fy-(48 if not tr else 20)),(fx+24,fy-26,fx+34,fy-18,fx+64,fy-8),(fx+78,fy+2,fx+74,fy+18,fx+60,fy+18),(fx-24,fy+18),(fx-38,fy+6,fx-30,fy-26,fx-26,fy-(46 if not tr else 20))]);c.close_path()
        obj(c,p,bc,lin(bc),L,lambda:soft(c,fx-30,fy,46,50,shc(bc,.6),.95))
        if P.get("sandal"):[tap(c,[(fx-24,fy-30+q*16),(fx,fy-26+q*16),(fx+24,fy-32+q*16)],6,hx("7a4a28"),1,1,1) for q in range(-4,3)]
# ---------------------------------------------------------------- hats and hair
def curls(c,col,pts,r,seed=1):
    ln=dkn(col,.35);q=random.Random(seed);P=[(x+q.uniform(-4,4),y+q.uniform(-4,4),r*q.uniform(.85,1.15)) for x,y in pts]
    c.new_path();[E(c,x,y,k+mx.LW,k+mx.LW) for x,y,k in P];c.set_source_rgb(*ln);c.fill()
    for x,y,k in P:c.new_path();E(c,x,y,k,k);c.set_source_rgb(*col);c.fill()
    for x,y,k in P:c.new_path();c.arc(x+k*.15,y-k*.05,k*.55,pi*1.1,pi*1.9);c.set_source_rgba(*lic(col,.45),.75);c.set_line_width(4);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def hat(c,P,a,b,layer):
    k=P.get("hat");L=mx.LW;col=P.get("hcol",hx("4a80c4"));ln=lin(col);sd=shc(col);lt=lic(col);w=P.get("w",1);hc=P["hair"]
    if k=="hood":
        if layer==0:
            X,Y=6+a,-236+b;out=[(-96,150),(-150,96,-176,20,-164,-62),(-154,-128,-112,-176,-52,-196),(-30,-206,X-14,Y+22,X,Y),(X+18,Y+14,44+a*.3,-206+b*.3,60,-190),(122,-164,152,-92,144,-14),(142,44,126,104,98,146)]
            def bs():c.new_path();path(c,[(-190,180),(-190,-240),(X-20,-250),(-140,-140,-150,20,-92,170)]);c.close_path();c.set_source_rgb(*sd);c.fill();[tap(c,Q,9,sd,.9) for Q in([(X-3,Y+12),(-20,-184),(-70,-164)],[(X+12,Y+24),(40,-186),(76,-166)])]
            obj(c,lambda:(path(c,out),c.curve_to(40,176,-44,178,-96,150),c.close_path()),col,ln,L,bs);c.new_path();path(c,[(-78,138),(-116,60,-122,-50,-84,-112),(-44,-164,56,-168,96,-104),(124,-50,116,60,84,132)]);c.close_path();c.set_source_rgb(*mix(dkn(col,.25),(.1,.08,.16),.5));c.fill()
        elif layer==1:
            def fs_():c.new_path();path(c,[(-160,170),(-160,-150),(-90,-150),(-126,-90,-124,60,-92,170)]);c.close_path();c.set_source_rgb(*sd);c.fill();soft(c,118,-20,30,130,lt,.95);[tap(c,Q,5,sd,.85) for Q in([(-124,-80),(-108,-76),(-96,-66)],[(60,-164),(62,-146),(56,-132)],[(126,-20),(114,-14),(104,-18)])]
            obj(c,lambda:(path(c,[(-104,144),(-142,60,-148,-56,-106,-124),(-60,-190,72,-196,114,-120),(146,-60,136,62,100,142),(92,150,78,148,72,138),(106,60,112,-40,84,-94),(50,-150,-38,-148,-76,-94),(-106,-44,-104,62,-72,140),(-80,152,-96,152,-104,144)]),c.close_path()),col,ln,L,fs_)
        else:
            for Q,o in(([(-122,150),(-60,206),(20,220),(96,196),(128,140),(118,122),(60,158),(0,166),(-60,152),(-106,120)],0),([(-132,172),(-80,232),(10,252),(104,226),(140,168),(134,150),(92,198),(14,218),(-70,196),(-122,146)],1)):obj(c,lambda:smooth(c,Q),col,ln,L,lambda:(c.new_path(),path(c,[(-160,280),(-160,110),(-70,110),(-76,200,-40,240,-20,290)]),c.close_path(),c.set_source_rgb(*sd),c.fill(),soft(c,104,176+o*20,46,36,lt,.9)))
        return
    if layer==0:
        if (k=="coif" and not P.get("bezkose")) or P.get("long_hair"):
            obj(c,lambda:(path(c,[(-86,-60),(-120,10,-112,110,-92,176),(-66,180,-50,150,-48,100),(50,100),(54,150,70,172,88,164),(106,90,104,0,84,-70)]),c.close_path()),hc,dkn(hc,.36),L,lambda:soft(c,-90,60,50,130,shc(hc,.5),.9))
        return
    if layer!=1:return
    if k in("cap","night"):
        cr=lambda:(path(c,[(-92*w,-44),(-98*w,-124,-46,-160,2,-158),(58,-154,96*w,-116,92*w,-46)]),c.close_path())
        if k=="night":
            x_,y_=-a,b;tl=lambda:(path(c,[(-40,-146),(-110,-180+y_*.3,-168+x_*.6,-140+y_*.7,-160+x_,-52+y_),(-150+x_,-44+y_),(-138+x_,-50+y_),(-138+x_*.6,-96+y_*.6,-112+x_*.3,-112+y_*.3,-74,-104)]),c.close_path());obj(c,tl,mix(col,sd,.5),ln,L);obj(c,lambda:E(c,-149+x_,-36+y_,19,19),hx("f4e9d0"),hx("5a4a44"),L)
        obj(c,cr,col,ln,L,lambda:(c.new_path(),path(c,[(-140,0),(-140,-200),(-26,-200),(-66,-120),(-62,0)]),c.close_path(),c.set_source_rgb(*sd),c.fill(),soft(c,70,-86,26,50,lt,.8)));obj(c,lambda:smooth(c,[(-97*w,-52),(-50,-74),(0,-80),(50,-76),(96*w,-54),(99*w,-32),(50,-50),(0,-54),(-50,-48),(-98*w,-26)]),lt,ln,L,lambda:soft(c,-92,-40,50,30,sd,.7))
    elif k=="coif":
        obj(c,lambda:(path(c,[(-98,40),(-122,-40,-104,-140,-20,-156),(60,-164,100,-120,100,-56),(60,-104,-20,-112,-60,-74),(-80,-40,-76,10,-72,50),(-80,56,-92,52,-98,40)]),c.close_path()),col,ln,L,lambda:(soft(c,-104,-40,50,130,sd,.9),tap(c,[(-86,30),(-92,-50),(-50,-112),(30,-122),(88,-84)],6,sd,.7)))
    elif k=="capotain":                                # tall Puritan hat
        c.save();c.translate(2,-70);c.rotate(-.05+a*.003);c.translate(0,b*.3)
        obj(c,lambda:(path(c,[(-74,10),(-66,-60,-60,-120,-52,-166),(-20,-182,30,-182,58,-166),(66,-120,72,-60,80,10)]),c.close_path()),col,ln,L,lambda:(c.new_path(),path(c,[(-120,30),(-120,-200),(-20,-200),(-34,30)]),c.close_path(),c.set_source_rgb(*sd),c.fill(),soft(c,44,-90,20,80,lt,.7)))
        obj(c,lambda:(path(c,[(-78,8),(-30,24,40,24,84,6),(80,-26),(40,-10,-30,-10,-74,-24)]),c.close_path()),P.get("band",hx("c9a04a")),hx("4a3010"),L);obj(c,lambda:(c.rectangle(-12,-18,36,34)),hx("eec65a"),hx("4a3010"),L*.8)
        obj(c,lambda:(path(c,[(-134,10),(-120,40,-50,30,4,28),(60,30,124,38,140,6),(130,-6,100,2,84,8),(40,24,-30,24,-78,10),(-100,2,-124,-4,-134,10)]),c.close_path()),col,ln,L,lambda:soft(c,80,16,50,12,lt,.7));c.restore()
    elif k=="laurel":
        for i in range(11):
            u=i/10;x=-92+u*180;y=-52-48*sin(pi*u);an_=-.9+u*1.8;c.save();c.translate(x,y);c.rotate(an_+(.5 if i%2 else -.4));obj(c,lambda:(path(c,[(0,14),(-16,-4,-10,-24,0,-34),(10,-24,16,-4,0,14)]),c.close_path()),hx("7fae52") if i%2 else hx("9cc468"),hx("2f4a22"),L*.8);c.restore()
    elif k in("peaked","sailor","flat"):
        pk={"peaked":1,"sailor":0,"flat":0}[k]
        if k=="flat":
            obj(c,lambda:(path(c,[(-104,-46),(-124,-110,-70,-160,0,-160),(70,-160,112,-126,108,-62),(60,-86,-40,-90,-104,-46)]),c.close_path()),col,ln,L,lambda:(soft(c,-90,-90,70,70,sd,.95),soft(c,60,-130,50,30,lt,.7),tap(c,[(-90,-70),(-30,-120),(40,-130)],6,sd,.8)));obj(c,lambda:(path(c,[(6,-74),(60,-92,110,-84,140,-50),(110,-46,60,-54,10,-60)]),c.close_path()),mix(col,sd,.4),ln,L)
        else:
            obj(c,lambda:(path(c,[(-94,-60),(-128,-100,-120,-142,-60,-160),(0,-176,80,-170,122,-134),(128,-110,110,-84,94,-60)]),c.close_path()),col,ln,L,lambda:(soft(c,-100,-110,80,60,sd,.95),soft(c,60,-146,60,26,lt,.8)))
            bd=P.get("band",dkn(col,.6));obj(c,lambda:(path(c,[(-94,-66),(-40,-92,40,-92,94,-66),(94,-34),(40,-60,-40,-60,-94,-32)]),c.close_path()),bd,lin(bd),L)
            if pk:obj(c,lambda:(path(c,[(-6,-60),(40,-64,84,-54,96,-36),(118,-26,120,-12,104,-14),(70,-34,30,-44,-10,-40)]),c.close_path()),hx("2a2630"),hx("120f16"),L,lambda:soft(c,70,-46,30,8,(1,1,1),.35))
            obj(c,lambda:E(c,26,-92,13,15),P.get("badge",hx("e8c25a")),hx("4a3010"),L*.8)
            if k=="sailor":tap(c,[(-92,-50),(-120+a,-20),(-112+a,30)],12,bd,1,1,.4)
    elif k=="fedora":
        obj(c,lambda:(path(c,[(-86,-58),(-96,-120,-80,-168,-40,-172),(-10,-172,4,-156,24,-164),(66,-176,92,-140,92,-60)]),c.close_path()),col,ln,L,lambda:(soft(c,-80,-110,50,80,sd,.95),tap(c,[(-30,-166),(4,-140),(40,-160)],8,sd,.8),soft(c,60,-130,22,40,lt,.6)));bd=P.get("band",hx("2f2630"));obj(c,lambda:(path(c,[(-90,-84),(-30,-104,40,-104,94,-84),(94,-54),(40,-74,-30,-74,-88,-54)]),c.close_path()),bd,lin(bd),L)
        obj(c,lambda:(path(c,[(-138,-52),(-110,-84,-60,-78,0,-76),(60,-76,120,-86,148,-46),(120,-34,70,-54,4,-54),(-50,-54,-104,-30,-138,-52)]),c.close_path()),col,ln,L,lambda:soft(c,90,-58,50,12,lt,.7))
    elif k=="tophat":
        obj(c,lambda:(path(c,[(-78,-62),(-84,-120,-90,-190,-88,-226),(-30,-240,40,-240,92,-226),(90,-180,84,-120,82,-62)]),c.close_path()),col,ln,L,lambda:(c.new_path(),c.rectangle(-140,-260,96,220),c.set_source_rgb(*sd),c.fill(),soft(c,50,-150,18,80,lt,.7)));bd=P.get("band",hx("6a4050"));obj(c,lambda:(path(c,[(-82,-92),(-30,-80,40,-80,86,-92),(84,-62),(40,-52,-30,-52,-80,-62)]),c.close_path()),bd,lin(bd),L);obj(c,lambda:(path(c,[(-130,-62),(-120,-40,-50,-44,2,-46),(60,-44,120,-40,136,-64),(120,-74,90,-62,82,-60),(40,-48,-30,-48,-78,-60),(-96,-66,-120,-76,-130,-62)]),c.close_path()),col,ln,L)
    elif k=="helmet":
        obj(c,lambda:(path(c,[(-112,-34),(-116,-120,-60,-170,2,-170),(70,-168,116,-120,110,-40),(60,-66,-50,-66,-112,-34)]),c.close_path()),col,ln,L,lambda:(soft(c,-90,-90,70,80,sd,.95),soft(c,50,-130,40,26,lt,.8)))
    elif k=="curls":curls(c,hc,[(-88,-30),(-94,-66),(-84,-104),(-58,-134),(-24,-148),(14,-150),(50,-138),(78,-112),(90,-78),(-56,-94),(-20,-108),(18,-110),(52,-96),(74,-72),(-92,4)],27)
    elif k=="short":
        LL=[(lambda q:lambda c:lock(c,*q))(q) for q in [(-50,-110,-84,-90,-92,-30,44),(-40,-118,-60,-92,-62,-50,40),(-10,-122,-26,-96,-30,-58,40),(20,-122,8,-96,2,-62,40),(48,-118,42,-92,36,-60,38),(66,-108,72,-86,70,-54,34)]]+[lambda c:(path(c,[(-92*w,-20),(-108*w,-110,-60,-152,4,-154),(66,-152,100*w,-112,90*w,-48),(66,-90),(0,-96),(-60,-84)]),c.close_path())]
        mass(c,LL,hc,dkn(hc,.38),L,lambda c:(soft(c,-90,-70,60,90,shc(hc,.5),.95),[tap(c,q,5,lic(hc,.35),.5) for q in([(0,-140),(-30,-124),(-50,-94)],[(40,-136),(34,-116),(20,-94)])]))
def extras(c,P,F,layer):
    if layer==1 and not P.get("beard") and P.get("hat") in("cap","peaked","sailor","flat","fedora","tophat","helmet","capotain"):
        h=P["hair"];obj(c,lambda:(path(c,[(-90*P.get("w",1),-60),(-94*P.get("w",1),-20,-88*P.get("w",1),10,-78*P.get("w",1),26),(-66,10,-64,-20,-52,-60)]),c.close_path()),h,dkn(h,.38),mx.LW)
    if P.get("fem") and layer==1:
        for x,w in((-15,1),(60,.76)):x+=F["turn"]*3.5;k=1-F["lid"]*.5;tap(c,[(x-22*w,2),(x-30*w,-6)],4.5,hx("3a1c14"),1,1,0);tap(c,[(x-18*w,-10*k),(x-26*w,-18*k)],4,hx("3a1c14"),1,1,0)
        if F["mo"]<.07:tap(c,[(12+F["turn"]*7,86),(30+F["turn"]*7,92),(48+F["turn"]*7,85)],7,hx("c9584e"),.8)
    if P.get("must") and layer==1:
        m=P["must"];X=31+F["turn"]*7;up=5*F["smile"];q=P.get("mw",1);mass(c,[lambda c:lock(c,X,60,X-16*q,56,X-40*q,74-up*2,20),lambda c:lock(c,X+1,60,X+16*q,55,X+38*q,68-up*2,18)],m,dkn(m,.36),mx.LW*.85)
    if P.get("glass") and layer==1:
        for x,w in((-15,1),(60,.76)):x+=F["turn"]*3.5;c.new_path();E(c,x,1,33*w,31);c.set_source_rgba(.8,.92,1,.16);c.fill_preserve();c.set_source_rgb(*hx("2e2422"));c.set_line_width(5);c.stroke()
        tap(c,[(17,-2),(24,-6),(33,-2)],5,hx("2e2422"),1,1,1);tap(c,[(-48,0),(-66,-4),(-82,2)],5,hx("2e2422"),1,1,1)
# ---------------------------------------------------------------- the whole person
def person(c,pos,s,P,t,F=None,fl=1,walk=0,la=None,ra=None,lh="fist",rh="fist",lean=0,sq=1,seed=1,shad=1,half=0,held=None,air=0,head=0,blink=True,lr=None,rr_=None,nolegs=0,sit=0):
    """pos = (x, ground y) or a function of time; fl=-1 faces left; la/ra are hand targets in body units"""
    p=pos(t) if callable(pos) else pos;a,b=lag(pos,t) if callable(pos) else (0,0);a=a/s*.7*fl;b=b/s*.5;F=dict(F or ex("calm"));P=dict(P,noneck=1)
    if blink and (t*.83+seed*1.37)%2.9<.11:F["lid"]=1
    a+=3*sin(t*1.9+seed);LWs(s);x,g=p;c.save();c.rectangle(x-560*s,g-1120*s,1120*s,1240*s);c.clip()
    if shad and not nolegs:soft(c,x,shad if shad>1 else g+8*s,190*s,30*s,(.12,.07,.16),.55)
    c.translate(x,g);c.scale(fl*s/math.sqrt(sq),s*sq);c.translate(0,-800);ph=t*9+seed
    if walk:c.translate(0,-abs(sin(ph))*12*abs(walk))
    if sit:
        P["hem"]=520;P["hip"]=560
        for k in(-1,1):
            sk0=P.get("leg",P["skin"]);bc=P.get("boot",hx("7e5438"));limb(c,[(k*76,560),(k*80,660),(k*78,740)],60,sk0,lin(sk0),shc(sk0),46);obj(c,lambda:(path(c,[(k*78-34,726),(k*78-20,714,k*78+20,714,k*78+34,726),(k*78+48,756,k*78+40,776,k*78+4,776),(k*78-40,776,k*78-48,756,k*78-34,726)]),c.close_path()),bc,lin(bc),mx.LW)
            if P.get("sandal"):[tap(c,[(k*78-28,690+q*17),(k*78,695+q*17),(k*78+28,690+q*17)],6,hx("7a4a28"),1,1,1) for q in range(-2,4)]
    elif not nolegs:legs(c,P,walk,ph,a,air)
    c.translate(0,440);c.rotate(lean);c.translate(0,-440);br=2.2*sin(t*2.1+seed);sw=sin(ph)*walk
    if sit:la=la or (-92,494);ra=ra or (92,494)
    la=la or (-158-sw*40,496-abs(sw)*10);ra=ra or (152+sw*40,500-abs(sw)*10)
    if P.get("cape"):cc=P["cape"];obj(c,lambda:(path(c,[(-96,170),(-190,260,-210+a,480,-214+a,640+b),(-60+a,680+b,70+a,680+b,214+a,640+b),(206,480,180,260,96,170)]),c.close_path()),cc,lin(cc),mx.LW)
    sk_=P['skin'];nk=mix(sk_,(.70,.32,.34),.36);h1=arm(c,-1,la,lh,P,lr);obj(c,lambda:(path(c,[(-44,80),(-42,120,-46,150,-60,200),(-10,214,40,212,66,196),(52,150,48,120,50,84)]),c.close_path()),nk,dkn(sk_,.36),mx.LW);hand(c,*h1,P.get("glove",P["skin"]),.95,-1 if lh=="open" else 1);torso(c,P,a,b)
    if sit:cc=P["leg"] if P.get("trous") else P["col"];obj(c,lambda:(path(c,[(-124,436),(-146,480,-156,540,-150,606),(-116,626,-62,622,-30,604),(-10,592,10,592,30,604),(62,622,118,626,152,606),(158,540,148,480,122,436)]),c.close_path()),cc,lin(cc),mx.LW,lambda:(soft(c,-160,590,90,120,shc(cc,.6),.95),soft(c,-2,600,40,110,shc(cc,.6),.9),soft(c,-74,548,36,30,lic(cc,.4),.6),soft(c,86,548,38,30,lic(cc,.45),.7),folds(c,[[(-120,460),(-134,540),(-124,618)],[(-44,470),(-40,540),(-52,618)],[(46,470),(44,540),(56,618)],[(118,460),(136,540),(126,618)]],cc,8)))
    h2=None
    if P.get("mantle"):
        h2=arm(c,1,ra,rh,P,rr_);m=P["mantle"];obj(c,lambda:(path(c,[(-92,128),(-154,152,-190,196,-202,258),(-208+a*.3,290,-210+a*.5,312,-210+a*.6,334+b*.4),(-150+a*.6,366+b*.7,-80+a*.6,374+b*.7,-8+a*.6,372+b*.7),(70+a*.6,372+b*.7,136+a*.6,350+b*.5,182+a*.6,312+b*.4),(182,262,178,206,150,170),(140,150,120,136,96,124)]),c.close_path()),m,lin(m),mx.LW,lambda:(c.new_path(),path(c,[(-300,500),(-300,100),(-130,130),(-158,200,-150,300,-132+a*.6,500)]),c.close_path(),c.set_source_rgb(*shc(m)),c.fill(),folds(c,[[(-92,204),(-104,290),(-94+a*.6,372)],[(-16,226),(-26,300),(-18+a*.6,374)],[(74,214),(88,290),(80+a*.6,368)]],m,14),soft(c,150,270,50,90,lic(m,.4),.85)))
    h2=h2 or arm(c,1,ra,rh,P,rr_)
    c.save();c.translate(a*.12,br+b*.12);c.translate(0,150);c.rotate(head+a*.0016);c.translate(0,-150);hat(c,P,a,b,0);face(c,P,F["sho"],F["smile"],F["mo"],F["lid"],F["look"],F["brow"],F["frown"],F["turn"],seed)
    if P.get("fr"):fringe(c,P,P.get("frk",1 if P.get("hat")=="hood" else 0))
    extras(c,P,F,1);hat(c,P,a,b,1);c.restore();c.save();c.translate(0,br*.5);hat(c,P,a,b,2);c.restore()
    if held:held(c,h2[0],h2[1],a,b)
    hand(c,*h2,P.get("glove",P["skin"]),.95,-1 if rh=="open" else 1);r_=c.user_to_device(h2[0],h2[1]);c.restore();mx.LW=3.4;return r_
# ---------------------------------------------------------------- painted backgrounds
def surf(w=W,h=H):s=C.ImageSurface(C.FORMAT_RGB24,int(w),int(h));return s,C.Context(s)
def tosurf(a):h,w=a.shape[:2];return C.ImageSurface.create_for_data(bytearray(np.dstack([a,np.full((h,w),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,w,h)
M_=80
def paint(fn,key,jag=1.6,over=None,ms=10):
    """draw fn once, make it look like watercolour, keep it on disk"""
    p=f"/tmp/bg_{key}.png"
    if not os.path.exists(p):
        s,c=surf(W+2*M_,H+2*M_);c.translate(M_,M_);fn(c);s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(H+2*M_,W+2*M_,4)[:,:,:3].copy()
        for _ in range(2):a=cv2.pyrMeanShiftFiltering(a,ms,17)
        rg=np.random.default_rng(4);h,w=a.shape[:2];nz=lambda k:(lambda v:v/v.std())(cv2.GaussianBlur(rg.normal(size=(h,w)).astype(np.float32),(0,0),k));gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));a=cv2.remap(a,gx+nz(15)*jag,gy+nz(15)*jag,1,borderMode=1);a=np.clip(a*(1+.026*nz(22)+.030*nz(80))[...,None],0,255).astype(np.uint8)
        if over:s=tosurf(a);c=C.Context(s);c.translate(M_,M_);over(c);s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4)[:,:,:3].copy()
        cv2.imwrite(p+f".{os.getpid()}.png",a);os.replace(p+f".{os.getpid()}.png",p)
    return tosurf(cv2.imread(p))
def pt(c,s,dx=0,dy=0):c.set_source_surface(s,-M_+dx,-M_+dy);c.paint()
def grad(c,st,rect,vert=1):
    x,y,w,h=rect;g=C.LinearGradient(x,y,x if vert else x+w,y+h if vert else y);[g.add_color_stop_rgb(p,*(hx(k) if isinstance(k,str) else k)) for p,k in st];c.set_source(g);c.rectangle(x,y,w,h);c.fill()
def fillp(c,P,col,a=1):c.new_path();path(c,P);c.close_path();c.set_source_rgba(*col,a);c.fill()
def wood(c,x,y,w,h,col,v=0,n=4,seed=1):
    q=random.Random(seed);dk=shc(col,.55);c.rectangle(x,y,w,h);c.set_source_rgb(*col);c.fill();c.rectangle(x+(w*.62 if v else 0),y+(0 if v else h*.62),w*(.38 if v else 1),h*(1 if v else .38));c.set_source_rgba(*dk,.55);c.fill()
    for k in range(n):
        if v:a=x+6+k*(w-12)/max(1,n-1);tap(c,[(a,y),(a+q.uniform(-4,4),y+h*.5),(a,y+h)],3.6,dk,.55,1,1)
        else:a=y+6+k*(h-12)/max(1,n-1);tap(c,[(x,a),(x+w*.5,a+q.uniform(-4,4)),(x+w,a)],3.6,dk,.55,1,1)
def window(c,x,y,w,h,sky=("2f4f9a","7ba4e0","c4d6f0"),moon=1,fr=hx("a06c46"),seed=1):
    q=random.Random(seed);wood(c,x-28,y-28,w+56,28,fr);wood(c,x-34,y+h,w+68,30,fr);wood(c,x-28,y-28,28,h+56,fr,1);wood(c,x+w,y-28,28,h+56,fr,1);grad(c,[(0,sky[0]),(.7,sky[1]),(1,sky[2])],(x,y,w,h));c.save();c.rectangle(x,y,w,h);c.clip();[soft(c,x+w*a,y+h*b,w*.4,h*.16,(.94,.96,1),.55) for a,b in((.2,.76),(.55,.86),(.9,.8))]
    if moon:soft(c,x+w*.7,y+h*.32,w*.4,w*.4,(1,.98,.86),.7);c.new_path();E(c,x+w*.7,y+h*.32,w*.135,w*.135);c.set_source_rgb(*hx("fffbe2"));c.fill();[(c.new_path(),c.arc(x+q.random()*w,y+q.random()*h*.6,2+q.random()*2,0,2*pi),c.set_source_rgba(1,1,.92,.9),c.fill()) for _ in range(12)]
    c.restore();wood(c,x+w/2-7,y,14,h,fr,1,2);wood(c,x,y+h/2-7,w,14,fr,0,2)
def planks(c,cols,fl,seed=6,w=142):
    q=random.Random(seed);dk=shc(cols[0],.65)
    for i in range(-1,int(1300/w)+1):
        x=i*w-100;col=[v+q.uniform(-.04,.04) for v in q.choice(cols)];c.set_source_rgb(*col);c.rectangle(x,-100,w+1,fl+120);c.fill();tap(c,[(x,-100),(x+3,fl*.5),(x+1,fl)],8,dk,.7,1,1);tap(c,[(x+8,-100),(x+11,fl*.5),(x+8,fl)],4,lic(col,.4),.5,1,1)
        for _ in range(7):a=x+20+q.random()*(w-40);y=q.random()*fl;l=60+q.random()*170;tap(c,[(a,y),(a+q.uniform(-6,6),y+l*.5),(a,y+l)],4.5,dk,.36)
        for _ in range(3):soft(c,x+q.random()*w,q.random()*fl,60+q.random()*80,120+q.random()*160,q.choice([shc(col,.35),lic(col,.3)]),.35)
def floor(c,fl,col,seed=3,tiles=0):
    q=random.Random(seed);dk=shc(col,.6);grad(c,[(0,lic(col,.12)),(1,shc(col,.35))],(-100,fl,1300,1100));tap(c,[(-100,fl),(500,fl+3),(1200,fl)],10,dk,.8,1,1)
    for i in range(-5,17):tap(c,[(540+(i*96-540),fl+2),(540+(i*96-540)*2.3,2120)],6,dk,.45,1,1)
    if tiles:
        for i in range(8):a=fl+i*(i+6)*9;tap(c,[(-100,a),(500,a+3),(1200,a)],6,dk,.45,1,1)
    for _ in range(26):soft(c,q.random()*1300-100,fl+20+q.random()*600,120,36,q.choice([lic(col,.35),shc(col,.35)]),.4)
def straw(c,y0,n=240,seed=3):
    q=random.Random(seed)
    for _ in range(n):
        y=y0+q.random()**.8*(2000-y0);x=-90+q.random()*1260;k=.6+1.3*(y-y0)/600;an_=q.uniform(-.5,.5);l=q.uniform(20,54)*k
        for d,col,al in((4,hx("6a4a36"),.5),(0,q.choice([hx("f0d294"),hx("dcb672"),hx("c99c58")]),.95)):tap(c,[(x,y+d),(x+l*.5*cos(an_),y+d+l*.25*sin(an_)-3),(x+l*cos(an_),y+d+l*.45*sin(an_))],6*k,col,al)
def cloud(c,x,y,s,col=(1,1,1),sd=hx("b8c8e4")):
    q=random.Random(int(x*7+y));P=[(x+(i-3)*s*.30,y-abs(sin(i*1.7+x))*s*.16,s*(.20+.16*sin((i+.5)/7*pi))) for i in range(7)]
    for a,b,k in P:c.new_path();E(c,a,b+k*.32,k*1.1,k*.8);c.set_source_rgb(*sd);c.fill()
    for a,b,k in P:c.new_path();E(c,a,b-k*.05,k,k*.78);c.set_source_rgb(*col);c.fill()
# ---------------------------------------------------------------- flame, snow, speech
def flame(c,x,y,s,t):
    k=1+.08*sin(t*17)+.07*sin(t*29+1);tx=x+sin(t*11)*5*s
    for r,col in((1,(1,.48,.10)),(.72,(1,.76,.24)),(.42,(1,.98,.80))):c.new_path();path(c,[(x,y+4),(x-34*s*r,y-4*s,x-26*s*r,y-50*s*r,tx,y-108*s*k*(.45+.55*r)),(x+26*s*r,y-50*s*r,x+34*s*r,y-4*s,x,y+4)]);c.set_source_rgba(*col,.96);c.fill()
sn=random.Random(9);SNF=[(sn.random()*W,sn.random()*H,sn.random()**1.6*.9+.35,sn.random()*6) for _ in range(120)]
def snow(c,t,a=.9):
    for x,y,v,p in SNF:c.new_path();c.arc((x+sin(t*1.1+p)*26*v+t*22*v)%(W+20)-10,(y+t*120*v)%(H+20)-10,1.6+5.6*v*v,0,2*pi);c.set_source_rgba(1,1,1,a*(.55+.4*v));c.fill()
def bubble(c,x,y,w,h,tx,ty,lines,z=70,col=hx("5a2a2a"),k=1):
    if k<=0:return
    k=bk(k);c.save();c.translate(tx,ty);c.scale(k,k);c.translate(-tx,-ty);bx=max(x-w*.36,min(x+w*.36,tx))
    def p():
        q=46;c.new_sub_path();c.arc(x+w/2-q,y-h/2+q,q,-pi/2,0);c.arc(x+w/2-q,y+h/2-q,q,0,pi/2);c.line_to(bx+34,y+h/2) if ty>y else None;c.line_to(tx,ty) if ty>y else None;c.line_to(bx-34,y+h/2) if ty>y else None;c.arc(x-w/2+q,y+h/2-q,q,pi/2,pi);c.arc(x-w/2+q,y-h/2+q,q,pi,1.5*pi);c.close_path()
    obj(c,p,hx("fffaf0"),hx("33242a"),6);n=len(lines);c.select_font_face("Lilita One")
    for i,l in enumerate(lines):
        zz=z;c.set_font_size(zz);e=c.text_extents(l)
        if e[2]>w-60:zz*=(w-60)/e[2];c.set_font_size(zz);e=c.text_extents(l)
        c.move_to(x-e[2]/2-e[0],y+(i-(n-1)/2)*z*1.12+zz*.35);c.set_source_rgb(*col);c.show_text(l)
    c.restore()
# ---------------------------------------------------------------- engine
class V:pass
G=V();TX=[]
def setup(txts,fix=()):
    G.M=json.load(open("vo.json"));G.TXT=txts;G.END=G.M[-1]["e"]+1.0
    for i,a,b,n in fix:
        w_=G.M[i]["w"]
        for k in range(len(w_)-1):
            if w_[k][0]==a and w_[k+1][0]==b:w_[k:k+2]=[[n,w_[k][1]]];break
    G.CH=[]
    for m,T in zip(G.M,txts):
        ws=T.split();assert len(ws)==len(m["w"]),(T,m["w"]);q=[]
        for i,(a,(_,ts)) in enumerate(zip(ws,m["w"])):
            q.append((a.upper(),ts));last=i+1==len(ws);n=len(" ".join(x for x,_ in q))
            if last or a[-1] in ".?!:" or a[-1]=="," and n>7 or n+1+len(ws[i+1])>(26 if i+2==len(ws) else 19):G.CH.append([q[0][1],m["e"]+.25 if last else m["w"][i+1][1],q]);q=[]
def w(i,word,n=0):
    r_=[t for a,t in G.M[i]["w"] if a.startswith(word)];return r_[n] if len(r_)>n else G.M[i]["s"]+1.5
def Lb(s,x,y,z,t,t0,col=CR,t1=99,rot=0):
    if t0<t<t1:TX.append((s,x,y,z,t,t0,col,rot))
def words(c,q,t,y=1500):
    c.select_font_face("Lilita One");z=88;c.set_font_size(z);s=" ".join(a for a,_ in q);tw=c.text_extents(s)[4]+.09*z*(len(q)-1)
    if tw>960:z*=960/tw;tw=960
    c.set_font_size(z);x=W/2-tw/2;sp_=c.text_extents(" ")[4]+.09*z
    for j,(a,ts) in enumerate(q):
        on=ts-.05<=t and (j+1==len(q) or t<q[j+1][1]-.05);c.select_font_face("Lilita One");c.set_font_size(z);wd=c.text_extents(a)[4];txt(c,a,x+wd/2,y,z,YL if on else (1,1,1),k=1+(.05*(1-cl((t-ts)/.18)) if on else 0));x+=wd+sp_
Q=4;yy,xx=np.mgrid[0:H//Q,0:W//Q].astype(np.float32)*Q;VIG=np.clip(((xx/W-.5)**2*1.7+(yy/H-.48)**2*2.0)-.10,0,1)
def LT(amb=(1,1,1),lamps=(),vig=.28,glow=()):return dict(amb=amb,lamps=lamps,vig=vig,glow=glow)
sf=C.ImageSurface(C.FORMAT_RGB24,W,H);cx=C.Context(sf)
def arr(s):return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
SH=[];scene=None
def frame(t):
    i=sum(t>=k for k in SH)-1;u=t-SH[i];d=(SH+[G.END])[i+1]-SH[i];TX.clear();pz=(.06*(1-ez(u/.22)) if i else 0);z=1.01+.045*u/d+pz;c=cx
    c.identity_matrix();c.reset_clip() if hasattr(c,"reset_clip") else None;c.save();c.translate(W/2,960);c.scale(z,z);c.translate(-W/2,-960);D=scene(c,i,t);c.restore();sf.flush()
    m=np.empty(yy.shape+(3,),np.float32);am=D["amb"];m[...,0]=am[2];m[...,1]=am[1];m[...,2]=am[0];hl=None
    for j,(x,y,R,col,g) in enumerate(D["lamps"]):
        x=(x-W/2)*z+W/2;y=(y-960)*z+960;fl=1+.025*sin(t*11+j)+.025*sin(t*23+j)+.012*sin(t*37);d_=np.sqrt((xx-x)**2+(yy-y)**2);k=fl*np.exp(-(d_/R)**1.6);m[...,0]+=k*col[2];m[...,1]+=k*col[1];m[...,2]+=k*col[0]
        if g:h=fl*np.exp(-(d_/(R*.34))**1.3)*g;hl=(0 if hl is None else hl)+np.dstack([h*8,h*30,h*56])
    m*=(1-D["vig"]*VIG)[...,None];a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),cv2.resize((np.clip(m,0,1.5)*165).astype(np.uint8),(W,H),interpolation=1),scale=1/165.);b=cv2.multiply(b,PAPER,scale=1/200.)
    if hl is not None:b=cv2.add(b,cv2.resize(np.clip(hl,0,255).astype(np.uint8),(W,H),interpolation=1))
    a[:,:,:3]=b;sf.mark_dirty();c.identity_matrix()
    for s,x,y,zz,tt,t0,col,rot in TX:
        if callable(s):c.save();s(c,tt);c.restore();continue
        c.save();c.translate(x,y);c.rotate(rot);k=bk((tt-t0)/.3) if t0>=0 else 1;txt(c,s,0,0,zz,col,1,k);c.restore()
    for a0,b0,q in G.CH:
        if a0-.06<=t<b0-.06:words(c,q,t);break
    sf.flush();return arr(sf)[:,:,:3].copy()
def main(sc,sh):
    global scene;scene=sc;SH[:]=sh;N=int(G.END*30)
    if sys.argv[1]=="s":
        T=[float(x) for x in sys.argv[2:]] or [0]+[SH[i]+((SH+[G.END])[i+1]-SH[i])*.8 for i in range(len(SH))];r_=[cv2.resize(frame(t),(330,587),interpolation=3) for t in T]
        while len(r_)%7:r_.append(r_[0]*0)
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r_[j:j+7]) for j in range(0,len(r_),7)]),[1,90]);print(round(G.END,2),N,[round(x,1) for x in SH])
    elif sys.argv[1]=="b":cv2.imwrite("bg.jpg",np.hstack([cv2.resize(frame(float(x)),(720,1280),interpolation=3) for x in sys.argv[2:]]),[1,92])
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4];p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p tmp_{o}",shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cv2.cvtColor(frame(i/30),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename("tmp_"+o,o)
# ---------------------------------------------------------------- cast
S1,S2,S3,S4=hx("f7cda4"),hx("efbb92"),hx("fbd8b8"),hx("e2a878")
MAN=dict(HERO,top="tunic",col=hx("c2573c"),hat="hood",hcol=hx("4a80c4"),mantle=hx("4a80c4"))
def folk(skin,hair,col,**k):return {**dict(skin=skin,hair=hair,iris=hx("6a7a4a"),top="tunic",col=col,ear=1,bcol=dkn(hair,.7)),**k}
