import cairocffi as C,numpy as np,cv2,json,math,sys,subprocess,random
W,H,F=1920,1080,30;M=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"r_vo.json")));END=M[5]["e"]+1.6;N=int(END*F)
INK=(.13,.10,.16);pi=math.pi;sin=math.sin
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def surf():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def arr(s):return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
def fs(c,col,lw=7,a=1):
    c.set_source_rgba(*col,a);c.fill_preserve() if lw else c.fill()
    if lw:c.set_source_rgba(*INK,a);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def poly(c,P,col,lw=7):
    c.new_path();[c.line_to(*p) for p in P];c.close_path();fs(c,col,lw)
def ell(c,x,y,rx,ry,col,lw=7,a=1):
    c.new_path();c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,2*pi);c.restore();fs(c,col,lw,a)
def rr(c,x,y,w,h,r,col,lw=7,a=1):
    c.new_path()
    for cx,cy,s in((x+w-r,y+r,-pi/2),(x+w-r,y+h-r,0),(x+r,y+h-r,pi/2),(x+r,y+r,pi)):c.arc(cx,cy,r,s,s+pi/2)
    c.close_path();fs(c,col,lw,a)
def line(c,P,w,col=INK):
    c.new_path();[c.line_to(*p) for p in P];c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
def limb(c,P,w,col):line(c,P,w+12);line(c,P,w,col)
def grad(c,st,x0=0,y0=0,x1=0,y1=H,rect=(0,0,W,H)):
    g=C.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(p,*k,1) for p,k in st];c.set_source(g);c.rectangle(*rect);c.fill()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.38);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def txt(c,s,x,y,z,col=(1,.95,.82),a=1,k=1,al=.5):
    if a<=0:return
    c.save();c.select_font_face("Lilita One");c.set_font_size(z);e=c.text_extents(s);c.translate(x,y);c.scale(k,k);c.move_to(-e[2]*al-e[0],z*.35);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*INK,a);c.set_line_width(z*.2);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();c.restore()
cl=lambda v,a=0,b=1:min(max(v,a),b)
ez=lambda v:1-(1-cl(v))**3
sm=lambda v:(lambda q:q*q*(3-2*q))(cl(v))
def bk(v):
    v=cl(v);return 1+2.7*(v-1)**3+1.7*(v-1)**2
def wt(i,word,n=0):
    r=[t for w,t in M[i]["w"] if w.startswith(word)];return r[n] if len(r)>n else M[i]["s"]+1.5
SK=hx("f2c79b")
def head(c,x,y,s,t,hood=hx("7b3f34"),look=0,eye=1,mouth="flat",seed=0,beard=None,skin=SK,cap=False,brow=0):
    c.save();c.translate(x,y);c.scale(s,s);bl=0 if (t*.9+seed*1.7)%3.1<.13 else 1
    if not cap:poly(c,[(-88,60),(-100,-20),(-78,-88),(-10,-122),(60,-140),(112,-176),(92,-70),(98,10),(84,62)],hood)
    ell(c,0,0,72,76,skin)
    if beard:
        c.new_path();c.move_to(-70,8);c.curve_to(-72,112,72,112,70,8);c.curve_to(40,40,-40,40,-70,8);c.close_path();fs(c,beard)
    for sx in(-1,1):
        ex=sx*27+look*9;e=eye*bl
        if e>.15:
            ell(c,ex,-14,17,20*e,(1,1,1),5);ell(c,ex+look*7,-12,7,min(9,18*e),INK,0)
        else:line(c,[(ex-15,-12),(ex,-7),(ex+15,-12)],6)
        line(c,[(ex-17,-42-brow*sx*7),(ex+17,-42+brow*sx*7)],7)
    ell(c,look*14,14,17,13,tuple(v*.9 for v in skin),5)
    m=look*8
    if mouth=="flat":line(c,[(m-17,42),(m+17,42)],6)
    elif mouth=="o":ell(c,m,46,11,14,hx("5a2028"),5)
    elif mouth=="smile":c.new_path();c.arc(m,30,24,.25*pi,.75*pi);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    elif mouth=="yuck":line(c,[(m-22,46),(m-8,38),(m+6,47),(m+22,38)],6)
    elif mouth=="talk":ell(c,m,44,15,4+9*abs(sin(t*9+seed)),hx("5a2028"),5)
    if cap:
        c.new_path();c.move_to(-76,-30);c.curve_to(-70,-104,70,-104,76,-30);c.close_path();fs(c,hood);line(c,[(-76,-30),(76,-30)],16,tuple(min(1,v*1.25) for v in hood))
    c.restore()
