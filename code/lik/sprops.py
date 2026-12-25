from glumci import *
def bgw(c,cols):q=random.Random(7);[soft(c,q.random()*1300-100,q.random()*1900,200+q.random()*200,160+q.random()*200,hx(q.choice(cols)),.35) for _ in range(26)]
def office(wall_,pan,fl,trim):
    def fn(c):
        wc=hx(wall_);c.rectangle(-100,-100,1300,1400);c.set_source_rgb(*wc);c.fill();[tap(c,[(x,-100),(x+3,300),(x,700)],12,lic(wc,.25),.35,1,1) for x in range(-60,1200,74)];q=random.Random(3);[soft(c,q.random()*1200,q.random()*700,200,200,q.choice([lic(wc,.4),shc(wc,.4)]),.35) for _ in range(12)]
        pc=hx(pan);c.rectangle(-100,690,1300,520);c.set_source_rgb(*pc);c.fill();tr=hx(trim);wood(c,-100,668,1300,38,tr,0,2);wood(c,-100,1170,1300,50,tr,0,2)
        for x in range(-90,1200,200):c.rectangle(x,740,166,400);c.set_source_rgb(*shc(pc,.22));c.fill();c.rectangle(x+16,756,134,368);c.set_source_rgb(*lic(pc,.10));c.fill();c.rectangle(x,740,166,400);c.set_source_rgb(*shc(pc,.5));c.set_line_width(6);c.stroke()
        for x,w_,h in((110,210,250),(760,230,190)):c.rectangle(x,390-60,w_,h);c.set_source_rgb(*hx("caa04c"));c.fill();grad(c,[(0,"a8c4d8"),(.6,"e8d8b0"),(1,"7a9a6a")],(x+18,348,w_-36,h-36));fillp(c,[(x+18,348+(h-36)*.7),(x+w_*.4,348+(h-36)*.42),(x+w_*.65,348+(h-36)*.66),(x+w_-18,348+(h-36)*.5),(x+w_-18,348+h-36),(x+18,348+h-36)],hx("6a8a6a"));c.rectangle(x,330,w_,h);c.set_source_rgb(*hx("7a5420"));c.set_line_width(6);c.stroke()
        floor(c,1215,hx(fl))
    return fn
def lisbon(c):
    wc=hx("eec488");c.rectangle(-100,-100,1300,1500);c.set_source_rgb(*wc);c.fill();q=random.Random(3);[soft(c,q.random()*1200,q.random()*1200,220,200,q.choice([lic(wc,.5),hx("d89a5c")]),.4) for _ in range(18)]
    x,y,w_,h=60,420,330,400;window(c,x,y,w_,h,("6ab0e0","b4dcf0","f0e8d0"),0,hx("9a6238"));c.save();c.rectangle(x,y,w_,h);c.clip();soft(c,x+240,y+90,100,100,(1,.98,.8),.9);c.new_path();E(c,x+240,y+90,34,34);c.set_source_rgb(1,.97,.8);c.fill();c.rectangle(x,y+240,w_,60);c.set_source_rgb(*hx("4a94bc"));c.fill()
    for k,(a,hh,cc) in enumerate(((0,130,"f6ead0"),(80,170,"f0c8a0"),(165,120,"f8f0e0"),(240,160,"f2d0b0"))):b=y+h-hh+10;c.rectangle(x+a,b,92,200);c.set_source_rgb(*hx(cc));c.fill();fillp(c,[(x+a-8,b+4),(x+a+46,b-40),(x+a+100,b+4)],hx("c8583a"));[(c.rectangle(x+a+18+m*34,b+26,18,28),c.set_source_rgb(*hx("5a7a94")),c.fill()) for m in(0,1)]
    c.restore();wood(c,x+w_/2-7,y,14,h,hx("9a6238"),1,2);wood(c,x,y+h/2-7,w_,14,hx("9a6238"),0,2);floor(c,1215,hx("b07a4c"))
def night(c):grad(c,[(0,"1e2450"),(1,"3a3a6e")],(-100,-100,1300,2200));bgw(c,["2a3468","4a4884","161a40"])
def high(c):
    grad(c,[(0,"86bce0"),(.6,"dceef0")],(-100,-100,1300,1300));[cloud(c,x,y,s) for x,y,s in((200,260,320),(860,470,340),(620,180,240))];fillp(c,[(-100,980),(160,600),(420,860),(720,520),(1180,900),(1180,1300),(-100,1300)],hx("8aa8a4"));fillp(c,[(-100,1080),(220,840),(520,1020),(840,820),(1180,1020),(1180,1400),(-100,1400)],hx("7a9e6e"));[soft(c,x,y,120,50,hx("a878a8"),.6) for x,y in((200,930),(560,1040),(860,900),(1000,1010))];grad(c,[(0,"8ab86a"),(1,"4a7a4a")],(-100,1120,1300,900));q=random.Random(4);[tap(c,[(x:=q.random()*1200-50,y:=1140+q.random()*760),(x+4,y-14),(x+12,y-26)],5,q.choice([hx("a8d084"),hx("5a8a50")]),.8) for _ in range(260)]
