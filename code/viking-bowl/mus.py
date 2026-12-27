import sys;sys.path.insert(0,"../lik")
from muz import *
E0=json.load(open("ev.json"));S=lambda i:M[i]["s"];NB=24;B=D/(NB*4);W_=lambda i,w,n=0:[t for a,t in M[i]["w"] if a.startswith(w)][n]
for i in range(NB):                                                    # drums and a plucked tune, 24 bars, exactly as long as the video
    t=i*4*B;up=S(4)<t<W_(10,"look");g=1.
    [kick(t+b*B,q) for b,q in((0,.42),(.75,.22),(1.5,.30),(2,.42),(2.75,.22),(3.5,.26))]
    for b in range(8):add(bass((38 if b%4 else 39) if up else (38,38,45,38,41,41,45,43)[b],.3),t+b*B/2,.28);hat(t+b*B/2,.04,60)
    if up:add(pad((62,63),4*B+.5),t,.05+.006*i)
    else:
        for b,m in ([(0,62),(.5,64),(1,65),(2,69),(3,67)],[(0,65),(1,64),(1.5,62),(3,57)],[(0,62),(.5,64),(1,65),(2,72),(3,69)],[(0,67),(1,65),(2,64),(2.5,62)])[i%4]:add(lute(m,1.),t+b*B,.27);add(lute(m-12,1.),t+b*B,.14)
zavrsi(.34,mute=((W_(10,"and"),S(11)-.1,.06),(W_(4,"number"),W_(4,"number")+.7,.2),(W_(7,"and"),S(8),.45)))
