from art import *
import art
TXT=["This man got a medal from Hitler. And a medal from Britain. For the same job.","1941. Juan wants to spy for Britain. They say no. Three times.","So he goes to the Germans, and says: send me to London!","They say yes. But Juan never goes to London. He sits in Portugal, with a tourist guide, and makes everything up.","He even writes that men in Glasgow would do anything for a litre of wine. In Scotland!","And the Germans believe him.","So he invents a helper. Then another. In the end, he has 27. Not one of them exists. And the Germans pay for them all.","One day, a fake agent misses big news. Juan says he got sick. Then, that he died.","So the Germans agree to pay a pension. To his widow. Who also does not exist.","By now, Britain has finally hired him.","Then comes D-Day. Juan tells the Germans: Normandy is only a trick! And they keep whole divisions waiting in the wrong place.","For that, Germany gives him a medal. And so does Britain."]
setup(TXT,[(6,"twenty","-seven","27"),(10,"d","-day","d-day"),(10,"d","day","d-day")])
for q in range(len(CH)-1):CH[q][1]=min(CH[q][1],CH[q+1][0])
for q in range(len(CH)):
    for m_ in M[1:]:
        if CH[q][0]<m_["s"]-.05<CH[q][1]:CH[q][1]=m_["s"]-.05
GER=hx("6f7a70");BRI=hx("a98a55");GH=(.93,.96,1)
def flat(a,b):
    s,c=surf();grad(c,[(0,hx(a)),(1,hx(b))],0,0,0,H);s.flush();return s
def office(a,b,fl,trim):
    s,c=surf();grad(c,[(0,hx(a)),(1,hx(b))],0,0,0,1150)
    for x in range(0,W,180):rr(c,x+14,700,152,380,6,hx(trim),6);rr(c,x+34,724,112,332,4,hx(a),4)
    line(c,[(-9,668),(W+9,668)],22,hx(trim));line(c,[(-9,655),(W+9,655)],5);line(c,[(-9,681),(W+9,681)],5)
    grad(c,[(0,hx(fl)),(1,hx("2c2026"))],0,1140,0,H,(0,1140,W,800));line(c,[(-9,1140),(W+9,1140)],9)
    for q in range(-6,8):line(c,[(540+q*110,1145),(540+q*270,1925)],4,(0,0,0))
    s.flush();return s
OB=office("c96f5c","a8473f","8a5a3a","e8cfa0");OG=office("7f9a8f","54706a","6a4a38","b9c9ae");SKY=flat("7fc7e6","f7e2b4");DARK=flat("3a3f6b","1d1a35");RD=flat("8a3440","3a1c30")
def rays(c,a=.10,y=850):
    c.save();c.translate(540,y)
    for q in range(14):c.rotate(2*pi/14);c.new_path();c.move_to(0,0);c.line_to(-110,-1500);c.line_to(110,-1500);c.close_path();c.set_source_rgba(1,.8,.4,a);c.fill()
    c.restore()
def peaked(c,x,y,s,col,band):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-76,-56);c.curve_to(-116,-108,-60,-138,0,-138);c.curve_to(60,-138,116,-108,76,-56);c.close_path();fs(c,col,8)
    poly(c,[(-76,-74),(76,-74),(74,-44),(-74,-44)],band,6);c.new_path();c.move_to(-74,-44);c.curve_to(-40,-20,40,-20,74,-44);c.close_path();fs(c,hx("221d26"),6);ell(c,0,-92,11,11,hx("e2c04a"),5);c.restore()
def juan(c,x,y,s,t,look=0,mouth="flat",brow=0,arm=None,walk=0,hop=0):
    y-=hop;shadow(c,x,y+hop+222*s,140*s,24*s,.45);body(c,x,y,s,t,SUIT,walk,arm,seed=1,hood=HAIR,cap=True,look=look,mouth=mouth,brow=brow)
    b=abs(sin(t*7+1))*8*walk*s;y-=b
    poly(c,[(x-20*s,y-28*s),(x+20*s,y-28*s),(x,y+44*s)],hx("f4efe4"),5);poly(c,[(x-7*s,y-16*s),(x+7*s,y-16*s),(x+9*s,y+24*s),(x,y+36*s),(x-9*s,y+24*s)],hx("b5423a"),4)
    g=y-88*s;glasses(c,x,g,s,look);tash(c,x,g,s,look);hat(c,x,g,s)
