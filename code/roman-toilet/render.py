import sys;sys.path.insert(0,"..")
from eng import *
TXT=["This is a Roman toilet. And that stick? It is for everybody.","One public toilet had 20 seats. No walls. No doors. Just you, and 19 new friends.","And there was no toilet paper. Instead, there was this: a sponge on a stick.","The famous story is that Romans wiped with it, rinsed it, and passed it on.","But here is the twist. No ancient writer clearly says that. Maybe it was only a toilet brush.","So what did they wipe with? Archaeologists found small round pieces of broken pottery. Yes. Pottery.","And do not sit too long. Rats lived in the sewers, and sometimes flames burst out of the seats.","So, what would you choose? The sponge? Or the broken pot?"]
setup(TXT);SY=1010
def mk():
    s,c=surf();grad(c,[(0,hx("f0d9b0")),(1,hx("d9a878"))],0,0,0,1100);r=random.Random(4)
    c.set_source_rgb(*hx("a33f30"));c.rectangle(0,700,W,220);c.fill();line(c,[(-9,700),(W+9,700)],8);line(c,[(-9,672),(W+9,672)],18,hx("d9a441"));line(c,[(-9,660),(W+9,660)],5);line(c,[(-9,684),(W+9,684)],5)
    for x in(170,540,910):rr(c,x-70,150,140,90,6,hx("5a4a52"),9);rr(c,x-52,166,104,58,4,hx("9fc6e8"),6)
    for q in range(16):x=-40+q*76;c.new_path();c.arc(x,300,38,0,pi);c.set_source_rgb(*hx("a33f30"));c.set_line_width(12);c.stroke()
    for _ in range(30):x,y=r.random()*W,330+r.random()*320;c.set_source_rgba(.5,.3,.2,.13);c.save();c.translate(x,y);c.scale(30+r.random()*60,10+r.random()*16);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
    grad(c,[(0,hx("c9b79c")),(1,hx("97836c"))],0,1200,0,1920,(-60,1240,1200,700));line(c,[(-9,1240),(W+9,1240)],9)
    for q in range(-6,8):line(c,[(540+q*110,1245),(540+q*270,1925)],5,hx("85725c"))
    for y in(1320,1440,1610,1820):line(c,[(-9,y),(W+9,y)],5,hx("85725c"))
    s.flush();return s
BG=mk()
def bench(c,xs,y=SY,s=1):
    rr(c,-60,y+60,W+120,175,8,hx("e6dccb"),10);rr(c,-60,y+20,W+120,52,10,hx("f7f0e2"),10)
    for x in xs:c.new_path();c.arc(x,y+140*1,30*s,pi,0);c.line_to(x+30*s,y+230);c.line_to(x-30*s,y+230);c.close_path();fs(c,hx("33262a"),8)
def water(c,t):
    rr(c,-60,1300,W+120,60,6,hx("6fb4d6"),9);[line(c,[((q*170+t*150)%1250-90,1322+(q%2)*14),((q*170+t*150)%1250-20,1322+(q%2)*14)],6,hx("c9ecff")) for q in range(8)]
HR=["3a2a22","6b4a2f","c9c2b8","2a2020","8a5a34"]
def hair(c,x,y,s,j,wreath=0):
    c.save();c.translate(x,y);c.scale(s,s);K=hx(HR[j%5]);c.new_path();c.move_to(-80,-6);c.curve_to(-92,-112,92,-112,80,-6)
    for q in range(5):a=80-q*32;c.curve_to(a-4,-52,a-28,-52,a-32,-30 if q<4 else -6)
    c.close_path();fs(c,K,7)
    if wreath:
        for q in range(-3,4):c.save();c.translate(q*24,-62+abs(q)*7);c.rotate(q*.35+(.5 if q%2 else -.5));ell(c,0,0,20,10,hx("7fae4f"),5);c.restore()
    c.restore()
