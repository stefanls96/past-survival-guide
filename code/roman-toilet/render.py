import sys;sys.path.insert(0,"../lik")
from rprops import *
TXT=["This is a Roman toilet. And that stick? It is for everybody.","One public toilet had 20 seats. No walls. No doors. Just you, and 19 new friends.","And there was no toilet paper. Instead, there was this: a sponge on a stick.","The famous story is that Romans wiped with it, rinsed it, and passed it on.","But here is the twist. No ancient writer clearly says that. Maybe it was only a toilet brush.","So what did they wipe with? Archaeologists found small round pieces of broken pottery. Yes. Pottery.","And do not sit too long. Rats lived in the sewers, and sometimes flames burst out of the seats.","So, what would you choose? The sponge? Or the broken pot?"]
setup(TXT);M2=dict(MAN,clk=440);RO=ROM
BG=bg(paint(lambda c:(wall(c),bench(c)),"rome"),"r",2.2);WALL=bg(paint(wall,"romew"),"w",7);CLAY=bg(paint(paperbg("40283a","8a5c44"),"clay"),"c",0);DIG=bg(paint(dig,"dig"),"d",3)
S_=G.M;SH=[0,w(0,"stick")-.25,S_[1]["s"]-.12,w(1,"just")-.12,S_[2]["s"]-.12,w(2,"instead")-.12,S_[3]["s"]-.12,w(3,"rinsed")-.15,w(3,"passed")-.2,S_[4]["s"]-.12,w(4,"maybe")-.12,S_[5]["s"]-.12,w(5,"archaeologists")-.12,w(5,"yes")-.12,S_[6]["s"]-.12,w(6,"rats")-.15,w(6,"sometimes")-.2,S_[7]["s"]-.12]
wn,dn=w(1,"walls"),w(1,"doors")
EV=dict(stick=w(0,"stick")+.02,all=w(0,"everybody")-.1,wup=wn-.42,wfall=wn+.12,dup=dn-.36,dfall=dn+.12,near=w(1,"19")-.2,nop=w(2,"no")+.02,hero=w(2,"there",1)-.12,wipe=[w(3,"wiped")-.05+.22*k for k in range(4)],dip=[w(3,"rinsed")-.02+.27*k for k in range(3)],toss=[w(3,"passed")-.02,w(3,"on")-.12],twist=w(4,"twist")-.1,proof=w(4,"no")-.1,scrub=[w(4,"maybe")+.0+.24*k for k in range(8)],dig=[27.85,28.2],finds=[w(5,"small")-.1+.12*k for k in range(5)],yes=w(5,"yes")-.04,pot2=w(5,"pottery",1)-.05,rat=w(6,"rats")-.04,fire=w(6,"flames")-.06,left=w(7,"sponge")-.1,right=w(7,"or")+.5,steal=41.72)
DAY=lambda x=540,y=820,R=640:foc(x,y,R,(.76,.72,.78),(.32,.27,.15))
def cam(i,t,u,d):
    q=u/d;s=sm(q);j=(0,0)
    if i==0:return 1.02+.12*s,540,900,0,0,0
    if i==1:j=shake(t-EV["stick"],20);return 1.14-.06*s,540,930,0,*j
    if i==2:j=shake(t-EV["wfall"]-.3,12);j2=shake(t-EV["dfall"]-.3,12);return 1.05,540,960,0,j[0]+j2[0],j[1]+j2[1]
    if i==3:return 1.02+.15*sm(dr(t,EV["near"],.7)),540,880,0,0,0
    if i==4:j=shake(t-EV["nop"],20);return 1.04+.05*s,540,920,0,*j
    if i==5:return 1.02+.10*s,540,900,.01*sin(t*2),0,0
    if i==6:return 1.02+.10*s,560,900,0,0,0
    if i==7:j=[shake(t-z-.08,12,.25) for z in EV["dip"]];return 1.06,540,1000,0,sum(a for a,_ in j),sum(b for _,b in j)
    if i==8:return 1.06,430+220*sm(dr(t,EV["toss"][0],1.0)),900,0,0,0
    if i==9:j=shake(t-EV["proof"],14);return 1.02+.12*s,540,900,0,*j
    if i==10:return 1.05,540+14*sin(t*13),960,0,0,0
    if i==11:return 1.18-.10*s,540,860,0,0,0
    if i==12:return 1.02+.12*s,560,1050,0,0,0
    if i==13:j=shake(t-EV["yes"],22);return 1.02+.10*s,540,900,0,*j
    if i==14:return 1.16-.02*s,540,900,0,0,0
    if i==15:j=shake(t-EV["rat"],20);return 1.12,540,940,0,*j
    if i==16:f=dr(t,EV["fire"],.2);j=(7*sin(t*61)*f,6*sin(t*53)*f);return 1.12-.10*sm(f),540,920,0,*j
    j=shake(t-EV["steal"],12);return 1.02+.05*s,540,960,0,*j
