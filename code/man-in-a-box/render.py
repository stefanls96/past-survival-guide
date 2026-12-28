from rekviziti import *
from petlja import zaj
M,END=zaj()
S=.84;GY=1452;W2,H2=290,225;DX,DY_=60,-58          # half size of the box in body units, depth of its top
BX=540;BY=GY-8-H2*S                                  # the box stands on the floor, always the same size next to people
RD_=hx("d8412f")
def lice(c,cut,txt_=1,peek=0,t=0):
    if not cut:
        for q in range(4):cc=(WD,hx("bd8850"),hx("d09c62"),hx("ba844c"))[q];h=2*H2/4;wood(c,-W2,-H2+q*h,2*W2,h,cc,0,4,q+2);c.rectangle(-W2,-H2+q*h,2*W2,h);c.set_source_rgb(*hx("5a3820"));c.set_line_width(4);c.stroke()
        for q in(-1,1):obj(c,lambda:c.rectangle(q*(W2-34)-34,-H2,68,2*H2),hx("a8743f"),WL,5,lambda:(soft(c,q*(W2-34)+30,0,26,300,hx("6a4424"),.7),[tap(c,[(q*(W2-34)-20+k*20,-H2),(q*(W2-34)-18+k*20,0),(q*(W2-34)-20+k*20,H2)],3,hx("6a4424"),.6,1,1) for k in range(3)]));[obj(c,lambda:E(c,q*(W2-34),z,7.5,7.5),hx("8a8a94"),WL,3) for z in(-190,-80,20,120,192)]
        if txt_:txt(c,"THIS SIDE UP",0,40,76,hx("f0634a"));arrow(c,0,-98,1.0)
        for q in(-1,0,1):
            c.new_path();E(c,q*62,142,20,20);c.set_source_rgb(*WL);c.fill();c.new_path();E(c,q*62,142,15,15);c.set_source_rgb(*hx("1a1016"));c.fill()
            if peek and q<1:
                o=1 if (t*.7)%2.3>.16 else .1;c.new_path();E(c,q*62,142,10.5,10.5*o);c.set_source_rgb(1,1,1);c.fill();c.new_path();E(c,q*62+4*sin(t*1.7),142,5.2,6.2*o);c.set_source_rgb(*hx("3a2018"));c.fill()
    else:
        for a,v in(((-W2,-H2,2*W2,34),0),((-W2,H2-40,2*W2,40),0),((-W2,-H2,34,2*H2),1),((W2-34,-H2,34,2*H2),1)):obj(c,lambda:c.rectangle(*a),WD,WL,5,lambda:wood(c,*a,WD,v,3))
        if txt_:txt(c,"THIS SIDE UP",0,H2-19,36,hx("f0634a"));[arrow(c,q,H2-20,.24) for q in(-190,190)]
def unutra(c,t,F,tint=0,sq=0,head=0,la=None,ra=None,lh="mir",rh="mir",kick=0,lean=.50,hx_=-150,hy=205,s=.74):
    """Henry folded into the box: back against the left side, knees up, head under the lid"""
    c.save();c.rectangle(-W2+34,-H2+34,2*W2-68,2*H2-74);c.clip();grad(c,[(0,"6a4a4e"),(1,"3a2630")],(-W2,-H2,2*W2,2*H2));[tap(c,[(-W2,-90+q*92),(0,-88+q*92),(W2,-90+q*92)],5,hx("2c1a24"),.7,1,1) for q in range(4)]
    for q in(-1,0,1):fillp(c,[(q*52-8,-H2),(q*52+8,-H2),(q*96+44,H2),(q*96-44,H2)],(1,.92,.6),.12)
    P=dict(HENRY,skin=mix(HS,(.76,.24,.18),tint));lg=HENRY["leg"];bc=HENRY["boot"];k=max(0,kick);LWs(s)
    def noga(kn,ft,col,b_):limb(c,[(hx_+30,hy-20),kn,ft],80,col,lin(lg),shc(col),58);obj(c,lambda:(path(c,[(ft[0]-30,ft[1]-14),(ft[0]+20,ft[1]-24,ft[0]+74,ft[1]-10,ft[0]+80,ft[1]+12),(ft[0]+80,ft[1]+24),(ft[0]-30,ft[1]+24)]),c.close_path()),b_,lin(bc),4)
    noga((130+6*k,-70-10*k),(176,150-12*k),shc(lg,.3),shc(bc,.25))
    person(c,(hx_,hy-480*s+800*s),s,P,t,F,seed=2,shad=0,nolegs=1,lean=lean,la=la or (-150,440),ra=ra or (250,330),lh=lh,rh=rh,head=head-.30);LWs(s)
    noga((104-8*k,-30+12*k),(140+18*k,160-20*k),lg,bc);mx.LW=3.4;c.restore()
def kutija(c,x=BX,y=BY,s=S,rot=0,t=0,cut=0,lid=1,mid=None,txt_=1,peek=0,shad=1,**k):
    """the box. rot 0 = standing right, pi = on its head. The visible top is always the side that is up now."""
    if shad:soft(c,x+20*s,y+H2*s+6,W2*1.25*s,34*s,(.10,.06,.14),.55)
    c.save();c.translate(x,y);c.scale(s,s);f=abs(cos(rot))**10;dx,dy=DX*f,DY_*f;up=cos(rot)>0;r=rot if up else rot-pi
    c.save();c.rotate(r)
    if f>.05:
        T=[(-W2,-H2),(W2,-H2),(W2+dx,-H2+dy),(-W2+dx,-H2+dy)];R=[(W2,-H2),(W2+dx,-H2+dy),(W2+dx,H2+dy),(W2,H2)]
        obj(c,lambda:(path(c,R),c.close_path()),hx("8a5a34"),WL,5,lambda:[tap(c,[(W2,-H2+q*2*H2/4),(W2+dx,-H2+dy+q*2*H2/4)],4,hx("5a3820"),.9,1,1) for q in(1,2,3)])
        if lid:
            tc=hx("e0b07a") if up else hx("c4925c");obj(c,lambda:(path(c,T),c.close_path()),tc,WL,5,lambda:[tap(c,[(-W2+dx*q/3,-H2+dy*q/3),(0,-H2+dy*q/3),(W2+dx*q/3,-H2+dy*q/3)],4,hx("8a5a34"),.8,1,1) for q in(1,2)])
        else:obj(c,lambda:(path(c,T),c.close_path()),hx("3a2430"),WL,5,lambda:(c.rectangle(-W2+dx,-H2+dy-2,2*W2,14),c.set_source_rgb(*hx("6a4a3a")),c.fill()))
    c.restore()
    if mid:mid(c)
    c.save();c.rotate(rot)
    if cut:unutra(c,t,**k)
    else:c.rectangle(-W2,-H2,2*W2,2*H2);c.set_source_rgb(*hx("6a4428"));c.fill()
    lice(c,cut,txt_,peek,t);c.restore();c.restore()
