"""new body: arms grow out of the shoulder, one-piece hands, relaxed poses"""
from lik import *
def cen(S,E_,W_,n=26,k=.86):
    a=(S[0]+(E_[0]-S[0])*k,S[1]+(E_[1]-S[1])*k);b=(W_[0]+(E_[0]-W_[0])*k,W_[1]+(E_[1]-W_[1])*k);o=[]
    for i in range(n+1):u=i/n;v=1-u;o.append(tuple(v**3*S[j]+3*v*v*u*a[j]+3*v*u*u*b[j]+u**3*W_[j] for j in(0,1)))
    return o
def sides(Q,w):
    U=[];V=[];n=len(Q)-1
    for i,(x,y) in enumerate(Q):
        p,q=Q[max(0,i-1)],Q[min(n,i+1)];dx,dy=q[0]-p[0],q[1]-p[1];l=hyp(dx,dy) or 1;h=w(i/n)/2;U.append((x-dy/l*h,y+dx/l*h));V.append((x+dy/l*h,y-dx/l*h))
    return U,V
def line(c,Q,w,col):
    c.new_path();c.move_to(*Q[0])
    for i in range(1,len(Q)-1):c.curve_to(*Q[i],*Q[i],(Q[i][0]+Q[i+1][0])/2,(Q[i][1]+Q[i+1][1])/2) if len(Q)<9 else c.line_to(*Q[i])
    c.line_to(*Q[-1]);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*col);c.stroke()
def cap(a,b,r0,r1,bd=0):
    """finger: tapered, a little bent"""
    def f(c):
        m=((a[0]+b[0])/2-(b[1]-a[1])*bd,(a[1]+b[1])/2+(b[0]-a[0])*bd);U,V=sides([((1-u)**2*a[0]+2*u*(1-u)*m[0]+u*u*b[0],(1-u)**2*a[1]+2*u*(1-u)*m[1]+u*u*b[1]) for u in[i/8 for i in range(9)]],lambda u:2*(r0+(r1-r0)*u));an_=math.atan2(b[1]-m[1],b[0]-m[0]);c.new_sub_path();[c.line_to(*q) for q in U];c.arc_negative(b[0],b[1],r1,an_+pi/2,an_-pi/2);[c.line_to(*q) for q in V[::-1]];c.close_path()
    return f
