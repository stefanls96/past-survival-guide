import sys;sys.path.insert(0,"..")
import eng
from eng import *
f=eng.f;BPB=24;eng.END=END=58.0;eng.N=int(round(END*30))
TXT=["There was a living man in this box. And it was his own idea.","Virginia, 1849. Henry Brown is enslaved. He paid money, so his wife and children would not be sold.","They were sold anyway.","So he makes a crazy plan. He will mail himself to freedom.","The box is three feet long. Henry weighs 200 pounds.","His friends nail it shut. He gets some water, and three air holes. And on the box, it says: this side up.","Nobody reads it.","They put him upside down. The blood rushes to his head. And he cannot make a sound.","He is sure that he will die.","Then, he hears two men. They are tired. They want to sit down.","So they tip the box over, and sit on it. And that saves his life.","27 hours later, somebody knocks. \"Is all right in there?\" And the box answers: \"All right, sir!\"","Henry stands up, reaches out his hand, and says: \"How do you do, gentlemen?\"","And those two tired men? They had no idea, that"]
setup(TXT)
for q in range(len(CH)):
    if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
    for m_ in M[1:]:
        if CH[q][0]<m_["s"]-.05<CH[q][1]:CH[q][1]=m_["s"]-.05
CH[-1][1]=END+.3
HS=hx("8a5a3a");HR_=hx("241a1c");SH_=hx("efe6d6");VS=hx("3f6f73");WD=hx("c08a50");WD2=hx("9a6a3a");WD3=hx("7a5230")
def hairdo(c,x,y,s,beard=1,look=0):
    c.save();c.translate(x,y);c.scale(s,s);P=[(76*math.cos(a),-14+74*sin(a)) for a in [pi+.12+(pi-.24)*q/8 for q in range(9)]]
    for a,b in P:ell(c,a,b,17,17,HR_,7)
    for a,b in P:ell(c,a*.93,b*.93,16,16,HR_,0)
    c.new_path();c.move_to(-74,-34);c.curve_to(-64,-98,64,-98,74,-34);c.curve_to(40,-50,-40,-50,-74,-34);c.close_path();c.set_source_rgb(*HR_);c.fill();c.restore()
def hhead(c,x,y,s,t,look=0,mouth="flat",brow=0,eye=1,skin=HS,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);head(c,0,0,s,t,hood=HR_,cap=True,skin=skin,look=look,mouth=mouth,brow=brow,eye=eye,seed=2);hairdo(c,0,0,s);c.restore()
def person(c,x,y,s,t,col,skin=HS,arm=None,walk=0,**k):
    shadow(c,x,y+222*s,140*s,24*s,.4);old=f.SK;f.SK=skin;body(c,x,y,s,t,col,walk,arm,skin=skin,**k);f.SK=old
def henry(c,x,y,s,t,arm=None,look=0,mouth="flat",brow=0,eye=1):
    person(c,x,y,s,t,SH_,HS,arm,hood=HR_,cap=True,look=look,mouth=mouth,brow=brow,eye=eye,seed=2);c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-67,76),(67,76),(82,146),(-82,146)],hx("5b4a3e"),7)
    for q in(-1,1):poly(c,[(q*50,-26),(q*20,-26),(q*14,64),(q*70,64)],VS,6)
    c.restore();hairdo(c,x,y-88*s,s)
def top(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-56,-168,112,110,8,col,8);rr(c,-56,-92,112,22,2,hx("8a3a30"),5);rr(c,-96,-68,192,22,10,col,8);c.restore()
def flatcap(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-82,-44);c.curve_to(-88,-110,60,-126,84,-52);c.line_to(112,-36);c.line_to(70,-34);c.close_path();fs(c,col,8);c.restore()
def worker(c,x,y,s,t,j,arm=None,look=0,mouth="flat",brow=0,eye=1,walk=0):
    person(c,x,y,s,t,hx(("6a7f96","9a6a4a","6f7f52")[j%3]),SK if j%2==0 else hx("e8b48c"),arm,walk,hood=hx(("7a4a2a","3a2a24","a8623a")[j%3]),cap=True,beard=hx(("7a4a2a","3a2a24","a8623a")[j%3]) if j!=1 else None,look=look,mouth=mouth,brow=brow,eye=eye,seed=j*2+3);flatcap(c,x,y-88*s,s,hx(("4a4a5a","7a5a3a","3f5a4a")[j%3]))
