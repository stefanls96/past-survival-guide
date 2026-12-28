import sys,math,random,subprocess,cv2,numpy as np,cairocffi as C,film as f,r,ch,an
from film import hx,glow,txt,cl,ez,bk
from ch import path,smooth,tap,soft,lock,mass,obj,mix,dkn
from r import kf,sim,A,sp,T1,T2,J0,J1,J2,PAT,END,N
W,H=1080,1920;f.W,f.H=W,H;pi=math.pi;sin=math.sin;cos=math.cos
LW=3.4;SC=1.10;HX,HY=228,800
# ------------------------------- acting
def root(t):
    x=kf(t,[(-.4,60),(.80,HX,"out"),(2.36,HX),(J1,HX+16),(J2,HX-34,"out"),(3.4,HX-38)])
    y=kf(t,[(J0,0),(J1,18),((J1+J2)/2,-92,"out"),(J2,0,"in")]);w=cl((.8-t)/.35);y-=abs(sin((t+.4)*8.2))*11*w
    return x,HY+y
sq=lambda t:kf(t,[(J0,1),(J1,.93),(J1+.09,1.06,"out"),(J2-.03,1.02),(J2+.05,.90,"out"),(J2+.2,1.03),(J2+.34,1)])+.006*sin(t*3)
lean=lambda t:kf(t,[(0,.05),(.8,0),(1.0,.02),(2.3,.05),(J1,.08),(J1+.12,-.13,"out"),(J2,-.08),(J2+.25,-.03),(3.9,-.045)])
hand=lambda t:(kf(t,[(0,218),(.72,218),(.86,206),(1.18,232,"bk"),(J0,232),(J1,210),(J1+.15,256,"out"),(J2,216),(J2+.22,232)]),kf(t,[(0,372),(.72,372),(.86,388),(1.18,338,"bk"),(J0,338),(J1,344),(J1+.15,236,"out"),(J2,338),(J2+.22,310)]))
TIP=sim(A(root,.42),140,8);HEM=sim(A(root,.30),200,11);HEAD=sim(A(root,.10),260,15);FLM=sim(A(lambda t:tuple(np.array(root(t))+np.array(hand(t))*SC),.30),260,20)
pop1=lambda t:kf(t,[(T1-.14,0),(T1-.03,-.14),(T1+.18,1,"bk"),(9,1)]);pop2=lambda t:kf(t,[(T2-.14,0),(T2-.03,-.14),(T2+.18,1,"bk"),(9,1)])
C1=sim(A(lambda t:(0,-150*pop1(t)),.6),150,8);C2=sim(A(lambda t:(0,-150*pop2(t)),.6),150,8)
blink=lambda t,T:max([max(0,1-abs(t-b)/.07) for b in T]+[0])
# ------------------------------- the face, one drawing with sliders
def face(c,P,sho=0,smile=0,mo=0,lid=0,look=(0,0),brow=0,frown=0,turn=0,seed=1):
    sk=P["skin"];shd=mix(sk,(.70,.32,.34),.36);ln=hx("5a3226");hair=P["hair"];hd=mix(hair,(.16,.08,.14),.45);j=12*mo*(1 if sho>.3 else .35);w_=P.get("w",1);tx=turn*7
    F=[(-80*w_,-60),(-87*w_,-10,-85*w_,30,-77*w_,56),(-66*w_,92,-30,P.get("chin",122)+j,12,P.get("chin",122)+j),(38,P.get("chin",122)+2+j,58,114+j,70*w_,90),(81*w_,70,90*w_,50,88*w_,31),(86*w_,16,80*w_,8,81*w_,-8),(83*w_,-26,88*w_,-40,79*w_,-76),(50,-131,-50,-131,-80*w_,-60)]
    if not P.get('noneck'):obj(c,lambda:(path(c,[(-50,80),(-46,120,-52,150,-74,190),(-20,216,50,212,82,186),(62,150,56,120,58,84)]),c.close_path()),shd,ln,LW)
    if P.get("ear"):obj(c,lambda:(c.save(),c.translate(-80*w_,16),c.scale(17,25),c.new_sub_path(),c.arc(0,0,1,0,2*pi),c.restore()),mix(sk,shd,.5),ln,LW);tap(c,[(-86*w_,6),(-77*w_,14),(-84*w_,28)],3,ln,.7)
    def sh():
        c.new_path();path(c,[(-120,160),(-120,-150),(-52,-150),(-66,-60,-64,50,-34,160)]);c.close_path();c.set_source_rgb(*shd);c.fill()
        soft(c,0,-112,120,56,shd,.9);soft(c,66+tx,42,26,18,(.95,.40,.32),.5);soft(c,-24+tx,48,31,20,(.95,.40,.32),.5);soft(c,64,14,24,30,(1,.93,.76),.5)
        if P.get("freck"):[(c.new_path(),c.arc(x+tx,y,2.6,0,2*pi),c.set_source_rgba(.62,.30,.16,.7),c.fill()) for x,y in((-34,40),(-22,47),(-10,40),(-27,54),(58,38),(68,45),(75,36))]
    obj(c,lambda:(path(c,F),c.close_path()),sk,ln,LW,sh);c.save();c.translate(tx,0)
    bc=P.get("beard")
    if bc:
        bd=mix(bc,(.18,.08,.12),.45);bl=mix(bc,(1,.78,.5),.36);lg=P.get("long",0)
        B=[lambda c:(path(c,[(-85*w_-tx,2),(-92*w_-tx,44,-88*w_,76,-66,106+j),(-44,132+j+lg*30,-14,142+j+lg*40,14,142+j+lg*40),(44,142+j+lg*40,66,126+j+lg*20,80*w_,100),(92*w_-tx,80,95*w_-tx,62,92*w_-tx,40),(84,58,76,62,66,62),(56,56,40,56,32,62),(18,56,-6,58,-22,68),(-48,68,-66,50,-72*w_-tx,10)]),c.close_path())]
        for i in range(8):
            u=i/7;a=pi*(1.02-u);x=6+cos(a)*78*w_;y=70+j+sin(a)*(64+lg*38);k=(20+lg*8)*(.7+.6*sin(pi*u));B.append((lambda x,y,a,k:lambda c:lock(c,x-cos(a)*18,y-sin(a)*18,x+cos(a)*k*.4,y+sin(a)*k*.4,x+cos(a)*k*.8+4,y+sin(a)*k+4,36))(x,y,a,k))
        def bsh(c):
            c.new_path();path(c,[(-130,240),(-130,-10),(-68,-10),(-68,60,-52,120,-14,250)]);c.set_source_rgb(*bd);c.fill();soft(c,72,96,34,52,bl,.75)
            for i in range(9):q=(i+.5)/9;a=pi*(1-q);v=1+lg*.4;tap(c,[(8+cos(a)*50,74+j+sin(a)*32),(11+cos(a)*68,74+j+sin(a)*54*v),(10+cos(a)*78,74+j+sin(a)*74*v)],4.6,bd if i%3 else bl,.8)
        mass(c,B,bc,dkn(bc,.36),LW,bsh)
    mx=31
    if mo>.07:
        ww=18+13*smile;top=77-4*smile
        def m():path(c,[(mx-ww,top+3),(mx-ww*.5,top+(10 if smile>.4 else -9),mx+ww*.4,top+(10 if smile>.4 else -9),mx+ww*.96,top-6*smile),(mx+ww*1.08,top+32*mo,mx+ww*.62,top+16+37*mo,mx-1,top+16+37*mo),(mx-ww*.66,top+16+37*mo,mx-ww*1.12,top+30*mo,mx-ww,top+3)]);c.close_path()
        def ms():
            c.save();c.translate(mx-1,top+20+36*mo);c.scale(ww*.8,13);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(*hx("de7a70"));c.fill();c.new_path();td=17*(.15+.85*smile);path(c,[(mx-ww-4,top-14),(mx+ww+4,top-16),(mx+ww+2,top-2+4*smile)]);c.curve_to(mx+ww*.4,top+td,mx-ww*.5,top+td,mx-ww-2,top-2+11*smile);c.close_path();c.set_source_rgb(1,.98,.92);c.fill()
            if P.get("gap"):c.rectangle(mx+1,top,7,17);c.set_source_rgb(*hx("6b1f22"));c.fill()
        obj(c,m,hx("6b1f22"),ln,LW,ms)
        if smile>.4:tap(c,[(mx-ww-7,top-5),(mx-ww-1,top+3),(mx-ww+3,top+9)],4,ln)
    else:tap(c,[(mx-21,82-3*smile),(mx-4,88),(mx+12,86),(mx+25,79-4*smile)],4.8,ln,1,.2,.2)
    if bc:
        up=5*smile;ML=[lambda c:lock(c,mx,62,mx-20,58,mx-48,82-up*2,23),lambda c:lock(c,mx+1,62,mx+20,57,mx+44,75-up*2,20)];mass(c,ML,bc,dkn(bc,.36),LW*.85,lambda c:[tap(c,Q,3.8,bd,.8) for Q in([(mx-6,65),(mx-22,67),(mx-38,79)],[(mx+8,65),(mx+22,65),(mx+34,73)])])
    # nose: always the ordinary one; the round ball ("bulb") looked like a clown nose
    c.save();c.translate(-6+tx*.6,2)
    if 0:obj(c,lambda:(c.save(),c.translate(46,38),c.scale(22,17),c.new_sub_path(),c.arc(0,0,1,0,2*pi),c.restore()),mix(sk,(.95,.42,.34),.34),ln,LW,lambda:(soft(c,36,46,18,14,shd,.8),soft(c,53,32,7,6,(1,1,.95),.8)))
    else:
        c.new_path();path(c,[(50,14),(57,24,64,32,63,39),(61,49,50,51,42,49)]);c.set_source_rgb(*mix(sk,shd,.25));c.fill_preserve();c.set_source_rgb(*ln);c.set_line_width(3.6);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();tap(c,[(30,46),(35,49),(41,47)],3.6,ln,.85);soft(c,54,37,6,7,(1,1,.95),.6)
    c.restore()
    for x,w,s in((-15,1,-1),(60,.76,1)):
        x+=tx*.5;c.save();c.translate(x,0);c.scale(w*P.get("es",1),P.get("es",1));h=(22+15*sho)*(1-.30*smile);rx=23.5+1.5*sho;soft(c,0,-8,33,28,shd,.35);L=cl(lid)
        if L>.8 or P.get("happy",0)*smile>.6:
            tap(c,[(-rx,6 if P.get("happy") else 0),(-9,-9 if P.get("happy") else 9),(9,-9 if P.get("happy") else 9),(rx,5 if P.get("happy") else 0)],7,hx("3a1c14"),1,.35,.45)
        else:
            k=1-L*.8
            def ep():path(c,[(-rx,4),(-rx+5,-h*1.10*k,rx-10,-h*1.32*k,rx,-2),(rx-1,h*.72,-rx*.4,h*1.02,-rx,4)]);c.close_path()
            c.new_path();ep();c.set_source_rgb(1,.99,.95);c.fill();c.save();c.new_path();ep();c.clip();ir=14.8-4.4*sho;ix=5+look[0]*6;iy=-1+look[1]*5;g=C.LinearGradient(0,iy-ir,0,iy+ir);g.add_color_stop_rgb(0,*dkn(P["iris"],.38));g.add_color_stop_rgb(.55,*P["iris"]);g.add_color_stop_rgb(1,*mix(P["iris"],(1,1,1),.42));c.set_source(g);c.save();c.translate(ix,iy);c.scale(ir*.95,ir*1.08);c.arc(0,0,1,0,2*pi);c.restore();c.fill();c.set_source_rgb(.09,.05,.07);c.save();c.translate(ix,iy);c.scale(ir*.5,ir*.6);c.arc(0,0,1,0,2*pi);c.restore();c.fill();c.set_source_rgb(1,1,1);c.arc(ix+5,iy-5.5,4.2,0,2*pi);c.fill();c.arc(ix-5,iy+6,1.9,0,2*pi);c.fill()
            g=C.LinearGradient(0,-h*k,0,-1);g.add_color_stop_rgba(0,.42,.20,.26,.5);g.add_color_stop_rgba(1,.42,.20,.26,0);c.set_source(g);c.paint();c.restore()
            tap(c,[(-rx-4,7),(-rx+4,-h*.56*k),(-1,-h*.99*k),(rx-7,-h*.70*k),(rx+3,-1)],7.4,hx("3a1c14"),1,.25,.5);tap(c,[(-10,h*.76),(3,h*.80),(15,h*.52)],2.9,ln,.8);tap(c,[(-rx+4,-h-5),(0,-h-10),(rx-5,-h-3)],2.9,ln,.6)
        c.restore();y=-41-19*sho-5*brow;q=9*s*(sho-1.5*frown);tap(c,[(x-26*w,y+9-q*.7*(1 if s<0 else 1)),(x-7*w,y-4),(x+11*w,y-6),(x+28*w,y+6+q*.7)],P.get("bw",13),P.get("bcol",dkn(hair,.68)),1,.18 if s<0 else .4,.4 if s<0 else .1)
    c.restore()
    return hd
