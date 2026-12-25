import sys;sys.path.insert(0,"../lik")
from glumci import *
from props import *
from lik3 import person
TXT=["There was a living man in this box. And it was his own idea.","Virginia, 1849. Henry Brown is enslaved. He paid money, so his wife and children would not be sold.","They were sold anyway.","So he makes a crazy plan. He will mail himself to freedom.","The box is three feet long. Henry weighs 200 pounds.","His friends nail it shut. He gets some water, and three air holes. And on the box, it says: this side up.","Nobody reads it.","They put him upside down. The blood rushes to his head. And he cannot make a sound.","He is sure that he will die.","Then, he hears two men. They are tired. They want to sit down.","So they tip the box over, and sit on it. And that saves his life.","27 hours later, somebody knocks. \"Is all right in there?\" And the box answers: \"All right, sir!\"","Henry stands up, reaches out his hand, and says: \"How do you do, gentlemen?\"","And those two tired men? They had no idea, that"]
setup(TXT);M=G.M;END=G.END=58.0;CH=G.CH
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    for m_ in M[1:]:
        if CH[q][0]<m_["s"]-.05<CH[q][1]:CH[q][1]=m_["s"]-.05
CH[-1][1]=END+.3
WD=hx("c8935a");WL=hx("3a2016")
def depot(c):
    planks(c,[hx("5a9094"),hx("4e8288"),hx("68a0a0")],1215,3);floor(c,1215,hx("8c6a4a"))
    for x,y,w_,h_ in((30,930,220,290),(800,960,250,260),(50,770,170,160),(850,800,160,160)):
        q=hx("a07c50");c.rectangle(x,y,w_,h_);c.set_source_rgb(*q);c.fill();[wood(c,x,y+k*h_/3,w_,h_/3-4,lic(q,.1*(k%2)),0,3,k) for k in range(3)];wood(c,x,y,26,h_,shc(q,.2),1,2);wood(c,x+w_-26,y,26,h_,shc(q,.2),1,2);c.rectangle(x,y,w_,h_);c.set_source_rgb(*WL);c.set_line_width(6);c.stroke()
def depot2(c):
    for x in(250,830):c.new_path();c.move_to(x,-80);c.line_to(x,250);c.set_source_rgb(*WL);c.set_line_width(6);c.stroke();obj(c,lambda:(path(c,[(x-46,300),(x-26,250),(x+26,250),(x+46,300)]),c.close_path()),hx("4a6a5a"),WL,5);soft(c,x,320,70,60,(1,.9,.5),.7);c.new_path();E(c,x,308,16,16);c.set_source_rgb(1,.96,.75);c.fill()
    obj(c,lambda:c.rectangle(380,520,320,120),hx("ead6a8"),WL,6,lambda:soft(c,660,630,160,60,hx("b08a5a"),.7));txt(c,"EXPRESS",540,580,68,hx("e0685a"))
def street(dk):
    def fn(c):
        if dk:grad(c,[(0,"2c3264"),(.6,"8a5a80"),(1,"d88a74")],(-100,-100,1300,1400));soft(c,820,360,200,200,(1,.96,.8),.4);c.new_path();E(c,820,360,46,46);c.set_source_rgb(1,.97,.85);c.fill()
        else:grad(c,[(0,"80bce4"),(1,"f6e8c4")],(-100,-100,1300,1400));[cloud(c,x,y,s) for x,y,s in((200,300,340),(800,470,320),(620,170,240))]
        sh=lambda v:mix(v,hx("2c2850"),.55) if dk else v
        for j,(x,w_,h_,cc) in enumerate(((-40,300,470,"d07c60"),(262,246,390,"ead0a4"),(510,300,510,"a8685a"),(812,330,420,"e0b484"))):
            q=sh(hx(cc));y=1190-h_;c.rectangle(x,y,w_,h_);c.set_source_rgb(*q);c.fill();[tap(c,[(x+10,y+k*26),(x+w_/2,y+k*26+2),(x+w_-10,y+k*26)],3,shc(q,.4),.45,1,1) for k in range(1,int(h_/26))];soft(c,x+20,y+h_/2,60,h_/2,shc(q,.6),.5);fillp(c,[(x-20,y+6),(x+w_*.5,y-110),(x+w_+20,y+6)],sh(hx(("6a4450","7a6a78","50465c","86505a")[j])));tap(c,[(x-20,y+6),(x+w_/2,y+4),(x+w_+20,y+6)],10,sh(hx("4a3440")),1,1,1)
            for a in range(2):
                for b in range(2):
                    X=x+46+a*(w_-150);Y=y+46+b*140;on=dk and (a+b+j)%3==0;c.rectangle(X-8,Y-8,74,100);c.set_source_rgb(*sh(hx("f4ead6")));c.fill();c.rectangle(X,Y,58,84);c.set_source_rgb(*(hx("ffe08a") if on else sh(hx("5a86a4"))));c.fill();c.rectangle(X+27,Y,5,84);c.rectangle(X,Y+38,58,5);c.set_source_rgb(*sh(hx("f4ead6")));c.fill();soft(c,X+29,Y+42,80,80,(1,.86,.45),.5) if on else 0
        g_=sh(hx("dcb486"));grad(c,[(0,lic(g_,.2)),(1,shc(g_,.4))],(-100,1190,1300,900));tap(c,[(-100,1190),(500,1193),(1200,1190)],9,shc(g_,.6),.8,1,1);q=random.Random(5)
        for _ in range(130):x=q.random()*1300-100;y=1200+q.random()**1.3*760;k=.5+(y-1200)/500;c.new_path();E(c,x,y,24*k,9*k);c.set_source_rgba(*q.choice([lic(g_,.4),shc(g_,.35)]),.5);c.fill()
    return fn
