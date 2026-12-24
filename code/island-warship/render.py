import sys;sys.path.insert(0,"..")
import eng
from eng import *
f=eng.f;eng.END=END=1721/30;eng.N=1721
TXT=["This island is a warship. And its captain hopes that nobody will notice.","March, 1942. The Japanese navy is everywhere. Four Dutch ships must escape to Australia.","The first one never leaves. Its own crew sinks it.","On the fourth one, Captain Van Miert tells his men: \"If you want to go, go.\"","Then, he gives the others the craziest order of their lives. \"Cut down trees!\"","They cover the whole ship in branches. They paint the hull to look like rocks. And the ship becomes an island.","There is just one problem. Islands do not move.","So by day, they stay near the shore, and freeze. And at night, the island runs away.","The other two ships go without branches. The Japanese sink one. The other is sunk by its own crew.","Only the island is left.","Day after day, planes search the sea for ships. They see water. They see a beach. They see an island.","Eight days later, the island arrives in Australia.","Four ships. Only one made it. Because nobody noticed, that"]
setup(TXT)
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    for m_ in M[1:]:
        if CH[q][0]<m_["s"]-.05<CH[q][1]:CH[q][1]=m_["s"]-.05
CH[-1][1]=END+.3
WHT=hx("f2efe6");BLD=hx("d9a850");GRY=hx("8a98a8");GRY2=hx("6f7d8e");RK=hx("8b8478");LEAF=("3f8a4c","56a558","2f7048","74b85a")
def sky(kind):
    s,c=surf();r=random.Random(3)
    if kind=="day":grad(c,[(0,hx("58b9de")),(1,hx("d9f0e4"))],0,0,0,960);[(ell(c,x,y,80*k,26*k,(1,1,1),0,.75),ell(c,x+44*k,y-18*k,46*k,30*k,(1,1,1),0,.75)) for x,y,k in((190,560,1),(850,480,1.2),(560,640,.7))];S="2f9fb8","15607f"
    elif kind=="night":
        grad(c,[(0,hx("0f1638")),(1,hx("35467e"))],0,0,0,960)
        for _ in range(130):c.set_source_rgba(1,1,.9,r.uniform(.3,.9));c.arc(r.random()*W,r.random()*900,r.uniform(1.5,3.6),0,7);c.fill()
        moon(c,850,560,62);S="24477a","0f2346"
    elif kind=="war":grad(c,[(0,hx("6a4a5e")),(1,hx("f0a868"))],0,0,0,960);ell(c,800,800,90,90,hx("ffe0a0"),0,.7);S="3f6a88","1c3550"
    c.set_source_rgb(*hx(S[0]));c.rectangle(0,950,W,1000);c.fill();line(c,[(-9,950),(W+9,950)],7);s.flush();return s,S
SK_={k:sky(k) for k in("day","night","war")}
def sea(c,t,k,y=1180,off=0):
    a,b=(hx(q) for q in SK_[k][1])
    for j in range(3):
        yy=y+j*130;c.new_path();c.move_to(-80,2000);x=-80
        while x<1180:c.line_to(x,yy+12*sin(x/62+t*(1.6+j*.3)+j*2+off));x+=14
        c.line_to(1180,2000);c.close_path();v=j/2.4;fs(c,tuple(p*(1-v)+q*v for p,q in zip(a,b)),8)
def back(c,t,k):
    pt(c,SK_[k][0]);[line(c,[((q*190+t*20)%1300-100,985+(q%3)*44),((q*190+t*20)%1300-20,985+(q%3)*44)],5,(1,1,1) if k!="night" else hx("6f86b8")) for q in range(8)]
def palm(c,x,y,s,t,j=0):
    c.save();c.translate(x,y);c.scale(s,s);w_=10*sin(t*1.7+j);c.new_path();c.move_to(-12,0);c.curve_to(-6,-60,-2+w_*.3,-120,18+w_,-190);c.line_to(36+w_,-186);c.curve_to(18+w_*.3,-110,16,-60,14,0);c.close_path();fs(c,hx("9a6f45"),7)
    for a,l in((-2.9,110),(-2.3,120),(-1.5,96),(-.75,118),(-.15,112)):
        ex,ey=27+w_+l*math.cos(a),-190+l*sin(a)*.62+34;mx,my=27+w_+l*.55*math.cos(a),-190+l*.62*sin(a)-26;c.new_path();c.move_to(27+w_,-190);c.curve_to(mx,my-14,mx,my-14,ex,ey);c.curve_to(mx,my+34,mx,my+34,27+w_,-190);c.close_path();fs(c,hx(LEAF[int(l)%4]),7)
    for q in(-1,1):ell(c,27+w_+q*13,-180,12,12,hx("7a5230"),5)
    c.restore()
