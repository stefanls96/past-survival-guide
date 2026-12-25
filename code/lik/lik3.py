"""approved 2D look for every costume: same person() call as lik.py, new body, joints, walk and cloth that follows"""
from telo2 import *
import telo2 as T2
GOLD=hx("e0b254")
def sk(t,t0,d=.30,pre=.14,am=.13,over=1.0):
    """0 -> small move back -> 1 with overshoot -> rest. this is what makes a move feel alive"""
    if t<t0-pre:return 0.
    if t<t0:u=(t-t0+pre)/pre;return -am*sin(pi*u*.5)**2
    u=(t-t0)/d
    if u>4:return 1.
    return 1-(1+am)*math.exp(-4.2*u)*cos(over*5.0*u)
def kos(side,W_,tg):
    """two-bone arm: hand target -> elbow and wrist"""
    S=(side*100*W_,204);l1,l2=146,163;dx,dy=tg[0]-S[0],tg[1]-S[1];d=max(60,min(l1+l2-6,hyp(dx,dy)));n=hyp(dx,dy) or 1;ux,uy=dx/n,dy/n;a=(l1*l1-l2*l2+d*d)/(2*d);h=max(0,l1*l1-a*a)**.5;c1=(S[0]+ux*a-uy*h,S[1]+uy*a+ux*h);c2=(S[0]+ux*a+uy*h,S[1]+uy*a-ux*h);E_=max((c1,c2),key=lambda q:side*q[0]+1.05*q[1]);Hx,Hy=S[0]+ux*d,S[1]+uy*d;v=hyp(Hx-E_[0],Hy-E_[1]) or 1;return S,E_,(E_[0]+(Hx-E_[0])/v*126,E_[1]+(Hy-E_[1])/v*126),(Hx,Hy)
def noge3(c,P,wk,ph,air,out=1):
    lc=P.get("leg",hx("6a5648"));bc=P.get("boot",hx("7a4e34"));L=mx.LW
    for k in(-1,1):
        f=ph+(k>0)*pi;fx=k*46+6+wk*64*cos(f);up=wk*max(0,sin(f))*40+air*(26+20*(k>0));pt_=wk*(.42*max(0,sin(f))*cos(f+.9)-.12*cos(f)*(sin(f)<0))+air*.38;d=-1 if(k<0 and out and wk<.05 and air<.05)else 1;kn=(k*48+(fx-k*46)*.55+up*.55,650-up*.45);an_=(fx,752-up)
        Q=cen((k*42,560),kn,an_,14,.6);U,V=sides(Q,lambda u:52-12*u);obj(c,lambda:([c.line_to(*q) for q in U],[c.line_to(*q) for q in V[::-1]],c.close_path()),lc,lin(lc),L,lambda:(crta(c,[(q[0]-13,q[1]) for q in Q],22,shc(lc,.5),.55),[crta(c,[(Q[i][0]-22,Q[i][1]-4),(Q[i][0]+22,Q[i][1]+6)],2.2,shc(lc,.6),.6) for i in(5,8,11)]))
        c.save();c.translate(*an_);c.rotate(pt_*d);c.scale(d,1)
        def bt():path(c,[(-28,-40),(-32,8,-32,44,-25,48),(56,48),(72,46,68,28,52,22),(36,16,30,0,30,-40)]);c.close_path()
        obj(c,bt,bc,lin(bc),L,lambda:(soft(c,-24,20,30,46,shc(bc,.6),.9),soft(c,48,30,14,6,lic(bc,.75),.85),crta(c,[(-34,10),(0,16),(34,8)],8,shc(bc,.5)),crta(c,[(44,24),(49,36),(47,48)],L*.6,lin(bc)),fillp(c,[(-40,41),(90,41),(90,60),(-40,60)],dkn(bc,.45))));obj(c,lambda:smooth(c,[(-33,-46),(0,-42),(34,-47),(36,-32),(0,-28),(-35,-31)]),lic(bc,.25),lin(bc),L*.8);c.restore()