def off(c,x,y,s,t,who,look=0,mouth="flat",brow=0,arm=None):
    K=GER if who=="G" else BRI;shadow(c,x,y+222*s,150*s,24*s,.45);H_=hx("d8b25a") if who=="G" else hx("a8502a")
    body(c,x,y,s,t,K,0,arm,seed=4,hood=H_,cap=True,look=look,mouth=mouth,brow=brow);g=y-88*s
    for q in range(3):ell(c,x,y-(6-q*28)*s,6*s,6*s,hx("e2c04a"),4)
    if who=="G":c.new_path();c.arc(x+(27+look*9)*s,g-13*s,25*s,0,2*pi);c.set_source_rgba(.8,.93,1,.25);c.fill_preserve();c.set_source_rgb(*hx("e2c04a"));c.set_line_width(7*s);c.stroke();line(c,[(x+(50+look*9)*s,g),(x+66*s,g+70*s)],4,hx("e2c04a"))
    else:
        c.save();c.translate(x+look*8*s,g);c.scale(s,s);c.new_path();c.move_to(0,24);c.curve_to(-20,14,-56,26,-62,6);c.curve_to(-60,46,-20,46,0,34);c.curve_to(20,46,60,46,62,6);c.curve_to(56,26,20,14,0,24);c.close_path();fs(c,hx("a8502a"),5);c.restore()
    peaked(c,x,g,s,K,hx("3a3f3c") if who=="G" else hx("8a3a30"))
def ghost(c,x,y,s,t,a=1,hatk=0,veil=0,z=0):
    if a<=0:return
    y+=6*sin(t*2.4+x)*s;c.save();c.translate(x,y);c.scale(s,s);c.push_group()
    c.new_path();c.arc(0,-88,74,0,2*pi);c.set_source_rgba(*GH,.5);c.fill_preserve();c.set_dash([20,14],t*16);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    c.new_path();c.move_to(-108,150);c.curve_to(-104,20,-60,-6,0,-6);c.curve_to(60,-6,104,20,108,150);c.close_path();c.set_source_rgba(*GH,.5);c.fill_preserve();c.set_source_rgb(*INK);c.stroke();c.set_dash([])
    if veil:
        c.new_path();c.move_to(-84,40);c.curve_to(-120,-200,120,-200,84,40);c.curve_to(70,-60,40,-120,0,-120);c.curve_to(-40,-120,-70,-60,-84,40);c.close_path();fs(c,hx("2a2634"),7,.9)
    txt(c,"?",0,-88,96,(1,1,1))
    if hatk==1:c.save();c.translate(0,-88);hat(c,0,0,1,hx("8a93a6"));c.restore()
    if hatk==2:c.save();peaked(c,0,-88,1,hx("8a93a6"),hx("5a6274"));c.restore()
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def cross(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-34,-190,68,96,4,hx("f3f3f3"),7)
    for q in(-34,14):c.rectangle(q,-188,20,92);c.set_source_rgb(*hx("26222c"));c.fill()
    ell(c,0,-92,15,15,hx("c9ced8"),6)
    P=[]
    for k in range(4):
        a=k*pi/2
        for u,v in((-18,-18),(-52,-84),(52,-84)):P.append((u*math.cos(a)-v*sin(a),u*sin(a)+v*math.cos(a)))
    poly(c,P,hx("d5dae3"),9);poly(c,[(a*.8,b*.84) for a,b in P],hx("24212b"),0);c.restore()
def mbe(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-34,-190,68,96,4,hx("d8486a"),7);line(c,[(0,-184),(0,-100)],9,hx("c9ced8"));ell(c,0,-92,15,15,hx("e8c65a"),6)
    P=[]
    for k in range(4):
        a=k*pi/2
        for u,v in((-20,-20),(-40,-66),(0,-92),(40,-66)):P.append((u*math.cos(a)-v*sin(a),u*sin(a)+v*math.cos(a)))
    poly(c,P,hx("e8c65a"),9);ell(c,0,0,32,32,hx("d8486a"),6);ell(c,0,0,15,15,hx("f6e3a0"),4);c.restore()