def bush(c,x,y,s,j,t):
    w_=4*sin(t*2+j)
    for a,b,r in((-46,-14,38),(46,-14,38),(0,-40,48)):ell(c,x+(a+w_)*s,y+b*s,r*s,r*s*.92,hx(LEAF[(j+int(r))%4]),7)
    for a,b,r in((-46,-14,32),(46,-14,32),(0,-40,42)):ell(c,x+(a+w_)*s,y+b*s,r*s,r*s*.92,hx(LEAF[j%4]),0)
    [line(c,[(x+(a+w_)*s,y+(b-10)*s),(x+(a+16+w_)*s,y+(b+4)*s)],4*s,hx("245a3a")) for a,b in((-50,-10),(-6,-46),(36,-14))]
GREEN=[(-330,-50,.9),(330,-46,.85),(-230,-54,1.1),(-120,-60,1.0),(230,-56,1.1),(120,-60,1.05),(0,-64,1.1),(-60,-160,.95),(60,-165,1.0),(-10,-240,.95),(-270,-60,.8),(180,-150,.7),(-150,-130,.75),(285,-60,.75)]
PALM=[(-190,-70,1.0),(205,-70,.92),(-40,-210,.9),(110,-150,.8)]
def ship(c,x,y,s,t,cover=0,paint=0,rot=0,flag=1,crack=0,seed=0,num=None):
    c.save();c.translate(x,y);c.rotate(rot+.012*sin(t*1.4+seed));c.scale(s,s)
    if cover<1:
        line(c,[(60,-250),(60,-430)],14);line(c,[(60,-250),(60,-430)],6,GRY);line(c,[(10,-370),(110,-370)],8)
        rr(c,-150,-140,290,110,6,GRY,9);rr(c,-60,-240,170,104,6,hx("a3afbc"),9);[rr(c,-44+q*50,-218,34,34,4,hx("bfe3f0"),6) for q in range(3)];[ell(c,-115+q*56,-82,15,15,hx("bfe3f0"),6) for q in range(4)]
        rr(c,-140,-240,64,104,6,GRY2,9);rr(c,-144,-246,72,24,3,hx("e07a3a"),7)
        rr(c,-300,-96,84,60,12,GRY2,9);line(c,[(-290,-74),(-400,-104)],26);line(c,[(-290,-74),(-400,-104)],13,GRY2)
        if flag:line(c,[(330,-50),(330,-190)],9);[(rr(c,334,-190+q*22,84,23,1,cc,0)) for q,cc in enumerate((hx("c8313a"),(1,1,1),hx("2f4f9a")))];rr(c,334,-190,84,67,1,(0,0,0),0) if 0 else None;line(c,[(334,-190),(418,-190),(418,-124),(334,-124)],5)
    HULL=[(-420,-62),(-330,-46),(400,-46),(372,70),(-340,70)]
    poly(c,HULL,GRY,10)
    if num and paint<.5:txt(c,num,-255,8,64,(1,1,1))
    if paint>0:
        c.save();c.new_path();[c.line_to(*p) for p in HULL];c.close_path();c.clip();c.rectangle(-430,-80,860*paint,170);c.clip();c.set_source_rgb(*RK);c.rectangle(-430,-80,860,170);c.fill();r=random.Random(2)
        for q in range(15):
            a,b=-410+q*58,-20+r.randint(-26,46);poly(c,[(a-44,b+34),(a-30,b-26),(a+14,b-36),(a+46,b-4),(a+38,b+36)],hx(("a39b8c","7a7468","948c7e","6a655c")[q%4]),6)
        c.restore();c.new_path();[c.line_to(*p) for p in HULL];c.close_path();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    n=len(PALM)+len(GREEN)
    for j,(a,b,k) in enumerate(PALM):
        q=bk(cl(cover*n*1.15-(j*4+1.5)));palm(c,a,b,k*q,t,j) if q>.05 else 0
    for j,(a,b,k) in enumerate(GREEN):
        q=bk(cl(cover*n*1.15-j));bush(c,a,b,k*q,j,t) if q>.05 else 0
    if crack:[flame(c,-60+z,-120,3.2+.5*sin(t*13+z),t+z) for z in(-120,30,150)];[ell(c,-40+60*sin(t+z),-300-z*70-((t*60)%70),70+z*18,60+z*14,hx("4a4048"),0,.8-.16*z) for z in range(4)]
    c.restore()
