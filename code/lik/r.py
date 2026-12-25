import film as f,json,sys,subprocess,random,math,cv2,numpy as np,cairocffi as C
from film import surf,arr,ell,rr,line,grad,glow,txt,cl,ez,sm,bk,hx,poly
W,H=1080,1920;f.W,f.H=W,H;pi=math.pi;sin=math.sin;cos=math.cos
M=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"r_vo.json")));END=M[1]["s"]-.12;N=round(END*30)
BY=1010;PX=690;S1=(478,1.2);S2=(925,1.1)          # bed line, pillow, two strangers
T1,T2=2.02,2.24;J0,J1,J2=2.44,2.56,2.92;PAT=(3.18,3.40,3.62)
dk=lambda c,k:tuple(v*k for v in c)
def kf(t,K):
    if t<=K[0][0]:return K[0][1]
    for a,b in zip(K,K[1:]):
        if t<b[0]:
            u=(t-a[0])/(b[0]-a[0]);e=b[2] if len(b)>2 else "io"
            u={"io":u*u*(3-2*u),"out":1-(1-u)**3,"in":u*u*u,"lin":u,"bk":1+2.9*(u-1)**3+1.9*(u-1)**2}[e];return a[1]+(b[1]-a[1])*u
    return K[-1][1]
# ---- hero performance
def root(t):
    x=kf(t,[(-.4,20),(.78,188,"out"),(2.36,188),(J1,204),(J2,140,"out"),(3.4,136)])
    y=kf(t,[(J0,0),(J1,16),((J1+J2)/2,-120,"out"),(J2,0,"in")])
    w=cl((.8-t)/.35);y-=abs(sin((t+.4)*8.6))*13*w
    return x,1090+y
def squash(t):return kf(t,[(J0,1),(J1,.86),(J1+.09,1.13,"out"),(J2-.03,1.04),(J2+.05,.80,"out"),(J2+.2,1.07),(J2+.34,.99),(J2+.45,1)])+.008*sin(t*3)
def lean(t):return kf(t,[(0,.07),(.8,.0),(1.0,.03),(2.3,.10),(J1,.15),(J1+.12,-.22,"out"),(J2,-.13),(J2+.25,-.05),(3.9,-.07)])
def hand(t):return kf(t,[(0,112),(.72,112),(.86,98),(1.18,122,"bk"),(J0,124),(J1,104),(J1+.15,150,"out"),(J2,104),(J2+.2,112)]),kf(t,[(0,28),(.72,28),(.86,48),(1.18,-52,"bk"),(J0,-56),(J1,-10),(J1+.15,-112,"out"),(J2,-10),(J2+.2,-40)])
# springs: things attached to him that arrive late
def sim(acc,k,d,n=8):
    o=[];p=np.zeros(2);v=np.zeros(2);dt=1/30/n
    for i in range(-30,N+2):
        for j in range(n):v+=(-k*p-d*v-acc(i/30+j*dt))*dt;p=p+v*dt
        if i>=0:o.append(p.copy())
    return np.array(o)
def A(fn,g=1):
    h=.02;return lambda t:g*(np.array(fn(t+h))-2*np.array(fn(t))+np.array(fn(t-h)))/h**2
TIP=sim(A(root,.5),150,9);HEM=sim(A(root,.24),230,13);FLM=sim(A(lambda t:tuple(np.array(root(t))+np.array(hand(t))*1.3),.30),260,20)
pop1=lambda t:kf(t,[(T1-.14,0),(T1-.03,-.18),(T1+.17,1,"bk"),(9,1)]);pop2=lambda t:kf(t,[(T2-.14,0),(T2-.03,-.18),(T2+.17,1,"bk"),(9,1)])
CAP1=sim(A(lambda t:(0,-95*pop1(t)),.8),170,8);CAP2=sim(A(lambda t:(0,-95*pop2(t)),.8),170,8)
def sp(a,t):
    i=cl(t*30,0,N);k=int(i);return a[k]*(1-i+k)+a[min(k+1,len(a)-1)]*(i-k)
# ---- shaded shapes: base colour, light side, shadow side, warm edge
def shp(c,path,col,L=1,lw=6,rim=.55,sh=.5,box=None,hi=.22):
    c.new_path();path();x0,y0,x1,y1=box or c.path_extents();c.set_source_rgb(*col);c.fill_preserve();c.save();c.clip()
    a,b=(x1,x0) if L>0 else (x0,x1);g=C.LinearGradient(a,y0,b,y1);g.add_color_stop_rgba(0,1,.86,.55,hi);g.add_color_stop_rgba(.42,1,.8,.5,0);g.add_color_stop_rgba(.5,.10,.04,.22,0);g.add_color_stop_rgba(1,.10,.04,.22,sh);c.set_source(g);c.paint()
    if rim:
        c.new_path();c.rectangle(x0-60,y0-60,x1-x0+120,y1-y0+120);c.save();c.translate(-9*L,5);path();c.restore();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgba(1,.82,.45,rim);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    c.restore();c.new_path();path();c.set_source_rgb(*[v*.22+.02 for v in col]);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def E_(c,x,y,rx,ry):
    def p():c.save();c.translate(x,y);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
    return p