def seabg(c):
    grad(c,[(0,"8cc0e4"),(.45,"e4eee4")],(-100,-100,1300,1400));[cloud(c,x,y,s) for x,y,s in((220,480,300),(840,560,320),(600,230,260))];sea(c,960)
def sea(c,y):
    grad(c,[(0,"5aa8c8"),(.4,"3a86ae"),(1,"1e5076")],(-100,y,1300,1300));q=random.Random(5)
    for _ in range(120):a=q.random();b=y+20+a**1.4*1000;x=q.random()*1300-100;l=30+a*110;tap(c,[(x,b),(x+l/2,b-5),(x+l,b)],4+a*6,q.choice([hx("a8dcec"),hx("2a6a94"),hx("7ac0d8")]),.6)
def dday(c):
    grad(c,[(0,"8a9ab4"),(.6,"e8d4b4")],(-100,-100,1300,1000));[cloud(c,x,y,s,hx("d8d8e0"),hx("9aa2b8")) for x,y,s in((200,420,360),(820,360,400),(520,620,300))];sea(c,780);grad(c,[(0,"ecd4a0"),(1,"b89060")],(-100,1150,1300,900));tap(c,[(-100,1150),(300,1140),(700,1158),(1200,1146)],20,(1,1,1),.9,1,1);q=random.Random(6);[soft(c,q.random()*1200,1170+q.random()*700,120,26,q.choice([hx("fae8c0"),hx("a07c50")]),.5) for _ in range(30)]
def field(c):
    grad(c,[(0,"9ac8e4"),(.6,"f0ead0")],(-100,-100,1300,1200));[cloud(c,x,y,s) for x,y,s in((220,560,300),(860,480,300))];fillp(c,[(-100,880),(200,820),(500,860),(860,800),(1200,860),(1200,1200),(-100,1200)],hx("86a878"));grad(c,[(0,"a8c47c"),(1,"5a864e")],(-100,880,1300,1100));q=random.Random(4);[tap(c,[(x:=q.random()*1200-50,y:=910+q.random()*980),(x+4,y-14),(x+12,y-26)],5,q.choice([hx("c4dc94"),hx("6a9a54")]),.8) for _ in range(260)]
def yard(c):
    night(c);soft(c,860,420,220,220,(1,.98,.86),.5);c.new_path();E(c,860,420,60,60);c.set_source_rgb(*hx("fffbe2"));c.fill();fillp(c,[(-100,1080),(300,1030),(700,1060),(1200,1010),(1200,2100),(-100,2100)],hx("3e6656"));q=random.Random(4);[tap(c,[(x:=q.random()*1200-50,y:=1100+q.random()*800),(x+4,y-14),(x+12,y-26)],5,q.choice([hx("5a8a6a"),hx("2e5248")]),.8) for _ in range(200)]
    for x,k in((90,1),(1010,-1)):tap(c,[(x,1100),(x+k*10,860),(x+k*50,640)],30,hx("2a2640"),1,1,.3);[tap(c,[(x+k*14,860-m*50),(x+k*(80+m*10),760-m*60),(x+k*(120+m*8),770-m*70)],12,hx("2a2640"),1,1,0) for m in range(3)]