def body(c,x,y,s,t,col,walk=0,arm=None,seed=0,**k):
    c.save();c.translate(x,y);c.scale(s,s);p=sin(t*7+seed)*walk;b=abs(sin(t*7+seed))*8*walk
    for q in(-1,1):limb(c,[(q*28,120),(q*28+q*p*42,205)],24,hx("5b4a3e"));ell(c,q*28+q*p*42+12,212,30,15,hx("3b2b28"))
    c.translate(0,-b)
    limb(c,[(-54,10),(-84,70),(-70-p*22,116)],26,tuple(v*.82 for v in col))
    poly(c,[(-52,-28),(52,-28),(82,146),(-82,146)],col);line(c,[(-68,72),(68,72)],14,hx("4a2f22"))
    A=arm or (84+p*22,112);limb(c,[(54,10),((54+A[0])/2+14,(10+A[1])/2+16),A],26,col);ell(c,A[0],A[1],17,17,SK,6)
    head(c,0,-88,1,t,seed=seed,**k);c.restore()
def flame(c,x,y,s,t):
    f=1+.09*sin(t*17)+.06*sin(t*29+1);w=sin(t*11)*5*s
    for r,col in((1,hx("ff9d2e")),(.6,hx("ffe27a"))):
        c.new_path();c.move_to(x,y);c.curve_to(x-34*s*r,y-6*s,x-26*s*r,y-52*s*r*f,x+w,y-96*s*r*f);c.curve_to(x+26*s*r,y-52*s*r*f,x+34*s*r,y-6*s,x,y);c.close_path();fs(c,col,5*s if r==1 else 0)
def house(c,x,y,s,lit,wall=hx("8d7a6b")):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-130,0),(-130,-120),(130,-120),(130,0)],wall)
    for q in(-60,60):line(c,[(q,0),(q,-120)],12,hx("54403a"))
    line(c,[(-130,-62),(130,-62)],12,hx("54403a"))
    poly(c,[(-170,-108),(0,-262),(170,-108)],hx("6b5140"));poly(c,[(-176,-104),(0,-274),(176,-104),(140,-128),(96,-124),(40,-196),(-10,-206),(-70,-150),(-120,-128)],hx("dfe8f5"),6)
    rr(c,-28,-98,56,50,6,hx("ffc75a") if lit else hx("2b2740"),6);line(c,[(0,-98),(0,-48)],6);c.restore()
rnd=random.Random(4);STAR=[(rnd.random()*W,rnd.random()*560,rnd.random()*2.4+1,rnd.random()*6) for _ in range(110)];SN=[(rnd.random()*W,rnd.random()*H,rnd.random()*.7+.5,rnd.random()*6) for _ in range(130)]
def stars(c,t,a=1):
    for x,y,r,p in STAR:c.set_source_rgba(1,1,.92,a*(.5+.4*sin(t*2+p)));c.arc(x,y,r,0,2*pi);c.fill()
def snow(c,t,a=.8):
    c.set_source_rgba(.93,.96,1,a)
    for x,y,v,p in SN:c.arc((x+sin(t+p)*24+t*18*v)%W,(y+t*95*v)%H,3.6*v+1,0,2*pi);c.fill()
