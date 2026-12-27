import sys;sys.path.insert(0,"../lik")
import muz;from muz import *
E0=json.load(open("ev.json"));BAR=D/28;B=BAR/4
CH_=[(45,60,64,69),(45,60,64,69),(41,60,65,69),(43,59,62,67),(45,60,64,69),(40,59,64,68),(41,57,60,65),(43,59,62,67)]
EN_=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65),(48,60,64,67),(43,59,62,67),(40,59,64,68),(40,59,64,68)]
SEQ=CH_+CH_+CH_[:4]+EN_;ME=[(0,76),(1.5,74),(2,72)],[(0,69),(2,72)],[(0,72),(1,74),(2,72),(3,69)],[(0,71),(2,67)]
for i,c in enumerate(SEQ):
    t=i*BAR;bl=E0["black"]-.2<t+BAR/2<E0["knock"][0];s_=.25 if bl else 1
    add(low(c[0]-12+(12 if c[0]<41 else 0),BAR+.4),t,.16);add(pad(c[1:],BAR+1),t,.035)
    for j,k in enumerate((0,1,2,3,2,1,2,3)):add(lute(c[k]-(12 if k==0 else 0),1.6),t+j*B/2,.30*s_)
    if i%8>1:
        for q in ME[i%4]:add(lute(q[1]+(3 if i>19 and q[1]==76 else 0),1.6),t+q[0]*B,.26*s_)
    if not bl:
        for q in(0,2):kick(t+q*B,.42)
        for q in(1,3):hat(t+q*B,.05)
        for q in range(8):hat(t+q*B/2,.018,120)
zavrsi(.36,mute=((M[10]["s"]-.35,M[11]["s"]-.05,.12),(M[19]["e"],M[20]["s"],.15)))
