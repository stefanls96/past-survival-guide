from r2 import *
S.sort(key=lambda q:q[0]);SHT=[q[0] for q in S];FN=[q[1] for q in S];CMS=[q[2] for q in S];WHIP.update(j for j,q in enumerate(S) if q[3]=="w")
CH.sort(key=lambda q:q[0]);FADE.add(0) if 0 else 0
UD=[(T(4,"collapsed",0,-.05)+.24,14),(T(19,"fell",0,-.1)+.3,10),(T(28,"band",0,-.12)+.05,16),(T(31,"falling",0,-.05)+.3,10),(T(12,"forever"),10),(T(40),14),(T(43,"otto",0,-.05),8),(T(66,"throw",0,.05)+.62,12),(T(93,"kicks",0,-.02)+.1,14),(T(93,"kick",1,-.02)+.1,14),(T(68,"locks",0,-.05)+.12,16),(T(64,"illegal"),10),(T(88,"fell",0,-.15)+.3,18),(T(59,"ban"),8),(TAP_+.24,8)]
def cam(i,t,u,d):
    m=CMS[i];s=sm(u/d)*.5+.5*(u/d);j=(0,0)
    for z0,am in UD:
        if 0<=t-z0<.4:j=shake(t-z0,am,.4)
    return m[0]+(m[1]-m[0])*s,m[2],m[3],.0,j[0],j[1]
def scene(c,i,t):return FN[i](c,t,t-SHT[i],(SHT+[END])[i+1]-SHT[i])
if __name__=="__main__":
    import siroko;siroko.KV="-crf 17 -g 60"
    json.dump(dict(SH=SHT,W=[SHT[j] for j in WHIP],UD=UD,RIB=RIB,TAP=TAP_),open("ev.json","w"));go(scene,SHT,cam)
