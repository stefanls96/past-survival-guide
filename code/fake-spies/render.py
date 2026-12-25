import sys;sys.path.insert(0,"../lik")
from sprops import *
from props import rays
TXT=["This man got a medal from Hitler. And a medal from Britain. For the same job.","1941. Juan wants to spy for Britain. They say no. Three times.","So he goes to the Germans, and says: send me to London!","They say yes. But Juan never goes to London. He sits in Portugal, with a tourist guide, and makes everything up.","He even writes that men in Glasgow would do anything for a litre of wine. In Scotland!","And the Germans believe him.","So he invents a helper. Then another. In the end, he has 27. Not one of them exists. And the Germans pay for them all.","One day, a fake agent misses big news. Juan says he got sick. Then, that he died.","So the Germans agree to pay a pension. To his widow. Who also does not exist.","By now, Britain has finally hired him.","Then comes D-Day. Juan tells the Germans: Normandy is only a trick! And they keep whole divisions waiting in the wrong place.","For that, Germany gives him a medal. And so does Britain."]
setup(TXT,[(6,"twenty","-seven","27"),(10,"d","-day","d-day"),(10,"d","day","d-day")]);M=G.M
P_=lambda f,k,b:bg(paint(f,k),k,b)
OB=P_(office("b8554a","a8483e","9a6a48","d8a870"),"ob",6);OG=P_(office("8ea494","7c9484","8a6850","c4b48c"),"og",6);LI=P_(lisbon,"li",3.5);NI=P_(night,"ni",0);HI=P_(high,"hi",5);SE=P_(seabg,"se",2);DD=P_(dday,"dd",2);FI=P_(field,"fi",4);YA=P_(yard,"ya",3)
aft=lambda i,t0:[q[1] for q in M[i]["w"] if q[1]>t0][0]
SH=[0,w(0,"britain")-.45,w(0,"same")-.3,M[1]["s"]-.1,w(1,"they")-.12,M[2]["s"]-.1,M[3]["s"]-.1,w(3,"but")-.1,w(3,"he")-.12,M[4]["s"]-.1,w(4,"in",1)-.15,M[5]["s"]-.1,M[6]["s"]-.1,w(6,"end")-.45,aft(6,w(6,"exists"))-.12,M[7]["s"]-.1,w(7,"juan")-.12,w(7,"then")-.05,M[8]["s"]-.1,w(8,"who")-.15,M[9]["s"]-.1,M[10]["s"]-.1,w(10,"juan")-.1,aft(10,w(10,"trick"))-.1,M[11]["s"]-.1,w(11,"and")-.15]
EV=dict(m1=w(0,"medal")-.05,m2=w(0,"britain")-.18,same=w(0,"same")-.2,hire=w(1,"wants")-.1,no=[w(1,"no")-.06,w(1,"three")-.04,w(1,"times")-.04],door=10.15,send=w(2,"send")-.12,yes=w(3,"yes")-.10,never=w(3,"never")-.08,cross=w(3,"london",1)-.08,book=w(3,"tourist")-.12,make=w(3,"makes")-.08,type=[w(4,x)-.10 for x in("men","glasgow","anything","wine")],clink=w(4,"scotland")-.05,stamp=w(5,"believe")-.05,a1=w(6,"helper")-.22,a2=w(6,"another")-.18,cnt=[w(6,"end")-.40,w(6,"27")-.08],none=w(6,"exists")-.10,pay=w(6,"pay")-.25,miss=w(7,"misses")-.08,sick=w(7,"sick")-.25,died=w(7,"died")-.15,sackt=w(8,"pension")-.25,widow=w(8,"widow")-.22,gone=w(8,"exist")-.12,hired=w(9,"hired")-.12,boats=46.75,radio=w(10,"normandy")-.12,trick=w(10,"only")-.10,wrong=w(10,"wrong")-.12,g1=w(11,"medal")-.12,g2=w(11,"britain")-.12)
DY=lambda x,y,R=560:foc(x,y,R,(.78,.75,.84),(.34,.29,.17))
def cam(i,t,u,d):
    q=u/d;s=sm(q);j=(0,0)
    if i==0:j=shake(t-EV["m1"]-.06,8,.2);return 1.02+.10*s,540,860,0,*j
    if i==1:return 1.09,540,860,0,0,0
    if i==2:return 1.09+.10*s,540,800,0,0,0
    if i==3:return 1.02+.08*s,540,930,0,0,0
    if i==4:j=[shake(t-z,20,.25) for z in EV["no"]];return 1.03+.035*sum(t>z for z in EV["no"]),570,900,0,sum(a for a,_ in j),sum(b for _,b in j)
    if i==5:return 1.02+.06*sm(dr(t,EV["send"],.4)),520,880,0,0,0
    if i==6:return 1.06,540,900,0,0,0
    if i==7:j=shake(t-EV["cross"],20);return 1.02+.10*s,540,960,0,*j
    if i==8:a=sm(dr(t,EV["book"],.35))-sm(dr(t,EV["make"],.35));return 1.04+.10*a,540,900,0,0,0
    if i==9:return 1.04+.12*s,540,880,-.01+.02*s,0,0
    if i==10:return 1.04,540,960,.02*sin(t*4),0,0
    if i==11:j=shake(t-EV["stamp"],14,.25);return 1.06+.10*s,540,900,0,*j
    if i==12:return 1.04+.04*s,560,960,0,0,0
    if i==13:a=sm(dr(t,EV["cnt"][0],EV["cnt"][1]-EV["cnt"][0]));return 1.20-.18*a,540,900+80*a,0,0,0
    if i==14:return 1.05,540,960,0,0,0
    if i==15:return 1.04+.08*s,540,920,0,0,0
    if i==16:return 1.02+.12*s,540,900,0,0,0
    if i==17:j=shake(t-EV["died"],20);return 1.03+.09*s,560,950,0,*j
    if i in(18,19):return 1.05+.06*sm(dr(t,EV["widow"],.4)),560,960,0,0,0
    if i==20:j=shake(t-EV["hired"],12);return 1.04+.08*s,540,900,0,*j
    if i==21:j=shake(t-EV["boats"]-.35,14,.5);j2=shake(t-EV["boats"]-.85,16,.5);return 1.08,540+30*sin(t*1.2),1000,0,j[0]+j2[0],j[1]+j2[1]
    if i==22:return 1.0+.05*s,540,900,0,0,0
    if i==23:j=shake(t-EV["wrong"],12);return 1.10-.07*s,540,980,0,*j
    if i==24:return 1.09-.05*s,540,860,0,0,0
    return 1.02+.04*(1-s),540,860,0,0,0