def moon(c,x,y,r=74):glow(c,x,y,r*4,hx("cfd9ff"),.32);ell(c,x,y,r,r,hx("f6efcf"),6);[ell(c,x+a*r,y+b*r,q*r,q*r,hx("dfd5b0"),0) for a,b,q in((-.3,-.2,.2),(.25,.3,.26),(.35,-.35,.12))]
def hills(c,y,col,k,am):
    c.new_path();c.move_to(-20,H+20)
    for i in range(0,41):c.line_to(-20+i*49,y+am*sin(i*.23+k)+am*.4*sin(i*.61+k*2))
    c.line_to(W+20,H+20);c.close_path();fs(c,col,6)
S,CT=[surf() for _ in range(6)],None
def bg(f):
    s,c=surf();f(c);s.flush();return s
def b_vill(c):pass
def b_room(c):
    grad(c,[(0,hx("241a2c")),(1,hx("4a3030"))]);[line(c,[(0,y),(W,y+10)],5,hx("2c1f2c")) for y in range(110,800,115)]
    for x in(210,980,1710):rr(c,x-34,-20,68,840,6,hx("4b3029"))
    rr(c,-20,20,W+40,62,6,hx("5a392d"));c.set_source_rgb(*hx("5f4636"));c.rectangle(0,820,W,260);c.fill();line(c,[(0,820),(W,820)],8)
    r=random.Random(2)
    for _ in range(90):x=r.random()*W;y=835+r.random()*235;line(c,[(x,y),(x+r.randint(-46,46),y+r.randint(-9,9))],5,hx("8a6a45"))
ROOM=bg(b_room);cuts=[0]+[M[i]["s"]-.3 for i in range(1,6)]
def pt(c,s):c.set_source_surface(s,0,0);c.paint()
def label(c,s,x,y,z,t,t0,col=(1,.95,.82)):
    if t>t0:txt(c,s,x,y,z,col,1,bk((t-t0)/.35))