def halja(c,P,a,b,t=0):
    k=P["top"];col=P["col"];L=mx.LW;ln=lin(col);W_=P.get("fat",1);hem=P.get("hem",dict(tunic=636,dress=764,coat=716,apron=650,shirt=500,toga=690).get(k,636));hw=(118+max(0,hem-400)*(.27 if k=="dress" else .19))*(.5+.5*W_);my=(400+hem)/2
    def pp():
        path(c,[(-40,138),(-60,156,-84,162,-100*W_,169),(-116*W_,190,-118*W_,220,-112*W_,240),(-106*W_,290,-101*W_,330,-99*W_,382),(-103*W_,430,-hw*.88+a*.5,my+30,-hw+a,hem-2+b*.3)]);n=5
        for i in range(n):x0=-hw+2*hw*i/n;x1=-hw+2*hw*(i+1)/n;d=17+5*sin(i*2.1+a*.05);c.curve_to(x0+(x1-x0)*.3+a,hem+d+b*.6,x0+(x1-x0)*.72+a,hem+d+b*.6,x1+a,hem+(2 if i<n-1 else -4)+b*.3)
        path_=[(hw*.88+a*.5,my+30,104*W_,430,101*W_,382),(103*W_,330,108*W_,290,114*W_,240),(120*W_,220,118*W_,190,102*W_,169),(88,162,66,156,50,138)];[c.curve_to(*q) for q in path_];c.close_path()
    def tr(dy,w_,cc,al=1,ds=None):
        c.new_path();c.move_to(-hw+a-8,hem-dy)
        for i in range(5):x0=-hw+2*hw*i/5;x1=-hw+2*hw*(i+1)/5;c.curve_to(x0+(x1-x0)*.3+a,hem+14-dy+b*.6,x0+(x1-x0)*.72+a,hem+14-dy+b*.6,x1+a+(8 if i==4 else 0),hem-dy)
        c.set_source_rgba(*cc,al);c.set_line_width(w_)
        if ds:c.set_dash(ds)
        c.stroke();c.set_dash([])
    def sh():
        if k in("tunic","dress"):tr(26,13,P.get("trim",lic(col,.42)))
        if k=="dress":[tr(150-q*52,3,shc(col,.5),.35) for q in(0,1)]
        senka(c,[(-hw-60,150),(-80*W_,150),(-86,250,-62*W_,330,-70*W_,390),(-84,470,-hw*.62+a*.5,my+40,-hw*.60+a,hem+40),(-hw-60+a,hem+40)],col,.52)
        soft(c,84*W_,330,34,130,lic(col,.5),.35);soft(c,hw*.62+a*.5,my+40,40,140,lic(col,.5),.28)
        for x0,x1,w_ in((-30,-.24,15),(22,.10,12),(62,.50,15),(88,.80,10)):tap(c,[(x0*W_,404),(x0*W_*.5+hw*x1*.5+a*.5,my+20),(hw*x1+a,hem+30)],w_,shc(col,.52),.75,0,1)
        [nabor(c,Q,10,col) for Q in([(94*W_,250),(80*W_,274),(76*W_,304)],[(-92*W_,250),(-78*W_,276),(-74*W_,306)],[(86*W_,350),(60,362),(34,360)])]
        if k=="coat":tr(10,20,hx("6e584c"))
    obj(c,pp,col,ln,L,sh)
    if k in("tunic","shirt","dress"):
        obj(c,lambda:(path(c,[(-20,150),(8,160,30,160,48,150),(34,196,24,222,14,246),(2,222,-10,190,-20,150)]),c.close_path()),hx("f3e8d2"),ln,L*.8,lambda:soft(c,-6,160,20,50,hx("b8a490"),.7));[(crta(c,[(-6+q*4,176+q*20),(30-q*4,188+q*20)],2.8,hx("5a3a26")),crta(c,[(30-q*3,174+q*20),(-3+q*4,190+q*20)],2.8,hx("5a3a26"))) for q in range(3)]
    if k!="coat" and (hem>520):
        bt=P.get("belt",hx("6a4128"))
        if k=="dress":tap(c,[(-102*W_,384),(0,402),(103*W_,382)],15,shc(col,.6),1,1,1)
        else:
            obj(c,lambda:(path(c,[(-103*W_,384),(-50,400,50,400,105*W_,382),(107*W_,410),(50,428,-50,428,-104*W_,412)]),c.close_path()),bt,lin(bt),L*.85,lambda:(soft(c,-90,404,60,40,shc(bt,.6),.85),crta(c,[(-104*W_,391),(0,404),(106*W_,389)],1.8,lic(bt,.6),.6)));obj(c,lambda:c.rectangle(2,392,32,33),GOLD,hx("4a3010"),L*.7,lambda:soft(c,8,398,14,10,(1,1,.85),.8));c.rectangle(11,401,14,15);c.set_source_rgb(*shc(bt,.3));c.fill()
            if k=="tunic":obj(c,lambda:(path(c,[(-78,412),(-40,416),(-34,440,-34,462,-58,466),(-86,464,-86,440,-78,412)]),c.close_path()),mix(bt,(.8,.6,.4),.25),lin(bt),L*.8,lambda:(soft(c,-76,456,24,22,shc(bt,.5),.8),));k and k=="tunic" and (crta(c,[(-80,430),(-58,438),(-38,430)],2.4,lin(bt)),c.new_path(),E(c,-58,438,4,4),c.set_source_rgb(*GOLD),c.fill())
    if k=="apron":
        w_=hx("f3ead6");obj(c,lambda:(path(c,[(-58,250),(-20,262,24,262,62,250),(66,330,72,380,80,400),(92,470,100+a*.6,540,104+a,hem-22+b),(60+a,hem-6+b,0+a,hem-14+b,-40+a,hem-4+b),(-72+a,hem-6+b,-92+a,hem-14+b,-100+a,hem-22+b),(-96+a*.6,540,-86,470,-74,400),(-66,370,-60,320,-58,250)]),c.close_path()),w_,lin(w_),L,lambda:(senka(c,[(-130,240),(-44,240),(-40,340,-50,420,-64+a,hem+10),(-140,hem+10)],w_,.40),folds(c,[[(-6,430),(-12,520),(-6+a,hem)],[(46,430),(54,520),(62+a,hem)]],hx("d8cab6"),9),soft(c,60,520,18,14,hx("c89a6a"),.5),soft(c,-20,470,12,10,hx("c89a6a"),.45)));[tap(c,[(x,252),(x*.8+2,205),(x*.62+4,160)],9,w_,1,1,1) for x in(-54,58)];obj(c,lambda:(path(c,[(-22,440),(46,440),(42,506),(-18,506)]),c.close_path()),lic(w_,.2),lin(w_),L*.7);tap(c,[(-76,402),(2,418),(82,400)],8,hx("d8cab6"),1,1,1)
    if k=="coat":
        fr=hx("7a6254")
        for d in(-1,1):
            obj(c,lambda:(path(c,[(14+d*8,176),(14+d*44,170),(14+d*40,330,14+d*34+a*.4,520,14+d*44+a,hem+12+b*.6),(14+d*8+a,hem+16+b*.6),(14+d*10+a*.4,520,14+d*8,330,14+d*8,176)]),c.close_path()),fr,lin(fr),L*.8,lambda:[crta(c,[(14+d*(12+(q*7)%26)+a*(q/22.)**2,190+q*25),(14+d*(16+(q*7)%26)+a*(q/22.)**2,200+q*25)],2.6,lic(fr,.4) if q%2 else shc(fr,.5),.8) for q in range(22)])
        for w__,cc in((15,hx("6a4310")),(9,hx("e8bd52"))):c.new_path();path(c,[(-82*W_,190),(-62,316,70,330,92*W_,190)]);c.set_source_rgb(*cc);c.set_line_width(w__);c.set_dash([13,5]);c.stroke();c.set_dash([])
        obj(c,lambda:E(c,10+a*.2,304,25,25),hx("e8bd52"),hx("5a3a10"),L,lambda:(soft(c,18,296,10,10,(1,1,.9),.9),crta(c,[(10,290),(10,318)],3,hx("8a5a14")),crta(c,[(-2,304),(22,304)],3,hx("8a5a14"))))