def poklopac(c,x,y,rot=0,s=S):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);obj(c,lambda:(path(c,[(-W2-6,10),(W2+6,10),(W2+DX+6,DY_+6),(-W2+DX-6,DY_+6)]),c.close_path()),hx("e0b07a"),WL,5,lambda:[tap(c,[(-W2+DX*q/3,DY_*q/3+8),(W2+DX*q/3,DY_*q/3+8)],4,hx("8a5a34"),.8,1,1) for q in(1,2)]);obj(c,lambda:c.rectangle(-W2-6,8,2*W2+12,20),WD,WL,5);c.restore()
def sedi(c,x,j,t,F,top=None,**k):
    """man on the box; the seat is its top"""
    top=BY-(H2+22)*S if top is None else top;person(c,(x,top+(800-612)*S),S,RADN[j],t+j,F,fl=1 if x<BX else -1,sit=1,seed=j*2+3,shad=0,**k)
def noge_vire(c,t,k=1,dy=0):
    """boots and trousers that stick out of the box"""
    lg=HENRY["leg"];bc=HENRY["boot"];LWs(1)
    for q,col in((-1,shc(lg,.25)),(1,lg)):
        a=.16*q+.20*k*sin(t*10+q*1.4);x0=30+q*62;kn=(x0+130*sin(a),-300+dy);ft=(kn[0]+150*sin(a*1.6+.25*k*sin(t*10+q*1.4+.7)),-440+dy)
        limb(c,[(x0,-190+dy),kn,ft],84,col,lin(lg),shc(col),58);c.save();c.translate(*ft);c.rotate(a*1.3);b=shc(bc,.2) if q<0 else bc;obj(c,lambda:(path(c,[(-30,26),(-34,-14),(-28,-40),(20,-46,70,-44,82,-26),(84,-6,60,2,30,6),(30,26)]),c.close_path()),b,lin(bc),4,lambda:tap(c,[(-28,-38),(24,-44),(80,-28)],10,shc(bc,.6),.9,1,1));c.restore()
    mx.LW=3.4
def zvezde(c,x,y,t,r=120,n=4):
    for j in range(n):a=t*4+j*2*pi/n;X,Y=x+r*cos(a),y+r*.32*sin(a);z=22;fillp(c,[(X+(z if m%2==0 else z*.45)*cos(m*pi/5-pi/2),Y+(z if m%2==0 else z*.45)*sin(m*pi/5-pi/2)) for m in range(10)],YL)
def sat(c,x,y,s,a):
    c.save();c.translate(x,y);c.scale(s,s);obj(c,lambda:E(c,0,0,100,100),hx("fbf4e4"),WL,9,lambda:soft(c,40,50,90,70,hx("d8c4a0"),.7));[tap(c,[(78*cos(j*pi/6),78*sin(j*pi/6)),(90*cos(j*pi/6),90*sin(j*pi/6))],7,WL,1,1,1) for j in range(12)];tap(c,[(0,0),(66*sin(a),-66*cos(a))],9,WL,1,1,1);tap(c,[(0,0),(44*sin(a/12),-44*cos(a/12))],13,RD_,1,1,1);c.new_path();E(c,0,0,9,9);c.set_source_rgb(*WL);c.fill();c.restore()
def kola(c,x,y,t,v=0):
    """wagon seen from the side, its floor is at y"""
    wd=hx("9a6238");obj(c,lambda:c.rectangle(x-330,y,660,42),wd,WL,5,lambda:wood(c,x-330,y,660,42,wd,0,3));tap(c,[(x+330,y+22),(x+430,y+40),(x+560,y+90)],20,WL,1,1,1);tap(c,[(x+330,y+22),(x+430,y+40),(x+556,y+88)],11,wd,1,1,1)
    for q in(-215,215):
        c.save();c.translate(x+q,y+104);c.rotate(v);c.new_path();E(c,0,0,84,84);c.set_source_rgb(*WL);c.set_line_width(24);c.stroke();c.new_path();E(c,0,0,84,84);c.set_source_rgb(*hx("b8824e"));c.set_line_width(13);c.stroke();[(c.rotate(pi/4),tap(c,[(-80,0),(0,0),(80,0)],15,WL,1,1,1),tap(c,[(-80,0),(0,0),(80,0)],8,hx("b8824e"),1,1,1)) for _ in range(4)];obj(c,lambda:E(c,0,0,19,19),hx("8a8a94"),WL,4);c.restore()
def senke(c,X,t,y=1300):
    """legs of somebody who walks past, close to the camera"""
    bo=abs(sin(X*.02))*16;c.save();c.translate(X,y-bo)
    for lg in(-1,1):s_=74*sin(X*.022)*lg;obj(c,lambda:(path(c,[(-120,-1300),(120,-1300),(56,-300),(44+s_,560),(-38+s_,560),(-56,-300)]),c.close_path()),hx("2a2438"),hx("100c1c"),4);obj(c,lambda:(path(c,[(-54+s_,540),(64+s_,540),(88+s_,604),(-54+s_,604)]),c.close_path()),hx("1a1626"),hx("0c0814"),4)
    c.restore()
