import sys;sys.path.insert(0,"../lik")
from xprops import *
TXT=["Merry Christmas! You are now breaking the law.","It is 1647, in England. Parliament has cancelled Christmas. Today is a normal working day.","Shops must stay open. And your holly and ivy? Not allowed.","In Canterbury, one shopkeeper closes anyway. So the mayor tries to lock him in the stocks.","Bad idea. A crowd gathers. Then somebody brings out a football, and the town goes wild.","Shop windows get smashed. The mayor gets knocked down. And holly goes up all over town.","Christmas stayed banned for years. But most people never really stopped.","So, be honest. Would you keep your shop open? Or play football?"]
setup(TXT);MAN.update(clk=540)
_t=paint(town,"town");_n=paint(lambda c:town(c,1),"townn");_s=paint(shopf,"shop");_r=paint(roomx,"roomx",over=lambda c:straw(c,1330,150))
TOWN=bg(_t,"t",6);NIGHT=bg(_n,"n",6);SHOP=bg(_s,"s",1.6);ROOM=bg(_r,"r",3)
S_=G.M;SH=[0,S_[1]["s"]-.12,w(1,"parliament")-.12,w(1,"today")-.12,S_[2]["s"]-.12,S_[3]["s"]-.12,w(3,"so")-.12,S_[4]["s"]-.12,w(4,"then")-.12,w(4,"town")-.3,S_[5]["s"]-.12,w(5,"the")-.12,w(5,"and")-.1,S_[6]["s"]-.12,S_[7]["s"]-.12,w(7,"or")-.1]
EV=dict(mug=.22,door=1.36,law=w(0,"law")-.1,bell=3.3,roll=3.62,stamp=w(1,"cancelled")-.02,shopsign=10.55,holly=w(2,"holly")-.12,no=w(2,"not"),drop=w(2,"allowed")+.12,sh1=w(3,"closes")-.10,sh2=w(3,"closes")+.12,flip=w(3,"anyway"),stocks=w(3,"stocks")-.16,crowd=w(4,"crowd")-.1,ball=w(4,"football")-.25,hops=[24.46+k*.36 for k in range(5)],smash=w(5,"smashed"),bonk=w(5,"knocked"),land=w(5,"knocked")+.44,pops=[w(5,"holly")-.08+k*.105 for k in range(12)],board=w(6,"banned")-.05,open=w(6,"most")-.16,clink=w(6,"really")+.05,kick=w(7,"football")+.12,flip2=w(7,"football")+.62,steps0=[1.62,1.95,2.28],steps6=[SH[6]+.10+.30*k for k in range(4)],walk=[SH[3]+.05+.215*k for k in range(9)])
def foc(x,y,R=620,am=(.78,.79,.93),col=(.36,.31,.20),v=.30,**k):return dict(LT(am,[(x,y,R,col,0)],v),**k)
def ap(a,b,q):return tuple(p+(r-p)*q for p,r in zip(a,b))
def dr(t,t0,d):return cl((t-t0)/d)
# ---- shop front pieces that move
def okno(c,z1=0,z2=0,brk=0):
    x,y,w_,h=180,680,300,270;c.rectangle(x,y,w_,h);c.set_source_rgb(*hx("ffcf78"));c.fill();soft(c,x+150,y+110,170,130,hx("fff0b8"),.9)
    for a,b,k in((225,928,"b8763e"),(292,934,"d9a45a"),(372,928,"c98a4a"),(436,934,"b8763e"),(330,896,"c98a4a")):obj(c,lambda:E(c,a,b,38,25),hx(k),hx("4a2814"),3.4,lambda:(soft(c,a+12,b+14,34,18,hx("7a4420"),.8),[tap(c,[(a-14+q*12,b-12),(a-8+q*12,b-4)],4,hx("f6dca6"),.9) for q in range(3)]))
    if brk:obj(c,lambda:(path(c,[(330+(118+62*(j%2))*cos(j*pi/8),810+(86+52*(j%2))*sin(j*pi/8)) for j in range(16)]),c.close_path()),hx("33263c"),hx("eaf6ff"),7)
    else:tap(c,[(330,y),(330,y+h)],11,TB,1,1,1);tap(c,[(x,y+130),(x+w_,y+130)],9,TB,1,1,1);fillp(c,[(200,900),(300,690),(340,690),(236,930)],(1,1,1),.22)
    c.rectangle(x,y,w_,h);c.set_source_rgb(*TB);c.set_line_width(18);c.stroke();obj(c,lambda:c.rectangle(150,958,360,36),hx("a87448"),hx("3c2016"),4,lambda:(c.rectangle(150,980,360,16),c.set_source_rgb(*hx("7a4c2c")),c.fill()));fillp(c,[(146,960),(250,944),(420,946),(514,960)],SNW)
    g=hx("7a9a66")
    for side,z in((0,z1),(1,z2)):                                 # shutters turn on their hinges
        k=cos(pi*(1-z));hx0=x if side==0 else x+w_;wd=150*k*(1 if side==0 else -1);x0,x1=sorted((hx0,hx0+wd))
        if x1-x0<4:continue
        obj(c,lambda:c.rectangle(x0,y-4,x1-x0,h+8),g,lin(g),4.6,lambda:([tap(c,[(x0+8,b),(x1-8,b+2)],8,shc(g,.5),.75,1,1) for b in range(y+22,y+h-6,28)],c.rectangle(x0,y-4,x1-x0,h+8),c.set_source_rgba(0,0,.1,.22*(1-abs(k))),c.fill()))
def tabla(c,sw=0,flip=0,x=745,y=520):
    """hanging sign, turns around its own axis"""
    k=cos(pi*flip);o=k>=0;col=hx("5a9a58") if o else hx("c8413a");c.save();c.translate(x,y);c.rotate(sw);[tap(c,[(q,-10),(q,30)],6,hx("3c2016"),1,1,1) for q in(-70,70)];c.translate(0,74);c.scale(max(.05,abs(k)),1);obj(c,lambda:c.rectangle(-126,-48,252,96),col,lin(col),5,lambda:(soft(c,-60,40,200,40,shc(col,.5),.7),soft(c,40,-40,90,16,lic(col,.6),.7)));txt(c,"OPEN" if o else "CLOSED",0,0,64,(1,1,1));c.restore()