def capt(c,x,y,s,t,look=0,mouth="flat",brow=0,arm=None,bust=0,eye=1):
    if not bust:shadow(c,x,y+222*s,150*s,24*s,.35)
    body(c,x,y,s,t,WHT,0,arm,seed=3,hood=BLD,cap=True,beard=BLD,look=look,mouth=mouth,brow=brow,eye=eye);c.save();c.translate(x,y);c.scale(s,s)
    [ell(c,0,-4+q*30,6,6,hx("e2c04a"),4) for q in range(3)];[rr(c,q*52-22,-36,44,16,4,hx("2a3358"),5) for q in(-1,1)];c.restore();cap(c,x,y-88*s,s)
def cap(c,x,y,s,white=1):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-76,-56);c.curve_to(-116,-106,-60,-132,0,-132);c.curve_to(60,-132,116,-106,76,-56);c.close_path();fs(c,WHT,8);poly(c,[(-76,-72),(76,-72),(74,-44),(-74,-44)],hx("222a4a"),6);c.new_path();c.move_to(-74,-44);c.curve_to(-40,-20,40,-20,74,-44);c.close_path();fs(c,hx("1a1a26"),6);ell(c,0,-86,14,14,hx("e2c04a"),5);c.restore()
def sailor(c,x,y,s,t,j,look=0,mouth="flat",brow=0,arm=None,walk=0,eye=1):
    H_=("6a4a2f","a8562a","2a2024","c99a4a")[j%4];shadow(c,x,y+222*s,140*s,24*s,.35);body(c,x,y,s,t,hx(("4a78a8","5a88b0","3f6a98")[j%3]),walk,arm,seed=j*2,hood=hx(H_),cap=True,look=look,mouth=mouth,brow=brow,eye=eye)
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-46,-28),(46,-28),(0,44)],(1,1,1),6);c.translate(0,-88);rr(c,-74,-74,148,30,8,hx("222a4a"),7);c.new_path();c.move_to(-70,-72);c.curve_to(-92,-116,92,-116,70,-72);c.close_path();fs(c,(1,1,1),7);c.restore()
def eyes(c,x,y,s,t,look):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,96,58,hx("173a28"),8)
    c.save();c.rectangle(-90,-80,180,170);c.clip();head(c,0,20,.62,t,hood=BLD,cap=True,beard=BLD,look=look,mouth="flat",brow=1.2,seed=3);cap(c,0,20,.62);c.restore();[bush(c,a,b,.58,j,t) for j,(a,b) in enumerate(((-78,84),(0,100),(78,84)))];c.restore()
def plane(c,x,y,s,t,fl=1,rot=0):
    c.save();c.translate(x,y+8*sin(t*3));c.rotate(rot);c.scale(s*fl,s);G=hx("5f7a5a");poly(c,[(-170,-14),(-216,-84),(-172,-84),(-120,-22)],G,8);c.new_path();c.move_to(150,0);c.curve_to(120,-50,-60,-44,-190,-10);c.curve_to(-60,44,120,44,150,0);c.close_path();fs(c,G,9);c.new_path();c.move_to(60,-32);c.curve_to(40,-76,-30,-76,-46,-34);c.close_path();fs(c,hx("bfe3f0"),7);ell(c,-94,-2,24,24,RED,6);poly(c,[(40,6),(-46,6),(-86,64),(-26,64)],hx("4f684c"),8);ell(c,158,0,18,26,hx("c9b98a"),6);q=abs(sin(t*40));line(c,[(166,-74*q-6),(166,74*q+6)],7,hx("e6e2d6"));c.restore()
