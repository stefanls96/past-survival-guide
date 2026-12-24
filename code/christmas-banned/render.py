import sys;sys.path.insert(0,"..")
from eng import *
import eng
TXT=["Merry Christmas! You are now breaking the law.","It is 1647, in England. Parliament has cancelled Christmas. Today is a normal working day.","Shops must stay open. And your holly and ivy? Not allowed.","In Canterbury, one shopkeeper closes anyway. So the mayor tries to lock him in the stocks.","Bad idea. A crowd gathers. Then somebody brings out a football, and the town goes wild.","Shop windows get smashed. The mayor gets knocked down. And holly goes up all over town.","Christmas stayed banned for years. But most people never really stopped.","So, be honest. Would you keep your shop open? Or play football?"]
setup(TXT);HG=hx("3f8f4f")
def leaf(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(0,0)
    for a,b,d,e in((14,-26,34,-22),(46,-34,66,-22),(80,-26,104,0),(80,26,66,22),(46,34,34,22),(14,26,0,0)):c.curve_to(a,b*.6,a+6,b,d,e)
    c.close_path();fs(c,HG,7);line(c,[(10,0),(84,0)],4,hx("2c6b3a"));c.restore()
def holly(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);leaf(c,0,0,1,-.35);leaf(c,0,0,1,pi+.35);leaf(c,0,0,.9,pi/2)
    for a,b in((-14,0),(16,2),(0,-20)):ell(c,a,b,17,17,RED,6);ell(c,a-5,b-5,4,4,(1,1,1),0,.8)
    c.restore()
def hat(c,x,y,s,col="2b2833"):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-58,-48),(-44,-168),(44,-168),(58,-48)],hx(col),8);line(c,[(-54,-72),(54,-72)],20,hx("c9a04a"));ell(c,0,-46,112,20,hx(col),8);c.restore()
def mayor(c,x,y,s,t,arm=(100,60),mouth="flat",look=0,brow=-1,fl=1):
    c.save();c.translate(x,y);c.scale(fl,1);shadow(c,0,222*s,140*s,24*s,.4);body(c,0,0,s,t,hx("3a3644"),0,arm,seed=2,hood=hx("8d8a94"),beard=hx("8d8a94"),mouth=mouth,look=look,cap=True,brow=brow);hat(c,0,-88*s,s)
    c.save();c.scale(s,s);poly(c,[(-56,-34),(56,-34),(40,14),(0,2),(-40,14)],(.96,.95,.9),6);c.new_path();c.arc(0,10,44,.1*pi,.9*pi);c.set_source_rgb(*INK);c.set_line_width(16);c.stroke_preserve();c.set_source_rgb(*hx("f2c14e"));c.set_line_width(8);c.stroke();ell(c,0,60,16,16,hx("f2c14e"),6);c.restore();c.restore()
def folk(c,x,y,s,t,j,arm=None,mouth="smile",walk=0,look=0):
    C_=[("7f5a8a","5b3f66"),("4f7a5c","365a42"),("b0703a","7a4a24"),("4a6a96","30486c"),("a34a4a","6f2f33")][j%5];shadow(c,x,y+222*s,120*s,22*s,.35)
    body(c,x,y,s,t,hx(C_[0]),walk,arm,seed=j,hood=hx(C_[1]),beard=[None,HB,hx("2f2624"),None,hx("b0703a")][j%5],mouth=mouth,look=look,cap=j%2==0)
def ball(c,x,y,r,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);ell(c,0,0,r,r,hx("b8793f"),9);ell(c,-r*.3,-r*.35,r*.3,r*.2,(1,1,1),0,.25)
    for q in(-1,1):c.new_path();c.arc(q*r*1.25,0,r,pi*.70 if q>0 else -pi*.30,pi*1.30 if q>0 else pi*.30);c.set_source_rgb(*hx("6b3f1f"));c.set_line_width(r*.08);c.stroke()
    for q in(-1,0,1):line(c,[(-r*.12,q*r*.22),(r*.12,q*r*.22)],r*.08,hx("f1e2bd"))
    c.restore()