def sit(c,x,y,s,t,j,me=0,look=0,mouth="flat",brow=0,arm=None,eye=1,hop=0):
    c.save();c.translate(x,y-hop);c.scale(s,s);T=TUN if me else hx(["f4efe4","e9e2f0","f0e4d0","e4ecf0","f4e6e0"][j%5]);S=hx(["a33f30","6f4a8a","3f7a5c","c9882f","4a6a96"][j%5]);b=2*sin(t*2+j);SKN=SK if me else [SK,hx("d9a679"),hx("b57f56"),SK,hx("e3b088")][j%5]
    for q in(-1,1):limb(c,[(q*34,40),(q*42,170)],30,SKN);ell(c,q*46,182,34,17,hx("7b5236"),7)
    c.translate(0,b);poly(c,[(-54,-110),(54,-110),(74,20),(92,96),(-92,96),(-74,20)],T,8)
    if not me:line(c,[(-46,-104),(30,-20),(60,92)],20,S)
    if arm:limb(c,[(52,-78),((52+arm[0])/2+14,(arm[1]-78)/2+16),arm],26,T);ell(c,*arm,18,18,SKN,6)
    else:limb(c,[(-52,-76),(-70,-10),(-30,34)],24,T);limb(c,[(52,-76),(70,-10),(30,34)],24,T);ell(c,-26,38,17,17,SKN,6);ell(c,26,38,17,17,SKN,6)
    if me:head(c,0,-170,1,t,hood=HOOD,beard=HB,look=look,mouth=mouth,brow=brow,seed=1,eye=eye)
    else:head(c,0,-170,1,t,hood=hx(HR[j%5]),beard=hx(HR[j%5]) if j%3==1 else None,look=look,mouth=mouth,brow=brow,seed=j+2,cap=True,skin=SKN,eye=eye);hair(c,0,-170,1,j,j%4==0)
    c.restore()
def stick(c,x,y,s,rot,t=0,drip=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-13,-20,26,430,12,hx("b98550"),8);line(c,[(-3,30),(-3,380)],5,hx("d9a66c"));c.new_path();n=22
    for i in range(n):a=i/n*2*pi;k=1+.09*(-1)**i;c.line_to(92*k*math.cos(a),-80+104*k*sin(a))
    c.close_path();fs(c,hx("f0c65a"),9);r=random.Random(3)
    for _ in range(18):a=r.random()*6.3;d=r.random()**.5*.75;ell(c,92*d*math.cos(a),-80+104*d*sin(a),6+r.random()*8,5+r.random()*7,hx("c99a35"),0)
    ell(c,-34,-126,20,13,(1,1,1),0,.4);c.restore()
def shard(c,x,y,s,rot,seed=1):
    r=random.Random(seed);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);P=[((90+r.randint(-13,13))*math.cos(i/11*2*pi),(84+r.randint(-13,13))*sin(i/11*2*pi)) for i in range(11)]
    poly(c,[(a+8,b+16) for a,b in P],hx("8a4526"),8);poly(c,P,hx("cf7440"),8);c.new_path();c.arc(-30,60,90,-1.5,-.35);c.set_source_rgb(*hx("2e2430"));c.set_line_width(13);c.stroke();ell(c,-30,-34,22,12,(1,1,1),0,.3);c.restore()
