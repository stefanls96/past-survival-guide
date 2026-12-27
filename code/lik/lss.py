"""LIKE / SHARE / SUBSCRIBE: three ribbons that fly in one after another, get "pressed" and fly out again. For every video, in a pause or under the words.
from lss import lss;  lss(c,t,(t_like,t_share,t_subscribe),t_out,x,y,s,col=1)   col=1 one under another, col=0 side by side. Draw it over the light: lik.TX.append((lambda c,tt:lss(...),0,0,0,t,0,0,0))"""
from lik3 import *
_L=(("LIKE","e0483e"),("SHARE","2f8f6a"),("SUBSCRIBE","e8a020"));_I=hx("2a1a22");_W=hx("fff6e0")
def _thumb(c,k,f):
    c.save();c.rotate(-.35*k);obj(c,lambda:c.rectangle(-36,-6,20,44),f,_I,5)
    obj(c,lambda:(path(c,[(-14,36),(-14,-4),(0,-14,4,-30,4,-46),(18,-50,24,-34,18,-10),(34,-12,44,-8,42,4),(42,20,36,36,24,38),(10,40,-4,40,-14,36)]),c.close_path()),f,_I,5);c.restore()
def _strela(c,k,f):
    c.save();c.translate(26*k,-10*k);obj(c,lambda:(path(c,[(-40,34),(-36,-2,-14,-18,6,-18),(6,-42),(44,-6),(6,30),(6,8),(-14,6,-30,14,-40,34)]),c.close_path()),f,_I,5);c.restore()
def _zvono(c,k,f,t):
    c.save();c.translate(0,-36);c.rotate(.42*k*sin(t*34));c.translate(0,36);obj(c,lambda:E(c,0,32,10,9),f,_I,5);obj(c,lambda:(path(c,[(-38,24),(-24,12,-26,-6,-24,-14),(-22,-36,22,-36,24,-14),(26,-6,24,12,38,24)]),c.close_path()),f,_I,5);obj(c,lambda:E(c,0,-34,7,7),f,_I,5);c.restore()
def lss(c,t,T3,out,x,y,s=1.,col=1,kraj="SUBSCRIBE"):                    # kraj="FOLLOW" in shorts, "SUBSCRIBE" in long videos
    WW=(300,340,470 if kraj=="SUBSCRIBE" else 390)
    for j,((nm,k_),t0) in enumerate(zip(_L,T3)):
        if j==2:nm=kraj
        u=t-t0;o=t-out-.07*j
        if u<=0 or o>.3:continue
        q=bk(cl(u/.28));e=cl(o/.3)**2 if o>0 else 0;w_=WW[j];p=math.exp(-max(0,u-.30)*7) if u>.30 else 0;on=u>.30
        X=x+(0 if col else (-430,-60,400)[j]*s);Y=y+(j*138*s if col else 0);dx=(-1 if j%2==0 else 1)*1300*(1-min(1,q))+(q-1)*60*(q>1);dx+=(1 if j%2==0 else -1)*1500*e
        c.save();c.translate(X+dx,Y);c.scale(s*(1-.10*p),s*(1-.10*p));c.rotate(-.025 if j%2==0 else .02);kc=hx(k_)
        fillp(c,[(-w_/2+6,-46),(w_/2+6,-46),(w_/2+6,64),(-w_/2+6,64)],(.08,.04,.08),.35)
        obj(c,lambda:(path(c,[(-w_/2-34,-54),(w_/2+34,-54),(w_/2+8,0),(w_/2+34,54),(-w_/2-34,54),(-w_/2-8,0)]),c.close_path()),kc,_I,7,lambda:(soft(c,0,54,w_*.6,26,shc(kc,.5),.8),soft(c,-40,-46,w_*.5,18,lic(kc,.5),.8)))
        c.save();c.translate(-w_/2+48,0);f=YL if on and j<2 else _W;(_thumb(c,p,f) if j==0 else _strela(c,p,f) if j==1 else _zvono(c,p if on else 0,f,t));c.restore()
        txt(c,nm,34,22,66,_W);c.restore()
        if on:krug(c,X-w_/2*s+48*s,Y,(u-.30)/.35,YL,10,60*s,130*s)