def tim(c,x,w,top,fl,wall,seed):
    r=random.Random(seed);rr(c,x,top,w,fl-top,4,hx(wall),9);B=hx("4b3029")
    for q in(0,1/3,2/3,1):line(c,[(x+8+q*(w-16),top),(x+8+q*(w-16),fl)],18,B)
    for y in(top+10,top+(fl-top)*.42,top+(fl-top)*.5):line(c,[(x+4,y),(x+w-4,y)],18,B)
    for q in(0,2):line(c,[(x+w*q/3+10,top+(fl-top)*.42),(x+w*(q+1)/3-10,top+16)],13,B)
    rr(c,x+w/3+24,top+(fl-top)*.12,w/3-48,(fl-top)*.2,6,hx("ffcf70") if r.random()<.7 else hx("3a4266"),8);line(c,[(x+w/2,top+(fl-top)*.12),(x+w/2,top+(fl-top)*.32)],7)
    poly(c,[(x-34,top+14),(x+w/2,top-w*.52),(x+w+34,top+14)],hx("6b4a3c"),9);poly(c,[(x-44,top+14),(x+w/2,top-w*.60),(x+w+44,top+14),(x+w*.8,top-w*.11),(x+w/2,top-w*.38),(x+w*.2,top-w*.11)],(.93,.96,1),7)
def mk_town(sky):
    s,c=surf();grad(c,[(0,hx(sky[0])),(.62,hx(sky[1]))]);r=random.Random(3)
    for q in range(6):house(c,q*230-20,880,1.0,q%2)
    tim(c,-120,420,560,1130,"e8d8b8",1);tim(c,390,330,640,1130,"d9b98f",2);tim(c,800,420,540,1130,"e6cfa8",4)
    grad(c,[(0,hx("eef3fb")),(1,hx("a9b7d6"))],0,1120,0,1920,(-60,1125,1200,900));line(c,[(-20,1125),(1100,1125)],9)
    for _ in range(60):x,y=r.random()*W,1160+r.random()*740;c.set_source_rgba(.6,.68,.85,.5);c.save();c.translate(x,y);c.scale(50+r.random()*60,7);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
    s.flush();return s
TOWN=mk_town(("6f86bd","f3c9a0"));NIGHT=mk_town(("10142f","3c4478"));ROOM=mk_room(1130,(650,330,240,280),2)
def shop(c,t,closed=0,win=1,sign=1):
    rr(c,120,430,840,720,8,hx("e8d8b8"),10);[line(c,[(x,440),(x,1145)],22,hx("4b3029")) for x in(132,540,948)];rr(c,90,400,900,60,8,hx("5b3a2c"),9);poly(c,[(80,405),(540,170),(1000,405)],hx("6b4a3c"),10);poly(c,[(60,410),(540,140),(1020,410),(900,372),(540,215),(190,372)],(.94,.97,1),8)
    rr(c,600,690,290,460,8,hx("7b4a30"),10);ell(c,650,930,15,15,hx("f2c14e"),6);[line(c,[(x,700),(x,1140)],6,hx("5b3524")) for x in(690,790)]
    rr(c,180,660,320,300,8,hx("ffd680") if not closed else hx("3a3148"),11)
    if closed:
        for q in(0,1):rr(c,180+q*160,660,160,300,4,hx("6b8a5a"),9);[line(c,[(195+q*160,y),(325+q*160,y)],8,hx("4c6640")) for y in range(690,950,34)]
    else:
        line(c,[(340,665),(340,955)],10,hx("4b3029"))
        for x,y,k in((225,905,"b0703a"),(290,915,"d9a45a"),(400,905,"c98a4a"),(460,915,"b0703a")):ell(c,x,y,40,28,hx(k),7)
    rr(c,150,960,380,40,6,hx("7b5236"),9)
    if sign:s="CLOSED" if closed else "OPEN";line(c,[(745,560),(745,600)],7);rr(c,620,500,250,110,14,RED if closed else hx("4f9a5a"),9);txt(c,s,745,555,66,(1,1,1))
def stocks(c,x,y,s,occ,t):
    c.save();c.translate(x,y);c.scale(s,s);[rr(c,q-22,-150,44,400,8,hx("6b4532"),9) for q in(-230,230)];rr(c,-250,-90,500,80,10,hx("9a6b46"),9);rr(c,-250,-10,500,80,10,hx("8a5d3d"),9);[ell(c,q,-10,r,r,hx("2a1c18"),7) for q,r in((0,52),(-140,26),(140,26))];c.restore()
