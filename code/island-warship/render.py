import sys;sys.path.insert(0,"../lik")
from glumci import *
from props import *
from lik3 import person
TXT=["This island is a warship. And its captain hopes that nobody will notice.","March, 1942. The Japanese navy is everywhere. Four Dutch ships must escape to Australia.","The first one never leaves. Its own crew sinks it.","On the fourth one, Captain Van Miert tells his men: \"If you want to go, go.\"","Then, he gives the others the craziest order of their lives. \"Cut down trees!\"","They cover the whole ship in branches. They paint the hull to look like rocks. And the ship becomes an island.","There is just one problem. Islands do not move.","So by day, they stay near the shore, and freeze. And at night, the island runs away.","The other two ships go without branches. The Japanese sink one. The other is sunk by its own crew.","Only the island is left.","Day after day, planes search the sea for ships. They see water. They see a beach. They see an island.","Eight days later, the island arrives in Australia.","Four ships. Only one made it. Because nobody noticed, that"]
setup(TXT);M=G.M;END=1721/30;G.END=END+1e-6;CH=G.CH
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    for m_ in M[1:]:
        if CH[q][0]<m_["s"]-.05<CH[q][1]:CH[q][1]=m_["s"]-.05
CH[-1][1]=END+.3
GRY=hx("98a6b8");GR2=hx("76859a");RK=hx("948a7c");LF=[hx(q) for q in("4a9a54","64b25c","368050","84c464")];SL=hx("2a3444");LL=hx("1c4430")
WV={"day":("48b0cc","1c6c94"),"night":("2c5290","10264c"),"war":("4a7a9c","1e3c5c")}
def skybg(k):
    def fn(c):
        if k=="day":grad(c,[(0,"62b4e4"),(1,"e2f4ec")],(-100,-100,1300,1200));[cloud(c,x,y,s) for x,y,s in((200,520,320),(860,440,340),(560,160,280))]
        elif k=="night":
            grad(c,[(0,"141c48"),(1,"4256a0")],(-100,-100,1300,1200));q=random.Random(3)
            for _ in range(110):c.new_path();c.arc(q.random()*1200-60,q.random()*860,q.uniform(1.6,3.8),0,2*pi);c.set_source_rgba(1,1,.9,q.uniform(.4,.95));c.fill()
            soft(c,850,560,220,220,(1,.98,.86),.6);c.new_path();E(c,850,560,64,64);c.set_source_rgb(*hx("fffbe2"));c.fill();[cloud(c,x,y,s,hx("5a6cb0"),hx("34447e")) for x,y,s in((230,700,280),(620,330,220))]
        else:grad(c,[(0,"74506e"),(1,"f8b878")],(-100,-100,1300,1200));soft(c,800,800,260,260,(1,.88,.6),.7);c.new_path();E(c,800,800,86,86);c.set_source_rgb(*hx("ffeab8"));c.fill();[cloud(c,x,y,s,hx("d89a8c"),hx("8a5a78")) for x,y,s in((210,480,340),(850,560,320),(520,220,300))]
        a,b=WV[k];grad(c,[(0,lic(hx(a),.2)),(1,b)],(-100,950,1300,1200));tap(c,[(-100,950),(500,950),(1200,950)],8,shc(hx(b),.2),.7,1,1)
    return fn
def beach(c):skybg("day")(c);grad(c,[(0,"f6e2ac"),(1,"c09660")],(-100,1080,1300,1000));tap(c,[(-100,1080),(300,1070),(700,1088),(1200,1076)],18,(1,1,1),.9,1,1);q=random.Random(6);[soft(c,q.random()*1200,1100+q.random()*800,120,26,q.choice([hx("fff2cc"),hx("a88050")]),.5) for _ in range(30)]
def deckb(c):
    skybg("war")(c);[wood(c,x,990,22,170,GRY,1,2) for x in range(-60,1200,130)];wood(c,-100,966,1300,30,GRY,0,3);floor(c,1150,hx("b89468"));c.rectangle(-100,380,220,790);c.set_source_rgb(*GR2);c.fill();soft(c,-60,800,90,400,hx("46526a"),.8);c.rectangle(-100,380,220,790);c.set_source_rgb(*SL);c.set_line_width(6);c.stroke()
    for y in(480,680):c.new_path();E(c,40,y,40,40);c.set_source_rgb(*hx("c8e4f0"));c.fill();c.new_path();E(c,40,y,40,40);c.set_source_rgb(*SL);c.set_line_width(8);c.stroke()
B={k:bg(paint(skybg(k),"sh_"+k),k,2.5) for k in("day","night","war")};B["beach"]=bg(paint(beach,"sh_beach"),"beach",3);B["deck"]=bg(paint(deckb,"sh_deck"),"deck",4)
def back(c,t,k):ptw(c,B[k]);[tap(c,[(x:=(q*190+t*20)%1300-100,985+(q%3)*44),(x+40,980+(q%3)*44),(x+80,985+(q%3)*44)],6,(1,1,1) if k!="night" else hx("90a8dc"),.7) for q in range(8)]
def sea(c,t,k,y=1180,off=0):
    a,b=(hx(q) for q in WV[k])
    for j in range(3):
        yy=y+j*130;v=j/2.4;P=[(x,yy+12*sin(x/62+t*(1.6+j*.3)+j*2+off)) for x in range(-90,1190,16)];g_=C.LinearGradient(0,yy-10,0,yy+300);col=mix(a,b,v);g_.add_color_stop_rgb(0,*lic(col,.12));g_.add_color_stop_rgb(1,*shc(col,.25));c.new_path();[c.line_to(*p) for p in P];c.line_to(1200,2010);c.line_to(-90,2010);c.close_path();c.set_source(g_);c.fill();c.new_path();[c.line_to(*p) for p in P];c.set_source_rgba(*((.93,.98,1) if k!="night" else hx("9ab4e8")),.85);c.set_line_width(7);c.stroke()
        for q in range(6):x=(q*230+j*90+t*(24+8*j))%1340-120;tap(c,[(x,yy+58),(x+44,yy+52),(x+88,yy+58)],6,lic(col,.5),.55)
