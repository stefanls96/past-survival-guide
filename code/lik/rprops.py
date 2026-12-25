from glumci import *
import cairocffi as C
SY=1075;RW=hx("b54a3a");MB=hx("f2eada")
def wall(c):
    grad(c,[(0,"f2dfba"),(1,"e2bd8c")],(-100,-100,1300,800));q=random.Random(4);[soft(c,q.random()*1200-60,q.random()*640,120,80,q.choice([hx("d2a878"),hx("fbeccc")]),.4) for _ in range(20)]
    for x in(60,400,740):                               # painted panels
        c.rectangle(x,250,280,300);c.set_source_rgb(*hx("c8604a"));c.fill();soft(c,x+60,480,160,160,hx("8a3428"),.6);c.rectangle(x+18,268,244,264);c.set_source_rgb(*hx("e8c070"));c.set_line_width(7);c.stroke()
    for k,x in enumerate((200,540,880)):
        if k==1:                                        # a bird
            path(c,[(480,430),(500,370,560,360,586,394),(620,392,600,410,590,414),(576,452,520,462,480,430)]);c.close_path();c.set_source_rgb(*hx("f6ead0"));c.fill();tap(c,[(480,430),(450,452),(430,448)],14,hx("f6ead0"));tap(c,[(520,440),(516,486)],5,hx("e8c070"),1,1,1);tap(c,[(546,444),(546,486)],5,hx("e8c070"),1,1,1)
        else:                                           # an amphora with leaves
            path(c,[(x-20,340),(x+20,340),(x+16,362),(x+56,380,x+44,440,x+14,470),(x-14,470),(x-44,440,x-56,380,x-16,362)]);c.close_path();c.set_source_rgb(*hx("f0d8a8"));c.fill();[tap(c,[(x,342),(x+d*30,316),(x+d*54,322)],9,hx("8fae62")) for d in(-1.3,-.7,.7,1.3)]
    for x in(20,370,710,1050):c.rectangle(x-22,190,44,900);c.set_source_rgb(*hx("f0e2c6"));c.fill();soft(c,x+14,640,22,460,hx("b8946c"),.7);c.rectangle(x-36,170,72,34);c.set_source_rgb(*hx("e2c89c"));c.fill()
    c.rectangle(-100,600,1300,700);c.set_source_rgb(*RW);c.fill();[soft(c,q.random()*1200-60,620+q.random()*420,130,80,q.choice([hx("8a3228"),hx("d06a50")]),.4) for _ in range(20)]
    for y,wd,cc in((600,18,"e0b050"),(584,6,"7a3428"),(616,6,"7a3428")):tap(c,[(-100,y),(540,y+3),(1200,y)],wd,hx(cc),1,1,1)
    c.rectangle(-100,60,1300,110);c.set_source_rgb(*hx("d8a878"));c.fill();[tap(c,[(-100,y),(540,y+3),(1200,y)],8,hx("9a6a48"),1,1,1) for y in(60,170)];[tap(c,[(x,90),(x+30,140),(x+60,90)],9,RW,1,1,1) for x in range(-90,1200,60)]
    floor(c,1290,hx("c9b594"),tiles=1)
def bench(c,n=5):
    c.rectangle(-100,SY+30,1300,200);c.set_source_rgb(*hx("e2d6c0"));c.fill();[soft(c,x,SY+180,160,70,hx("b0a088"),.6) for x in range(0,1200,240)];c.rectangle(-100,SY-12,1300,52);c.set_source_rgb(*MB);c.fill();tap(c,[(-100,SY+42),(540,SY+45),(1200,SY+42)],9,hx("9a8a74"),1,1,1);tap(c,[(-100,SY-12),(540,SY-9),(1200,SY-12)],7,hx("9a8a74"),1,1,1)
    q=random.Random(2);[tap(c,[(x:=q.random()*1200-50,SY-4),(x+30,SY+12),(x+60+q.random()*40,SY+30)],4,hx("bcae98"),.8) for _ in range(16)]
    c.rectangle(-100,1312,1300,74);c.set_source_rgb(*hx("8a7a66"));c.fill();c.rectangle(-100,1322,1300,54);c.set_source_rgb(*hx("5a9cc0"));c.fill()