def bubble(c,x,y,w_,h_,tx,ty,k=1):
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);poly(c,[(tx-26,h_/2-14),(tx+30,h_/2-14),(ty,h_/2+74)],(1,1,1),9);rr(c,-w_/2,-h_/2,w_,h_,50,(1,1,1),9);poly(c,[(tx-20,h_/2-22),(tx+24,h_/2-22),(tx+6,h_/2+4)],(1,1,1),0);c.restore()
def stamp(c,s,x,y,z,t,t0,rot=0,col=RED):
    if t<t0:return
    k=1+1.3*(1-ez((t-t0)/.16));c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);txt(c,s,0,0,z,col);c.restore()
def coin(c,x,y,s,t,j=0):
    q=abs(math.cos(t*5+j));c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,8+30*q,38,hx("f2c23e"),7);ell(c,0,0,3+16*q,22,hx("ffdf7a"),0);c.restore()
def sack(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-30,-60);c.curve_to(-120,0,-110,110,0,110);c.curve_to(110,110,120,0,30,-60);c.close_path();fs(c,hx("c99f62"),9);poly(c,[(-30,-60),(-50,-104),(0,-88),(50,-104),(30,-60)],hx("c99f62"),8);line(c,[(-34,-60),(34,-60)],12,hx("8a5a34"));coin(c,0,30,1,0);c.restore()
def tank(c,x,y,s,t,j=0):
    c.save();c.translate(x,y+2*sin(t*9+j));c.scale(s,s);shadow(c,0,78,190,22,.4);line(c,[(40,-84),(200,-96)],30);line(c,[(40,-84),(200,-96)],16,hx("6f7a70"));rr(c,-70,-120,150,70,24,hx("7d897d"),9);poly(c,[(-160,-52),(150,-52),(180,0),(-180,0)],hx("6f7a70"),9);rr(c,-180,-6,360,76,38,hx("4a4f4c"),9)
    for q in range(5):ell(c,-132+q*66,32,24,24,hx("8f998f"),6)
    c.restore()
def mapbg(c):
    pt(c,SKYM)
def mkmap():
    s,c=surf();grad(c,[(0,hx("4f9cc0")),(1,hx("2f6d96"))],0,0,0,H);r=random.Random(5)
    for _ in range(46):x,y=r.random()*W,r.random()*1450;line(c,[(x,y),(x+34,y-9),(x+68,y)],5,hx("7dbcd8"))
    poly(c,[(560,560),(620,440),(700,470),(660,570),(730,640),(800,760),(770,830),(600,850),(560,800),(640,740),(580,660)],hx("e6c98a"),10)
    poly(c,[(640,960),(720,930),(860,870),(1150,800),(1150,1330),(800,1290),(690,1240),(740,1090)],hx("d9b878"),10)
    poly(c,[(280,1080),(700,1130),(790,1270),(690,1410),(560,1560),(330,1560),(270,1500)],hx("e0be80"),10)
    poly(c,[(280,1150),(370,1150),(380,1400),(350,1560),(330,1560),(270,1500),(255,1360)],hx("7fbf7a"),8);s.flush();return s
SKYM=mkmap()
def pin(c,x,y,col,k=1):
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);poly(c,[(-40,-70),(40,-70),(0,0)],col,8);ell(c,0,-96,52,52,col,8);ell(c,0,-96,20,20,(1,1,1),5);c.restore()
def grave(c,x,y,t):
    ell(c,x,y+190,280,60,hx("4f7a4a"),9);c.new_path();c.move_to(x-150,y+180);c.line_to(x-150,y-90);c.curve_to(x-150,y-290,x+150,y-290,x+150,y-90);c.line_to(x+150,y+180);c.close_path();fs(c,hx("a7adbd"),10);txt(c,"AGENT ?",x,y-70,62,(1,1,1));txt(c,"R.I.P.",x,y+20,88,(1,1,1))