def palm(c,x,y,s,t,j=0):
    if s<=.05:return
    c.save();c.translate(x,y);c.scale(s,s);m=10*sin(t*1.7+j);tr=hx("b08454");obj(c,lambda:(path(c,[(-13,0),(-8,-60,-4+m*.3,-120,16+m,-192),(38+m,-188),(20+m*.3,-110,16,-60,14,0)]),c.close_path()),tr,hx("4a2e1a"),4,lambda:([tap(c,[(-14+k*3,-24-k*30),(4+k*3,-18-k*30),(26+k*3,-26-k*30)],5,hx("7a5434"),.8,1,1) for k in range(6)],soft(c,-10,-60,14,100,hx("7a5030"),.6)))
    for n,(a,l) in enumerate(((-2.95,112),(-.10,114),(-2.35,122),(-.75,120),(-1.5,98))):
        X,Y=27+m,-190;ex_,ey=X+l*cos(a),Y+l*sin(a)*.62+38;mx_,my=X+l*.55*cos(a),Y+l*.62*sin(a)-26;q=LF[(n+j)%4];obj(c,lambda:(path(c,[(X,Y),(mx_,my-16,mx_,my-16,ex_,ey),(mx_,my+36,mx_,my+36,X,Y)]),c.close_path()),q,LL,4,lambda:soft(c,mx_,my+30,50,18,shc(q,.5),.7));tap(c,[(X,Y),(mx_,my+4),(ex_,ey-4)],3.4,lic(q,.4),.8,1,1)
    for q in(-1,1):obj(c,lambda:E(c,27+m+q*13,-180,12,12),hx("8a5c36"),hx("3a2214"),3.4)
    c.restore()
def bush(c,x,y,s,j,t):
    if s<=.05:return
    m=4*sin(t*2+j);q=LF[j%4];c.save();c.translate(x+m*s,y);c.scale(s,s);P=((-52,-14,36),(52,-14,36),(-24,-46,40),(26,-48,40),(0,-20,46));c.new_path();[E(c,a,b,r+4,r*.94+4) for a,b,r in P];c.set_source_rgb(*LL);c.fill()
    for a,b,r in P:c.new_path();E(c,a,b,r,r*.94);c.set_source_rgb(*q);c.fill()
    soft(c,-30,10,70,34,shc(q,.55),.75);soft(c,24,-62,36,20,lic(q,.55),.8);[tap(c,[(a,b),(a+7,b-9),(a+18,b-10)],4.5,lic(q,.6) if k%2 else shc(q,.6),.85) for k,(a,b) in enumerate(((-60,-14),(-32,-50),(4,-30),(30,-60),(44,-8),(-14,-2)))];c.restore()
GREEN=[(-330,-50,.9),(330,-46,.85),(-230,-54,1.1),(-120,-60,1.0),(230,-56,1.1),(120,-60,1.05),(0,-64,1.1),(-60,-160,.95),(60,-165,1.0),(-10,-240,.95),(-270,-60,.8),(180,-150,.7),(-150,-130,.75),(285,-60,.75)]
PALM=[(-190,-70,1.0),(205,-70,.92),(-40,-210,.9),(110,-150,.8)]
def ship(c,x,y,s,t,cover=0,pa=0,rot=0,flag=1,crack=0,seed=0,num=None):
    c.save();c.translate(x,y);c.rotate(rot+.012*sin(t*1.4+seed));c.scale(s,s);d=hx("56647c");wn=hx("cdeaf4")
    if cover<1:
        tap(c,[(60,-240),(60,-340),(60,-430)],12,SL,1,1,1);tap(c,[(60,-240),(60,-340),(60,-426)],5,GRY,1,1,1);tap(c,[(8,-370),(60,-372),(112,-370)],7,SL,1,1,1);[tap(c,[(60,-420),(a*.55,-250),(a,-60)],2.6,SL,.7,1,1) for a in(-310,330)]
        obj(c,lambda:c.rectangle(-140,-250,64,116),GR2,SL,5,lambda:soft(c,-130,-190,30,90,d,.8));obj(c,lambda:c.rectangle(-144,-256,72,26),hx("ea8a44"),SL,4.4)
        obj(c,lambda:c.rectangle(-60,-240,170,106),lic(GRY,.25),SL,5,lambda:(soft(c,-50,-150,60,60,d,.6),[(c.rectangle(-44+q*50,-218,36,36),c.set_source_rgb(*wn),c.fill(),c.rectangle(-44+q*50,-218,36,36),c.set_source_rgb(*SL),c.set_line_width(4),c.stroke()) for q in range(3)]));obj(c,lambda:c.rectangle(-150,-140,290,110),lic(GRY,.08),SL,5,lambda:(soft(c,-140,-50,120,60,d,.7),[(c.new_path(),E(c,-115+q*56,-84,15,15),c.set_source_rgb(*wn),c.fill_preserve(),c.set_source_rgb(*SL),c.set_line_width(4.4),c.stroke()) for q in range(5)]))
        tap(c,[(-280,-74),(-340,-92),(-404,-106)],24,SL,1,1,1);tap(c,[(-280,-74),(-340,-92),(-400,-105)],15,GR2,1,1,1);obj(c,lambda:(path(c,[(-306,-40),(-300,-84,-286,-104,-256,-104),(-226,-104,-214,-80,-212,-40)]),c.close_path()),GR2,SL,5,lambda:soft(c,-290,-50,40,40,d,.8))
        if flag:
            tap(c,[(330,-50),(330,-120),(330,-196)],8,SL,1,1,1);f1=lambda x:7*sin(t*6+x/30)
            for q,cc in enumerate((hx("d23a42"),(1,1,1),hx("3a5cb0"))):fillp(c,[(334,-192+q*22),(376,-192+q*22+f1(42)),(420,-192+q*22+f1(86)),(420,-169+q*22+f1(86)),(376,-169+q*22+f1(42)),(334,-169+q*22)],cc)
            c.new_path();path(c,[(334,-192),(376,-192+f1(42)),(420,-192+f1(86)),(420,-125+f1(86)),(376,-125+f1(42)),(334,-125)]);c.close_path();c.set_source_rgb(*SL);c.set_line_width(4);c.stroke()
    hp=lambda:(path(c,[(-424,-64),(-330,-46),(400,-46),(392,0,384,40,372,70),(-340,70),(-376,40,-404,0,-424,-64)]),c.close_path())
    obj(c,hp,GRY,SL,6,lambda:(soft(c,0,70,420,44,d,.95),soft(c,150,-36,220,14,lic(GRY,.7),.9)))
    if num and pa<.5:txt(c,num,-265,6,70,(1,1,1))
    if pa>0:
        c.save();c.new_path();hp();c.clip();c.rectangle(-430,-80,860*pa,170);c.clip();c.set_source_rgb(*RK);c.paint();r=random.Random(2)
        for q in range(15):a,b=-410+q*58,-20+r.randint(-26,46);cc=hx(("b0a694","827a6c","a09684","726a60")[q%4]);obj(c,lambda:(path(c,[(a-46,b+36),(a-32,b-26),(a+14,b-38),(a+46,b-4),(a+40,b+38)]),c.close_path()),cc,hx("3e3830"),3.6,lambda:(soft(c,a-20,b+26,40,24,shc(cc,.6),.8),soft(c,a+14,b-24,22,10,lic(cc,.6),.8)))
        c.restore();c.new_path();hp();c.set_source_rgb(*hx("2e2a28"));c.set_line_width(6);c.stroke()
    n=18
    for j,(a,b,k) in enumerate(PALM):palm(c,a,b,k*bk(cl(cover*n*1.15-(j*4+1.5))),t,j)
    for j,(a,b,k) in enumerate(GREEN):bush(c,a,b,k*bk(cl(cover*n*1.15-j)),j,t)
    if crack:
        for z in range(4):y_=-300-z*70-((t*60)%70);soft(c,-40+60*sin(t+z),y_,130+z*20,100+z*14,hx("3a323c"),.85-.16*z)
        [flame(c,z,-110,2.4+.3*sin(t*13+z),t+z) for z in(-150,-20,130)]
    c.restore()