g=lambda i,wd,n=0,d=.12:w(i,wd,n)-d
SH=[0,g(0,"his"),g(0,"and",0,.10),M[1]["s"]-.06,g(1,"and"),M[2]["s"]-.06,g(2,"so",0,.10),M[3]["s"]-.06,g(3,"his"),g(3,"and"),M[4]["s"]-.06,M[6]["s"]-.06,M[7]["s"]-.06,g(7,"who"),M[8]["s"]-.06,M[11]["s"]-.06,M[12]["s"]-.06,M[15]["s"]-.06,M[16]["s"]-.06,M[17]["s"]-.10,g(17,"somebody"),M[21]["s"]-.06,M[22]["s"]-.06]
EV=dict(pop=.86,duck=1.92,lid=SH[1]+.18,nails=[SH[1]+.42+.27*q for q in range(6)],label=g(0,"mail",0,.05),slide=g(0,"philadelphia",0,.02),name=g(1,"henry"),slav=g(1,"slavery",0,.2),steps=[SH[4]+.12+.33*q for q in range(3)],cough=g(1,"cough",0,.18),over=g(1,"over"),stamp=g(2,"this",0,.10),lift=SH[6]+.30,flip=g(2,"turn",0,.10),head=g(2,"head",0,.1),hour=g(3,"hour"),burst=g(3,"burst",0,.05),shout=g(3,"shout",0,.15),save=g(3,"saves"),back=g(3,"send",0,.1),stand=g(5,"standing"),sit1=g(5,"sit",0,.25),see=g(6,"sees"),push=g(7,"flips",0,.18),over2=g(7,"over"),seat=g(7,"seat",0,.32),brea=g(7,"breathe",0,.15),what=M[8]["s"]-.05,think=g(9,"thinks"),mail=M[10]["s"]-.05,wrong=g(11,"wasn"),stop=SH[16]+.55,careful=M[13]["s"]-.05,who=M[14]["s"]-.05,throw=g(15,"throws",0,.18),crash=M[16]["s"]-.02,crack=g(16,"cracks",0,.03),black=g(16,"black",0,.45),knock=[g(17,"knocks",0,.12)+.20*q for q in range(3)],ask=M[18]["s"]-.05,says=M[19]["s"],ans=M[20]["s"]-.06,off=g(21,"pull",0,.05),up=g(21,"stands",0,.15),free=g(21,"free"),out=g(21,"passes",0,.05),fall=g(21,"out",0,.02),land=g(21,"back",0,.02))
def cam(i,t,u,d):
    q=u/d;s=sm(q)
    if i==0:return 1.08+.012*t,540,1010,0,0,0
    if i==22:return 1.08+.012*(t-END),540,1010,0,0,0
    if i==1:j=[shake(t-z,10,.2) for z in EV["nails"]];return 1.10+.05*s,540,1020,0,sum(a for a,_ in j),sum(b for _,b in j)
    if i==2:j=shake(t-EV["label"]-.02,16,.25);return 1.30-.24*sm(dr(t,EV["slide"]-.05,.35)),540,1160,0,*j
    if i==3:return 1.72-.10*s,560,1190,0,0,0
    if i==4:return 1.50+.16*sm(dr(t,EV["cough"]-.1,.3)),540,1180,0,0,0
    if i==5:j=shake(t-EV["stamp"],15,.25);return 1.45+.22*s,540,1200,0,*j
    if i==6:j=shake(t-EV["flip"]-.30,24);return 1.05,540,1010,0,*j
    if i==7:return 1.50+.08*s,540,1130,.012*sin(t*1.6),0,0
    if i==8:return 1.75+.75*s,600,1300,-.04*s,3*sin(t*50)*s,0
    if i==9:return 1.30,540,1110,.012*sin(t*1.6),0,0
    if i==10:return 1.05+.05*s,540,1010,.010*sin(t*1.6),0,0
    if i==11:return 1.10+.35*sm(dr(t,EV["see"]-.05,.35)),620,1130,0,0,0
    if i==12:j=shake(t-EV["over2"]-.10,24);j2=shake(t-EV["seat"]-.12,13,.25);return 1.08+.06*s,540,1010,0,j[0]+j2[0],j[1]+j2[1]
    if i==13:return 1.48+.12*s,540,1190,0,0,0
    if i==14:return 1.16+.10*sm(dr(t,EV["mail"]-.06,.12)),540,980,0,0,0
    if i==15:return 1.60+.05*s,560,1190,0,0,0
    if i==16:return 1.04+.05*s,540,1010,0,0,0
    if i==17:return 1.02,540,960,.03*s,0,0
    if i==18:j=shake(t-EV["crash"]-.02,30,.4);j2=shake(t-EV["crack"],18,.3);return 1.40+.5*s,540,1220,.02,j[0]+j2[0],j[1]+j2[1]
    if i==19:return 1.0,540,960,0,0,0
    if i==20:j=shake(t-EV["ans"],14,.3);return 1.10+.10*sm(dr(t,EV["ask"],1.8)),540,1020,0,*j
    if i==21:j=shake(t-EV["off"]-.10,12,.25);j2=shake(t-EV["land"],16,.3);return 1.05+.03*sm(dr(t,EV["land"],.6))-.012*max(0,END-t)*0,540,990+20*sm(dr(t,EV["land"],.6)),0,j[0]+j2[0],j[1]+j2[1]
    return 1.05,540,1000,0,0,0
