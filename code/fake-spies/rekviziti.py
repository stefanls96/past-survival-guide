import sys;sys.path.insert(0,"../lik")
from sprops import *
from props import rays
from lik3 import person
P_=lambda f,k,b:bg(paint(f,k),k,b)
OB=P_(office("b8554a","a8483e","9a6a48","d8a870"),"ob",6);OG=P_(office("8ea494","7c9484","8a6850","c4b48c"),"og",6);LI=P_(lisbon,"li",3.5);NI=P_(night,"ni",0);HI=P_(high,"hi",5);SE=P_(seabg,"se",2);DD=P_(dday,"dd",2);FI=P_(field,"fi",4);YA=P_(yard,"ya",3)
DY=lambda x,y,R=560:foc(x,y,R,(.78,.75,.84),(.34,.29,.17))
def olovka(c,x,y,a,b):crta(c,[(x-4,y+30),(x+44,y-64)],15,hx("2a2430"));crta(c,[(x-4,y+30),(x+42,y-60)],8,hx("c8a04a"))
def avion(c,x,y,rot,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);pl=hx("d8dce4");pn=hx("3a3c48");obj(c,lambda:(path(c,[(10,0),(-40,-90),(-10,-94),(44,0),(-10,94),(-40,90)]),c.close_path()),mix(pl,(0,0,.2),.15),pn,5);obj(c,lambda:(path(c,[(-90,0),(-80,-22,60,-26,92,0),(60,26,-80,22,-90,0)]),c.close_path()),pl,pn,5,lambda:soft(c,20,14,80,14,hx("8a90a4"),.8));obj(c,lambda:(path(c,[(-70,0),(-100,-36),(-80,-38),(-46,0),(-80,38),(-100,36)]),c.close_path()),RED,pn,5);c.restore()
def eksp(c,x,y,h,s=1):
    if 0<h<.8:
        soft(c,x,y,240*s,200*s,(1,.8,.4),.8*(1-h/.8))
        for j in range(12):a=j*pi/6;d=s*230*(1-math.exp(-h*7));k=s*(60+30*rnd(j))*(1-h/.9);c.new_path();E(c,x+cos(a)*d,y+sin(a)*d*.7-120*h*s,k,k);c.set_source_rgba(*((1,.82,.4) if h<.16 else hx("6a6474")),.9*(1-h/.8));c.fill()
