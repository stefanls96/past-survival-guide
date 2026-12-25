from lik import *
WL=[hx("ead9b6"),hx("dcbf96"),hx("e6d0aa"),hx("d9b48c")];TB=hx("6a4634");RF=hx("80584a");SNW=hx("f4f7ff");SNS=hx("b4c2e0")
def tudor(c,x,w,top,fl,wall,seed,lit=.7,night=0):
    q=random.Random(seed);c.rectangle(x,top,w,fl-top);c.set_source_rgb(*wall);c.fill();soft(c,x+w*.1,(top+fl)/2,w*.4,(fl-top)*.7,shc(wall,.5),.6);[soft(c,x+q.random()*w,top+q.random()*(fl-top),70,90,q.choice([lic(wall,.5),shc(wall,.3)]),.4) for _ in range(6)]
    m=top+(fl-top)*.44
    for k in range(4):a=x+k*w/3;tap(c,[(a,top),(a+2,m),(a-1,fl)],20,TB,1,1,1)
    for yy_ in(top+8,m,m+36,fl-6):tap(c,[(x-6,yy_),(x+w/2,yy_+3),(x+w+6,yy_)],18,TB,1,1,1)
    for k in(0,2):tap(c,[(x+k*w/3+8,m),(x+(k+1)*w/3-8,top+14)],13,TB,1,1,1);tap(c,[(x+(k+1)*w/3-8,m),(x+k*w/3+8,top+14)],13,TB,1,1,1)
    for a,b in((x+w/3+22,top+34),(x+20,m+60),(x+2*w/3+20,m+60)):
        ww,hh=w/3-44,(m-top)-64 if b<m else (fl-m)*.42
        if ww<20:continue
        g=q.random()<lit;c.rectangle(a,b,ww,hh);c.set_source_rgb(*hx("ffd27a" if g else "4a567e"));c.fill();soft(c,a+ww/2,b+hh*.7,ww*.6,hh*.5,hx("ffeeb8") if g else hx("7a8ab4"),.8);[tap(c,[(a+ww*k/3,b),(a+ww*k/3,b+hh)],5,TB,1,1,1) for k in(1,2)];tap(c,[(a,b+hh*.5),(a+ww,b+hh*.5)],5,TB,1,1,1);c.rectangle(a-4,b-4,ww+8,hh+8);c.set_source_rgb(*TB);c.set_line_width(8);c.stroke()
    fillp(c,[(x-40,top+16),(x+w/2,top-w*.60),(x+w+40,top+16)],RF);[tap(c,[(x+w/2-(w/2+36)*k,top+12-(1-k)*w*.6),(x+w/2,top-w*.55*(1-k)+4),(x+w/2+(w/2+36)*k,top+12-(1-k)*w*.6)],6,shc(RF,.6),.0) for k in(.4,.7)]
    fillp(c,[(x-52,top+20),(x-30,top-26),(x+w/2,top-w*.70),(x+w+30,top-26),(x+w+52,top+20),(x+w+20,top+2),(x+w*.82,top-w*.14),(x+w*.66,top-w*.30),(x+w/2,top-w*.47),(x+w*.33,top-w*.30),(x+w*.2,top-w*.13),(x-16,top+4)],SNW);tap(c,[(x-30,top+8),(x+w*.2,top-w*.15),(x+w/2,top-w*.485),(x+w*.8,top-w*.15),(x+w+30,top+8)],14,SNS,.9,1,1)
def snowfield(c,fl):
    grad(c,[(0,"f2f5ff"),(.5,"ccd6ee"),(1,"9fb0d6")],(-100,fl,1300,1000));q=random.Random(3);tap(c,[(-100,fl+4),(300,fl-6),(700,fl+6),(1180,fl)],16,hx("dfe7fa"),1,1,1)
    for _ in range(34):x,y=q.random()*1300-100,fl+30+q.random()*760;soft(c,x,y,60+q.random()*150,10+q.random()*16,q.choice([SNS,hx("8ea2d0"),(1,1,1)]),.55)
    for _ in range(40):x,y=q.random()*1200-60,fl+40+q.random()*700;tap(c,[(x,y),(x+30+q.random()*60,y+3),(x+90+q.random()*70,y)],5,hx("8ea2d0"),.4)