WHIP.update({4,9,12})
def kap(c,x,y,t,s=1,p=1.6):
    q=(t%p)/p
    if q<.6:v=q/.6;blob(c,x,y+260*v*v,9*s)
    elif q<.8:[blob(c,x+d*40*(q-.6)*5,y+260-60*sin(pi*(q-.6)*5),5*s,.7) for d in(-1,1)]
def seat(c,x,s,P,t,F,**k):hole(c,x,s/.8);h=k.pop("hop",0);person(c,(x,SY+300*s-h),s,P,t,F,sit=1,shad=0,**k)
def daska(c,x,y,w_,h,a=0):
    c.save();c.translate(x,y);c.rotate(a);wd=hx("a87448");obj(c,lambda:c.rectangle(-w_/2,-h,w_,h),wd,hx("3c2016"),4,lambda:([crta(c,[(-w_/2+w_*q/4,-h),(-w_/2+w_*q/4,0)],3,shc(wd,.6),.7) for q in(1,2,3)],soft(c,-w_/2,-h/2,w_*.3,h*.5,shc(wd,.5),.6)));[tap(c,[(-w_/2,-h*z),(0,-h*z+2),(w_/2,-h*z)],9,shc(wd,.45),1,1,1) for z in(.2,.8)];c.restore()
