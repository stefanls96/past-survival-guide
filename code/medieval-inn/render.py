import film as f,json,sys,subprocess,random,math,cv2,numpy as np,cairocffi as C
from film import *
W,H=1080,1920;f.W,f.H=W,H;M=json.load(open("vo.json"))
def merge(i,a,b,n):
    w=M[i]["w"]
    for k in range(len(w)-1):
        if w[k][0]==a and w[k+1][0]==b:w[k:k+2]=[[n,w[k][1]]];return
merge(1,"$13","96","1396");merge(3,"phrase","book","phrasebook");f.M=M
END=M[-1]["e"]+1.0;N=int(END*30)
r0=random.Random(4);f.STAR[:]=[(r0.random()*W,r0.random()*900,r0.random()*2.6+1.2,r0.random()*6) for _ in range(110)]
def grad(c,st,x0=0,y0=0,x1=0,y1=1920,rect=(-60,-60,1200,2040)):
    g=C.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(p,*k,1) for p,k in st];c.set_source(g);c.rectangle(*rect);c.fill()
YL=hx("ffdf7a");OR=(1,.82,.45);RED=hx("ef5b43");GR=hx("7fcf7f");CR=(1,.95,.82)
HOOD=hx("3f5a7a");HB=hx("6b4a2f");TUN=hx("9a4a3a")
TX=[];L=lambda s,x,y,z,t,t0,col=CR,t1=99,rot=0:TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else None
def shadow(c,x,y,rx,ry=26,a=.35):
    c.save();c.translate(x,y);c.scale(rx,ry);g=C.RadialGradient(0,0,.2,0,0,1);g.add_color_stop_rgba(0,0,0,.05,a);g.add_color_stop_rgba(1,0,0,.05,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
def mk_room(fl,win,seed,wall=("4a3b4a","7a5748"),beams=True):
    s,c=surf();grad(c,[(0,hx(wall[0])),(1,hx(wall[1]))],0,0,0,fl);r=random.Random(seed)
    for _ in range(60):
        x,y=r.random()*W,r.random()*fl;c.set_source_rgba(0,0,0,.05);c.rectangle(x,y,60+r.random()*170,6+r.random()*9);c.fill()
    if beams:
        for x in(60,1020):rr(c,x-36,-20,72,fl+20,6,hx("5b3a2c"));[line(c,[(x-14+q*13,60+q*90),(x-14+q*13,fl-120-q*70)],4,hx("472c22")) for q in range(3)]
        rr(c,-20,150,W+40,70,6,hx("6b4532"));[line(c,[(80+q*330,172+q*8),(300+q*330,174+q*8)],4,hx("4c2f24")) for q in range(3)]
        for q in(-1,1):poly(c,[(540+q*444,222),(540+q*444,400),(540+q*404,400),(540+q*290,222)],hx("5b3a2c"))
    if win:
        x,y,w,h=win;rr(c,x-24,y-24,w+48,h+48,10,hx("5b3a2c"));grad(c,[(0,hx("16204a")),(1,hx("4a5a96"))],0,y,0,y+h,(x,y,w,h))
        for _ in range(12):c.set_source_rgba(1,1,.9,.9);c.arc(x+r.random()*w,y+r.random()*h*.7,2+r.random()*2,0,2*pi);c.fill()
        ell(c,x+w*.68,y+h*.32,38,38,hx("f6efcf"),0);line(c,[(x+w/2,y),(x+w/2,y+h)],14,hx("4b3029"));line(c,[(x,y+h/2),(x+w,y+h/2)],14,hx("4b3029"))
    grad(c,[(0,hx("7a5a3e")),(1,hx("4d3628"))],0,fl,0,H,(0,fl,W,H-fl));line(c,[(-9,fl),(W+9,fl)],9)
    for _ in range(int((H-fl)/3)):
        y=fl+14+r.random()**.8*(H-fl);x=r.random()*W;k=.6+1.1*(y-fl)/(H-fl);line(c,[(x,y),(x+r.randint(-60,60)*k,y+r.randint(-10,10)*k)],5*k,r.choice([hx("b89657"),hx("a07d4e"),hx("c9ab6a"),hx("8a6c40")]))
    s.flush();return s
ROOM=mk_room(1130,(650,330,240,280),2);HALL=mk_room(1180,None,5,("6a4634","a06a45"))
def pt(c,s):c.set_source_surface(s,0,0);c.paint()
def flea(c,x,y,s,t,seed=0,look=0,sm_=1,rot=0,arms=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);B=hx("8a4a2a");k=sin(t*9+seed)*6
    for q,(a,b) in enumerate(((-34,26),(-4,34),(26,30))):limb(c,[(a,b),(a-26,b+34+k*(q-1)*.4),(a+2,b+62)],7,hx("5e2f1b"))
    if arms:[limb(c,[(44,4),(74,-18-10*sin(t*8+q)-q*26),(96,-44-14*sin(t*8+q)-q*26)],7,hx("5e2f1b")) for q in(0,1)]
    ell(c,0,0,74,54,B,8)
    c.save();c.new_path();c.save();c.scale(70,50);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
    for q in(-46,-22,2):c.new_path();c.arc(q-40,0,62,-1.1,1.1);c.set_source_rgba(*hx("5e2f1b"),.8);c.set_line_width(7);c.stroke()
    ell(c,-14,-34,40,12,(1,1,1),0,.22);c.restore()
    ell(c,56,-16,36,34,hx("a35a35"),7);[line(c,[(58+q*14,-46),(66+q*24,-78+5*sin(t*7+q+seed))],6) for q in(-1,1)]
    for q in(-1,1):ell(c,56+q*14,-22,12,14,(1,1,1),4);ell(c,56+q*14+look*4,-20,5,7,INK,0)
    if sm_:c.new_path();c.arc(58,-8,13,.15*pi,.85*pi);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.restore()
def rat(c,x,y,s,t,fl=1,col="8b8794",cheese=0,seed=0):
    c.save();c.translate(x,y);c.scale(s*fl,s);K=hx(col);q=sin(t*8+seed)
    c.new_path();c.move_to(-110,20);c.curve_to(-190,40,-200,-40,-250-10*q,-20+22*q);c.set_source_rgb(*INK);c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();c.set_source_rgb(*hx("e0a09a"));c.set_line_width(10);c.stroke()
    c.new_path();c.move_to(-125,50);c.curve_to(-150,-70,-20,-110,50,-60);c.curve_to(110,-40,150,0,160,24);c.curve_to(130,54,60,56,-125,50);c.close_path();fs(c,K,8)
    ell(c,22,-68,32,36,K,8);ell(c,22,-66,17,20,hx("e0a09a"),0);ell(c,78,-22,13,15,(1,1,1),5);ell(c,82,-20,6,8,INK,0);ell(c,160,20+2*q,11,9,hx("e88f8f"),5)
    [line(c,[(142,26+j*7),(190,14+j*15+3*q)],3) for j in(0,1,2)];[ell(c,z,54,20,9,hx("e0a09a"),5) for z in(-70,40)]
    if cheese:poly(c,[(128,20),(212,-6),(212,52),(128,52)],hx("ffd257"),7);[ell(c,a,b,7,7,hx("d9a52f"),0) for a,b in((160,36),(192,18),(188,42))]
    c.restore()
def candle(c,x,y,t,s=1):
    glow(c,x,y-40*s,300*s,hx("ffa23a"),.5);rr(c,x-13*s,y-30*s,26*s,72*s,6,hx("f4ead0"),6);flame(c,x,y-32*s,.62*s,t);ell(c,x,y+44*s,40*s,12*s,hx("7c8592"),6)
def bump(c,xs,y,h,col,w=880,x0=540,t=0):
    c.new_path();c.move_to(x0-w/2,y+300);c.line_to(x0-w/2,y+20)
    for i in range(45):
        x=x0-w/2+w*i/44;c.line_to(x,y+20-sum(k*math.exp(-((x-a)/95)**2) for a,k in xs)*(1+.05*sin(t*2)))
    c.line_to(x0+w/2,y+300);c.close_path();fs(c,col,9)
def bed(c,y,t,P,x0=540,w=900,col="8c3f3f"):
    shadow(c,x0,y+345,w*.62,46,.5);rr(c,x0-w/2,y-330,w,330,34,hx("7b5236"),9);rr(c,x0-w/2+34,y-296,w-68,250,22,hx("65422c"),6)
    for q in(-1,1):rr(c,x0+q*(w/2-6)-30,y-380,60,720,16,hx("8a5d3d"),9);ell(c,x0+q*(w/2-6),y-392,36,34,hx("9a6b46"),8)
    for q in(-1,0,1):rr(c,x0+q*w*.3-w*.145,y-150,w*.29,150,46,hx("efe3c8"),8)
    for j,p in enumerate(P):
        o=dict(p);x=o.pop("x");s=o.pop("s",1.15);dy=o.pop("dy",0);head(c,x,y-85+dy+4*sin(t*2+j),s,t,seed=j*3+1,cap=True,**o)
    bump(c,[(p["x"],70) for p in P],y+40,0,hx(col),w-50,x0,t)
    c.save();c.rectangle(x0-w/2+30,y+90,w-60,250);c.clip()
    for q in range(-4,5):line(c,[(x0+q*105,y+80),(x0+q*118,y+345)],9,hx("a65a4c"))
    for q in(150,235):line(c,[(x0-w/2,y+q),(x0+w/2,y+q)],9,hx("a65a4c"))
    c.restore()
    c.new_path();n=45
    for i in range(n):
        x=x0-(w-50)/2+(w-50)*i/(n-1);c.line_to(x,y+34-sum(62*math.exp(-((x-p["x"])/95)**2) for p in P))
    c.set_source_rgb(*INK);c.set_line_width(52);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*hx("f4ead4"));c.set_line_width(38);c.stroke()
    rr(c,x0-w/2-6,y+318,w+12,50,14,hx("8a5d3d"),9)