def cross(c,x,y,s,k):
    if k>0:
        k=bk(k);c.save();c.translate(x,y);c.scale(s*k,s*k)
        for w_,col in((52,INK),(32,RED)):line(c,[(-120,-120),(120,120)],w_,col);line(c,[(120,-120),(-120,120)],w_,col)
        c.restore()
X=lambda t,t0:cl((t-t0)/.3)
SH=[0,M[1]["s"]-.12,w(1,"parliament")-.12,w(1,"today")-.12,M[2]["s"]-.12,M[3]["s"]-.12,w(3,"so")-.12,M[4]["s"]-.12,w(4,"then")-.12,w(4,"town",0)-.3,M[5]["s"]-.12,w(5,"the")-.12,w(5,"and")-.1,M[6]["s"]-.12,M[7]["s"]-.12,w(7,"or")-.1]
def scene(c,i,t):
    u=t-SH[i];day=[(540,700,1500,.75)],.62
    if i==0:
        pt(c,ROOM);k=w(0,"you")-.15;a=ez((t-k)/.25)
        c.new_path();c.move_to(90,560)
        for q in range(5):holly(c,190+q*180,610+40*sin(q*pi/4),.62,.3*sin(q))
        shadow(c,420,1275,430,34);hero_=dict(hood=HOOD,beard=HB);body(c,330,1000,1.5,t,TUN,0,(100,-60+16*sin(t*9)) if a<.5 else (92,60),seed=1,**hero_,look=.2 if a<.5 else 1,mouth="smile" if a<.5 else "o",brow=a*1.3)
        if a<.5:hx0,hy=330+150,1000-90+24*sin(t*9);rr(c,hx0-30,hy-70,64,74,10,hx("9a6b46"),8);ell(c,hx0+2,hy-72,34,14,(1,.97,.88),6)
        rr(c,60,1190,560,46,10,hx("8a5d3d"),9);[rr(c,x,1230,40,170,6,hx("6b4532"),8) for x in(100,540)];ell(c,250,1170,110,26,hx("d8dde6"),7);c.new_path();c.arc(250,1165,82,pi,0);c.close_path();fs(c,hx("6b3a2a"),8);holly(c,250,1080,.38);candle(c,500,1145,t,.9)
        if a>0:mayor(c,830+420*(1-a),1000,1.5,t,(130,-20),"talk",.7,-1,-1)
        if t<k:TX.append(("MERRY CHRISTMAS!",540,400,102*(1+.03*sin(t*9)),t,-1,YL,0))
        else:L("ILLEGAL!",540,400,200,t,k+.05,RED,rot=-.08)
        return [(500,1080,950,1.2)],.42
    if i in(1,2,3):
        pt(c,TOWN)
        if i<3:
            folk(c,120,1130,1.05,t,0,look=.8,mouth="flat" if i==1 else "o");folk(c,960,1130,1.05,t,3,look=-.8,mouth="flat" if i==1 else "o");rr(c,330,1240,420,120,10,hx("8a5d3d"),10)
            mayor(c,540,960,1.4,t,(96,-20),"talk",0,-1);rr(c,600,900,150,190,8,hx("f1e2bd"),8);[line(c,[(622,930+q*30),(728,930+q*30)],6,hx("8a6a4a")) for q in range(5)]
            if i==1:L("ENGLAND, 1647",540,360,128,t,w(1,"1647")-.15,YL)
            else:
                L("CHRISTMAS",540,360,170,t,w(1,"parliament"),YL);k=w(1,"cancelled")-.1
                if t>k:q=ez((t-k)/.25);TX.append(("LINE",120,360,120+840*q,t,0,RED,0));L("CANCELLED",540,530,130,t,k+.2,RED)
        else:
            for j,x in enumerate((180,540,900)):folk(c,x-60+u*40,1080+(j%2)*60,1.2,t,j+1,mouth="yuck",walk=1);bx=x-60+u*40;ell(c,bx+70,1165+(j%2)*60,82,70,hx("c9a878"),8);line(c,[(bx+50,1100+(j%2)*60),(bx+90,1100+(j%2)*60)],14,hx("6b4a2f"))
            L("JUST A NORMAL",540,340,110,t,w(1,"today"),CR);L("WORKING DAY",540,480,136,t,w(1,"normal")-.1,OR)
        TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i==4:
        pt(c,TOWN);shop(c,t);k=w(2,"holly")-.15;q=ez((t-k)/.3)
        if q>0:holly(c,745,810,1.35*q);[holly(c,x,470,.6*q,.2) for x in(200,370,540,710,880)]
        folk(c,330,1180,1.05,t,2,look=.8 if q>0 else 0,mouth="flat" if t<w(2,"not") else "o");L("SHOPS OPEN",540,290,130,t,w(2,"shops")-.05,GR,k);L("HOLLY?",540,290,150,t,k,YL)
        TX.append(("X",745,810,1.25,t,w(2,"not")-.1,0,0));TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i in(5,6):
        pt(c,TOWN);shop(c,t,closed=t>w(3,"closes")-.1)
        if i==5:folk(c,540,1130,1.3,t,2,arm=(96,-60) if t>w(3,"closes")-.1 else None,mouth="smile",look=-.2);L("CANTERBURY",540,290,130,t,w(3,"canterbury")-.1,YL,w(3,"closes")-.1);L("NOPE.",540,290,190,t,w(3,"closes")-.05,OR)
        else:
            mayor(c,860-60*ez(u),1100,1.4,t,(130,-10),"talk",.7,-1,-1);k=w(3,"stocks")-.35;q=ez((t-k)/.3);folk(c,290,1080,1.25,t,2,mouth="o" if q>0 else "flat",look=.9)
            if q>0:stocks(c,310,1290-300*(1-q),1.0,0,t)
            L("THE MAYOR",540,290,130,t,w(3,"mayor")-.1,CR,k);L("STOCKS!",540,290,170,t,k+.1,RED)
        TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i in(7,8,9):
        pt(c,TOWN);wild=i==9
        n=0 if t<w(4,"crowd")-.1 else 9
        for j in range(n):
            q=ez((t-w(4,"crowd")+.1-j*.06)/.3);x=90+(j%5)*225+(110 if j>4 else 0);y=(960 if j<5 else 1130)
            jump=abs(sin(t*8+j))*70 if wild else 0;folk(c,x,y+500*(1-q)-jump,1.05,t,j,arm=(96,-80+20*sin(t*12+j)) if i>7 else None,mouth="smile" if i>7 else "flat",look=0)
        if i==7:
            mayor(c,540,1190,1.35,t,(100,60),"o" if n else "flat",sin(t*5) if n else 0,1.2 if n else -1);L("BAD IDEA",540,330,180,t,SH[7]+.05,RED,w(4,"crowd")-.1);L("UH OH.",540,330,180,t,w(4,"crowd"),OR)
        elif i==8:
            k=w(4,"football")-.35;q=ez((t-k)/.35)
            if q>0:ball(c,540,830,250*q,t*2)
            L("FOOTBALL!",540,380,180,t,w(4,"football")-.1,YL)
        else:
            q=(t*1.1)%1;bx=540+430*sin(t*2.7);ball(c,bx,620+480*abs(sin(t*4.2+1)),95,t*7);L("TOWN GOES WILD",540,330,120,t,SH[9]+.05,YL)
        TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i==10:
        pt(c,TOWN);shop(c,t,sign=0);k=w(5,"smashed")-.2;q=cl((t-k)/.22);h=ez((t-k-.22)/.8)
        if q>=1:
            r=random.Random(2);poly(c,[(340+(130+60*(j%2))*math.cos(j*pi/7),810+(110+50*(j%2))*sin(j*pi/7)) for j in range(14)],hx("2a2036"),8)
            for j in range(22):
                a=r.random()*2*pi;d=(120+520*r.random())*h;x=340+d*math.cos(a);y=810+d*sin(a)+500*h*h;z=20+r.random()*34;c.save();c.translate(x,y);c.rotate(a+t*6);poly(c,[(0,-z),(z*.7,z*.6),(-z*.6,z*.4)],hx("cfe8ff"),5);c.restore()
        ball(c,980-640*q if q<1 else 340+260*h,1250-440*q-200*sin(pi*q) if q<1 else 810+520*h*h-200*h,78,t*9);L("SMASH!",600,400,210,t,k+.2,RED,rot=-.1);TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i==11:
        pt(c,TOWN);k=w(5,"knocked")-.1;q=ez((t-k)/.45)
        for j in range(4):folk(c,120+j*280,960,1.0,t,j,mouth="o" if q else "smile",look=0,arm=(96,-70))
        c.save();c.translate(540+190*q,1290);c.rotate(-1.45*q);c.translate(0,-260);mayor(c,0,0,1.35,t,(120,-60) if q>0 else (100,60),"o" if q>0 else "talk",0,1.3 if q>0 else -1);c.restore()
        if q>.6:[txt(c,"*",430+90*math.cos(t*5+j*2.1),1090+34*sin(t*5+j*2.1),100,YL) for j in range(3)]
        ball(c,540+560*q if q else 1100-520*cl((k-t)*-1),900+200*q,85,t*8) if q>0 else 0;L("BONK",540,380,230,t,k+.05,YL,rot=.07);TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i==12:
        pt(c,TOWN);r=random.Random(5)
        for j in range(16):
            q=ez((u-j*.05)/.35);x=80+(j%4)*305+(60 if (j//4)%2 else 0);y=560+(j//4)*175;holly(c,x,y-700*(1-q),.85+.3*r.random(),r.random()*1.2-.6)
        for j in range(3):folk(c,190+j*350,1150,1.1,t,j+1,arm=(96,-80+14*sin(t*9+j)),mouth="smile")
        L("HOLLY EVERYWHERE",540,360,100,t,w(5,"holly")-.1,GR);TX.append(("SNOW",0,0,0,t,0,0,0));return day
    if i==13:
        pt(c,NIGHT);k=w(6,"most")-.15;rr(c,120,560,840,600,10,hx("5a4a52"),10);rr(c,190,630,700,440,10,hx("ffce78"),14);c.save();c.rectangle(197,637,686,426);c.clip()
        op=ez((t-k)/.5);rr(c,240,960,600,40,8,hx("8a5d3d"),8)
        for j,x in enumerate((300,460,620,780)):body(c,x,900+8*sin(t*6+j),.95,t,hx(("7f5a8a","4f7a5c","b0703a","a34a4a")[j]),0,(84,-50+12*sin(t*7+j)),seed=j,hood=hx(("5b3f66","365a42","7a4a24","6f2f33")[j]),mouth="smile",beard=HB if j%2 else None,cap=j%2==0,look=0)
        rr(c,230,985,620,90,8,hx("9a6b46"),8);ell(c,540,975,70,40,hx("6b3a2a"),7);holly(c,540,925,.3)
        for q in(0,1):rr(c,190+q*(350+350*op)-q*0-(1-q)*350*op,630,350,440,4,hx("6b8a5a"),9)
        c.restore();line(c,[(540,632),(540,1068)],12,hx("4b3029")) if op<.05 else 0;snow(c,t,.8);L("BANNED FOR YEARS",540,400,116,t,w(6,"banned")-.1,RED,k);L("STILL PARTYING",540,400,130,t,k+.1,YL);return [(540,850,800,1.0)],.5
    b=i==15
    c.save();c.rectangle(0,0,W,768);c.clip();c.translate(0,-150);pt(c,TOWN);shop(c,t);folk(c,330,1080,1.0,t,2,mouth="flat",look=.3);c.restore()
    c.save();c.rectangle(0,768,W,H);c.clip();c.translate(0,140);pt(c,TOWN)
    if b:
        for j in range(4):folk(c,130+j*275,980-abs(sin(t*8+j))*50,1.0,t,j,arm=(96,-80),mouth="smile")
        ball(c,540+360*sin(t*3),820+170*abs(sin(t*5)),75,t*7)
    else:body(c,540,960,1.3,t,TUN,0,(90,60),hood=HOOD,beard=HB,look=.6*sin(t*2),mouth="flat",brow=1,seed=1)
    c.restore();line(c,[(0,768),(W,768)],18);L("OPEN SHOP?",540,600,130,t,-1 if b else w(7,"keep")-.1,YL)
    if b:L("FOOTBALL?",540,1340,130,t,SH[15]+.1,OR)
    TX.append(("SNOW",0,0,0,t,0,0,0));return day
eng.X_=cross
if __name__=="__main__":main(scene,SH)