def gent(c,x,y,s,t,j,arm=None,look=0,mouth="flat",brow=0):
    person(c,x,y,s,t,hx(("3a4260","5a3a4a","41504a")[j%3]),(SK,HS,hx("e8b48c"))[j%3],arm,hood=hx(("b9b3ac","2a2022","6a4a30")[j%3]),cap=True,beard=hx("b9b3ac") if j==0 else None,look=look,mouth=mouth,brow=brow,seed=j+5)
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-20,-28),(20,-28),(0,40)],hx("f4efe4"),5);poly(c,[(-16,-14),(16,-2),(16,-14),(-16,-2)],hx("b5423a"),4);c.restore();top(c,x,y-88*s,s,hx("2c2a3a"))
def crate(c,x,y,s,rot=0,t=0,open_=0,lid=1,txt_=1,face={},inside=None,label=None,tint=0):
    """closed or cut-away box, 660 x 500"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-330,-250,660,500,10,WD2,12)
    if not open_:
        for q in range(4):rr(c,-318,-238+q*120,636,114,4,[WD,hx("b9834a"),hx("c69158"),hx("b57e46")][q],6);[line(c,[(-280+z*210+q*30,-206+q*120),(-170+z*210+q*30,-202+q*120)],4,WD2) for z in range(3)]
        for q in(-1,1):rr(c,q*282-36,-250,72,500,6,WD2,9);[ell(c,q*282,z,8,8,hx("5a4a48"),4) for z in(-214,-94,24,144,214)]
        if txt_:
            txt(c,"THIS SIDE UP",0,40,86,hx("ef5b43"));poly(c,[(0,-170),(54,-108),(22,-108),(22,-48),(-22,-48),(-22,-108),(-54,-108)],hx("ef5b43"),8)
        for q in(-1,0,1):ell(c,q*62,160,16,16,hx("241a22"),6)
        if label:c.save();c.translate(0,0);rr(c,-215,-130,430,250,12,hx("f7ecd2"),9);txt(c,"TO:",-120,-78,60,hx("b5423a"));txt(c,"FREEDOM",0,0,88,YL);txt(c,"PHILADELPHIA",0,78,52,(1,1,1));c.restore()
    else:
        c.save();c.rectangle(-296,-216,592,432);c.clip();grad(c,[(0,hx("4a3040")),(1,hx("2a1a28"))],0,-216,0,216,(-296,-216,592,432))
        for q in range(4):line(c,[(-296,-108+q*108),(296,-108+q*108)],4,hx("5c3f4c"))
        for q in(-1,0,1):c.new_path();c.move_to(q*60-10,-216);c.line_to(q*60+10,-216);c.line_to(q*110+46,216);c.line_to(q*110-46,216);c.close_path();c.set_source_rgba(1,.92,.6,.10);c.fill()
        k=dict(look=.4,mouth="flat",brow=1,eye=1);k.update(face);b=2*sin(t*3);sk=tuple(a*(1-tint)+z*tint for a,z in zip(HS,(.72,.22,.16)))
        poly(c,[(-210,206),(-228,60),(-180,-20),(-70,-10),(-20,90),(20,206)],SH_,9);poly(c,[(-190,206),(-206,70),(-170,0),(-120,40),(-110,206)],VS,7)
        limb(c,[(-60,170),(130,40+b)],62,hx("5b4a3e"));limb(c,[(130,40+b),(180,176)],54,hx("5b4a3e"));ell(c,214,192,58,24,hx("3b2b28"),8)
        limb(c,[(-100,40),(10,110),(110,60+b)],34,SH_);ell(c,122,56+b,24,22,sk,7)
        hhead(c,-88,-88+b,1.22,t,skin=sk,**k);c.restore()
        for a in((-330,-250,660,38),(-330,212,660,38),(-330,-250,38,500),(292,-250,38,500)):rr(c,*a,4,WD,8)
        if txt_:txt(c,"THIS SIDE UP",0,231,34,RED);[poly(c,[(q,-242),(q+17,-220),(q-17,-220)],RED,4) for q in(-250,250)]
    c.restore()
def mk(kind):
    s,c=surf();r=random.Random(7)
    if kind=="depot":
        grad(c,[(0,hx("2f5a66")),(1,hx("4d8088"))],0,0,0,1200)
        for x in range(0,W+1,120):line(c,[(x,0),(x,1200)],5,hx("28505b"))
        for x,y,w_,h_ in((60,900,210,300),(810,960,240,240),(40,760,170,140),(860,820,150,140)):rr(c,x,y,w_,h_,6,hx("6f6048"),8);line(c,[(x,y),(x+w_,y+h_)],10,hx("5a4d3a"));rr(c,x,y,w_,h_,6,(0,0,0),0) if 0 else 0
        rr(c,400,480,280,120,6,hx("e8d9b4"),9);txt(c,"EXPRESS",540,540,60,hx("c9583f"))
        F="7a5a3e","3f2c26",1200
    elif kind in("street","dusk"):
        grad(c,[(0,hx("8fc9e0")),(1,hx("f3dcae"))] if kind=="street" else [(0,hx("2b2f5c")),(1,hx("8a5a78"))],0,0,0,1150)
        for j,(x,w_,h_) in enumerate(((-30,300,430),(280,250,350),(540,280,470),(830,300,380))):
            q=("c96f55","e0c39a","9a5f4a","d8a878")[j];q=hx(q) if kind=="street" else tuple(v*.5 for v in hx(q));rr(c,x,1150-h_,w_,h_,3,q,9);poly(c,[(x-14,1150-h_),(x+w_/2,1060-h_),(x+w_+14,1150-h_)],tuple(v*.6 for v in q),9)
            for a in range(2):
                for b in range(2):rr(c,x+44+a*(w_-140),1190-h_+b*130,54,76,4,hx("fff0b0") if kind=="dusk" and (a+b+j)%3==0 else hx("4a6a80") if kind=="street" else hx("262a48"),7)
        F=("c9a878","8a6a48",1150) if kind=="street" else ("5a4a5c","2a2436",1150)
    elif kind=="room":
        grad(c,[(0,hx("4a3a4e")),(1,hx("7a5a58"))],0,0,0,1180)
        for y in range(120,1180,110):line(c,[(0,y),(W,y+r.randint(-6,6))],5,hx("3d2f42"))
        rr(c,700,420,240,260,6,hx("5b3a2c"),9);grad(c,[(0,hx("16204a")),(1,hx("4a5a96"))],0,440,0,660,(720,440,200,220));line(c,[(820,440),(820,660)],12,hx("5b3a2c"));line(c,[(720,550),(920,550)],12,hx("5b3a2c"));F="6a4a38","33242a",1180
    elif kind=="deck":
        grad(c,[(0,hx("26305e")),(.6,hx("5a5a92")),(1,hx("d88a7a"))],0,0,0,900);ell(c,850,470,60,60,hx("f6efcf"),0)
        c.set_source_rgb(*hx("3a4a7a"));c.rectangle(0,820,W,300);c.fill();[line(c,[(q*170-40,850+(q%3)*50),(q*170+50,850+(q%3)*50)],6,hx("7a86b8")) for q in range(8)]
        rr(c,-20,960,W+40,26,6,hx("f1e8d8"),8);[rr(c,q*110+20,980,22,180,4,hx("f1e8d8"),7) for q in range(10)];F="a87a50","5a3c30",1150
        rr(c,60,300,120,860,8,hx("f1e8d8"),9);rr(c,30,250,180,70,8,hx("c9583f"),9)
    elif kind=="office":
        grad(c,[(0,hx("d9b777")),(1,hx("b98a56"))],0,0,0,1180)
        for x in range(0,W,90):c.set_source_rgba(1,1,1,.08);c.rectangle(x,0,45,1180);c.fill()
        rr(c,-20,960,W+40,220,2,hx("7a4f38"),9);[rr(c,q*180+20,990,140,160,6,hx("8a5c42"),6) for q in range(6)]
        for x in(70,800):rr(c,x,480,210,270,6,hx("6a4434"),9);rr(c,x+20,500,170,230,2,hx("bfe3f0"),6);line(c,[(x+105,500),(x+105,730)],10,hx("6a4434"));line(c,[(x+20,615),(x+190,615)],10,hx("6a4434"))
        F="8a5f45","402c2c",1180
    a,b,y=F;grad(c,[(0,hx(a)),(1,hx(b))],0,y,0,H,(0,y,W,H-y));line(c,[(-9,y),(W+9,y)],9)
    if kind not in("street","dusk"):[line(c,[(540+q*120,y+5),(540+q*290,1925)],4,tuple(v*.6 for v in hx(a))) for q in range(-6,8)]
    else:[ell(c,r.random()*W,y+30+r.random()*650,20+r.random()*30,5+r.random()*6,tuple(v*.85 for v in hx(a)),0) for _ in range(50)]
    s.flush();return s
B={k:mk(k) for k in("depot","street","dusk","room","deck","office")}
def kid(c,x,y,s,t,col,j,sad=0):
    person(c,x,y,s,t,col,HS,None,hood=HR_,cap=True,mouth="flat" if sad else "smile",look=-.4,seed=j);hairdo(c,x,y-88*s,s)
def wife(c,x,y,s,t,sad=0):
    person(c,x,y,s,t,hx("b5644a"),HS,None,hood=hx("e8c86a"),cap=True,mouth="flat" if sad else "smile",look=-.5,seed=8);c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-46,30),(46,30),(66,142),(-66,142)],hx("efe6d6"),6);c.restore()
FAM=[(610,930,1.05,0),(760,1010,.66,1),(880,1010,.6,2),(980,1020,.52,3)]
def bub(c,x,y,w_,h_,px,py,k,lines,z,col):
    if k<=0:return
    c.save();c.translate(px,py);c.scale(k,k);c.translate(-px,-py);poly(c,[(x-40+(px-x)*.4,y+h_/2-12) if py>y else (x-30,y-h_/2+12),(x+30+(px-x)*.4,y+h_/2-12) if py>y else (x+30,y-h_/2+12),(px,py)],(1,1,1),9);rr(c,x-w_/2,y-h_/2,w_,h_,50,(1,1,1),9)
    a=x-34+(px-x)*.4;poly(c,[(a,y+h_/2-24),(a+58,y+h_/2-24),(a+40,y+h_/2+2),(a+8,y+h_/2+2)],(1,1,1),0)
    for j,s_ in enumerate(lines):txt(c,s_,x,y+(j-(len(lines)-1)/2)*z*1.12,z,col)
    c.restore()
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"and"),M[1]["s"]-.1,w(1,"paid")-.3,M[2]["s"]-.12,M[3]["s"]-.1,g(3,"he",1),M[4]["s"]-.1,M[5]["s"]-.1,g(5,"and",1),M[6]["s"]-.1,M[7]["s"]-.1,g(7,"and"),M[8]["s"]-.1,M[9]["s"]-.1,M[10]["s"]-.1,g(10,"and",1),M[11]["s"]-.1,g(11,"is"),g(11,"and"),M[12]["s"]-.1,g(12,"how"),M[13]["s"]-.1,g(13,"they")]
day=[(540,820,1500,.7)],.62;dim=[(540,860,1000,1.0)],.42
def intro(c,t):
    pt(c,B["depot"]);p=max(0,sin(t*pi*2/ (END/29)*1.0));q=.012*sin(t*38)*(1 if p>.85 else 0);shadow(c,540,1245,420,50,.5);crate(c,540,1000,1.12,q,t)
    TX.append(("WHO IS INSIDE?",540,330,128,t,-1,YL,0));return [(540,900,1200,.95)],.5
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:return intro(c,t)
    if i==23:
        z=1.01+.05*u/d+.07*(1-ez(u/.22));k=(1.01+.05*(1-u/d))/z;c.translate(540,900);c.scale(k,k);c.translate(-540,-900);return intro(c,t-END)
    if i==1:pt(c,B["depot"]);shadow(c,540,1245,420,50,.5);crate(c,540,1000,1.12,0,t,1,face=dict(look=0,mouth="smile",brow=0));L("HIS OWN IDEA",540,330,140,t,g(0,"own"),OR);return [(540,900,1200,.95)],.5
    if i==2:pt(c,B["street"]);henry(c,540,930,1.6,t,look=.3*sin(t*2));L("VIRGINIA, 1849",540,330,128,t,SH[2]+.05,YL,g(1,"henry"));L("HENRY BROWN",540,330,140,t,g(1,"henry"),CR);return day
    if i==3:
        pt(c,B["street"]);wife(c,*FAM[0][:3],t);[kid(c,*a[:3],t,hx(("6a8a5a","d8a84a","7a6aa0")[a[3]-1]),a[3]) for a in FAM[1:]];henry(c,270,930,1.15,t,arm=(110,-30+10*sin(t*6)),look=.7,mouth="smile")
        for q in range(3):ell(c,400+q*22,880-q*16,22,22,hx("f2c23e"),6)
        L("HE PAID TO",540,290,128,t,SH[3]+.05,YL);L("KEEP THEM SAFE",540,430,116,t,SH[3]+.25,YL);return day
    if i==4:
        pt(c,B["dusk"]);a=1-sm((u-.15)/1.0)
        if a>.01:
            c.push_group();wife(c,*FAM[0][:3],t,1);[kid(c,*b[:3],t,hx(("6a8a5a","d8a84a","7a6aa0")[b[3]-1]),b[3],1) for b in FAM[1:]];c.pop_group_to_source();c.paint_with_alpha(a)
        henry(c,270,930,1.15,t,look=.7,mouth="flat",brow=1.3);L("SOLD ANYWAY",540,340,136,t,g(2,"sold"),RED);return [(300,900,900,.8)],.45
    if i==5:
        pt(c,B["room"]);henry(c,540,860,1.5,t,look=.2,mouth="smile",brow=-.4,arm=(100,-70));rr(c,-60,1080,1200,60,8,hx("8a5a3c"),10);rr(c,-60,1130,1200,800,2,hx("5a3a2c"),10);candle(c,900,1040,t,1.1);rr(c,330,1046,360,60,4,hx("f7ecd2"),7);line(c,[(380,1078),(640,1078)],5);ell(c,540+150,730,1,1,YL,0);L("A CRAZY PLAN",540,330,140,t,g(3,"crazy"),YL);return [(840,980,900,.8),(540,800,900,.4)],.45
    if i==6:pt(c,B["depot"]);shadow(c,540,1245,420,50,.5);crate(c,540,1000,1.12,.01*sin(t*4),t,txt_=0,label=1);L("MAIL HIMSELF",540,330,140,t,g(3,"mail"),OR);return [(540,900,1200,.95)],.5
    if i==7:
        pt(c,B["depot"]);k=w(4,"henry")-.1;crate(c,690,1090,.72,0,t,txt_=0);henry(c,240,900,1.4,t,look=.8,mouth="flat" if t<k else "yuck",brow=1);q=ez(u/.4)
        line(c,[(690-238*q,870),(690+238*q,870)],20);line(c,[(690-230*q,870),(690+230*q,870)],9,YL);[line(c,[(690+z*238*q,840),(690+z*238*q,900)],16) for z in(-1,1)];txt(c,"3 FEET",690,800,84,YL,k=bk(u/.35));L("TOO SMALL?",540,330,150,t,SH[7]+.4,CR,k);L("200 POUNDS",540,330,160,t,k,OR);return day
    if i==8:
        pt(c,B["room"]);h_=abs(sin(t*8));k=g(5,"some");shadow(c,540,1250,420,50,.5);crate(c,540,1010,1.0,0,t,1,face=dict(look=.2,mouth="flat",brow=1));worker(c,150,960,1.0,t,1,arm=(110,-90+90*h_),look=.8);px,py=150+118,960-90+90*h_;line(c,[(px,py),(px+60,py-70)],16);line(c,[(px,py),(px+60,py-70)],8,hx("a87a4a"));rr(c,px+34,py-104,66,42,5,hx("8f98a6"),7)
        if t>k:q=bk((t-k)/.3);ell(c,700,1110,44*q,54*q,hx("a8744a"),8);rr(c,684,1048-0,32,26,4,hx("7a5230"),6)
        L("NAILED SHUT",540,330,146,t,SH[8]+.05,YL,k);L("SOME WATER",540,330,146,t,k,hx("9fdcf5"),g(5,"three"));L("3 AIR HOLES",540,330,146,t,g(5,"three"),YL);return day
    if i==9:pt(c,B["depot"]);k=g(5,"this");shadow(c,540,1245,420,50,.5);crate(c,540,1000,1.12*(1+.12*(1-ez((t-k)/.25)) if t>k else 1),0,t,txt_=t>k);L("ONE SIMPLE RULE",540,330,114,t,SH[9]+.05,CR);return [(540,900,1200,.95)],.5
    if i==10:
        pt(c,B["depot"]);a=ez((u-.15)/.55);crate(c,540,930-160*sin(pi*cl((u-.15)/.55)),.85,pi*a,t);worker(c,130,960,1.2,t,0,arm=(120,-70*sin(pi*a)),look=-.8);worker(c,950,960,1.2,t,2,look=.8,mouth="smile");L("NOBODY READS IT",540,330,118,t,SH[10]+.05,RED);return [(540,900,1200,.95)],.52
    if i==11:
        pt(c,B["deck"]);k=g(7,"blood");crate(c,540,960,1.18,pi+.015*sin(t*3),t,1,face=dict(look=.3*sin(t*5),mouth="yuck" if t>k else "o",brow=1.3),tint=.3*sm((t-k)/1.2));L("UPSIDE DOWN",540,330,150,t,g(7,"upside"),RED);return [(540,960,900,1.0)],.42
    if i==12:pt(c,B["deck"]);crate(c,640,850,2.0,pi+.008*sin(t*20),t,1,txt_=0,face=dict(look=0,mouth="flat",brow=1.3),tint=.3);L("NOT A SOUND",540,300,150,t,SH[12]+.05,CR);return [(540,960,900,1.0)],.38
    if i==13:
        grad(c,[(0,hx("2a1626")),(1,hx("120a14"))]);p=1+.05*max(0,sin(t*7.5));c.save();c.translate(540,880);c.rotate(pi);c.scale(2.6*p,2.6*p);hhead(c,0,0,1,t,skin=hx("8a4c36"),mouth="flat",brow=1.4,eye=.25+.5*(1-u/d));c.restore();return [(540,880,620,1.1)],.18
    if i==14:
        pt(c,B["deck"]);crate(c,690,1010,.78,pi,t,1,txt_=1,face=dict(look=-.6,mouth="yuck",brow=1.2,eye=.5),tint=.3);x=-60+260*sm(u/1.2);y=930;wk=1 if u<1.2 else 0;worker(c,x+190,y,1.05,t,0,look=.7,eye=.5,mouth="yuck",walk=wk);worker(c,x-10,y+30,1.05,t+1,1,look=.8,eye=.5,mouth="o" if t>w(9,"tired") else "flat",walk=wk)
        L("TWO TIRED MEN",540,330,128,t,g(9,"two"),YL,g(9,"they",1));L("NEED A SEAT",540,330,150,t,g(9,"they",1),OR);return [(540,900,1300,.9)],.5
    if i in(15,16,22):
        pt(c,B["deck"]);a=ez((u-.25)/.45) if i==15 else 1;kk=w(10,"sit")-.15;sit_=i>15 or t>kk
        if i==22:shadow(c,540,1245,420,50,.5);crate(c,540,1000,1.0,0,t)
        else:crate(c,540,1000-120*sin(pi*cl((u-.25)/.45))*(i==15),1.0,pi+pi*a,t,1,face=dict(look=0,mouth="smile" if i==16 else "o",brow=0 if i==16 else 1.2),tint=.3*(1-sm(u/1.2)) if i==16 else .3)
        if sit_:
            q=ez((t-kk)/.2) if i==15 else 1
            if i<22:c.save();c.rectangle(0,0,W,752);c.clip()
            for j,x in enumerate((390,690)):worker(c,x,1000-250-150*1.0-60*(1-q)+2*sin(t*2+j),1.0,t+j,j,look=(.6,-.6)[j],eye=.5 if i<22 else 1,mouth="smile")
            if i<22:c.restore();rr(c,210,748,660,40,4,WD,8)
        else:worker(c,110,950,1.05,t,0,arm=(120,-40),look=.8);worker(c,970,950,1.05,t,1,look=-.8)
        if i==16:L("SAVED HIS LIFE",540,300,128,t,g(10,"saves"),GR)
        elif i==22:L("THESE TWO?",540,300,150,t,SH[22]+.05,YL)
        return [(540,900,1300,.95)],.55
    if i in(17,18,19):
        pt(c,B["office"]);kn=abs(sin(t*9)) if i==17 and t>w(11,"somebody")-.2 else 0;gent(c,170,900,1.1,t,0,arm=(130,20+34*kn),look=.8,mouth="talk" if i==18 else "o" if i==19 else "flat",brow=.8);gent(c,920,900,1.1,t,1,look=-.8,mouth="o" if i==19 else "flat",brow=1);shadow(c,545,1330,360,44,.4);crate(c,545,1110,.84,(.02*sin(t*40) if i==19 and u<.4 else 0),t)
        L("27 HOURS LATER",540,330,124,t,SH[17]+.05,YL) if i==17 else 0
        if i==18:bub(c,450,430,720,230,220,690,bk(u/.3),("IS ALL RIGHT","IN THERE?"),88,hx("5a7fc0"))
        if i==19:bub(c,560,500,820,190,545,880,bk((t-g(11,"all",1))/.3) if t>g(11,"all",1) else 0,("ALL RIGHT, SIR!",),98,hx("ef5b43"))
        return day
    if i in(20,21):
        pt(c,B["office"]);c.save();c.translate(540,900)
        for q in range(14):c.rotate(2*pi/14);c.new_path();c.move_to(0,0);c.line_to(-110,-1500);c.line_to(110,-1500);c.close_path();c.set_source_rgba(1,.95,.6,.16);c.fill()
        c.restore();q=ez(u/.5) if i==20 else 1;gent(c,120,930,1.05,t,0,look=.8,mouth="o",brow=.8);gent(c,980,930,1.05,t,1,look=-.8,mouth="smile")
        c.save();c.rectangle(0,0,W,1130);c.clip();a=(130,-10+8*sin(t*8)) if t>g(12,"reaches") else None;henry(c,520,930+300*(1-q),1.35,t,arm=a,look=.3,mouth="talk" if i==21 else "smile");c.restore();rr(c,250,1090,580,44,4,WD2,9);crate(c,540,1290,.86,0,t) if 0 else None
        c.save();c.rectangle(0,1105,W,900);c.clip();crate(c,540,1180,.82,0,t);c.restore();rr(c,240,1090,600,36,4,WD,9)
        if i==20:L("FREE!",540,300,230,t,SH[20]+.25,YL)
        else:bub(c,540,350,880,250,560,650,bk(u/.3),("HOW DO YOU DO,","GENTLEMEN?"),94,hx("ef5b43"))
        return day
if __name__=="__main__":main(scene,SH)