def scene(c,i,t):
    u=t-SH[i];x3=(175,540,905)
    if i in(0,1):
        ptw(c,BG);water(c,t);k=EV["stick"];g_=dr(t,k-.02,.10);lk=(.9*sin(t*2.4),0)
        for j,(x,P,f_) in enumerate(((x3[0],RO[0],1),(x3[2],RO[1],-1))):seat(c,x,.80,P,t,mixx(ex("smile" if j==0 else "flat",look=(.8,-.1+.3*sin(t*1.7+j))),ex("grin",look=(.9,.5)),dr(t,k+.25+.1*j,.2)),fl=f_,seed=3+j,lean=.05*sk(t,k+.25+.1*j,.3),head=.03*sin(t*1.9+j))
        J=sk(t,k,.18,.0,.28);seat(c,540,.80,M2,t,mixx(ex("worry",look=lk,mo=0),ex("shock",look=(0,.8)),g_),la=ap((-120,430),(-196,210),cl(J)) if J>.02 else None,lh="mah",ra=ap((120,430),(196,210),cl(J)) if J>.02 else None,rh="mah",seed=1,head=.05*sin(t*2.4)*(1-g_),hop=34*sin(pi*cl((t-k)/.24)),lean=-.02)
        if i==1:
            q=cl((t-k+.24)/.24)**2;b_=-26*abs(sin(max(0,t-k)*15))*math.exp(-max(0,t-k)*5);bucket(c,540,1180,.95,0);sponge(c,540,1040-900*(1-q)+b_,.62,.16*sin((t-k)*13)*math.exp(-max(0,t-k)*3)+.04*sin(t*3));bucket(c,540,1180,.95);krug(c,540,1000,(t-k)/.3,(1,1,.85),12,90,220)
            if 0<t-k<.6:[blob(c,540+(m-4)*46*(.6+(t-k)*2),1130-520*(t-k)+1500*(t-k)**2-20*(m%3),8+m%3*4) for m in range(9)]
            Lb("FOR EVERYBODY",540,390,130,t,EV["all"]-.05,OR)
        else:Lb("ROMAN TOILET",540,390,136,t,-1,YL)
        kap(c,980,300,t);return DAY(540,820 if i==0 else 960)
    if i==2:
        ptw(c,BG,0);water(c,t);off=min(u*110,330);c.save();c.translate(-off,0)
        a,b,a2,b2=EV["wup"],EV["wfall"],EV["dup"],EV["dfall"]
        for j in range(9):
            x=84+j*184;hole(c,x,.62);person(c,(x,SY+300*.52),.52,RO[j%5],t,ex("grin" if t>b2+.25 and j%2 else ("flat","smile","calm")[j%3],t,j%3==2,look=(.9*sin(t*1.6+j*2),0)),fl=1 if (j//2)%2 else -1,sit=1,shad=0,seed=j+1,ra=(196,150+16*sin(t*10+j)) if t>b2+.35+.05*j and j%2==0 else None,rh="mah",head=.03*sin(t*2+j))
        for j in range(8):
            x=176+j*184;q=sk(t,a+.02*j,.18,0,.15)
            if t>a and t<b+.7:f_=max(0,t-b-.03*j);daska(c,x,1330+1500*f_*f_,26,560*cl(q),1.2*f_)
        for j in range(9):
            x=84+j*184;q=sk(t,a2+.02*j,.18,0,.15)
            if t>a2 and t<b2+.7:f_=max(0,t-b2-.03*j);daska(c,x,1330+1700*f_*f_,150,430*cl(q),(.9 if j%2 else -.9)*f_)
        c.restore();Lb("20 SEATS",540,320,190,t,w(1,"20")-.15,YL,a-.02);Lb("NO WALLS",540,290,130,t,a,OR);Lb("NO DOORS",540,430,130,t,a2,OR);return DAY(540,880,760)
    if i==3:
        ptw(c,BG);water(c,t);k=EV["near"];a=dr(t,k,.2);q=sk(t,k,.40,.12,.10)
        for j,(x,P,f_) in enumerate(((x3[0],RO[2],1),(x3[2],RO[3],-1))):seat(c,x+f_*62*q,.80,P,t,mixx(ex("calm"),ex("grin",look=(1,-.1)),a),fl=f_,ra=(200+10*sin(t*11+j),120+24*sin(t*11+j)) if a>.4 else None,rh="mah",seed=2+3*j,lean=.10*q)
        seat(c,540,.80*(1-.04*cl(q)),M2,t,mixx(ex("flat",look=(.2,.1)),ex("worry",look=(.95*sin(t*4.4),0),mo=0),a),seed=1,head=.04*sin(t*4.4)*a);Lb("19 NEW FRIENDS",540,390,124,t,k,YL);return DAY(540,820,560)
    if i==4:
        ptw(c,WALL);k=EV["nop"];fl_=max(0,t-w(2,"paper")-.35);soft(c,540,1300,300,40,(.12,.07,.16),.5*(1-cl(fl_*3)));c.save();c.translate(540+900*fl_**2,860-60*sin(t*4)*.3-300*fl_+1400*fl_**2);c.rotate(.05*sin(t*3)+5*fl_);ln=hx("6a6274");L2=240+160*dr(t,SH[4],.8)+20*sin(t*5);obj(c,lambda:(path(c,[(30,40),(200,40),(206,150),(198,L2),(150,L2-10,90,L2+8,36,L2-2),(28,220)]),c.close_path()),hx("fbf8f4"),ln,5,lambda:(soft(c,60,120,60,240,hx("c4bccc"),.8),[crta(c,[(34,y),(116,y+3),(200,y)],4,hx("b4acbe"),.9) for y in(150,280)]))
        obj(c,lambda:(path(c,[(-190,-70),(170,-70),(220,-60,220,240,170,252),(-190,252)]),c.close_path()),hx("fffdf8"),ln,5,lambda:(soft(c,20,260,260,80,hx("c4bccc"),.9)));obj(c,lambda:E(c,-190,91,62,161),hx("f2eef0"),ln,5,lambda:soft(c,-170,160,50,100,hx("c4bccc"),.7));obj(c,lambda:E(c,-190,91,24,60),hx("b08a62"),hx("5a4028"),5);c.restore();Lb("NO TOILET PAPER",540,380,116,t,k,RED)
        if t>k:g=bk((t-k)/.22)*2;TX.append((lambda c,tt:(c.translate(540,960),c.scale(g,g),[(tap(c,[(-130,-130),(0,0),(130,130)],wd,cc,1,1,1),tap(c,[(130,-130),(0,0),(-130,130)],wd,cc,1,1,1)) for wd,cc in((56,hx("211a29")),(36,RED))]),0,0,0,t,0,0,0)) if fl_<=0 else None
        return DAY(540,900,560)
    if i==5:
        rays(c,t=t);k=EV["hero"];q=sk(t,k,.42,.16,.14);sponge(c,540,940+900*(1-q),1.35,.10*sin(t*2.4)+.5*(1-cl(q)));[kap(c,540+x,900,t+x*.01,1.3,1.2) for x in(-70,60)] if t>k+.4 else 0
        for j in range(6):
            z=(t*.8+j/6)%1;x,y=540+300*cos(j*1.05+t*.3),860+330*sin(j*1.05+t*.3);r_=22*sin(pi*z)*(t>k);fillp(c,[(x,y-r_),(x+r_*.2,y-r_*.2),(x+r_,y),(x+r_*.2,y+r_*.2),(x,y+r_),(x-r_*.2,y+r_*.2),(x-r_,y),(x-r_*.2,y-r_*.2)],(1,.97,.8)) if r_>1 else 0
        Lb("A SPONGE",540,340,150,t,w(2,"sponge")-.15,YL);Lb("ON A STICK",540,490,130,t,w(2,"stick")-.2,OR);return foc(540,860,560,(.66,.60,.70),(.46,.38,.22),.4)
    if i==6:
        ptw(c,BG);water(c,t);s=1.0;hole(c,540,1.25);k=EV["wipe"][0];a=dr(t,k,.12);m_=sin((t-k)*2*pi/.44)*a;person(c,(540,SY+300*s-10*abs(m_)),s,M2,t,mixx(ex("worry",look=(1,-.2),mo=0),ex("yuck",look=(.6,.3)),a),sit=1,shad=0,ra=(238+10*m_,300+46*m_),held=lambda c,x,y,p,q:sponge(c,x,y-150,.74,.16+.14*m_),lean=-.05-.03*m_,seed=1,head=-.06*a)
        Lb("THE FAMOUS STORY",540,320,108,t,SH[6]+.05,CR,k-.05);Lb("1. WIPE",540,320,180,t,k-.05,YL);return DAY(640,760,560)
    if i==7:
        ptw(c,WALL);pl=max(sin(pi*cl((t-z+.10)/.24)) for z in EV["dip"]);soft(c,540,1400,300,40,(.12,.07,.16),.5);bucket(c,540,1050,1.7,0);c.save();c.rectangle(-60,-60,1200,1182);c.clip();sponge(c,540,790+190*pl,1.15,.06*sin(t*5)+pi);c.restore();c.new_path();E(c,540,1064,140,34);c.set_source_rgba(*hx("6fb0d0"),.55);c.fill();bucket(c,540,1050,1.7)
        for z in EV["dip"]:
            h=t-z
            if 0<h<.6:[blob(c,540+(m-6)*(40+420*h)*.55,1030-(700+90*(m%4))*h+1900*h*h,8+(m*7%5)*4,cl(1.4-2.2*h)) for m in range(13)]
        Lb("2. RINSE",540,320,180,t,SH[7]+.05,hx("a8e0f6"));return DAY(540,960,520)
    if i==8:
        ptw(c,BG);water(c,t);a,b=EV["toss"];d=.34;H=[(290,790),(640,800),(800,820)]
        def ps(t):
            if t<a:return H[0]
            if t<a+d:q=(t-a)/d;return H[0][0]+(H[1][0]-H[0][0])*q,H[0][1]-240*sin(pi*q)
            if t<b:return H[1]
            q=cl((t-b)/d);return H[1][0]+(H[2][0]-H[1][0])*q,H[1][1]+20*q-200*sin(pi*q)
        x,y=ps(t);g1=sk(t,a,.16,.12,.2);g2=sk(t,a+d,.16,.1,.2);g3=sk(t,b,.16,.12,.2);g4=dr(t,b+d*.5,.12);seat(c,x3[0],.80,RO[0],t,ex("grin",look=(.9,-.3)),ra=(170,250-60*g1),rh="mah",lean=.06*g1,seed=3);seat(c,x3[2],.80,M2,t,mixx(ex("worry",look=(.9,-.3),mo=0),ex("shock",look=(.9,-.1)),g4),fl=-1,la=(-200,200) if g4>.3 else None,lh="mah",ra=(180,230) if g4>.3 else None,rh="mah",seed=1,lean=-.10*g4);seat(c,540,.80,RO[1],t,ex("grin",look=(.9,-.3)) if t>a+d*.6 else ex("smile",look=(-.8,-.3)),ra=(140,260-60*g3),rh="mah",lean=.06*g3,seed=4)
        sponge(c,x,y,.66,.2+8*pi*0+(t-a)*7*(a<t<a+d)+(t-b)*7*(b<t<b+d));Lb("3. PASS IT ON",540,320,142,t,SH[8]+.05,OR);return DAY(x,860,520)
    if i==9:
        ptw(c,CLAY);k=EV["proof"];r1=ez(dr(t,SH[9]+.05,.55));soft(c,540,900+360*r1,480,50,(.08,.03,.10),.6);pc=hx("f6e6c0");ln=hx("5a3c22");c.save();c.translate(540,560);c.scale(1,max(.02,r1));c.translate(-540,-560);obj(c,lambda:(path(c,[(196,560),(420,572,700,552,884,562),(878,800,892,1000,884,1216),(700,1204,400,1226,198,1214),(206,1000,190,800,196,560)]),c.close_path()),pc,ln,5,lambda:(soft(c,220,1100,200,260,hx("c89e62"),.6),soft(c,860,640,140,180,hx("c89e62"),.5)))
        r_=random.Random(6);[[crta(c,[(262+g*66,650+q*58),(278+g*66,640+q*58),(296+g*66,652+q*58),(312+g*66,644+q*58)],6,hx("7a5838"),.9) for g in range(r_.randint(6,8))] for q in range(9)];c.restore()
        for y_ in(544,544+682*r1):obj(c,lambda:(path(c,[(140,y_-36),(940,y_-36),(970,y_-20,970,y_+20,940,y_+36),(140,y_+36),(110,y_+20,110,y_-20,140,y_-36)]),c.close_path()),hx("e8cc92"),ln,5,lambda:soft(c,540,y_+30,460,26,hx("a87c46"),.8));[obj(c,lambda:E(c,x,y_,20,30),hx("8a5a34"),hx("3a2210"),5) for x in(108,972)]
        lx,ly=540,880
        if t>k-.3:
            en=sk(t,k-.2,.35,.0,.1);lx=540+250*sin((t-k)*2.4)+900*(1-en);ly=880+150*sin((t-k)*3.3);tap(c,[(lx+84,ly+84),(lx+150,ly+150),(lx+214,ly+214)],54,hx("3a2210"),1,1,1);tap(c,[(lx+88,ly+88),(lx+150,ly+150),(lx+208,ly+208)],38,hx("9a6238"),1,1,1)
            c.save();c.new_path();E(c,lx,ly,122,122);c.clip();c.set_source_rgb(*hx("fdf3d8"));c.paint();c.translate(lx,ly);c.scale(1.9,1.9);[[crta(c,[(-90+g*40-(lx%40)/2,-66+q*34),(-80+g*40-(lx%40)/2,-74+q*34),(-66+g*40-(lx%40)/2,-64+q*34)],5,hx("7a5838"),.9) for g in range(6)] for q in range(5)];c.restore();c.new_path();E(c,lx,ly,122,122);c.set_source_rgba(.80,.94,1,.28);c.fill();soft(c,lx-40,ly-50,50,34,(1,1,1),.8)
            for wd,cc in((38,hx("4a3010")),(24,hx("e2b04a"))):c.new_path();c.arc(lx,ly,122,0,2*pi);c.set_source_rgb(*cc);c.set_line_width(wd);c.stroke()
        Lb("THE TWIST",540,340,190,t,EV["twist"]-.1,YL,k);Lb("NO CLEAR PROOF",540,340,122,t,k,RED);lz=sm(dr(t,k-.05,.40));return foc(540+(lx-540)*lz,880+(ly-880)*lz,460+60*sin(pi*lz),(.72,.66,.74),(.40,.33,.20),.38)
    if i==10:
        ptw(c,WALL);z=EV["scrub"];ph=(t-z[0])*pi/.24;q=sin(ph)*95;c.rectangle(-90,1080,1260,260);c.set_source_rgb(*hx("e6dac4"));c.fill();soft(c,540,1330,700,90,hx("b0a088"),.7);obj(c,lambda:c.rectangle(-90,1020,1260,72),MB,hx("7a6a56"),5);obj(c,lambda:E(c,540,1052,250,30),hx("33262a"),hx("5a4a3c"),6);sponge(c,540+q,880+16*abs(cos(ph)),1.2,pi+.25-.16*cos(ph))
        for j in range(11):a=(t*1.4+j/11)%1;x,y,k=540+(j-5)*84*(.6+.5*a),1020-260*a,14+24*a;blob(c,x,y,k,1-a)
        for j in range(5):h=((t+j*.21)*1.5)%1;r_=30*sin(pi*h);x,y=(230,840,300,800,540)[j],(1000,980,860,850,1040)[j];fillp(c,[(x,y-r_),(x+r_*.2,y-r_*.2),(x+r_,y),(x+r_*.2,y+r_*.2),(x,y+r_),(x-r_*.2,y+r_*.2),(x-r_,y),(x-r_*.2,y-r_*.2)],(1,1,.94)) if r_>1 else 0
        Lb("TOILET BRUSH?",540,320,140,t,w(4,"brush")-.4,GR);return DAY(540,980,520)
    if i==11:
        ptw(c,BG);water(c,t);s=1.0;hole(c,540,1.25);k=w(5,"what")-.1;q=sk(t,k,.26,.14,.16);person(c,(540,SY+300*s-14*q),s,M2,t,ex("wow",look=(.8*sin(t*3),-.4),smile=-.4),sit=1,shad=0,ra=ap((120,430),(236,250),cl(q)) if q>.02 else None,rh="mah",la=ap((-120,430),(-236,250),cl(q)) if q>.02 else None,lh="mah",seed=1,head=.07*sin(t*3));Lb("SO... WITH WHAT?",540,320,122,t,SH[11]+.05,YL);return DAY(540,780,540)
    if i==12:
        ptw(c,DIG);fd=EV["finds"];dg=EV["dig"];b=max(sin(pi*cl((t-z+.10)/.28)) for z in dg+[z+.02 for z in fd[::2]]);f_=dr(t,fd[0],.2)
        person(c,(240,1225),.76,DIGGER,t,mixx(ex("smile",look=(.8,.7)),ex("grin",look=(.8,.6)),f_),ra=(210,380+60*b),held=lambda c,x,y,p,q:(tap(c,[(x-10,y-40),(x+40,y+50),(x+80,y+110)],22,hx("4a2c18"),1,1,1),tap(c,[(x-10,y-40),(x+40,y+50),(x+78,y+106)],13,hx("b98550"),1,1,1),obj(c,lambda:(path(c,[(x+56,y+104),(x+110,y+84),(x+128,y+168),(x+84,y+158)]),c.close_path()),hx("b4bcc8"),hx("3a3c48"),mx.LW)),la=ap((-130,470),(-190,120),f_) if f_>.1 else None,lh="mah",lean=.05+.05*b,seed=3)
        for z in dg:puff(c,470,1130,t-z,110,8,hx("c89a66"),2,.5)
        for j,(x,y_,z) in enumerate(((600,1190,1.0),(830,1100,.8),(330,1330,.86),(800,1340,1.05),(560,1400,.7))):
            if t>fd[j]:h=t-fd[j];q=sk(t,fd[j],.26,0,.22);crep(c,x,y_-150*sin(pi*cl(h/.34)),z*q,j+(1-cl(h/.34))*4+.06*sin(t*2+j),j+1);krug(c,x,y_,h/.3,(1,.95,.75),9,50,140)
        Lb("ROUND PIECES",540,275,140,t,w(5,"round")-.2,CR,w(5,"pottery")-.2);Lb("BROKEN POTTERY",540,275,122,t,w(5,"pottery")-.2,OR);a=f_;return foc(360+280*a,900+260*a,620,(.80,.78,.80),(.30,.26,.14))
    if i==13:
        rays(c,"8a4630","3a1a20",860,t);k=EV["yes"];q=sk(t,k,.22,.0,.30);crep(c,540,800,2.7*max(q,.02),.09*sin(t*3)+1.6*(1-cl(q)),3);krug(c,540,880,(t-k)/.3,(1,.94,.7),16,300,470);k2=EV["pot2"]
        if t>k2:person(c,(540,2440-300*sk(t,k2+.02,.24,0,.2)),1.25,M2,t,ex("shock",look=(.2,-1)),seed=1,shad=0,nolegs=1,la=(-206,110+16*sin(t*18)),lh="mah",ra=(206,110-16*sin(t*18)),rh="mah")
        Lb("YES. POTTERY.",540,360,150,t,k+.05,YL);Lb("OUCH.",860,1010,130,t,k2+.05,CR,rot=-.1);return foc(540,880,560,(.68,.60,.66),(.44,.36,.20),.4)
    if i in(14,15,16):
        ptw(c,BG);water(c,t);k=EV["fire"];kr=EV["rat"];fl=i==16 and t>k;h=max(0,t-k);q=cl(h/.12) if fl else 0;hp=(130*sin(min(h*3.2,pi/2))+18*sin(h*9)) if fl else (62*sk(t,kr,.22,.05,.2)+8*sin(t*20) if i>=15 else 0);sc=dr(t,kr,.14)
        for j,(x,P,f_) in enumerate(((x3[0],RO[4],1),(x3[2],RO[1],-1))):s2=dr(t,kr+.06+.05*j,.12);seat(c,x,.80,P,t,mixx(ex("sleep",smile=.5) if j==0 else ex("flat"),ex("shock",look=(.95,.2 if i==15 else -.5)),s2),fl=f_,seed=3+j,la=ap((-120,430),(-196,180),s2) if s2>.05 else None,lh="mah",ra=ap((120,430),(150,170),s2) if s2>.05 else None,rh="mah",lean=-.10*s2,hop=20*sin(pi*cl((t-kr-.06)/.22)))
        hole(c,540,2.1 if i==15 else 1)
        if q>0:[flame(c,540+z,SY+100,(4.4+1.1*sin(t*13+z))*q,t+z) for z in(-100,100,0)]
        if i==14:person(c,(540,SY+240+4*sin(t*1.8)),.80,M2,t,ex("sleep",smile=.8),sit=1,shad=0,seed=1,head=.06*sin(t*1.6),blink=False);[Lb("z",690+m*46+10*sin(t*2+m),700-m*70-(t*40)%40,60+m*18,t,-1,CR) for m in range(3)]
        else:person(c,(540,SY+240-hp),.80,M2,t,ex("shock",look=(0,.8) if i==15 else (.4*sin(t*20),0)),sit=0 if fl else 1,shad=0,la=(-220,110+34*sin(t*15)),lh="mah",ra=(220,110+34*cos(t*15)),rh="mah",seed=1,air=(.8+.2*sin(t*22)) if fl else 0,blink=False,kasni=20*sin(t*12) if fl else 0)
        if i==15 or(i==16 and not fl):z=sk(t,kr,.22,.0,.22);c.save();c.rectangle(-90,-90,1300,SY+330);c.clip();rat(c,530+16*sin(t*3),SY+176+190*(1-z)-10*abs(sin(t*8)),1.4,t);c.restore()
        if fl:[flame(c,540+z,SY+76,(2.2+.5*sin(t*15+z))*q,t+z) for z in(-66,66)];[(c.new_path(),E(c,540+(rnd(m)-.5)*520+30*sin(t*5+m),1050-((t*(500+300*rnd(m,2))+m*90)%820),5+5*rnd(m,4),5+5*rnd(m,4)),c.set_source_rgba(1,.78,.3,.9),c.fill()) for m in range(16)]
        if i==14:Lb("DON'T STAY LONG",540,340,112,t,SH[14]+.05,YL)
        elif i==15:Lb("RATS!",540,300,220,t,kr,RED)
        elif fl:Lb("FIRE!",540,270,240,t,k,OR)
        return LT((.50,.42,.54),[(540,980,820,(.86,.50,.12),1.0*q)],.38) if fl else DAY(540,900 if i==14 else 1060,520)
    ptw(c,WALL);l_,r_,st=EV["left"],EV["right"],EV["steal"];soft(c,540,1450,220,30,(.12,.07,.16),.5);q1,q2=sk(t,l_,.26,.14,.2),sk(t,r_,.26,.14,.2);gone=sk(t,st,.26,.0,.1);wv=22*sin(t*5)*(t>r_+.3 or t<l_)
    F=ex("worry",look=(.85*sin(t*3),.1),mo=0) if t<l_ else ex("yuck",look=(-.9,-.1)) if t<r_ else ex("shock",look=(.9,-.1)) if t<st else ex("wow",look=(-.95,.3))
    def sp_(c,x,y,a,b):
        if t<st+.05:sponge(c,x-6,y-120,.60,-.12+.05*sin(t*4))
    person(c,(540,1455),1.02,M2,t,F,la=ap((-196,330),(-214,236),q1) if q1<.02 or 1 else None,heldl=sp_ if t<st+.05 else None,lh="mah",ra=ap((196,330),(216,236),q2),held=lambda c,x,y,a,b:crep(c,x+16,y-62,.72,.1*sin(t*3),3),seed=1,head=.06*sin(t*3)*(t<l_)-.05*(l_<t<r_)+.05*(r_<t<st),lean=-.03*(l_<t<r_)+.03*(t>r_))
    if t>st-.15:                                              # the rat takes the sponge
        z=t-st;x=-60+260*sk(t,st-.12,.16,0,.1)-900*max(0,z-.35)**1.4;rat(c,x+20,1420-26*abs(sin(t*18))*(z>.35),1.0,t,1 if z<.35 else -1)
        if z>.05:sponge(c,x+90*(1 if z<.35 else -1)+(230-x-90)*(1-dr(t,st+.05,.2)),1330-300*(1-dr(t,st+.05,.2)),.5,1.2 if z<.35 else -1.2)
    Lb("SPONGE?",280,365,112,t,l_-.05,YL,st);Lb("OR POT?",810,365,112,t,r_-.1,OR,st);Lb("HEY!",540,362,120,t,st+.08,RED);pil(c,t,w(7,"what")-.1);x_=540-190*sm(dr(t,l_-.1,.3))+380*sm(dr(t,r_-.1,.3))-330*sm(dr(t,st-.05,.2));return DAY(x_,860+180*sm(dr(t,st,.2)),560)
if __name__=="__main__":
    json.dump(EV,open("ev.json","w"));go(scene,SH,cam)