def okovr(c,P):
    """collars and shawls sit over the sleeves"""
    L=mx.LW;k=P["top"];W_=P.get("fat",1)
    if k=="coat":
        w_=hx("f8f2e4");obj(c,lambda:(path(c,[(-78,128),(-108,160,-112,190,-104,216),(-66,226,-24,214,8,190),(38,212,78,222,112,212),(118,186,110,156,84,128),(40,162,-32,164,-78,128)]),c.close_path()),w_,lin(w_),L,lambda:(soft(c,-96,196,60,50,hx("b8aca4"),.9),[crta(c,[(-92+q*24,208+3*sin(q)),(-80+q*22,186)],2,hx("c4b8ac"),.8) for q in range(9) if q!=4]));[line(c,[(10,190),(6+d*10,222),(4+d*14,244)],L*.8,hx("8a7c74")) for d in(-1,1)]
    elif k=="dress":
        s_=P.get("sal",hx("e8dcc6"));obj(c,lambda:(path(c,[(-66,132),(-104*W_,158,-122*W_,190,-122*W_,232),(-80,250,-30,262,8,286),(44,262,88,248,122*W_,230),(122*W_,190,104*W_,158,74,132),(40,168,-24,168,-66,132)]),c.close_path()),s_,lin(s_),L,lambda:(senka(c,[(-140,120),(-60,120),(-76,190,-60,240,-40,300),(-140,300)],s_,.42),[tap(c,q,8,shc(s_,.5),.6,0,1) for q in([(-40,160),(-30,210),(2,270)],[(60,160),(44,210),(12,270)])]));obj(c,lambda:E(c,8,272,12,12),GOLD,hx("4a3010"),L*.7)
    elif k in("apron","tunic","shirt"):
        w_=P.get("collar",hx("f3e8d2"));obj(c,lambda:smooth(c,[(-58,132),(-36,158),(-8,166),(14,160),(40,166),(62,154),(78,130),(56,142),(14,150),(-34,144)]),w_,lin(w_),L*.85)
