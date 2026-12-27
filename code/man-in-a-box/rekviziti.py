"""backgrounds and small props from the first version of this video"""
import sys;sys.path.insert(0,"../lik")
from glumci import *
from props import *
from lik3 import person
WD=hx("c8935a");WL=hx("3a2016")
def depot(c):
    planks(c,[hx("5a9094"),hx("4e8288"),hx("68a0a0")],1215,3);floor(c,1215,hx("8c6a4a"))
    for x,y,w_,h_ in((30,930,220,290),(800,960,250,260),(50,770,170,160),(850,800,160,160)):
        q=hx("a07c50");c.rectangle(x,y,w_,h_);c.set_source_rgb(*q);c.fill();[wood(c,x,y+k*h_/3,w_,h_/3-4,lic(q,.1*(k%2)),0,3,k) for k in range(3)];wood(c,x,y,26,h_,shc(q,.2),1,2);wood(c,x+w_-26,y,26,h_,shc(q,.2),1,2);c.rectangle(x,y,w_,h_);c.set_source_rgb(*WL);c.set_line_width(6);c.stroke()
def depot2(c):
    for x in(250,830):c.new_path();c.move_to(x,-80);c.line_to(x,250);c.set_source_rgb(*WL);c.set_line_width(6);c.stroke();obj(c,lambda:(path(c,[(x-46,300),(x-26,250),(x+26,250),(x+46,300)]),c.close_path()),hx("4a6a5a"),WL,5);soft(c,x,320,70,60,(1,.9,.5),.7);c.new_path();E(c,x,308,16,16);c.set_source_rgb(1,.96,.75);c.fill()
    obj(c,lambda:c.rectangle(380,520,320,120),hx("ead6a8"),WL,6,lambda:soft(c,660,630,160,60,hx("b08a5a"),.7));txt(c,"EXPRESS",540,580,68,hx("e0685a"))
def street(dk):
    def fn(c):
        if dk:grad(c,[(0,"2c3264"),(.6,"8a5a80"),(1,"d88a74")],(-100,-100,1300,1400));soft(c,820,360,200,200,(1,.96,.8),.4);c.new_path();E(c,820,360,46,46);c.set_source_rgb(1,.97,.85);c.fill()
        else:grad(c,[(0,"80bce4"),(1,"f6e8c4")],(-100,-100,1300,1400));[cloud(c,x,y,s) for x,y,s in((200,300,340),(800,470,320),(620,170,240))]
        sh=lambda v:mix(v,hx("2c2850"),.55) if dk else v
        for j,(x,w_,h_,cc) in enumerate(((-40,300,470,"d07c60"),(262,246,390,"ead0a4"),(510,300,510,"a8685a"),(812,330,420,"e0b484"))):
            q=sh(hx(cc));y=1190-h_;c.rectangle(x,y,w_,h_);c.set_source_rgb(*q);c.fill();[tap(c,[(x+10,y+k*26),(x+w_/2,y+k*26+2),(x+w_-10,y+k*26)],3,shc(q,.4),.45,1,1) for k in range(1,int(h_/26))];soft(c,x+20,y+h_/2,60,h_/2,shc(q,.6),.5);fillp(c,[(x-20,y+6),(x+w_*.5,y-110),(x+w_+20,y+6)],sh(hx(("6a4450","7a6a78","50465c","86505a")[j])));tap(c,[(x-20,y+6),(x+w_/2,y+4),(x+w_+20,y+6)],10,sh(hx("4a3440")),1,1,1)
            for a in range(2):
                for b in range(2):
                    X=x+46+a*(w_-150);Y=y+46+b*140;on=dk and (a+b+j)%3==0;c.rectangle(X-8,Y-8,74,100);c.set_source_rgb(*sh(hx("f4ead6")));c.fill();c.rectangle(X,Y,58,84);c.set_source_rgb(*(hx("ffe08a") if on else sh(hx("5a86a4"))));c.fill();c.rectangle(X+27,Y,5,84);c.rectangle(X,Y+38,58,5);c.set_source_rgb(*sh(hx("f4ead6")));c.fill();soft(c,X+29,Y+42,80,80,(1,.86,.45),.5) if on else 0
        g_=sh(hx("dcb486"));grad(c,[(0,lic(g_,.2)),(1,shc(g_,.4))],(-100,1190,1300,900));tap(c,[(-100,1190),(500,1193),(1200,1190)],9,shc(g_,.6),.8,1,1);q=random.Random(5)
        for _ in range(130):x=q.random()*1300-100;y=1200+q.random()**1.3*760;k=.5+(y-1200)/500;c.new_path();E(c,x,y,24*k,9*k);c.set_source_rgba(*q.choice([lic(g_,.4),shc(g_,.35)]),.5);c.fill()
    return fn