def medal(c,x,y,s,kind,t):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.05*sin(t*2.6+kind))
    if kind==0:
        obj(c,lambda:c.rectangle(-32,-150,64,120),hx("34303c"),hx("16141c"),5,lambda:((c.rectangle(-18,-150,8,120),c.set_source_rgb(.95,.95,.95),c.fill()),(c.rectangle(10,-150,8,120),c.set_source_rgb(.95,.95,.95),c.fill())))
        P=[(-16,-12),(-34,-62),(34,-62),(16,-12),(66,-32),(66,36),(16,16),(34,66),(-34,66),(-16,16),(-66,36),(-66,-32)]
        obj(c,lambda:(path(c,P),c.close_path()),hx("d4d8e0"),hx("16141c"),5);c.save();c.scale(.80,.80);c.new_path();path(c,P);c.close_path();c.set_source_rgb(*hx("2a2832"));c.fill();soft(c,-30,-30,40,30,(1,1,1),.35);c.restore()
    else:
        obj(c,lambda:c.rectangle(-32,-150,64,120),hx("e8829a"),hx("7a2a40"),5,lambda:(c.rectangle(-8,-150,16,120),c.set_source_rgb(.98,.95,.95),c.fill()));gd=hx("f0c04c")
        for k in range(5):c.save();c.rotate(k*2*pi/5);obj(c,lambda:(path(c,[(-12,-14),(-30,-70),(0,-58),(30,-70),(12,-14)]),c.close_path()),gd,hx("6a4410"),5,lambda:soft(c,-10,-50,20,24,(1,1,.85),.9));c.restore()
        obj(c,lambda:E(c,0,0,28,28),hx("e0685e"),hx("6a4410"),5,lambda:soft(c,-8,-8,12,10,(1,1,1),.8))
    c.restore()
def ghost(c,x,y,s,t,a=1,k=0,widow=0):
    """agent that does not exist: see-through, dotted outline, question mark. y = ground"""
    if s<=0 or a<=0:return
    c.save();c.translate(x,y+8*sin(t*2.2+x));c.scale(s,s);c.push_group();col=[hx("a8b4e8"),hx("b8d0ec"),hx("c8b4e4")][k%3]
    def body():
        path(c,[(-96,0),(-150,-10),(-140,-190,-150,-330,-84,-372),(-40,-396,40,-396,84,-372),(150,-330,140,-190,150,-10)]);c.close_path();E(c,0,-470,84,94)
        if widow:path(c,[(-100,-420),(-130,-520,-60,-600,0,-600),(60,-600,130,-520,100,-420),(130,-300,140,-200,130,-120),(60,-160,-60,-160,-130,-120),(-140,-200,-130,-300,-100,-420)]);c.close_path()
        elif k%3==0:path(c,[(-138,-522),(-80,-544,-86,-640,-40,-646),(0,-636,60,-660,84,-626),(94,-560,90,-544,140,-522),(60,-496,-60,-496,-138,-522)]);c.close_path()
        elif k%3==1:path(c,[(-100,-510),(-130,-570,-60,-606,0,-606),(70,-606,120,-570,104,-510),(130,-500),(60,-490,-40,-494,-100,-510)]);c.close_path()
        else:path(c,[(-90,-500),(-96,-590,-40,-616,0,-616),(50,-616,96,-590,90,-500)]);c.close_path()
    c.new_path();body();c.set_source_rgba(*col,.72);c.fill();c.save();c.new_path();body();c.clip();soft(c,-110,-200,120,320,hx("6a70b0"),.5);soft(c,50,-440,80,160,(1,1,1),.6);c.restore();c.new_path();body();c.set_source_rgba(*hx("f4f4ff"),.95);c.set_line_width(7/s**.4);c.set_dash([22,15],t*20);c.stroke();c.set_dash([])
    txt(c,"?",0,-452,130,(1,1,1));c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def bookp(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:c.rectangle(-112,-142,236,296),hx("f8f0dc"),hx("5a3a2a"),3);obj(c,lambda:c.rectangle(-120,-150,236,296),hx("c0392f"),hx("4a1014"),3.4,lambda:(soft(c,90,120,160,140,hx("7a1c20"),.7),c.rectangle(-120,-150,22,296),c.set_source_rgb(*hx("8a2420")),c.fill()));txt(c,"VISIT",8,-92,50,YL);txt(c,"ENGLAND",8,-40,40,(1,1,1))
    obj(c,lambda:c.rectangle(-16,24,48,96),hx("ead6a8"),hx("4a1014"),2.6,lambda:soft(c,30,90,20,60,hx("b08a5a"),.8));obj(c,lambda:(path(c,[(-20,24),(8,-6),(36,24)]),c.close_path()),hx("6a8a9a"),hx("4a1014"),2.6);obj(c,lambda:E(c,8,52,15,15),(1,1,1),hx("4a1014"),2.4);tap(c,[(8,52),(8,42)],3,hx("33242a"),1,1,1);tap(c,[(8,52),(15,54)],3,hx("33242a"),1,1,1);c.restore()
def coin(c,x,y,s,t,j=0):
    k=max(.12,abs(cos(t*7+j)));obj(c,lambda:E(c,x,y,24*s*k,24*s),hx("f4c84e"),hx("6a4410"),3.4,lambda:(soft(c,x+8*k,y+10,16*s,14*s,hx("b87a1c"),.8),soft(c,x-8*k,y-9,9*s,7*s,(1,1,.9),.95)))