def plast3(c,P,a,b,yb,opn=0):
    m=P["mantle"];ln=lin(m);L=mx.LW;W_=P.get("fat",1);w_=(104+(yb-150)*.245)*W_
    def cp(d=0):path(c,[(-78,130),(-126*W_,148,-150*W_,186,-160*W_,240),(-w_*.92+a*.3,(240+yb)/2,-w_+a*.8,yb-90,-w_+a,yb-d+b*.4),(-w_*.74+a,yb+30-d+b,-w_*.5+a,yb+14-d+b,-w_*.3+a,yb+28-d+b),(-w_*.1+a,yb+40-d+b,w_*.1+a,yb+22-d+b,w_*.3+a,yb+30-d+b),(w_*.54+a,yb+20-d+b,w_*.74+a,yb+32-d+b,w_+a,yb-4-d+b*.4),(w_+a*.8,yb-90,w_*.92+a*.3,(240+yb)/2,160*W_,240),(150*W_,186,128*W_,148,84,128)])
    H=yb-200
    obj(c,lambda:(cp(),c.close_path()),m,ln,L,lambda:(senka(c,[(-w_-60,150),(-104,160),(-126,240,-w_*.62+a*.4,(240+yb)/2,-w_*.62+a,yb+60),(-w_-60+a,yb+60)],m,.55),[tap(c,[(x*.5,214),(x*.8+a*.4,214+H*.5),(x+a,yb+34)],wd,shc(m,.55),.8,0,1) for x,wd in((-84*W_,16),(-32,14),(74,13),(122*W_,16))],soft(c,w_*.72,(240+yb)/2,34,H*.4,lic(m,.45),.6),c.set_dash([13,9]),c.new_path(),cp(22),c.set_source_rgba(*lic(m,.8),.8),c.set_line_width(3),c.stroke(),c.set_dash([])))
    line(c,[(24,216),(30,214+H*.35),(28+a*.5,214+H*.7),(34+a,yb+26)],L*.9,ln)