def eyes(c,x,y,s,t,look,F=None,ra=None):
    """captain peeking out of the green"""
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();E(c,0,0,112,84);c.set_source_rgb(*LL);c.fill();c.new_path();E(c,0,0,106,78);c.set_source_rgb(*hx("1e4a34"));c.fill();c.save();c.rectangle(-130,-130,260,206);c.clip();person(c,(-14,26+800*.60),.60,KAPT,t,F or ex("worry",look=(look,-.05),mo=0),seed=3,shad=0,nolegs=1,ra=ra,rh="pok",head=.05*look);c.restore();[bush(c,a,b,.66,j,t) for j,(a,b) in enumerate(((-96,84),(-2,104),(92,84)))];c.restore()
def plane(c,x,y,s,t,rot=0):
    g=hx("74946a");ln=hx("243022");c.save();c.translate(x,y+8*sin(t*3));c.rotate(rot);c.scale(s,s);obj(c,lambda:(path(c,[(-170,-14),(-220,-88),(-174,-88),(-116,-22)]),c.close_path()),g,ln,5,lambda:soft(c,-190,-40,40,40,shc(g,.5),.8))
    obj(c,lambda:(path(c,[(152,0),(120,-52,-60,-46,-192,-10),(-60,46,120,46,152,0)]),c.close_path()),g,ln,5,lambda:(soft(c,0,34,170,20,shc(g,.65),.95),soft(c,30,-34,110,10,lic(g,.6),.9)));obj(c,lambda:(path(c,[(62,-32),(40,-78,-30,-78,-48,-34)]),c.close_path()),hx("cdeaf4"),ln,5,lambda:soft(c,20,-60,24,8,(1,1,1),.9));obj(c,lambda:E(c,-94,-2,23,23),hx("e0453a"),hx("5a1418"),3.4);obj(c,lambda:(path(c,[(44,6),(-46,6),(-90,68),(-28,68)]),c.close_path()),mix(g,shc(g,.5),.4),ln,5);obj(c,lambda:E(c,158,0,17,25),hx("d8c89a"),ln,4.4);q=abs(sin(t*40));c.new_path();E(c,170,0,7,78);c.set_source_rgba(1,1,1,.35);c.fill();tap(c,[(170,-76*q-4),(170,0),(170,76*q+4)],6,hx("4a4a44"),1,1,1);c.restore()
def jship(c,x,y,s,t):
    k=hx("6c6c84");ln=hx("22222e");c.save();c.translate(x,y+4*sin(t*1.6+x));c.scale(s,s);tap(c,[(70,-170),(70,-240),(70,-304)],7,ln,1,1,1);obj(c,lambda:c.rectangle(-26,-256,64,90),hx("585870"),ln,5);obj(c,lambda:c.rectangle(-62,-174,124,116),lic(k,.12),ln,5,lambda:(soft(c,-60,-80,50,60,hx("3a3a50"),.8),[(c.rectangle(-44+q*32,-150,20,18),c.set_source_rgb(*hx("ffe08a")),c.fill()) for q in range(3)]));[(tap(c,[(q*100,-68),(q*150,-84),(q*204,-98)],15,ln,1,1,1),obj(c,lambda:E(c,q*104,-66,34,20),k,ln,5)) for q in(-1,1)]
    obj(c,lambda:(path(c,[(-264,-62),(264,-62),(216,42),(-224,42)]),c.close_path()),k,ln,5,lambda:(soft(c,-60,40,240,40,hx("3a3a50"),.95),soft(c,120,-52,120,10,lic(k,.6),.8)));obj(c,lambda:c.rectangle(74,-304,88,58),(1,1,1),ln,4);c.new_path();E(c,118,-275,18,18);c.set_source_rgb(*hx("e0453a"));c.fill();c.restore()
def roo(c,x,y,s,t):
    k=hx("c88854");ln=hx("4a2814");be=hx("f0d2a4");c.save();c.translate(x,y-20*abs(sin(t*5)));c.scale(s,s);obj(c,lambda:(path(c,[(-60,150),(-170,170,-200,120,-250,170),(-200,212,-110,222,-30,192)]),c.close_path()),k,ln,5,lambda:soft(c,-120,196,100,20,shc(k,.5),.8))
    obj(c,lambda:(path(c,[(-26,-136),(-60,-70,-130,20,-120,110),(-110,180,-60,192,-20,190),(90,200,80,40,44,-130)]),c.close_path()),k,ln,5,lambda:(soft(c,-90,80,50,130,shc(k,.5),.85),soft(c,18,90,46,76,be,1)));obj(c,lambda:(path(c,[(-60,90),(-110,140,-90,200,-40,204),(0,206,20,170,0,130),(-14,96,-40,80,-60,90)]),c.close_path()),k,ln,5);obj(c,lambda:(path(c,[(-60,192),(60,196),(84,206,80,222,60,222),(-50,222)]),c.close_path()),k,ln,5);[limb(c,[(24+q*10,-20+q*16),(64+q*6,0+q*14),(96+q*4,24+q*10-24*abs(sin(t*8))*q)],22,k,ln,shc(k,.4),15) for q in(0,1)]
    for a in(-24,28):obj(c,lambda:(path(c,[(8+a-14,-190),(8+a-26,-250,8+a-8,-290,8+a+2,-294),(8+a+18,-280,8+a+20,-230,8+a+14,-190)]),c.close_path()),k,ln,5,lambda:soft(c,8+a,-236,8,34,hx("f0b8a0"),.95))
    obj(c,lambda:(path(c,[(-44,-150),(-44,-206,10,-216,44,-196),(70,-178,112,-168,112,-140),(110,-108,60,-98,20,-100),(-20,-102,-44,-118,-44,-150)]),c.close_path()),k,ln,5,lambda:(soft(c,-34,-120,40,40,shc(k,.5),.7),soft(c,80,-126,50,26,be,.95)));obj(c,lambda:E(c,106,-156,12,9),hx("33201a"),hx("1a0e0a"),3);o=1 if (t*.8)%2.7>.14 else .12
    for a in(4,46):c.new_path();E(c,a,-166,15,20*o);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ln);c.set_line_width(3.4);c.stroke();c.new_path();E(c,a+4,-164,9,13*o);c.set_source_rgb(*hx("4a2a16"));c.fill();c.new_path();E(c,a+7,-170,3.4,4*o);c.set_source_rgb(1,1,1);c.fill()
    tap(c,[(56,-120),(74,-112),(94,-120)],5,ln,1,1,1);soft(c,30,-134,18,10,hx("f08a70"),.7);c.restore()