def desk(c,y):
    w_=hx("a06a42");obj(c,lambda:c.rectangle(-60,y,1200,58),w_,hx("3c2016"),5,lambda:(c.rectangle(-60,y+36,1200,24),c.set_source_rgb(*hx("6f4428")),c.fill(),[tap(c,[(-60,y+8+k*11),(540,y+12+k*11),(1140,y+7+k*11)],3,hx("7a4c2c"),.6,1,1) for k in range(3)]));grad(c,[(0,hx("7a4c30")),(1,hx("4a2c20"))],(-60,y+58,1200,900));tap(c,[(-60,y+60),(540,y+63),(1140,y+60)],7,hx("3c2016"),1,1,1)
    for x in(80,580):c.rectangle(x,y+110,420,230);c.set_source_rgb(*hx("8a583a"));c.fill();c.rectangle(x,y+110,420,230);c.set_source_rgb(*hx("3c2016"));c.set_line_width(5);c.stroke();obj(c,lambda:E(c,x+210,y+225,30,13),hx("dcaa48"),hx("4a3010"),4)
def paperp(c,x,y,w_,h,rot=0,lines=5,head_=None):
    c.save();c.translate(x,y);c.rotate(rot);obj(c,lambda:c.rectangle(-w_/2,-h/2,w_,h),hx("fdf5e2"),hx("6a5040"),4,lambda:soft(c,w_*.4,h*.4,w_*.5,h*.4,hx("d8c4a0"),.6));[tap(c,[(-w_*.38,-h*.22+k*h*.13),(0,-h*.23+k*h*.13),(w_*(.38 if k%3 else .2),-h*.22+k*h*.13)],max(3,h*.02),hx("8a7060"),.8,1,1) for k in range(lines)]
    if head_:txt(c,head_,0,-h*.38,h*.15,RED)
    c.restore()