def hole(c,x,s=1):obj(c,lambda:(path(c,[(x-34*s,SY+236),(x-34*s,SY+120),(x-34*s,SY+74,x+34*s,SY+74,x+34*s,SY+120),(x+34*s,SY+236)]),c.close_path()),hx("33262a"),hx("5a4a3c"),4)
def rays(c,a="7a3440",b="33182c",y=850,t=0):
    grad(c,[(0,a),(1,b)],(-120,-160,1320,2240));c.save();c.translate(540,y);c.rotate(t*.12)
    for q in range(14):c.rotate(2*pi/14);fillp(c,[(0,0),(-120,-1500),(120,-1500)],(1,.82,.45),.11)
    c.restore();soft(c,540,y,620,620,(1,.84,.5),.35)
def paperbg(a,b):return lambda c:(grad(c,[(0,a),(1,b)],(-100,-100,1300,2200)),[soft(c,random.Random(q).random()*1200,random.Random(q+50).random()*2000,260,200,hx(b),.35) for q in range(16)])
def water(c,t):
    for q in range(9):x=(q*170+t*150)%1360-140;tap(c,[(x,1338+(q%2)*18),(x+36,1334+(q%2)*18),(x+78,1338+(q%2)*18)],6,hx("d4f0ff"),.9)
def sponge(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);L=4.4/s**.5
    obj(c,lambda:c.rectangle(-13,-20,26,430),hx("b98550"),hx("4a2c18"),L,lambda:(soft(c,14,200,12,260,hx("7a5230"),.9),tap(c,[(-5,20),(-3,200),(-6,390)],3,hx("7a5230"),.7)))
    P=[(92*(1+.07*(-1)**i)*cos(i/18*2*pi),-80+106*(1+.07*(-1)**i)*sin(i/18*2*pi)) for i in range(18)];r_=random.Random(3)
    def sh():
        soft(c,50,-10,90,90,hx("b88428"),.95);soft(c,-36,-126,46,40,(1,.98,.80),.95)
        for _ in range(26):a=r_.random()*6.3;d=r_.random()**.5*.86;soft(c,92*d*cos(a),-80+104*d*sin(a),7+r_.random()*10,6+r_.random()*8,hx("a87420"),1)
    obj(c,lambda:smooth(c,P),hx("f4cd66"),hx("6a4a14"),L,sh);c.restore()
def crep(c,x,y,s,rot,seed=1):
    if s<=0:return
    r_=random.Random(seed);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);P=[((90+r_.randint(-13,13))*cos(i/11*2*pi),(84+r_.randint(-13,13))*sin(i/11*2*pi)) for i in range(11)];L=4.6/s**.5
    obj(c,lambda:(path(c,[(a+9,b+17) for a,b in P]),c.close_path()),hx("94502c"),hx("42200f"),L);obj(c,lambda:(path(c,P),c.close_path()),hx("d67e48"),hx("42200f"),L,lambda:(soft(c,40,50,100,70,hx("9a4e28"),.8),soft(c,-36,-40,44,30,hx("fcc898"),.9),c.new_path(),c.arc(-30,60,90,-1.5,-.35),c.set_source_rgb(*hx("33242c")),c.set_line_width(13),c.stroke(),c.new_path(),c.arc(-30,60,120,-1.4,-.45),c.set_line_width(5),c.stroke()));c.restore()
def bucket(c,x,y,s=1,front=1):
    c.save();c.translate(x,y);c.scale(s,s);k=hx("c07848");ln=hx("4a2212")
    if not front:obj(c,lambda:E(c,0,0,100,30),hx("7a4426"),ln,4)
    else:
        obj(c,lambda:(path(c,[(-100,0),(-60,30,60,30,100,0),(94,80,84,150,72,190),(30,204,-30,204,-72,190),(-84,150,-94,80,-100,0)]),c.close_path()),k,ln,4,lambda:(soft(c,-90,110,70,130,hx("7a4020"),.9),soft(c,60,60,26,60,hx("f0b080"),.7),tap(c,[(-96,70),(0,96),(94,70)],13,hx("7a3c22"),1,1,1)))
    c.restore()