def splash(c,x,y,u,s=1):
    if u<.9:
        for j in range(14):a=-pi*(.12+.76*j/13);h_=.45+.75*((j*37%11)/10);d=u*620*s*h_;r_=s*(12+j*29%17);obj(c,lambda:E(c,x+d*cos(a)*.9,y+d*sin(a)*1.3+800*u*u*s,r_,r_*1.25),hx("dcf4fa"),hx("4a90b0"),3)
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"and"),M[1]["s"]-.1,g(1,"four"),g(1,"must"),M[2]["s"]-.1,M[3]["s"]-.1,g(3,"if"),M[4]["s"]-.1,g(4,"cut"),M[5]["s"]-.1,g(5,"they",1),g(5,"and"),M[6]["s"]-.1,g(6,"islands"),M[7]["s"]-.1,g(7,"and",1),M[8]["s"]-.1,0,0,M[9]["s"]-.1,M[10]["s"]-.1,g(10,"they"),g(10,"they",1),g(10,"they",2),M[11]["s"]-.1,M[12]["s"]-.1,g(12,"because")]
th=[a[1] for a in M[8]["w"] if a[0]=="the"];SH[18]=th[1]-.12;SH[19]=th[2]-.12
EV=dict(rev=w(0,"warship")-.16,cov=SH[1]-.22,peek=SH[1]+.10,shh=w(0,"nobody")-.12,planes=g(1,"everywhere"),go=SH[4]+.14,boom=w(2,"sinks")-.10,captain=g(3,"captain"),leave=w(3,"go",1),crazy=g(4,"craziest"),axe=[SH[9]+.16+.30*q for q in range(3)],fall=SH[9]+.80,crash=SH[9]+1.24,bush=[SH[10]+.05+q*.085 for q in range(18)],become=g(5,"becomes"),problem=g(6,"problem"),move=w(6,"move")-.75,freeze=g(7,"freeze"),run=SH[16]+.12,shot=SH[18]+.10,hit=SH[18]+.46,scut=SH[19]+.20,left=g(9,"left"),look=[SH[22]+.06,SH[23]+.06,SH[24]+.06],ok=[w(10,"water")+.14,w(10,"beach")+.14,w(10,"island")+.05],aus=g(11,"australia"),roo=g(11,"arrives"),x=[SH[26]+.18+.20*q for q in range(3)],one=w(12,"only")-.12)

def cam(i,t,u,d):
    q=u/d;s=sm(q)
    if i==0:j=shake(t-EV["rev"]-.10,10,.3);return 1.03+.08*sm(dr(t,EV["rev"]-.1,.4)),540,940,0,*j
    if i==1:return 1.02+.12*s,540,900,0,0,0
    if i==2:return 1.09-.07*s,540,940,0,0,0
    if i in(3,4):return 1.02+.06*s,540,1000,0,0,0
    if i==5:j=shake(t-EV["boom"],20,.35);return 1.03+.07*s,540,1000,.01*sin(t*1.4),*j
    if i==6:return 1.02+.10*sm(dr(t,EV["captain"]-.1,.5)),400,880,.008*sin(t*1.4),0,0
    if i==7:return 1.03,540,900,.008*sin(t*1.4),0,0
    if i==8:return 1.0+.13*sm(dr(t,EV["crazy"]-.1,.5)),540,840,.008*sin(t*1.4),0,0
    if i==9:j=[shake(t-z,10,.2) for z in EV["axe"]];j2=shake(t-EV["crash"],26);return 1.03,540,960,0,sum(a for a,_ in j)+j2[0],sum(b for _,b in j)+j2[1]
    if i==10:return 1.02+.06*s,540,960,0,0,0
    if i==11:return 1.08,540+30*(2*s-1),980,0,0,0
    if i==12:return 1.03+.09*sm(dr(t,EV["become"],.5)),540,960,0,0,0
    if i==13:return 1.0+.12*s,540,880,0,0,0
    if i==14:return 1.04,540,960,0,0,0
    if i==15:return 1.04+.05*s,500,960,0,0,0
    if i==16:return 1.05,540,960,.014*sin(t*7),0,0
    if i in(17,18,19):j=shake(t-EV["shot"],10,.2);j2=shake(t-EV["hit"],24);j3=shake(t-EV["scut"],16,.3);return 1.03+.04*s,540,1000,.008*sin(t*1.4),j[0]+j2[0]+j3[0],j[1]+j2[1]+j3[1]
    if i==20:return 1.0+.10*s,540,1000,0,0,0
    if i==21:return 1.03,540,900,0,0,0
    if i in(22,23,24):return 1.0,540,960,0,0,0
    if i==25:return 1.0+.06*s,520,960,0,0,0
    if i==26:j=[shake(t-z-.05,12,.2) for z in EV["x"]];return 1.02+.03*sm(dr(t,EV["one"],.4)),540,940,0,sum(a for a,_ in j),sum(b for _,b in j)
    return 1.10-.07*sm(q),540,940,0,0,0
WHIP.update({2,9,13,16,17,21,23,24,25})
DA=lambda x=540,y=1060,R=680:foc(x,y,R,(.84,.84,.90),(.26,.21,.12),.28)
WR=lambda x=540,y=1060,R=680:foc(x,y,R,(.78,.70,.82),(.34,.24,.12),.32)
def list_(c,x,y,h,n=16,seed=3,s=1):
    """leaves thrown in the air"""
    if 0<h<1.1:
        r_=random.Random(seed)
        for j in range(n):a=-pi*(.05+.9*r_.random());v=(420+460*r_.random())*s;X=x+v*cos(a)*h+20*sin(h*9+j);Y=y+v*sin(a)*h+560*h*h;c.save();c.translate(X,Y);c.rotate(h*7+j);z=16*s*(1-.5*h);c.new_path();E(c,0,0,z*1.5,z*.65);c.set_source_rgba(*LF[j%4],1-max(0,h-.7)/.4);c.fill();c.restore()
def galeb(c,x,y,s,t,fly=0):
    c.save();c.translate(x,y);c.scale(s,s);wh=(1,1,1);ln=hx("3a4458");k=sin(t*13)*fly
    if fly:[obj(c,lambda:(path(c,[(-6,-26),(q*50,-60-50*k,q*90,-50-60*k,q*124,-20-80*k),(q*80,-20-40*k,q*40,-10,6,-8)]),c.close_path()),hx("d4dce8"),ln,5) for q in(-1,1)]
    else:[crta(c,[(q*8,-4),(q*8,14)],5,hx("e8963a")) for q in(-1,1)]
    obj(c,lambda:(path(c,[(-60,-24),(-20,-56,20,-50,30,-34),(36,-8,0,4,-20,0),(-40,-4,-50,-12,-60,-24)]),c.close_path()),wh,ln,5,lambda:soft(c,-20,-4,50,18,hx("a8b4c8"),.8));obj(c,lambda:E(c,34,-56,22,20),wh,ln,5);obj(c,lambda:(path(c,[(52,-60),(80,-52),(52,-46)]),c.close_path()),hx("f0a03a"),ln,4);c.new_path();E(c,40,-60,4.5,4.5);c.set_source_rgb(*ln);c.fill();c.restore()