def room(c):planks(c,[hx("7a5c5e"),hx("6c5058"),hx("866a62")],1215,5);window(c,690,440,240,270);floor(c,1215,hx("86604a"))
def deck_(c):
    grad(c,[(0,"303a70"),(.5,"6a66a4"),(1,"f0a088")],(-100,-100,1300,1100));soft(c,850,470,220,220,(1,.95,.8),.5);c.new_path();E(c,850,470,58,58);c.set_source_rgb(*hx("fff4d2"));c.fill();[cloud(c,x,y,s,hx("c8a4c0"),hx("8a78ac")) for x,y,s in((220,640,300),(760,760,340))];grad(c,[(0,"4a68a0"),(1,"2c4478")],(-100,860,1300,400));q=random.Random(3);[tap(c,[(x:=q.random()*1200-60,y:=880+q.random()*200),(x+40,y-4),(x+80,y)],5,hx("a0b0dc"),.6) for _ in range(30)]
    wh=hx("f2e8da");[wood(c,x,990,26,200,wh,1,2) for x in range(-40,1200,112)];wood(c,-100,956,1300,38,wh,0,3);floor(c,1180,hx("b88a5c"))
    c.rectangle(40,260,130,930);c.set_source_rgb(*wh);c.fill();soft(c,60,700,60,460,hx("a89ab0"),.7);c.rectangle(30,210,150,110);c.set_source_rgb(*hx("cc624a"));c.fill();c.rectangle(40,260,130,930);c.set_source_rgb(*hx("5a4450"));c.set_line_width(5);c.stroke()
def offc(c):
    wc=hx("ecca8c");c.rectangle(-100,-100,1300,1400);c.set_source_rgb(*wc);c.fill();[(c.rectangle(x,-100,46,1100),c.set_source_rgb(*lic(wc,.35)),c.fill()) for x in range(-90,1200,92)];q=random.Random(3);[soft(c,q.random()*1200,q.random()*1000,200,200,q.choice([lic(wc,.5),hx("d49c60")]),.3) for _ in range(14)];window(c,80,470,210,280,("6ab0e0","b4dcf0","f0f0e0"),0,hx("8a5636"));window(c,790,470,210,280,("6ab0e0","b4dcf0","f0f0e0"),0,hx("8a5636"));pc=hx("9a6242");c.rectangle(-100,980,1300,240);c.set_source_rgb(*pc);c.fill();wood(c,-100,960,1300,34,lic(pc,.2),0,2);[(c.rectangle(x,1014,160,180),c.set_source_rgb(*lic(pc,.14)),c.fill(),c.rectangle(x,1014,160,180),c.set_source_rgb(*shc(pc,.5)),c.set_line_width(6),c.stroke()) for x in range(-90,1200,200)];floor(c,1215,hx("a8744e"))
B={k:bg(paint(fn,"bx_"+k,over=ov),k,bl) for k,fn,ov,bl in(("depot",depot,depot2,4),("street",street(0),None,5),("dusk",street(1),None,5),("room",room,None,5),("deck",deck_,None,4),("office",offc,None,5))}
def arrow(c,x,y,s,col=RED):obj(c,lambda:(path(c,[(x,y-60*s),(x+52*s,y),(x+22*s,y),(x+22*s,y+56*s),(x-22*s,y+56*s),(x-22*s,y),(x-52*s,y)]),c.close_path()),col,WL,5)
DP=lambda x=540,y=1000,R=620:foc(x,y,R,(.70,.68,.76),(.36,.29,.15),.34)
SE=lambda x=540,y=980,R=640:foc(x,y,R,(.76,.70,.90),(.36,.27,.14),.32)
SU=lambda x=540,y=900,R=640:foc(x,y,R,(.80,.78,.84),(.32,.27,.14),.28)
def prah(c,x,y,h,half,r=150,sd=2):[puff(c,x+v*half,y,h,r,8,hx("d8c0a0"),sd+v,.45) for v in(-1,1)]
def cekic(h):
    def fn(c,x,y,a,b):c.save();c.translate(x,y);c.rotate(1.15*h-.25);tap(c,[(-30,6),(40,-4),(118,-10)],22,WL,1,1,1);tap(c,[(-30,6),(40,-4),(118,-10)],13,hx("b8824e"),1,1,1);obj(c,lambda:c.rectangle(92,-52,44,96),hx("9aa4b2"),WL,4,lambda:soft(c,120,30,30,50,hx("5a6472"),.8));c.restore()
    return fn