def scene(c,i,t):
    u=t-cuts[i]
    if i==0:
        k=sm((t-.5)/(wt(0,"gone")-.4));m=lambda a,b:tuple(p+(q-p)*k for p,q in zip(hx(a),hx(b)))
        grad(c,[(0,m("4a4a86","10122e")),(.5,m("e0795a","2a2a56")),(.72,m("ffc46b","4b4272"))]);stars(c,t,k)
        sy=520+260*k;glow(c,1330,sy,420,hx("ffb04a"),.7*(1-k));ell(c,1330,sy,88,88,m("ffd873","d9734a"),6)
        hills(c,650,m("8c8fb5","3a4070"),.5,46);hills(c,770,m("c9cfe6","66709e"),2.2,30)
        for q,(x,y,s) in enumerate(((300,800,1.25),(730,775,.95),(1130,790,1.05),(1620,815,1.4))):
            on=k>.3+q*.13;house(c,x,y,s,on)
            if on:glow(c,x,y-75*s,190*s,hx("ffb347"),.42)
        hills(c,905,m("eef2fb","98a3cc"),4,20);body(c,520+u*88,850,.95,t,hx("4f7a5c"),1,(96,60),look=.6,mouth="flat",beard=hx("8a5a34"))
        snow(c,t,.45+.4*k);label(c,"5:00 PM",W/2,150,150,t,wt(0,"five")-.1,(1,.86,.45))
        label(c,"already dark",W/2,272,66,t,wt(0,"already"))
    elif i==1:
        pt(c,ROOM);b=cl((t-wt(1,"burns"))/3.2)*.72;L=430*(1-b);fx,fy=1010+L*.62,650-L*.79
        rr(c,860,800,300,36,10,hx("7b5236"));line(c,[(1010,800),(1010,640)],26);line(c,[(1010,800),(1010,640)],14,hx("5d6470"));rr(c,968,626,84,42,8,hx("7c8592"))
        line(c,[(1010,650),(fx,fy)],20);line(c,[(1010,650),(fx,fy)],10,hx("c9b98a"));glow(c,fx,fy-40,760+30*sin(t*13),hx("ffa23a"),.5);flame(c,fx,fy,1.25,t)
        y=t>wt(1,"fat")-.2;body(c,520,690,1.55,t,hx("8a4b3c"),0,(96,20),look=.9,mouth="yuck" if y else "flat",eye=.55 if y else 1,hood=hx("3f5a7a"),beard=hx("6b4a2f"),brow=1 if y else 0)
        label(c,"reed",1385,300,96,t,wt(1,"reed")-.05);label(c,"+ animal fat",1465,405,82,t,wt(1,"animal")-.05,(1,.82,.45))
        t0=wt(1,"less")
        if t>t0:
            q=bk((t-t0)/.35);c.save();c.translate(1500,680);c.scale(q,q);ell(c,0,0,112,112,(1,.97,.88),9);v=2*pi*.9*b/.72
            c.new_path();c.move_to(0,0);c.arc(0,0,96,-pi/2,-pi/2+v);c.close_path();c.set_source_rgba(.93,.42,.27,.85);c.fill();line(c,[(0,0),(84*sin(v),-84*math.cos(v))],9);c.restore();txt(c,"under 1 hour",1500,845,62,a=cl((t-t0)*3))
    elif i==2:
        t1=wt(2,"cover")-.35
        if t<t1:
            grad(c,[(0,hx("0f1230")),(1,hx("3b3a6b"))]);stars(c,t);moon(c,380,240);hills(c,860,hx("8791bd"),1,24)
            for x,s in((250,1.1),(620,.9),(1660,1.2)):house(c,x,880,s,1);glow(c,x,880-75*s,170*s,hx("ffb347"),.4)
            poly(c,[(950,1100),(950,300),(1300,300),(1300,1100)],hx("77727f"));[line(c,[(970+((y//70)%2)*60+x,y),(1030+((y//70)%2)*60+x,y)],6,hx("5e5968")) for y in range(620,1080,70) for x in(0,130)]
            poly(c,[(910,310),(1125,90),(1340,310)],hx("6b3a35"));c.new_path();c.arc(1125,440,110,pi,0);c.line_to(1235,590);c.line_to(1015,590);c.close_path();fs(c,hx("1b1a33"))
            a=.42*sin(u*5.2);c.save();c.translate(1125,365);c.rotate(a);c.new_path();c.move_to(-22,10);c.curve_to(-52,60,-50,120,-84,160);c.line_to(84,160);c.curve_to(50,120,52,60,22,10);c.close_path();fs(c,hx("e0a63c"));ell(c,-a*70,172,18,18,hx("8a5d1e"));c.restore()
            q=(u*1.65)%1;[(c.new_path(),c.arc(1125,480,150+260*((q+j/2)%1),(-.35 if sd else pi-.35),(.35 if sd else pi+.35)),c.set_source_rgba(1,.88,.5,.9*(1-(q+j/2)%1)),c.set_line_width(12),c.stroke()) for j in(0,1) for sd in(0,1)];snow(c,t,.6)
        else:
            pt(c,ROOM);d=sm((t-t1-.3)/.8);glow(c,1180,780,700,hx("ff9030"),.55*(1-d));ell(c,1180,850,250,52,hx("4a4552"));[limb(c,[(1080,840),(1280,800)],26,hx("6b4430")),limb(c,[(1080,800),(1280,840)],26,hx("7b5236"))]
            if d<.97:[flame(c,1180+x,825,s*(1-d*.6),t+x) for x,s in((-60,1.3),(55,1.4),(0,2.1))]
            ly=520+265*d;c.new_path();c.move_to(980,ly+60);c.curve_to(1000,ly-130,1360,ly-130,1380,ly+60);c.close_path();fs(c,hx("8d5b45"),8);c.new_path();c.arc(1180,ly-88,40,pi,0);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke()
            body(c,690,700,1.4,t,hx("6f5a8a"),0,(188,(ly-88-700)/1.45+30),look=.8,mouth="flat",hood=hx("a0522d"))
            label(c,"COVER FIRE",1230,150,124,t,t1+.1,(1,.8,.4));t2=wt(2,"french");label(c,"couvre-feu",1230,275,92,t,t2);label(c,"CURFEW",1230,420,170,t,wt(2,"curfew")-.05,(1,.93,.55))
    elif i==3:
        pt(c,ROOM);c.set_source_rgba(.05,.05,.2,.35);c.paint();rr(c,250,320,80,600,14,hx("6b4430"));rr(c,1590,320,80,600,14,hx("6b4430"));rr(c,290,400,1340,170,14,hx("7b5236"));rr(c,310,560,1300,120,40,hx("e9dcc0"))
        P=[(480,hx("7b3f34"),hx("8a5a34"),"smile"),(760,hx("3f6a5a"),None,"flat"),(1000,hx("c08a3a"),None,"smile"),(1190,hx("5a5a92"),None,"flat")];g=wt(3,"guest")-.1;fa=wt(3,"family")-.25
        for j,(x,h,b,mo) in enumerate(P):
            q=ez((t-(cuts[3] if j==0 else fa+j*.13))/.35);s=(1.12,1.05,.78,.7)[j]
            if q>0:head(c,x,790-250*q+6*sin(t*2+j),s,t,h,0,.0 if j in(2,3) and t<g else 1,mo,j,b,cap=1,look=0) if 0 else head(c,x,790-250*q+6*sin(t*2+j),s,t,hood=h,look=(1 if t>g+.15 else 0),eye=1 if j<2 or t>g else 0,mouth="o" if t>g+.15 else mo,seed=j,beard=b,cap=True)
        q=bk((t-g)/.4) if t>g else 0
        if q>0:head(c,1430,810-270*q,1.18,t,hood=hx("5f7a3a"),look=-.7,mouth="smile",seed=9,beard=hx("3a2a26"),cap=True)
        rr(c,280,640,1360,330,40,hx("8c3f3f"),8);[line(c,[(x,650),(x+8*sin(x),960)],7,hx("73302f")) for x in range(430,1600,190)];[line(c,[(290,y),(1630,y)],7,hx("73302f")) for y in(755,865)];rr(c,270,618,1380,66,30,hx("efe3c8"))
        label(c,"the whole family",860,215,100,t,fa+.4);label(c,"...a guest?",1450,325,84,t,g+.35,(1,.82,.45))
    elif i==4:
        a=sm((t-wt(4,"wake")+.25)/.4);t3=wt(4,"first")-.3;q=ez((t-t3)/.5);grad(c,[(0,hx("0b0d26")),(1,hx("26264f"))]);stars(c,t);moon(c,1500,220,86)
        rr(c,560,470-110*q,800,470,20,hx("2a2036"));y=690-110*q;rr(c,620,y+40,680,120,40,hx("8f8aa8"))
        head(c,820,y+8,1.35,t,hood=hx("5b3b46"),eye=1.25*a,mouth="o" if a>.5 else "flat",look=.5*sin(t*1.4)*a,beard=hx("6b4a3a"),cap=True,skin=hx("c79f96"));head(c,1100,y+14,1.25,t,hood=hx("34505a"),eye=1.25*ez((t-wt(4,"wake")-.3)/.3),mouth="o" if a>.9 else "flat",look=-.5*a,seed=5,cap=True,skin=hx("c79f96"))
        rr(c,590,y+110,740,250,36,hx("4d3558"))
        if a<.3:[txt(c,"z",930+j*50+10*sin(t*2+j),y-150-j*62,60+j*22,a=.9) for j in range(3)]
        label(c,"MIDNIGHT",W/2-200,130,120,t,wt(4,"midnight")-.05,(1,.93,.55)) if t<t3 else 0
        if q>0:
            y=810+200*(1-q);rr(c,170,y,1580,130,40,hx("1a1836"),8);se=ez((t-wt(4,"second")+.3)/.5);p=ez((t-wt(4,"between")+.1)/.5)
            rr(c,185,y+14,650*max(q,.12),102,30,hx("5d74c4"),5);txt(c,"FIRST SLEEP",510,y+65,62)
            if se>.1:rr(c,1735-650*se,y+14,650*se,102,30,hx("5d74c4"),5);txt(c,"SECOND SLEEP",1410,y+65,62,a=se)
            if p>.1:rr(c,848,y+14,224,102,30,hx("f2b441"),5,p);txt(c,"AWAKE",960,y+65,54,a=p)
        for j,(w0,s) in enumerate((("prayed","prayed"),("talked","talked"),("visited","visited neighbors"))):label(c,s,(290,430,1560)[j],(330,460,480)[j],(84,84,72)[j],t,wt(4,w0)-.05,(1,.82,.45))
    else:
        grad(c,[(0,hx("0d0f2b")),(1,hx("3c3a6c"))]);stars(c,t);moon(c,1590,330,105);v=sm((t-wt(5,"walk")+.3)/.5);hills(c,800,hx("5a6599"),3+u*.05,34)
        for j,x in enumerate((200,640,1180,1700,2150)):house(c,x-u*34,850,1+.12*(j%3),j%2)
        hills(c,915,hx("a3add4"),1+u*.1,16);x=500+u*42;glow(c,x+130,740,430,hx("ffb347"),.55);body(c,x,775,1.15,t,hx("8a4b3c"),1,(118,-6),look=.7,mouth="smile",hood=hx("3f5a7a"),beard=hx("6b4a2f"));lx,ly=x+136,795;rr(c,lx-28,ly-30,56,76,10,hx("ffd873"));flame(c,lx,ly+36,.55,t);rr(c,lx-34,ly-42,68,18,6,hx("5a4030"));snow(c,t,.7)
        if v<1:label(c,"15 HOURS OF DARKNESS",W/2,140,118*(1),t,wt(5,"fifteen")-.1,(1,.86,.45)) if v==0 else 0
        if v>0:label(c,"ONE WINTER NIGHT",W/2,150,150,t,wt(5,"walk")-.3,(1,.93,.55));label(c,"hour by hour",W/2,275,84,t,wt(5,"hour",0)-.05)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(256*(1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.7)-.12,0,1)*1.6)).astype(np.uint16)[...,None]
sf,cx=surf()
def frame(t):
    i=sum(t>=k for k in cuts)-1;cx.save();u=t-cuts[i];d=(M[i]["e"]+.3-cuts[i]);z=1+.045*u/d;cx.identity_matrix();cx.translate(W/2,H/2);cx.scale(z,z);cx.translate(-W/2,-H/2);scene(cx,i,t);cx.restore();sf.flush()
    f=((arr(sf)[:,:,:3].astype(np.uint16)*VG)>>8).astype(np.uint8);b=min(1,u/.16+.15) if i else min(1,t/.4)
    e=min(1,(END-t)/.6);k=min(b,e);return f if k>=1 else cv2.convertScaleAbs(f,alpha=max(k,0))
if __name__=="__main__":
    if sys.argv[1]=="s":
        T=list(map(float,sys.argv[2:])) or [(cuts[i]+(M[i]["e"]-cuts[i])*q) for i in range(6) for q in(.45,.93)]
        r=[cv2.resize(frame(t),(640,360),interpolation=cv2.INTER_AREA) for t in T];cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print([round(k,1) for k in cuts],END)
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4];p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}",shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/F).tobytes())
        p.stdin.close();assert p.wait()==0