def blob(c,x,y,r_,a=.95):c.new_path();E(c,x,y,r_,r_);c.set_source_rgba(.70,.90,.98,a*.55);c.fill_preserve();c.set_source_rgba(.25,.45,.62,a);c.set_line_width(3.4);c.stroke();soft(c,x-r_*.3,y-r_*.3,r_*.5,r_*.4,(1,1,1),a)
def rat(c,x,y,s,t,fl=1):
    c.save();c.translate(x,y);c.scale(s*fl,s);k=hx("8a8290");dk=hx("4c4456");ln=hx("2c2430");L=4/s**.5
    tap(c,[(-100,30),(-170,40),(-200,-6+10*sin(t*7)),(-244,-10+22*sin(t*7))],19,ln,1,1,0);tap(c,[(-100,30),(-170,40),(-200,-6+10*sin(t*7)),(-240,-10+21*sin(t*7))],11,hx("e4a49c"),1,1,0)
    obj(c,lambda:(path(c,[(-125,52),(-152,-70,-30,-112,46,-62),(104,-46,146,-4,162,24),(140,54,60,60,-125,52)]),c.close_path()),k,ln,L,lambda:(soft(c,-90,46,120,60,dk,.85),soft(c,0,-60,60,24,hx("bcb4c0"),.8),[tap(c,[(-90+q*28,-20+(q%2)*24),(-98+q*28,-2+(q%2)*24)],4,dk,.7) for q in range(6)]))
    for a,b in((-4,-62),(34,-66)):obj(c,lambda:E(c,a,b,28,33),k,ln,L,lambda:soft(c,a+2,b+4,20,24,hx("eaa8a0"),1))
    c.new_path();E(c,82,-22,14,16);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ln);c.set_line_width(3);c.stroke();c.new_path();E(c,86,-20,8,10);c.set_source_rgb(*ln);c.fill();c.new_path();c.arc(89,-24,3,0,2*pi);c.set_source_rgb(1,1,1);c.fill()
    obj(c,lambda:E(c,162,20+2*sin(t*12),11,9),hx("ec9490"),ln,L*.8);[tap(c,[(140,26+j*7),(166,20+j*13),(196,12+j*17+3*sin(t*12))],3,ln,.8) for j in(0,1,2)];tap(c,[(120,42),(136,46),(148,38)],4,ln);[obj(c,lambda:E(c,z,56,20,8),hx("e4a49c"),ln,L*.8) for z in(-74,44)];c.restore()
def dig(c):
    grad(c,[(0,"8fc2e6"),(.7,"f4e2b8"),(1,"f4e2b8")],(-100,-100,1300,900));[cloud(c,x,y,s) for x,y,s in((220,480,260),(860,430,300))];fillp(c,[(-100,770),(160,660),(420,720),(700,640),(960,700),(1200,650),(1200,900),(-100,900)],hx("c8a878"))
    for x,h in((720,190),(800,150),(880,210),(960,120)):c.rectangle(x,760-h,34,h+20);c.set_source_rgb(*hx("eadcc0"));c.fill();c.rectangle(x-8,760-h-12,50,16);c.fill();soft(c,x+26,760-h/2,14,h*.6,hx("a88c68"),.8)
    c.rectangle(692,540,200,22);c.set_source_rgb(*hx("eadcc0"));c.fill();grad(c,[(0,"d0a068"),(1,"8c6238")],(-100,762,1300,1300));fillp(c,[(90,930),(990,930),(1120,1440),(-40,1440)],hx("7c5230"));fillp(c,[(90,930),(990,930),(1002,972),(78,972)],hx("5a3820"));q=random.Random(9);[soft(c,q.random()*1200-60,800+q.random()*1100,50,20,q.choice([hx("a47848"),hx("6a4626"),hx("e0b880")]),.6) for _ in range(90)];[tap(c,[(60+k*100,924),(110+k*100,928),(160+k*100,924)],5,hx("f4ead0"),1,1,1) for k in range(10)]