def monm(c,P,a,b):
    """knitted cap"""
    col=P.get("hcol");L=mx.LW;ln=lin(col);w=P.get("w",1);obj(c,lambda:(path(c,[(-92*w,-52),(-108*w,-118,-66,-170,-10+a*.2,-176),(40+a*.3,-184,104*w,-140,92*w,-54)]),c.close_path()),col,ln,L,lambda:(senka(c,[(-140,-30),(-140,-200),(-30,-200),(-66,-130),(-62,-30)],col,.5),[crta(c,[(-70+q*26,-60),(-54+q*20+a*.1,-120),(-22+q*7+a*.2,-168)],2.6,shc(col,.5),.6) for q in range(6)],soft(c,60,-120,24,36,lic(col,.5),.5)));obj(c,lambda:E(c,-4+a*.35,-180+b*.1,17,16),lic(col,.3),ln,L*.9)
    obj(c,lambda:(path(c,[(-98*w,-66),(-50,-92,50,-94,97*w,-68),(102*w,-50,100*w,-38,95*w,-32),(50,-56,-46,-54,-96*w,-26),(-103*w,-40,-102*w,-54,-98*w,-66)]),c.close_path()),lic(col,.28),ln,L,lambda:[crta(c,[(-88*w+q*18,-74+6*sin(q*.4)),(-88*w+q*18,-34)],2.4,shc(col,.45),.55) for q in range(11)])
def person(c,pos,s,P,t,F=None,fl=1,walk=0,la=None,ra=None,lh="fist",rh="fist",lean=0,sq=1,seed=1,shad=1,half=0,held=None,air=0,head=0,blink=True,lr=None,rr_=None,nolegs=0,sit=0,kasni=0,heldl=None,sp=1):
    if P["top"] not in("tunic","dress","coat","apron","shirt"):raise ValueError(P["top"])
    p=pos(t) if callable(pos) else pos;a,b=lag(pos,t) if callable(pos) else (0,0);a=a/s*.8*fl;b=b/s*.6;F=dict(F or ex("calm"));P=dict(P,noneck=1);W_=P.get("fat",1)
    if blink and (t*.83+seed*1.37)%2.9<.11:F["lid"]=1
    a+=3*sin(t*1.9+seed)+kasni;LWs(s);mx.LW*=1.05;x,g=p;c.save();c.rectangle(x-620*s,g-1160*s,1240*s,1300*s);c.clip();L=mx.LW
    if shad and not nolegs:soft(c,x+6*s,shad if shad>1 else g+4*s,170*s,24*s,(.12,.07,.16),.58)
    wk=abs(walk);ph=t*10.5*sp+seed*1.7;bob=-abs(cos(ph))*13*wk;c.translate(x,g);c.scale(fl*s/math.sqrt(sq),s*sq);c.translate(0,-800)
    if not nolegs:noge3(c,P,wk,-ph,air,out=0 if P.get("mantle") else 1)
    c.translate(0,bob);br=2.4*sin(t*2.1+seed);c.translate(0,440);c.rotate(lean+.008*sin(t*1.1+seed*2)+wk*.035);c.translate(0,-440);sw=sin(ph+pi/2)*wk
    sk_=P["skin"];nk=mix(sk_,(.70,.32,.34),.36);col=P["col"];cu=hx("f3e8d2");hc=.95
    obj(c,lambda:(path(c,[(-38,84),(-37,110,-38,130,-46,156),(-10,180,40,180,64,156),(52,130,48,110,48,84)]),c.close_path()),nk,dkn(sk_,.36),L);halja(c,P,a,b,t)
    K=P.get("mantle");yb=P.get("clk",430)
    def kd(q,side):
        h=lh if side<0 else rh;tg=q
        if q is None:return "mir"
        if h in("pok","mah","drz","mir"):return h
        if h=="open":return "mah"
        return "mir" if q is None or q[1]>400 else "drz"
    ho=held
    for side,tg in((-1,la),(1,ra)):
        if tg is None:
            if K:continue                                       # arms rest inside the cloak
            if wk>.05:tg=(side*(128*W_)+sw*70*(1 if side<0 else -1),462-abs(sw)*20)
            elif P["top"]=="dress":tg=(side*(-14)+10,408+4*sin(t*1.7+seed))
            elif P["top"]=="apron" and side<0:tg=(-84,372)
            else:tg=(side*132*W_,478)
        S,El,Wr,Hn=kos(side,W_,tg);k_=kd(la if side<0 else ra,side)
        if side>0 and held:held(c,Hn[0],Hn[1],a,b);k_="drz"
        if side<0 and heldl:heldl(c,Hn[0],Hn[1],a,b);k_="drz"
        rukav(c,side,S,El,Wr,col,k_,sk_,cu if P["top"]!="coat" else hx("f8f2e4"),w0=68*(.4+.6*W_),w1=48,btn=shc(col,.6))
    if K:plast3(c,P,a,b,yb)
    okovr(c,P)
    c.save();c.translate(a*.10,br+b*.10);c.translate(2,8);c.translate(0,130);c.rotate(head+a*.0012+wk*.03*sin(ph*2));c.scale(hc,hc);c.translate(0,-130);hood=P.get("hat")=="hood";hat(c,P,a,b,0);face(c,P,F["sho"],F["smile"],F["mo"],F["lid"],F["look"],F["brow"],F["frown"],F["turn"],seed)
    if P.get("fr"):fringe(c,P,P.get("frk",1 if hood else 0))
    if not hood:detalj(c,dict(P),F)
    if P.get("hat")=="cap":
        if not P.get("beard"):h=P["hair"];obj(c,lambda:(path(c,[(-90,-60),(-95,-20,-88,10,-78,26),(-66,10,-64,-20,-52,-60)]),c.close_path()),h,dkn(h,.38),L)
        extras(c,dict(P,hat=None),F,1);monm(c,P,a,b)
    else:extras(c,P,F,1);hat(c,P,a,b,1)
    c.restore();c.save();c.translate(0,br*.5);hat(c,P,a,b,2);c.restore()
    if K:obj(c,lambda:E(c,22,224,12,12),GOLD,hx("5a3a10"),L*.8,lambda:soft(c,18,219,6,6,(1,1,.9),.9))
    c.restore();mx.LW=3.4