WHIP.update({3,6,7,10,16})
LP=(150,936)
def pocetak(c,t):
    """first and last picture: his legs stick out of the box, two friends look in"""
    ptw(c,B["office"]);h=t-EV["pop"];dk=sm(dr(t,EV["duck"],.22));L_=sm(dr(t,.62,.22));up=sk(t,EV["pop"],.24,.05,.16)*(1-dk)
    F=ex("wow",look=(.9,.45)) if h<0 else ex("grin",look=(.8,.1))
    for j,x in enumerate(LP):person(c,(x,GY),S,GOSP[j],t+j,F,fl=1-2*j,ra=(196,300-20*sin(t*3+j)) if h<0 else (190,150+24*sin(t*11+j)) if j else (196,300),rh="mah",seed=5+j,lean=.07 if h<0 else 0,head=.10 if h<0 else 0)
    def mid(c):
        if L_<1:noge_vire(c,t,1,430*L_)
        if up>.02:c.save();c.rectangle(-900,-1500,1800,1500-H2+4);c.clip();person(c,(10,-H2+800-470+560*(1-up)),1.0,HENRY,t,ex("grin",look=(.3+.5*sin(t*3),0)),ra=(206,60+30*sin(t*14)),rh="mah",la=(-130,430),seed=2,shad=0,nolegs=1,head=.06*sin(t*7));c.restore()
    kutija(c,t=t,lid=0,mid=mid,txt_=1)
    return SU(540,1100,640)