def camac(c,x,y,s,t,dir_=-1):
    c.save();c.translate(x,y+5*sin(t*2.6));c.rotate(.03*sin(t*2.6+1));c.scale(s,s);rw=sin(t*5.5)
    for j in range(3):person(c,(-110+j*110,196),.42,MORN[j],t+j,ex("worry",look=(.8,-.2)),fl=-dir_,seed=j+2,shad=0,nolegs=1,lean=.12*rw,ra=(150+30*rw,360),la=(-120,430))
    [crta(c,[(-60+j*120+30*rw,20),(-120+j*120-60*rw,150)],10,hx("8a5c36")) for j in(0,1)];g_=hx("a8744a");obj(c,lambda:(path(c,[(-240,10),(240,10),(220,70,180,96,150,100),(-150,100),(-180,96,-220,70,-240,10)]),c.close_path()),g_,hx("3a2214"),5,lambda:(soft(c,0,90,240,30,shc(g_,.6),.9),tap(c,[(-230,40),(0,46),(230,40)],5,shc(g_,.6),.8)));c.restore()
def dim(c,x,y,t,n=4,s=1,dk=.5):
    for z in range(n):h=(t*.5+z/n)%1;soft(c,x-90*h*s,y-220*h*s,(26+70*h)*s,(22+56*h)*s,hx("5a5a6c"),dk*(1-h))