WHIP.update({5,8,12,21})
def award(c,t,a,b,F,ta,tb):
    c.rectangle(-200,-200,1480,2320);c.set_source_rgb(*hx("34162e"));c.fill();rays(c,"8a3048","34162e",760,t);dn=lambda q,t0:-420*(1-min(1.2,q))
    person(c,(540,2010-10*sin(pi*cl((t-ta)/.22))-10*sin(pi*cl((t-tb)/.22))),1.40,JUAN,t,F,seed=2,shad=0,lean=.03*sin(t*1.7),head=.05*sin(t*1.7+.5))
    for q,x,kd,t0 in((a,205,0,ta),(b,875,1,tb)):
        if q>.01:c.save();c.translate(x,520+dn(q,t0));c.rotate(.34*math.exp(-max(0,t-t0)*2.2)*sin((t-t0)*8)+.04*sin(t*2+kd));medal(c,0,190,1.40,kd,0);c.restore();krug(c,x,700,(t-t0-.12)/.3,(1,.96,.72),12,150,260)
    for k in range(6):
        g=(t*.9+k/6)%1;x,y=[(120,560),(300,860),(790,540),(970,860),(80,790),(1000,680)][k];z=26*sin(pi*g)
        if (k in(0,1,4) and a>.8) or (k in(2,3,5) and b>.8):fillp(c,[(x,y-z),(x+z*.2,y-z*.2),(x+z,y),(x+z*.2,y+z*.2),(x,y+z),(x-z*.2,y+z*.2),(x-z,y),(x-z*.2,y-z*.2)],(1,.96,.72)) if z>1 else 0
def olovka(c,x,y,a,b):crta(c,[(x-4,y+30),(x+44,y-64)],15,hx("2a2430"));crta(c,[(x-4,y+30),(x+42,y-60)],8,hx("c8a04a"))
def pisac(c,t,F,n=9,wr=1,x=330):
    ptw(c,LI);cork(c,t,n);person(c,(x,1580),1.08,JUAN,t,F,ra=(196+10*sin(t*15)*wr,414+5*sin(t*19)*wr),held=olovka,la=(-60,420),lean=.05,seed=2,shad=0,nolegs=1,head=.03*sin(t*3)+.03);desk(c,1210);paperp(c,x+250,1206,230,60,0,2);obj(c,lambda:E(c,880,1206,64,14),hx("e8e4ea"),hx("4a4454"),4);obj(c,lambda:(path(c,[(836,1144),(840,1200,860,1204,880,1204),(900,1204,922,1200,926,1144)]),c.close_path()),hx("f6f2f4"),hx("4a4454"),4,lambda:soft(c,846,1180,30,40,hx("b8b0c4"),.8));[tap(c,[(866+k*26,1130),(874+k*26+8*sin(t*3+k),1100),(862+k*26,1066)],7,(1,1,1),.55) for k in(0,1)]
def avion(c,x,y,rot,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);pl=hx("d8dce4");pn=hx("3a3c48");obj(c,lambda:(path(c,[(10,0),(-40,-90),(-10,-94),(44,0),(-10,94),(-40,90)]),c.close_path()),mix(pl,(0,0,.2),.15),pn,5);obj(c,lambda:(path(c,[(-90,0),(-80,-22,60,-26,92,0),(60,26,-80,22,-90,0)]),c.close_path()),pl,pn,5,lambda:soft(c,20,14,80,14,hx("8a90a4"),.8));obj(c,lambda:(path(c,[(-70,0),(-100,-36),(-80,-38),(-46,0),(-80,38),(-100,36)]),c.close_path()),RED,pn,5);c.restore()
def eksp(c,x,y,h,s=1):
    if 0<h<.8:
        soft(c,x,y,240*s,200*s,(1,.8,.4),.8*(1-h/.8))
        for j in range(12):a=j*pi/6;d=s*230*(1-math.exp(-h*7));k=s*(60+30*rnd(j))*(1-h/.9);c.new_path();E(c,x+cos(a)*d,y+sin(a)*d*.7-120*h*s,k,k);c.set_source_rgba(*((1,.82,.4) if h<.16 else hx("6a6474")),.9*(1-h/.8));c.fill()