lik_person=person

# ------------------------------------------------ camera, light and transitions, one place for every shot
import lik
CAM=[None];WHIP=set()
def frame3(t):
    c=cx;SHs=lik.SH;i=sum(t>=k for k in SHs)-1;u=t-SHs[i];d=(SHs+[G.END])[i+1]-SHs[i];TX.clear();z,px,py,ro,sx_,sy_=CAM[0](i,t,u,d);px=max(540-(z-1)*540,min(540+(z-1)*540,px)) if z>1 else 540;q_=(965+abs(sy_))/z-80;py=max(q_,min(1920-q_,py)) if q_<960 else 960
    c.identity_matrix();c.save();c.translate(W/2+sx_,960+sy_);c.rotate(ro);c.scale(z,z);c.translate(-px,-py);D=lik.scene(c,i,t);c.restore();sf.flush()
    m=np.empty(yy.shape+(3,),np.float32);am=D["amb"];m[...,0]=am[2];m[...,1]=am[1];m[...,2]=am[0];hl=None
    for j,(x,y,R,col,g) in enumerate(D["lamps"]):
        x=(x-px)*z+W/2+sx_;y=(y-py)*z+960+sy_;fl=1+(.03*sin(t*11+j)+.03*sin(t*23+j))*(1 if g else .2);d_=np.sqrt((xx-x)**2+((yy-y)*.86)**2);k=fl*np.exp(-(d_/(R*z))**1.9);m[...,0]+=k*col[2];m[...,1]+=k*col[1];m[...,2]+=k*col[0]
        if g:h=fl*np.exp(-(d_/(R*.34))**1.3)*g;hl=(0 if hl is None else hl)+np.dstack([h*8,h*30,h*56])
    m*=(1-D["vig"]*VIG)[...,None];a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),cv2.resize((np.clip(m,0,1.5)*165).astype(np.uint8),(W,H),interpolation=1),scale=1/165.);b=cv2.multiply(b,PAPER,scale=1/200.)
    if hl is not None:b=cv2.add(b,cv2.resize(np.clip(hl,0,255).astype(np.uint8),(W,H),interpolation=1))
    if D.get("flash",0)>0:b=cv2.addWeighted(b,1-D["flash"],np.full_like(b,255),D["flash"],0)
    if i in WHIP and u<.14:q=1-u/.14;b=np.roll(b,int(-620*q*q),1);n=int(260*q)|1;b=cv2.blur(b,(max(3,n),1),borderType=cv2.BORDER_REFLECT)
    a[:,:,:3]=b;sf.mark_dirty();c.identity_matrix()
    for s_,x,y,zz,tt,t0,col,rot in TX:
        if callable(s_):c.save();s_(c,tt);c.restore();continue
        c.save();c.translate(x,y);c.rotate(rot);k=bk((tt-t0)/.3) if t0>=0 else 1;txt(c,s_,0,0,zz,col,1,k);c.restore()
    for a0,b0,q in G.CH:
        if a0-.06<=t<b0-.06:words(c,q,t);break
    sf.flush();return arr(sf)[:,:,:3].copy()