def town(c,night=0):
    if night:grad(c,[(0,"141a3c"),(.6,"3a4680"),(1,"6a74a8")],(-100,-100,1300,1300));q=random.Random(5);[(c.new_path(),c.arc(q.random()*1200-50,q.random()*700,1.6+q.random()*2.4,0,2*pi),c.set_source_rgba(1,1,.92,.9),c.fill()) for _ in range(70)];soft(c,880,230,200,200,(1,.98,.86),.5);c.new_path();E(c,880,230,58,58);c.set_source_rgb(*hx("fffbe2"));c.fill()
    else:grad(c,[(0,"7f98d0"),(.45,"b8c4e4"),(.75,"f6d9b8"),(1,"f8e6cc")],(-100,-100,1300,1300));[cloud(c,x,y,s,hx("f4f4fc"),hx("aebbdc")) for x,y,s in((180,190,300),(820,120,360),(560,330,240))]
    q=random.Random(3)
    for k in range(7):x=k*190-60;h=880+q.random()*50;a=mix(hx("9aa8cc") if not night else hx("3a4478"),hx("c4c8e0") if not night else hx("4a5488"),q.random());c.rectangle(x,h,150,300);c.set_source_rgb(*a);c.fill();fillp(c,[(x-20,h+6),(x+75,h-90),(x+170,h+6)],lic(a,.6) if not night else lic(a,.3))
    tudor(c,-150,440,600,1130,WL[0],1);tudor(c,850,440,590,1130,WL[2],4);tudor(c,360,370,720,1130,WL[1],2);snowfield(c,1120)
def shopf(c):
    town(c);x,y,w,h=110,480,860,660;wl=hx("ecdcba");c.rectangle(x,y,w,h);c.set_source_rgb(*wl);c.fill();soft(c,x+60,y+400,240,420,shc(wl,.45),.6);soft(c,x+w*.7,y+200,260,200,lic(wl,.7),.6)
    for a in(x,x+w/2,x+w):tap(c,[(a,y),(a+3,y+h/2),(a,y+h)],30,TB,1,1,1)
    for b in(y+20,y+130):tap(c,[(x-10,b),(x+w/2,b+4),(x+w+10,b)],24,TB,1,1,1)
    fillp(c,[(50,470),(540,150),(1030,470)],RF);[tap(c,[(540-490*k,470-(1-k)*320*0-(1-k)*40),(540,470-30*(1-k)-k*0)],1,RF,0) for k in(.5,)];
    for k in range(1,6):q_=k/6;yy_=470-q_*300;tap(c,[(50+q_*480,yy_),(540,yy_+5),(1030-q_*480,yy_)],6,shc(RF,.6),.6,1,1)
    fillp(c,[(24,482),(60,430),(540,108),(1020,430),(1056,482),(980,452),(860,392),(700,290),(540,196),(380,290),(220,392),(100,452)],SNW);tap(c,[(60,470),(230,392),(540,204),(850,392),(1020,470)],16,SNS,.9,1,1)
    d=hx("8a5232");wood(c,610,690,280,450,d,1,5);[tap(c,[(612,a),(750,a+4),(888,a)],14,hx("4a4450"),1,1,1) for a in(760,1040)];c.rectangle(600,680,300,464);c.set_source_rgb(*TB);c.set_line_width(24);c.stroke();c.new_path();E(c,660,920,15,15);c.set_source_rgb(*hx("e8c25a"));c.fill();snowfield(c,1135)
def roomx(c):
    planks(c,[hx("a27c6a"),hx("96705e"),hx("ac8672")],1140);wood(c,20,-100,84,1250,hx("a06c46"),1);wood(c,-100,110,1300,92,hx("a06c46"))
    window(c,650,330,240,250);floor(c,1140,hx("a47c58"))