def cork(c,t,n=9):
    obj(c,lambda:c.rectangle(500,300,540,520),hx("c08a54"),hx("4a2a18"),6,lambda:(soft(c,960,760,300,260,hx("8a5a34"),.6),c.rectangle(500,300,540,520),c.set_source_rgb(*hx("7a4c2c")),c.set_line_width(40),c.stroke()))
    for k in range(9):
        x=592+(k%3)*178;y=392+(k//3)*165;c.save();c.translate(x,y);c.rotate(.06*sin(k*2.3));obj(c,lambda:c.rectangle(-58,-66,116,132),hx("fbf4e4"),hx("6a5040"),3);
        if k<n:cc=[hx("a8b4e8"),hx("a8d0b8"),hx("e4b4b4")][k%3];c.new_path();E(c,0,-14,24,27);c.set_source_rgb(*cc);c.fill();path(c,[(-42,56),(-40,16,40,16,42,56)]);c.close_path();c.fill();txt(c,"?",0,-12,38,(1,1,1))
        obj(c,lambda:E(c,0,-62,8,8),RED,hx("5a1418"),2.6);c.restore()
def tank(c,x,y,s,t,j):
    c.save();c.translate(x,y);c.scale(s,s);g=hx("8a9068");ln=hx("2c3020");d=hx("565c42");soft(c,0,72,220,24,(.1,.1,.1),.5);tap(c,[(60,-88),(160,-96),(250,-102)],26,ln,1,1,1);tap(c,[(60,-88),(160,-96),(246,-102)],16,g,1,1,1)
    obj(c,lambda:(path(c,[(-90,-54),(-76,-116),(56,-116),(84,-54)]),c.close_path()),g,ln,5,lambda:(soft(c,-70,-60,80,60,d,.9),soft(c,20,-106,50,16,lic(g,.6),.9)));obj(c,lambda:E(c,-10,-118,36,13),d,ln,5);obj(c,lambda:(path(c,[(-190,-2),(-160,-56),(160,-56),(196,-2)]),c.close_path()),g,ln,5,lambda:soft(c,-120,-10,120,40,d,.9))
    obj(c,lambda:(path(c,[(-190,-4),(190,-4),(226,14,216,62,170,64),(-170,64),(-216,62,-226,14,-190,-4)]),c.close_path()),hx("4a4a44"),ln,5);[obj(c,lambda:E(c,-150+k*60,30,25,25),hx("7a7e66"),ln,4,lambda:E(c,-150+k*60,30,8,8) or (c.set_source_rgb(*ln),c.fill())) for k in range(6)];c.restore()
def ship(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);g=hx("8c98a8");ln=hx("2c3444");d=hx("5a6478");tap(c,[(20,-160),(20,-230)],9,ln,1,1,1);obj(c,lambda:c.rectangle(-20,-170,60,60),lic(g,.2),ln,5);obj(c,lambda:c.rectangle(-70,-112,150,80),lic(g,.1),ln,5,lambda:(soft(c,-60,-50,60,60,d,.8),[(c.rectangle(-52+k*34,-92,18,18),c.set_source_rgb(*hx("3a4458")),c.fill()) for k in range(4)]));[tap(c,[(a,-44),(a+b*40,-54),(a+b*76,-60)],15,ln,1,1,1) for a,b in((110,1),(-110,-1))]
    obj(c,lambda:(path(c,[(-230,-34),(236,-34),(210,10,190,40,170,56),(-170,56),(-200,30,-220,0,-230,-34)]),c.close_path()),g,ln,5,lambda:(soft(c,-160,30,200,60,d,.9),soft(c,120,-20,100,16,lic(g,.6),.9)));c.restore()
def stampno(c,x,y,t,t0,rot):
    if t<t0:return
    k=1+1.1*max(0,1-(t-t0)/.12);TX.append((lambda c,tt:(c.translate(x,y),c.rotate(rot),txt(c,"NO.",0,0,190,RED,1,k)),0,0,0,t,0,0,0))
def sackm(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);k=hx("cda268");ln=hx("4a3018");obj(c,lambda:smooth(c,[(-40,-70),(40,-70),(92,0),(96,76),(0,104),(-96,76),(-92,0)]),k,ln,4.4,lambda:(soft(c,-70,50,80,70,hx("86602e"),.85),soft(c,30,-20,40,40,lic(k,.6),.7)));obj(c,lambda:smooth(c,[(-52,-112),(-10,-96),(30,-114),(54,-104),(34,-66),(-34,-66)]),k,ln,4.4);tap(c,[(-40,-68),(0,-62),(40,-68)],12,hx("8a3a2a"),1,1,1);obj(c,lambda:E(c,0,26,36,36),hx("f4c84e"),hx("6a4410"),4,lambda:soft(c,-10,16,14,12,(1,1,.9),.9));c.restore()
def mapbg(c):
    grad(c,[(0,"5aa6c8"),(1,"3a7ca6")],(-60,-60,1200,2060));q=random.Random(4);[tap(c,[(x:=q.random()*1100,y:=q.random()*1900),(x+26,y-9),(x+52,y)],5,hx("a4d8ea"),.55) for _ in range(60)]
    L=hx("e8cf96");ln=hx("6a5230");sh=lambda:(soft(c,900,1300,500,500,hx("c4a062"),.5),[soft(c,x,y,90,60,hx("9ab070"),.6) for x,y in((820,600),(700,1420),(980,1150),(560,1500))])
    obj(c,lambda:(path(c,[(720,250),(790,230,800,300,780,340),(850,380,840,450,870,520),(930,560,950,640,900,700),(880,760,800,740,760,770),(700,790,660,780,690,740),(740,700,700,650,740,600),(690,560,740,480,700,430),(670,360,680,300,720,250)]),c.close_path()),L,ln,6,sh);obj(c,lambda:smooth(c,[(560,520),(630,500),(660,570),(620,660),(550,670),(520,600)]),L,ln,6,sh)
    obj(c,lambda:(path(c,[(1150,760),(980,800,940,860,820,900),(760,930,720,960,780,1000),(840,1060,820,1100,800,1130),(640,1130,420,1100,330,1130),(290,1200,320,1300,290,1400),(280,1480,320,1540,400,1560),(520,1620,640,1600,760,1500),(860,1420,960,1300,1150,1260)]),c.close_path()),L,ln,6,sh);tap(c,[(470,1140),(440,1260),(450,1400),(420,1550)],7,ln,.8,1,1)
def pin(c,x,y,col,s=1):obj(c,lambda:(path(c,[(x,y),(x-14*s,y-44*s,x-42*s,y-56*s,x-42*s,y-92*s),(x-42*s,y-146*s,x+42*s,y-146*s,x+42*s,y-92*s),(x+42*s,y-56*s,x+14*s,y-44*s,x,y)]),c.close_path()),col,lin(col),5,lambda:(soft(c,x+20*s,y-70*s,40*s,60*s,shc(col,.6),.8),soft(c,x-16*s,y-112*s,14*s,12*s,(1,1,1),.8)));obj(c,lambda:E(c,x,y-92*s,16*s,16*s),(1,1,1),lin(col),4)