def limb(c,P,w,col,L=1):
    q=lambda ww,cc,dx=0,dy=0:(c.new_path(),c.move_to(P[0][0]+dx,P[0][1]+dy),c.curve_to(*(P[0][0]*.4+P[1][0]*.6+dx,P[0][1]*.4+P[1][1]*.6+dy),*(P[2][0]*.4+P[1][0]*.6+dx,P[2][1]*.4+P[1][1]*.6+dy),P[2][0]+dx,P[2][1]+dy),c.set_line_cap(C.LINE_CAP_ROUND),c.set_source_rgba(*cc),c.set_line_width(ww),c.stroke())
    q(w+11,(*[v*.22+.02 for v in col],1));q(w,(*dk(col,.78),1));q(w*.62,(*col,1),0,-w*.14);q(w*.16,(1,.84,.5,.5),0,-w*.34)
HOOD=hx("3c78e6");TUN=hx("c25a42");SK=hx("f6cfa4");BRD=hx("7a5232")
def face(c,t,L,look,op,pup,brow,mo,smile,beard,skin,seed,blink=True):
    if blink and (t*.9+seed*1.7)%3.1<.12 and op>.8:op=.05
    shp(c,E_(c,0,0,72,76),skin,L,5,.5,.45)
    for q in(-1,1):
        c.save();c.translate(q*40+look*7,20);c.scale(1,.7);g=C.RadialGradient(0,0,0,0,0,22);g.add_color_stop_rgba(0,.95,.35,.25,.35);g.add_color_stop_rgba(1,.95,.35,.25,0);c.set_source(g);c.arc(0,0,22,0,2*pi);c.fill();c.restore()
    if beard:
        def p():
            c.move_to(-71,2);c.curve_to(-78,70,-46,112,0,112+3*sin(t*5));c.curve_to(46,112,78,70,71,2);c.curve_to(60,22,46,24,30,22);c.curve_to(12,14,-12,14,-30,22);c.curve_to(-46,24,-60,22,-71,2);c.close_path()
        shp(c,p,beard,L,5,.45,.5)
        for q in(-38,-18,20,40):line(c,[(q,66),(q*.8,90)],3.5,dk(beard,.62))
    for q in(-1,1):
        x=q*28+look*9
        if op>.12:
            ell(c,x,-14,19,22*op,(1,1,1),0);c.save();c.new_path();c.save();c.translate(x,-14);c.scale(19,22*op);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
            ell(c,x+look*8,-12,9.5*pup,11.5*pup,(.10,.07,.12),0);ell(c,x+look*8-3+L*5,-16,3.4*pup,3.8*pup,(1,.95,.8),0);c.set_source_rgba(.3,.15,.3,.28);c.rectangle(x-22,-40,44,16);c.fill();c.restore()
            c.new_path();c.save();c.translate(x,-14);c.scale(19,22*op);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(.16,.09,.12);c.set_line_width(4.5);c.stroke()
        else:c.new_path();c.arc(x,-20,16,.15*pi,.85*pi);c.set_source_rgb(.16,.09,.12);c.set_line_width(5.5);c.stroke()
        bw=(beard and dk(beard,.62)) or hx("5a3a26");y=-46-7*max(brow,0);line(c,[(x-18,y-brow*q*8),(x,y-5),(x+18,y+brow*q*8)],9,bw)
    shp(c,E_(c,look*15,13,18,14),dk(skin,.97),L,4,.6,.4)
    m=look*8
    if mo>.06:
        c.new_path();c.save();c.translate(m,50);c.scale(13+9*mo*(1-abs(smile))+13*smile,22*mo);c.arc(0,0 if smile<.3 else -.35,1,0,2*pi) if smile<.3 else (c.arc(0,-.5,1,0,pi),c.close_path());c.restore();c.set_source_rgb(.30,.08,.12);c.fill_preserve();c.set_source_rgb(.16,.06,.09);c.set_line_width(4.5);c.stroke()
        if smile>.3:c.new_path();c.rectangle(m-17*smile,40,34*smile,7);c.set_source_rgb(1,.97,.86);c.fill()
        else:ell(c,m,50+13*mo,8*mo,5*mo,(.85,.35,.35),0)
    elif smile>.1:c.new_path();c.arc(m,28,24,.22*pi,.78*pi);c.set_source_rgb(.16,.09,.12);c.set_line_width(6);c.stroke()
    else:line(c,[(m-16,43),(m,41),(m+16,44)],6,(.16,.09,.12))