GDE=[None]
def ruka(c,x,y,rot,kind,sk,s=1,fl=1):
    """hand; wrist at 0,0 and fingers towards +y
    A hand that carries something is drawn in two passes, the thing goes between them:
    "drz0" the palm behind it, then "prsti" (fingers around a handle) or "palac" (only the thumb over the edge)"""
    GDE[0]=(x,y,rot,sk,s,fl)
    L=mx.LW;ln=dkn(mix(sk,(.6,.3,.2),.4),.38);sd=mix(sk,(.70,.32,.34),.34);c.save();c.translate(x,y);c.rotate(rot);c.scale(s*fl,s)
    def nokat(p,r,w=3.6):c.save();c.translate(*p);c.rotate(r);c.new_path();path(c,[(-w,-3),(-w*.9,3.4,w*.9,3.4,w,-3)]);c.set_source_rgba(*mix(sk,(1,1,1),.45),.75);c.set_line_width(L*.5);c.stroke();c.restore()
    def palac(P0,P1,w0,w1,b,r):
        """thumb that grows out of the hand: no outline at its root, there it melts into the palm"""
        f=cap(P0,P1,w0,w1,b);c.save();c.rectangle(-90,-90,180,200);c.new_sub_path();c.arc(P0[0],P0[1],r,0,2*pi);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(C.FILL_RULE_WINDING);obj(c,lambda:f(c),sk,ln,L*.85,lambda:soft(c,P1[0]-3,P1[1]+w1*1.1,w1*1.7,w1*.9,sd,.5));c.restore()
    def prst(x0,y0,x1,y1,w_):
        """folded finger, round on both ends"""
        def p():a_=math.atan2(y1-y0,x1-x0);c.new_sub_path();c.arc(x1,y1,w_,a_-pi/2,a_+pi/2);c.arc(x0,y0,w_,a_+pi/2,a_-pi/2);c.close_path()
        obj(c,p,sk,ln,L*.8,lambda:(soft(c,x1+w_*.7,(y0+y1)/2,w_*.6,18,sd,.55),soft(c,x1-w_*.25,y1+1,w_*.6,w_*.6,mix(sk,(1,1,1),.6),.5)))
    if kind=="mir":                                    # relaxed, hanging: four soft fingers and a thumb
        F_=(((-13,30),(-13.5,57),6.6,.05),((-4.4,32),(-4.2,64),7.0,.05),((4.8,32),(5,62),7.0,.04),((13,29),(13,53),6.4,.03))
        mass(c,[lambda c:(path(c,[(-14,-12),(-18,2,-21,16,-20,32),(-10,40,12,40,20,31),(21,16,18,2,14,-12)]),c.close_path())]+[cap(a,b,w_,w_*.84,q) for a,b,w_,q in F_]+[cap((10,4),(20,37),8.4,6.4,.14)],sk,ln,L,lambda c:soft(c,-20,36,17,44,sd,.8))
        for x,y0,y1 in((-9,40,57),(.3,41,60),(9.2,40,54)):line(c,[(x,y1),(x-.4,(y0+y1)/2),(x,y0)],L*.58,ln)
        palac((10,4),(20,37),8.4,6.4,.14,12)
    elif kind=="mah":                                  # open, waving
        mass(c,[lambda c:(path(c,[(-15,-8),(-24,10,-27,26,-23,44),(-12,54,14,54,24,42),(27,26,22,8,15,-8)]),c.close_path()),cap((-16,40),(-25,76),8.4,7,.05),cap((-5,44),(-8,87),8.8,7.2,.03),cap((8,44),(10,85),8.6,7.2,-.03),cap((18,38),(27,70),8,6.6,-.06),cap((-16,16),(-42,40),9.6,7.6,-.14)],sk,ln,L,lambda c:soft(c,12,8,24,26,sd,.55));line(c,[(-15,26),(-4,33),(10,31)],L*.5,sd);line(c,[(-11,14),(-8,24),(-12,34)],L*.5,sd)
    elif kind=="pok":                                  # pointing: one straight finger, three folded ones
        T_=((-13,8),(9,29),8.8,6.8,-.20);mass(c,[lambda c:(path(c,[(-14,-12),(-20,0,-24,12,-24,28),(-16,38,16,38,23,28),(24,14,20,2,14,-12)]),c.close_path()),cap((-16,26),(-17,84),7.8,6.2,.02),cap(*T_)],sk,ln,L,lambda c:soft(c,24,12,18,34,sd,.6))
        [prst(x*.96,27,x,y1,6.7) for x,y1 in((18.6,41),(6.8,45),(-5,45.5))];palac(*T_,13);nokat((4.5,26),-.9)
    elif kind=="drz0":                                 # palm behind the thing, finger tips on the far side
        mass(c,[lambda c:(path(c,[(-14,-12),(-19,-2,-24,8,-24,24),(-18,36,18,36,24,24),(24,10,18,0,14,-12)]),c.close_path())]+[cap((x*.97,24),(x,y1),7.2,6.8,0) for x,y1 in((20,40),(8,45.5),(-4.6,46.5),(-17,43))],sk,ln,L,lambda c:soft(c,14,20,30,34,sd,.7))
    elif kind=="prsti":                                # fingers and thumb that close around a handle
        [prst(x*.97,25,x,y1,7.1) for x,y1 in((20.4,40),(8,45.5),(-4.6,46.5),(-17.4,43))];f=cap((-19,13),(8,30),8.6,7.2,-.18);obj(c,lambda:f(c),sk,ln,L*.85,lambda:soft(c,4,38,12,6,sd,.5));nokat((3.2,27),-.9)
    elif kind=="palac":                                # flat thing: only the thumb lies on it
        f=cap((-20,4),(3,31),9.2,7.4,-.16);obj(c,lambda:f(c),sk,ln,L*.85,lambda:soft(c,0,38,12,6,sd,.5));nokat((-.6,27),-.75)
    else:                                              # fist around a handle: four fingers side by side, thumb across them
        T_=((-15,8),(8,31),9.6,7.4,-.20);mass(c,[lambda c:(path(c,[(-14,-12),(-19,-2,-24,8,-24,24),(-18,34,18,34,24,24),(24,10,18,0,14,-12)]),c.close_path()),cap(*T_)],sk,ln,L,lambda c:soft(c,24,10,20,30,sd,.6))
        [prst(x*.97,27,x,y1,7.1) for x,y1 in((20.4,40),(8,45.5),(-4.6,46.5),(-17.4,43))];palac(*T_,14);nokat((3.2,27.6),-.9)
    c.restore()
