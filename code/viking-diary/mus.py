import sys;sys.path.insert(0,"../lik")
import numpy as np,json,os
E0=json.load(open("ev.json"));M0=json.load(open("vo.json"));END=M0[-1]["e"]+1.6;v_=np.load("vo.npy");n_=int(round(END*44100))
if len(v_)<n_:np.save("vo.npy",np.concatenate([v_,np.zeros(n_-len(v_),np.float32)]).astype(np.float32))
from muz import *
S=lambda i:M[i]["s"]
def tema(a,b,kind,B,g=1.):
    """one piece of music from second a to b"""
    t=a;i=0
    while t<b-.5:
        bar=4*B
        if kind=="oud":                                                     # Baghdad and the road: funny, plucked, hijaz scale
            r0=(50,50,55,50,48,50,53,50)[i%8];add(bass(r0-12),t,.38*g);add(bass(r0-5),t+2.5*B,.26*g)
            for b_,m in ([(0,62),(.5,63),(1,66),(1.5,67),(2,66),(3,63)],[(0,69),(1,67),(1.5,66),(2,63),(2.5,62)],[(0,67),(.5,69),(1,70),(2,69),(2.5,67),(3,66)],[(0,66),(.5,63),(1,62),(2.5,57),(3,62)])[i%4]:add(lute(m,.8),t+b_*B,.26*g)
            for b_ in(0,1.5,3):kick(t+b_*B,.16*g)
            for b_ in(1,2,2.5,3.5):hat(t+b_*B,.05*g,34)
        elif kind=="hladno":                                                # winter: few notes, wide
            add(pad(((50,57,65),(48,55,64),(46,53,62),(45,52,61))[i%4],bar+.8),t,.20*g)
            for b_,m in ([(0,81),(1.5,77)],[(.5,79),(2.5,76)],[(0,74),(2,77)],[(1,76),(3,73)])[i%4]:add(lute(m,1.8),t+b_*B,.20*g)
        elif kind=="kralj":                                                 # the king: heavy steps
            r0=(38,38,41,36)[i%4];[add(bass(r0+q),t+b_*B,.42*g) for b_,q in((0,0),(1,0),(2,7),(3,5))];[kick(t+b_*B,.30*g) for b_ in(0,2)]
            for b_,m in ([(0,62),(1,65),(2,64),(3,62)],[(0,65),(1.5,69),(3,67)],[(0,64),(1,62),(2,60)],[(0,57),(2,62)])[i%4]:add(lute(m,.7),t+b_*B,.22*g)
        elif kind=="viking":                                                # drums and an open fifth
            [kick(t+b_*B,g_*g) for b_,g_ in((0,.42),(.75,.22),(1.5,.30),(2,.42),(2.75,.22),(3.5,.26))];add(low(38,bar+.3),t,.10*g);add(low(45,bar+.3),t,.07*g)
            for b_,m in ([(0,62),(.5,64),(1,65),(2,69),(3,67)],[(0,65),(1,64),(1.5,62),(3,57)],[(0,62),(.5,64),(1,65),(2,72),(3,69)],[(0,67),(1,65),(2,64),(2.5,62)])[i%4]:add(lute(m,1.),t+b_*B,.27*g);add(lute(m-12,1.),t+b_*B,.14*g)
        elif kind=="napeto":                                                # the bowl comes closer
            for b_ in range(8):add(bass(38 if b_%4 else 39,.3),t+b_*B/2,(.26+.012*i)*g);hat(t+b_*B/2,.035*g,60)
            add(pad((62,63),bar+.5),t,.05*g*(1+.15*i))
        elif kind=="tuga":                                                  # the funeral: slow, no jokes
            add(pad(((38,45,53,57),(36,43,52,55),(34,41,50,53),(33,40,49,52))[i%4],bar+1.2),t,.21*g);kick(t,.34*g)
            for b_,m in ([(0,69),(2,65)],[(0,67),(3,64)],[(0,65),(2,62)],[(0,64),(2.5,61)])[i%4]:add(lute(m,2.2),t+b_*B,.15*g)
        elif kind=="kraj":                                                  # the end: warm
            add(pad(((50,57,62,65),(46,53,62,65),(41,53,60,65),(48,55,60,64))[i%4],bar+1),t,.15*g);add(bass((38,34,41,36)[i%4]),t,.30*g)
            for b_,m in ([(0,69),(.5,72),(1.5,74),(3,72)],[(0,70),(1,69),(2,65)],[(0,69),(1,72),(2,77)],[(0,76),(1,74),(2,72),(3,67)])[i%4]:add(lute(m,1.4),t+b_*B,.22*g)
        t+=bar;i+=1
tema(0,S(5)-.2,"napeto",.5);tema(S(5),S(15)-.3,"oud",.52);tema(S(15)+.3,S(19)-.1,"hladno",.62);tema(S(19),S(22)-.3,"oud",.50,.9);tema(S(22),S(28)-.4,"oud",.54);tema(S(28),S(33)-.1,"kralj",.56);tema(S(35),S(40)-.4,"kralj",.60,.8)
tema(S(40),S(49)-.6,"viking",.54);tema(S(50),S(57)-.1,"napeto",.46,1.1);tema(S(59),S(65)-.9,"viking",.52,.9);tema(S(65)+.3,S(81)-.3,"tuga",.92);tema(S(85),S(91)-.4,"tuga",.92,.9);tema(S(91)+.2,S(94)-.8,"tuga",1.05,.7);tema(S(94),END-.6,"kraj",.62)
zavrsi(.33,mute=((S(4)-.05,S(5)-.1,.25),(S(13)-.05,S(14)-.1,.3),(S(77)-.1,S(80),.8),(S(100)-.05,END,.5)))