def cap(c,col,tip,L,d):
    x,y=tip
    def p():c.move_to(-79,-26);c.curve_to(-78,-108,-20,-124,14*d,-120);c.curve_to(60*d+x*.4,-128+y*.4,96*d+x*.9,-96+y*.8,100*d+x,-34+y);c.curve_to(84*d+x*.7,-50+y*.6,78*d,-70,79,-26) if d>0 else c.line_to(79,-26);c.close_path()
    if d>0:shp(c,p,col,L,5,.45,.5)
    else:
        c.save();c.scale(-1,1);L=-L
        x=-x
        def p():c.move_to(-79,-26);c.curve_to(-78,-108,-20,-124,14,-120);c.curve_to(60+x*.4,-128+y*.4,96+x*.9,-96+y*.8,100+x,-34+y);c.curve_to(84+x*.7,-50+y*.6,78,-70,79,-26);c.close_path()
        shp(c,p,col,L,5,.45,.5);c.restore();x=-x;L=-L
    shp(c,E_(c,100*d+x,-26+y,17,17),(.98,.93,.8),L,4,.5,.4)
    def q():c.move_to(-80,-40);c.curve_to(-40,-62,40,-62,80,-40);c.curve_to(86,-30,86,-18,78,-14);c.curve_to(40,-36,-40,-36,-78,-14);c.curve_to(-86,-18,-86,-30,-80,-40);c.close_path()
    shp(c,q,tuple(min(1,v*1.25+.05) for v in col),L,5,.4,.4)
def hero(c,t):
    x,y=root(t);s=1.32;q=squash(t);hm=sp(HEM,t);tp=sp(TIP,t);wk=cl((.8-t)/.3);ph=(t+.4)*8.6
    air=cl((1090-y)/60) if t>J1 else 0
    c.save();c.translate(x,y+218*s);c.scale(s/math.sqrt(q),s*q);c.translate(0,-218)
    for k in(-1,1):
        st=sin(ph+(k>0)*pi)*wk;fx=k*30+st*46-air*30*k*.4-air*34;fy=205-max(0,cos(ph+(k>0)*pi))*22*wk-air*(26 if k>0 else 6)
        limb(c,[(k*26,116),(k*30+st*20-air*4,162),(fx,fy)],26,hx("6b564a"))
        def p():c.move_to(fx-20,fy-12);c.curve_to(fx+4,fy-16,fx+20,fy-10,fx+46,fy+4);c.curve_to(fx+50,fy+20,fx+30,fy+22,fx-20,fy+22);c.curve_to(fx-30,fy+10,fx-28,fy-6,fx-20,fy-12);c.close_path()
        shp(c,p,hx("6a4432"),1,5,.5,.5)
    c.translate(0,130);c.rotate(lean(t));c.translate(0,-130)
    ax,ay=hand(t)
    bx=-92-hm[0]*.3-air*50;by=112-air*110+hm[1]*.4;limb(c,[(-52,12),(-92-air*10,64-air*30),(bx,by)],29,dk(TUN,.8));shp(c,E_(c,bx,by,17,17),SK,1,4)
    hx_,hy_=hm
    def p():
        c.move_to(-50,-30);c.line_to(50,-30);c.curve_to(62,20,76+hx_*.4,90,92+hx_,148+hy_*.6)
        c.curve_to(60+hx_,160+hy_,30+hx_,146+hy_,0+hx_,156+hy_);c.curve_to(-30+hx_,146+hy_,-60+hx_,162+hy_,-92+hx_,148+hy_*.6);c.curve_to(-76+hx_*.4,90,-62,20,-50,-30);c.close_path()
    shp(c,p,TUN,1,6,.6,.55)
    for a,b in((-34,-46),(10,16),(44,58)):c.new_path();c.move_to(a,88);c.curve_to(a,110,b+hx_*.6,124,b+hx_,148+hy_);c.set_source_rgba(.25,.05,.1,.4);c.set_line_width(6);c.stroke()
    line(c,[(-71,74),(0,80),(71,74)],20,hx("2e1a14"));line(c,[(-70,73),(0,79),(70,73)],12,hx("7a4e30"));rr(c,-14,64,30,28,5,hx("e0b04e"),5)
    # mantle + hood
    def p():c.move_to(-70,-40);c.curve_to(-96,0,-96+tp[0]*.12,30,-88+tp[0]*.15,40+tp[1]*.1);c.curve_to(-50,60,50,60,88+tp[0]*.15,38+tp[1]*.1);c.curve_to(96,20,92,-4,70,-40);c.close_path()
    shp(c,p,dk(HOOD,.92),1,6,.55,.5)
    limb(c,[(54,8),((54+ax)/2+8,(8+ay)/2+34),(ax,ay)],29,TUN)
    c.save();c.translate(0,-88+3*sin(t*3)*0);c.rotate(kf(t,[(0,0),(1.2,0),(1.5,-.05),(T1,-.03),(T1+.12,-.10,"out"),(T2+.1,.10,"out"),(J1,.12),(J2-.1,-.12),(J2+.1,.12,"out"),(J2+.35,-.02)]))
    TX,TY=112+tp[0],-172+tp[1]
    def p():
        c.move_to(-86,64);c.curve_to(-112,10,-108,-92,-24,-126);c.curve_to(14,-142,54+tp[0]*.25,-150+tp[1]*.3,TX,TY);c.curve_to(108+tp[0]*.55,-132+tp[1]*.45,88,-104,98,-46);c.curve_to(104,-8,102,38,86,64);c.curve_to(40,86,-40,86,-86,64);c.close_path()
    shp(c,p,HOOD,1,6,.6,.55)
    for a in(0,1):c.new_path();c.move_to(-60+a*50,-104-a*14);c.curve_to(-20+a*40,-128-a*4,40+tp[0]*.3,-138+tp[1]*.3,80+tp[0]*.7,-156+tp[1]*.7);c.set_source_rgba(.05,.06,.2,.35);c.set_line_width(5);c.stroke()
    ell(c,3,0,82,86,hx("1c2740"),0)
    fr=cl((t-T1)/.12);sc=cl((t-J0)/.14)
    face(c,t,1,kf(t,[(0,.6),(1.0,.8),(T1,.8),(T1+.1,.45),(T2,.45),(T2+.1,.95),(9,.95)]),1.0+.12*fr+.16*sc,1-.22*fr-.32*sc,kf(t,[(0,0),(1.2,.0),(1.4,-.45),(T1,-.45),(T1+.12,1),(9,1.2)]),kf(t,[(T1,0),(T1+.1,.35),(J1,.3),(J1+.1,1.15,"out"),(J2+.1,1.0),(3.7,.55)]),kf(t,[(1.1,0),(1.3,.4),(T1-.1,.4),(T1,0)]),BRD,SK,1,t<1.9)
    c.restore()
    # candle in hand (flame is drawn later as light)
    c.save();c.translate(ax,ay);c.rotate(-lean(t));shp(c,E_(c,8,2,46,13),hx("a8b0bb"),1,5,.6,.4);shp(c,lambda:(c.rectangle(-6,-66,28,64)),(1,.94,.78),-1,4.5,0,.35);ell(c,8,-66,14,5,(1,.98,.86),0);line(c,[(8,-66),(8,-76)],4,(.2,.1,.1));m=c.get_matrix();c.restore();shp(c,E_(c,ax-6,ay+8,18,17),SK,1,4.5)
    X,Y=m.transform_point(8,-76);c.restore();return X,Y