def scene(c,i,t):
    u=t-SH[i]
    if i in(0,1,2):
        a=sk(t,EV["m1"],.26,0,.18);b=sk(t,EV["m2"],.26,0,.18);F=ex("smug",look=(-.7,-.2)) if i==0 else mixx(ex("smug",look=(.9,-.2)),ex("grin",look=(.9,-.2)),dr(t,EV["m2"],.15)) if i==1 else ex("smug",look=(.95*sin(t*5),-.1));award(c,t,a,b,F,EV["m1"],EV["m2"])
        if i==0:Lb("MEDAL FROM HITLER",540,300,100,t,EV["m1"]+.05,YL) if t>EV["m1"] else Lb("WHO IS THIS?",540,300,120,t,-1,CR)
        elif i==1:Lb("MEDAL FROM BRITAIN",540,300,98,t,EV["m2"],YL)
        else:Lb("SAME JOB?!",540,300,176,t,EV["same"],OR)
        return foc(540,820,640,(.68,.62,.70),(.42,.34,.18),.38)
    if i in(3,4):
        ptw(c,OB);n=EV["no"];k=sum(t>=q for q in n) if i==4 else 0;last=t-n[k-1] if k else 9;pun=sk(t,n[k-1],.10,.12,.2)*math.exp(-max(0,last-.18)*7) if k else 0
        person(c,(805,1452),.94,BRIT,t,ex("shout" if k and last<.30 else "angry",look=(.9,.1)),fl=-1,ra=ap((60,350),(262,196),pun) if i==4 else (-20,330),rh="mah" if pun>.3 else "drz",la=(36,330) if i==3 else None,lh="drz",lean=.07*pun,seed=3)
        hx_=lambda t:(295-44*sum(sk(t,q,.16,0,.3) for q in n)*(t>SH[4]) if t>SH[4] else kf(t,[(SH[3],-120),(SH[3]+.75,295,"out")]),1452)
        jm=sk(t,EV["hire"],.22,.14,.2);person(c,hx_,.86,JUAN,t,ex("smile",look=(.9,-.2)) if t<EV["hire"] else ex("grin",t,1,look=(.9,-.2)) if i==3 else mixx(mixx(ex("smile",look=(.9,-.2)),ex("worry",look=(.9,.1)),cl(k)),ex("sad",look=(.6,.8)),cl(k-2)),ra=ap((140,440),(214,84+18*sin(t*10)),jm) if i==3 and jm>.02 else None,rh="mah",walk=(1-dr(t,SH[3]+.62,.12)) if i==3 else 0,lean=-.10*pun,seed=2,head=-.10*pun+.08*cl(k-2))
        if i==3:Lb("1941",540,330,210,t,SH[3]+.05,YL,EV["hire"]);Lb("\"HIRE ME!\"",540,330,150,t,EV["hire"],YL)
        else:[stampno(c,220+q*320,330+(q%2)*40,t,n[q],(-.12,.05,-.06)[q]) for q in range(3)]
        return DY(800 if i==4 else 420,880)
    if i in(5,6):
        ptw(c,OG);k=EV["send"];ys=EV["yes"];wl=lambda t:(kf(t,[(SH[5],-140),(SH[5]+.85,285,"out")]) if i==5 else 285,1452-(46*abs(sin((t-ys)*7)) if i==6 and t>ys else 0))
        gv=sk(t,ys+.12,.24,.12,.16) if i==6 else 0
        def karta(c,x,y,a,b):obj(c,lambda:c.rectangle(x-10,y-70,170,100),hx("fdf5e2"),hx("6a5040"),mx.LW,lambda:soft(c,x+130,y+20,80,50,hx("d8c4a0"),.7));c.save();c.translate(x+76,y-20);c.scale(-1,1);txt(c,"LONDON",0,0,40,RED);c.restore()
        person(c,(810,1452),.94,GERM,t,ex("grin",look=(.9,.2)) if i==6 else mixx(ex("flat",look=(.9,.1)),ex("wow",look=(.9,.1)),dr(t,k,.2)),fl=-1,ra=ap((130,460),(236,300),gv) if i==6 else (64,340),held=karta if gv>.3 else None,rh="mah" if i==6 else "drz",la=None if i==6 else (-70,340),lh="mir" if i==6 else "drz",seed=5)
        sp_=sk(t,k,.22,.16,.2);person(c,wl,.86,JUAN,t,ex("smile",look=(.9,-.2)) if t<k else ex("grin",t,1,look=(.9,-.3)) if i==5 else ex("laugh" if int(t*3)%2 else "grin",look=(.9,-.2)),ra=ap((140,440),(196,36+16*sin(t*11)),sp_) if sp_>.02 else None,rh="mah",la=(-186,60+20*sin(t*12)) if i==6 and t>ys else None,lh="mah",walk=1-dr(t,SH[5]+.72,.12) if i==5 else 0,seed=2,air=.4*abs(sin((t-ys)*7)) if i==6 and t>ys else 0,shad=1456)
        if i==5:q=cl((t-k)/.35) if t>k else 0;bubble(c,430,400,740,200,310,600,["SEND ME TO LONDON!"],74,hx("c0392f"),q)
        else:Lb("\"YES!\"",540,350,200,t,ys,GR)
        return DY(310 if i==5 else 640,860)
    if i==7:
        mapbg(c);a=EV["never"];b=EV["cross"];q=sm((t-SH[7]-.05)/.60)*.46;bk_=max(0,t-a-.05);q=max(0,q-.46*sm(bk_/.75)) if t>a else q;pts=[((1-k)**3*330+3*(1-k)**2*k*350+3*(1-k)*k*k*560+k**3*790,(1-k)**3*1330+3*(1-k)**2*k*1100+3*(1-k)*k*k*860+k**3*690) for k in [m/40 for m in range(41)]];c.set_dash([26,20]);c.new_path();[c.line_to(*p) for p in pts];c.set_source_rgb(1,1,1);c.set_line_width(12);c.stroke();c.set_dash([])
        pin(c,790,690,hx("5a8ad0"),1.1);pin(c,318,1330,RED,1.1);I_=min(39,int(q*40));f_=q*40-I_;X,Y=ap(pts[I_],pts[I_+1],f_);an_=math.atan2(pts[I_+1][1]-pts[I_][1],pts[I_+1][0]-pts[I_][0])+(pi*sm(bk_/.22) if t>a else 0);c.save();c.translate(18,26);avion(c,X,Y,an_,1);c.restore() if 0 else c.restore();avion(c,X,Y,an_+.05*sin(t*18),1.05)
        txt(c,"LONDON",860,452,76,(1,1,1));txt(c,"PORTUGAL",620,1290,76,(1,1,1))
        if t>b:g=bk((t-b)/.25);TX.append((lambda c,tt:(c.translate(810,600),c.scale(g*1.1,g*1.1),[(tap(c,[(-130,-130),(0,0),(130,130)],wd,cc,1,1,1),tap(c,[(130,-130),(0,0),(-130,130)],wd,cc,1,1,1)) for wd,cc in((62,hx("211a29")),(40,RED))]),0,0,0,t,0,0,0))
        Lb("NEVER WENT",540,235,140,t,a,RED);return DY(X+60,Y,620)
    if i==8:
        k=EV["book"];z=sk(t,k,.28,.10,.18) if t>k-.1 else 0;u2=EV["make"];out=sm(dr(t,u2-.05,.25));n=0 if t<u2 else int((t-u2)*10);pisac(c,t,mixx(ex("smug",look=(.8,.8)),ex("grin",look=(.7,.7)),dr(t,u2,.2)),n,1 if t>u2 else .15)
        if z>0:q=z*(1-out);soft(c,560,840,520,520,(1,.96,.8),.5*cl(q));bookp(c,560+370*out,840-900*(1-min(1,z))+290*out,2.0*(1-out)+.62*out,.12*out+.04*sin(t*3))
        for m in range(4):h=(t*1.3+m/4)%1;(txt(c,"!?*"[m%3],330+90*sin(m*2.1+t)+40*m,700-190*h,54*(1-h)+20) if t>u2 and h<.9 else 0)
        Lb("HIS SOURCE:",540,310,130,t,k+.24,YL,u2);Lb("MADE IT ALL UP",540,215,122,t,u2,YL);return DY(560 if t<u2 else 640,860,600)
    if i==9:
        ptw(c,NI);en=sk(t,SH[9]+.05,.30,0,.10);tp=EV["type"];kt=max(math.exp(-max(0,t-z)*16)*(t>z) for z in tp);c.save();c.translate(540,850+900*(1-en)+9*kt);c.rotate(-.03+.01*sin(t*2)+.25*(1-en));obj(c,lambda:c.rectangle(-420,-440,840,880),hx("fbf0d6"),hx("4a3a34"),6,lambda:(soft(c,380,400,420,360,hx("d4b88a"),.6),soft(c,-400,-400,300,240,hx("e4ccA0"),.5)));txt(c,"SECRET REPORT",0,-350,76,RED);crta(c,[(-340,-290),(0,-286),(340,-290)],7,hx("8a7060"))
        for q,(s_,z) in enumerate((("MEN IN",tp[0]),("GLASGOW",tp[1]),("WANT ONLY",tp[2]),("WINE!",tp[3]))):
            if t>z:txt(c,s_,0,-190+q*150,118 if q<3 else 140,(hx("f0634a") if q==3 else hx("8ab0e8") if q%2 else (1,1,1)),k=1+.5*math.exp(-(t-z)*14))
        hx2=(-250+500*((t*1.5)%1),-190+min(3,sum(t>z for z in tp))*150+30);crta(c,[(hx2[0],hx2[1]),(hx2[0]+80,hx2[1]-130)],26,hx("2a2430"));crta(c,[(hx2[0]+4,hx2[1]-6),(hx2[0]+78,hx2[1]-126)],15,hx("c8a04a"));c.restore();return foc(540,860,560,(.66,.66,.84),(.44,.38,.24),.38)
    if i==10:
        ptw(c,HI);ck=EV["clink"];cq=sk(t,ck,.14,.2,.25)
        def casa(c,x,y,a,b):
            c.save();c.translate(x+4,y-14);crta(c,[(0,-22),(0,22)],9,hx("5a6a80"));sl=5*sin(t*11);obj(c,lambda:(path(c,[(-30,-92),(-36,-20,36,-20,30,-92)]),c.close_path()),hx("eaf2f8"),hx("4a5a70"),mx.LW,lambda:(c.new_path(),path(c,[(-44,-66+sl),(44,-66-sl),(44,-10),(-44,-10)]),c.close_path(),c.set_source_rgb(*hx("a8283e")),c.fill(),soft(c,-14,-70,8,24,(1,1,1),.9)));c.restore()
        for j,x in enumerate((205,540,875)):
            fl=-1 if j==2 else 1;hp=60*abs(sin(t*6.5+j*.9));person(c,lambda t,x=x,j=j:(x+(1-j)*18*cq,1448-60*abs(sin(t*6.5+j*.9))),.76,SCOT[j],t,ex("laugh" if (int(t*3)+j)%2 else "grin",look=(.5,-.3)),fl=fl,ra=ap((184,96),(168,20),cq),held=casa,la=(-172,90+34*sin(t*8+j)),lh="mah",seed=j+2,shad=1452,air=hp/70)
        krug(c,540,770,(t-ck)/.3,(1,1,.9),12,40,150);Lb("IN SCOTLAND?!",540,330,126,t,SH[10]+.05,OR);return DY(540,900,760)
    if i==11:
        ptw(c,OG);k=EV["stamp"];q=dr(t,k-.14,.14)**2
        def pp(c,x,y,a,b):c.save();c.translate(x+56,y-60);c.rotate(.05*sin(t*4));paperp(c,0,0,210,270,.04,4,"SECRET");txt(c,"TRUE",22,98,66,GR) if t>k else 0;c.restore()
        person(c,(480,1500),1.08,GERM,t,mixx(ex("calm",look=(.9,.4)),ex("grin",look=(.8,.3)),dr(t,k,.2)),ra=(190,290),held=pp,la=(-84,330) if t<k else (-196,120),lh="drz" if t<k else "mah",seed=5,head=.09*sin(t*8)*dr(t,k,.2));Lb("THEY BELIEVED IT",540,320,124,t,k+.05,GR);return DY(620,820)
    if i==12:
        ptw(c,LI);a,b=EV["a1"],EV["a2"];g1,g2=sk(t,a,.28,0,.22),sk(t,b,.28,0,.22);pt_=max(math.exp(-abs(t-a-.05)*4),math.exp(-abs(t-b-.05)*4));person(c,(265,1452),.86,JUAN,t,mixx(ex("smug",look=(.8,-.4)),ex("grin",look=(.9,-.1)),dr(t,a,.2)),ra=ap((150,430),(236,170),cl(pt_*1.5)),rh="mah",seed=2,lean=.05*pt_)
        if t>a:puff(c,620,1300,t-a,190,10,(.92,.92,1),2,.5);ghost(c,620,1444,1.20*g1,t,1,1)
        if t>b:puff(c,890,1300,t-b,190,10,(.92,.92,1),5,.5);ghost(c,890,1444,1.20*g2,t,1,2)
        Lb("AGENT 1",560,300,180,t,a,YL,b);Lb("AGENT 2",560,300,180,t,b,YL);return DY(700,960,640)
    if i==13:
        ptw(c,NI);c0,c1=EV["cnt"];x_=EV["none"];m=27 if t>c1 else 2+int(cl((t-c0)/(c1-c0))**.8*25)
        for j in range(m):
            tj=c0+(c1-c0)*max(0,((j-2)/25))**1.25;x=112+(j%6)*171 if j<24 else 370+(j-24)*171;y=690+(j//6)*184;ghost(c,x,y,.275*sk(t,tj,.16,0,.3) if j>1 else .275,t,1-.80*sm((t-x_+.06-j*.010)/.22),j%3)
            h=t-x_-j*.010
            if 0<h<.4:puff(c,x,y-60,h,60,6,(.85,.86,1),j,.4)
        if t<x_-.2:Lb(str(m),540,310,250*(1+.10*math.exp(-((t-c0)*20%2))),t,-1,YL)
        Lb("NONE EXIST",540,310,168,t,x_,RED);return foc(540,960,700,(.74,.74,.92),(.30,.27,.18),.32)
    if i==14:
        ptw(c,OG);th=sin(t*9);person(c,(245,1452),.90,GERM,t,ex("smile" if th<0 else "grin",look=(.9,.1)),ra=(196+26*th,250-60*th),rh="mah",seed=5,lean=.04*th)
        for j,(x,y) in enumerate(((620,1120),(800,1100),(970,1120),(690,1440),(900,1440))):ghost(c,x,y-14*abs(sin(t*7+j)),.60,t,1,j%3)
        for j in range(14):a=(t*1.15+j/14)%1;coin(c,430+a*(230+70*(j%4)),980-400*sin(pi*a)+a*(60+70*(j%3)),1.15,t,j)
        Lb("PAID FOR ALL 27",540,330,132,t,SH[14]+.05,YL);return DY(640,960,680)
    if i==15:
        ptw(c,SE);[ship(c,x+70*u-40,1000+6*sin(t*2+j),s) for j,(x,s) in enumerate(((170,.72),(530,.95),(890,.76)))];k=EV["miss"];[soft(c,x+70*u-40+26*sin(t+m),800-m*46-(t*40)%46,40+m*12,34+m*8,hx("8a90a4"),.5) for x in(170,530,890) for m in range(3)];ghost(c,540,1460,.95,t,1,1);sl=sk(t,k,.2,0,.2)
        [Lb("z",660+m*40+10*sin(t*2+m),1010-m*56-(t*40)%36,50+m*16,t,k,CR) for m in range(3)];Lb("BIG NEWS!",540,340,170,t,SH[15]+.05,YL,k);Lb("MISSED IT",540,340,170,t,k,RED);a=sm(dr(t,k,.3));return DY(540,900+320*a,600)
    if i==16:
        ptw(c,OB);wd=hx("9a6238");ln=hx("3c2016");soft(c,540,1440,520,50,(.12,.07,.16),.5);obj(c,lambda:(path(c,[(130,1100),(130,720),(260,640,820,640,950,720),(950,1100)]),c.close_path()),wd,ln,5,lambda:soft(c,200,1000,200,300,hx("5f3a22"),.7));pl=hx("fbf2de");obj(c,lambda:smooth(c,[(300,870),(540,840),(780,870),(800,960),(780,1050),(540,1070),(300,1050),(280,960)]),pl,hx("6a564c"),4,lambda:soft(c,360,1020,200,60,hx("c8b4a4"),.8))
        k=EV["sick"];co=max(0,sin((t-k)*9))*(t>k)*math.exp(-max(0,t-k-.7)*3);c.save();c.rectangle(-90,-90,1300,1180);c.clip();ghost(c,540+8*sin(t*40)*co,1430-24*co,1.12,t,1,1);c.restore();bc=hx("4f6e98");br_=8*sin(t*3)
        obj(c,lambda:(path(c,[(120,1410),(120,1090),(300,1050-br_,440,1040-br_,540,1040-br_),(640,1040-br_,780,1050-br_,960,1090),(960,1410)]),c.close_path()),bc,hx("1e2c44"),5,lambda:(soft(c,160,1300,260,260,shc(bc,.6),.8),[tap(c,[(200+q*110,1070),(190+q*114,1240),(180+q*118,1410)],13,lic(bc,.4),.5,1,1) for q in range(7)],[tap(c,[(120,q),(540,q-30),(960,q)],13,lic(bc,.4),.5,1,1) for q in(1190,1300)]));obj(c,lambda:(path(c,[(110,1070),(300,1020-br_,440,1010-br_,540,1010-br_),(640,1010-br_,780,1020-br_,970,1070),(970,1130),(780,1080-br_,640,1070-br_,540,1070-br_),(440,1070-br_,300,1080-br_,110,1130)]),c.close_path()),pl,hx("6a564c"),4);[obj(c,lambda:c.rectangle(x-26,900,52,550),wd,ln,5,lambda:soft(c,x+20,1200,24,340,hx("5f3a22"),.8)) for x in(120,960)]
        c.save();c.translate(0,-24*co);tap(c,[(566,966),(640,920),(700,886)],22,hx("4a5a70"),1,1,1);tap(c,[(566,966),(640,920),(698,888)],13,(1,1,1),1,1,1);fr=dr(t,k-.2,.5);tap(c,[(566,966),(566+100*fr*.6+20,966-60*fr*.6-12),(566+118*fr+14,966-70*fr-8)],7,RED,1,1,1);obj(c,lambda:E(c,566,966,12,12),RED,hx("5a1418"),3);c.restore();Lb("HE GOT SICK",540,330,150,t,k,GR);return DY(560,960,540)
    if i==17:
        ptw(c,YA);k=EV["died"];q=dr(t,k-.18,.18)**2;st=hx("a8acb8");ln=hx("2c3040");c.save();c.translate(0,-900*(1-q)-14*sin(pi*cl((t-k)/.2)));soft(c,680,1330,250,40,(0,0,.05),.6);obj(c,lambda:(path(c,[(520,1330),(520,940),(520,800,840,800,840,940),(840,1330)]),c.close_path()),st,ln,6,lambda:(soft(c,550,1200,130,300,hx("5e6478"),.85),soft(c,740,900,90,70,(1,1,1),.6),[tap(c,Q,5,hx("6a7084"),.8) for Q in([(560,980),(580,1040),(566,1090)],[(800,1180),(780,1240),(796,1290)])]));txt(c,"AGENT ?",680,980,62,(1,1,1));txt(c,"R.I.P.",680,1090,96,(1,1,1));c.restore();puff(c,680,1330,t-k,230,10,hx("8a9a88"),3,.6)
        for m in range(6):z=k+.25+.06*m;(obj(c,lambda:E(c,560+m*46,1322-(m%2)*12,22*sk(t,z,.15,0,.2)+.1,18*sk(t,z,.15,0,.2)+.1),[hx("e8a0b0"),hx("f4e0a0"),hx("c0a8e0")][m%3],hx("4a3a4a"),4) if t>z else 0)
        pk=t>k+.55;hat_=dict(JUAN,hat="short") if t>k+.02 else JUAN;person(c,(260,1452),.86,hat_,t,ex("sad",look=(.9,.5),lid=.35) if not pk else ex("smug",look=(-.2,.1)),ra=(60,340),rh="mir",la=(-20,350),lh="mir",seed=2,head=.09 if not pk else .02,lean=.03,blink=not pk)
        if t>k+.02:c.save();c.translate(296,1452-.86*800+300);c.rotate(.1);c.scale(.62,.62);LWs(.62);hat(c,dict(JUAN,noneck=1),0,0,1);mx.LW=3.4;c.restore()
        Lb("...AND DIED",540,340,160,t,k,CR);return LT((.62,.66,.92),[(860,420,700,(.22,.20,.10),0),(600,1050,520,(.24,.22,.20),0)],.38)
    if i in(18,19):
        ptw(c,OG);g0=EV["gone"];a=1 if i==18 else 1-.90*sm((t-g0)/.35);k=EV["widow"];sg=sk(t,EV["sackt"],.26,.14,.14);person(c,(250,1452),.90,GERM,t,ex("sad",look=(.9,.2)) if t<g0 else ex("worry",look=(.95,0)),ra=ap((140,450),(212,340+8*sin(t*4)),sg),rh="mah",la=(-20,330) if t<g0 else (-170,250),lh="mir" if t<g0 else "mah",seed=5,head=.05,lean=.04*sg);sackm(c,505,1120-700*(1-min(1,sg))+8*sin(t*4),1.0)
        if t>k:ghost(c,830+(26*sin(t*5) if i==18 else 0),1452,1.22*sk(t,k,.26,0,.2),t,a,0,1)
        h=t-g0
        if 0<h<.5:puff(c,830,1100,h,220,12,(.88,.88,1),4,.5)
        Lb("A PENSION",540,330,170,t,EV["sackt"],YL,k);Lb("FOR HIS WIDOW",540,330,122,t,k,YL,g0);Lb("ALSO FAKE!",540,330,170,t,g0+.02,RED);return DY(420+400*sm(dr(t,k,.3)),1000,600)
    if i==20:
        ptw(c,OB);k=EV["hired"];g_=sk(t,k-.35,.24,.14,.12);s=20*sin((t-k)*16)*(t>k)*math.exp(-max(0,t-k-.5)*2);person(c,lambda t:(kf(t,[(SH[20],900),(k-.3,775,"out")]),1452),.94,BRIT,t,mixx(ex("calm",look=(.9,.2)),ex("grin",look=(.9,.2)),dr(t,k-.2,.2)),fl=-1,ra=ap((140,450),(248,330+s),g_),rh="mah" if t<k-.02 else "drz",walk=1-dr(t,k-.42,.1),seed=3);person(c,(300,1452-26*abs(sin(max(0,t-k)*8))*(t>k)),.88,JUAN,t,ex("wow",look=(.9,-.2)) if t<k-.1 else ex("laugh" if int(t*3)%2 else "grin",look=(.9,-.2)),ra=ap((140,450),(262,292+s),g_),rh="drz" if t>k else "mah",la=(-186,70) if t>k else None,lh="mah",seed=2);krug(c,540,1150,(t-k)/.3,YL,12,60,190);Lb("HIRED!",540,330,210,t,k,GR);return DY(540,900,640)
    if i==21:
        ptw(c,DD);b0=EV["boats"];[ship(c,(x+t*14)%1300-100,y+5*sin(t*2+x),s) for x,y,s in((160,820,.36),(560,810,.34),(940,824,.38))]
        for j in range(7):
            y=900+(j%3)*96+7*sin(t*3+j);s=.55+.25*(j%3);x=60+j*187+(t-SH[21])*(70+50*(j%3))-110;g=hx("8a96a6");ln=hx("2c3444");c.save();c.translate(x,y);c.rotate(.05*sin(t*3+j));[(obj(c,lambda:E(c,q*50*s,-22*s,25*s,20*s),hx("7a8260"),hx("2c3020"),3.4),obj(c,lambda:E(c,q*50*s+4*s,-8*s,14*s,12*s),hx("f0c8a0"),hx("5a3226"),2.6)) for q in(-1,0,1)];obj(c,lambda:(path(c,[(-150*s,0),(150*s,0),(130*s,84*s),(-130*s,84*s)]),c.close_path()),g,ln,4,lambda:soft(c,-90*s,60*s,110*s,50*s,hx("5a6478"),.9));tap(c,[(-160*s,84*s),(0,74*s),(170*s,84*s)],12*s,(1,1,1),.9);c.restore()
        [eksp(c,x,y,t-b0-z,s) for x,y,z,s in((820,1180,.35,.8),(260,1230,.85,1.0),(620,1120,1.15,.6))]
        [(tap(c,[(x-55,1330),(x,1270),(x+55,1210)],24,hx("3a3440"),1,1,1),tap(c,[(x+55,1330),(x,1270),(x-55,1210)],24,hx("3a3440"),1,1,1),tap(c,[(x-50,1326),(x,1270),(x+50,1214)],12,hx("6a6474"),1,1,1),tap(c,[(x+50,1326),(x,1270),(x-50,1214)],12,hx("7a7484"),1,1,1)) for x in(150,470,790,1030)]
        [avion(c,(x+(t-SH[21])*520)%1500-200,y,0,.42) for x,y in((0,640),(220,590),(420,660))];Lb("D-DAY",540,330,230,t,w(10,"d-day")-.15,YL);Lb("NORMANDY, 1944",540,500,92,t,w(10,"d-day")+.1,CR);return DY(540,1040,760)
    if i==22:
        ptw(c,OB);k=EV["radio"];person(c,(330,1625),1.10,JUAN,t,ex("smug",t,1,look=(.8,-.1)) if t>k else ex("smile",look=(.6*sin(t*4),.1)),ra=(142,176),held=lambda c,x,y,a,b:(obj(c,lambda:c.rectangle(x-24,y-104,58,76),hx("4a4652"),hx("16141c"),mx.LW,lambda:([crta(c,[(x-20,y-92+q*15),(x+30,y-92+q*15)],5,hx("8a8696")) for q in range(5)])),obj(c,lambda:c.rectangle(x-4,y-30,20,30),hx("2e2a36"),hx("16141c"),mx.LW)),la=(-70,420),seed=2,shad=0,nolegs=1,lean=.05,head=.04*sin(t*5)*(t>k));desk(c,1210);g=hx("76845e");ln=hx("2c3020");crta(c,[(930,1020),(966,740)],9,hx("3a3c48"))
        obj(c,lambda:c.rectangle(600,1010,390,200),g,ln,5,lambda:(soft(c,960,1180,260,160,shc(g,.6),.8),soft(c,660,1030,120,30,lic(g,.6),.7)));[(obj(c,lambda:E(c,680+q*78,1080,30,30),hx("efe4c0"),ln,4),crta(c,[(680+q*78,1080),(680+q*78+22*sin(t*9+q)*(.4+.6*(t>k)),1062)],4,RED)) for q in range(3)];[obj(c,lambda:c.rectangle(650+q*60,1138,36,36),hx("3e4636"),ln,3.4) for q in range(4)];obj(c,lambda:E(c,930,1148,22,22),(RED if sin(t*22)>0 else hx("7a2420")),ln,4)
        for q in range(4):a=(t*1.8+q/4)%1;c.new_path();c.arc(966,740,30+170*a,-1.3,1.3);c.set_source_rgba(1,.92,.6,1-a);c.set_line_width(11);c.stroke();c.new_path();c.arc(966,740,30+170*a,pi-1.3,pi+1.3);c.stroke()
        q=cl((t-k)/.3) if t>k else 0;z=EV["trick"];bubble(c,520,400,880,250,410,680,["NORMANDY IS"]+(["ONLY A TRICK!"] if t>z else [" "]),92,hx("c0392f"),q);return DY(420 if t>k else 700,860,560)
    if i==23:
        ptw(c,FI);[tank(c,x,y,s,t,j) for j,(x,y,s) in enumerate(((210,1000,.66),(560,980,.66),(900,1005,.66),(330,1200,.95),(800,1215,.95)))];k=EV["wrong"];sh_=sk(t,k,.2,0,.25)
        for j in range(3):x=(150,545,940)[j];aw=j!=1 and t>k+.05*j;person(c,(x,1452-30*sin(pi*cl((t-k-.05*j)/.22))*(t>k)),.56,dict(GERM,hat="helmet",hcol=hx("6a7668"),rem=0),t+j,ex("shock",look=(.6*sin(t*8+j),0)) if aw else [ex("sleep"),ex("flat",look=(.95*sin(t*1.8),0)),ex("sleep",mo=.3)][j] if t<k else ex("wow",look=(.9*sin(t*8),0)),la=(-196,150) if t>k and j!=1 else None,lh="mah",ra=(196,150) if t>k else None,rh="mah",seed=j+3,head=.13*sin(t*1.8+j)*(t<k),lean=.05*sin(t*1.8+j)*(t<k),blink=False);[txt(c,"z",x+60+q*26,1050-q*44-26*((t+j*.4)%1),40+16*q) for q in range(2)] if j!=1 and t<k else 0
        fx_=(t*120)%1300-100;[(crta(c,[(fx_+m*60,1370+20*sin(t*6+m)),(fx_+m*60+14,1364+20*sin(t*6+m))],6,hx("3a2a1a")),soft(c,fx_+m*60+6,1356+20*sin(t*6+m),12,8,(1,1,1),.6)) for m in range(2)]
        Lb("STILL WAITING...",540,340,130,t,SH[23]+.05,CR,k);Lb("WRONG PLACE",540,340,142,t,k,RED);return DY(540,1100,760)
    a,b=EV["g1"],EV["g2"];award(c,t,sk(t,a,.26,0,.18),sk(t,b,.26,0,.18),ex("smug",look=(-.7,-.2)) if t<b else ex("grin",look=(.9*sin(t*3),-.1)),a,b);Lb("FROM GERMANY",540,400,116,t,a,YL,SH[25]);Lb("AND BRITAIN",540,400,130,t,b-.1,OR);pil(c,t,SH[24]+.5);return foc(540,820,640,(.68,.62,.70),(.42,.34,.18),.38)
if __name__=="__main__":
    json.dump(EV,open("ev.json","w"));go(scene,SH,cam)