def zvono(c,x,y,a,b,t):
    an_=.75*sin(t*17);c.save();c.translate(x,y);c.rotate(an_);obj(c,lambda:c.rectangle(-8,-20,16,60),hx("8a5a34"),hx("3a2214"),mx.LW);obj(c,lambda:(path(c,[(-16,36),(-20,70,-34,92,-44,112),(-10,122,10,122,44,112),(34,92,20,70,16,36),(6,30,-6,30,-16,36)]),c.close_path()),hx("eebb48"),hx("5a3a10"),mx.LW,lambda:(soft(c,-26,96,26,40,hx("a06a1c"),.8),soft(c,14,70,8,24,(1,1,.85),.9)));obj(c,lambda:E(c,-10*sin(t*17+1),122,9,9),hx("8a5a1c"),hx("3a2214"),mx.LW);c.restore()
def krug(c,x,y,q,col,n=12,r0=60,r1=210):
    if 0<q<1:[tap(c,[(x+cos(j*2*pi/n)*(r0+(r1-r0)*q),y+sin(j*2*pi/n)*(r0+(r1-r0)*q)),(x+cos(j*2*pi/n)*(r0+(r1-r0)*min(1,q+.35)),y+sin(j*2*pi/n)*(r0+(r1-r0)*min(1,q+.35)))],16*(1-q)+3,col,1-q,.3,.3) for j in range(n)]
def oblik(c,x,y,r,col=(1,.96,.82)):fillp(c,[(x+(r if j%2==0 else r*.55)*cos(j*pi/9),y+(r if j%2==0 else r*.55)*sin(j*pi/9)) for j in range(18)],col)
def kapamuha(c,x,y,rot,s):c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.translate(0,120);LWs(s);hat(c,dict(MAYOR,noneck=1),0,0,1);mx.LW=3.4;c.restore()
def pil(c,t,t0,y=236):
    if t>t0:q=bk((t-t0)/.35);TX.append((lambda c,tt:(c.translate(540,y),c.scale(q,q),obj(c,lambda:(c.new_sub_path(),c.arc(-390,0,48,pi/2,1.5*pi),c.arc(390,0,48,-pi/2,pi/2),c.close_path()),hx("fff3d0"),hx("211a29"),7),c.select_font_face("Lilita One"),c.set_font_size(50),c.set_source_rgb(*hx("8a2f26")),c.move_to(-c.text_extents("Follow for more true stories")[4]/2,17),c.show_text("Follow for more true stories")),0,0,0,t,0,0,0))
def snowon(t,near=1):
    TX.insert(0,(lambda c,tt:snow(c,tt),0,0,0,t,0,0,0))
    if near:TX.insert(1,(lambda c,tt:[soft(c,(rnd(j)*1200+tt*(60+50*rnd(j,2))+sin(tt+j)*40)%1200-60,(rnd(j,3)*2000+tt*(420+200*rnd(j,4)))%2060-70,24+16*rnd(j,5),26+18*rnd(j,5),(1,1,1),.55) for j in range(7)],0,0,0,t,0,0,0))
def hop(t):
    X=[250,760,420,840,300,620];h=EV["hops"];k=sum(t>=q for q in h)-1
    if k<0:q=cl((t-SH[9])/(h[0]-SH[9]));return ap((540,650),(X[0],860),q*q)
    q=(t-h[k])/.36;x0,x1=X[k%6],X[(k+1)%6];return x0+(x1-x0)*q,860-4*330*q*(1-q)
def cam(i,t,u,d):
    q=u/d;s=sm(q);j=(0,0)
    if i==0:
        k=EV["door"];a=ez(dr(t,k,.35));j=shake(t-k,26);z=1.16+.05*cl(t/k)-.13*a+.05*cl((t-k)/1.6);return z,430+110*a,900,.012*math.exp(-max(0,t-k)*5)*sin(max(0,t-k)*40),*j
    if i==1:return 1.03+.13*s,540,860,0,0,0
    if i==2:k=EV["stamp"];j=shake(t-k,20);return 1.18+.10*ez(dr(t,k,.2)),540,830,-.010*ez(dr(t,k,.2)),*j
    if i==3:return 1.10-.04*s,540,980+5*sin(u*14.6),0,0,0
    if i==4:a=sm(dr(t,EV["holly"]-.1,.6));j=shake(t-EV["no"],18);return 1.06+.10*a,430+230*a,800,0,*j
    if i==5:
        j=shake(t-EV["sh1"],12,.2);j2=shake(t-EV["sh2"],14,.3);return 1.05+.12*s,430,880,0,j[0]+j2[0],j[1]+j2[1]
    if i==6:j=shake(t-EV["stocks"],30);return 1.05+.05*s,540,1000,0,*j
    if i==7:a=sm(dr(t,EV["crowd"]-.05,.7));return 1.42-.38*a,540,880,0,0,0
    if i==8:a=sm(dr(t,EV["ball"]-.2,.6));return 1.05+.13*a,540,1100-340*a,0,0,0
    if i==9:x,y=hop(t);return 1.16,540+(x-540)*.35,900+(y-800)*.14,.014*sin(t*5),0,0
    if i==10:k=EV["smash"];j=shake(t-k,34,.6);return 1.05+.13*ez(dr(t,k-.02,.15)),440,900,.016*(t>k)*math.exp(-max(0,t-k)*3)*sin(max(0,t-k)*30),*j
    if i==11:j=shake(t-EV["bonk"],24,.35);j2=shake(t-EV["land"],26);return 1.14-.10*sm(dr(t,EV["bonk"],.5)),540,960,0,j[0]+j2[0],j[1]+j2[1]
    if i==12:return 1.16-.12*s,540,900,0,0,0
    if i==13:j=shake(t-EV["open"],16);a=sm(dr(t,EV["open"],1.9));return 1.02+.20*a,540,880,0,*j
    if i==14:return 1.01+.02*s,540,960,0,0,0
    j=shake(t-EV["kick"]-.26,18);return 1.03,540,960,0,*j