def holly(c,x,y,s,rot=0,a=1):
    if s<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);g=hx("4f9a58");dk=hx("1f4a30")
    for an_,k in((-.35,1),(pi+.35,1),(pi/2,.92)):
        c.save();c.rotate(an_);c.scale(k,k);obj(c,lambda:(path(c,[(4,0),(14,-14,20,-24,34,-20),(36,-30,48,-34,60,-20),(70,-28,86,-20,104,0),(86,20,70,28,60,20),(48,34,36,30,34,20),(20,24,14,14,4,0)]),c.close_path()),g,dk,3.6,lambda:(soft(c,50,20,60,20,hx("2c6b3e"),.9),soft(c,54,-14,34,9,hx("a8dc9a"),.7),tap(c,[(8,0),(50,-2),(96,0)],4,dk,.8,1,0)));c.restore()
    for p,q in((-14,2),(16,4),(1,-18)):obj(c,lambda:E(c,p,q,16,16),hx("d8382e"),hx("5a1418"),3.4,lambda:(soft(c,p+6,q+8,14,12,hx("8a1c20"),.9),soft(c,p-5,q-6,7,6,(1,1,1),.95)))
    c.restore()
def ball(c,x,y,r,rot=0):
    c.save();c.translate(x,y);c.scale(r/100,r/100);b=hx("c08044")
    def sh():
        c.save();c.rotate(rot);[(c.new_path(),c.arc(q*118,0,92,pi*.70 if q>0 else -pi*.30,pi*1.30 if q>0 else pi*.30),c.set_source_rgb(*hx("6b3f1f")),c.set_line_width(7),c.stroke()) for q in(-1,1)];tap(c,[(0,-40),(0,40)],7,hx("6b3f1f"),1,1,1);[tap(c,[(-17,q*17),(17,q*17)],9,hx("f6e6c2"),1,1,1) for q in(-2,-1,0,1,2)];c.restore();soft(c,40,60,110,80,hx("6e3f22"),.85);soft(c,-36,-46,40,30,(1,.95,.8),.75)
    obj(c,lambda:E(c,0,0,100,100),b,hx("3a2014"),7,sh);c.restore()
MAYOR=folk(S2,hx("8d8a94"),hx("423e50"),top="coat",chain=1,hat="capotain",hcol=hx("3a3646"),beard=hx("a5a1ab"),fat=1.14,w=1.05,leg=hx("4a4450"),boot=hx("33303a"),bulb=1)
KEEP=folk(S1,hx("4a3226"),hx("b8763e"),top="apron",hat="cap",hcol=hx("8a5a30"),beard=hx("4e3528"),leg=hx("6a5a50"))
CROWD=[folk(S3,hx("c07a34"),hx("8a6298"),top="dress",fem=1,hat="coif",hcol=hx("f3ead6"),w=.92,fr=FR2,iris=hx("5f8a46")),folk(S1,hx("3a2a22"),hx("5a8a64"),hat="hood",hcol=hx("4a7a56"),mantle=hx("4a7a56"),beard=hx("4a3428"),fr=FR1),KEEP,folk(S3,hx("a8602a"),hx("5278a8"),hat="cap",hcol=hx("d99a3a"),freck=1,fr=FR2),folk(S2,hx("8d8a94"),hx("a84a48"),hat="hood",hcol=hx("9a4444"),mantle=hx("9a4444"),beard=hx("b0acb4"),bulb=1,fr=FR1),
folk(S4,hx("2a2020"),hx("d0a04a"),top="dress",fem=1,hat="coif",hcol=hx("dfe6f0"),w=.92,fr=FR2,iris=hx("5a3a22")),folk(S1,hx("6b4a2f"),hx("7a6a5c"),hat="cap",hcol=hx("5a6a80"),beard=hx("7a5236")),folk(S3,hx("e0b860"),hx("5a9a98"),hat="cap",hcol=hx("a84a48"),fr=FR2),folk(S2,hx("5a4a42"),hx("6a5aa0"),hat="hood",hcol=hx("5a4c90"),mantle=hx("5a4c90"),beard=hx("5a4438"),fr=FR1)]
