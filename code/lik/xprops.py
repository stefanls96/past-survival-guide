from town import *
from lik3 import *
def stocks(c,x,y,t):
    wd=hx("a87448");ln=hx("3c2016")
    for q in(-215,215):obj(c,lambda:c.rectangle(x+q-22,y-170,44,420),wd,ln,4.4,lambda:(c.rectangle(x+q+4,y-170,30,420),c.set_source_rgb(*hx("7a4c2c")),c.fill()))
    for b,h in((-86,82),(0,82)):obj(c,lambda:c.rectangle(x-240,y+b,480,h),wd,ln,4.4,lambda:(c.rectangle(x-240,y+b+52,480,34),c.set_source_rgb(*hx("7a4c2c")),c.fill(),[tap(c,[(x-240,y+b+14+q*14),(x,y+b+18+q*14),(x+240,y+b+12+q*14)],3,hx("6a3e26"),.6,1,1) for q in range(3)]))
def mug(c,x,y,a,b):
    obj(c,lambda:(c.new_sub_path(),c.arc(x+38,y-34,22,-pi/2,pi/2)),hx("a87448"),hx("3c2016"),5);obj(c,lambda:c.rectangle(x-30,y-74,64,82),hx("b8804e"),hx("3c2016"),mx.LW,lambda:(soft(c,x-26,y-30,30,60,hx("7a4c2c"),.9),[tap(c,[(x-30,y-58+q*48),(x+2,y-54+q*48),(x+34,y-58+q*48)],7,hx("6a6470"),1,1,1) for q in(0,1)]));obj(c,lambda:smooth(c,[(x-36,y-74),(x-26,y-92),(x-6,y-88),(x+8,y-98),(x+26,y-88),(x+40,y-74),(x+20,y-62),(x-16,y-64)]),(1,.98,.90),hx("8a6a4a"),mx.LW)
def scroll(c,x,y,a,b):
    x+=8;y-=6;obj(c,lambda:(path(c,[(x-20,y-96),(x+40,y-104,x+80,y-92,x+116,y-100),(x+110,y-20,x+120,y+50,x+112,y+110),(x+70,y+102,x+20,y+116,x-18,y+106),(x-10,y+40,x-22,y-30,x-20,y-96)]),c.close_path()),hx("f8ecca"),hx("6a4a30"),mx.LW,lambda:(soft(c,x-10,y+80,70,60,hx("d0b484"),.8),[tap(c,[(x+6,y-70+q*28),(x+46,y-74+q*28),(x+(94 if q%3 else 70),y-70+q*28)],5,hx("7a5a40"),.85,1,1) for q in range(6)]));obj(c,lambda:E(c,x+84,y+92,13,13),hx("b8322e"),hx("4a1014"),mx.LW)
def sack(c,x,y,a,b):
    k=hx("d0ac78");obj(c,lambda:smooth(c,[(x-20,y-30),(x+50,y-44),(x+104,y+4),(x+112,y+84),(x+40,y+122),(x-46,y+100),(x-62,y+30)]),k,hx("5a3e26"),mx.LW,lambda:(soft(c,x-40,y+70,70,70,hx("8a6440"),.8),tap(c,[(x-10,y-10),(x+20,y+40),(x+10,y+90)],8,hx("8a6440"),.6)));obj(c,lambda:smooth(c,[(x-24,y-60),(x+4,y-50),(x+30,y-64),(x+22,y-34),(x-14,y-30)]),k,hx("5a3e26"),mx.LW)
def garland(c,x0,x1,y,n=5,k=1):
    P=[(x0+(x1-x0)*i/20,y+46*sin(pi*((i/20*(n-1))%1))) for i in range(21)];tap(c,P,12,hx("3f7a48"),1,1,1)
    for i in range(n):holly(c,x0+(x1-x0)*i/(n-1),y,.62*k,.25*sin(i*2))

for f_ in(mug,scroll):f_.ravno=1   # big things: they cover the hand, only the thumb is on top