def bucket(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,190,130,24,.4);poly(c,[(-100,0),(100,0),(76,190),(-76,190)],hx("b5673c"),9);ell(c,0,0,100,30,hx("6fb4d6"),9);line(c,[(-90,70),(90,70)],14,hx("8a4526"));c.restore()
SH=[0,w(0,"stick")-.25,M[1]["s"]-.12,w(1,"just")-.12,M[2]["s"]-.12,w(2,"instead")-.12,M[3]["s"]-.12,w(3,"rinsed")-.15,w(3,"passed")-.2,M[4]["s"]-.12,w(4,"maybe")-.12,M[5]["s"]-.12,w(5,"archaeologists")-.12,w(5,"yes")-.12,M[6]["s"]-.12,w(6,"rats")-.15,w(6,"sometimes")-.2,M[7]["s"]-.12,w(7,"or")-.1]
def scene(c,i,t):
    u=t-SH[i];day=[(540,800,1500,.7)],.66;y=SY
    if i in(0,1):
        pt(c,BG);bench(c,(180,540,900));water(c,t);g=.9 if i else 0
        sit(c,180,y,1.25,t,0,look=.8,mouth="smile" if i else "flat");sit(c,900,y,1.25,t,1,look=-.8,mouth="smile" if i else "flat")
        if i==0:sit(c,540,y,1.25,t,0,me=1,look=.5*sin(t*4),brow=1.1,mouth="flat");k=1+.03*sin(t*9);TX.append(("ROMAN TOILET",540,400,136*k,t,-1,YL,0))
        else:
            sit(c,540,y,1.25,t,0,me=1,look=0,brow=1.3,mouth="o");q=ez(u/.35);bucket(c,540,1290);stick(c,540+0,1090+500*(1-q),.62,.12*sin(t*3));L("FOR EVERYBODY",540,400,130,t,w(0,"everybody")-.15,OR)
        return day
    if i in(2,3):
        pt(c,BG)
        if i==2:
            c.save();c.translate(-min(u*70,300),0);xs=[90+j*182 for j in range(9)];rr(c,-60,y+60,1900,175,8,hx("e6dccb"),10);rr(c,-60,y+20,1900,52,10,hx("f7f0e2"),10)
            for j,x in enumerate(xs):sit(c,x,y,.86,t,j,look=.8*sin(t*1.3+j),mouth=("flat","smile","talk")[j%3])
            c.restore();water(c,t);L("20 SEATS",540,330,190,t,w(1,"20")-.15,YL,w(1,"walls")-.3)
            L("NO WALLS",540,300,130,t,w(1,"walls")-.3,OR);L("NO DOORS",540,450,130,t,w(1,"doors")-.3,OR)
        else:
            bench(c,(180,540,900));water(c,t);k=w(1,"19")-.2;a=ez((t-k)/.25);sit(c,180,y,1.25,t,2,look=.9*a,mouth="smile" if a else "flat",arm=(120,-40) if a else None);sit(c,540,y,1.25,t,0,me=1,look=0,brow=1.3,mouth="yuck");sit(c,900,y,1.25,t,3,look=-.9*a,mouth="smile" if a else "flat")
            L("19 NEW FRIENDS",540,400,124,t,k,YL)
        return day
    if i==4:
        pt(c,BG);k=w(2,"no")-.1;c.save();c.translate(540,860);c.rotate(.04*sin(t*3));rr(c,-190,-60,380,300,20,(.97,.97,1),10);line(c,[(150,240),(150,420)],8);rr(c,20,-20,170,470,6,(.99,.99,1),9);[line(c,[(26,y_),(184,y_)],4,(.75,.75,.82)) for y_ in(130,290)];ell(c,-190,90,60,150,(.93,.93,.97),10);ell(c,-190,90,22,56,hx("9a7a5a"),8);c.restore()
        TX.append(("X",540,960,2.1,t,k,0,0));L("NO TOILET PAPER",540,400,116,t,k,RED);return day
    if i==5:
        grad(c,[(0,hx("6f2f3a")),(1,hx("2f1a2c"))]);c.save();c.translate(540,850)
        for q in range(14):c.rotate(2*pi/14);c.new_path();c.move_to(0,0);c.line_to(-110,-1500);c.line_to(110,-1500);c.close_path();c.set_source_rgba(1,.8,.4,.10);c.fill()
        c.restore();q=bk(u/.4);stick(c,540,900+700*(1-min(q,1)),1.35*max(q,.2),.12*sin(t*2.4));k=w(2,"sponge")-.15;L("A SPONGE",540,340,150,t,k,YL);L("ON A STICK",540,490,130,t,w(2,"stick")-.2,OR);return [(540,850,1000,1.1)],.5
    if i in(6,7,8):
        pt(c,BG)
        if i==6:bench(c,(540,));water(c,t);sit(c,540,y,1.6,t,0,me=1,look=.9,mouth="yuck",brow=1.2,arm=(140,-30));stick(c,540+140*1.6,y-60,.75,.25+.08*sin(t*8));L("THE FAMOUS STORY",540,330,108,t,SH[6]+.05,CR,w(3,"wiped")-.15);L("1. WIPE",540,330,180,t,w(3,"wiped")-.15,YL)
        elif i==7:
            q=abs(sin(t*7));bucket(c,540,1130,1.7);c.save();c.rectangle(0,0,W,1138);c.clip();stick(c,540,960+120*q,1.15,.05,t);c.restore()
            for j in range(8):a=(t*1.7+j/8)%1;ell(c,540+(j-3.5)*85*(.5+a),1110-330*sin(pi*a),13,17,hx("a9dcef"),5)
            L("2. RINSE",540,330,180,t,SH[7]+.05,hx("9fdcf5"))
        else:
            bench(c,(180,540,900));water(c,t);p=sm(((t*.9)%1.0))
            for j,x in enumerate((180,540,900)):sit(c,x,y,1.25,t,(0,1,2)[j],me=0 if j<2 else 1,look=.9 if j<2 else -.9,mouth="smile" if j<2 else "o",brow=0 if j<2 else 1.3,arm=(104,-46) if j<2 else None)
            x=300+470*sm(u/1.1);stick(c,x,y-120-90*sin(pi*sm(u/1.1)),.7,.3*sin(t*4));L("3. PASS IT ON",540,330,142,t,SH[8]+.05,OR)
        return day
    if i==9:
        grad(c,[(0,hx("33222a")),(1,hx("7a5038"))]);k=w(4,"no")-.15;shadow(c,540,1260,480,50,.5);rr(c,190,560,700,660,14,hx("f1e2bd"),10)
        for y_ in(540,1220):rr(c,140,y_-36,800,72,34,hx("e0c890"),10)
        r=random.Random(6);[line(c,[(260,640+q*56),(260+r.randint(380,560),640+q*56)],12,hx("8a6a4a")) for q in range(10)]
        if t>k:lx=540+250*sin(t*2.2);ly=880+150*sin(t*3.1);line(c,[(lx+80,ly+80),(lx+190,ly+190)],48);line(c,[(lx+80,ly+80),(lx+190,ly+190)],30,hx("7b5236"));ell(c,lx,ly,120,120,hx("bfe3f5"),0,.45);c.new_path();c.arc(lx,ly,120,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(*hx("d9a441"));c.set_line_width(18);c.stroke()
        L("THE TWIST",540,350,190,t,SH[9]+.05,YL,k);L("NO CLEAR PROOF",540,350,122,t,k,RED);return [(540,850,1000,1.1)],.5
    if i==10:
        pt(c,BG);water(c,t);q=sin(t*13)*90;rr(c,-60,1010,W+120,240,8,hx("e6dccb"),10);ell(c,540,1000,330,95,hx("f7f0e2"),10);ell(c,540,995,170,46,hx("33262a"),9);stick(c,540+q,830,1.2,pi+.35+.1*sin(t*13))
        for j in range(7):a=(t*1.4+j/7)%1;ell(c,540+(j-3)*120*(.6+.5*a),960-220*a,16+20*a,16+20*a,(1,1,1),5,1-a)
        L("TOILET BRUSH?",540,330,140,t,w(4,"brush")-.4,GR);return day
    if i in(11,12,13):
        if i==11:pt(c,BG);bench(c,(540,));water(c,t);sit(c,540,y,1.6,t,0,me=1,look=.8*sin(t*3),mouth="o",brow=1.2);L("SO... WITH WHAT?",540,330,122,t,SH[11]+.05,YL);return day
        if i==12:
            grad(c,[(0,hx("8fc4e8")),(1,hx("f3dcae"))],0,0,0,800);c.set_source_rgb(*hx("b98a55"));c.rectangle(-60,760,1200,1300);c.fill();line(c,[(-9,760),(1100,760)],9);poly(c,[(110,900),(970,900),(1060,1400),(20,1400)],hx("7a5230"),10);r=random.Random(9)
            [ell(c,60+r.random()*960,920+r.random()*900,8+r.random()*14,6+r.random()*8,hx("936a3d"),0) for _ in range(60)]
            shadow(c,250,1015,130,24,.4);body(c,250,790,1.15,t,hx("8a9a6b"),0,(120,60+22*sin(t*8)),hood=hx("d9c08a"),look=.8,mouth="smile",cap=True,beard=None,seed=3);ell(c,250,790-150,120,20,hx("d9c08a"),7);limb(c,[(250+138,860+25*sin(t*8)),(450,940+25*sin(t*8))],14,hx("7b5236"));poly(c,[(438,930+25*sin(t*8)),(500,950+25*sin(t*8)),(452,985+25*sin(t*8))],hx("9aa6b2"),7)
            for j,(x,y_,z) in enumerate(((560,1120,1.0),(790,1060,.8),(320,1250,.85),(780,1290,1.05))):
                q=ez((t-w(5,"small")+.2-j*.1)/.3);shard(c,x,y_,z*q,j+.1*sin(t*2+j),j+1) if q>0 else 0
            L("ROUND PIECES",540,330,140,t,w(5,"round")-.2,CR,w(5,"pottery")-.2);L("BROKEN POTTERY",540,330,122,t,w(5,"pottery")-.2,OR);return [(540,900,1500,.6)],.7
        grad(c,[(0,hx("6f2f3a")),(1,hx("2f1a2c"))]);k=bk(u/.3);shard(c,540,880,3.0*max(k,.1),.1*sin(t*3),3);L("YES. POTTERY.",540,380,150,t,SH[13]+.05,YL);L("ouch.",540,1290,130,t,w(5,"pottery",1),CR);return [(540,850,1000,1.1)],.5
    if i in(14,15,16):
        pt(c,BG);fl=i==16;k=w(6,"flames")-.1;q=ez((t-k)/.2) if fl else 0;hop=0
        if fl and t>k:hop=330*abs(sin(min((t-k)*2.1,9)*1.0))+60
        if q>0:[flame(c,540+z,y+60,(3.4+.9*sin(t*13+z))*q,t+z) for z in(-90,90,0)]
        bench(c,(180,540,900) if i!=15 else (180,900));water(c,t)
        if i==15:rr(c,440,y+75,200,160,60,hx("33262a"),10)
        sit(c,180,y,1.25,t,4,look=.8 if i>14 else 0,mouth="o" if i>14 else "flat");sit(c,900,y,1.25,t,1,look=-.8 if i>14 else 0,mouth="o" if i>14 else "flat")
        sit(c,540,y,1.25,t,0,me=1,look=0 if i<16 else .3*sin(t*20),mouth="smile" if i==14 else "o",brow=0 if i==14 else 1.3,hop=hop if fl else (130*ez(u/.2) if i==15 else 0),eye=1 if i>14 else .5)
        if i==15:z=bk(u/.3);rat(c,520,y+30+150*(1-min(z,1)),1.6,t,1,"77727f")
        if fl and t>k:[flame(c,540+z,y+50,(1.7+.4*sin(t*15+z))*q,t+z) for z in(-60,60)]
        L("DON'T STAY LONG",540,350,112,t,SH[14]+.05,YL,99) if i==14 else 0;L("RATS!",540,330,220,t,w(6,"rats")-.05,RED) if i==15 else 0;L("FIRE!",540,300,240,t,k,OR) if fl else 0
        return ([(540,900,900,.9)],.55) if fl else day
    b=i==18;grad(c,[(0,hx("7a3440")),(1,hx("51263a"))],0,0,0,768);stick(c,540,530,1.0,.35+.12*sin(t*3));c.save();c.rectangle(-60,768,1200,1400);c.clip();grad(c,[(0,hx("2f5a6b")),(1,hx("1c3444"))],0,768,0,1920)
    if b:shard(c,540,1130,2.1*bk((t-SH[18])/.3),.15*sin(t*3),3)
    else:body(c,540,1130,1.25,t,TUN,0,(100,-20),hood=HOOD,beard=HB,look=0,mouth="yuck",brow=1.2,seed=1)
    c.restore();line(c,[(-60,768),(1140,768)],18);L("SPONGE?",540,235,150,t,w(7,"sponge")-.15,YL);L("POT?",540,890,150,t,SH[18]+.1,OR);return [(540,800,1500,.7)],.6
if __name__=="__main__":main(scene,SH)