A1=dict(hood=hx("3f6a5a"),beard=hx("2f2624"),skin=hx("e3b088"));A2=dict(hood=hx("a8762f"),skin=hx("f0cfae"));HE=dict(hood=HOOD,beard=HB)
def hero(c,x,y,s,t,**k):
    shadow(c,x,y+222*s,130*s,24*s,.5);body(c,x,y,s,t,TUN,**{**dict(hood=HOOD,beard=HB),**k})
def keeper(c,x,y,s,t,arm,mouth="smile",look=-.6,brow=0):
    shadow(c,x,y+222*s,160*s,26*s,.5);body(c,x,y,s,t,hx("5f7a5c"),0,arm,seed=2,hood=hx("d9c9a4"),beard=hx("b0703a"),mouth=mouth,look=look,cap=True,brow=brow)
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-40,20),(40,20),(62,140),(-62,140)],hx("efe6d2"),6);line(c,[(-40,20),(-30,-24)],8,hx("efe6d2"));line(c,[(40,20),(30,-24)],8,hx("efe6d2"));c.restore()
def horse(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);K=hx("a5673f");b=5*sin(t*2);c.translate(0,b)
    poly(c,[(-60,175),(-90,20),(20,-60),(170,60),(190,175)],K,9)
    c.new_path();c.move_to(30,-190);c.curve_to(130,-150,200,-40,190,120);c.line_to(120,90);c.curve_to(110,0,70,-60,20,-100);c.close_path();fs(c,hx("4a2a1e"),8)
    [poly(c,[(q-24,-150),(q-6,-225),(q+22,-150)],K,8) for q in(-28,42)]
    c.new_path();c.move_to(-60,-150);c.curve_to(-20,-190,60,-180,72,-120);c.curve_to(76,-40,50,40,20,96);c.curve_to(-10,140,-90,140,-108,90);c.curve_to(-110,20,-80,-80,-60,-150);c.close_path();fs(c,K,9)
    ell(c,-50,92,58,44,hx("d9a47c"),7);[ell(c,-50+q*24,84,8,11,INK,0) for q in(-1,1)]
    line(c,[(-80,112+4*sin(t*7)),(-22,112-4*sin(t*7))],6)
    for q in(-36,38):
        o=(t*.8)%2.9>.14
        ell(c,q,-88,18,21,(1,1,1),6) if o else line(c,[(q-16,-86),(q+16,-86)],7)
        if o:ell(c,q-6,-84,8,11,INK,0)
    poly(c,[(-20,-196),(40,-190),(20,-110),(4,-130),(-8,-104)],hx("4a2a1e"),7);c.restore()