def jship(c,x,y,s,t):
    c.save();c.translate(x,y+4*sin(t*1.6+x));c.scale(s,s);K=hx("5a5a6e");rr(c,-60,-170,120,110,4,K,9);rr(c,-24,-250,60,86,4,hx("48485c"),8);[line(c,[(q*110,-70),(q*200,-96)],16) for q in(-1,1)];poly(c,[(-260,-62),(260,-62),(210,40),(-220,40)],K,9);line(c,[(70,-170),(70,-300)],8);rr(c,74,-300,86,58,2,(1,1,1),6);ell(c,117,-271,19,19,RED,0);c.restore()
def isle(c,t,k,x=540,y=1130,s=1.05,**o):ship(c,x,y,s,t,1,1,**o)
def roo(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);K=hx("b9794a");c.new_path();c.move_to(-60,150);c.curve_to(-170,170,-200,120,-250,170);c.curve_to(-200,210,-110,220,-30,190);c.close_path();fs(c,K,9);c.new_path();c.move_to(-40,-90);c.curve_to(-130,-10,-130,150,-20,190);c.curve_to(90,200,90,60,40,-90);c.close_path();fs(c,K,9);ell(c,14,90,44,70,hx("e8c49a"),6);limb(c,[(-40,150),(-20,216),(60,216)],30,K);[line(c,[(30+q*8,-10+q*14),(94+q*4,24+q*10)],22) for q in(0,1)];[line(c,[(30+q*8,-10+q*14),(94+q*4,24+q*10)],11,K) for q in(0,1)]
    for a in(-26,26):ell(c,10+a,-236,17,54,K,8);ell(c,10+a,-232,8,34,hx("e8c49a"),0)
    ell(c,14,-150,56,56,K,8);ell(c,52,-128,42,30,hx("e8c49a"),7);ell(c,84,-140,12,9,INK,0);o=(t*.8)%2.7>.14
    for a in(-6,34):ell(c,a,-168,12,16 if o else 3,(1,1,1),5);ell(c,a+3,-166,5,7 if o else 0.1,INK,0)
    c.restore()
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"and"),M[1]["s"]-.1,g(1,"four"),g(1,"must"),M[2]["s"]-.1,M[3]["s"]-.1,g(3,"if"),M[4]["s"]-.1,g(4,"cut"),M[5]["s"]-.1,g(5,"they",1),g(5,"and"),M[6]["s"]-.1,g(6,"islands"),M[7]["s"]-.1,g(7,"and",1),M[8]["s"]-.1,g(8,"the",1),g(8,"the",3) if 0 else 0,M[9]["s"]-.1,M[10]["s"]-.1,g(10,"they"),g(10,"they",1),g(10,"they",2),M[11]["s"]-.1,M[12]["s"]-.1,g(12,"because")]
th=[a[1] for a in M[8]["w"] if a[0]=="the"];SH[18]=th[1]-.12;SH[19]=th[2]-.12
day=[(540,820,1500,.75)],.62;nt=[(700,760,1300,.6)],.5
def intro(c,t):
    back(c,t,"day");isle(c,t,"day");sea(c,t,"day");TX.append(("JUST AN ISLAND?",540,330,116,t,-1,YL,0));return day