def rukav(c,sd_,S,El,Wr,col,kind=None,sk=None,cuff=None,rot=None,fl=None,w0=68,w1=46,behind=0,back=0,stripe=0,btn=hx('2a3450')):
    """one sleeve: no line across the jacket, the shoulder runs into it"""
    L=mx.LW;ln=lin(col);dk=shc(col,.42);wf=lambda u:w0+(w1-w0)*min(1,u*1.12)+5*math.exp(-((u-.52)/.12)**2);Q=cen(S,El,Wr);U,V=sides(Q,wf);an_=math.atan2(Wr[1]-Q[-4][1],Wr[0]-Q[-4][0])
    if kind:hx_,hy=Wr[0]+cos(an_)*12,Wr[1]+sin(an_)*12;ruka(c,hx_,hy,an_-pi/2 if rot is None else rot,kind,sk,1.0,fl or -sd_)
    if cuff and kind:
        a=an_;c.save();c.translate(*Wr);c.rotate(a);obj(c,lambda:c.rectangle(-8,-w1/2+4,20,w1-8),cuff,lin(cuff),L*.8);c.restore()
    out,inn=(U,V) if (U[5][0]-V[5][0])*sd_-.9*(U[5][1]-V[5][1])>0 else (V,U)
    def cl_(X):
        o=[X[0]];g0=[]
        for i in range(1,len(X)):
            if (X[i][0]-X[i-1][0])*(Q[i][0]-Q[i-1][0])+(X[i][1]-X[i-1][1])*(Q[i][1]-Q[i-1][1])<0:g0.append(i)
        if not g0:return X
        m=(min(g0)+max(g0))//2;p=((X[min(g0)-1][0]+X[min(26,max(g0)+1)][0])/2,(X[min(g0)-1][1]+X[min(26,max(g0)+1)][1])/2);n0=min(g0)-3;n1=max(g0)+3;return X[:n0]+[p]*(n1-n0)+X[n1:]
    out,inn=cl_(out),cl_(inn)
    def shp():
        a0=math.atan2(out[0][1]-S[1],out[0][0]-S[0]);a1=math.atan2(inn[0][1]-S[1],inn[0][0]-S[0]);c.move_to(*out[0]);[c.line_to(*q) for q in out[1:]];c.line_to(*inn[-1]);[c.line_to(*q) for q in inn[::-1]];op=math.atan2(S[1]-Q[2][1],S[0]-Q[2][0]);(c.arc if (op-a1)%(2*pi)<(a0-a1)%(2*pi) else c.arc_negative)(S[0],S[1],w0/2,a1,a0)   # the round end always goes INTO the body, never bites a hole in the shoulder
        c.close_path()
    c.new_path();shp();c.set_source_rgb(*col);c.fill();c.save();c.new_path();shp();c.clip()
    dl=V if V[13][0]<U[13][0] else U;0;soft(c,Q[13][0],Q[13][1],16,20,dk,.35);lg=U if dl is V else V;[soft(c,lg[i][0]-6,lg[i][1],12,26,lic(col,.5),.28) for i in range(3,26,4)]
    if stripe:[crta(c,[(Q[i][0]+(U[i][0]-Q[i][0])*k,Q[i][1]+(U[i][1]-Q[i][1])*k) for i in range(27)],1.6,lic(col,.75),.5) for k in(-.8,-.4,0,.4,.8)]
    sen=[((Q[i][0]+dl[i][0]*1.2)/2.2,(Q[i][1]+dl[i][1]*1.2)/2.2) for i in range(4,27)]+[(dl[i][0]*1.3-Q[i][0]*.3,dl[i][1]*1.3-Q[i][1]*.3) for i in range(26,3,-1)];c.new_path();c.move_to(*sen[0]);[c.line_to(*q) for q in sen[1:]];c.close_path();c.set_source_rgba(*shc(col,.55),.45);c.fill()
    for i0,i1,m_ in((12,10,.35),(14,15,.15)):nabor(c,[inn[i0],(inn[(i0+i1)//2][0]*.62+Q[(i0+i1)//2][0]*.38,inn[(i0+i1)//2][1]*.62+Q[(i0+i1)//2][1]*.38),(Q[i1][0]*(1-m_)+out[i1][0]*m_,Q[i1][1]*(1-m_)+out[i1][1]*m_)],10,col)
    if kind:[(c.new_path(),E(c,Q[24-2*q][0]*.45+out[24-2*q][0]*.55,Q[24-2*q][1]*.45+out[24-2*q][1]*.55,3.6,3.6),c.set_source_rgb(*btn),c.fill()) for q in range(3)]
    e=Q[13];0 and [line(c,[(e[0]+(inn[13][0]-e[0])*.95,e[1]+(inn[13][1]-e[1])*.95+k*13-6),(e[0]+(inn[13][0]-e[0])*.4,e[1]+(inn[13][1]-e[1])*.4+k*8),(e[0]+(out[13][0]-e[0])*.15,e[1]+(out[13][1]-e[1])*.15+k*12)],L*.7,shc(col,.62)) for k in(0,)];c.restore()
    ln_=lambda X:sum(hyp(X[k+1][0]-X[k][0],X[k+1][1]-X[k][1]) for k in range(len(X)-1))
    kr=out if ln_(out)<ln_(inn) else inn;uz=hyp(Wr[0]-S[0],Wr[1]-S[1])<95
    def skr(X,q):
        """the inside of a tightly bent elbow lies within the sleeve: that part gets no line (it made a knot)"""
        return X is kr and (uz or any(hyp(q[0]-Q[j][0],q[1]-Q[j][1])<.42*wf(j/26) for j in range(27)))
    c.new_path();a0=math.atan2(out[0][1]-S[1],out[0][0]-S[0]);st=-pi/2-.1*sd_;(c.arc if sd_>0 else c.arc_negative)(S[0],S[1],w0/2,st,a0) if ((a0-st)*sd_)%(2*pi)<4.4 and sin(a0)<.6 else None;pen=1
    for X,R_ in((out,out),(inn,[inn[-1]]+inn[::-1][:-(6 if not behind else 2)])):
        for q in R_:
            if q is not X[-1] and skr(X,q):pen=0;continue
            (c.line_to if pen else c.move_to)(*q);pen=1
    c.set_source_rgb(*ln);c.set_line_width(L);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
# poses, body units; each side: elbow, wrist, hand
POZ=dict(mirno=(((-146,344),(-134,452),"mir"),((146,344),(136,452),"mir")),dzep=(((-164,336),(-96,424),None),((164,336),(98,424),None)),
 mase=(((-164,336),(-96,424),None),((186,300),(206,168),"mah")),drzi=(((-164,336),(-96,424),None),((164,344),(214,266),"drz")),pokaz=(((-146,344),(-134,452),"mir"),((178,300),(268,232),"pok")),slezi=(((-200,284),(-214,196),"mah"),((200,284),(218,196),"mah")))
def crta(c,Q,w,col,al=1):
    c.new_path();c.move_to(*Q[0]);[c.line_to(*q) for q in Q[1:]];c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*col,al);c.stroke()
def senka(c,Q,col,al=.55):
    c.new_path();path(c,Q);c.close_path();c.set_source_rgba(*shc(col,.55),al);c.fill()
def nabor(c,Q,w,col):tap(c,Q,w*.55,shc(col,.55),.75,1,0)
def noge(c,P):
    lc=P["leg"];bc=P["boot"];L=mx.LW;ln=lin(lc);st=P.get("prug")
    for k in(-1,1):
        fx=k*54+4;d=-1 if k<0 else 1;fw=(lambda u:fx+d*u)
        def sho():path(c,[(fw(-30),752),(fw(-36),770,fw(-36),792,fw(-30),797),(fw(66),797),(fw(80),796,fw(78),780,fw(62),771),(fw(46),764,fw(34),760,fw(28),748)]);c.close_path()
        obj(c,sho,bc,lin(bc),L,lambda:(soft(c,fw(-22),786,40,20,shc(bc,.6),.9),soft(c,fw(52),776,14,6,lic(bc,.75),.9),crta(c,[(fw(44),764),(fw(48),776),(fw(47),790)],L*.6,lin(bc)),[crta(c,[(fw(18+q*8),754+q*4),(fw(28+q*8),757+q*4)],L*.6,lic(bc,.6)) for q in range(3)]))
        obj(c,lambda:(path(c,[(fw(-34),791),(fw(72),791),(fw(76),801),(fw(-34),801)]),c.close_path()),dkn(bc,.45),lin(bc),L*.7)
        def leg_():path(c,[(k*50-46,470),(k*52-44,560,fx-36,660,fx-33,758),(fx-14,768,fx+14,768,fx+34,758),(fx+34,660,k*52+46,560,k*50+46,470)]);c.close_path()
        def sh():
            if st:[crta(c,[(k*50+q*13,460),(fx+q*10.5,620),(fx+q*10,764)],1.6,lic(lc,.75),.45) for q in range(-3,4)]
            senka(c,[(k*50-60,460),(k*50-20,460),(k*50-22,580,fx-16,660,fx-18,780),(fx-60,780)],lc,.50);senka(c,[(k*50-60,460),(k*50+60,460),(k*50+60,522),(k*50+10,540,k*50-30,530,k*50-60,512)],lc,.55)
            crta(c,[(fx+6,540),(fx+4,650),(fx+5,756)],L*.7,shc(lc,.5),.8);[nabor(c,Q,8,lc) for Q in([(fx-34,626),(fx-16,632),(fx+2,630)],[(fx+34,736),(fx+16,745),(fx-8,744)],[(fx-33,748),(fx-16,756),(fx+4,755)])]
        obj(c,leg_,lc,ln,L,sh)
def sako(c,P,a=0):
    col=P["col"];L=mx.LW;ln=lin(col);dk=shc(col,.42);hem=506;W_=P.get("fat",1)
    def pp():path(c,[(-40,138),(-60,156,-84,162,-100,169),(-116,190,-118,220,-112,240),(-108,290,-104*W_,320,-103*W_,356),(-103*W_,400,-116*W_+a,460,-122*W_+a,hem-6),(-84*W_+a,hem+8,-30+a,hem+10,14+a,hem+4),(56+a,hem+12,92*W_+a,hem+6,124*W_+a,hem-8),(118*W_+a,460,106*W_,400,106*W_,356),(107*W_,320,112,290,114,240),(120,220,118,190,102,169),(88,162,66,156,50,138)]);c.close_path()
    def sh():
        if P.get("prug"):[crta(c,[(x*.92,160),(x*.97,240),(x*.90,356),(x*1.04+a,512)],1.7,lic(col,.75),.5) for x in range(-126,130,14)]
        senka(c,[(-140,150),(-84,150),(-92,230,-62,330,-72,400),(-78,450,-84,490,-88+a,540),(-150,540)],col,.50);soft(c,100,380,30,120,lic(col,.5),.35)
        [nabor(c,Q,10,col) for Q in([(30,352),(58,346),(92,350)],[(30,362),(56,366),(84,378)],[(6,356),(-20,350),(-52,354)],[(96,252),(84,274),(80,304)],[(-94,252),(-80,276),(-76,306)])]
        if P["top"]=="suit":c.new_path();path(c,[(-34,130),(58,130),(18,336)]);c.close_path();c.set_source_rgb(*hx("fbf4e6"));c.fill();soft(c,-10,170,22,60,hx("c8bcb4"),.7)
    obj(c,pp,col,ln,L,sh)
    if P["top"]=="suit":
        fillp(c,[(-31,120),(57,120),(57,142),(16,162),(-31,142)],P["_nk"]);tc=P.get("tie",hx("c0392f"));obj(c,lambda:(path(c,[(6,166),(26,166),(23,184),(30,250,31,280,31,300),(18,326),(5,302),(5,280,6,250,10,184)]),c.close_path()),tc,lin(tc),L*.75,lambda:([crta(c,[(0,196+q*20),(36,180+q*20)],5,hx("f0c070"),.95) for q in range(9)],soft(c,6,260,9,60,shc(tc,.5),.6),line(c,[(9,185),(16,189),(24,185)],L*.6,lin(tc))));obj(c,lambda:(path(c,[(-30,136),(-14,150,4,160,16,166),(4,182),(-14,190),(-26,170,-34,154,-38,142)]),c.close_path()),hx("fffaf0"),hx("6a5a58"),L*.7);obj(c,lambda:(path(c,[(56,136),(44,150,30,160,16,166),(28,184),(44,188),(54,170,60,154,62,142)]),c.close_path()),hx("fffaf0"),hx("6a5a58"),L*.7)
        for d in(-1,1):
            z=14;obj(c,lambda:(path(c,[(z+d*42,138),(z+d*62,160,z+d*70,180,z+d*70,204),(z+d*48,208),(z+d*62,226),(z+d*46,272,z+d*18,316,z+d*3,338),(z+d*2,300,z+d*20,220,z+d*36,176),(z+d*40,160,z+d*42,148,z+d*42,138)]),c.close_path()),lic(col,.14),ln,L*.85,lambda:soft(c,z-60 if d<0 else z+10,250,24,70,dk,.4))
        line(c,[(17,338),(20,400),(18+a,470),(6+a,hem+4)],L*.85,ln);[obj(c,lambda:E(c,34,364+q*50,6.4,6.4),dkn(col,.55),ln,L*.55,lambda:soft(c,32,361+q*50,3,3,(1,1,1),.7)) for q in(0,1)]
        [obj(c,lambda:(path(c,[(d*44+14,416),(d*92+12,412),(d*94+12,434),(d*45+14,437)]),c.close_path()),lic(col,.05),ln,L*.75) for d in(-1,1)]
    else:
        obj(c,lambda:(path(c,[(-46,130),(-34,156,0,172,18,174),(40,170,60,154,66,130),(58,122),(40,146,-16,146,-38,122)]),c.close_path()),lic(col,.16),ln,L*.9);line(c,[(18,176),(20,300),(18+a,hem+4)],L*.85,ln);[obj(c,lambda:E(c,32,204+q*50,6.4,6.4),hx("e9c863"),hx("4a3010"),L*.6) for q in(0,1,2,3,5)]
        for d in(-1,1):obj(c,lambda:(path(c,[(18+d*60-26,256),(18+d*60+26,256),(18+d*60+25,300),(18+d*60,304),(18+d*60-25,300)]),c.close_path()),lic(col,.08),ln,L*.7);obj(c,lambda:(path(c,[(18+d*60-28,250),(18+d*60+28,250),(18+d*60+26,268),(18+d*60,278),(18+d*60-26,268)]),c.close_path()),lic(col,.18),ln,L*.7)
        bt=hx("5a3a26");[obj(c,lambda:c.rectangle(24+q*10.5,224,10.5,14),hx(("c0392f","4a7ab0","e0b850","5a8a50")[q]),lin(col),L*.5) for q in range(4)];P.get("rem",1) and obj(c,lambda:(path(c,[(-84,168),(-66,164),(98,392),(80,398)]),c.close_path()),bt,lin(bt),L*.8,lambda:crta(c,[(-72,170),(86,392)],1.6,lic(bt,.6),.6));obj(c,lambda:(path(c,[(-104*W_,384),(-50,398,50,398,108*W_,382),(110*W_,410),(50,426,-50,426,-105*W_,412)]),c.close_path()),bt,lin(bt),L*.85,lambda:soft(c,-90,400,50,30,shc(bt,.6),.8));obj(c,lambda:c.rectangle(4,388,32,34),hx("dcaa48"),hx("4a3010"),L*.7)
def detalj(c,P,F):
    """small things that make a face: ear, hat shadow, jaw, lower lip"""
    sk=P["skin"];l2=dkn(mix(sk,(.6,.3,.2),.4),.45);w=P.get("w",1)
    if P.get("ear"):crta(c,[(-92*w,6),(-98*w,16),(-93*w,30),(-87*w,26),(-90*w,17)],2.6,l2,.75)
    crta(c,[(-60,74),(-48,96),(-28,110)],2.4,l2,.35);crta(c,[(18,104),(32,107),(44,102)],3,l2,.45);crta(c,[(-6,52),(-14,62),(-15,72)],2.4,l2,.35)
def lik2(c,x,g,s,P,F,poza="mirno",held=None,fl=1,seed=1,a=0,head=0,over=None):
    p1,p2=over or POZ[poza];LWs(s);mx.LW*=1.08;soft(c,x+8*s,g,170*s,26*s,(.10,.05,.14),.55);c.save();c.translate(x,g);c.scale(fl*s,s);c.translate(0,-800);sk=P["skin"];col=P["col"];wh=hx("fffaf0") if P["top"]=="suit" else None
    noge(c,P);c.new_path();nk=mix(sk,(.70,.32,.34),.36);obj(c,lambda:(path(c,[(-38,84),(-37,110,-38,130,-46,152),(-10,176,40,176,64,152),(52,130,48,110,48,84)]),c.close_path()),nk,dkn(sk,.36),mx.LW)
    sako(c,dict(P,_nk=nk),a)
    if P['top']=='suit' and p1[1][0]<-60:c.save();c.new_path();[c.line_to(*q) for q in((-900,-600),(-58,-600),(-58,210),(-36,210),(-50,228),(-32,290),(8,340),(8,900),(-900,900))];c.close_path();c.clip()
    else:c.save()
    rukav(c,-1,(-100,204),*p1[:2],col,p1[2],sk,wh,stripe=P.get('prug',0),btn=P.get('btn2',hx('2a3450')));c.restore()
    senka(c,[(-36,110),(48,110),(49,136),(30,152,-14,152,-38,136)],sk,.42);c.save();c.translate(4,10);c.translate(0,130);c.rotate(head);c.scale(.90,.90);c.translate(0,-130);Q=dict(P,noneck=1);hat(c,Q,0,0,0);face(c,Q,F["sho"],F["smile"],F["mo"],F["lid"],F["look"],F["brow"],F["frown"],F["turn"],seed);detalj(c,P,F);extras(c,Q,F,1);hat(c,Q,0,0,1);c.restore()
    if held:held(c)
    if P['top']=='suit' and p2[1][0]>80:c.new_path();[c.line_to(*q) for q in((900,-600),(86,-600),(86,210),(64,210),(78,228),(60,290),(20,340),(20,900),(900,900))];c.close_path();c.clip()
    rukav(c,1,(102,204),*p2[:2],col,p2[2],sk,wh,stripe=P.get('prug',0),btn=P.get('btn2',hx('2a3450')));c.restore();mx.LW=3.4

def plast(c,x,g,s,P,F,seed=1,held=None,a=0,b=0,head=0,hand_=1):
    """the hooded man: the cloak hides his arms, a hand comes out only when it does something"""
    LWs(s);mx.LW*=1.08;L=mx.LW;soft(c,x+8*s,g,180*s,26*s,(.10,.05,.14),.55);c.save();c.translate(x,g);c.scale(s,s);c.translate(0,-800);m=P["mantle"];ln=lin(m);dk=shc(m)
    lc=P.get("leg",hx("6a5648"));bc=hx("7a4e34")
    for k in(-1,1):
        fx=k*48+6;obj(c,lambda:(path(c,[(k*48-28,600),(fx-26,680,fx-24,720,fx-22,760),(fx+20,760),(fx+24,700,k*48+30,660,k*48+30,600)]),c.close_path()),lc,lin(lc),L,lambda:soft(c,fx-26,690,24,80,shc(lc),.8));obj(c,lambda:(path(c,[(fx-30,712),(fx-34,760,fx-34,798,fx-26,800),(fx+56,800),(fx+72,798,fx+68,780,fx+52,774),(fx+34,768,fx+30,750,fx+30,712)]),c.close_path()),bc,lin(bc),L,lambda:(soft(c,fx-28,770,34,50,shc(bc,.6),.9),line(c,[(fx-30,730),(fx,736),(fx+29,730)],L*.8,lin(bc)),crta(c,[(fx-34,762),(fx,768),(fx+34,760)],8,shc(bc,.5)),crta(c,[(fx+44,776),(fx+48,788),(fx+46,798)],L*.6,lin(bc)),soft(c,fx+48,782,12,6,lic(bc,.7),.8)))
    col=P["col"];obj(c,lambda:(path(c,[(-110,420),(-124,520,-134,580,-138,630),(-90,650,-40,636,0,648),(50,636,90,650,138,628),(134,580,124,520,110,420)]),c.close_path()),col,lin(col),L,lambda:((c.new_path(),path(c,[(-140,612),(-90,632,-40,618,0,630),(50,618,90,632,140,610)]),c.set_source_rgb(*hx('e0b254')),c.set_line_width(12),c.stroke()),soft(c,-110,560,60,120,shc(col),.85),folds(c,[[(-30,500),(-38,580),(-34,650)],[(50,500),(58,580),(56,650)]],col)))
    if hand_:held(c) if held else None;rukav(c,1,(110,350),(196,398),(246,300),col,"drz",P["skin"],w0=66,w1=50)
    def cp():path(c,[(-80,130),(-130,150,-168,196,-184,268),(-200,350,-206,450,-204,556),(-150,590,-100,574,-60,590),(-20,602,20,584,60,592),(110,584,150,592,200,552),(204,450,198,350,182,268),(166,196,130,150,84,128)]);c.close_path()
    rub=1
    def rb(w_,al):c.new_path();path(c,[(-203,532),(-150,566,-100,550,-60,566),(-20,578,20,560,60,568),(110,560,150,568,199,528)]);c.set_source_rgba(*lic(m,.8),al);c.set_line_width(w_);c.stroke()
    obj(c,cp,m,ln,L,lambda:(senka(c,[(-230,200),(-120,170),(-150,300,-134,460,-146,620),(-230,620)],m,.55),senka(c,[(30,250),(66,320,60,480,74,600),(38,600),(32,460)],m,.40),folds(c,[[(-96,230),(-120,400),(-112,584)],[(-40,250),(-52,420),(-44,592)],[(100,240),(122,400),(130,588)]],m,15),(c.set_dash([13,9]),rb(3.2,.85),c.set_dash([])),soft(c,150,330,36,130,lic(m,.45),.6)))
    line(c,[(26,226),(34,330),(30,460),(36,590)],L*.9,ln);c.set_dash([13,9]);crta(c,[(44,262),(50,340),(47,460),(52,574)],3.2,lic(m,.8),.85);c.set_dash([])
    c.save();c.translate(0,130);c.rotate(head);c.translate(0,-130);hat(c,P,a,b,0);face(c,P,F["sho"],F["smile"],F["mo"],F["lid"],F["look"],F["brow"],F["frown"],F["turn"],seed);fringe(c,P,1);hat(c,P,a,b,1);c.restore();hat(c,P,a,b,2);obj(c,lambda:E(c,22,238,13,13),hx("e8bd52"),hx("5a3a10"),L*.8,lambda:soft(c,18,233,6,6,(1,1,.9),.9))
    c.restore();mx.LW=3.4