w=wt
SH=[0,M[1]["s"]-.12,w(1,"no")-.15,M[2]["s"]-.12,w(2,"rats")-.12,w(2,"but")-.12,M[3]["s"]-.12,M[4]["s"]-.12,w(4,"ouch")-.12,w(4,"scratched")-.3,M[5]["s"]-.12,w(5,"because")-.12,M[6]["s"]-.12,w(6,"so")-.1,w(6,"or")-.1]
def scene(c,i,t):
    """returns light list [(x,y,r,strength)], ambient"""
    u=t-SH[i]
    if i==0:
        pt(c,ROOM);s=w(0,"two" if any(q[0]=="two" for q in M[0]["w"]) else "these")-.1;a=ez((t-s)/.25)
        bed(c,1010,t,[dict(x=400,look=-.8+.9*a if a else 0,eye=1.15*a,mouth="smile" if a>.5 else "flat",s=1.25,**A1),dict(x=880,look=-.9,eye=1.15*ez((t-s-.18)/.25),mouth="smile" if t>s+.3 else "flat",s=1.08,**A2)],640,840)
        hero(c,118,1200,1.2,t,seed=1,arm=(118,-6),look=.9,mouth="o" if a>.3 else "flat",brow=a*1.2);candle(c,118+118*1.2,1165,t,1.1)
        if t<s:
            k=1+.06*sin(t*9);TX.append(("YOUR BED",640,420,150*k,t,-1,YL,0));c.new_path();q=14*sin(t*9);P=[(610,560+q),(670,560+q),(670,680+q),(720,680+q),(640,780+q),(560,680+q),(610,680+q)];poly(c,P,YL,9)
        else:L("+ 2 STRANGERS",600,430,128,t,s,OR)
        return [(290,1050,900,1.15)],.40
    if i in(1,2):
        pt(c,HALL);rr(c,60,430,300,750,20,hx("4a2f24"),10);[line(c,[(60+q*75,440),(60+q*75,1175)],6,hx("382218")) for q in(1,2,3)];ell(c,320,820,17,17,hx("c9a04a"),7)
        rr(c,690,560,300,22,6,hx("5b3a2c"),8);[(rr(c,720+q*92,480,56,80,10,hx(k),7)) for q,k in enumerate(("8a9a5c","b86a42","7c8592"))]
        n=t>SH[2];hero(c,300,1020,1.5,t,look=.8,mouth="flat" if t<w(1,"very") else "yuck",arm=(70,120),brow=-.6)
        keeper(c,760,960,1.75,t,(110,-70+12*sin(t*8)) if n else (100,60),"talk" if u<9 else "smile",-.7)
        L("1396",540,330,230,t,w(1,"1396")-.1,YL,SH[2])
        for q,(s,k,y) in enumerate((("NO FLEAS",w(1,"fleas"),270),("NO LICE",w(1,"lice"),395),("VERY CLEAN",w(1,"very"),520))):
            if t>k-.15:L(s,560,y,112,t,k-.15,GR);TX.append(("✓",0,0,0,t,k,(190 if q<2 else 145,y),0))
        tj=w(1,"clean")-.05
        if t>tj:
            q=(t-tj)/1.1;x=-60+1250*q;y=1270-abs(sin(q*pi*2.5))*420;flea(c,x,y,.85,t,rot=.5*math.cos(q*pi*5),look=1)
        return [(540,300,1150,1.0),(760,900,700,.5)],.55
    if i==3:
        pt(c,ROOM);keeper(c,540,820,1.7,t,(105,40),"talk",.3 if t<w(2,"mice") else -.8,.8)
        for j,(x,y,s) in enumerate(((170,1230,.9),(420,1290,.75),(760,1260,.85),(960,1200,.7))):
            q=bk((t-w(2,"mice")+.1-j*.07)/.3);rat(c,x,y+260*(1-q),s*max(q,.01),t,1 if j%2 else -1,"b39a86",seed=j) if t>w(2,"mice")-.1+j*.07 else 0
        L("MICE",540,400,220,t,w(2,"mice")-.1,OR);return [(540,1000,950,1.1)],.42
    if i==4:
        pt(c,ROOM);q=bk(u/.3);rat(c,500,1000,3.1*max(q,.01),t,1,"77727f");L("RATS",540,470,300,t,SH[4]+.03,RED);return [(540,900,900,1.2)],.3
    if i==5:
        pt(c,ROOM);k=w(2,"traps")-.05;keeper(c,300,860,1.55,t,(120,-60),"smile",.7)
        rr(c,470,1190,470,40,10,hx("a87a4a"),8);a=ez((t-k)/.12);ang=-2.5+2.45*a;c.save();c.translate(700,1186);c.rotate(ang);rr(c,0,-9,190,18,6,hx("9aa6b2"),6);c.restore()
        rat(c,630+70*ez((t-k+.1)/.3) if t>k else 640+60*sm(u/1),(1140 if t<k else 1120),1.35,t,1,"77727f",1 if t>k-.25 else 0)
        L("TRAPS SET",540,400,170,t,k-.25,GR,k+.25);L("...sort of",540,400,170,t,k+.25,OR);return [(600,1050,950,1.1)],.42
    if i==6:
        s_=("5a3d2c","3a271e");grad(c,[(0,hx("33222a")),(1,hx("6b4632"))]);[line(c,[(0,y),(W,y+9)],7,hx("4a3024")) for y in range(1180,1920,120)];shadow(c,540,1200,560,60,.6)
        c.save();c.translate(540,860);z=.7+.3*bk(u/.4);c.scale(z,z);c.rotate(-.03+.01*sin(t*2));rr(c,-470,-330,940,660,20,hx("7a3b2c"),10)
        for q in(-1,1):
            c.new_path();c.move_to(0,-290);c.curve_to(q*150,-330,q*330,-310,q*440,-300);c.line_to(q*440,300);c.curve_to(q*330,290,q*150,270,0,310);c.close_path();fs(c,hx("f1e2bd"),7)
        r=random.Random(3)
        for q in range(9):
            y=-160+q*46;line(c,[(-390,y),(-390+300+r.randint(-60,30),y+3)],9,hx("8a6a4a"))
            if q>4:line(c,[(70,y),(70+290+r.randint(-70,20),y-3)],9,hx("8a6a4a"))
        rr(c,-400,-265,80,80,8,hx("b5382e"),6);txt(c,"M",-360,-225,62,YL)
        rr(c,70,-265,300,270,10,hx("8fb0c9"),7);rr(c,95,-130,250,60,20,hx("efe3c8"),5);head(c,165,-135,.52,t,seed=1,cap=True,**HE);head(c,265,-135,.48,t,seed=5,cap=True,**A1);rr(c,85,-100,270,95,16,hx("8c3f3f"),6)
        c.restore();L("REAL BOOK",540,370,170,t,w(3,"real")-.15,YL);L("ENGLISH  >  FRENCH",540,1290,104,t,w(3,"teach")-.1,OR);return [(540,820,1000,1.15)],.42
    if i in(7,9):
        pt(c,ROOM);sc=i==9;q=sin(t*34)*(9 if sc else 0);kk=.6 if sc else 0
        bed(c,1010,t,[dict(x=235,look=.9*(sc or t>w(4,"say")),eye=1 if sc or t>w(4,"say") else 0,mouth="yuck" if sc else "flat",brow=-1 if sc else 0,s=1.15,**A1),dict(x=540+q,look=0,eye=1.1,mouth="o" if sc else "flat",brow=1.2 if sc else .4,s=1.28,dy=-14,**HE),dict(x=845,look=-.9,eye=1 if sc else 0,mouth="flat",brow=-1 if sc else 0,s=1.05,**A2)])
        if sc:
            for z in(-1,1):limb(c,[(540+z*150+q,1060),(540+z*165+q,960),(540+z*90+q,905+22*sin(t*34+z))],30,hx("e9dcc0"));ell(c,540+z*88+q,900+22*sin(t*34+z),20,20,SK,6)
            for j in range(6):
                a=(t*1.2+j/6)%1;flea(c,540+(j-2.5)*150*(.6+a*.7),940-330*sin(pi*a)-40,.34,t,j,rot=a*3-1.5)
            L("SCRATCH!",300,420,130,t,w(4,"scratched")-.1,YL,rot=-.12);L("SCRATCH!",770,560,130,t,w(4,"scratched")+.35,OR,rot=.1)
        else:L("LESSON 1:",540,380,120,t,w(4,"teaches")-.1,CR);L("IN BED",540,520,190,t,w(4,"bed")-.45,YL)
        return [(540,820,900,1.15)],.40
    if i==8:
        grad(c,[(0,hx("e7b48a")),(1,hx("c98d66"))]);r=random.Random(5)
        for _ in range(26):x,y=r.random()*W,520+r.random()*1000;c.new_path();c.move_to(x,y);c.curve_to(x+8,y-60,x+36,y-90,x+60+8*sin(t*2+x),y-120);c.set_source_rgb(*hx("6b4a2f"));c.set_line_width(8);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        hop=abs(sin(u*5.5))*70;shadow(c,540,1215,300-hop,40,.4);flea(c,520,1010-hop,3.3,t,look=-1 if t<w(4,"biting") else 1,arms=1)
        rr(c,60,300,960,250,60,(1,.98,.92),10);poly(c,[(300,543),(400,543),(300,640)],(1,.98,.92),9);line(c,[(312,540),(388,540)],16,(1,.98,.92))
        TX.append(("les puces me mordent fort!",540,385,76,t,-1,hx("ffdf7a"),0));L("these fleas are biting me!",540,480,64,t,w(4,"fleas")-.3,CR);return [(540,900,1300,1.0)],.8
    if i==10:
        pt(c,ROOM);rb=t>w(5,"rub")-.15;q=sin(t*13)*26
        rr(c,150,1010,330,60,12,hx("8a5d3d"),9);[limb(c,[(x,1070),(x-(8 if x<300 else -8),1240)],26,hx("7b5236")) for x in(185,445)]
        shadow(c,520,1270,520,40,.5);limb(c,[(330,985),(560,1000),(640,1170)],58,SK)
        c.new_path();c.move_to(500,1080);c.line_to(860,1080);c.line_to(820,1270);c.line_to(540,1270);c.close_path();fs(c,hx("9a6b46"),9);ell(c,680,1080,180,38,hx("7fc0dc"),8);line(c,[(516,1150),(844,1150)],14,hx("5d6470"));line(c,[(532,1215),(828,1215)],14,hx("5d6470"))
        limb(c,[(330,985),(590,960),(690,1075)],58,SK)
        c.save();c.translate(300,850);c.scale(1.5,1.5);poly(c,[(-52,-28),(52,-28),(76,110),(-76,110)],TUN);hx_=(215+q*.4,60+q) if rb else (190,30+q*.5);limb(c,[(54,10),(140,60),hx_],26,TUN);ell(c,*hx_,18,18,SK,6)
        rr(c,hx_[0]-30,hx_[1]-6,70,46,14,(.95,.92,.85),6) if rb else 0
        head(c,0,-88,1,t,look=.9,mouth="smile" if not rb else "yuck",brow=0,**HE);c.restore()
        for j in range(5):
            a=(t*1.1+j/5)%1;ell(c,600+j*44,1060-150*sin(pi*a),10,13,hx("a9dcef"),4) if not rb else 0
        L("1. WASH",690,350,140,t,w(5,"wash")-.1,hx("9fdcf5"));L("2. RUB",690,500,140,t,w(5,"rub")-.1,YL);return [(400,850,950,1.15)],.44
    if i==11:
        k=sm((t-w(5,"waiting")+.25)/.7);c.save();c.translate(0,-930*k);pt(c,ROOM)
        limb(c,[(430,-300),(430,1040)],64,SK);limb(c,[(640,-300),(640,1040)],64,SK);ell(c,455,1062,86,38,SK,8);ell(c,665,1062,86,38,SK,8)
        c.set_source_rgb(*hx("2a1a18"));c.rectangle(0,1180,W,1700);c.fill();r=random.Random(8)
        for _ in range(260):x=r.random()*W;y=1090+r.random()*150;line(c,[(x-70,y),(x+70,y+r.randint(-34,34))],9,r.choice([hx("b89657"),hx("9c7a48"),hx("d0b272"),hx("80633a")]))
        for j in range(16):
            x=150+(j%4)*250+(90 if (j//4)%2 else -20)+r.randint(-24,24);y=1560+(j//4)*205+r.randint(-26,26);b=abs(sin(t*6+j))*18;flea(c,x,y-b,(1.0,1.25,.85)[j%3],t,j,look=0,arms=j%2)
        c.restore();L("UNDER THE RUSHES",540,430,112,t,w(5,"under")-.15,YL);L("they wait.",540,430,120,t,w(5,"waiting"),RED,w(5,"under")-.15);return [(540,850,1050,1.15)],.42
    if i==12:
        pt(c,ROOM);bed(c,1010,t,[dict(x=235,eye=0,mouth="smile",s=1.15,**A1),dict(x=540,look=.8*sin(t*2.2),eye=1.1,mouth="yuck",brow=1,s=1.25,dy=-10,**HE),dict(x=845,eye=0,mouth="smile",s=1.05,**A2)])
        for j in range(3):a=(t*.6+j/3)%1;TX.append(("z",860+j*20+60*a,850-260*a,70+50*a,t,-1,CR,0))
        k=ez((t-w(6,"sharing"))/.4);limb(c,[(330,1080),(430,1050),(330+240*k,1040)],34,hx("3f6a5a")) if k>0 else 0;ell(c,330+240*k,1040,24,22,A1["skin"],7) if k>0 else 0
        L("TOTALLY NORMAL",540,430,116,t,w(6,"normal")-.4,GR);return [(540,820,900,1.1)],.42
    a=i==14;pt(c,ROOM)
    c.save();c.rectangle(0,0,W,760);c.clip();c.translate(0,-250);bed(c,790,t,[dict(x=330,look=.3,eye=1.1,mouth="smile",s=1.15,**A1),dict(x=850,look=-.5,eye=1.1,mouth="smile",s=1.05,**A2)],590,860);c.restore()
    if a:
        q=ez(u/.35);c.save();c.translate(W*(1-q),0);c.rectangle(0,775,W,1200);c.clip();grad(c,[(0,hx("5a4030")),(1,hx("8a6440"))],0,775,0,1350);r=random.Random(4)
        [line(c,[(x,775),(x,1220)],9,hx("453022")) for x in range(60,1080,150)];c.set_source_rgb(*hx("b8954f"));c.rectangle(0,1220,W,800);c.fill();[line(c,[(x:=r.random()*W,y:=1225+r.random()*420),(x+r.randint(-80,80),y+r.randint(-22,22))],8,r.choice([hx("d9b866"),hx("94763e")])) for _ in range(150)]
        horse(c,340,1130,1.05,t);horse(c,790,1150,.95,t+1.3);[rr(c,-30,yy_,W+60,44,8,hx("8a5d3d"),9) for yy_ in(1255,1340)];[rr(c,xx_,1225,50,210,8,hx("9a6b46"),9) for xx_ in(40,565,1000)];c.restore();line(c,[(0,768),(W,768)],18)
        L("BED?",870,250,150,t,-1,YL);L("HORSES?",560,850,112,t,SH[14]+.15,OR)
    else:
        c.save();c.rectangle(0,768,W,H);c.clip();c.translate(0,60);pt(c,ROOM);hero(c,480,1125,1.25,t,seed=1,arm=(118,-6),look=.2,mouth="yuck",brow=1);candle(c,480+118*1.25,1095,t,1.1);c.restore();line(c,[(0,768),(W,768)],18);L("WOULD YOU GET IN?",540,860,100,t,w(6,"would")-.1,YL)
    return [(540,480,900,1.1)]+([(540,1080,900,1.1)]),.48
TXT=["This is your bed for tonight. And these two strangers come with it.","It is 1396. The innkeeper promises you: no fleas. No lice. Very clean.","Then he mentions the mice. And the rats. But relax, he has set traps.","This is not a joke. It is from a real phrasebook, written to teach English travellers French.","And it teaches you what to say in bed. Like: ouch, these fleas are biting me! I scratched my back until it bled.","The advice? Wash your legs, and rub them well. Because the fleas are waiting in the dust, under the rushes on the floor.","And in a busy inn, sharing a bed with strangers was normal. So, honestly. Would you get in? Or sleep with the horses?"]
CH=[]
for m,T in zip(M,TXT):
    ws=T.split();assert len(ws)==len(m["w"]),(T,m["w"]);q=[]
    for i,(a,(_,ts)) in enumerate(zip(ws,m["w"])):
        q.append((a.upper(),ts));last=i+1==len(ws);n=len(" ".join(x for x,_ in q))
        if last or a[-1] in ".?!:" or a[-1]=="," and n>7 or n+1+len(ws[i+1])>(26 if i+2==len(ws) else 19):CH.append([q[0][1],m["e"]+.25 if last else m["w"][i+1][1],q]);q=[]
Q=4;yy,xx=np.mgrid[0:H//Q,0:W//Q].astype(np.float32)*Q
def light(Ls,amb,t):
    m=np.full(yy.shape,amb,np.float32)
    for j,(x,y,r,k) in enumerate(Ls):d=np.sqrt((xx-x)**2+(yy-y)**2)/r;m+=(k*(1+.035*sin(t*11+j)+.025*sin(t*23)))*np.exp(-(d*1.45)**2)
    m=np.clip(m,0,1.12);b=np.dstack([np.minimum(1.1,m*.80+.20*np.minimum(1,amb+.25)),m*.95+.02,m]);return cv2.resize((np.clip(b,0,1.15)*200).astype(np.uint8),(W,H),interpolation=1)
sf,cx=surf()
def words(c,q,t,y=1465):
    c.select_font_face("Lilita One");z=88;c.set_font_size(z);s=" ".join(a for a,_ in q);tw=c.text_extents(s)[4]+.09*z*(len(q)-1)
    if tw>960:z*=960/tw;c.set_font_size(z);tw=960
    x=W/2-tw/2;sp=c.text_extents(" ")[4]+.09*z
    for j,(a,ts) in enumerate(q):
        on=ts-.05<=t and (j+1==len(q) or t<q[j+1][1]-.05);wd=c.text_extents(a)[4];k=1+(.09*(1-cl((t-ts)/.18)) if on else 0);txt(c,a,x+wd/2,y,z,YL if on else (1,1,1),k=k);c.set_font_size(z);x+=wd+sp
def frame(t):
    i=sum(t>=k for k in SH)-1;u=t-SH[i];d=(SH+[END])[i+1]-SH[i];TX.clear()
    pz=(.07*(1-ez(u/.22)) if i else 0);z=1.01+.05*u/d+pz
    if i==0:z+=.10*ez((t-w(0,"two")+.1)/.18)
    cx.identity_matrix();cx.translate(W/2,900);cx.scale(z,z);cx.translate(-W/2,-900);Ls,amb=scene(cx,i,t);sf.flush()
    a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),light(Ls,amb,t),scale=1/200.);a[:,:,:3]=b;sf.mark_dirty();cx.identity_matrix()
    for s,x,y,zz,tt,t0,col,rot in TX:
        if s=="✓":
            px,py=col;k=bk((tt-t0)/.3)
            if k>0:cx.save();cx.translate(px,py);cx.scale(k,k);line(cx,[(-34,2),(-8,30),(40,-34)],36);line(cx,[(-34,2),(-8,30),(40,-34)],19,GR);cx.restore()
            continue
        cx.save();cx.translate(x,y);cx.rotate(rot);txt(cx,s,0,0,zz,col,1,bk((tt-t0)/.3) if t0>=0 else 1);cx.restore()
    for a0,b0,q in CH:
        if a0-.06<=t<b0-.06:words(cx,q,t);break
    sf.flush();return cv2.cvtColor(arr(sf),cv2.COLOR_BGRA2RGB)
def enc(a,b,o):
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p tmp_{o}",shell=True,stdin=subprocess.PIPE)
    for i in range(a,min(b,N)):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();assert p.wait()==0;import os;os.rename("tmp_"+o,o)
if __name__=="__main__":
    if sys.argv[1]=="s":
        T=[float(x) for x in sys.argv[2:]] or [0]+[SH[i]+((SH+[END])[i+1]-SH[i])*.88 for i in range(15)];r=[cv2.resize(frame(t),(405,720),interpolation=3) for t in T]
        while len(r)%4:r.append(r[0]*0)
        for k in range(0,len(r),8):cv2.imwrite(f"st{k//8}.jpg",cv2.cvtColor(np.vstack([np.hstack(r[j:j+4]) for j in range(k,min(k+8,len(r)),4)]),cv2.COLOR_RGB2BGR))
        print(END,N,[round(x,1) for x in SH])
    else:enc(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