_w=w
SH=[0,w(0,"britain")-.45,w(0,"same")-.3,M[1]["s"]-.1,w(1,"they")-.12,M[2]["s"]-.1,M[3]["s"]-.1,w(3,"but")-.1,w(3,"he")-.12,M[4]["s"]-.1,w(4,"in",1)-.15,M[5]["s"]-.1,M[6]["s"]-.1,w(6,"in")-.12,w(6,"and")-.12,M[7]["s"]-.1,w(7,"juan")-.12,w(7,"then")-.05,M[8]["s"]-.1,w(8,"who")-.15,M[9]["s"]-.1,M[10]["s"]-.1,w(10,"juan")-.1,w(10,"and")-.1,M[11]["s"]-.1,w(11,"and")-.15]
SH[13]=w(6,"end")-.45;SH[14]=[a for a,b in ((q[1],q[0]) for q in M[6]["w"]) if a>w(6,"exists")][0]-.12
SHM=[q[1] for q in M[10]["w"] if q[1]>w(10,"trick")][0]-.1;SH[23]=SHM
day=[(540,800,1500,.7)],.64
def award(c,t,a,b,hop=0):
    pt(c,RD);rays(c,.12);spy(c,540,1010,1.75,t,look=.5*sin(t*2.2),mouth="smile",brow=-.6);rr(c,-60,1370,1200,700,10,hx("5a2734"),10)
    if a>0:cross(c,250,720+60*(1-a),1.5*a,.06*sin(t*3))
    if b>0:mbe(c,830,720+60*(1-b),1.5*b,-.06*sin(t*3))