def scene(c,i,t):
    u=t-SH[i];d=(SH+[END])[i+1]-SH[i]
    if i==0:Lb("HE MAILED HIMSELF",540,300,112,t,-1,YL);return pocetak(c,t)
    if i==22:Lb("HE MAILED HIMSELF",540,300,112,t,END-.42,YL);return pocetak(c,t-END)
    if i==1:
        ptw(c,B["office"]);nz=EV["nails"];k=EV["lid"];q=cl((t-k+.16)/.16)**2;kutija(c,t=t,lid=1 if q>=1 else 0)
        if q<1:poklopac(c,BX,BY-H2*S-330*(1-q),-.10*(1-q))
        for j,x in enumerate(LP):
            nj=[z for m,z in enumerate(nz) if m%2==j];last=max([z for z in nj if z<=t],default=-9);nx=min([z for z in nj if z>t],default=99);h_=(sm((nx-t)/.10) if nx-t<.10 else sm(1-(nx-t-.10)/.18) if nx-t<.28 else 0) if nx<99 else 0;im=math.exp(-(t-last)*12) if last>0 else 0
            person(c,(x,GY),S,GOSP[j],t+j,ex("grin" if im<.3 else "flat",look=(.9,.5)),fl=1-2*j,ra=(200,214-150*h_+26*im),held=cekic(-h_),seed=5+j,lean=.05-.06*h_+.06*im,head=.08)
        for m,z in enumerate(nz):
            if t>z-.02:X=BX+(-1 if m%2==0 else 1)*(214-(m//2)*46);Y=BY-(H2+30)*S;obj(c,lambda:E(c,X,Y,9,5),hx("b8bcc8"),WL,3);krug(c,X,Y,(t-z)/.18,YL,8,12,56)
        prah(c,BX,BY-H2*S,t-k,230,90);Lb("NAILED SHUT",540,300,150,t,nz[0],YL);return SU(540,1080,640)
    if i==2:
        ptw(c,B["depot"]);k=EV["label"];h=t-k;sl=sm(dr(t,EV["slide"]+.42,.55));x=BX+900*sl**2;kutija(c,x,BY,t=t,peek=1,txt_=0,rot=0)
        if h>-.14:
            q=cl((h+.14)/.14)**2;c.save();c.translate(x,BY-30);z=S*(1.9-.9*q);c.rotate(-.05*q+.3*(1-q));c.scale(z,z);obj(c,lambda:c.rectangle(-196,-130,392,216),hx("fbf0d6"),hx("5a3a2a"),5,lambda:soft(c,180,90,200,110,hx("d8bc8a"),.7));txt(c,"MAIL",0,-66,96,RED);txt(c,"PHILADELPHIA",0,26,58,(1,1,1));c.restore()
        krug(c,BX,BY,h/.3,(1,.95,.8),16,290,390)
        if sl>.01:[tap(c,[(x-300-z*70,BY-60+z*70),(x-270,BY-60+z*70),(x-250,BY-60+z*70)],9,(1,1,1),.8,1,1) for z in range(3)]
        return DP(540,BY,560)
    if i in(3,4):
        ptw(c,B["depot"]);ck=EV["cough"];q=dr(t,ck,.12) if i==4 else 0;ov=EV["over"];st=i==4 and t>ov-.05
        if i==3:F=mixx(ex("grin",look=(.6,-.1)),ex("worry",look=(.9*sin(t*4),0)),dr(t,EV["slav"],.2));kutija(c,t=t,cut=1,F=F,ra=ap((250,330),(190,70+20*sin(t*12)),sk(t,EV["name"]-.1,.2,.1,.1)*(1-sm(dr(t,EV["slav"]-.2,.25)))),rh="mah",head=.05*sin(t*3))
        else:
            hc=math.exp(-abs(t-ck-.06)*9);kutija(c,t=t,cut=1,F=ex("shock" if hc>.35 else "worry",mo=.75*hc,lid=.7*(hc>.6),look=(.9,.1)) if not st else ex("worry",mo=0,look=(.95,-.1)),ra=ap((250,330),(64,96),sk(t,ck+.14,.12,.03,.1)),rh="mah",head=.10*hc)
            krug(c,BX+60,BY-90,(t-ck)/.3,YL,8,80,170);X=1300-1020*sm((t-SH[4]-.05)/(ck-SH[4]+.05));senke(c,X,t,1130)
        if i==3:Lb("HENRY BROWN",540,300,128,t,EV["name"],YL,EV["slav"]);Lb("VIRGINIA, 1849",540,410,70,t,EV["name"]+.2,CR,EV["slav"]);Lb("ESCAPING",540,300,160,t,EV["slav"],RED)
        else:Lb("*COUGH*",540,300,150,t,ck,OR,ov);Lb("SHHH!",540,300,190,t,ov,RED)
        return LT((.60,.55,.66),[(540,BY,520,(.52,.42,.24),0)],.40)
    if i==5:
        ptw(c,B["depot"]);k=EV["stamp"];h=t-k;kutija(c,s=S*(1+.05*math.exp(-max(0,h)*10)*(h>0)),t=t,txt_=0,peek=1);q=cl((h+.12)/.12)**2 if h>-.12 else 0
        if q>0:c.save();c.translate(BX,BY);z=S*(2.0-q);c.scale(z,z);txt(c,"THIS SIDE UP",0,40,76,hx("f0634a"));arrow(c,0,-98,1.0+.12*math.exp(-max(0,h)*4)*sin(h*16));c.restore()
        krug(c,BX,BY-20,h/.32,(1,.9,.7),16,280,400);return DP(540,BY,560)
    if i==6:
        ptw(c,B["depot"]);a0,b0=EV["lift"],EV["flip"]+.30;q=cl((t-a0)/(b0-a0));a=sm(q);z=sin(pi*q)**.8 if 0<q<1 else 0;o=.05*math.exp(-max(0,t-b0)*9)*sin((t-b0)*30)*(t>b0);wk=1-dr(t,a0-.12,.12)
        for j,x,fl in((0,150,1),(2,930,-1)):person(c,lambda t,x=x,fl=fl:(x-fl*260*(1-sm(dr(t,SH[6]-.05,a0-SH[6]-.02))),GY),S,RADN[j],t,ex("smile",look=(.9,.2),mo=.18) if t<b0+.10 else ex("grin",look=(.9,-.1)),fl=fl,ra=(214,330-170*z) if q<1 else (150,440-250*sk(t,b0+.10,.2,0,.2)),rh="mah",seed=3+j,lean=.07*z,walk=wk,head=.05*sin(t*8+j))
        kutija(c,BX,BY-200*z,rot=pi*a+o,t=t,peek=1,shad=0);shd(c,BX+20,GY,330-90*z,34);prah(c,BX,GY-10,t-b0,280);Lb("OOPS.",540,300,190,t,b0,RED);return DP(540,1050,700)
    if i in(7,8,9):
        ptw(c,B["deck"]);sx=8*sin(t*1.6);k=EV["burst"];sh_=EV["shout"];q8=sm(u/d) if i==8 else 0
        F=ex("shock",look=(.6*sin(t*6),0)) if i==7 else ex("shock",mo=.25+.3*q8,sho=1.0+.25*q8,look=(.12*sin(t*40),0)) if i==8 else mixx(ex("shout",mo=.9,look=(0,0)),ex("worry",mo=0,look=(.7*sin(t*3),.2)),dr(t,sh_+.25,.12))
        kutija(c,BX+sx,rot=pi+.012*sin(t*1.6),t=t,cut=1,F=F,tint=.16+.20*(i>7),kick=(.5+.5*sin(t*7)) if i==7 else 0,ra=(206,150+30*sin(t*8)) if i==7 else (150,40) if i==8 else ap((206,120),(60,98),sk(t,sh_+.22,.14,.04,.1)),rh="mah",head=.05*sin(t*7)*(i==7))
        if i==7:
            a=(t-SH[7])*11;q=bk((t-SH[7]-.05)/.25);sat(c,770,850,max(.01,.90*q),a);Lb("1 HOUR",540,300,190,t,EV["hour"],YL)
        if i==8:Lb("UPSIDE DOWN",540,300,136,t,SH[8]+.05,RED)
        if i==9:
            if t<EV["save"]+.02:Lb("DON'T SHOUT!",540,300,136,t,sh_+.10,RED)
            else:
                q=bk((t-EV["save"])/.3);bk_=t>EV["back"];c.save();c.translate(540,800);c.scale(q,q);obj(c,lambda:smooth(c,[(-340,-150),(-190,-262),(40,-240),(220,-270),(365,-140),(365,70),(230,170),(0,150),(-210,175),(-365,60)]),hx("fffaf0"),WL,6);[obj(c,lambda:E(c,-20-m*22,190+m*46,30-m*9,22-m*6),hx("fffaf0"),WL,5) for m in(0,1)];c.restore()
                if q>.8:
                    c.save();c.rectangle(200,600,680,352);c.clip();person(c,(400,1100),.47,RADN[1],t,ex("smile",look=(.9,.2)) if not bk_ else ex("angry",look=(.9,.2)),ra=(212,300) if not bk_ else (240,180),rh="mah" if not bk_ else "pok",seed=3,shad=0,nolegs=1);person(c,(670+(90*sm(dr(t,EV["back"]+.1,.5)) if bk_ else 0),1100),.47,HENRY,t,ex("smile",look=(.9,0)) if not bk_ else ex("sad",look=(.6,.7)),fl=-1,seed=2,shad=0,nolegs=1);c.restore();txt(c,"SAVED!" if not bk_ else "BACK TO VIRGINIA",540,602,58 if not bk_ else 54,GR if not bk_ else RED)
        return SE(540,1150,620) if i!=8 else LT((.62,.50,.58),[(600,1300,420,(.55,.30,.20),0)],.45)
    if i in(10,11):
        ptw(c,B["deck"]);t1=EV["stand"];ts=EV["sit1"];wk=1-dr(t,SH[10]+1.05,.15);wp=sk(t,t1-.1,.22,.1,.12)*(1-sm(dr(t,ts,.2)));se=i==11;L0=(.9,.5) if se else (.2,-.1)
        F0=ex("worry",t,1,look=L0,lid=.30,mo=.35) if i==10 and t>M[5]["s"]-.05 else ex("sad",look=(.7,.3),lid=.45) if not se else mixx(ex("flat",look=(.9,.3)),ex("grin",look=(.95,.6)),dr(t,EV["see"],.15))
        (lambda q:(c.save(),c.translate(748,BY-60),c.rotate(t*.3),[(c.rotate(2*pi/12),fillp(c,[(0,0),(-60,-900),(60,-900)],(1,.95,.6),.22*q)) for _ in range(12)],c.restore()))(sm(dr(t,EV["see"],.2)) if se else 0);kutija(c,748,rot=pi,t=t,peek=1);person(c,lambda t:(kf(t,[(SH[10]-.1,-160),(SH[10]+1.1,330,"out")]),GY),S,RADN[0],t,F0,walk=wk*.8*(i==10),seed=3,lean=.05+.05*sm(dr(t,ts,.25))*(i==10),la=(-110,400),ra=ap(ap((130,460),(64,20+12*sin(t*9)),wp),(206,250),sk(t,EV["see"],.2,.1,.15) if se else 0),rh="mah" if not se else "pok",sp=.7,head=.10*sin(t*2.4)*(i==10))
        person(c,lambda t:(kf(t,[(SH[10]-.1,-420),(SH[10]+1.3,118,"out")]),GY+14),S,RADN[1],t+1,ex("flat",look=(.8,.3),lid=.45) if not se else ex("wow",look=(.9,.5)),walk=(1-dr(t,SH[10]+1.25,.15))*.8*(i==10),seed=6,sp=.7,lean=.04)
        if i==10:
            for m in range(3):z=(t*1.1+m/3)%1;c.new_path();E(c,392+m*16+30*z,890+130*z*z,8,12);c.set_source_rgba(.65,.88,1,.9*(1-z)*(t>t1));c.fill()
            Lb("2 HOURS STANDING",540,300,106,t,g(5,"two"),YL,ts);Lb("NEEDS A SEAT",540,300,136,t,ts,OR)
        else:
            q=sm(dr(t,EV["see"],.2));Lb("A SEAT!",540,300,190,t,EV["see"],YL)
        return SE(560,1060,700)
    if i in(12,13,14,15):
        ptw(c,B["deck"]);a0,b0=EV["push"],EV["over2"]+.12;v=cl((t-a0)/(b0-a0)) if i==12 else 1;a=v*v*(3-2*v);kk=EV["seat"];on=i>12 or t>kk-.14;jq=cl((t-kk+.14)/.14) if i==12 else 1;dn=8*math.exp(-max(0,t-kk)*8)*(t>kk);br=EV["brea"]
        if i==12:F=ex("shock",look=(.7*sin(t*9),0)) if t<b0+.3 else ex("wow",look=(.3,-.8))
        elif i==13:h=t-br;F=ex("laugh",mo=.7,lid=.9) if h<.0 else mixx(ex("smile",mo=.35,lid=.85),ex("smile",lid=.4,look=(.2,0)),dr(t,br+.5,.3))
        elif i==14:F=ex("wow",mo=.0,look=(.8*sin(t*2.2),-.9)) if t<EV["mail"]+.1 else ex("flat",look=(.0,.0),lid=.35)
        else:F=ex("smug",look=(.0,.0),lid=.3)
        nd=EV["wrong"];rp=pi+pi*a+(.05*sin((t-b0)*26)*math.exp(-max(0,t-b0)*9) if t>b0 else 0) if i==12 else 0
        kutija(c,BX,BY-150*sin(pi*v)*(i==12)+dn,rot=rp,t=t,cut=1,F=F,tint=.34*(1-sm((t-b0)/2.5)) if i<14 else 0,kick=sin(pi*v)*(i==12),shad=0,ra=(250,330) if i!=15 else ap((250,330),(214,210),sk(t,nd,.2,.1,.15)),la=None if i!=15 else ap((-150,440),(-60,330),sk(t,nd,.2,.1,.15)),rh="mah" if i==15 else "mir",head=.10*sin(pi*cl((t-nd)/.7)) if i==15 else 0);shd(c,BX+20,GY,350,34)
        if i==12:prah(c,BX,GY-10,t-b0,290)
        if on:
            tp=BY-(H2+22)*S-170*(1-jq)**1+dn
            if i==14:tk=t>EV["think"]-.1;ml=t>EV["mail"]-.05;F0=ex("smile",t,t<M[8]["e"],look=(.9,.1)) if not ml else ex("wow",look=(.9,0),mo=0);F1=ex("calm",look=(.9,.1)) if not tk else ex("flat",look=(-.3,-.8),lid=.2) if not ml else ex("flat",look=(.5,0),lid=.45,mo=.35 if t<M[10]["e"] else 0)
            else:F0,F1=ex("smile",lid=.5),ex("smile",lid=.3)
            for j,x in enumerate((BX-168,BX+176)):
                k_={}
                if i==14 and j==0 and t<M[8]["e"]+.1:k_=dict(ra=(150,520),rh="pok")
                if i==14 and j==1 and EV["think"]-.1<t<EV["mail"]-.05:k_=dict(ra=(44,176),rh="pok")
                if i==14 and j==1 and t>=EV["mail"]-.05:k_=dict(ra=(200,330),rh="mah",la=(-180,330),lh="mah")
                sedi(c,x,j,t,(F0,F1)[j],top=tp+2*sin(t*2+j),lean=.03*sin(t*1.7+j),head=(.12 if i==14 and j==1 and EV["think"]<t<EV["mail"] else 0),**k_)
            if i==14 and EV["think"]<t<EV["mail"]-.05:[(c.new_path(),E(c,672+m*46,318,14,14),c.set_source_rgb(*hx("fffaf0")),c.fill_preserve(),c.set_source_rgb(*WL),c.set_line_width(5),c.stroke()) for m in range(int((t-EV["think"])*3.6)%4)]
        else:
            pu=sk(t,a0,.18,.14,0);[person(c,(x+fl*30*pu,GY),S,RADN[j],t,ex("angry" if v>0 else "smile",look=(.9,.2),mo=.1),fl=fl,ra=(214,300-130*sin(pi*v)),rh="mah",seed=3+j,lean=.09*pu) for j,x,fl in((0,148,1),(1,936,-1))]
        if i==13:[tap(c,[(BX+70+q*26+40*z,BY-110-30*z),(BX+96+q*26+52*z,BY-122-34*z),(BX+124+q*26+66*z,BY-112-40*z)],9,(1,1,1),.8*(1-z),.4,.4) for q in range(3) for z in[((t-br)*1.4+q/3)%1] if t>br];Lb("FINALLY AIR",540,300,150,t,br,hx("9fdcf5"))
        if i==15:Lb("NOT WRONG",540,300,160,t,nd,YL)
        return SE(540,1080,640) if i not in(13,15) else LT((.66,.60,.76),[(540,BY,480,(.48,.38,.22),0)],.40)
    if i in(16,17):
        dxx=(t-SH[16])*420 if t<EV["stop"] else 420*(EV["stop"]-SH[16]);ptw(c,B["street"],dxx-240);WY=1206;v=dxx/84;bo=5*abs(sin(t*16))*(t<EV["stop"]);th=EV["throw"];h=t-th;kx,ky,kr=600,WY-H2*S-4-bo,pi
        if i==16 or h<0:
            kola(c,600,WY-bo,t,v);kutija(c,kx,ky,rot=0,t=t,peek=1,shad=0)
        if i==16 or h<0:
            cf=t>EV["careful"]-.1;wh=t>EV["who"]-.05
            person(c,(120,GY+16),S,RADN[1],t,ex("shout",t,t<M[13]["e"] and cf,look=(.9,-.2)) if cf and not wh else ex("worry",look=(.9,-.1)),ra=ap((140,440),(230,190),sk(t,EV["careful"],.2,.1,.15)) if cf else None,rh="pok" if not wh else "mah",la=ap((-140,440),(-60,190),sk(t,EV["careful"],.2,.1,.15)) if cf else None,lh="mah",seed=6)
            hd=sk(t,th-.35,.22,.06,.1) if t>th-.45 else 0;person(c,(980,GY+10),S,RADN[2],t,ex("flat",look=(.8,0),lid=.4,mo=.3 if wh and t<M[14]["e"] else 0) if not hd else ex("angry",look=(.9,-.2)),fl=-1,ra=ap(ap((140,440),(200,300),sk(t,EV["who"],.2,.1,.15) if wh else 0),(236,120),hd),rh="mah",la=ap(ap((-140,440),(-200,300),sk(t,EV["who"],.2,.1,.15) if wh else 0),(60,130),hd),lh="mah",seed=7,lean=.06*hd)
            Lb("\"CAREFUL!\"",540,300,150,t,EV["careful"],YL,EV["who"]);Lb("\"WHO CARES.\"",540,300,140,t,EV["who"],RED)
        else:
            kola(c,600,WY,t,v);person(c,(980-40*h,GY+10),S,RADN[2],t,ex("angry",look=(.9,-.2),mo=.3),fl=-1,ra=(240,60),rh="mah",la=(150,20),lh="mah",seed=7,lean=.12);person(c,(120,GY+16),S,RADN[1],t,ex("shock",look=(.9,-.5)),ra=(190,40),rh="mah",la=(-180,60),lh="mah",seed=6,air=.5,shad=GY+20)
            D=EV["crash"]-th;q=cl(h/D);X=600-120*q;Y=ky-2300*q*(1-q)*.62+(BY-ky)*q*q;kutija(c,X,Y,rot=pi*3*q,t=t,peek=1,shad=0,txt_=1);shd(c,X,GY,200+120*q*q,30);[tap(c,[(X-40+m*50,Y+200),(X-20+m*60,Y+260),(X+m*70,Y+330)],8,(1,1,1),.6,.4,.4) for m in range(3)] if q>.5 else 0
        return SU(540,1060,700)
    if i==18:
        k=EV["crack"];bl=EV["black"];ptw(c,B["street"],0);q=dr(t,bl,.55);h=t-EV["crash"];kutija(c,BX,BY-40*abs(sin(h*9))*math.exp(-h*6),rot=pi+.06*math.exp(-h*6)*sin(h*30),t=t,cut=1,F=ex("shock",look=(.5,0),mo=.8) if t<k+.12 else mixx(ex("worry",mo=.3,lid=.5),ex("sleep",mo=.25),dr(t,k+.4,.5)),tint=.2,lean=.50+.16*(t>k)*math.exp(-(t-k)*8),head=.42*sm(dr(t,k,.10)),ra=(250,330),rh="mah");prah(c,BX,GY-10,h,300,170)
        if t>k:oblik(c,630,1280,170*bk((t-k)/.12)*max(0,1-(t-k)/.45)+.1,(1,.92,.5));txt(c,"CRACK!",620,1130,90,RED,k=bk((t-k)/.15)) if t<k+.75 else 0
        c.save();c.identity_matrix();c.set_source_rgba(0,0,0,sm(q));c.paint();c.restore();return LT((.70,.62,.68),[(540,BY,560,(.40,.30,.18),0)],.45)
    if i==19:
        c.save();c.identity_matrix();c.set_source_rgb(.02,.01,.03);c.paint();c.restore();q=bk((t-SH[19]-.05)/.3);sat(c,540,800,max(.01,1.7*q),(t-SH[19])*18);z=dr(t,SH[19]+.1,d-.2);[tap(c,[(170+m*50,1190),(184+m*50,1190),(198+m*50,1190)],8,hx("8a7a94"),1,1,1) for m in range(15)];tap(c,[(170,1190),(170+370*z,1190),(170+740*z+1,1190)],10,YL,1,1,1);[(c.new_path(),E(c,x,1190,17,17),c.set_source_rgb(*cc),c.fill()) for x,cc in((170,RED),(910,GR))];txt(c,"VIRGINIA",215,1255,50,CR);txt(c,"PHILADELPHIA",850,1255,50,CR);kutija(c,170+740*z,1190-16-H2*.26-34*abs(sin(t*9)),s=.26,rot=.12*sin(t*9),t=t,shad=0);Lb("27 HOURS LATER",540,420,120,t,SH[19]+.1,YL);return LT((.8,.75,.85),[(540,900,520,(.4,.3,.15),0)],.2)
    if i==20:
        ptw(c,B["office"]);kn=EV["knock"];kb=max(math.exp(-abs(t-z)*22) for z in kn);h=t-EV["ans"];sc=h>0;jp=74*sin(pi*cl(h/.36)) if sc else 0;wt_=EV["says"]<t<EV["ans"]
        kutija(c,BX,BY-8*kb-(14*abs(sin(h*14))*math.exp(-h*4) if sc else 0),rot=.018*sin(t*40)*(0<h<.4),t=t,peek=sc)
        for j,x in enumerate(LP):
            nk=j==0 and kn[0]-.25<t<kn[2]+.2;F=ex("shock",look=(.9,.4)) if sc else ex("worry",t,j==0 and EV["ask"]<t<M[18]["e"],look=(.9,.5)) if not wt_ else ex("worry",mo=0,look=(.95,.5))
            person(c,(x+(-26 if j==0 else 26)*dr(t,EV["ans"],.2)+(12 if j==0 else -12)*wt_,GY-jp*(1 if j==0 else .8)),S,GOSP[j],t+j,F,fl=1-2*j,ra=(190,70) if sc else (212,280-80*(1-kb)) if nk else (60,120) if wt_ and j==0 else (200,330) if j==0 else None,rh="mah" if sc or not nk else "fist",la=(-186,90) if sc else None,lh="mah",seed=5+j,lean=-.07*sc+.10*(not sc)*(j==0)+.06*wt_,air=jp/90,shad=GY+4,head=.10*(not sc))
        [krug(c,BX-200,BY-H2*S-20,(t-z)/.2,YL,8,20,80) for z in kn];Lb("KNOCK KNOCK",540,300,150,t,kn[0],YL,EV["ask"])
        if sc:bubble(c,560,700,560,170,BX,BY-H2*S-40,["ALL RIGHT."],100,RED,cl(h/.25))
        return SU(540,1060,640)
    if i==21:
        ptw(c,B["office"]);kf_=EV["off"];up=sk(t,EV["up"],.28,.12,.16);fl=EV["fall"];ft=dr(t,fl,EV["land"]-fl);gone=t>EV["land"];h=t-kf_;hh=t-EV["land"]
        c.save();c.translate(BX,820);c.rotate(t*.08);[(c.rotate(2*pi/14),fillp(c,[(0,0),(-110,-1500),(110,-1500)],(1,.96,.66),.20*cl(up)*(1-ft))) for _ in range(14)];c.restore()
        dz=t>EV["out"]-.02;F_=ex("wow",look=(.9,.45)) if gone else ex("shock",look=(.9,-.1)) if dz else ex("laugh" if int(t*3)%2 else "grin",look=(.9,-.2)) if up>.5 else ex("wow",look=(.9,.3))
        for j,x in enumerate(LP):person(c,(x,GY),S,GOSP[j],t-(END if gone else 0)+j,F_,fl=1-2*j,ra=ap((196,300),(196,40+20*sin(t*11+j)),cl(up)*(1-dz)) if not gone else (196,300-20*sin((t-END)*3+j)),rh="mah",la=(-186,60) if up>.5 and not dz else None,lh="mah",seed=5+j,lean=.07 if gone else 0,head=.10 if gone else 0)
        def mid(c):
            if gone:noge_vire(c,t-END,1+1.2*math.exp(-hh*5),40*math.exp(-hh*6)*sin(hh*20));return
            if up<.02 and t<EV["up"]-.2:return
            c.save();c.rectangle(-900,-1500,1800,1500-H2+4);c.clip();c.translate(10,-H2);c.rotate(-.55*ft);c.translate(-10,H2);wob=.10*sin((t-EV["out"])*9)*dz;person(c,(10,-H2+800-470+560*(1-up)+620*ft**2),1.0,HENRY,t,ex("grin",look=(.3,0)) if not dz else ex("flat",lid=.55+.4*ft,mo=.25,look=(.5*sin(t*13),-.5)),ra=ap(ap((130,430),(200,20),sk(t,EV["free"]-.35,.22,.1,.14)),(170,400),dr(t,EV["out"],.2)),rh="mah",la=ap(ap((-130,430),(-200,20),sk(t,EV["free"]-.35,.22,.1,.14)),(-170,400),dr(t,EV["out"],.2)),lh="mah",seed=2,shad=0,nolegs=1,lean=wob,head=wob*1.5,blink=not dz);c.restore()
        kutija(c,t=t if not gone else t-END,lid=0 if h>0 else 1,mid=mid,peek=h<0)
        if 0<h<1.1:poklopac(c,BX-420*h,BY-H2*S-1500*h+1900*h*h,-5*h)
        if h>0:prah(c,BX,BY-H2*S,h,230,100)
        if dz and not gone:zvezde(c,BX+10,BY-(H2+560)*S+40*ft,t)
        if gone:prah(c,BX,BY-H2*S,hh,200,110)
        Lb("FREE!",540,290,230,t,EV["free"]-.3,YL,EV["out"]);return SU(540,1040,640) if not gone else SU(540,1100,640)
# LIKE, SHARE, FOLLOW in the pause between the last line and the loop line (lik/pauza.py makes the pause)
import lik as lik_
from lss import lss
E3=M[-2]["e"];W3=(E3+.12,E3+.36,E3+.60);scene_=scene
def scene(c,i,t):
    if E3<t<M[-1]["s"]:lik_.TX.append((lambda c,tt:lss(c,t,W3,M[-1]["s"]-.34,540,190,.86,1,"FOLLOW"),0,0,0,t,0,0,0))
    return scene_(c,i,t)
if __name__=="__main__":
    json.dump(dict(EV,SH=SH),open("ev.json","w"));go(scene,SH,cam)