# ---- static room, drawn once
RX,RY=90,90
def room():
    s=C.ImageSurface(C.FORMAT_RGB24,W+2*RX,H+2*RY);c=C.Context(s);c.translate(RX,RY);r=random.Random(5);fl=1285
    c.set_source_rgb(*hx("8b6a68"));c.paint()
    for i in range(9):
        x=-90+i*146;col=[v+r.uniform(-.045,.045) for v in hx("9a7468")];c.set_source_rgb(*col);c.rectangle(x,-90,146,fl+90);c.fill();line(c,[(x,-90),(x,fl)],7,hx("4a2f36"));line(c,[(x+6,-90),(x+6,fl)],3,hx("b48c78"))
        for _ in range(9):
            a=x+16+r.random()*116;y=r.random()*fl;l=60+r.random()*200;c.new_path();c.move_to(a,y);c.curve_to(a+5,y+l*.3,a-6,y+l*.6,a+2,y+l);c.set_source_rgba(.25,.12,.16,.35);c.set_line_width(3);c.stroke()
        if r.random()<.7:ell(c,x+50+r.random()*50,r.random()*fl,9,14,hx("6a4648"),0)
    def beam(p,box,col="a06a46"):shp(c,p,hx(col),-1,8,0,.45,box,.12)
    for x in(20,1062):
        beam(lambda:c.rectangle(x-44,-90,88,fl+90),None)
        for q in range(5):c.new_path();a=x-30+q*15;c.move_to(a,-90);c.curve_to(a+6,300,a-8,700,a+3,fl);c.set_source_rgba(.2,.08,.08,.35);c.set_line_width(3);c.stroke()
    beam(lambda:c.rectangle(-90,120,1260,96),None,"ab7450")
    for q in range(4):c.new_path();y=138+q*20;c.move_to(-90,y);c.curve_to(300,y+8,700,y-7,1170,y+3);c.set_source_rgba(.2,.08,.08,.35);c.set_line_width(3);c.stroke()
    for q in(0,1):
        X=lambda v:v if q==0 else W-v
        beam(lambda:(c.move_to(X(62),216),c.curve_to(X(70),330,X(66),380,X(62),440),c.line_to(X(100),440),c.curve_to(X(120),330,X(170),260,X(250),216),c.close_path()),None,"96623f")
    # window
    x,y,w,h=690,360,250,290;rr(c,x-30,y-30,w+60,h+60,12,hx("a06a46"),8);grad(c,[(0,hx("3a57a8")),(1,hx("9fc0f0"))],0,y,0,y+h,(x,y,w,h))
    for _ in range(16):c.set_source_rgba(1,1,.95,.9);c.arc(x+r.random()*w,y+r.random()*h*.8,1.5+r.random()*2.4,0,2*pi);c.fill()
    glow(c,x+165,y+88,120,(1,1,.95),.6) if 0 else None;ell(c,x+168,y+86,42,42,hx("fffbe6"),0);line(c,[(x+w/2,y),(x+w/2,y+h)],16,hx("7a4c34"));line(c,[(x,y+h/2),(x+w,y+h/2)],16,hx("7a4c34"));rr(c,x-46,y+h+22,w+92,26,6,hx("b47c54"),7)
    # floor
    grad(c,[(0,hx("a87c54")),(1,hx("80583c"))],0,fl,0,H+90,(-90,fl,1260,H));line(c,[(-90,fl),(1170,fl)],10,hx("3a2428"))
    for i in range(-9,20):line(c,[(540+(i*120-540+60)*1.0,fl),(540+(i*120-540+60)*2.4,H+90)],5,hx("5e3e30"))
    for _ in range(620):
        y=fl+10+r.random()**.8*(H-fl+80);x=-90+r.random()*1260;k=.5+1.5*(y-fl)/(H-fl);a=r.uniform(-.5,.5)+(pi if r.random()<.5 else 0);l=r.uniform(18,60)*k
        line(c,[(x,y+4*k),(x+l*cos(a),y+4*k+l*.45*sin(a))],5*k,hx("4a3026"));line(c,[(x,y),(x+l*cos(a),y+l*.45*sin(a))],4*k,r.choice([hx("f0cf86"),hx("d9b468"),hx("c49a52"),hx("fbe2a4")]))
    s.flush();return s