def fringe(c,P,k=1):
    hair=P["hair"];hd=mix(hair,(.16,.08,.14),.45);hl=mix(hair,(1,.8,.52),.38);L=P["fr"];LL=[(lambda q:lambda c:lock(c,*q))(q) for q in L]
    if k:LL.append(lambda c:(path(c,[(-84,-74),(-60,-150,60,-160,92,-84),(60,-104),(0,-96),(-50,-96)]),c.close_path()))
    def sh(c):c.new_path();path(c,[(-120,10),(-120,-170),(120,-170),(120,-108),(40,-118,-30,-112,-58,-80),(-70,-50),(-76,10)]);c.set_source_rgb(*hd);c.fill();[tap(c,Q,6,hl,.55) for Q in([(26,-112),(-8,-98),(-38,-66)],[(66,-110),(78,-92),(78,-72)])];[tap(c,Q,3.8,hd,.9) for Q in([(36,-116),(2,-104),(-26,-70)],[(56,-116),(56,-98),(44,-76)],[(10,-118),(-44,-104),(-68,-60)])]
    mass(c,LL,hair,dkn(hair,.38),LW,sh)
FR1=[(34,-128,-10,-118,-66,-42,48),(40,-130,8,-106,-38,-54,42),(48,-130,30,-100,-8,-64,38),(56,-128,58,-104,38,-68,34),(62,-126,86,-108,82,-58,34),(20,-132,-60,-126,-84,-16,38)]
FR2=[(-40,-90,-62,-70,-74,-22,34),(-24,-92,-40,-72,-52,-44,34),(0,-92,-12,-72,-22,-50,34),(26,-92,18,-72,14,-50,34),(52,-92,52,-72,50,-48,32),(70,-90,80,-70,78,-40,28)]
HERO=dict(skin=hx("f7cda4"),hair=hx("6e4429"),beard=hx("82512f"),iris=hx("3f8fc0"),fr=FR1)
OLD=dict(skin=hx("efbb92"),hair=hx("5c4a42"),beard=hx("6a564c"),long=.55,w=1.07,iris=hx("5f8a46"),bulb=1,gap=1,ear=1,es=.92,bw=17,bcol=hx("54443c"),chin=120)
YOU=dict(skin=hx("fbd8b8"),hair=hx("c07a34"),iris=hx("9a6a34"),ear=1,freck=1,w=.93,chin=128,fr=FR2,bw=9,happy=1,bcol=hx("9a5a24"))
# ------------------------------- hero
BL=hx("4a80c4");BD=mix(BL,(.20,.16,.42),.46);BT=mix(BL,(1,.96,.86),.30);BN=hx("223258");RD=hx("c2573c");RDD=mix(RD,(.25,.08,.22),.42);RN=hx("4a1c1a")
def limb(c,P,w,col,ln,sh=None,w1=None):
    """sleeve or leg as one tapered outline"""
    w1=w1 or w;Q=[]
    for i in range(21):u=i/20;Q.append(((1-u)**2*P[0][0]+2*u*(1-u)*P[1][0]+u*u*P[2][0],(1-u)**2*P[0][1]+2*u*(1-u)*P[1][1]+u*u*P[2][1]))
    U=[];V=[]
    for i,(x,y) in enumerate(Q):a,b=Q[max(0,i-1)],Q[min(20,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;k=(w+(w1-w)*i/20)/2;U.append((x-dy/l*k,y+dx/l*k));V.append((x+dy/l*k,y-dx/l*k))
    def p():c.move_to(*U[0]);[c.line_to(*q) for q in U[1:]+V[::-1]];c.close_path()
    obj(c,p,col,ln,LW,(lambda:tap(c,[(x,y) for x,y in U[::4]],w*.62,sh,.95,1,1)) if sh else None);return Q[-1],Q[-3]
def E(c,x,y,a,b,rot=0):c.save();c.translate(x,y);c.rotate(rot);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
SKN=HERO["skin"];SKD=mix(SKN,(.70,.32,.34),.36);SL=hx("5a3226")
def fist(c,x,y,rot=0,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:path(c,[(-20,-24),(-4,-34,18,-28,22,-12),(28,8,20,30,2,32),(-18,34,-30,20,-28,2),(-28,-10,-26,-18,-20,-24)]),SKN,SL,LW,lambda:soft(c,-26,14,30,34,SKD,.95))
    for i in range(4):obj(c,lambda:E(c,13+3*sin(i*1.05),-19+i*13.5,16.5,7.6,.10),SKN,SL,LW*.85,lambda:soft(c,2,-14+i*13.5,14,8,SKD,.7))
    obj(c,lambda:E(c,4,-30,8.5,17,1.05),SKN,SL,LW*.85);c.restore()
def hero(c,t):
    x,y=root(t);hm=sp(HEM,t);tp=sp(TIP,t);hv=sp(HEAD,t);wk=cl((.8-t)/.3);ph=(t+.4)*8.2;air=cl((HY-y)/60) if t>J1 else 0;q=sq(t);hd=hand(t);a,b=hm
    c.save();c.translate(x,y+800*SC);c.scale(SC/math.sqrt(q),SC*q);c.translate(0,-800)
    for k in(-1,1):
        st=sin(ph+(k>0)*pi)*wk;fx=k*52+st*70-air*44;fy=782-max(0,cos(ph+(k>0)*pi))*26*wk-air*(40 if k>0 else 8);limb(c,[(k*50,600),(k*56+st*36+air*k*16,690),(fx,fy-16)],52,hx("7a6454"),hx("33241f"),hx("54433c"),40)
        def p():path(c,[(fx-28,fy-52),(fx+24,fy-54),(fx+24,fy-30,fx+34,fy-18,fx+66,fy-8),(fx+80,fy+2,fx+76,fy+18,fx+62,fy+18),(fx-24,fy+18),(fx-38,fy+6,fx-30,fy-26,fx-28,fy-52)]);c.close_path()
        obj(c,p,hx("7e5438"),hx("33201a"),LW,lambda:(soft(c,fx-30,fy,46,60,hx("4c2f22"),.95),tap(c,[(fx-30,fy-36),(fx,fy-32),(fx+26,fy-38)],5,hx("4c2f22"))))
    c.translate(0,420);c.rotate(lean(t));c.translate(0,-420)
    lx,ly=-166-air*70+a*.3,476-air*200+b*.4;e,_=limb(c,[(-138,250),(-190-air*30,360-air*60),(lx,ly)],76,mix(RD,RDD,.5),RN,RDD,50);fist(c,lx-2,ly+22-air*30,.15-air*.9,.95)
    def tun():path(c,[(-112,230),(-126,330,-128,400,-124,440),(-136+a*.4,520,-150+a*.8,580,-160+a,640+b*.4),(-120+a,660+b,-90+a,642+b,-60+a,654+b),(-20+a,668+b,20+a,644+b,56+a,656+b),(96+a,668+b,126+a,646+b,158+a,636+b*.4),(148+a*.8,570,134+a*.4,510,122,440),(126,390,122,310,110,230)]);c.close_path()
    def tsh():c.new_path();path(c,[(-240,720),(-240,220),(-60,220),(-72,400,-84,500,-92+a,720)]);c.close_path();c.set_source_rgb(*RDD);c.fill();[tap(c,Q,13,RDD,.8,0,1) for Q in([(-26,466),(-34+a*.5,560),(-28+a,670)],[(44,466),(58+a*.5,560),(62+a,670)],[(92,470),(108+a*.5,550),(118+a,660)])];soft(c,120,520,60,170,(1,.76,.48),.40)
    obj(c,tun,RD,RN,LW,tsh);bt=hx("6a4128")
    obj(c,lambda:(path(c,[(-128,432),(-60,456,60,456,126,430),(126,466),(60,492,-60,492,-128,468)]),c.close_path()),bt,hx("2c1812"),LW,lambda:(soft(c,-110,460,80,50,hx("3a2016"),.9),tap(c,[(-120,446),(0,468),(118,444)],3,hx("a97a4c"),.7,1,1)));obj(c,lambda:(c.rectangle(-22,442,46,46)),hx("dcaa48"),hx("4a3010"),LW,lambda:soft(c,-16,482,34,30,hx("8a5a1c"),.8));c.rectangle(-9,455,20,20);c.set_source_rgb(*bt);c.fill()
    limb(c,[(118,262),(150+air*30,424-(400-hd[1])*.10),(hd[0]-16,hd[1]+8)],72,RD,RN,RDD,52)
    def man():path(c,[(-92,128),(-154,152,-190,196,-202,258),(-208+a*.3,290,-210+a*.5,312,-210+a*.6,334+b*.4),(-150+a*.6,366+b*.7,-80+a*.6,374+b*.7,-8+a*.6,372+b*.7),(70+a*.6,372+b*.7,136+a*.6,350+b*.5,182+a*.6,312+b*.4),(182,262,178,206,150,170),(140,150,120,136,96,124)]);c.close_path()
    def msh():c.new_path();path(c,[(-300,500),(-300,100),(-130,130),(-158,200,-150,300,-132+a*.6,500)]);c.close_path();c.set_source_rgb(*BD);c.fill();[tap(c,Q,15,BD,.9,0,1) for Q in([(-92,204),(-104,290),(-94+a*.6,372)],[(-16,226),(-26,300),(-18+a*.6,374)],[(74,214),(88,290),(80+a*.6,368)],[(128,196),(150,262),(148+a*.6,340)])];soft(c,150,270,50,90,BT,.85)
    obj(c,man,BL,BN,LW+.3,msh)
    # head group: arrives a little late
    c.save();c.translate(hv[0]*.6,hv[1]*.5);c.translate(0,150);c.rotate(kf(t,[(0,.02),(1.2,0),(1.45,-.03),(T1,-.02),(T1+.12,-.06,"out"),(T2+.1,.06,"out"),(J1,.09),(J2-.1,-.09),(J2+.1,.07,"out"),(J2+.35,-.015)])+hv[0]*.002);c.translate(0,-150)
    X,Y=6+tp[0],-236+tp[1];out=[(-96,150),(-150,96,-176,20,-164,-62),(-154,-128,-112,-176,-52,-196),(-30,-206,X-14,Y+22,X,Y),(X+18,Y+14,44+tp[0]*.3,-206+tp[1]*.3,60,-190),(122,-164,152,-92,144,-14),(142,44,126,104,98,146)]
    def bh():path(c,out);c.curve_to(40,176,-44,178,-96,150);c.close_path()
    def bs():c.new_path();path(c,[(-190,180),(-190,-240),(X-20,-250),(-140,-140,-150,20,-92,170)]);c.close_path();c.set_source_rgb(*BD);c.fill();[tap(c,Q,9,BD,.9) for Q in([(X-3,Y+12),(-20,-184),(-70,-164)],[(X+12,Y+24),(40,-186),(76,-166)])]
    obj(c,bh,BL,BN,LW+.3,bs);c.new_path();path(c,[(-78,138),(-116,60,-122,-50,-84,-112),(-44,-164,56,-168,96,-104),(124,-50,116,60,84,132)]);c.close_path();c.set_source_rgb(*hx("1c1a30"));c.fill()
    s1=cl((t-T1)/.12);s2=cl((t-J0)/.14);sho=.55*s1+.45*s2;ex=kf(t,[(1.05,0),(1.3,.75),(T1-.08,.75),(T1+.02,0)])
    face(c,HERO,sho,ex,kf(t,[(T1,0),(T1+.10,.35),(J1,.35),(J1+.1,1.0,"out"),(J2+.1,.85),(3.8,.5)]),blink(t,(.55,1.62,3.5)),(kf(t,[(0,.4),(1,.5),(T1,.6),(T1+.1,.1),(T2,.1),(T2+.1,.9),(9,.8)]),kf(t,[(0,.0),(1.1,.0),(1.3,.35),(T1,.3),(T1+.1,0)])),brow=kf(t,[(1.1,0),(1.35,.8),(T1-.05,.6),(T1+.1,.3)]),turn=kf(t,[(0,.3),(T1,.6),(T1+.1,-.1),(T2+.1,.8),(J1,.9),(J2,.1),(9,.3)]));fringe(c,HERO)
    def fh():path(c,[(-104,144),(-142,60,-148,-56,-106,-124),(-60,-190,72,-196,114,-120),(146,-60,136,62,100,142),(92,150,78,148,72,138),(106,60,112,-40,84,-94),(50,-150,-38,-148,-76,-94),(-106,-44,-104,62,-72,140),(-80,152,-96,152,-104,144)]);c.close_path()
    def fs_():c.new_path();path(c,[(-160,170),(-160,-150),(-90,-150),(-126,-90,-124,60,-92,170)]);c.close_path();c.set_source_rgb(*BD);c.fill();soft(c,118,-20,30,130,BT,.95);[tap(c,Q,5,BD,.85) for Q in([(-124,-80),(-108,-76),(-96,-66)],[(60,-164),(62,-146),(56,-132)],[(126,-20),(114,-14),(104,-18)],[(116,70),(104,72),(94,66)])]
    obj(c,fh,BL,BN,LW+.3,fs_);c.restore()
    for Q,o in(([(-122,150),(-60,206),(20,220),(96,196),(128,140),(118,122),(60,158),(0,166),(-60,152),(-106,120)],0),([(-132,172),(-80,232),(10,252),(104,226),(140,168),(134,150),(92,198),(14,218),(-70,196),(-122,146)],1)):
        def cs():c.new_path();path(c,[(-160,280),(-160,110),(-70,110),(-76,200,-40,240,-20,290)]);c.close_path();c.set_source_rgb(*BD);c.fill();soft(c,104,176+o*20,46,36,BT,.9);tap(c,[(-70,176+o*24),(0,196+o*28),(80,178+o*24)],5,BD,.8)
        obj(c,lambda:smooth(c,Q),BL,BN,LW+.3,cs)
    obj(c,lambda:(c.new_sub_path(),c.arc(26,226,15,0,2*pi)),hx("dba53a"),hx("4a3010"),LW,lambda:(soft(c,20,234,14,12,hx("7a4a10"),.7),soft(c,31,220,7,7,(1,1,.85),.9)))
    # hand, holder, candle
    c.save();c.translate(*hd);c.rotate(-lean(t)*.8);sv=hx("aeb4bd");sn=hx("3a3c48")
    obj(c,lambda:(path(c,[(8,-4),(10,22,66,22,68,-4)]),c.close_path()),sv,sn,LW,lambda:soft(c,16,10,30,18,hx("6c7280"),.9));obj(c,lambda:E(c,38,-8,50,12),sv,sn,LW,lambda:soft(c,4,-4,34,12,hx("6c7280"),.9))
    obj(c,lambda:c.rectangle(24,-104,28,96),hx("fbeecb"),hx("6a5438"),LW,lambda:(soft(c,24,-40,14,70,hx("cfae82"),.9),soft(c,40,-104,30,40,(1,.98,.86),.9)));obj(c,lambda:(path(c,[(22,-102),(26,-110,50,-110,54,-102),(55,-84,48,-76,45,-90),(40,-94,34,-60,30,-88),(24,-88,22,-92,22,-102)]),c.close_path()),hx("fffaea"),hx("6a5438"),LW*.7);tap(c,[(38,-106),(39,-114),(38,-121)],5,hx("2a1614"),1,1,1)
    o=c.user_to_device(38,-116);c.restore();fist(c,hd[0]+4,hd[1]+4);c.restore();return o
# ------------------------------- strangers and bed
A0,B0,PXM,BY=(606,1.0),(984,.94),800,1000
def person(c,P,X,s,p,t,col,tail,seed,smile,look,d):
    y=878+(1-p)*168+3*sin(t*2+seed);c.save();c.translate(X,y);c.scale(-s*.92*(1-.05*(p-cl(p))*3),s*.92*(1+.08*(p-cl(p))*3));c.rotate(d*.05*sin(t*2.2+seed)*cl(p))
    sh=hx("f1e7d2");shd=mix(sh,(.42,.30,.44),.36);sn=hx("5a4a44")
    obj(c,lambda:(path(c,[(-66,132),(-140,152,-176,206,-186,340),(186,340),(176,206,140,152,72,130)]),c.close_path()),sh,sn,LW,lambda:(c.new_path(),path(c,[(-240,400),(-240,110),(-80,110),(-120,220,-110,300,-90,400)]),c.close_path(),c.set_source_rgb(*shd),c.fill(),[tap(c,Q,9,shd,.8) for Q in([(-40,190),(-46,250),(-40,330)],[(60,180),(78,240),(80,330)])]))
    obj(c,lambda:smooth(c,[(-78,140),(-30,176),(30,178),(80,138),(70,158),(30,202),(-32,200),(-84,160)]),sh,sn,LW)
    op=cl(p*1.6-.5);face(c,P,.0,smile,.42*smile,max(blink(t,(3.05+seed*.07,)),1-op),look,brow=.9*smile,seed=seed)
    if P is YOU:fringe(c,P,0)
    dk=mix(col,(.18,.08,.24),.42);ln=dkn(col,.32);lt=mix(col,(1,.95,.8),.32);x_,y_=tail[0]*-1,tail[1]
    def tl():path(c,[(-40,-146),(-110,-180+y_*.3,-168+x_*.6,-140+y_*.7,-160+x_,-52+y_),(-150+x_,-44+y_),(-138+x_,-50+y_),(-138+x_*.6,-96+y_*.6,-112+x_*.3,-112+y_*.3,-74,-104)]);c.close_path()
    obj(c,tl,mix(col,dk,.5),ln,LW,lambda:tap(c,[(-70,-140),(-126,-136+y_*.4),(-150+x_*.7,-70+y_)],12,dk,.6));obj(c,lambda:E(c,-149+x_,-36+y_,19,19),hx("f4e9d0"),sn,LW,lambda:soft(c,-158+x_,-30+y_,18,18,hx("b09a86"),.8))
    k=P.get("w",1)
    def cr():path(c,[(-92*k,-44),(-98*k,-124,-46,-160,2,-158),(58,-154,96*k,-116,92*k,-46)]);c.close_path()
    obj(c,cr,col,ln,LW,lambda:(c.new_path(),path(c,[(-140,0),(-140,-200),(-26,-200),(-66,-120),(-62,0)]),c.close_path(),c.set_source_rgb(*dk),c.fill(),[tap(c,[(a,-150+abs(a)*.2),(a*1.2,-104),(a*1.25,-56)],5,dk,.7) for a in(-30,8,46)],soft(c,70,-86,26,50,lt,.8)))
    obj(c,lambda:smooth(c,[(-97*k,-52),(-50,-74),(0,-80),(50,-76),(96*k,-54),(99*k,-32),(50,-50),(0,-54),(-50,-48),(-98*k,-26)]),lt,ln,LW,lambda:(soft(c,-92,-40,50,30,dk,.7),[tap(c,[(a,-74+abs(a)*.12),(a+3,-62),(a+1,-52+abs(a)*.06)],3.4,dk,.7) for a in range(-70,80,20)]));c.restore()
def pillow(c,x,y,s=0):
    w,h=212,150;y+=h*s*.36;h*=1-s*.36;w*=1+s*.12;p=[(x-w/2,y-h/2),(x,y-h*.60),(x+w/2,y-h/2),(x+w*.53,y),(x+w/2,y+h/2),(x,y+h*.56),(x-w/2,y+h/2),(x-w*.53,y)];sh=hx("d3bfae")
    obj(c,lambda:smooth(c,p),hx("fbf2de"),hx("6a564c"),LW,lambda:(soft(c,x+w*.42,y+h*.3,w*.5,h*.8,sh,.95),[tap(c,Q,5,sh,1) for Q in([(x-w*.44,y-h*.38),(x-w*.30,y-h*.22),(x-w*.24,y-h*.02)],[(x+w*.44,y-h*.38),(x+w*.32,y-h*.2),(x+w*.28,y)])],tap(c,[(x-w*.2,y+h*.1*s+8),(x,y+16),(x+w*.2,y+8)],8,sh,s)))
def bed(c,t,p1,p2):
    y=1032;br=3*sin(t*2);B=[(A0[0],56+br+18*(1-cl(p1)),96),(B0[0],52-br+18*(1-cl(p2)),92)];top=lambda x:y+36-sum(k*math.exp(-((x-a)/q)**2) for a,k,q in B);x0,x1=452,1180;R_=hx("b5434a");RS=mix(R_,(.22,.06,.26),.45);G_=hx("e8b878")
    X=[x0+(x1-x0)*i/40 for i in range(41)]
    def p():c.move_to(x0-10,1452);[c.line_to(x,top(x)) for x in X];c.line_to(x1,1452);c.close_path()
    def sh():
        for i in range(9):a=x0+20+i*88;tap(c,[(a,y-40),(a+4,y+120),(a+10,y+260),(a+14,y+430)],15,G_,.42,1,1)
        for q in(128,226,326):tap(c,[(x,y+q+(top(x)-y-36)*.4*(1-q/420)+5*sin(x*.02)) for x in X[::4]],15,G_,.42,1,1)
        for a,k,q in B:soft(c,a+92,y+150,96,210,RS,.75);soft(c,a-50,y+100,90,130,(1,.72,.5),.30)
        rn=random.Random(8);[tap(c,[(a,y+180+rn.random()*60),(a+rn.uniform(-10,10),y+300),(a+rn.uniform(-14,14),y+430)],13,RS,.75,0,1) for a in range(480,1090,68)];soft(c,820,y+440,460,80,RS,.7)
    obj(c,p,R_,hx("451520"),LW+.4,sh)
    def hem():
        P=[(x,top(x)-26) for x in X];c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];[c.line_to(x,top(x)+26) for x in X[::-1]];c.close_path()
    hs=hx("cdb79c");obj(c,hem,hx("fbf0d6"),hx("6a564c"),LW,lambda:(tap(c,[(x,top(x)+18) for x in X[::3]],22,hs,.8,1,1),[tap(c,[(a,top(a)-22),(a+6,top(a)-6),(a+2,top(a)+16)],5,hs,.9) for a in(520,700,760,860,915,1060)]))
    wd=hx("a8703f");obj(c,lambda:c.rectangle(440,1440,760,58),wd,hx("3c2016"),LW+.4,lambda:(c.rectangle(440,1476,760,30),c.set_source_rgb(*hx("7a4c2c")),c.fill(),[tap(c,[(440,1452+q*9),(760,1456+q*9),(1180,1450+q*9)],3,hx("6a3e26"),.6,1,1) for q in range(2)]))
def post(c,x):
    wd=hx("b27a48");obj(c,lambda:c.rectangle(x-26,690,52,830),wd,hx("3c2016"),LW+.4,lambda:(c.rectangle(x+6,680,30,860),c.set_source_rgb(*hx("7a4c2c")),c.fill(),[tap(c,[(x-26,q),(x,q+5),(x+26,q)],5,hx("5a3422"),.9,1,1) for q in(728,744,1410)]));obj(c,lambda:E(c,x,662,37,37),hx("bd8450"),hx("3c2016"),LW+.4,lambda:(soft(c,x+22,678,38,38,hx("6f4327"),.95),soft(c,x-12,650,14,12,(1,.9,.66),.7)))
RX,RY=100,100
def painted():
    """room painted once, like a watercolour behind the characters"""
    s=C.ImageSurface(C.FORMAT_RGB24,W+2*RX,H+2*RY);c=C.Context(s);c.translate(RX,RY);q=random.Random(6);c.set_source_rgb(*hx("9a7768"));c.paint();dkw=hx("5a3a38")
    for i in range(10):
        x=-120+i*142;col=[v+q.uniform(-.05,.05) for v in hx("a27c6a")];c.set_source_rgb(*col);c.rectangle(x,-100,143,1450);c.fill();tap(c,[(x,-100),(x+3,500),(x-1,1000),(x+2,1350)],9,dkw,.75,1,1);tap(c,[(x+8,-100),(x+11,500),(x+7,1350)],5,hx("c49c84"),.5,1,1)
        for _ in range(8):a=x+22+q.random()*100;y=q.random()*1300;l=60+q.random()*170;tap(c,[(a,y),(a+q.uniform(-6,6),y+l*.5),(a,y+l)],5,dkw,.38)
        for _ in range(3):soft(c,x+q.random()*140,q.random()*1300,60+q.random()*80,120+q.random()*160,q.choice([hx("7a5866"),hx("c09a7c"),hx("8a6a5a")]),.35)
    def beam(x,y,w,h,v=0):
        c.rectangle(x,y,w,h);c.set_source_rgb(*hx("a06c46"));c.fill();c.rectangle(x+(w*.62 if v else 0),y+(0 if v else h*.6),w*(.38 if v else 1),h*(1 if v else .4));c.set_source_rgba(*hx("5f3a2c"),.7);c.fill()
        for k in range(4):
            if v:a=x+8+k*(w-16)/3;tap(c,[(a,y),(a+5,y+h*.4),(a-3,y+h)],4,dkw,.5,1,1)
            else:a=y+8+k*(h-16)/3;tap(c,[(x,a),(x+w*.4,a+6),(x+w,a-2)],4,dkw,.5,1,1)
    beam(16,-100,86,1450,1);beam(-100,104,1300,96)
    c.new_path();path(c,[(100,198),(104,300,104,360,102,420),(130,420),(150,310,200,250,290,198)]);c.close_path();c.set_source_rgb(*hx("8a5a3c"));c.fill()
    x,y,w,h=640,268,250,250;beam(x-30,y-30,w+60,30);beam(x-30,y+h,w+60,30);beam(x-30,y-30,30,h+60,1);beam(x+w,y-30,30,h+60,1);g=C.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*hx("2f4f9a"));g.add_color_stop_rgb(.7,*hx("7ba4e0"));g.add_color_stop_rgb(1,*hx("c4d6f0"));c.set_source(g);c.rectangle(x,y,w,h);c.fill()
    c.save();c.rectangle(x,y,w,h);c.clip();[soft(c,x+a,y+b,r_,r_*.5,(.94,.96,1),.55) for a,b,r_ in((40,190,90),(120,214,110),(220,200,90))];soft(c,x+178,y+80,100,100,(1,.98,.86),.7);c.restore();c.new_path();E(c,x+178,y+80,34,34);c.set_source_rgb(*hx("fffbe2"));c.fill();[(c.new_path(),c.arc(x+q.random()*w,y+q.random()*150,1.8+q.random()*2,0,2*pi),c.set_source_rgba(1,1,.92,.9),c.fill()) for _ in range(12)]
    beam(x+w/2-8,y,16,h,1);beam(x,y+h/2-8,w,16)
    c.rectangle(-100,1330,1400,900);c.set_source_rgb(*hx("a47c58"));c.fill()
    for i in range(7):a=1330+i*(i+7)*11;tap(c,[(-100,a),(500,a+4),(1200,a)],8,dkw,.6,1,1)
    for i in range(-4,16):tap(c,[(540+(i*96-540),1332),(540+(i*96-540)*2.1,2100)],6,dkw,.35,1,1)
    for _ in range(26):soft(c,q.random()*1200-60,1340+q.random()*640,120,40,q.choice([hx("c89c6c"),hx("7e5a44")]),.4)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H+2*RY,W+2*RX,4)[:,:,:3].copy()
    for _ in range(2):a=cv2.pyrMeanShiftFiltering(a,10,18)
    rg=np.random.default_rng(4);h_,w_=a.shape[:2];nz=lambda k:(lambda v:v/v.std())(cv2.GaussianBlur(rg.normal(size=(h_,w_)).astype(np.float32),(0,0),k))
    gx,gy=np.meshgrid(np.arange(w_,dtype=np.float32),np.arange(h_,dtype=np.float32));a=cv2.remap(a,gx+nz(16)*1.7,gy+nz(16)*1.7,1,borderMode=1);a=np.clip(a*(1+.030*nz(22)+.035*nz(80))[...,None],0,255).astype(np.uint8)
    s=C.ImageSurface.create_for_data(bytearray(np.dstack([a,np.full((h_,w_),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,w_,h_);c=C.Context(s);c.translate(RX,RY);q=random.Random(3)
    for _ in range(300):
        yy=1500+q.random()**.8*560;xx=-90+q.random()*1260;k=.6+1.3*(yy-1400)/600;an_=q.uniform(-.5,.5);l=q.uniform(20,54)*k;tap(c,[(xx,yy+4),(xx+l*.5*cos(an_),yy+4+l*.25*sin(an_)-3),(xx+l*cos(an_),yy+4+l*.45*sin(an_))],6*k,hx("6a4a36"),.5);tap(c,[(xx,yy),(xx+l*.5*cos(an_),yy+l*.25*sin(an_)-3),(xx+l*cos(an_),yy+l*.45*sin(an_))],6*k,q.choice([hx("f0d294"),hx("dcb672"),hx("c99c58")]),.95)
    hb=hx("a8703f")
    def p():path(c,[(478,1120),(478,770),(600,752,640,664,800,656),(960,660,1010,752,1190,776),(1190,1120)]);c.close_path()
    obj(c,p,hb,hx("3c2016"),LW+.4,lambda:(soft(c,1120,900,200,260,hx("6f4327"),.7),soft(c,560,900,200,240,(1,.76,.46),.3)))
    for x_ in(528,664,800,936):obj(c,lambda:c.rectangle(x_,(800 if x_ in(528,) else 772 if x_==936 else 742),112,330),hx("93603a"),hx("4a2a1c"),LW,lambda:(soft(c,x_+110,900,50,200,hx("5f3a26"),.8),tap(c,[(x_+30,790),(x_+36,900),(x_+28,1040)],4,hx("5f3a26"),.6)))
    s.flush();return s
BG=None
def cam(t):
    z=kf(t,[(0,1.0),(1.9,1.045),(T1,1.045),(T2+.22,1.10,"bk"),(J1,1.09),(J2,1.03,"out"),(END,1.06)]);fx=kf(t,[(0,500),(1.2,560),(T1,585),(J2,545),(END,575)]);sh=0 if t<J2 else 11*math.exp(-(t-J2)*11)*sin((t-J2)*70);return z,fx,sh
def setcam(c,t):z,fx,sh=cam(t);c.translate(W/2,960+sh);c.scale(z,z);c.translate(-(W/2+(fx-540)*.35),-960)
rg=np.random.default_rng(9);nz=lambda k:(lambda v:v/v.std())(cv2.GaussianBlur(rg.normal(size=(H,W)).astype(np.float32),(0,0),k));PAPER=np.clip((1+.016*nz(.9)+.012*nz(2.5)+.010*nz(40))*200,0,255).astype(np.uint8);PAPER=np.dstack([PAPER]*3)
Q=4;qw,qh=W//Q,H//Q;yy,xx=np.mgrid[0:qh,0:qw].astype(np.float32)*Q
sf_,cx=an.surf()
r2=random.Random(3);DU=[(r2.random()*W,r2.random()*1200+200,r2.random()*2+1.3,r2.random()*6,r2.random()) for _ in range(70)]
def one(t):
    global BG
    BG=BG or painted();c=cx;c.identity_matrix();c.save();setcam(c,t);c.set_source_surface(BG,-RX,-RY);c.paint();p1,p2=pop1(t),pop2(t);pat=sum(math.exp(-((t-k)/.05)**2) for k in PAT)
    x,y=root(t);h_=hand(t);lx,ly=x+(h_[0]+38)*SC,y+(h_[1]-116)*SC          # soft cast shadows on the wall
    ls=C.ImageSurface(C.FORMAT_RGB24,qw,qh);lc=C.Context(ls);lc.set_source_rgb(1,1,1);lc.paint();lc.scale(1/Q,1/Q);setcam(lc,t);lc.set_source_rgb(.52,.47,.60);fk=1+.02*sin(t*13);cs=lambda a,b,k:(lx+(a-lx)*k*fk,ly+(b-ly)*k*fk)
    P=[cs(x+a*SC,y+b*SC,1.75) for a,b in((-100,150),(-164,-62),(-60,-196),(6,-236),(60,-190),(144,-14),(100,146),(220,390),(-240,410))];lc.new_path();[lc.line_to(*v) for v in P];lc.close_path();lc.fill()
    for (X,s),p in((A0,p1),(B0,p2)):u=cs(X,860+(1-p)*168,1.32);lc.new_path();E(lc,u[0],u[1],118*s,140*s);lc.fill()
    ls.flush();m=cv2.GaussianBlur(np.frombuffer(ls.get_data(),np.uint8).reshape(qh,qw,4)[:,:,:3].copy(),(0,0),7);sf_.flush();a=an.arr(sf_);a[:,:,:3]=cv2.multiply(a[:,:,:3].copy(),cv2.resize(m,(W,H)),scale=1/255.);sf_.mark_dirty()
    pillow(c,A0[0],956);pillow(c,B0[0],956);pillow(c,PXM,952,pat*.55)
    c.save();c.rectangle(486,0,900,1400);c.clip()
    person(c,YOU,*B0,p2,t,hx("d99a3a"),sp(C2,t),6,kf(t,[(T2+.2,0),(T2+.4,1),(9,1)]),(.7,.1),1)
    person(c,OLD,*A0,p1,t,hx("56a07c"),sp(C1,t),2,kf(t,[(T1+.15,.1),(T1+.35,1),(9,1)]),(kf(t,[(T1,.8),(3.0,.8),(3.14,.4),(9,.8)]),.15),-1)
    c.restore()
    k=ez((t-2.96)/.2)
    if k>0:
        up=40*(1-min(1,pat*1.1));hx1,hy1=A0[0]+70+(PXM-A0[0]-78)*k,1040-104*k-up*k;limb(c,[(A0[0]+92,1070),(A0[0]+120,930-20*k),(hx1,hy1)],52,hx("f1e7d2"),hx("5a4a44"),hx("c4b2a4"),42);sk=OLD["skin"];sd=mix(sk,(.70,.32,.34),.36)
        obj(c,lambda:E(c,hx1+15,hy1+3,25,20,.15),sk,SL,LW,lambda:soft(c,hx1+4,hy1+18,28,16,sd,.8));[obj(c,lambda:E(c,hx1+38-abs(q)*2,hy1+6+q*11,17,7.4,.12+q*.06),sk,SL,LW*.85) for q in(-1,0,1)];obj(c,lambda:E(c,hx1+18,hy1-16,7.5,15,.7),sk,SL,LW*.85)
    bed(c,t,p1,p2);post(c,462)
    q=cl(1-(HY-y)/170);soft(c,x-6,HY+806*SC,210*(.6+.4*q),32,(.16,.06,.14),.75*q);X,Y=hero(c,t);c.restore();sf_.flush()
    d=np.sqrt((xx-X)**2+((yy-Y)*.94)**2);R=kf(t,[(0,480),(.75,500),(1.2,680),(T1-.1,620),(T1+.1,700),(J2,620),(3.3,720)]);fl=(1+.025*sin(t*11)+.025*sin(t*23)+.015*sin(t*37))*kf(t,[(J1,1),(J1+.12,.82),(J2+.05,.86),(J2+.25,1.03),(9,1)]);wm=fl*np.exp(-(d/R)**1.6);w0=np.exp(-(((xx-765)/240)**2+((yy-390)/230)**2)**1.4)
    m=np.dstack([.66+.24*w0+.18*wm,.50+.20*w0+.54*wm,.47+.12*w0+.72*wm]);m*=(1-.30*np.clip(((xx/W-.5)**2*1.7+(yy/H-.48)**2*2.0)-.10,0,1))[...,None];a=an.arr(sf_);b=cv2.multiply(a[:,:,:3].copy(),cv2.resize((np.clip(m,0,1.5)*165).astype(np.uint8),(W,H),interpolation=1),scale=1/165.);b=cv2.multiply(b,PAPER,scale=1/200.)
    es,ec=an.surf();v=sp(FLM,t);z=cam(t)[0];r.flame(ec,X,Y,1.05*z,t,v)
    for a_,b_,rr_,p,k in DU:px=(a_+30*sin(t*.5+p)+t*14*k)%W;py=b_+22*sin(t*.7+p*2)-t*10;ec.set_source_rgba(1,.86,.58,.7*math.exp(-(math.hypot(px-X,py-Y)/380)**2)*(.5+.5*sin(t*2+p)));ec.arc(px,py,rr_,0,2*pi);ec.fill()
    if t>J2-.02:
        q=t-J2+.02;rn=random.Random(7);x9=(HX-34-540)*z+520
        for j in range(16):
            vx=rn.choice((-1,1))*rn.uniform(120,420);vy=-rn.uniform(200,560);px=x9+vx*q*math.exp(-q);py=1690+vy*q+1500*q*q
            if py<1712:tap(ec,[(px,py),(px+11*cos(q*14+j),py+11*sin(q*14+j)),(px+24*cos(q*14+j),py+24*sin(q*14+j))],7,(.80,.62,.34))
    es.flush();e=an.arr(es)[:,:,:3];l=cv2.resize(e,(qw,qh),interpolation=cv2.INTER_AREA);bl=cv2.addWeighted(cv2.GaussianBlur(l,(0,0),7),1.1,cv2.GaussianBlur(l,(0,0),30),2.4,0);hh=fl*np.exp(-(d/240)**1.3);bl=cv2.add(bl,np.dstack([hh*6,hh*24,hh*44]).astype(np.uint8));b=cv2.max(cv2.add(b,cv2.resize(bl,(W,H),interpolation=1)),e);a[:,:,:3]=b;sf_.mark_dirty();c.identity_matrix();tw=T1+.02
    if t<tw:txt(c,"YOUR BED",600,330,150,hx("ffe08a"),1,bk((t-.5)/.3)) if t>.5 else None
    else:txt(c,"+ 2 STRANGERS",540,330,128,(1,.84,.50),1,bk((t-tw)/.3))
    for i,q in enumerate(r.CH):
        if q[0][1]-.06<=t<(r.CH[i+1][0][1]-.06 if i<3 else 9):r.words(c,q,t,1560)
    sf_.flush();return an.arr(sf_)[:,:,:3].copy()
r.one=one
if __name__=="__main__":
    if sys.argv[1]=="s":
        T=[float(v) for v in sys.argv[2:]];I=[cv2.resize(one(t),(405,720) if len(T)>3 else (720,1280),interpolation=3) for t in T];n=min(8,len(I));cv2.imwrite("mx.jpg",np.vstack([np.hstack(I[j:j+n]) for j in range(0,len(I),n)]))
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4];p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {o}",shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cv2.cvtColor(r.frame(i),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0