def scene(c,i,t):
    u=t-SH[i]
    if i==0:
        award(c,t,1 if t<w(0,"medal") and 0 else bk((t+.25)/.3),0);L("MEDAL FROM HITLER",540,330,100,t,-1,YL);return [(540,850,1200,1)],.55
    if i==1:award(c,t,1,bk(u/.3));L("MEDAL FROM BRITAIN",540,330,98,t,SH[1]+.05,YL);return [(540,850,1200,1)],.55
    if i==2:award(c,t,1+.06*sin(t*9),1-.06*sin(t*9));L("SAME JOB?!",540,330,176,t,SH[2]+.05,OR);return [(540,850,1200,1)],.55
    if i in(3,4):
        pt(c,OB);n=[w(1,"no")-.08,w(1,"three")-.05,w(1,"times")-.05];k=sum(t>=q for q in n) if i==4 else 0
        rr(c,560,1010,560,360,8,hx("7a4a34"),0) if 0 else 0
        sh=10*math.exp(-(t-n[k-1])*9)*sin(t*60) if k else 0
        off(c,800+sh,880,1.35,t,"B",look=-.8,mouth="talk" if i==4 else "flat",brow=-1 if i==4 else 0,arm=(-128,-30) if k else None)
        juan(c,290-30*k,960,1.2,t,look=.8,mouth="smile" if i==3 else "o",brow=0 if i==3 else 1.2,arm=(120,-60+12*sin(t*9)) if i==3 else None)
        if i==3:L("1941",540,330,210,t,SH[3]+.05,YL,w(1,"wants")-.1);L("\"HIRE ME!\"",540,330,150,t,w(1,"wants")-.1,YL)
        else:
            for q in range(3):stamp(c,"NO.",220+q*320,360+(q%2)*40,190,t,n[q],(-.12,.05,-.06)[q])
        return day
    if i in(5,6):
        pt(c,OG);off(c,800,880,1.35,t,"G",look=-.8,mouth="flat" if i==5 else "smile",brow=0,arm=(-120,-70) if i==6 else None);k=w(2,"send")-.15
        juan(c,290,960,1.2,t,look=.8,mouth="talk" if i==5 and t>k else "smile",arm=(120,-70+16*sin(t*10)) if t>k else None)
        if i==5:
            q=bk((t-k)/.3) if t>k else 0;bubble(c,430,400,720,210,-150,-140,q)
            if q>0:TX.append(("SEND ME TO LONDON!",430,400,68,t,-1,hx("ef5b43"),0))
        else:
            rr(c,560,860,140,84,8,hx("fdf8ea"),7);txt(c,"LONDON",630,902,34,RED);L("\"YES!\"",540,350,200,t,w(3,"yes")-.12,GR)
        return day
    if i==7:
        mapbg(c);a=w(3,"never")-.1;b=w(3,"london")-.1;pin(c,720,740,hx("5a7fc0"),1);txt(c,"LONDON",890,500,82,(1,1,1));q=sm((t-SH[7]-.1)/.8)*.42
        x=330+q*390;y=1330-q*600;c.set_dash([26,20]);c.new_path();c.move_to(330,1330);c.curve_to(350,1100,560,900,720,740);c.set_source_rgb(1,1,1);c.set_line_width(12);c.stroke();c.set_dash([])
        pin(c,315,1330,RED,1);txt(c,"PORTUGAL",560,1290,82,(1,1,1));TX.append(("X",720,690,1.1,t,b,0,0)) if t>b else 0;L("NEVER WENT",540,330,150,t,a,RED);return [(540,900,1600,.6)],.7
    if i==8:
        shot(c,t);k=w(3,"tourist")-.15;z=bk((t-k)/.35) if t>k else 0;u2=w(3,"makes")-.1
        if z>0 and t<u2:book(c,540,820,2.0*z,.05*sin(t*3))
        L("HIS SOURCE:",540,310,130,t,k,YL,u2);L("MADE IT ALL UP",540,235,122,t,u2,YL);L("AT A DESK",540,370,104,t,u2+.25,OR);return [(330,760,1100,.62),(560,1200,700,.25)],.58
    if i==9:
        pt(c,DARK);c.save();c.translate(540,860);c.rotate(-.03+.01*sin(t*2));rr(c,-420,-440,840,880,8,hx("fff6e2"),11);txt(c,"SECRET REPORT",0,-350,76,RED);line(c,[(-340,-290),(340,-290)],6,hx("9a8a78"))
        for q,(s_,wd) in enumerate((("MEN IN","men"),("GLASGOW","glasgow"),("WANT ONLY","anything"),("WINE!","wine"))):
            if t>w(4,wd)-.12:txt(c,s_,0,-190+q*150,118,hx("5a7fc0") if q%2 else (1,1,1),k=bk((t-w(4,wd)+.12)/.25))
        c.restore();return [(540,850,1200,1)],.55
    if i==10:
        pt(c,SKY);poly(c,[(-60,900),(200,620),(420,820),(700,540),(1140,860),(1140,1300),(-60,1300)],hx("7fa877"),9);grad(c,[(0,hx("6f9f5c")),(1,hx("3f6a44"))],0,1130,0,H,(-60,1130,1200,900));line(c,[(-60,1130),(1140,1130)],9)
        for j,x in enumerate((230,540,850)):
            h_=40*abs(sin(t*7+j));s=1.1;y=930-h_;shadow(c,x,1175,140,24);body(c,x,y,s,t,hx(("5a6a8a","7a5a4a","4f7a5c")[j]),0,(100,-110),seed=j,hood=hx("c0562f"),beard=hx("c0562f") if j!=1 else hx("d98a4a"),cap=True,mouth="smile",look=.3)
            poly(c,[(x-78*s,y+72*s),(x+78*s,y+72*s),(x+98*s,y+158*s),(x-98*s,y+158*s)],hx("b5342f"),8);[line(c,[(x+q*30*s,y+76*s),(x+q*38*s,y+154*s)],6,hx("2f5a3f")) for q in(-2,-1,0,1,2)];line(c,[(x-88*s,y+116*s),(x+88*s,y+116*s)],7,hx("f2c23e"))
            ell(c,x,y-88*s-64*s,84*s,30*s,hx("3a5a8a"),7);ell(c,x,y-88*s-98*s,16*s,14*s,RED,6);gx,gy=x+100*s,y-128*s
            line(c,[(gx,gy),(gx,gy+48)],9);c.new_path();c.move_to(gx-30,gy-62);c.curve_to(gx-34,gy+14,gx+34,gy+14,gx+30,gy-62);c.close_path();fs(c,(.95,.97,1),6);c.new_path();c.move_to(gx-29,gy-34);c.curve_to(gx-28,gy+8,gx+28,gy+8,gx+29,gy-34);c.close_path();fs(c,hx("a3283f"),0)
        L("IN SCOTLAND?!",540,340,126,t,SH[10]+.05,OR);return day
    if i==11:
        pt(c,OG);off(c,540,900,1.7,t,"G",look=.1,mouth="smile",arm=(70,40));rr(c,560,890,190,240,6,hx("fff6e2"),9);txt(c,"SECRET",655,936,42,RED);[line(c,[(585,985+q*36),(725-q%2*40,985+q*36)],7,hx("8a7f86")) for q in range(4)];L("THEY BELIEVED IT",540,330,124,t,w(5,"believe")-.15,GR);return day
    if i==12:
        pt(c,art.BG0);juan(c,300,950,1.25,t,look=.8,mouth="smile",brow=-.5,arm=(110,-60+12*sin(t*6)));a=w(6,"helper")-.25;b=w(6,"another")-.2
        q=bk((t-a)/.35) if t>a else 0;ghost(c,640,930,1.15*q,t,min(q,1),1) if q>0 else 0;q=bk((t-b)/.35) if t>b else 0;ghost(c,900,930,1.15*q,t,min(q,1),2) if q>0 else 0
        L("AGENT 1",540,330,180,t,a,YL,b);L("AGENT 2",540,330,180,t,b,YL);return day
    if i in(13,14):
        pt(c,DARK if i==13 else OG);n=27
        if i==13:
            k=w(6,"27")-.1;ex=w(6,"not")-.1;m=int(cl((t-SH[13])/max(.3,k-SH[13]))*n);m=27 if t>k else m
            for j in range(m):
                x=118+(j%6)*169 if j<24 else 370+(j-24)*169;y=560+(j//6)*178;ghost(c,x,y,.56,t,1-.62*sm((t-w(6,"exists")+.1-j*.012)/.3),j%3)
            TX.append((str(m),540,330,250,t,-1,YL,0)) if t<ex else 0;L("NONE EXIST",540,330,168,t,ex,RED);return [(540,850,1400,.7)],.65
        off(c,250,930,1.25,t,"G",look=.8,mouth="smile",arm=(120,-40+20*sin(t*8)))
        for j,(x,y) in enumerate(((620,820),(800,820),(960,820),(700,1060),(890,1060))):ghost(c,x,y,.72,t,1,j%3)
        for j in range(9):a=(t*1.15+j/9)%1;coin(c,410+a*(300+60*(j%4)),860-330*sin(pi*a)+a*110,1,t,j)
        L("PAID FOR ALL 27",540,340,132,t,SH[14]+.05,YL);return day
    if i==15:
        pt(c,SKY);grad(c,[(0,hx("3f8fb5")),(1,hx("245a80"))],0,980,0,H,(-60,980,1200,1000));line(c,[(-60,980),(1140,980)],9)
        for j,(x,s) in enumerate(((250,.9),(560,1.15),(880,.95))):
            x+=40*u-30;y=950+6*sin(t*2+j);poly(c,[(x-190*s,y),(x+200*s,y),(x+150*s,y+80*s),(x-150*s,y+80*s)],hx("7d8a96"),9);rr(c,x-70*s,y-80*s,130*s,82*s,6,hx("9aa6b2"),8);rr(c,x-20*s,y-150*s,46*s,74*s,4,hx("5a6470"),8);line(c,[(x+80*s,y-30*s),(x+160*s,y-50*s)],14*s)
        ghost(c,540,1200,1.2,t,1,1);k=w(7,"misses")-.1;L("BIG NEWS!",540,360,170,t,SH[15]+.05,YL,k);L("MISSED IT",540,360,170,t,k,RED);return day
    if i==16:
        pt(c,OB);bed(c,1010,t,[],540,800,"4f6a8a");c.save();c.rectangle(0,0,W,1052);c.clip();ghost(c,540,960,1.15,t,1);c.restore();line(c,[(570,905),(670,870)],16);line(c,[(570,905),(670,870)],7,(1,1,1));ell(c,570,905,9,9,RED,4)
        L("HE GOT SICK",540,330,150,t,w(7,"sick")-.35,GR);return [(540,900,1100,.9)],.5
    if i==17:
        pt(c,DARK);moon(c,850,420,70) if 0 else 0;grad(c,[(0,hx("4a6a55")),(1,hx("223a35"))],0,1080,0,H,(-60,1080,1200,900));line(c,[(-60,1080),(1140,1080)],9);grave(c,640,1000,t);juan(c,230,1000,1.05,t,look=.6,mouth="yuck",brow=1);k=w(7,"died")-.2;L("...AND DIED",540,350,160,t,k,CR);return [(540,850,1200,.9)],.55
    if i in(18,19):
        pt(c,OG);off(c,240,920,1.3,t,"G",look=.8,mouth="flat",brow=1,arm=(130,10));a=1 if i==18 else 1-.75*sm((t-w(8,"exist")+.15)/.4);k=w(8,"widow")-.25;q=bk((t-k)/.3) if t>k else 0
        if q>0:ghost(c,800,920,1.35*q,t,a,0,1)
        sack(c,500,1000+8*sin(t*4),.95);L("A PENSION",540,340,170,t,w(8,"pension")-.3,YL,k);L("FOR HIS WIDOW",540,340,122,t,k,YL) if i==18 else L("ALSO FAKE",540,340,180,t,SH[19]+.05,RED);return day
    if i==20:
        pt(c,OB);s=10*sin(t*12);off(c,760,900,1.35,t,"B",look=-.7,mouth="smile",arm=(-130,20+s));juan(c,320,960,1.2,t,look=.8,mouth="smile",arm=(150,-15+s));L("HIRED!",540,340,210,t,w(9,"hired")-.2,GR);return day
    if i==21:
        pt(c,SKY);grad(c,[(0,hx("3f8fb5")),(1,hx("2a6a90"))],0,760,0,1200,(-60,760,1200,460));line(c,[(-60,760),(1140,760)],8);r=random.Random(3)
        for j in range(9):
            y=790+(j%3)*110;s=.45+.22*(j%3);x=(60+j*137+t*30*(1+j%3))%1240-80;poly(c,[(x-150*s,y),(x+150*s,y),(x+130*s,y+90*s),(x-130*s,y+90*s)],hx("7d8a96"),8);[ell(c,x+q*52*s,y-14*s,24*s,20*s,hx("5f6a4a"),6) for q in(-1,0,1)]
        grad(c,[(0,hx("ead09a")),(1,hx("b98f5a"))],0,1130,0,H,(-60,1130,1200,900));line(c,[(-60,1130),(1140,1130)],9);[(line(c,[(x-55,1240),(x+55,1130)],20,hx("4a4048")),line(c,[(x+55,1240),(x-55,1130)],20,hx("4a4048"))) for x in(170,470,790,1010)];L("D-DAY",540,330,230,t,SH[21]+.05,YL,99);L("NORMANDY, 1944",540,500,92,t,SH[21]+.2,CR);return day
    if i==22:
        pt(c,OB);spy(c,330,1010,1.35,t,look=.7,mouth="talk",brow=-.5);desk(c,1215);rr(c,600,1060,360,190,16,hx("5f6b52"),10);[ell(c,680+q*100,1130,34,34,hx("e8dcb8"),8) for q in range(3)];line(c,[(900,1060),(960,800)],8);limb(c,[(445,1080),(530,1160),(540,1000)],44,SUIT);rr(c,505,880,64,110,24,hx("2f2a35"),8);ell(c,540,990,30,28,SK,7)
        for q in range(3):a=(t*1.6+q/3)%1;c.new_path();c.arc(960,800,30+110*a,-1.2,1.2);c.set_source_rgba(1,.9,.5,1-a);c.set_line_width(11);c.stroke()
        k=w(10,"normandy")-.15;q=bk((t-k)/.3) if t>k else 0;bubble(c,560,470,900,250,-170,-190,q)
        if q>0:TX.append(("NORMANDY IS",560,420,84,t,-1,YL,0));L("ONLY A TRICK!",560,515,104,t,w(10,"only")-.12,RED)
        return [(400,800,1200,.6)],.6
    if i==23:
        pt(c,SKY);grad(c,[(0,hx("9fbf7a")),(1,hx("4f7a4a"))],0,860,0,H,(-60,860,1200,1100));line(c,[(-60,860),(1140,860)],9)
        for j,(x,y,s) in enumerate(((210,930,.62),(560,910,.62),(900,935,.62),(330,1130,.95),(800,1150,.95))):tank(c,x,y,s,t,j)
        for j in range(3):off(c,(150,560,960)[j],1240,.62,t+j,"G",look=.6*sin(t*1.4+j*2),mouth="flat");txt(c,"z",(150,560,960)[j]+60,1080-26*((t+j*.4)%1),46+20*((t+j*.4)%1)) 
        k=w(10,"wrong")-.2;L("STILL WAITING...",540,350,130,t,SH[23]+.05,CR,k);L("WRONG PLACE",540,350,142,t,k,RED);return day
    b=bk(u/.3) if i==25 else 0;k=w(11,"medal")-.35;award(c,t,1 if i==25 else (bk((t-k)/.3) if t>k else 0),b);L("FROM GERMANY",540,330,124,t,k,YL) if i==24 else L("AND BRITAIN",540,330,150,t,SH[25]+.05,OR);return [(540,850,1200,1)],.55
if __name__=="__main__":main(scene,SH)