ROOM=room()
def headboard(c):
    x0=PX;w=840;y=BY
    c.save();c.translate(x0,y+345);c.scale(w*.62,60);g=C.RadialGradient(0,0,.2,0,0,1);g.add_color_stop_rgba(0,0,0,.05,.75);g.add_color_stop_rgba(1,0,0,.05,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
    def p():c.move_to(x0-w/2,y+40);c.line_to(x0-w/2,y-250);c.curve_to(x0-w*.3,y-270,x0-w*.2,y-350,x0,y-350);c.curve_to(x0+w*.2,y-350,x0+w*.3,y-270,x0+w/2,y-250);c.line_to(x0+w/2,y+40);c.close_path()
    shp(c,p,hx("b0774a"),-1,8,.0,.4,None,.2)
    for q in range(5):
        a=x0-w/2+42+q*154;top=y-218-(70 if q==2 else 48 if q in(1,3) else 0);shp(c,lambda:c.rectangle(a,top,140,300),hx("9a6440"),-1,6,.2,.4)
def posts(c):
    for q in(-1,1):
        x=PX+q*414;y=BY;shp(c,lambda:(c.rectangle(x-30,y-300,60,650)),hx("b87e50"),-1,8,.5,.5);[line(c,[(x-28,y-300+v),(x+28,y-300+v)],6,hx("5a3626")) for v in(40,62,560)];shp(c,E_(c,x,y-326,40,40),hx("c88c5a"),-1,8,.6,.5)
def stranger(c,t,X,s,p,col,skin,beard,tail,seed,look,d,wink):
    hid=1-p;y=BY-134+hid*134+3*sin(t*2+seed);st=kf(t,[(0,1),(9,1)])+.10*(p-cl(p))*3
    c.save();c.translate(X,y);c.scale(s*(1-.06*(p-cl(p))*3),s*st);c.rotate(d*.05*sin(t*2.2+seed)*p)
    o=cl(p*1.4-.3);face(c,t,-1,look,1.08*o,1,.35*p,.75*wink,.9*p if p>.5 else 0,beard,skin,seed,False);cap(c,col,tail,-1,d);c.restore()
def blanket(c,t,p1,p2):
    x0=PX;w=780;y=BY;br=4*sin(t*2)
    B=[(S1[0],62+br-14*(1-p1),100),(S2[0],58-br-14*(1-p2),92)]
    top=lambda x:y+36-sum(k*math.exp(-((x-a)/q)**2) for a,k,q in B)
    def p():
        c.move_to(x0-w/2-8,y+330)
        for i in range(46):x=x0-w/2+w*i/45;c.line_to(x,top(x))
        c.line_to(x0+w/2+8,y+330);c.close_path()
    shp(c,p,hx("c0444a"),-1,8,0,.35,None,.1);c.save();c.new_path();p();c.clip()
    for q in range(-4,5):c.new_path();c.move_to(x0+q*96,y-60);c.curve_to(x0+q*98,y+100,x0+q*106+8*sin(q*2),y+200,x0+q*110,y+340);c.set_source_rgba(1,.72,.5,.45);c.set_line_width(12);c.stroke()
    for q in(130,222,314):
        c.new_path()
        for i in range(46):x=x0-w/2+w*i/45;c.line_to(x,y+q+(top(x)-y-36)*.35*(1-q/400)+5*sin(x*.02))
        c.set_source_rgba(1,.72,.5,.45);c.set_line_width(12);c.stroke()
    for a,k,q in B:                                 # rounded bodies under the cloth
        for dx,cc in((-70,(1,.75,.5,.30)),(85,(.12,.0,.16,.50))):
            c.save();c.translate(a+dx,y+130);c.scale(95,190);g=C.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,*cc);g.add_color_stop_rgba(1,*cc[:3],0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
    r=random.Random(8)
    for q in range(9):a=x0-340+q*84;c.new_path();c.move_to(a,y+330);c.curve_to(a+8,y+270,a-14,y+230,a+r.randint(-16,16),y+170);c.set_source_rgba(.2,.0,.12,.42);c.set_line_width(9);c.stroke()
    c.restore()
    P=[(x0-w/2-6+(w+12)*i/45,top(x0-w/2+w*i/45)+4) for i in range(46)]
    line(c,P,62,hx("4a3a3e"));line(c,P,48,hx("e6d3ae"));line(c,[(a,b-8) for a,b in P],24,hx("fff3d4"))
    shp(c,lambda:c.rectangle(x0-w/2-46,y+318,w+92,56),hx("b87e50"),-1,8,.3,.4)
def pillow(c,x,y,w,h,sq=0):
    y+=h*sq*.4;h*=1-sq*.4;w*=1+sq*.12
    def p():
        a,b=w/2,h/2;c.move_to(x-a,y-b);c.curve_to(x-a*.4,y-b*1.25,x+a*.4,y-b*1.25,x+a,y-b);c.curve_to(x+a*1.1,y-b*.3,x+a*1.1,y+b*.3,x+a,y+b);c.curve_to(x+a*.4,y+b*1.15,x-a*.4,y+b*1.15,x-a,y+b);c.curve_to(x-a*1.1,y+b*.3,x-a*1.1,y-b*.3,x-a,y-b);c.close_path()
    shp(c,p,(1,.95,.82),-1,7,.5,.38)
    for q in(-1,1):line(c,[(x+q*w*.40,y-h*.32),(x+q*w*.28,y-h*.12)],4,hx("b09a80"))
def flame(c,x,y,s,t,v):
    k=1+.08*sin(t*17)+.07*sin(t*29+1)-.0010*min(300,math.hypot(*v)*2);tx=x+sin(t*11)*5+v[0]*.8;ty=y-104*s*k+v[1]*.45
    for r,col in((1,(1,.48,.10,.95)),(.72,(1,.74,.22,1)),(.42,(1,.97,.78,1))):
        c.new_path();c.move_to(x,y+4);c.curve_to(x-34*s*r,y-4*s,x-26*s*r+(tx-x)*.4,y-50*s*r,x+(tx-x)*r,y+(ty-y)*(.55+.45*r));c.curve_to(x+26*s*r+(tx-x)*.4,y-50*s*r,x+34*s*r,y-4*s,x,y+4);c.close_path();c.set_source_rgba(*col);c.fill()
r2=random.Random(3);DUST=[(r2.random()*W,r2.random()*1300+150,r2.random()*2+1.2,r2.random()*6,r2.random()) for _ in range(90)]
Q=4;qw,qh=W//Q,H//Q;yy,xx=np.mgrid[0:qh,0:qw].astype(np.float32)*Q
def low():
    s=C.ImageSurface(C.FORMAT_RGB24,qw,qh);c=C.Context(s);return s,c
def cam(t):
    z=kf(t,[(0,1.0),(1.9,1.055),(T1,1.055),(T2+.22,1.135,"bk"),(J1,1.12),(J2,1.045,"out"),(END,1.075)]);fx,fy=kf(t,[(0,430),(1.2,560),(T1,590),(J2,540),(END,600)]),930
    sh=0 if t<J2 else 13*math.exp(-(t-J2)*11);return z,W/2-(fx-W/2)*.28*z+0*sh,H/2+20+sh*sin((t-J2)*70),fx,fy
def setcam(c,t):z,ox,oy,fx,fy=cam(t);c.translate(W/2,900+oy-H/2);c.scale(z,z);c.translate(-(W/2+(fx-540)*.22*1),-900)
def words(c,q,t,y=1465):
    c.select_font_face("Lilita One");z=88;c.set_font_size(z);s=" ".join(a for a,_ in q);tw=c.text_extents(s)[4]+.09*z*(len(q)-1)
    if tw>960:z*=960/tw;tw=960
    c.set_font_size(z);x=W/2-tw/2;sp_=c.text_extents(" ")[4]+.09*z
    for j,(a,ts) in enumerate(q):
        on=ts-.05<=t and (j+1==len(q) or t<q[j+1][1]-.05);c.select_font_face("Lilita One");c.set_font_size(z);wd=c.text_extents(a)[4];k=1+(.05*(1-cl((t-ts)/.18)) if on else 0);txt(c,a,x+wd/2,y,z,hx("ffdf7a") if on else (1,1,1),k=k);x+=wd+sp_
wT=M[0]["w"];ws="This is your bed for tonight. And these two strangers come with it.".upper().split()
CH=[list(zip(ws[a:b],[x[1] for x in wT[a:b]])) for a,b in((0,4),(4,6),(6,9),(9,13))]
sf_,cx=surf()
def one(t):
    c=cx;c.identity_matrix();c.save();setcam(c,t);c.set_source_surface(ROOM,-RX,-RY);c.paint();headboard(c)
    p1,p2=pop1(t),pop2(t);x,y=root(t);hd=hand(t);LX,LY=x+hd[0]*1.32+8,y+(hd[1]-70)*1.32          # light position
    # cast shadows on the wall, growing away from the flame
    ls,lc=low();lc.set_source_rgb(1,1,1);lc.paint();lc.scale(1/Q,1/Q);setcam(lc,t);fk=1+.02*sin(t*13)+.015*sin(t*23)
    def cast(px,py,k):return LX+(px-LX)*k*fk,LY+(py-LY)*k*fk
    lc.set_source_rgb(.30,.27,.38);tp=sp(TIP,t);k=2.1
    P=[cast(x+a*1.32,y+(b-88)*1.32,k) for a,b in((-86,64),(-108,-10),(-80,-96),(-24,-126),(112+tp[0],-172+tp[1]),(98,-46),(90,64),(110,240),(-120,240))];lc.new_path();[lc.line_to(*q) for q in P];lc.close_path();lc.fill()
    for (X,s),p in((S1,p1),(S2,p2)):
        q=cast(X,BY-134+134*(1-p),1.42);lc.new_path();lc.save();lc.translate(*q);lc.scale(105*s*1.25,125*s*1.25);lc.arc(0,0,1,0,2*pi);lc.restore();lc.fill()
    q=cast(PX-414,BY-326,1.7);a=cast(PX-414,BY-200,1.7);lc.set_line_width(80);lc.new_path();lc.move_to(*q);lc.line_to(a[0],a[1]+400);lc.set_line_cap(C.LINE_CAP_ROUND);lc.stroke()
    ls.flush();sm_=cv2.GaussianBlur(np.frombuffer(ls.get_data(),np.uint8).reshape(qh,qw,4)[:,:,:3].copy(),(0,0),6);sf_.flush();A_=arr(sf_);A_[:,:,:3]=cv2.multiply(A_[:,:,:3].copy(),cv2.resize(sm_,(W,H)),scale=1/255.);sf_.mark_dirty()
    pat=sum(math.exp(-((t-k)/.05)**2) for k in PAT);pillow(c,S1[0]-6,BY-72,226,150);pillow(c,S2[0]+4,BY-72,226,150);pillow(c,PX,BY-74,226,158,pat*.5)
    stranger(c,t,*S1,p1,hx("4fa07c"),hx("f0be94"),hx("4a332c"),sp(CAP1,t),2,kf(t,[(T1,-.9),(3.0,-.9),(3.12,-.2),(9,-.6)]),-1,kf(t,[(T1+.25,.0),(T1+.4,.9),(9,1)]))
    stranger(c,t,*S2,p2,hx("dc9a3c"),hx("fbdcbc"),None,sp(CAP2,t),6,-.95,1,kf(t,[(T2+.35,.0),(T2+.5,.8),(9,.9)]))
    k=ez((t-2.96)/.2)
    if k>0:
        up=34*(1-min(1,pat*1.1));hx1,hy1=S1[0]+60+(PX-S1[0]-66)*k,BY+30-118*k-up*k;limb(c,[(S1[0]+62,BY+40),(S1[0]+128,BY-96-30*k),(hx1,hy1)],44,hx("e9dcc0"),-1)
        for q in(-1,0,1):shp(c,E_(c,hx1+22,hy1+4+q*11,15,7.5),hx("f0be94"),-1,4,.3,.3)
        shp(c,E_(c,hx1+6,hy1+3,21,20),hx("f0be94"),-1,4.5,.4,.3)
    blanket(c,t,cl(p1,-.3,1.3),cl(p2,-.3,1.3))
    posts(c)
    # contact shadow under him
    a=cl(1-(1090-y)/170);c.save();c.translate(x-10,1090+222*1.32);c.scale(150*(.6+.4*a),24);g=C.RadialGradient(0,0,.1,0,0,1);g.add_color_stop_rgba(0,.05,0,.08,.8*a);g.add_color_stop_rgba(1,.05,0,.08,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
    FX,FY=hero(c,t);X,Y=FX,FY;c.restore();c.save();sf_.flush()
    # light: cold moon everywhere, one warm flame
    d=np.sqrt((xx-X)**2+((yy-Y)*.92)**2);R=kf(t,[(0,430),(.75,470),(1.2,640),(T1-.1,560),(T1+.1,640),(J2,560),(3.3,680)]);fl_=(1+.03*sin(t*11)+.03*sin(t*23)+.02*sin(t*37))*kf(t,[(J1,1),(J1+.12,.72),(J2+.05,.8),(J2+.25,1.06),(9,1)])
    wm=fl_*(1.0*np.exp(-(d/R)**1.7)+.52*np.exp(-(d/170)**2))
    z,_,oy,fx,_=cam(t);mx=lambda a,b:((a-(540+(fx-540)*.22))*z+540,(b-900)*z+900+oy-960)
    ms,mc=low();mc.scale(1/Q,1/Q);setcam(mc,t);mc.set_source_rgb(1,1,1);[mc.line_to(*q) for q in((690,360),(940,360),(860,1500),(380,1500))];mc.close_path();mc.fill();ms.flush();mo=cv2.GaussianBlur(np.frombuffer(ms.get_data(),np.uint8).reshape(qh,qw,4)[:,:,0].copy(),(0,0),16).astype(np.float32)/255
    wx,wy=mx(815,500);wg=np.exp(-(((xx-wx)/210)**2+((yy-wy)/230)**2)**1.5)
    m=np.dstack([.36+.22*mo+.40*wg+.42*wm,.215+.12*mo+.28*wg+.80*wm,.19+.07*mo+.20*wg+1.12*wm])      # BGR
    m*=(1-.42*np.clip(((xx/W-.5)**2*1.7+(yy/H-.47)**2*2.1)-.10,0,1))[...,None]
    A_=arr(sf_);b=cv2.multiply(A_[:,:,:3].copy(),cv2.resize((np.clip(m,0,1.6)*158).astype(np.uint8),(W,H),interpolation=1),scale=1/158.)
    # things that shine: flame, halo, dust in the light
    es,ec=surf();setcam(ec,t);v=sp(FLM,t);flame(ec,FX and 0 or 0,0,0,t,v) if 0 else None
    inv=(lambda:None);ix=(X-540)/z+540+(fx-540)*.22;iy=(Y-900-oy+960)/z+900
    flame(ec,ix,iy,1.0,t,v)
    for a,b_,r,p,k in DUST:
        px=(a+30*sin(t*.5+p)+t*14*k)%W;py=b_+22*sin(t*.7+p*2)-t*10;dd=math.hypot(px-ix,py-iy);al=.75*math.exp(-(dd/380)**2)*(.5+.5*sin(t*2+p));ec.set_source_rgba(1,.82,.5,al);ec.arc(px,py,r,0,2*pi);ec.fill()
    if t>J2-.02:                                    # straw and dust kicked up on landing
        q=(t-J2+.02);r=random.Random(7)
        for j in range(16):
            s_=r.choice((-1,1));vx=s_*r.uniform(120,420);vy=-r.uniform(200,620);px=128+vx*q*math.exp(-q);py=1380+vy*q+1500*q*q
            if py<1400:line(ec,[(px,py),(px+22*cos(q*14+j),py+22*sin(q*14+j))],6,(.62,.44,.20))
    es.flush();e=arr(es)[:,:,:3];l=cv2.resize(e,(qw,qh),interpolation=cv2.INTER_AREA);bl=cv2.addWeighted(cv2.GaussianBlur(l,(0,0),7),1.5,cv2.GaussianBlur(l,(0,0),30),3.2,0)
    hl=np.zeros((qh,qw,3),np.float32);hh=fl_*np.exp(-(d/250)**1.3);hl[...,2]=hh*48;hl[...,1]=hh*27;hl[...,0]=hh*10;bl=cv2.add(bl,hl.astype(np.uint8))
    sh=mo*(1-np.clip((yy-300)/1100,0,1));bl=cv2.add(bl,np.dstack([sh*34,sh*22,sh*14]).astype(np.uint8))
    b=cv2.add(b,cv2.resize(bl,(W,H),interpolation=1));b=cv2.max(b,e) if 1 else b
    A_[:,:,:3]=b;sf_.mark_dirty();c.restore();c.identity_matrix()
    tw=T1+.02
    if t<tw:txt(c,"YOUR BED",600,330,150,hx("ffdf7a"),1,bk((t-.50)/.3)) if t>.5 else None
    else:txt(c,"+ 2 STRANGERS",540,330,128,(1,.82,.45),1,bk((t-tw)/.3))
    for i,q in enumerate(CH):
        if q[0][1]-.06<=t<(CH[i+1][0][1]-.06 if i<3 else 9):words(c,q,t)
    sf_.flush();return arr(sf_)[:,:,:3].copy()
def frame(i):
    t=i/30;fast=J1-.02<t<J2+.06 or T1-.05<t<T2+.2
    if not fast:return one(t)
    a=np.zeros((H,W,3),np.uint16)
    for k in range(3):a+=one(t+(k-1)*.0065)
    return (a//3).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="s":
        T=[float(v) for v in sys.argv[2:]] or [0,.3,.7,1.2,1.7,2.0,2.15,2.35,2.54,2.65,2.75,2.95,3.05,3.2,3.4,3.85]
        r=[cv2.resize(one(t),(405,720),interpolation=3) for t in T]
        while len(r)%4:r.append(r[0]*0)
        n=8 if len(r)>8 else len(r)
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[j:j+n]) for j in range(0,len(r),n)]))
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4]
        p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {o}",shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0