def splash(c,x,y,u,s=1):
    for j in range(14):a=-pi*(.12+.76*j/13);d=u*520*s;ell(c,x+d*math.cos(a)*.8,y+d*sin(a)*1.2+900*u*u*s,22*s,28*s,hx("cdeef6"),6) if u<.9 else None
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:
        k=w(0,"warship")-.28;q=sm((t-k)/.28)*(1-sm((t-SH[1]+.18)/.18)) if t>k else 0
        back(c,t,"day");isle(c,t,"day") if q<.5 else ship(c,540,1130,1.05,t,.0,1);
        if .03<q<.97:[bush(c,150+z*130,1040-(z%2)*110,1.7*sin(pi*q),z,t) for z in range(7)]
        sea(c,t,"day");L("JUST AN ISLAND?",540,330,116,t,-.01,YL,k) if t>.0 and 0 else (TX.append(("JUST AN ISLAND?",540,330,116,t,-1,YL,0)) if t<k else 0);L("A WARSHIP!",540,330,160,t,k,RED);return day
    if i==27:
        z=1.01+.05*u/d+.07*(1-ez(u/.22));k=(1.01+.05*(1-u/d))/z;c.translate(540,900);c.scale(k,k);c.translate(-540,-900);return intro(c,t-END)
    if i==1:back(c,t,"day");ship(c,540,1330,2.2,t,1,1);eyes(c,540,930,2.0,t,sin(t*3.4));sea(c,t,"day",1420);L("DON'T LOOK HERE",540,330,118,t,SH[1]+.1,CR);return day
    if i==2:back(c,t,"war");[jship(c,x+10*u,y,s,t) for x,y,s in((200,990,.55),(560,970,.45),(900,1000,.6),(380,1120,.95),(850,1160,1.05))];sea(c,t,"war",1200);[plane(c,x+u*70,y,.42,t+z,1) for z,(x,y) in enumerate(((180,560),(480,640),(760,540)))];L("MARCH, 1942",540,330,150,t,SH[2]+.05,YL,g(1,"navy"));L("ENEMY EVERYWHERE",540,330,108,t,g(1,"navy"),RED);return day
    if i in(3,4):
        back(c,t,"day")
        for j,(x,y,s) in enumerate(((300,1010,.52),(780,1010,.52),(300,1230,.62),(780,1230,.62))):
            if i==4:x+=30*u
            ship(c,x,y,s,t,0,0,seed=j,num=str(j+1)) if j<2 else None
        c.save();sea(c,t,"day",1050);[ship(c,x+(30*u if i==4 else 0),y,s,t,0,0,seed=j+2,num=str(j+3)) for j,(x,y,s) in enumerate(((300,1230,.62),(780,1230,.62)))];sea(c,t,"day",1265);c.restore()
        L("4 SHIPS",540,330,200,t,SH[3]+.05,YL) if i==3 else L("RUN TO AUSTRALIA",540,330,112,t,SH[4]+.05,OR);return day
    if i==5:
        back(c,t,"war");k=w(2,"its")-.1;q=sm((t-k)/1.5) if t>k else 0;ship(c,540,1130+250*q,1.05,t,0,0,rot=.34*q,num="1");sea(c,t,"war");[ell(c,300+z*70,1190-((t*150+z*60)%200)*.4,14+z%3*6,14+z%3*6,hx("cdeef6"),5,.9) for z in range(8)] if q>.3 else 0;L("SHIP 1",540,330,190,t,SH[5]+.05,YL,k);L("SUNK. BY ITS CREW.",540,330,104,t,k,RED);return day
    if i in(6,7,8,9):
        if i<9:
            back(c,t,"war");rr(c,-60,980,1200,34,6,GRY,8);[rr(c,q*150+20,1000,20,160,3,GRY,7) for q in range(8)];grad(c,[(0,hx("a98a62")),(1,hx("5a4433"))],0,1130,0,H,(-60,1130,1200,900));line(c,[(-60,1130),(1140,1130)],9);[line(c,[(-60,1200+q*90),(1140,1200+q*90)],4,hx("7a6248")) for q in range(8)]
            rr(c,-40,420,150,700,8,GRY2,10)
        if i in(6,7):
            go=u if i==7 else 0;capt(c,300,900,1.3,t,look=.7,mouth="talk" if i==7 else "flat",brow=.8,arm=(120,-20) if i==7 else None)
            for j,x in enumerate((640,790,940)):lv=j>0 and i==7;sailor(c,x+(max(0,go-.5)*330 if lv else 0),970+(j%2)*30,.92,t,j,look=-.8 if not lv or go<.5 else .8,mouth="flat",brow=.6,walk=1 if lv and go>.5 else 0)
            if i==6:L("SHIP 4",540,330,190,t,SH[6]+.05,YL,g(3,"captain"));L("CAPTAIN VAN MIERT",540,330,104,t,g(3,"captain"),CR)
            else:L("\"GO IF YOU WANT\"",540,330,118,t,SH[7]+.05,CR)
            return day
        if i==8:capt(c,540,900,1.6,t,look=.2*sin(t*2),mouth="flat",brow=1.2);sailor(c,150,1010,.95,t,0,look=.8,mouth="o");sailor(c,930,1010,.95,t,3,look=-.8,mouth="o");L("CRAZIEST ORDER EVER",540,330,96,t,g(4,"craziest"),YL);return day
        back(c,t,"day");grad(c,[(0,hx("e8cf8f")),(1,hx("b58a55"))],0,1080,0,H,(-60,1080,1200,900));line(c,[(-60,1080),(1140,1080)],9);h_=abs(sin(t*8));fall=sm((u-.9)/.5)*1.1
        c.save();c.translate(560,1240);c.rotate(fall);palm(c,-20,0,2.6,t,1);c.restore();palm(c,900,1120,1.7,t,3);palm(c,80,1110,1.5,t,2);sailor(c,330,1120,1.05,t,0,look=.8,mouth="yuck",brow=-1,arm=(110,-70+90*h_));ax,ay=330+116,1120-74+94*h_;line(c,[(ax-20,ay+30),(ax+60,ay-50)],16);line(c,[(ax-20,ay+30),(ax+60,ay-50)],8,hx("a87a4a"));poly(c,[(ax+36,ay-66),(ax+92,ay-40),(ax+70,ay+4),(ax+40,ay-26)],hx("b9c2cc"),7);L("\"CUT DOWN TREES!\"",540,330,112,t,SH[9]+.05,GR);return day
    if i in(10,11,12):
        back(c,t,"day");cov=cl(u/(d*.92)) if i==10 else 1;pa=0 if i==10 else sm(u/(d*.85)) if i==11 else 1;ship(c,540,1130,1.05,t,cov,pa,num="4" if i==10 else None)
        if i==11:x=540+1.05*(-430+860*pa);rr(c,min(x,1000)-16,1010+30*sin(t*11),32,70,6,hx("8a5a34"),7);rr(c,min(x,1000)-34,1070+30*sin(t*11),68,44,5,hx("a39b8c"),7)
        sea(c,t,"day");L("1. BRANCHES",540,330,150,t,SH[10]+.05,GR) if i==10 else L("2. FAKE ROCKS",540,330,140,t,SH[11]+.05,CR) if i==11 else L("AN ISLAND!",540,330,170,t,g(5,"becomes"),YL);return day
    if i in(13,14):
        back(c,t,"day");ship(c,540,1330,2.2,t,1,1);eyes(c,540,930,2.0,t,.2);sea(c,t,"day",1420);L("1 PROBLEM",540,330,170,t,SH[13]+.05,RED) if i==13 else L("ISLANDS DON'T MOVE",540,330,100,t,SH[14]+.05,CR);return day
    if i==15:
        back(c,t,"day");c.new_path();c.move_to(600,960);c.curve_to(700,760,900,700,1160,690);c.line_to(1160,1400);c.line_to(600,1400);c.close_path();fs(c,hx("6fa45a"),9);[palm(c,x,y,1.0,t,x) for x,y in((840,800),(980,770),(1060,850))];isle(c,0,"day",420,1130,.85);plane(c,-100+u*420,560,.6,t);sea(c,t,"day");L("DAY: FREEZE!",540,330,144,t,SH[15]+.05,YL);return day
    if i==16:
        x=-40+u*170;back(c,t,"night");[line(c,[(x-520-z*70,1010+z*46),(x-400-z*40,1010+z*46)],9,(1,1,1)) for z in range(4)];isle(c,t*2.4,"night",x+240,1130-18*abs(sin(t*7)),.9,rot=-.05);sea(c,t*2,"night");[ell(c,x+580+z*20,1160-26*abs(sin(t*11+z)),16,18,hx("cdeef6"),6) for z in range(4)];L("NIGHT: RUN!",540,330,160,t,SH[16]+.05,OR);return nt
    if i in(17,18,19):
        back(c,t,"war");a=1-0;q2=sm((t-SH[18]-.35)/1.1) if i>17 else 0;q3=sm((t-SH[19]-.3)/1.2) if i==19 else 0
        ship(c,300,1050+300*q2,.62,t,0,0,rot=-.4*q2,num="2",crack=1 if i==18 and u>.3 else 0);sea(c,t,"war",1075);ship(c,760,1240+260*q3,.72,t,0,0,rot=.35*q3,num="3",seed=2);sea(c,t,"war",1285)
        if i==18:jship(c,880,1020,.6,t);v=cl(u/.3);line(c,[(790-460*v,930+40*v-120*sin(pi*v)),(770-460*v,930+40*v-120*sin(pi*v))],22,OR) if v<1 else 0;splash(c,300,1000,(u-.3)*1.0,.8) if u>.3 else 0
        L("NO BRANCHES",540,330,146,t,SH[17]+.05,CR) if i==17 else L("SHIP 2: GONE",540,330,146,t,SH[18]+.35,RED) if i==18 else L("SHIP 3: GONE",540,330,146,t,SH[19]+.3,RED);return day
    if i==20:back(c,t,"war");isle(c,t,"war");sea(c,t,"war");L("1 LEFT",540,330,220,t,SH[20]+.05,YL);return day
    if i==21:back(c,t,"day");isle(c,0,"day",540,1170,.62);sea(c,t,"day",1200);x=-150+u/d*1100;poly(c,[(x+60,640),(x-120,1240),(x+300,1240)],(1,1,.8),0) if 0 else None;plane(c,x,600,1.15,t);plane(c,x-440,480,.6,t+1);L("STILL SEARCHING...",540,330,112,t,SH[21]+.05,CR);return day
    if i in(22,23,24):
        c.save();c.translate(540,880);c.scale(1.15,1.15);c.translate(-540,-880);back(c,t,"day")
        if i==23:c.new_path();c.move_to(-90,1010);c.curve_to(300,930,800,980,1200,900);c.line_to(1200,2100);c.line_to(-90,2100);c.close_path();fs(c,hx("ecd596"),9);[palm(c,x,y,1.3,t,x) for x,y in((300,1000),(760,980))]
        elif i==24:isle(c,0,"day",540,1040,.86)
        if i!=23:sea(c,t,"day",1080 if i==24 else 1000)
        c.restore();c.save();c.rectangle(-80,-80,1240,2100);dx=14*sin(t*1.9)
        c.new_sub_path();c.arc(330+dx,880,340,0,2*pi);c.new_sub_path();c.arc(750+dx,880,340,0,2*pi);c.set_fill_rule(C.FILL_RULE_WINDING);c.restore()
        c.new_path();c.save();c.push_group();c.set_source_rgb(.05,.05,.08);c.paint();c.set_operator(C.OPERATOR_CLEAR);c.new_path();c.arc(330+dx,880,340,0,2*pi);c.fill();c.arc(750+dx,880,340,0,2*pi);c.fill();c.pop_group_to_source();c.paint();c.restore()
        L(("WATER. OK.","BEACH. OK.","ISLAND. OK.")[i-22],540,330,160,t,SH[i]+.1,GR);return [(540,880,1600,.8)],.7
    if i==25:
        back(c,t,"day");isle(c,t,"day",max(660,1000-u*170),1080,.62);sea(c,t,"day",1110);c.new_path();c.move_to(-90,1130);c.curve_to(250,1110,500,1200,760,1400);c.line_to(900,2000);c.line_to(-90,2000);c.close_path();fs(c,hx("d98a52"),10);roo(c,270,1060,1.15,t);k=g(11,"australia");L("8 DAYS LATER",540,330,146,t,SH[25]+.05,YL,k);L("AUSTRALIA!",540,330,170,t,k,OR);return day
    if i==26:
        grad(c,[(0,hx("27547a")),(1,hx("12253f"))])
        for j,(x,y) in enumerate(((290,700),(790,700),(290,1080),(790,1080))):rr(c,x-225,y-165,450,330,24,hx("3a7aa0"),10);ship(c,x,y+80,.46,t,1 if j==3 else 0,1 if j==3 else 0,num=str(j+1) if j<3 else None,seed=j)
        k=w(12,"only")-.2
        for j,(x,y) in enumerate(((290,700),(790,700),(290,1080))):TX.append(("X",x,y,1.05,t,SH[26]+.15+j*.16,0,0)) if t>SH[26]+.15+j*.16 else 0
        TX.append(("✓",0,0,0,t,k,(790,1080))) if 0 else None;L("ONLY 1 MADE IT",540,370,132,t,k,GR);L("4 SHIPS",540,370,190,t,SH[26]+.05,YL,k);return [(540,900,1400,.8)],.65
if __name__=="__main__":main(scene,SH)