def ostrvo(c,t,x=540,y=1130,s=1.05,**o):ship(c,x,y,s,t,1,1,**o)
def intro(c,t):
    back(c,t,"day");ostrvo(c,t);sea(c,t,"day");return DA()
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:
        k=EV["rev"];cv=EV["cov"];q=sk(t,k,.20,0,.12);v=1-1.0*q
        if t>cv:v=sm((t-cv)/.2)
        Lb("JUST AN ISLAND?",540,330,116,t,-1,YL,k);Lb("A WARSHIP!",540,330,160,t,k,RED)
        if t<k:return intro(c,t)
        back(c,t,"day");ship(c,540,1130-26*abs(sin((t-k)*9))*math.exp(-(t-k)*5),1.05,t,min(1,max(0,v)),0);[list_(c,x,1000-80*(j==1),t-k,14,j+3) for j,x in enumerate((240,540,840))];sea(c,t,"day");return DA()
    if i==27:pil(c,t,SH[26]+.55,t1=END-.50);Lb("JUST AN ISLAND?",540,330,116,t,END-.42,YL);return intro(c,t-END)
    if i in(1,13):
        back(c,t,"day");ship(c,540,1330,2.2,t,1,1);k=EV["peek"] if i==1 else SH[13]+.04;q=sk(t,k,.26,0,.12);hs=sk(t,EV["shh"],.2,.1,.12) if i==1 else 0;lk=sin((t-k)*3.4) if i==1 else (.3 if t<EV["problem"] else 0);eyes(c,540,930+190*(1-q),2.0*max(.05,min(1.1,q)),t,lk,F=ex("worry",look=(lk,-.05),mo=0) if i==1 else mixx(ex("smug",look=(.5,-.1)),ex("worry",look=(0,.1),mo=.18),dr(t,EV["problem"],.15)),ra=ap((150,300),(58,128),hs) if hs>.05 else None);list_(c,540,820,t-k,12,7,.8);sea(c,t,"day",1420)
        if i==1:Lb("DON'T LOOK HERE",540,330,118,t,SH[1]+.12,CR)
        else:Lb("1 PROBLEM",540,330,170,t,EV["problem"],RED)
        return DA(540,900,560)
    if i==14:
        k=EV["move"];back(c,t,"day");m=60*sin((t-k)*12)*cl((t-k)/.1)*math.exp(-max(0,t-k-.6)*5) if t>k else 0;ostrvo(c,t,540+m,1130,1.05,rot=-.0006*m);galeb(c,560+m,850-(120*sm((t-k)/.5) if t>k else 0),1.0,t,1 if t>k else 0);sea(c,t,"day")
        if t>k:[tap(c,[(540+v*(500+30*z),1120+30*z),(540+v*(530+30*z),1090+30*z),(540+v*(540+30*z),1060+30*z)],9,(1,1,1),.8*abs(sin((t-k)*12)),.3,.3) for v in(-1,1) for z in range(2)]
        Lb("ISLANDS DON'T MOVE",540,330,100,t,SH[14]+.05,CR);return DA()
    if i==2:
        k=EV["planes"];back(c,t,"war");sl=sm((t-SH[2])/1.2);[jship(c,x+10*u+500*(1-sl),y,s,t) for x,y,s in((200,990,.55),(560,970,.45),(900,1000,.6))];[(dim(c,x+10*u+700*(1-sl),y-260*s,t+x,3,s,.45),jship(c,x+10*u+700*(1-sl),y,s,t)) for x,y,s in((320,1150,.95),(810,1190,1.05))];sea(c,t,"war",1225);[plane(c,-160+(t-k+1.0)*620-z*230,(560,650,500)[z],.50,t+z,-.04) for z in range(3)]
        Lb("MARCH, 1942",540,330,150,t,SH[2]+.05,YL,g(1,"navy"));Lb("ENEMY EVERYWHERE",540,330,108,t,g(1,"navy"),RED);return WR(560,1050)
    if i in(3,4):
        k=EV["go"];h=max(0,t-k);m=(-26*sin(pi*cl(h/.25)) if h<.25 else 110*(h-.25)) if i==4 else 0;pp=lambda j:bk(cl((t-SH[3]-.06-j*.09)/.22)) if i==3 else 1;back(c,t,"day")
        for row,(y,s,b) in enumerate(((1030,.54,0),(1270,.60,2))):
            for j,x in enumerate((285,795)):
                if pp(j+b)>.05:
                    if i==4 and h>.2:dim(c,x+m-10,y-150*s-60,t+j,4,.7,.5);[tap(c,[(x+m-250*s/.55-z*36,y+20+z*10),(x+m-215-z*30,y+14+z*10),(x+m-190,y+18+z*10)],7,(1,1,1),.8,1,1) for z in range(3)]
                    ship(c,x+m,y,s*pp(j+b),t,seed=j+b,num=str(j+b+1),rot=-.025*(i==4 and h>.25))
            sea(c,t,"day",1065 if row==0 else 1310)
        Lb("4 SHIPS",540,330,200,t,SH[3]+.05,YL) if i==3 else Lb("RUN TO AUSTRALIA",540,330,112,t,SH[4]+.05,OR);return DA(540,1080,720)
    if i==5:
        k=EV["boom"];back(c,t,"war");h=t-k;q=sm(h/1.0) if h>0 else 0;ship(c,560,1130+260*q,1.05,t,rot=.30*q,num="1");dim(c,520,980+200*q,t,4,1,.6) if h>0 else 0
        if 0<h<.5:soft(c,500,1110,260,200,(1,.8,.4),.9*(1-h/.5));oblik(c,500,1110,150*bk(h/.12)*(1-h/.5),(1,.93,.6))
        sea(c,t,"war");splash(c,500,1190,h,.8) if h>0 else 0
        if q>.2:
            for z in range(9):c.new_path();E(c,330+z*56,1190-((t*150+z*60)%200)*.4,14+z%3*6,14+z%3*6);c.set_source_rgba(.88,.97,1,.75);c.fill_preserve();c.set_source_rgb(*hx("3a6a8a"));c.set_line_width(3);c.stroke()
        a=g(2,"never");camac(c,560-330*sm((t-a)/1.9)-30*u,1330,.95*min(1,max(.02,bk((t-a)/.3))),t) if t>a else 0;Lb("SHIP 1",540,330,190,t,SH[5]+.05,YL,g(2,"its"));Lb("SUNK. BY ITS CREW.",540,330,104,t,g(2,"its"),RED);return WR(500,1120)
    if i in(6,7,8):ptw(c,B["deck"])
    if i in(6,7):
        lv=EV["leave"]-.55 if i==7 else 99;k=EV["captain"];gq=sk(t,g(3,"go"),.26,.12,.12) if i==7 else 0
        for j,x in enumerate((610,790,955)):
            go_=j>0 and t>lv+.12*j;px=(lambda t,x=x,j=j:(x+max(0,t-lv-.12*j)*380,1452-(j%2)*26)) if go_ else (x,1452-(j%2)*26);sal=sk(t,EV["leave"]+.05,.2,.1,.12) if j==0 and i==7 else 0;person(c,px,.76,MORN[j],t,ex("worry",look=(.8,-.1)) if not go_ and sal<.2 else ex("smile",look=(.8,0)),fl=1 if go_ else -1,walk=1 if go_ else 0,ra=(70,28) if sal>.5 else None,rh="mah",seed=j+4,lean=.05*go_)
        person(c,(265,1462-14*sin(pi*cl((t-k)/.25))*(i==6)),.98,KAPT,t,ex("calm",t,i==7,look=(.9,.1)),ra=ap((140,470),(222,200+8*sin(t*5)),gq) if gq>.02 else None,rh="mah",seed=3,lean=.04*gq)
        if i==6:Lb("SHIP 4",540,330,190,t,SH[6]+.05,YL,k);Lb("CAPTAIN VAN MIERT",540,330,104,t,k,CR)
        else:Lb("\"GO IF YOU WANT\"",540,330,118,t,SH[7]+.05,CR)
        return WR(480,900,640)
    if i==8:
        k=EV["crazy"];h=t-k-.08;jp=60*sin(pi*cl(h/.32)) if h>0 else 0;q=sk(t,k,.22,.14,.18);A,B_=(ex("calm",look=(.9,-.2)),ex("shock",look=(.9,-.2)));person(c,(150,1452-jp),.80,MORN[0],t,mixx(A,ex("wow",look=(.9,-.2)),dr(t,k,.12)),la=(-180,120) if h>0 else None,lh="mah",seed=4,air=jp/90,shad=1456);person(c,(935,1452-jp*.8),.80,MORN[3],t,mixx(A,B_,dr(t,k,.12)),fl=-1,la=(-180,100) if h>.05 else None,lh="mah",ra=(180,110) if h>.05 else None,rh="mah",seed=5,air=jp/100,shad=1456)
        person(c,(540,1530),1.18,KAPT,t,mixx(ex("calm",look=(.7*sin(t*2),0)),ex("grin",look=(.5*sin(t*3),-.1),brow=1.1),dr(t,k,.12)),ra=ap((140,470),(196,34),q) if q>.02 else None,rh="pok",seed=3,shad=0,lean=.03*q);krug(c,772,560,(t-k-.1)/.3,YL,12,40,130);Lb("CRAZIEST ORDER EVER",540,330,96,t,k,YL);return WR(540,880,560)
    if i==9:
        ptw(c,B["beach"]);ax=EV["axe"];fl_=EV["fall"];last=max([z for z in ax if z<=t],default=-9);nx=min([z for z in ax if z>t],default=99);up=(sm((nx-t)/.09) if nx-t<.09 else sm(1-(nx-t-.09)/.15) if nx-t<.24 else 0) if nx<99 else 0;im=math.exp(-(t-last)*12) if last>0 else 0;q=cl((t-fl_)/(EV["crash"]-fl_));fall=1.38*q*q*q+(.05*math.exp(-(t-EV["crash"])*8)*cos((t-EV["crash"])*30) if q>=1 else 0)
        palm(c,930,1150,2.0,t,3);palm(c,70,1130,1.6,t,2);soft(c,640,1404,150,22,(.1,.07,.1),.5);c.save();c.translate(640,1400);c.rotate(fall+.05*im*sin(t*60));palm(c,-20,0,3.1,t if q==0 else fl_,1);c.restore()
        sek=lambda c,x,y,a,b:(c.save(),c.translate(x,y),c.rotate(1.55-1.75*up),tap(c,[(0,46),(0,-30),(0,-112)],20,hx("3a2214"),1,1,1),tap(c,[(0,46),(0,-30),(0,-108)],12,hx("c08a54"),1,1,1),obj(c,lambda:(path(c,[(-12,-118),(30,-124,54,-132,70,-142),(82,-112,82,-86,70,-58),(50,-72,30,-78,-12,-80)]),c.close_path()),hx("bcc6d4"),SL,4,lambda:soft(c,10,-82,40,16,hx("6a7688"),.8)),c.restore())
        for z in ax:shard(c,640,1060,t-z,9,hx("d8a868"),hx("4a2e1a"),520,1700,.5,int(z*10)) if 0<t-z<.5 else 0
        dn=t>fl_+.05;person(c,(372-24*sm((t-fl_)/.2)*dn,1455),.92,MORN[0],t,ex("angry",mo=.3,look=(.9,.2)) if not dn else ex("grin",look=(.9,-.2)),ra=(196,306-210*up) if not dn else (150,380),held=sek if not dn else None,la=(-30,340) if not dn else (-186,60),lh="drz" if not dn else "mah",seed=4,lean=.10*im-.10*up);[puff(c,x,1400,t-EV["crash"],120,8,hx("f0dcb0"),j,.5) for j,x in enumerate((820,960))];list_(c,1010,1330,t-EV["crash"],16,5,.9);Lb("\"CUT DOWN TREES!\"",540,330,112,t,SH[9]+.05,GR);return DA(560,1150,640)
    if i in(10,11,12):
        back(c,t,"day");pa=0 if i==10 else sm(u/(d*.88)) if i==11 else 1;cov=cl((t-EV["bush"][0])/(EV["bush"][-1]+.2-EV["bush"][0])) if i==10 else 1;k=EV["become"];bo=-22*abs(sin((t-k)*9))*math.exp(-max(0,t-k)*5)*(i==12 and t>k);ship(c,540,1130+bo,1.05,t,cov,pa,num="4" if i==10 else None)
        if i==10:
            for j,z in enumerate(EV["bush"]):
                if j%3==0:list_(c,540+1.05*(GREEN+PALM)[j%18][0],1130+1.05*(GREEN+PALM)[j%18][1],t-z-.1,5,j,.45)
        if i==11:
            x=min(1000,540+1.05*(-430+860*pa));br_=44*sin(t*11);X=x-20;[crta(c,[(X+q*92,980),(X+q*92,1236)],6,hx("d8c49a")) for q in(-1,1)];person(c,(X-36,1240+92),.44,MORN[2],t,ex("smile",look=(.9,0)),sit=1,shad=0,seed=6,ra=(196,250+br_),held=lambda c,x,y,a,b:(crta(c,[(x-10,y+14),(x+54,y-10)],14,hx("b07c48")),obj(c,lambda:(path(c,[(x+50,y-44),(x+76,y-50),(x+112,y-40),(x+104,y-10),(x+112,y+22),(x+68,y+26)]),c.close_path()),RK,hx("3e3830"),4)),la=(-60,440));wood(c,X-120,1236,240,24,hx("b07c48"),0,3);c.rectangle(X-120,1236,240,24);c.set_source_rgb(*hx("3a2214"));c.set_line_width(4);c.stroke()
        if i==12:gy=sm((t-SH[12]-.05)/.7);galeb(c,1000-440*gy,560+(1130+bo-1.05*270-560)*gy,1.0,t,1 if gy<.97 else 0)
        sea(c,t,"day");krug(c,540,1040,(t-k)/.35,YL,16,380,520) if i==12 else 0;Lb("1. BRANCHES",540,330,150,t,SH[10]+.05,GR) if i==10 else Lb("2. FAKE ROCKS",540,330,140,t,SH[11]+.05,CR) if i==11 else Lb("AN ISLAND!",540,330,170,t,k,YL);return DA()
    if i==15:
        k=EV["freeze"];back(c,t,"day");h1=hx("80b868");obj(c,lambda:(path(c,[(600,970),(700,760,900,700,1240,690),(1240,1400),(600,1400)]),c.close_path()),h1,LL,6,lambda:(soft(c,700,1050,160,200,shc(h1,.5),.7),soft(c,1000,760,160,40,lic(h1,.5),.8)));[palm(c,x,y,1.0,t,x) for x,y in((840,810),(980,780),(1060,860))];mv=sm((t-SH[15])/1.0);ostrvo(c,min(t,k) if t>k else t,150+270*mv,1130,.85);px=-160+(t-SH[15]-.35)*470;plane(c,px,560,.72,t,.03*sin(t*2));soft(c,px,1230,150,24,(.05,.1,.2),.35);sea(c,t,"day")
        if t>k:F=ex("shock",mo=0,look=(cl((px-420)/400)*1.6-.8,-.6));c.save();c.rectangle(330,700,200,280);c.clip();person(c,(430,1200),.34,KAPT,t,F,seed=3,shad=0,nolegs=1);c.restore();[bush(c,x,1000,.62,j,k) for j,x in enumerate((370,430,490))]
        Lb("DAY: HIDE",540,330,170,t,SH[15]+.05,YL,k);Lb("FREEZE!",540,330,200,t,k,hx("9fdcf5"));return DA(500,960,620)
    if i==16:
        h=t-EV["run"];x=-40+40*u+(-60*sin(pi*cl(h/.25)) if h<.25 else 230*(h-.25));back(c,t,"night");hop=30*abs(sin(t*7));[tap(c,[(x-520-z*70,1010+z*46),(x-440,1008+z*46),(x-380-z*40,1010+z*46)],9,(1,1,1),.8,1,1) for z in range(4)] if h>.25 else 0;ostrvo(c,t*2.4,x+240,1130-hop,.9,rot=-.05*cl(h/.3) if h>0 else 0);sea(c,t*2,"night")
        for z in range(6):obj(c,lambda:E(c,x+590+z*22,1160-46*abs(sin(t*11+z)),17,19),hx("dcf0fa"),hx("4a6aa8"),3) if h>.25 else 0
        Lb("NIGHT: RUN!",540,330,160,t,SH[16]+.05,OR);return dict(foc(850,560,700,(.80,.82,1.0),(.24,.24,.22),.36),lamps=[(850,560,700,(.22,.22,.20),.2),(x+260,1040,460,(.20,.18,.12),0)])
    if i in(17,18,19):
        a,b,e=EV["shot"],EV["hit"],EV["scut"];back(c,t,"war");q2=sm((t-b-.10)/1.0) if i>17 else 0;q3=sm((t-e-.1)/1.2) if i==19 else 0
        if i==18:rc=16*math.exp(-max(0,t-a)*10)*(t>a);jship(c,880+240*(1-sm(u/.12))+rc,1010,.66,t)
        ship(c,300,1050+330*q2,.62,t,rot=-.4*q2,num="2",crack=i==18 and t>b+.05);sea(c,t,"war",1075)
        if i==19:camac(c,600-300*sm((t-e)/1.6),1210,.62,t) if t>e+.05 else 0
        ship(c,740,1270+310*q3,.72,t,rot=.35*q3,num="3",seed=2);dim(c,700,1130+200*q3,t,4,1,.6) if i==19 and t>e else 0;sea(c,t,"war",1315)
        if i==18:
            v=(t-a)/(b-a);X,Y=770-450*v,930+90*v-130*sin(pi*cl(v))
            if 0<v<.25:oblik(c,762,936,80*(1-v/.25)+20,(1,.92,.6))
            if 0<v<1:soft(c,X,Y,60,60,(1,.7,.3),.8);obj(c,lambda:E(c,X,Y,20,14),hx("ffd070"),hx("6a3010"),4)
            h=t-b
            if 0<h<.35:oblik(c,300,1000,240*bk(h/.12)*(1-h/.35),(1,.92,.6))
            splash(c,300,1030,h,.8) if h>0 else 0
        if i==19 and 0<t-e<.4:oblik(c,720,1230,170*bk((t-e)/.12)*(1-(t-e)/.4),(1,.92,.6))
        Lb("NO BRANCHES",540,330,146,t,SH[17]+.05,CR) if i==17 else Lb("SHIP 2: GONE",540,330,146,t,b,RED) if i==18 else Lb("SHIP 3: GONE",540,330,146,t,e,RED);return WR(300 if i==18 else 640 if i==19 else 540,1080)
    if i==20:k=EV["left"];back(c,t,"war");ostrvo(c,t,540,1130-20*abs(sin((t-k)*9))*math.exp(-max(0,t-k)*5)*(t>k));sea(c,t,"war");krug(c,540,1040,(t-k)/.35,YL,16,380,520);Lb("1 LEFT",540,330,220,t,k-.25,YL);return WR(540,1020,600)
    if i==21:
        back(c,t,"day");ostrvo(c,0,540,1170,.62);x=-150+u/d*1150;fillp(c,[(x+60,660),(x+330,1210),(x+90,1210)],(1,1,.8),.22);sea(c,t,"day",1200);plane(c,x-440,480,.6,t+1);plane(c,x,620,1.15,t,.03*sin(t*2.4));c.save();c.rectangle(440,820,200,170);c.clip();person(c,(540,1138),.27,KAPT,t,ex("shock",mo=0,look=(cl((x-540)/500+.5)*1.6-.8,-.7)),seed=3,shad=0,nolegs=1);c.restore();[bush(c,q,1010,.5,j,0) for j,q in enumerate((490,540,590))];Lb("STILL SEARCHING...",540,330,112,t,SH[21]+.05,CR);return DA(x,800,620)
    if i in(22,23,24):
        c.save();c.translate(540,880);c.scale(1.15,1.15);c.translate(-540,-880);dx=18*sin(t*1.9);c.translate(-dx*1.6,-8*sin(t*2.7))
        if i==23:c.save();c.translate(0,-130);ptw(c,B["beach"]);c.restore();[palm(c,x,y,1.7,t,x) for x,y in((330,1060),(790,1030))]
        else:
            back(c,t,"day");ostrvo(c,0,540,1040,.86) if i==24 else 0
            if i==24:lk=ex("worry",mo=0,look=(.9*sin(t*5),0));c.save();c.rectangle(470,640,150,180);c.clip();person(c,(540,972),.26,KAPT,t,lk,seed=3,shad=0,nolegs=1);c.restore();[bush(c,q,840,.5,j,0) for j,q in enumerate((490,540,590))]
            sea(c,t,"day",1080 if i==24 else 1000)
        c.restore();c.push_group();c.set_source_rgb(.07,.05,.09);c.rectangle(-200,-200,1500,2400);c.fill();c.set_operator(C.OPERATOR_CLEAR)
        for x in(330,750):c.new_path();c.arc(x+dx,880,340,0,2*pi);c.fill()
        c.pop_group_to_source();c.paint();k=EV["ok"][i-22];TX.append(((lambda q:lambda c,tt:(c.translate(540,1330),c.scale(q,q),tap(c,[(-70,0),(-20,54),(84,-70)],62,hx("211a29"),1,1,1),tap(c,[(-70,0),(-20,54),(84,-70)],38,GR,1,1,1)))(bk((t-k)/.25)),0,0,0,t,0,0,0)) if t>k else 0;Lb(("WATER. OK.","BEACH. OK.","ISLAND. OK.")[i-22],540,330,160,t,SH[i]+.1,GR);return foc(540,880,700,(.90,.90,.94),(.16,.14,.08),.2)
    if i==25:
        k=EV["aus"];back(c,t,"day");X=max(720,1010-u*190);ostrvo(c,t,X,1080,.62)
        q=sk(t,k,.24,0,.18)
        if q>.02:c.save();c.rectangle(X-160,560,320,340);c.clip();person(c,(X,1016+190*(1-q)),.34,KAPT,t,ex("laugh" if int(t*3)%2 else "grin",look=(-.7,0)),ra=(180,40+30*sin(t*11)),rh="mah",la=(-180,60-30*sin(t*11)),lh="mah",seed=3,shad=0,nolegs=1);c.restore();[bush(c,X+z,902,.6,j,t) for j,z in enumerate((-54,0,54))];list_(c,X,840,t-k,12,4,.6)
        sea(c,t,"day",1110);la=hx("e8a060");obj(c,lambda:(path(c,[(-190,1130),(250,1110,560,1220,860,1420),(1000,2120),(-190,2120)]),c.close_path()),la,hx("5a2e16"),6,lambda:(soft(c,300,1700,600,400,shc(la,.35),.7),soft(c,180,1190,300,40,lic(la,.5),.8),[bush(c,x,y,.5,j,t) for j,(x,y) in enumerate(((90,1330),(520,1420),(620,1640)))]));h=(t*1.7)%1;xr=300-520*(1-sm((t-SH[25])/1.1));soft(c,xr,1450,150-40*sin(pi*h),22,(.2,.08,.05),.4);roo(c,xr,1160+20*abs(sin(t*5))-90*sin(pi*h)*(1-dr(t,SH[25]+1.1,.1)),1.35,t if t>SH[25]+1.2 else 0);Lb("8 DAYS LATER",540,330,146,t,SH[25]+.05,YL,k);Lb("AUSTRALIA!",540,330,170,t,k,OR);return DA(440,1000,760)
    if i==26:
        grad(c,[(0,"3a6a9a"),(1,"1c3458")],(-160,-160,1400,2300));k=EV["one"]
        for j,(x,y) in enumerate(((290,710),(790,710),(290,1110),(790,1110))):
            pu=1+.10*sk(t,k,.22,.06,.3) if j==3 else 1-.05*sk(t,k,.2,0,0);c.save();c.translate(x,y+4*sin(t*2+j));c.scale(pu,pu);c.rotate((.02,-.015,-.02,.012)[j]);c.translate(-x,-y);soft(c,x+10,y+30,260,200,(.03,.05,.15),.5);obj(c,lambda:c.rectangle(x-225,y-170,450,350),hx("fbf0d6"),SL,6);c.save();c.rectangle(x-208,y-153,416,316);c.clip();grad(c,[(0,"8accec"),(1,"def2ec")],(x-210,y-155,420,320));c.rectangle(x-210,y+76,420,100);c.set_source_rgb(*hx("3a94b8"));c.fill();ship(c,x,y+92,.46,t,j==3,j==3,num=str(j+1) if j<3 else None,seed=j);tap(c,[(x-210,y+124),(x,y+118+4*sin(t*3+j)),(x+210,y+124)],10,(.9,.98,1),.9,1,1);c.restore()
            if j<3 and t>EV["x"][j]:g_=bk((t-EV["x"][j])/.2);c.save();c.translate(x,y);c.scale(g_,g_);[(tap(c,[(-130,-110),(0,0),(130,110)],wd,cc,1,1,1),tap(c,[(130,-110),(0,0),(-130,110)],wd,cc,1,1,1)) for wd,cc in((58,hx("211a29")),(36,RED))];c.restore()
            c.restore()
        krug(c,790,1110,(t-k)/.35,YL,14,230,340);Lb("ONLY 1 MADE IT",540,410,124,t,k,GR);Lb("4 SHIPS",540,410,170,t,SH[26]+.05,YL,k);pil(c,t,SH[26]+.55,t1=END-.50);return foc(790 if t>k else 540,1000,640,(.80,.80,.88),(.28,.25,.14),.3)
if __name__=="__main__":
    json.dump(EV,open("ev.json","w"));go(scene,SH,cam)
