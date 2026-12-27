import sys;sys.path.insert(0,"../lik")
from glumci import *
from props import *
from lik3 import person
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
