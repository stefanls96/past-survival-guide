from lik import *
def rays(c,a,b,y,t):
    grad(c,[(0,a),(1,b)],(-120,-160,1320,2240));c.save();c.translate(540,y);c.rotate(t*.10)
    for q in range(14):c.rotate(2*pi/14);fillp(c,[(0,0),(-120,-1500),(120,-1500)],(1,.82,.45),.11)
    c.restore();soft(c,540,y,620,620,(1,.84,.5),.35)
def desk(c,y):
    w_=hx("a06a42");obj(c,lambda:c.rectangle(-60,y,1200,58),w_,hx("3c2016"),5,lambda:(c.rectangle(-60,y+36,1200,24),c.set_source_rgb(*hx("6f4428")),c.fill(),[tap(c,[(-60,y+8+k*11),(540,y+12+k*11),(1140,y+7+k*11)],3,hx("7a4c2c"),.6,1,1) for k in range(3)]));grad(c,[(0,hx("7a4c30")),(1,hx("4a2c20"))],(-60,y+58,1200,900));tap(c,[(-60,y+60),(540,y+63),(1140,y+60)],7,hx("3c2016"),1,1,1)
    for x in(80,580):c.rectangle(x,y+110,420,230);c.set_source_rgb(*hx("8a583a"));c.fill();c.rectangle(x,y+110,420,230);c.set_source_rgb(*hx("3c2016"));c.set_line_width(5);c.stroke();obj(c,lambda:E(c,x+210,y+225,30,13),hx("dcaa48"),hx("4a3010"),4)
def coin(c,x,y,s,t,j=0):
    k=max(.12,abs(cos(t*7+j)));obj(c,lambda:E(c,x,y,24*s*k,24*s),hx("f4c84e"),hx("6a4410"),3.4,lambda:(soft(c,x+8*k,y+10,16*s,14*s,hx("b87a1c"),.8),soft(c,x-8*k,y-9,9*s,7*s,(1,1,.9),.95)))
def tank(c,x,y,s,t,j):
    c.save();c.translate(x,y);c.scale(s,s);g=hx("8a9068");ln=hx("2c3020");d=hx("565c42");soft(c,0,72,220,24,(.1,.1,.1),.5);tap(c,[(60,-88),(160,-96),(250,-102)],26,ln,1,1,1);tap(c,[(60,-88),(160,-96),(246,-102)],16,g,1,1,1)
    obj(c,lambda:(path(c,[(-90,-54),(-76,-116),(56,-116),(84,-54)]),c.close_path()),g,ln,5,lambda:(soft(c,-70,-60,80,60,d,.9),soft(c,20,-106,50,16,lic(g,.6),.9)));obj(c,lambda:E(c,-10,-118,36,13),d,ln,5);obj(c,lambda:(path(c,[(-190,-2),(-160,-56),(160,-56),(196,-2)]),c.close_path()),g,ln,5,lambda:soft(c,-120,-10,120,40,d,.9))
    obj(c,lambda:(path(c,[(-190,-4),(190,-4),(226,14,216,62,170,64),(-170,64),(-216,62,-226,14,-190,-4)]),c.close_path()),hx("4a4a44"),ln,5);[obj(c,lambda:E(c,-150+k*60,30,25,25),hx("7a7e66"),ln,4,lambda:E(c,-150+k*60,30,8,8) or (c.set_source_rgb(*ln),c.fill())) for k in range(6)];c.restore()
def shd(c,x,y,rx,ry,a=.5):soft(c,x,y,rx,ry,(.10,.06,.14),a)
def grass(c,y0,cols=("a8d084","5a8a50"),n=260,seed=4):
    q=random.Random(seed);[tap(c,[(x:=q.random()*1200-50,y:=y0+q.random()*(1980-y0)),(x+4,y-14),(x+12,y-26)],5,hx(q.choice(cols)),.8) for _ in range(n)]