WHIP.update({3,5,9,12})
def scene(c,i,t):
    u=t-SH[i];eD=EV["door"]
    if i==0:
        ptw(c,ROOM);garland(c,60,700,600,4);k=eD;a=ez(dr(t,k,.10));op=sk(t,k,.16,.0,.18)
        # doorway and door
        c.save();c.rectangle(760,520,270,670);c.clip();grad(c,[(0,"1c2658"),(1,"5a70b0")],(760,520,270,670));[(c.new_path(),c.arc(760+(rnd(j)*270+t*260*rnd(j,3))%270,520+(rnd(j,1)*670+t*330)%670,3+4*rnd(j,2),0,2*pi),c.set_source_rgba(1,1,1,.9),c.fill()) for j in range(26)];fillp(c,[(760,1130),(900,1112),(1030,1128),(1030,1200),(760,1200)],SNW);c.restore()
        ms=lambda t:kf(t,[(k,.70),(k+1.0,.93)]);mp_=lambda t:(kf(t,[(k-.02,905),(k+1.0,800)]),kf(t,[(k-.02,1200),(k+1.0,1475)]))
        dw=max(26,270*(1-.90*cl(op)));fd=hx("8a5232")
        if t<k+.42 and t>k-.02:c.save();c.rectangle(760,300,270,1000);c.clip();person(c,mp_,ms(t),MAYOR,t,ex("angry",look=(.8,.2)),fl=-1,walk=1,seed=2,sp=1.0);c.restore()
        c.rectangle(1030-dw,520,dw,670);c.set_source_rgb(*fd);c.fill();[tap(c,[(1030-dw+dw*q/4,520),(1030-dw+dw*q/4+2,850),(1030-dw+dw*q/4,1190)],5,shc(fd,.6),.8,1,1) for q in(1,2,3)];[tap(c,[(1034-dw,y),(1030-dw/2,y+3),(1026,y)],14,hx("4a4450"),1,1,1) for y in(620,1080)];c.rectangle(1030-dw,520,dw,670);c.set_source_rgb(*hx("3c2016"));c.set_line_width(5);c.stroke()
        if t<k:c.new_path();E(c,800,870,13,13);c.set_source_rgb(*GOLD);c.fill()
        c.rectangle(748,508,294,700);c.set_source_rgb(*hx("6a4430"));c.set_line_width(26);c.stroke();holly(c,895,500,.62,0) if t<k else holly(c,895,500+1500*max(0,t-k-.05)**2,.62,3*(t-k))
        J=sk(t,k+.07,.20,.0,.25);F=mixx(ex("laugh",lid=.15,look=(.5,-.2)),ex("shock",look=(1,-.1)),dr(t,k+.05,.12)) if t<EV["law"] else mixx(ex("shock",look=(1,-.1)),ex("worry",look=(1,.1),mo=.05),dr(t,EV["law"],.3))
        px_=lambda t:(300-46*sk(t,k+.07,.22,.0,.2),1440-46*sin(pi*cl((t-k-.05)/.28))-16*abs(sin(t*6.2))*(t<k))
        up=sk(t,EV["mug"]+.02,.24,.16,.18);tg=ap((244,236),(226,40),up);tg=(tg[0],tg[1]+12*sin(t*12)*(t<k));tg=ap(tg,(214,250),J) if t>k else tg
        person(c,px_,.88,MAN,t,F,ra=tg,held=mug,la=ap((-120,300),(-214,120),cl(J)) if t>k+.05 else None,lh="mah",lean=-.10*J+.03*sin(t*6.2)*(t<k),shad=0,seed=1,sq=1+.05*sin(t*12.4)*(t<k))
        h=t-EV["mug"]-.12
        if 0<h<.5:shard(c,480,690,h,7,hx("fff6dc"),hx("b88a4a"),330,1300,.34,3)
        h=t-k-.12
        if 0<h<.8:shard(c,500,840,h,13,hx("f0b048"),hx("8a5a14"),560,1900,.42,5)
        tb=hx("a87448");ln=hx("3c2016");[obj(c,lambda:c.rectangle(x,1240,46,230),tb,ln,4.4,lambda:(c.rectangle(x+26,1240,24,230),c.set_source_rgb(*hx("7a4c2c")),c.fill())) for x in(60,560)];obj(c,lambda:c.rectangle(26,1196,620,54),tb,ln,4.6,lambda:(c.rectangle(26,1226,620,30),c.set_source_rgb(*hx("7a4c2c")),c.fill()))
        jp=-18*sin(pi*cl((t-k)/.16));c.save();c.translate(0,jp);obj(c,lambda:E(c,220,1190,128,24),hx("dfe4ee"),hx("4a4e60"),4);pd=hx("7a4230");obj(c,lambda:(path(c,[(126,1186),(122,1090,176,1052,222,1052),(270,1052,322,1092,316,1186),(260,1200,180,1200,126,1186)]),c.close_path()),pd,hx("331610"),4.4,lambda:(soft(c,140,1150,80,90,hx("4a2218"),.9),[soft(c,150+q*22,1100+(q*37)%70,7,6,hx("3a1812"),1) for q in range(7)]))
        obj(c,lambda:smooth(c,[(160,1082),(180,1052),(222,1040),(268,1054),(288,1088),(268,1100),(250,1084),(232,1108),(212,1086),(190,1104),(176,1088)]),(1,.98,.92),hx("8a7a6a"),4);holly(c,222,1036,.42);[soft(c,210+q*30+10*sin(t*2+q),980-((t*70+q*40)%110),16,30,(1,1,1),.35) for q in range(3)]
        obj(c,lambda:c.rectangle(500,1108,26,82),hx("fbeecb"),hx("6a5438"),3.6);obj(c,lambda:E(c,513,1192,46,11),hx("aeb4bd"),hx("3a3c48"),3.6);c.save();c.translate(513,1106);c.rotate(-.75*math.exp(-max(0,t-k)*1.8) if t>k else 0);flame(c,0,0,.95,t);c.restore();c.restore()
        if t>=k+.42:pnt=sk(t,EV["law"]-.30,.22,.16,.14);person(c,mp_,ms(t),MAYOR,t,ex("shout",t,1,look=(.9,0)),fl=-1,walk=1-dr(t,k+.9,.12),ra=ap((150,440),(268,200),pnt),rh="pok" if pnt>.3 else "drz",seed=2,lean=.06*pnt)
        if t<k:Lb("MERRY CHRISTMAS!",540,400,108,t,-1,YL)
        else:Lb("ILLEGAL!",540,400,200,t,EV["law"]-.28,RED,rot=-.08)
        L_=[(513,1060,700,(.66,.46,.14),1.0),(330,760,460,(.26,.18,.06),0)]
        if t>k:L_+=[(900,860,620,(.10*a,.17*a,.36*a),0),(800,760,430,(.20*a,.17*a,.10*a),0)]
        return LT((.46,.42,.62),L_,.40)
    if i in(1,2):
        ptw(c,TOWN,30-20*u);k=EV["stamp"];hit=sk(t,k,.12,.26,.30) if i==2 else 0
        for j,(x,g,m) in enumerate(((120,1330,5),(955,1330,3),(-15,1420,1),(1090,1420,6))):q=dr(t,k+.05+.07*j,.10) if i==2 else 0;person(c,(lambda x,g,j:lambda t:(x-(1 if x<540 else -1)*16*sk(t,k+.05+.07*j,.18,0,.3)*(i==2),g))(x,g,j),.66,CROWD[m],t,mixx(ex("flat" if j%2 else "calm",look=(.8,-.4)),ex("shock",look=(.8,-.4)),q),fl=1 if j%2==0 else -1,la=(-150,60) if q>.5 and m in(5,3) else None,ra=(150,60) if q>.5 and m in(5,3) else None,lh="mah",rh="mah",seed=j+3,sq=1+.05*sin(pi*q))
        bx=hx("a87448");obj(c,lambda:c.rectangle(330,1330,420,120),bx,hx("3c2016"),4.6,lambda:(c.rectangle(330,1400,420,60),c.set_source_rgb(*hx("7a4c2c")),c.fill(),[tap(c,[(330,1352+q*24),(540,1356+q*24),(750,1350+q*24)],4,hx("5a3422"),.6,1,1) for q in range(4)]));fillp(c,[(322,1334),(420,1316),(660,1318),(758,1334)],SNW)
        r_=sk(t,EV["roll"],.30,.12,.12)
        def sv(c,x,y,a,b):c.save();c.translate(x,y);c.scale(1,max(.12,r_));c.translate(-x,-y);scroll(c,x,y,a,b);c.restore()
        bl=i==1 and t<EV["roll"]+.9;la=(-196,70) if bl else ap((-176,40),(-150,330),cl(hit)) if i==2 else (-204,170+26*sin(t*4.2))
        person(c,(530,1330),.86,MAYOR,t,ex("shout",t,1,look=(.35,.35 if i==1 else 0)),ra=(204,236),held=sv,la=la,lh="mah" if i==1 else "drz",heldl=(lambda c,x,y,a,b:zvono(c,x,y,a,b,t)) if bl else None,seed=2,shad=0,lean=.05*hit,sq=1-.05*sin(pi*dr(t,k,.2))*(i==2));dah(c,560,700,t,0)
        if i==1:Lb("ENGLAND, 1647",540,330,128,t,w(1,"1647")-.15,YL)
        else:
            Lb("CHRISTMAS",540,300,170,t,w(1,"parliament"),YL)
            if t>k:q=ez((t-k)/.12);TX.append((lambda c,tt:(tap(c,[(110,306),(110+430*q,296),(110+860*q,302)],56,hx("211a29"),1,1,1),tap(c,[(120,306),(110+430*q,296),(100+860*q,302)],36,RED,1,1,1)),0,0,0,t,0,0,0));Lb("CANCELLED",540,450,140,t,k+.08,RED,rot=-.03)
        snowon(t);return foc(540,800,560)
    if i==3:
        ptw(c,TOWN,230*u)
        for j,(x,g,m,s_) in enumerate(((150,1350,7,.70),(900,1370,1,.74),(520,1450,2,.88))):
            person(c,(x+16*sin(t*2+j),g),s_,CROWD[m],t+j*.21,ex("sad" if j else "yuck",look=(.5,.6),lid=.45),walk=.9,sp=.75 if j<2 else .72,ra=(150,330+10*sin(t*7+j)),held=lambda c,x,y,a,b:(c.save(),c.translate(x,y),c.rotate(.10*sin(t*7.4+j-.8)),c.translate(-x,-y),sack(c,x,y,a,b),c.restore()),lean=.10,seed=j+1);dah(c,x+40*s_,g-790*s_,t,j)
        for j,q in enumerate(EV["walk"]):puff(c,520-60-230*(t-q),1452,t-q,46,5,(1,1,1),j,.4)
        Lb("JUST A NORMAL",540,300,110,t,w(1,"today"),CR);Lb("WORKING DAY",540,435,136,t,w(1,"normal")-.1,OR);snowon(t);return foc(520,880,600)
    if i==4:
        ptw(c,SHOP);okno(c);k,z,dp=EV["holly"],EV["no"],EV["drop"];s0=EV["shopsign"];tabla(c,.32*math.exp(-max(0,t-s0)*2.6)*sin((t-s0)*9)*(t>s0),0);f_=max(0,t-dp)
        if t>k-.1:q=sk(t,k,.30,.0,.16);c.save();c.translate(540,470-(1-q)*420+1500*f_*f_);c.rotate(.05*math.exp(-max(0,t-k)*3)*sin((t-k)*12)+.5*f_);c.translate(-540,-470);garland(c,130,950,470,6);c.restore()
        q=sk(t,k+.12,.26,.0,.25) if t>k else 0;holly(c,750,850+1600*max(0,f_-.08)**2,1.4*q,.12*sin(t*4)+1.4*max(0,f_-.08))
        pt_=sk(t,k,.22,.14,.2);sad=dr(t,z+.02,.12);person(c,lambda t:(345-26*sk(t,z+.02,.2,0,.3),1450-20*sin(pi*cl((t-k)/.22))),.84,KEEP,t,mixx(mixx(ex("smile",look=(.3,0)),ex("grin",look=(.9,-.3)),dr(t,k,.15)),ex("shock" if t<dp else "sad",look=(.9,-.1 if t<dp else .5)),sad),ra=ap((140,430),(232,150),pt_) if t>k-.14 and t<dp else None,rh="mah",seed=2,head=.06*sin((t-z)*30)*math.exp(-max(0,t-z)*6)*(t>z));dah(c,380,790,t,1)
        Lb("SHOPS OPEN",540,300,130,t,w(2,"shops")-.05,GR,k);Lb("HOLLY?",540,300,150,t,k,YL,z);Lb("NOPE.",540,300,190,t,z+.05,RED)
        if z<t<dp+.55:g=bk((t-z)/.22);al=1;TX.append((lambda c,tt:(c.translate(770,870),c.scale(g,g),[(tap(c,[(-140,-140),(0,0),(140,140)],wd,cc,1,1,1),tap(c,[(140,-140),(0,0),(-140,140)],wd,cc,1,1,1)) for wd,cc in((64,hx("211a29")),(42,RED))]),0,0,0,t,0,0,0))
        a=sm(dr(t,k-.1,.5));snowon(t);return foc(400+350*a,880-20*a,560)
    if i==5:
        z1,z2,fp=EV["sh1"],EV["sh2"],EV["flip"];ptw(c,SHOP);okno(c,ez(dr(t,z1-.10,.10))**2,ez(dr(t,z2-.10,.10))**2);tabla(c,.10*sin(t*2)+.25*math.exp(-max(0,t-fp)*3)*sin((t-fp)*14)*(t>fp),sm(dr(t,fp-.06,.18)));[puff(c,330,960,t-q,120,7,(1,1,1),3,.5) for q in(z1,z2)]
        lk=(.95*sin((t-SH[5])*5.2),0) if t<z1-.35 else (.7,-.1);r1=sk(t,z1,.12,.24,.1);r2=sk(t,z2,.12,.14,.1);ds=dr(t,fp+.15,.12)
        ra=None if t<z1-.24 else ap(ap((170,300),(262,90),r1),(230,160),0) if t<fp+.15 else (60+26*sin(t*26),330);la=None if t<fp+.15 else (-20-26*sin(t*26),330)
        person(c,lambda t:(655-40*sk(t,z1,.14,.2,.1),1450),.90,KEEP,t,mixx(ex("worry",look=lk,mo=0),ex("smug",look=(.3,.2)),dr(t,z2,.2)),fl=-1,ra=ra,la=la,lh="mah",rh="mah",lean=.09*cl(r1)*(1-ds),seed=2,head=.05*sin((t-fp)*9)*ds);dah(c,610,745,t,1,-1)
        Lb("CANTERBURY",540,300,130,t,w(3,"canterbury")-.1,YL,z1-.05);Lb("CLOSED!",540,300,190,t,z2,OR);snowon(t);return foc(430,860,560)
    if i==6:
        k=EV["stocks"];ptw(c,SHOP);okno(c,1,1);tabla(c,.04*sin(t*2),1);q=dr(t,k-.20,.20)**2;h=sk(t,k,.18,.0,.3)
        person(c,lambda t:(300,1450-26*sin(pi*cl((t-k)/.2))),.84,KEEP,t,mixx(ex("smug",look=(.8,0)),ex("shock",look=(.9,-.6 if t<k else .1)),dr(t,k-.25,.12)),ra=(172,330) if t>k-.02 else None,rh="mah",la=(-168,330) if t>k-.02 else None,lh="mah",seed=2,sq=1-.07*sin(pi*cl((t-k)/.25)))
        if q>0:stocks(c,300,1206-900*(1-q)-16*sin(pi*cl((t-k)/.22)),t);puff(c,300,1440,t-k,300,12,(1,1,1),4,.7)
        ar=SH[6]+1.0;pn=sk(t,ar+.1,.24,.16,.16);person(c,lambda t:(kf(t,[(SH[6]-.1,1330),(ar,820)]),1475),.94,MAYOR,t,ex("shout",t,1,look=(.8,.1)) if t<k else ex("smug",look=(.9,.2)),fl=-1,walk=1-dr(t,ar-.05,.12),ra=ap((150,440),(272,214),pn) if t<k+.1 else (60,340),rh="pok" if .3<pn and t<k+.1 else "drz",seed=2,lean=.05*cl(pn))
        for j,z in enumerate(EV["steps6"]):puff(c,1330-510*cl((z-SH[6]+.1)/1.1),1476,t-z,70,6,(1,1,1),j,.4)
        Lb("THE MAYOR",540,300,130,t,w(3,"mayor")-.1,CR,k);Lb("STOCKS!",540,300,180,t,k,RED);a=dr(t,k-.2,.3);snowon(t);return foc(800-440*a,860+80*a,560)
    if i in(7,8,9):
        ptw(c,TOWN,10*u);wild=i==9;ks=[1,3,0,4,7,2,6,8,5];t0=EV["crowd"];kb=EV["ball"];bx,by=(540,650) if i<9 else hop(t);hp=EV["hops"]
        for j in range(9):
            r0=j<5;x=(70+j*235) if r0 else (180+(j-5)*240);g=1262 if r0 else 1400;dl=abs(x-540)/540*.10+j*.05;sd=1 if j%2 else -1
            if t<t0+dl-.02:continue
            hy=max([sin(pi*cl((t-q+.15)/.30)) if abs([250,760,420,840,300,620][m%6]-x)<170 else 0 for m,q in enumerate(hp)]) if wild else 0;jy=(70*hy+34*abs(sin(t*6.4+j*1.3))) if wild else 0
            fn=(lambda x,g,dl,sd,jy:lambda t:(x+sd*680*(1-ez((t-t0-dl)/.55)),g-jy))(x,g,dl,sd,jy);d_=(bx-x)/500;f_=1 if (bx>=x if i>7 else x<540) else -1
            F=ex("angry",look=(.5,.2)) if i==7 else mixx(ex("smug",look=(.6*sin(t*3+j),0)),ex("wow" if j%2 else "grin",look=(min(1,abs(d_)),-.9)),dr(t,kb-.1+.04*j,.12)) if i==8 else ex("laugh" if (j+int(t*3))%3 else "grin",look=(min(1,abs(d_)),-.6))
            up=sk(t,kb+.03*j,.22,.12,.2) if i==8 else 1 if wild else 0
            person(c,fn,.62,CROWD[ks[j]],t,F,fl=f_,walk=1-dr(t,t0+dl+.42,.12) if i==7 else 0,ra=ap((150,420),(172+14*sin(t*9+j),40),up) if up>.05 else None,rh="mah",la=ap((-150,420),(-172,50+26*sin(t*8+j)),up) if wild else None,lh="mah",seed=j+1,air=min(1,jy/70) if wild else 0,shad=g+4,sq=1+.05*hy)
        if i==7:
            z=dr(t,t0+.30,.15);lk=.95*sin(max(0,t-t0-.3)*6.5);person(c,lambda t:(540,1480-26*sin(pi*cl((t-t0-.30)/.22))),.90,MAYOR,t,mixx(ex("smug",look=(.2,.2)),ex("worry",look=(lk,0)),z),la=ap((-30,330),(-206,300),sk(t,t0+.32,.2,.1,.2)) if t<t0+.3 or 1 else None,lh="drz" if t<t0+.3 else "mah",ra=ap((36+18*sin(t*20)*(t<t0),340),(206,300),sk(t,t0+.32,.2,.1,.2)),rh="drz" if t<t0+.3 else "mah",seed=2,head=.09*lk*z,sq=1-.04*z)
            if z>.5:q=(t*1.4)%1;c.new_path();path(c,[(640,770+60*q),(626,800+60*q,632,814+60*q,642,814+60*q),(654,814+60*q,656,798+60*q,640,770+60*q)]);c.set_source_rgba(.62,.84,1,1-q);c.fill()
            Lb("BAD IDEA",540,330,180,t,SH[7]+.05,RED,t0);Lb("UH OH.",540,330,180,t,t0+.3,OR);a=sm(dr(t,t0,.6));snowon(t);return foc(540,850,430+260*a)
        if i==8:
            q=sk(t,kb,.34,.20,.16)
            if q>.01:
                [tap(c,[(540+cos(a*pi/7+t*.4)*225,650+sin(a*pi/7+t*.4)*225),(540+cos(a*pi/7+t*.4)*(300+20*sin(t*8+a))*q,650+sin(a*pi/7+t*.4)*(300+20*sin(t*8+a))*q)],20,hx("fff2c0"),.8*cl(q)) for a in range(14)];ball(c,540,1180-530*q,60+126*max(0,q),.18*sin(t*3))
            Lb("FOOTBALL!",540,330,180,t,w(4,"football")-.05,YL);a=dr(t,kb,.25);snowon(t);return dict(foc(540,1000-330*a,560-60*a,(.70-.10*a,.71-.10*a,.86-.06*a),(.36+.16*a,.31+.12*a,.20)))
        [krug(c,[250,760,420,840,300,620][m%6],890,(t-q)/.22,hx("fff2c0"),10,40,150) for m,q in enumerate(hp)];ball(c,bx,by,88,t*7);Lb("TOWN GOES WILD",540,330,120,t,SH[9]+.05,YL);snowon(t);return foc(bx,by+120,600)
    if i==10:
        ptw(c,SHOP);k=EV["smash"];q=cl((t-k+.30)/.30);hr=max(0,t-k);h=hr*.45 if hr<.30 else .135+(hr-.30)*1.15;okno(c,0,0,hr>0);tabla(c,.05*sin(t*2)+.5*math.exp(-hr*2)*sin(hr*12)*(hr>0),0);X,Y=330,810
        if q<1:q2=q*q;bx,by,br=1240-910*q2,1500-690*q2-200*sin(pi*q2),110-36*q2
        else:bx,by,br=X-60*h,Y+30*h+500*h*h,74
        if hr>0:ball(c,bx,by,br,t*5)
        q=dr(t,k,.08);person(c,lambda t:(770+26*sk(t,k+.02,.2,0,.3),1450-34*sin(pi*cl((t-k-.02)/.26))),.86,KEEP,t,mixx(ex("smile",look=(.6,.1)),ex("shock",look=(1,-.1)),q),fl=-1,la=ap((-84,372),(-128,20),sk(t,k+.05,.18,.05,.2)),lh="mah",ra=ap((130,460),(150,20),sk(t,k+.05,.18,.05,.2)),rh="mah",seed=2,lean=-.08*q)
        if hr==0:ball(c,bx,by,br,t*9)
        if hr>0:krug(c,X,Y,hr/.3,(1,1,1),16,90,330);shard(c,X,Y,h,30,hx("d6ecfa"),hx("5a7a98"),1000,1500,1.25,2);shard(c,X,Y+70,h,5,hx("d9a45a"),hx("4a2814"),700,1700,1.1,9,lambda c,z:obj(c,lambda:E(c,0,0,z*1.3,z*.85),hx("d9a45a"),hx("4a2814"),3.4))
        Lb("SMASH!",600,350,210,t,k+.04,RED,rot=-.1);snowon(t);return dict(foc(400,840,600),flash=.55*(1-cl(hr/.07)) if 0<hr<.07 else 0)
    if i==11:
        ptw(c,TOWN);k,ld=EV["bonk"],EV["land"];hr=max(0,t-k);q=cl(hr/.44);qq=q**1.7
        for j,(x,m) in enumerate(((110,1),(350,0),(730,4),(975,3))):z=dr(t,k+.05+.05*j,.1);person(c,(x,1275-26*abs(sin(t*8+j))*(t>ld)),.64,CROWD[m],t,mixx(ex("smile" if j%2 else "smug",look=(.5,.2)),ex("laugh" if t>ld else "wow",look=(.4,.5)),z),fl=1 if x<540 else -1,ra=(150,40) if z>.5 else None,rh="mah",la=(-150,50) if z>.5 else None,lh="mah",seed=j+2,shad=1279)
        if hr<=0:qb=cl((t-k+.34)/.34)**1.3;bx,by=1260-600*qb,470+300*qb-60*sin(pi*qb)
        else:bx,by=660+520*hr*1.2,770-620*hr+1300*hr*hr
        base=(500,1460);soft(c,500+30*qq,1470,200+200*qq,30,(.12,.07,.16),.5);c.save();c.translate(base[0]+410*qq,base[1]-120*qq);c.rotate(-1.52*qq+(.05*sin((t-ld)*22)*math.exp(-(t-ld)*7) if t>ld else 0));P=dict(MAYOR,hat=None) if hr>0 else MAYOR
        person(c,(0,0),.90,P,t,ex("shout",t,1,look=(.6,.1)) if hr<=0 else ex("shock",look=(.2,-.6)) if t<ld+.15 else ex("sad",lid=.62,look=(0,-.3)),ra=(236,150+34*sin(t*13)) if hr<=0 else ap((236,150),(190,30),q) if t<ld else (176,250),rh="pok" if hr<=0 else "mah",la=None if hr<=0 else (-190,40+20*sin(t*20)) if t<ld else (-190,150),lh="mah",seed=2,shad=0,blink=False,air=.9*sin(pi*q)+.35*(t>ld),sq=1-.14*sin(pi*cl(hr/.12)),kasni=30*sin(pi*q));c.restore()
        if hr>0:
            th=min(hr,1.02);hxx,hyy=500+90*th,640-1050*th+1010*th*th*1.55;kapamuha(c,hxx-(60*th),min(hyy,1330),-6.2*th+(0),.86)
        ball(c,bx,by,84,t*9);puff(c,470,1450,t-ld,380,14,(1,1,1),6,.75)
        if 0<hr<.10:oblik(c,640,770,230-900*hr);krug(c,640,770,hr/.10,YL,12,120,300)
        if t>ld:
            for j in range(5):a=t*4.4+j*2*pi/5;x,y=190+110*cos(a),1215+34*sin(a);c.save();c.translate(x,y);c.rotate(t*2+j);obj(c,lambda:(path(c,[((26 if m%2==0 else 11)*cos(m*pi/5-pi/2),(26 if m%2==0 else 11)*sin(m*pi/5-pi/2)) for m in range(10)]),c.close_path()),YL,hx("8a5a14"),4);c.restore()
        Lb("BONK",540,360,240,t,k,YL,rot=.07);a=dr(t,k,.5);snowon(t);return dict(foc(540-190*a,860+330*a,560),flash=.5*(1-hr/.05) if 0<hr<.05 else 0)
    if i==12:
        ptw(c,TOWN);P_=[(95,800),(560,560),(985,790),(300,640),(790,650),(90,1010),(985,1010),(540,830),(330,900),(760,900),(200,560),(900,560)]
        q=ez(dr(t,EV["pops"][2],.7))
        if q>0:c.save();c.rectangle(-20,0,1120*q,1920);c.clip();garland(c,-10,1090,690,7);c.restore()
        for j,z in enumerate(EV["pops"]):x,y=P_[j];holly(c,x,y,(.80+.25*rnd(j))*sk(t,z,.20,0,.28),rnd(j,2)*1.0-.5+.06*sin(t*3+j)) if t>z else 0;krug(c,x,y,(t-z)/.28,hx("fff2c0"),9,40,130)
        for j,m in enumerate((0,1,7)):th=sin(t*7.2+j*2.1);person(c,(lambda j,m:lambda t:(190+j*350,1455-44*max(0,sin(t*7.2+j*2.1))))(j,m),.78,CROWD[m],t,ex("laugh" if j!=1 else "grin",look=(.4,-.5)),fl=1 if j<2 else -1,ra=(176+16*th,40-24*th),held=lambda c,x,y,a,b:holly(c,x+6,y-50,.72,.2+.3*th),la=(-168,110+30*sin(t*8+j)),lh="mah",seed=j+1,shad=1459,air=max(0,th)*.6);
        Lb("HOLLY EVERYWHERE",540,340,100,t,w(5,"holly")-.1,GR);snowon(t);return foc(540,900,760,(.76,.76,.88))
    if i==13:
        k,bd,ck=EV["open"],EV["board"],EV["clink"];ptw(c,NIGHT);op=cl(sk(t,k,.24,.10,.10));wl=hx("6a5460");c.rectangle(60,520,960,680);c.set_source_rgb(*wl);c.fill();[tap(c,[(a,520),(a+3,860),(a,1200)],30,TB,1,1,1) for a in(70,1010)];tap(c,[(50,536),(540,540),(1030,536)],30,TB,1,1,1);c.save();c.rectangle(190,640,700,460);c.clip();grad(c,[(0,"f6b860"),(1,"ffdc90")],(190,640,700,460))
        if op>0:
            garland(c,200,880,690,6);cl_=sk(t,ck,.14,.22,.25)
            for j,(x,m) in enumerate(((290,0),(455,1),(625,3),(795,4))):rt=1 if x<540 else -1;person(c,(x+rt*10*cl_,1392+12*sin(t*7+j)),.64,CROWD[m],t,ex("laugh" if (j+int(t*2))%2 else "grin",look=(.6,.1)),fl=rt,ra=ap((140,150+20*sin(t*6+j)),(196,60),cl_),held=mug,seed=j+1,shad=0,lean=.05*sin(t*3.5+j)+.05*cl_)
            obj(c,lambda:c.rectangle(170,1040,740,80),hx("a87448"),hx("3c2016"),5);obj(c,lambda:(path(c,[(470,1042),(472,980,500,960,540,960),(582,960,612,982,612,1042)]),c.close_path()),hx("7a4230"),hx("331610"),4);holly(c,540,952,.34);[obj(c,lambda:c.rectangle(x-9,990,18,52),hx("fbeecb"),hx("6a5438"),3) for x in(390,690)];[flame(c,x,990,.6,t+x) for x in(390,690)];krug(c,540,760,(t-ck)/.3,(1,1,.9),12,30,130)
            if 0<t-ck<.6:shard(c,540,780,t-ck,10,hx("fff6dc"),hx("b88a4a"),420,1400,.34,3)
        c.restore();g=hx("6a8a5e")
        for q in(0,1):                                             # shutters swing out past the frame
            k_=cos(pi*op);hx0=190 if q==0 else 890;wd=350*k_*(1 if q==0 else -1);x0,x1=sorted((hx0,hx0+wd))
            if x1-x0>4:obj(c,lambda:c.rectangle(x0,640,x1-x0,460),g,lin(g),5,lambda:([tap(c,[(x0+14,b),(x1-14,b+3)],11,shc(g,.5),.8,1,1) for b in range(676,1090,40)],c.rectangle(x0,640,x1-x0,460),c.set_source_rgba(0,0,.1,.35*(1-abs(k_))),c.fill()))
        c.rectangle(190,640,700,460);c.set_source_rgb(*TB);c.set_line_width(24);c.stroke();fillp(c,[(170,1112),(360,1090),(700,1092),(910,1112),(900,1128),(180,1128)],SNW)
        if t>bd-.2:
            f_=max(0,t-k);q=dr(t,bd-.16,.16)**2;c.save();c.translate(540+260*f_,870-(1-q)*700-900*f_+2600*f_*f_);c.rotate(-.10+4*f_);wd=hx("a87448");obj(c,lambda:c.rectangle(-290,-62,580,124),wd,hx("3c2016"),5,lambda:([tap(c,[(-290,-40+m*28),(0,-36+m*28),(290,-42+m*28)],3.4,hx("6a3e26"),.6,1,1) for m in range(4)]));txt(c,"BANNED",0,0,112,RED);[(c.new_path(),E(c,m,0,9,9),c.set_source_rgb(*hx("4a4450")),c.fill()) for m in(-264,264)];c.restore();puff(c,540,930,t-bd,200,8,(.9,.92,1),3,.4)
        snowon(t);Lb("FOR YEARS...",540,380,140,t,w(6,"years")-.15,RED,k);Lb("STILL PARTYING",540,380,130,t,k+.1,YL);return LT((.50,.53,.80),[(540,860,640,(.16+.62*op,.18+.42*op,.12),.45*op)],.42)
    b=i==15;kk,f2=EV["kick"],EV["flip2"];c.save();c.rectangle(-60,-60,1200,828);c.clip();c.translate(0,-190);ptw(c,SHOP);okno(c);hit=kk+.30;tabla(c,.05*sin(t*2)+.55*math.exp(-max(0,t-hit)*3)*sin((t-hit)*13)*(t>hit),sm(dr(t,f2,.20)))
    person(c,lambda t:(540,1300-40*sin(pi*cl((t-hit)/.24))),.80,KEEP,t,ex("flat",look=(.4*sin(t*1.3),.1)) if t<hit-.1 else ex("wow",look=(.9,-.4)) if t<f2-.05 else ex("grin",look=(.3,.5)),fl=1,ra=ap((130,460),(230,60),sk(t,f2,.2,.16,.1)) if t>f2-.16 else None,rh="mah",seed=2);c.restore()
    c.save();c.rectangle(-60,768,1200,1300);c.clip();c.translate(0,110);ptw(c,TOWN,0)
    kv=lambda t:sin(pi*cl((t-kk+.12)/.34))
    if b:
        for j,m in enumerate((0,7,1,4)):x=(100,330,750,980)[j];person(c,(lambda x,j:lambda t:(x+(1 if x<540 else -1)*(-420)*(1-ez((t-SH[15]-.03*j)/.34)),1335-46*abs(sin(t*7+j))))(x,j),.58,CROWD[m],t,ex("laugh",look=(.4,-.4)),fl=1 if j<2 else -1,ra=(160,30+20*sin(t*9+j)),rh="mah",la=(-160,50),lh="mah",seed=j+1,shad=1339,air=.4*abs(sin(t*7+j)))
    th=t<SH[15];person(c,lambda t:(540,1410-40*max(0,kv(t))),.70,MAN,t,ex("worry",look=(.3,-.9 if sin(t*2.6)>0 else .3),mo=0) if th else ex("grin" if t<kk else "laugh",look=(.4,-.8)),ra=(186,-6+10*sin(t*14)) if th else (190,60),rh="mir" if th else "mah",seed=1,head=.05*sin(t*2.6),air=max(0,kv(t)),lean=-.10*max(0,kv(t)));c.restore()
    tap(c,[(-20,768),(540,768),(1100,768)],20,hx("211a29"),1,1,1)
    if b:
        q=t-kk
        if q<0:v=cl((t-SH[15])/(kk-SH[15]));x,y=330+250*v,1440-240*abs(sin(v*2*pi))*(1-.3*v)
        else:v=q/.30;x,y=(580+165*v,1440-1070*v) if v<1 else (745+300*(q-.30),370-300*(q-.30)+1700*(q-.30)**2)
        krug(c,590,1440,q/.2,hx("fff2c0"),10,50,170);krug(c,745,390,(q-.30)/.24,hx("fff2c0"),12,50,190);ball(c,x,y,70,t*8)
    Lb("OPEN SHOP?",540,690,120,t,w(7,"keep")-.1,YL,SH[15]);Lb("FOOTBALL!",540,690,150,t,kk+.05,OR) if b else 0;pil(c,t,w(7,"would")-.1);snowon(t,0);a=b and t<kk
    y_=1220-660*sm(dr(t,w(7,"keep")-.25,.35))+660*sm(dr(t,SH[15]-.05,.25))-660*sm(dr(t,kk+.02,.28));return foc(540+60*sm(dr(t,kk,.3)),y_,640,(.76,.76,.90))
if __name__=="__main__":
    json.dump(EV,open("ev.json","w"));go(scene,SH,cam)