def room(c):planks(c,[hx("7a5c5e"),hx("6c5058"),hx("866a62")],1215,5);window(c,690,440,240,270);floor(c,1215,hx("86604a"))
def deck_(c):
    grad(c,[(0,"303a70"),(.5,"6a66a4"),(1,"f0a088")],(-100,-100,1300,1100));soft(c,850,470,220,220,(1,.95,.8),.5);c.new_path();E(c,850,470,58,58);c.set_source_rgb(*hx("fff4d2"));c.fill();[cloud(c,x,y,s,hx("c8a4c0"),hx("8a78ac")) for x,y,s in((220,640,300),(760,760,340))];grad(c,[(0,"4a68a0"),(1,"2c4478")],(-100,860,1300,400));q=random.Random(3);[tap(c,[(x:=q.random()*1200-60,y:=880+q.random()*200),(x+40,y-4),(x+80,y)],5,hx("a0b0dc"),.6) for _ in range(30)]
    wh=hx("f2e8da");[wood(c,x,990,26,200,wh,1,2) for x in range(-40,1200,112)];wood(c,-100,956,1300,38,wh,0,3);floor(c,1180,hx("b88a5c"))
    c.rectangle(40,260,130,930);c.set_source_rgb(*wh);c.fill();soft(c,60,700,60,460,hx("a89ab0"),.7);c.rectangle(30,210,150,110);c.set_source_rgb(*hx("cc624a"));c.fill();c.rectangle(40,260,130,930);c.set_source_rgb(*hx("5a4450"));c.set_line_width(5);c.stroke()
def offc(c):
    wc=hx("ecca8c");c.rectangle(-100,-100,1300,1400);c.set_source_rgb(*wc);c.fill();[(c.rectangle(x,-100,46,1100),c.set_source_rgb(*lic(wc,.35)),c.fill()) for x in range(-90,1200,92)];q=random.Random(3);[soft(c,q.random()*1200,q.random()*1000,200,200,q.choice([lic(wc,.5),hx("d49c60")]),.3) for _ in range(14)];window(c,80,470,210,280,("6ab0e0","b4dcf0","f0f0e0"),0,hx("8a5636"));window(c,790,470,210,280,("6ab0e0","b4dcf0","f0f0e0"),0,hx("8a5636"));pc=hx("9a6242");c.rectangle(-100,980,1300,240);c.set_source_rgb(*pc);c.fill();wood(c,-100,960,1300,34,lic(pc,.2),0,2);[(c.rectangle(x,1014,160,180),c.set_source_rgb(*lic(pc,.14)),c.fill(),c.rectangle(x,1014,160,180),c.set_source_rgb(*shc(pc,.5)),c.set_line_width(6),c.stroke()) for x in range(-90,1200,200)];floor(c,1215,hx("a8744e"))