def go(scene,SH_,cam):CAM[0]=cam;lik.frame=frame3;lik.main(scene,SH_)
def rnd(j,k=0):return random.Random(j*77+k*13).random()
def puff(c,x,y,u,r=120,n=9,col=(1,1,1),seed=1,life=.6):
    if 0<=u<life:
        q=u/life
        for j in range(n):an_=pi*(1.02+.96*j/(n-1)) if n>1 else 0;d=r*(1-(1-q)**3)*(.6+.6*rnd(j,seed));k=r*.26*(.6+.6*rnd(j,seed+5))*(1-q*.55);c.new_path();E(c,x+d*cos(an_)*1.5,y+d*sin(an_)*.55-20*q,k,k*.8);c.set_source_rgba(*col,.85*(1-q)**.8);c.fill()
def shard(c,x,y,h,n,col,ln,v=700,g=1500,s=1,seed=2,f=None):
    r_=random.Random(seed)
    for j in range(n):
        a=r_.random()*2*pi;q=v*(.35+r_.random());X=x+q*cos(a)*h;Y=y+q*sin(a)*h*.9-120*h+g*h*h*.6;z=(14+r_.random()*26)*s;c.save();c.translate(X,Y);c.rotate(a+h*8*(1 if j%2 else -1))
        if f:f(c,z)
        else:obj(c,lambda:(path(c,[(0,-z),(z*.7,z*.6),(-z*.6,z*.4)]),c.close_path()),col,ln,3)
        c.restore()
def dah(c,x,y,t,seed=0,fl=1):
    """breath in the cold"""
    q=(t*.55+seed*.37)%1
    if q<.55:v=q/.55;[(c.new_path(),E(c,x+fl*(20+70*v+j*18),y-26*v-j*7,(12+30*v)*(1-j*.2),(9+20*v)*(1-j*.2)),c.set_source_rgba(1,1,1,.34*(1-v)),c.fill()) for j in range(3)]
def shake(u,am=22,life=.4):return (am*math.exp(-u*9)*sin(u*70),am*.8*math.exp(-u*9)*cos(u*61)) if 0<=u<life else (0,0)
_mu={}
def bg(S,key,blur=7):
    """background a little out of focus, so the eye stays on the people"""
    if key not in _mu:a=np.frombuffer(S.get_data(),np.uint8).reshape(S.get_height(),S.get_width(),4)[:,:,:3].copy();a=cv2.GaussianBlur(a,(0,0),blur) if blur else a;_mu[key]=(tosurf(a),tosurf(a[:,::-1].copy()))
    return _mu[key]
def ptw(c,B_,dx=0):
    w_=W+2*M_;x=-M_-(dx%(2*w_))
    for k in range(3):
        X=x+k*w_
        if X<W+100 and X+w_>-100:c.set_source_surface(B_[k%2],X,-M_);c.rectangle(X,-M_,w_,H+2*M_);c.fill()