B={k:bg(paint(fn,"bx_"+k,over=ov),k,bl) for k,fn,ov,bl in(("depot",depot,depot2,4),("street",street(0),None,5),("dusk",street(1),None,5),("room",room,None,5),("deck",deck_,None,4),("office",offc,None,5))}
def arrow(c,x,y,s,col=RED):obj(c,lambda:(path(c,[(x,y-60*s),(x+52*s,y),(x+22*s,y),(x+22*s,y+56*s),(x-22*s,y+56*s),(x-22*s,y),(x-52*s,y)]),c.close_path()),col,WL,5)
def crate(c,x,y,s,rot=0,t=0,open_=0,txt_=1,F=None,label=0,tint=0,peek=0,la=(-120,430),ra=None,lh="mir",rh="mir",held=None,head=0,kick=0):
    """box 660 x 500, closed or cut open so we see Henry"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.rectangle(-330,-250,660,500);c.set_source_rgb(*hx("6a4428"));c.fill()
    if not open_:
        for q in range(4):cc=(WD,hx("bd8850"),hx("d09c62"),hx("ba844c"))[q];wood(c,-326,-246+q*124,652,120,cc,0,4,q+2);c.rectangle(-326,-246+q*124,652,120);c.set_source_rgb(*hx("5a3820"));c.set_line_width(4);c.stroke()
        for q in(-1,1):obj(c,lambda:c.rectangle(q*286-40,-250,80,500),hx("a8743f"),WL,5,lambda:(soft(c,q*286+34,0,30,300,hx("6a4424"),.7),[tap(c,[(q*286-26+k*24,-250),(q*286-24+k*24,0),(q*286-26+k*24,250)],3,hx("6a4424"),.6,1,1) for k in range(3)]));[obj(c,lambda:E(c,q*286,z,8,8),hx("8a8a94"),WL,3) for z in(-214,-94,24,144,214)]
        if txt_:txt(c,"THIS SIDE UP",0,44,84,hx("f0634a"));arrow(c,0,-110,1.15)
        for q in(-1,0,1):
            c.new_path();E(c,q*66,164,21,21);c.set_source_rgb(*WL);c.fill();c.new_path();E(c,q*66,164,16,16);c.set_source_rgb(*hx("1a1016"));c.fill()
            if peek and q<1:
                o=1 if (t*.7)%2.3>.16 else .1;c.new_path();E(c,q*66,164,11,11*o);c.set_source_rgb(1,1,1);c.fill();c.new_path();E(c,q*66+4*sin(t*1.7),164,5.5,6.5*o);c.set_source_rgb(*hx("3a2018"));c.fill()
        if label:obj(c,lambda:c.rectangle(-222,-160,444,280),hx("fbf0d6"),hx("5a3a2a"),5,lambda:soft(c,200,110,220,120,hx("d8bc8a"),.7));txt(c,"TO:",-130,-102,62,RED);txt(c,"FREEDOM",0,-14,94,YL);txt(c,"PHILADELPHIA",0,72,56,(1,1,1))
    else:
        c.save();c.rectangle(-296,-216,592,432);c.clip();grad(c,[(0,"5e4048"),(1,"38242e")],(-296,-216,592,432));[tap(c,[(-296,-108+q*108),(0,-106+q*108),(296,-108+q*108)],5,hx("2c1a24"),.7,1,1) for q in range(4)]
        for q in(-1,0,1):fillp(c,[(q*60-10,-216),(q*60+10,-216),(q*110+50,216),(q*110-50,216)],(1,.92,.6),.13)
        lg=HENRY["leg"];b=2*sin(t*3);bc=HENRY["boot"];K_=max(0,kick);LWs(.86)
        for q,col in((0,shc(lg,.3)),(1,lg)):
            kn=((150,30+b) if q==0 else (100,60+b-10*K_));ft=((188,184) if q==0 else (160+26*K_,196-24*K_));limb(c,[(-60,170+20*q),kn,ft],88,col,lin(lg),shc(col),62);obj(c,lambda:(path(c,[(ft[0]-34,ft[1]-18),(ft[0]+20,ft[1]-26,ft[0]+90,ft[1]-10,ft[0]+96,ft[1]+12),(ft[0]+96,ft[1]+24),(ft[0]-34,ft[1]+24)]),c.close_path()),shc(bc,.2) if q==0 else bc,lin(bc),4)
        P=dict(HENRY,skin=mix(HS,(.76,.24,.18),tint));person(c,(-96,-66+800*.86),.86,P,t,F or ex("worry"),seed=2,shad=0,nolegs=1,lean=-.10,la=la,ra=ra or (206,196),lh=lh,rh=rh,held=held,head=head);mx.LW=3.4;c.restore()
        for a,v in(((-330,-250,660,40),0),((-330,212,660,38),0),((-330,-250,40,500),1),((290,-250,40,500),1)):obj(c,lambda:c.rectangle(*a),WD,WL,5,lambda:wood(c,*a,WD,v,3))
        if txt_:txt(c,"THIS SIDE UP",0,232,36,RED);[arrow(c,q,-230,.24) for q in(-250,250)]
    c.restore()
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"and"),M[1]["s"]-.1,w(1,"paid")-.3,M[2]["s"]-.12,M[3]["s"]-.1,g(3,"he",1),M[4]["s"]-.1,M[5]["s"]-.1,g(5,"and",1),M[6]["s"]-.1,M[7]["s"]-.1,g(7,"and"),M[8]["s"]-.1,M[9]["s"]-.1,M[10]["s"]-.1,g(10,"and",1),M[11]["s"]-.1,g(11,"is"),g(11,"and"),M[12]["s"]-.1,g(12,"how"),M[13]["s"]-.1,g(13,"they")]
EV=dict(jump=w(0,"living")-.05,open=SH[1]+.08,idea=g(0,"own"),henry=g(1,"henry"),coins=[w(1,"paid")+.05+.22*q for q in range(4)],sold=g(2,"sold"),fall=g(2,"anyway"),plan=g(3,"crazy"),label=g(3,"mail"),free=g(3,"freedom"),tape=SH[7]+.08,lb200=g(4,"200"),nails=[w(5,"friends")+.02+.27*q for q in range(5)],water=g(5,"water",0,.22),holes=[w(5,"three")-.1+.24*q for q in range(3)],stamp=g(5,"this"),lift=SH[10]+.16,flip=SH[10]+.80,upside=g(7,"upside"),blood=g(7,"blood"),steps=[w(7,"cannot")-.15+.34*q for q in range(4)],mute=g(7,"make"),beats=[SH[13]+.10+.52*q for q in range(4)],tired=g(9,"tired"),seat=g(9,"they",1),push=g(10,"tip",0,.10),over=g(10,"over",0,.10),sit=w(10,"sit")-.12,saves=g(10,"saves"),knock=[w(11,"knocks")-.10+.20*q for q in range(3)],ask=SH[18],ans=w(11,"all",1)-.12,stand=g(12,"stands",0,.2),reach=g(12,"reaches"),shake=g(12,"how"),two=g(13,"two"),bump=g(13,"men",0,.05))

def cam(i,t,u,d):
    q=u/d;s=sm(q)
    if i==0:return 1.03+.07*s,540,940,0,0,0
    if i==1:j=shake(t-EV["open"]-.30,10,.3);return 1.10+.10*s,560,960,0,*j
    if i==2:return 1.0+.12*sm(dr(t,EV["henry"]-.2,1.4)),540,840,0,0,0
    if i==3:return 1.02+.05*s,540,930,0,0,0
    if i==4:return 1.02+.12*s,560,930,.008*s,0,0
    if i==5:a=sm(dr(t,EV["plan"]-.1,.3));return 1.02+.12*a,540,850,0,0,0
    if i==6:j=shake(t-EV["label"]-.02,16,.25);return 1.04+.14*sm(dr(t,EV["label"]+.3,1.0)),540,980,0,*j
    if i==7:j=shake(t-EV["lb200"],14,.25);return 1.02+.04*s,540,940,0,*j
    if i==8:j=[shake(t-z,11,.2) for z in EV["nails"]];return 1.02+.06*sm(dr(t,EV["water"]-.2,.5)),580,960,0,sum(a for a,_ in j),sum(b for _,b in j)
    if i==9:j=shake(t-EV["stamp"],18,.25);return 1.03+.12*s,540,980,0,*j
    if i==10:j=shake(t-EV["flip"],24);return 1.02,540,950,0,*j
    if i==11:j=shake(t-SH[11]-.02,12,.2);return 1.04+.06*s,540,980,.02*sin(t*1.3),*j
    if i==12:return 1.0+.10*s,540,900,.012*sin(t*1.3),0,0
    if i==13:b=max(math.exp(-max(0,t-z)*9)*(t>z) for z in EV["beats"]);return 1.02+.16*s+.022*b,540,900,-.03*s,0,0
    if i==14:return 1.02+.03*s,540,950,.012*sin(t*1.3),0,0
    if i==15:j=shake(t-EV["over"]-.16,24);j2=shake(t-EV["sit"]-.14,12,.25);return 1.03,540,960,.012*sin(t*1.3),j[0]+j2[0],j[1]+j2[1]
    if i==16:return 1.03+.03*s,540,980,0,0,0
    if i==17:return 1.02+.05*s,540,960,0,0,0
    if i==18:return 1.05,540,960,0,0,0
    if i==19:j=shake(t-EV["ans"],14,.3);return 1.05+.05*sm(dr(t,EV["ans"],.3)),540,980,0,*j
    if i==20:j=shake(t-EV["stand"]-.02,14,.3);return 1.0+.05*s,540,920,0,*j
    if i==21:return 1.05+.03*s,540,920,0,0,0
    if i==22:j=shake(t-EV["bump"],10,.2);return 1.03,540,960,.010*sin(t*1.3),*j
    return 1.10-.07*sm(q),540,940,0,0,0
WHIP.update({3,8,14,17})
DP=lambda x=540,y=1000,R=620:foc(x,y,R,(.70,.68,.76),(.36,.29,.15),.34)
SE=lambda x=540,y=980,R=640:foc(x,y,R,(.76,.70,.90),(.36,.27,.14),.32)
SU=lambda x=540,y=900,R=640:foc(x,y,R,(.80,.78,.84),(.32,.27,.14),.28)
def prah(c,x,y,h,half,r=150,sd=2):[puff(c,x+v*half,y,h,r,8,hx("d8c0a0"),sd+v,.45) for v in(-1,1)]
def intro(c,t):
    ptw(c,B["depot"]);k=EV["jump"];h=t-k;j=30*abs(sin(h*13))*math.exp(-h*5) if h>0 else 0;q=(.030*sin(h*34)*math.exp(-h*5) if h>0 else 0);shd(c,540,1290,440-j*3,44);crate(c,540,1000-j,1.12,q,t,peek=1);prah(c,540,1290,h-.22,370,110);return DP()
def ploca(c,x,y,s,h):
    """the front of the box falls off towards us"""
    if h<.42:
        q=max(0,h)/.42;c.save();c.translate(x,y+250*s);c.scale(1+.10*q,1);sy=cos(q*q*pi/2)
        if sy>.03:c.scale(1,sy);c.translate(0,-250*s);crate(c,0,0,s,0,0)
        c.restore()
    if h<.75 and h>.30:q=min(1,(h-.30)/.1);c.save();c.translate(x,y+262*s);wood(c,-345*s,0,690*s,46*s,WD,0,3);c.rectangle(-345*s,0,690*s,46*s);c.set_source_rgb(*WL);c.set_line_width(5);c.stroke();c.restore()
def porodica(c,t,F,a=1,x0=0,fl=1,dx=0):
    c.push_group();[person(c,(x0+x+dx,1452),s,KID[j],t+j*.3,F,fl=fl,seed=j+3,la=(-150,180) if a<.98 and j==1 else None,lh="mah") for j,(x,s) in enumerate(((40,.50),(300,.42)))];person(c,(x0+170+dx,1440),.80,WIFE,t,F,fl=fl,seed=8,ra=(210,330) if a<.98 else None,rh="mah");person(c,(x0+246+dx,1462),.36,KID[2],t+1,F,fl=fl,seed=7);c.pop_group_to_source();c.paint_with_alpha(a)
def rukavica(c,x,y,q):
    """the hand that takes the money comes from outside the picture"""
    X=x+420*(1-q);co=hx("2e2a3a");limb(c,[(X+520,y+70),(X+250,y+30),(X+70,y)],96,co,hx("14101c"),hx("1c1826"),74);limb(c,[(X+100,y+5),(X+70,y+2),(X+44,y)],82,hx("f3ead8"),hx("6a5a50"),hx("c8b8a0"),76);obj(c,lambda:smooth(c,[(X+56,y-36),(X+4,y-40),(X-60,y-20),(X-92,y-6),(X-84,y+10),(X-30,y+14),(X-10,y+34),(X+56,y+38)]),hx("e8e2da"),hx("4a4048"),5,lambda:soft(c,X,y+30,80,24,hx("a89aa0"),.8))
def cekic(h):
    def fn(c,x,y,a,b):c.save();c.translate(x,y);c.rotate(1.15*h-.25);tap(c,[(-30,6),(40,-4),(118,-10)],22,WL,1,1,1);tap(c,[(-30,6),(40,-4),(118,-10)],13,hx("b8824e"),1,1,1);obj(c,lambda:c.rectangle(92,-52,44,96),hx("9aa4b2"),WL,4,lambda:soft(c,120,30,30,50,hx("5a6472"),.8));c.restore()
    return fn
def mesina(c,x,y,a=0,b=0,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:smooth(c,[(-20,-60),(20,-60),(26,-30),(56,10),(44,60),(0,72),(-44,60),(-56,10),(-26,-30)]),hx("b47c4c"),WL,5,lambda:(soft(c,-40,40,50,50,hx("6a4424"),.8),soft(c,20,0,20,30,(1,.9,.7),.6)));obj(c,lambda:c.rectangle(-17,-88,34,30),hx("8a5a34"),WL,4);c.restore()
def sitw(c,x,y,j,t,F,**k):person(c,(x,y+125),.66,RADN[j],t+j,F,fl=1 if j==0 else -1,sit=1,seed=j*2+3,shad=0,**k)
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:Lb("WHO IS INSIDE?",540,330,128,t,-1,YL);return intro(c,t)
    if i==23:
        r_=intro(c,t-END);pil(c,t,SH[22]+.25,t1=END-.50);Lb("WHO IS INSIDE?",540,330,128,t,END-.42,YL);return r_
    if i==1:
        ptw(c,B["depot"]);k=EV["idea"];q=sk(t,k,.22,.12,.2);shd(c,540,1290,440,44);crate(c,540,1000,1.12,0,t,1,F=mixx(ex("wow",look=(.4,0)),ex("grin",look=(.5,-.1)),dr(t,k-.15,.15)),ra=ap((206,196),(196,60),q),rh="pok" if q>.2 else "mir",head=.06*sin(t*6)*dr(t,k,.1));ploca(c,540,1000,1.12,t-EV["open"]);prah(c,540,1310,t-EV["open"]-.36,400)
        krug(c,776,812,(t-k-.05)/.3,YL,10,30,90);Lb("HIS OWN IDEA",540,330,140,t,k,OR);return DP(520,960,560)
    if i==2:
        ptw(c,B["street"]);st=SH[2]+1.15;k=g(1,"enslaved");person(c,lambda t:(kf(t,[(SH[2]-.1,60),(st,540,"out")]),1455),1.04,HENRY,t,mixx(ex("calm",look=(.9,0)),ex("calm",look=(.05,.05),brow=-.3,frown=.5),dr(t,EV["henry"],.25)),walk=1-dr(t,st-.2,.2),seed=2,head=.05*dr(t,k,.4),lean=.02*dr(t,k,.4));Lb("VIRGINIA, 1849",540,300,128,t,SH[2]+.05,YL,EV["henry"]);Lb("HENRY BROWN",540,300,140,t,EV["henry"],CR);return SU(540,860,600)
    if i==3:
        ptw(c,B["street"]);porodica(c,t,ex("smile",look=(.8,0)),x0=0);cz=EV["coins"];gq=sk(t,SH[3]+.02,.35,0,.08);person(c,(560,1452),.90,HENRY,t,ex("calm",look=(.9,.1),brow=.3),ra=(212,300+8*sin(t*5)),rh="mah",seed=2,lean=.03);rukavica(c,884,1070,gq)
        for j,z in enumerate(cz):
            for m in range(2):
                q=(t-z-.09*m)/.34
                if 0<q<1:coin(c,770+110*q,970+40*q-150*sin(pi*q),1.25,t*.7,j+m)
        [coin(c,838-m*4,1046-m*9,1.0,.45,0) for m in range(sum(t>z+.34 for z in cz))]
        Lb("HE PAID TO",540,270,120,t,SH[3]+.05,YL);Lb("KEEP THEM SAFE",540,390,112,t,SH[3]+.25,YL);return SU(620,980,640)
    if i==4:
        ptw(c,B["dusk"]);a=1-sm((u-.10)/1.05);k=EV["sold"];z=sk(t,SH[4]+.05,.24,.08,.12);f=sm(dr(t,EV["fall"],.35))
        if a>.01:porodica(c,t,ex("sad",look=(.9,.1)),a,-20,1,-90*sm(u/1.1))
        person(c,(800,1452),.92,HENRY,t,mixx(ex("shock",look=(.9,0)),ex("sad",look=(.6,.8)),f),fl=-1,ra=ap(ap((120,440),(224,250),z),(130,470),f),rh="mah" if f<.6 else "mir",seed=2,lean=.09*z*(1-f)+.03*f,head=.14*f);Lb("SOLD ANYWAY",540,330,136,t,k,RED);return SE(760,900,560)
    if i==5:
        ptw(c,B["room"]);k=EV["plan"];z=sk(t,k,.22,.12,.18);person(c,(420,1580),1.06,HENRY,t,mixx(ex("calm",look=(.7,.7),brow=-.2,frown=.4),ex("grin",look=(.5,-.3)),dr(t,k,.15)),ra=ap((196,386+5*sin(t*14)*(t<k)),(196,40),z),rh="pok" if z>.3 else "drz",held=None if z>.3 else (lambda c,x,y,a,b:(crta(c,[(x-6,y+34),(x+34,y-60)],15,WL),crta(c,[(x-6,y+34),(x+32,y-56)],8,hx("c8a04a")))),la=(-60,440),seed=2,shad=0,nolegs=1,head=.10*(1-dr(t,k,.15)),lean=.06*(1-dr(t,k,.15)));desk(c,1210)
        obj(c,lambda:(path(c,[(520,1196),(800,1188),(824,1230),(510,1236)]),c.close_path()),hx("fbf0d6"),WL,4);q=dr(t,SH[5]+.05,k-SH[5]);[crta(c,[ap(a_,b_,cl(q*4-n)),a_],5,hx("6a4a3a")) for n,(a_,b_) in enumerate((((620,1224),(630,1200)),((630,1200),(720,1198)),((720,1198),(722,1222)),((722,1222),(620,1224)))) if q*4>n]
        obj(c,lambda:c.rectangle(892,1110,56,100),hx("f6ecd8"),hx("6a5a50"),4);obj(c,lambda:E(c,920,1212,70,14),hx("c89a4a"),WL,4);flame(c,920,1106,.8+.25*math.exp(-abs(t-k-.1)*5),t);krug(c,628,560,(t-k-.05)/.32,YL,12,40,130);Lb("A CRAZY PLAN",540,330,140,t,k,YL);return dict(LT((.54,.50,.70),[(920,1040,820,(.60,.40,.14),1),(440,860,460,(.24,.18,.08),0)],.38))
    if i==6:
        ptw(c,B["depot"]);k=EV["label"];h=t-k;shd(c,540,1290,440,44);crate(c,540,1000,1.12*(1+.03*math.exp(-max(0,h)*9)*sin(h*30)*(h>0)),.01*sin(t*4),t,txt_=0,peek=1)
        if h>-.16:
            q=cl((h+.16)/.16)**2;c.save();c.translate(540,1000-20);z=1.12*(1.9-.9*q);c.rotate(-.05*q+.3*(1-q));c.scale(z,z);obj(c,lambda:c.rectangle(-222,-160,444,280),hx("fbf0d6"),hx("5a3a2a"),5,lambda:soft(c,200,110,220,120,hx("d8bc8a"),.7));txt(c,"TO:",-130,-102,62,RED);k2=EV["free"];txt(c,"FREEDOM",0,-14,94,YL,k=1+.25*math.exp(-max(0,t-k2)*7)*(t>k2));txt(c,"PHILADELPHIA",0,72,56,(1,1,1));c.restore()
        krug(c,540,980,h/.3,(1,.95,.8),16,330,430);krug(c,540,984,(t-EV["free"])/.35,YL,14,200,330);Lb("MAIL HIMSELF",540,330,140,t,k,OR);return DP(540,980,600)
    if i==7:
        ptw(c,B["depot"]);k=EV["lb200"];z=sk(t,k,.22,.12,.15);shd(c,740,1390,280,34);crate(c,740,1205,.72,.012*sin(t*30)*math.exp(-max(0,t-k)*5)*(t>k),t,txt_=0);person(c,(262,1452),.96,HENRY,t,mixx(ex("flat",look=(.9,.5)),ex("worry",look=(.5,-.2)),dr(t,k,.15)),ra=ap((186,390),(150,140),z),rh="pok" if z<.3 else "mah",la=(-150,440),seed=2,lean=.05*(1-z),head=.08*(1-z)-.05*z);q=sk(t,EV["tape"],.38,0,.14);q=max(.01,q)
        tap(c,[(740-238*q,960),(740,960),(740+238*q,960)],24,WL,1,1,1);tap(c,[(740-232*q,960),(740,960),(740+232*q,960)],11,YL,1,1,1);[tap(c,[(740+v*238*q,924),(740+v*238*q,960),(740+v*238*q,996)],20,WL,1,1,1) for v in(-1,1)];txt(c,"3 FEET",740,870,96,YL,k=bk((t-EV["tape"]-.1)/.3) if t>EV["tape"]+.1 else .01);Lb("TOO SMALL?",540,330,150,t,w(4,"three")-.1,CR,k);Lb("200 POUNDS",540,330,160,t,k,OR);return DP(500,960,680)
    if i==8:
        ptw(c,B["room"]);nz_=EV["nails"];k=EV["water"];hl=EV["holes"];last=max([z for z in nz_ if z<=t],default=-9);nx=min([z for z in nz_ if z>t],default=99);up=max(1-cl((nx-t-.02)/.20)**2 if nx<99 else 0,0);h_=(sm((nx-t)/.10) if nx-t<.10 else sm(1-(nx-t-.10)/.12) if nx-t<.22 else 0) if nx<99 else 0;im=math.exp(-(t-last)*12) if last>0 else 0;j3=sum(t>z for z in hl)
        shd(c,630,1290,380,40);wz=sk(t,k,.26,.1,.15);crate(c,630,1030+5*im,1.0,0,t,1,F=mixx(ex("worry",look=(.2,-.7),lid=.7*(im>.25)),ex("smile",look=(.7,.1)),dr(t,k,.2)) if t<hl[0] else ex("calm",look=(.2+.2*j3,-.9),brow=.5),ra=ap((206,196),(180,250),wz),rh="drz" if wz>.3 else "mir",held=(lambda c,x,y,a,b:mesina(c,x+20,y-20,s=.82*min(1,wz))) if wz>.05 else None,head=-.05*im)
        off=sm(dr(t,k+.1,.5));person(c,lambda t:(148-420*sm(dr(t,k+.05,.6)),1452),.90,RADN[1],t,ex("smile" if im<.3 else "flat",look=(.9,.1)),ra=(190,150-120*h_+22*im),held=cekic(-h_),seed=4,lean=.05*im-.05*h_,walk=min(1,off*4)*(1-off))
        for q,(z) in enumerate(nz_):
            if t>z-.02:nx_=346+q*36;obj(c,lambda:E(c,nx_,792,10,6),hx("b8bcc8"),WL,3);krug(c,nx_,786,(t-z)/.18,YL,8,12,56)
        for q,z in enumerate(hl):
            if t>z:c.new_path();E(c,560+q*70,801,17*min(1.15,bk((t-z)/.2)),15);c.set_source_rgb(1,.93,.66);c.fill();fillp(c,[(552+q*70,810),(568+q*70,810),(600+q*76,1150),(520+q*76,1150)],(1,.94,.66),.18);shard(c,560+q*70,800,t-z,7,hx("d8a868"),WL,300,1300,.35,q+3) if t-z<.5 else 0
        Lb("NAILED SHUT",540,330,146,t,SH[8]+.05,YL,k);Lb("SOME WATER",540,330,146,t,k,hx("9fdcf5"),hl[0]);Lb("3 AIR HOLES",540,330,146,t,hl[0],YL);return foc(620,1000,620,(.66,.62,.78),(.42,.31,.15),.36)
    if i==9:
        ptw(c,B["depot"]);k=EV["stamp"];h=t-k;shd(c,540,1290,440,44);crate(c,540,1000,1.12*(1+.05*math.exp(-max(0,h)*10)*(h>0)),0,t,txt_=h>0,peek=1)
        if -.14<h<=0:q=(h+.14)/.14;c.save();c.translate(540,1000);c.scale(2.2-1.08*q,2.2-1.08*q);txt(c,"THIS SIDE UP",0,44,84,hx("f0634a"));arrow(c,0,-110,1.15);c.restore()
        krug(c,540,960,h/.32,(1,.9,.7),16,330,440);Lb("ONE SIMPLE RULE",540,330,114,t,SH[9]+.05,CR);return DP(540,1000,600)
    if i==10:
        ptw(c,B["depot"]);a0,b0=EV["lift"],EV["flip"];q=cl((t-a0)/(b0-a0));a=sm(q);z=sin(pi*q)**.8 if 0<q<1 else 0;o=.05*math.exp(-max(0,t-b0)*9)*sin((t-b0)*30)*(t>b0);ap_=-.05*sin(pi*cl(u/.16))
        for x,j,fl,lk in((130,0,1,(-.9,-.6)),(955,2,-1,(.2,-.7))):person(c,(x,1452),.90,RADN[j],t,ex("smile",look=lk,mo=.18) if t<b0+.12 else ex("grin" if j else "smile",look=(.9,-.1)),fl=fl,ra=(204,330-210*z) if q<1 else (150,440-250*sk(t,b0+.10,.2,0,.2)),rh="mah",la=(-60,430),seed=3+j,lean=.06*z-.06*(q<=0)*sin(pi*cl(u/.16)),head=.05*sin(t*8+j))
        shd(c,540,1300,360-120*z,40);crate(c,540,1070-190*z,.88,pi*a+o+ap_,t,peek=1);prah(c,540,1290,t-b0,320)
        [txt(c,"~" if m else "o",170+60*m,540-50*((t*1.6+m*.5)%1),1) for m in range(0)];Lb("NOBODY READS IT",540,330,118,t,g(6,"nobody"),RED);return DP(540,1000,680)
    if i==11:
        ptw(c,B["deck"]);k=EV["blood"];r_=.02*sin(t*1.9);wh=.5+.5*sin(t*7);sx=10*sin(t*1.9);shd(c,540+sx,1300,440,44);crate(c,540+sx,1000,1.18,pi+r_,t,1,F=mixx(ex("shock",look=(.6*sin(t*6),0)),ex("worry",look=(.6*sin(t*5),0),mo=.25,lid=.15),dr(t,k,.3)),tint=.28*sm((t-k)/1.2),ra=(200+20*sin(t*7)*(t<k),150+30*sin(t*9)*(t<k)) if t<k else (206,190),rh="mah" if t<k else "mir",la=(-150,170+30*sin(t*8)) if t<k else (-80,150),lh="mah",kick=wh if t<k else 0,head=.06*sin(t*7)*(t<k))
        for m in range(5):
            q=((t-k)*1.2+m/5)%1
            if t>k:tap(c,[(480+m*44,900+190*q),(480+m*44,926+190*q),(480+m*44,956+190*q)],12*sin(pi*q)+.5,RED,.75,.3,.3)
        Lb("UPSIDE DOWN",540,330,150,t,EV["upside"],RED);return SE(540,1010,560)
    if i==12:
        ptw(c,B["deck"]);k=EV["mute"];x=[z for z in EV["steps"]];F=ex("worry",mo=0,look=(.9*sin((t-SH[12])*2.4),.6))
        crate(c,400,820,1.95,pi+.006*sin(t*20),t,1,txt_=0,F=F,tint=.26,ra=ap((206,190),(52,102),sk(t,k,.25,.08,.1)),rh="mah")
        X=1180-1300*sm((t-SH[12]-.1)/(d-.05));bo=abs(sin((X)*.02))*16;c.save();c.translate(X,1270-bo)
        for lg in(-1,1):s_=70*sin(X*.022)*lg;obj(c,lambda:(path(c,[(-46,-90),(46,-90),(40+s_,560),(-34+s_,560)]),c.close_path()),hx("1e1a30"),hx("100c1c"),4);obj(c,lambda:(path(c,[(-50+s_,540),(60+s_,540),(80+s_,600),(-50+s_,600)]),c.close_path()),hx("16121f"),hx("0c0814"),4)
        c.restore();Lb("NOT A SOUND",540,300,150,t,k-.3,CR);return LT((.62,.56,.74),[(560,900,600,(.46,.33,.15),0)],.44)
    if i==13:
        grad(c,[(0,"3a2034"),(1,"160c18")],(-140,-140,1400,2300));b=max(math.exp(-max(0,t-z)*7)*(t>z) for z in EV["beats"])
        for z in EV["beats"]:
            h=(t-z)/.7
            if 0<h<1:c.new_path();E(c,540,900,300+520*h,300+520*h);c.set_source_rgba(.9,.28,.26,.45*(1-h));c.set_line_width(30*(1-h)+2);c.stroke()
        c.save();c.translate(540,900);c.rotate(pi);p=1+.03*b;c.scale(p,p);person(c,(0,800*2.1),2.1,dict(HENRY,skin=mix(HS,(.70,.22,.18),.24)),t,ex("worry",smile=0,mo=.30-.12*sm(u/d),lid=.15+.55*sm(u/d),look=(0,.2)),seed=2,shad=0,nolegs=1,blink=False,head=.10*sm(u/d));c.restore();f=1-.45*sm(u/d);return LT((.36*f,.30*f,.44*f),[(540,900,560,(.70*f,.50*f,.34*f),0)],.55)
    if i==14:
        ptw(c,B["deck"]);t1=EV["tired"];sx=4*sin(t*1.9);shd(c,770,1330,300,34);crate(c,770+sx,1130,.80,pi,t,1,F=ex("sad",look=(-.6,0),lid=.5) if t<g(9,"two") else ex("wow",look=(-.9,0)),tint=.26);e=SH[14]+1.25;wk=1-dr(t,e-.15,.2);wp=sk(t,t1,.22,.1,.12);ya=sk(t,EV["seat"]-.05,.3,.1,.12);pt_=sk(t,EV["seat"]+.55,.2,.1,.2)
        person(c,lambda t:(kf(t,[(SH[14]-.1,-140),(e,400,"out")]),1432),.82,RADN[0],t,ex("sad",look=(.7,.4),lid=.45,mo=.25) if t<EV["seat"]+.5 else ex("smile",look=(.9,.5)),walk=wk*.8,seed=3,lean=.06,la=(-150,440),ra=ap(ap((130,460),(70,30+10*sin(t*9)),wp),(206,330),pt_),rh="mah" if pt_<.5 else "pok",sp=.7);person(c,lambda t:(kf(t,[(SH[14]-.1,-330),(e,170,"out")]),1465),.86,RADN[1],t+1,ex("laugh",lid=.9,smile=-.2) if t1+.3<t<EV["seat"]+.4 else ex("flat",look=(.8,.3),lid=.35),walk=wk*.8,la=ap((-150,450),(-176,70),ya),lh="mah",ra=ap((130,460),(60,90),sk(t,t1+.3,.2,.1,.1)*(1-ya)),rh="mah",seed=6,lean=-.07*ya,sp=.7)
        Lb("TWO TIRED MEN",540,330,128,t,g(9,"two"),YL,EV["seat"]);Lb("NEED A SEAT",540,330,150,t,EV["seat"],OR);return SE(520,980,700)
    if i in(15,16,22):
        ptw(c,B["deck"]);a0,b0=EV["push"],EV["over"]+.14;v=cl((t-a0)/(b0-a0)) if i==15 else 1;a=v*v*(3-2*v);kk=EV["sit"];shd(c,540,1430,400,36);Y=1170;sq=sk(t,kk+.10,.16,0,.3) if i==15 else 1;dn=7*math.exp(-max(0,t-kk-.12)*8)*(t>kk+.12)
        bp=t-EV["bump"];jm=(34*abs(sin(bp*11))*math.exp(-bp*5) if bp>0 else 0) if i==22 else 0
        if i==22:crate(c,540,Y-jm*.35,1.0,.012*sin(bp*30)*math.exp(-max(0,bp)*5)*(bp>0),t,peek=1)
        else:crate(c,540,Y-130*sin(pi*v)+dn,1.0,pi+pi*a+(.05*sin((t-b0)*26)*math.exp(-max(0,t-b0)*9) if t>b0 else 0),t,1,F=ex("shock",look=(.7*sin(t*9),0)) if t<b0+.25 else ex("wow",look=(.3,-.7)) if i==15 else mixx(ex("calm",lid=.8,mo=.3),ex("grin",look=(.5,-.6)),dr(t,EV["saves"],.2)),tint=.26*(1-sm((t-b0)/2.0)),kick=sin(pi*v),ra=None if i==15 or t<EV["saves"] else ap((206,196),(190,70),sk(t,EV["saves"],.2,.1,.2)),rh="mir" if i==15 or t<EV["saves"] else "mah")
        prah(c,540,1420,t-b0,350) if i==15 else 0
        if i>15 or t>kk:
            q=sq;F2=[ex("smile",lid=.55,look=(.8,0)),ex("smug",look=(.8,0),lid=.3)] if i<22 or bp<0 else [ex("wow",look=(.9,.6)),ex("shock",look=(.9,.6))]
            for j,x in enumerate((285,805)):
                k_=dict(ra=(120,130) if j==0 and i==22 and bp<0 else None,rh="drz") if i==22 else {};k_=dict(la=(-190,120),lh="mah",ra=(190,110),rh="mah") if i==22 and bp>0 and j else k_;sitw(c,x,Y-250-90*(1-q)+dn+2*sin(t*2+j)-jm,j,t,F2[j],lean=-.06*(1-q)+(.05*sin(t*1.6+j) if i==16 else 0),**k_)
        else:
            pu=sk(t,a0,.18,.14,0);pl=(t-b0)/.1;[person(c,(x+fl*50*pu,1452),.86,RADN[j],t,ex("angry" if v>0 else "smile",look=(.9,0),mo=.1),fl=fl,ra=(150+56*pu,300-110*sin(pi*v)),rh="mah",la=(130+50*pu,360-110*sin(pi*v)),lh="mah",seed=3+j,lean=-.10*sin(pi*cl((t-a0+.14)/.14))*(t<a0)+.12*pu*(1-cl(pl))) for j,x,fl in((0,95,1),(1,990,-1))]
        if i==16:Lb("SAVED HIS LIFE",540,245,122,t,EV["saves"],GR);[tap(c,[(540+q*90,1010-60*((t*1.1+q*.3)%1)),(546+q*90,980-60*((t*1.1+q*.3)%1)),(540+q*90,950-60*((t*1.1+q*.3)%1))],9,(1,1,1),.0) for q in()]
        elif i==22:Lb("THESE TWO?",540,356,112,t,SH[22]+.05,YL);pil(c,t,SH[22]+.25,t1=END-.50)
        return SE(540,1080,620)
    if i in(17,18,19):
        ptw(c,B["office"]);kn=EV["knock"];kb=max(math.exp(-abs(t-z)*22) for z in kn);h=t-EV["ans"];jp=70*sin(pi*cl(h/.34)) if h>0 else 0;sc_=h>0
        person(c,lambda t:(900+40*dr(t,EV["ans"],.3),1452-jp*.8),.88,GOSP[1],t,ex("calm" if i==17 else "wow",look=(.8,.4)) if not sc_ else ex("shock",look=(.8,.4)),fl=-1,ra=None if not sc_ else (190,80),rh="mah",la=None if not sc_ else (-180,140),lh="mah",seed=6,air=jp/110,shad=1456,lean=-.05*sc_);shd(c,548,1420,330,36);crate(c,548,1220-8*kb-(16*abs(sin(h*14))*math.exp(-h*4) if h>0 else 0),.78,.02*sin(t*40)*(0<h<.4),t,peek=1)
        person(c,lambda t:(196-46*dr(t,EV["ans"],.3),1452-jp),.88,GOSP[0],t,ex("worry",t,i==18,look=(.8,.5)) if not sc_ else ex("shock",look=(.8,.4)),ra=(186,322-70*(1-kb)*(i==17 and kn[0]-.3<t<kn[2]+.2)) if not sc_ else (190,60),rh="drz" if not sc_ else "mah",la=None if not sc_ else (-190,90),lh="mah",seed=5,lean=.09*(not sc_)-.06*sc_,air=jp/90,shad=1456,head=.08*(not sc_))
        [krug(c,392,1015,(t-z)/.2,YL,8,20,80) for z in kn];Lb("27 HOURS LATER",540,330,124,t,SH[17]+.05,YL,SH[18])
        if i==18:bubble(c,450,400,720,240,215,620,["IS ALL RIGHT","IN THERE?"],92,hx("4a72b4"),cl(u/.3))
        if sc_:bubble(c,560,470,820,190,548,1010,["ALL RIGHT, SIR!"],100,RED,cl(h/.3))
        return SU(548,1080 if i!=18 else 960,640)
    if i in(20,21):
        ptw(c,B["office"]);c.save();c.translate(540,800);c.rotate(t*.08);k=EV["stand"];q=sk(t,k,.30,.12,.16);kr=EV["reach"];rq=sk(t,kr,.24,.12,.16);hs=EV["shake"];sh=26*sin((t-hs)*15)*(t>hs)*math.exp(-max(0,t-hs-.8)*2)
        [(c.rotate(2*pi/14),fillp(c,[(0,0),(-110,-1500),(110,-1500)],(1,.96,.66),.20*cl(q))) for _ in range(14)];c.restore()
        gr=sk(t,hs-.3,.22,.1,.1);person(c,(150,1452),.84,GOSP[0],t,ex("shock" if t<kr else "wow",look=(.9,-.3)),la=(-180,150),lh="mah",ra=(180,140),rh="mah",seed=5,lean=-.05);person(c,(950-24*gr,1452),.84,GOSP[1],t,ex("wow",look=(.9,-.2)) if t<kr+.2 else ex("grin",look=(.9,-.2)),fl=-1,ra=ap((130,460),(212,150+sh),gr),rh="mah" if t<hs else "drz",seed=6,lean=.05*gr)
        c.save();c.rectangle(-100,-100,1300,1140);c.clip();person(c,(540,1370+420*(1-q)),.96,HENRY,t,ex("smile",look=(.5,0)) if t<k+.2 else ex("grin",t,i==21,look=(.7,0)),ra=ap((140,420),(214,302+sh),rq),rh="mah" if t<hs else "drz",la=(-140,430),seed=2,shad=0,nolegs=1,lean=.04*rq);c.restore();shd(c,540,1440,330,34);crate(c,540,1235,.80,.02*sin((t-k)*30)*math.exp(-max(0,t-k)*6)*(t>k),t);obj(c,lambda:c.rectangle(268,1018,544,34),WD,WL,5,lambda:wood(c,268,1018,544,34,WD,0,3))
        h=t-k-.05
        if h<0:c.save();c.translate(540,1012);obj(c,lambda:c.rectangle(-280,-20,560,40),WD,WL,5,lambda:wood(c,-280,-20,560,40,WD,0,3));c.restore()
        elif h<1:c.save();c.translate(540-560*h,1000-1500*h+2100*h*h);c.rotate(-7*h);obj(c,lambda:c.rectangle(-280,-20,560,40),WD,WL,5,lambda:wood(c,-280,-20,560,40,WD,0,3));c.restore()
        if h>0:prah(c,540,1015,h,290,120)
        if i==20:Lb("FREE!",540,310,210,t,k+.12,YL)
        else:bubble(c,540,285,880,210,560,470,["HOW DO YOU DO,","GENTLEMEN?"],84,RED,cl(u/.3))
        return SU(560,840,640)
if __name__=="__main__":
    json.dump(EV,open("ev.json","w"));go(scene,SH,cam)
