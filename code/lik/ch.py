import math,random,cv2,sys,numpy as np,cairocffi as C,film as f
from film import hx
pi=math.pi;sin=math.sin;cos=math.cos;W=H=900
def dkn(c,k):return tuple(v*k for v in c)
def mix(a,b,k):return tuple(p+(q-p)*k for p,q in zip(a,b))
def path(c,P):                       # P: start, then (c1x,c1y,c2x,c2y,x,y) or (x,y)
    c.move_to(*P[0])
    for q in P[1:]:c.curve_to(*q) if len(q)==6 else c.line_to(*q)
def smooth(c,P,close=True):
    n=len(P);g=(lambda i:P[i%n]) if close else (lambda i:P[max(0,min(n-1,i))]);c.move_to(*P[0])
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
    if close:c.close_path()
def tap(c,P,w,col,a=1,e0=0,e1=0):
    Q=[];n=len(P);g=lambda i:P[max(0,min(n-1,i))]
    for i in range(n-1):
        A,B,D,E=g(i-1),g(i),g(i+1),g(i+2)
        for j in range(14):
            t=j/14;Q.append([.5*(2*B[k]+(D[k]-A[k])*t+(2*A[k]-5*B[k]+4*D[k]-E[k])*t*t+(3*B[k]-A[k]-3*D[k]+E[k])*t**3) for k in(0,1)])
    Q.append(P[-1]);m=len(Q)-1;U=[];V=[]
    for i,(x,y) in enumerate(Q):
        p,q=Q[max(0,i-1)],Q[min(m,i+1)];dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy) or 1;u=i/m;k=w/2*max(sin(pi*u)**.65,e0*(1-u)**.5,e1*u**.5);U.append((x-dy/l*k,y+dx/l*k));V.append((x+dy/l*k,y-dx/l*k))
    c.new_path();[c.line_to(*p) for p in U+V[::-1]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def soft(c,x,y,rx,ry,col,a):
    if rx<.02 or ry<.02:return
    c.save();c.translate(x,y);c.scale(rx,ry);g=C.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.5,*col,a*.55);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
def lock(c,x0,y0,cx,cy,x1,y1,w):     # one strand of hair, wide at the root, pointed at the tip
    dx,dy=cx-x0,cy-y0;l=math.hypot(dx,dy) or 1;nx,ny=-dy/l*w/2,dx/l*w/2;c.move_to(x0+nx,y0+ny);c.curve_to(cx+nx*1.05,cy+ny*1.05,(cx+x1)/2+nx*.7,(cy+y1)/2+ny*.7,x1,y1);c.curve_to((cx+x1)/2-nx*.5,(cy+y1)/2-ny*.5,cx-nx*.95,cy-ny*.95,x0-nx,y0-ny);c.close_path()
def mass(c,draws,col,line,lw,shade=None):
    """several strands that read as one mass: one outer line, one fill, shade clipped inside"""
    c.new_path();[d(c) for d in draws];c.set_source_rgb(*line);c.set_line_width(lw*2);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.fill();c.new_path();[(d(c),c.set_source_rgb(*col),c.fill()) for d in draws]
    if shade:
        c.push_group();shade(c);g=c.pop_group();c.push_group();c.new_path();c.set_source_rgb(1,1,1);[(d(c),c.fill()) for d in draws];m=c.pop_group();c.set_source(g);c.mask(m)
def obj(c,p,col,line,lw,shade=None):
    c.new_path();p();c.set_source_rgb(*col);c.fill()
    if shade:c.save();c.new_path();p();c.clip();shade();c.restore()
    c.new_path();p();c.set_source_rgb(*line);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def cloak(c,D,blue,ln,lw):
    dk=dkn(blue,.66) if D else mix(blue,(.25,.22,.42),.38)
    def body():path(c,[(-92,128),(-150,150,-214,186,-250,262),(-268,320,-276,380,-280,470),(292,470),(288,380,276,300,246,248),(206,186,150,152,96,124)]);c.close_path()
    def sh():
        if D:
            soft(c,-230,330,190,260,dkn(blue,.40),.95);soft(c,40,470,300,120,dkn(blue,.45),.7);soft(c,170,250,130,120,mix(blue,(1,1,1),.35),.55)
        else:c.new_path();path(c,[(-300,480),(-300,120),(-150,140),(-190,240,-196,340,-150,480)]);c.set_source_rgb(*dk);c.fill()
        for P,w in(([(-118,190),(-150,280),(-150,400),(-132,480)],20),([(-30,214),(-52,300),(-40,400),(-46,480)],15),([(76,206),(96,290),(84,390),(100,480)],16),([(166,196),(204,280),(206,380),(220,480)],18)):tap(c,P,w if D else w*.8,dk,.85 if D else 1,0,1)
        if D:[tap(c,P,12,mix(blue,(1,1,1),.4),.4,0,1) for P in([(-96,210),(-122,300),(-116,420)],[(100,220),(122,300),(112,420)])]
    obj(c,body,blue,ln,lw,sh)
def hood(c,D,blue,ln,lw,part):
    dk=dkn(blue,.62) if D else mix(blue,(.25,.22,.42),.38);lt=mix(blue,(1,1,1),.34)
    outer=[(-96,150),(-150,96,-176,20,-164,-62),(-154,-128,-112,-176,-52,-196),(-30,-206,-8,-214,6,-236),(24,-222,44,-206,60,-190),(122,-164,152,-92,144,-14),(142,44,126,104,98,146)]
    if part=="back":
        def p():path(c,outer);c.curve_to(40,176,-44,178,-96,150);c.close_path()
        def sh():
            if D:soft(c,-150,-40,120,230,dkn(blue,.38),.95);soft(c,70,-190,120,90,lt,.55)
            else:c.new_path();path(c,[(-190,180),(-190,-220),(-60,-200),(-150,-140,-152,20,-96,170)]);c.set_source_rgb(*dk);c.fill()
            [tap(c,P,12 if D else 9,dk,.9) for P in([(4,-226),(-26,-186),(-74,-166)],[(-120,-130),(-146,-60),(-140,10)],[(20,-214),(38,-188),(74,-170)])]
        obj(c,p,blue,ln,lw,sh);c.new_path();path(c,[(-78,138),(-116,60,-122,-50,-84,-112),(-44,-164,56,-168,96,-104),(124,-50,116,60,84,132)]);c.close_path();c.set_source_rgb(*mix(dkn(blue,.26),(.1,.05,.12),.5));c.fill()
    else:                                             # rolled front edge of the hood, with a real inner curve
        def p():
            path(c,[(-104,144),(-142,60,-148,-56,-106,-124),(-60,-190,72,-196,114,-120),(146,-60,136,62,100,142),(92,150,78,148,72,138),(106,60,112,-40,84,-94),(50,-150,-38,-148,-76,-94),(-106,-44,-104,62,-72,140),(-80,152,-96,152,-104,144)]);c.close_path()
        def sh():
            if D:soft(c,-128,0,46,190,dkn(blue,.42),.95);soft(c,112,-50,40,130,lt,.85);soft(c,20,-168,90,30,lt,.6)
            else:c.new_path();path(c,[(-160,170),(-160,-150),(-90,-150),(-126,-90,-124,60,-92,170)]);c.set_source_rgb(*dk);c.fill()
            [tap(c,P,8 if D else 5,dk,.85) for P in([(-124,-80),(-108,-76),(-96,-66)],[(-134,10),(-118,14),(-104,8)],[(60,-164),(62,-146),(56,-132)],[(126,-20),(114,-14),(104,-18)],[(116,70),(104,72),(94,66)])]
        obj(c,p,blue,ln,lw,sh)
def collar(c,D,blue,ln,lw):
    dk=dkn(blue,.62) if D else mix(blue,(.25,.22,.42),.38);lt=mix(blue,(1,1,1),.34)
    for P,off in(([(-122,150),(-60,206),(20,220),(96,196),(128,140),(118,122),(60,158),(0,166),(-60,152),(-106,120)],0),([(-132,172),(-80,232),(10,252),(104,226),(140,168),(134,150),(92,198),(14,218),(-70,196),(-122,146)],1)):
        def p():smooth(c,P)
        def sh():
            if D:soft(c,-90,190+off*20,80,70,dkn(blue,.42),.95);soft(c,84,170+off*22,60,40,lt,.7)
            else:c.new_path();path(c,[(-160,280),(-160,110),(-70,110),(-76,200,-40,240,-20,290)]);c.set_source_rgb(*dk);c.fill()
            tap(c,[(-70,176+off*24),(0,196+off*28),(80,178+off*24)],7 if D else 5,dk,.8)
        obj(c,p,blue,ln,lw,sh)
    obj(c,lambda:(c.new_sub_path(),c.arc(26,226,15,0,2*pi)),hx("dba53a"),ln,lw*.8,lambda:(soft(c,20,234,14,12,hx("7a4a10"),.7),soft(c,31,220,7,7,(1,1,.85),.9)))
def face(c,D,e):
    sk=hx("f6cda6") if not D else hx("f4c096");shd=mix(sk,(.72,.36,.36),.36) if not D else hx("b8684e");ln=hx("5a3428") if not D else hx("5c2a1e");lw=3.2 if not D else 3.6
    hair=hx("6a4630") if not D else hx("6b3d22");hd=mix(hair,(.16,.08,.14),.45);hl=mix(hair,(1,.80,.52),.32 if not D else .45);br=hx("7b5236") if not D else hx("7a4626");bd=mix(br,(.18,.08,.12),.42);bl=mix(br,(1,.78,.5),.32 if not D else .45);sho=e=="shock"
    j=10*sho                                          # jaw drops with the open mouth
    F=[(-80,-60),(-86,-10,-84,30,-76,56),(-64,92,-26,118+j,14,122+j),(38,124+j,56,112+j,68,88),(80,68,88,48,86,30),(85,16,79,8,80,-8),(82,-26,86,-40,78,-76),(50,-130,-50,-130,-80,-60)] if not D else \
      [(-80,-60),(-88,-12,-86,28,-78,54),(-72,86,-40,122+j,8,128+j),(36,130+j,60,120+j,72,92),(80,76,92,54,91,32),(90,14,80,8,81,-8),(82,-24,90,-38,80,-78),(50,-132,-52,-132,-80,-60)]
    def fp():path(c,F);c.close_path()
    def fsh():
        if D:
            soft(c,-84,30,76,130,shd,.85);soft(c,0,-104,120,58,shd,.95);soft(c,20,130,100,46,shd,.6);soft(c,66,40,30,26,(.95,.42,.32),.42);soft(c,-30,46,34,26,(.95,.42,.32),.40);soft(c,58,16,26,16,(1,.93,.78),.55);soft(c,34,-44,40,22,(1,.90,.72),.4)
        else:
            c.new_path();path(c,[(-110,140),(-110,-140),(110,-140),(110,-70),(60,-84,-20,-78,-44,-58),(-62,-20,-62,40,-40,140)]);c.close_path();c.set_source_rgb(*shd);c.fill();soft(c,64,46,24,15,(.95,.45,.36),.40);soft(c,-22,50,26,15,(.95,.45,.36),.40)
    obj(c,lambda:(path(c,[(-50,80),(-46,120,-52,150,-74,180),(-20,214,50,210,82,172),(62,150,56,120,58,84)]),c.close_path()),shd,ln,lw)
    obj(c,fp,sk,ln,lw,fsh)
    # ---- beard: one mass made of strands
    r=random.Random(3);B=[lambda c:(path(c,[(-83,2),(-90,44,-86,74,-66,104+j),(-44,132+j,-14,142+j,14,142+j),(44,142+j,66,126+j,78,100),(88,80,92,62,90,40),(84,58,76,62,66,62),(56,56,40,56,32,62),(18,56,-6,58,-22,68),(-48,68,-66,50,-72,10)]),c.close_path())]
    n=9 if not D else 7
    for i in range(n):
        u=i/(n-1);a=pi*(1.02-u*1.0);x=6+cos(a)*78;y=70+j+sin(a)*64;k=(15 if not D else 24)*(.7+.6*sin(pi*u));B.append((lambda x,y,a,k,s:lambda c:lock(c,x-cos(a)*18,y-sin(a)*18,x+cos(a)*k*.4,y+sin(a)*k*.4,x+cos(a)*k*.8+s,y+sin(a)*k+4,30 if not D else 38))(x,y,a,k,(-6 if u<.5 else 6) if not D else 9))
    def bsh(c):
        if D:soft(c,-66,90,60,90,bd,1);soft(c,20,156+j,90,34,bd,.95);soft(c,70,84,26,40,bl,.6)
        else:c.new_path();path(c,[(-120,180),(-120,-10),(-66,-10),(-66,60,-50,110,-6,190)]);c.set_source_rgb(*bd);c.fill()
        for i in range(7 if not D else 11):
            q=(i+.5)/(7 if not D else 11);a=pi*(1-q);x0,y0=8+cos(a)*50,72+j+sin(a)*30;tap(c,[(x0,y0),(8+cos(a)*68+3,72+j+sin(a)*52),(8+cos(a)*78+2,72+j+sin(a)*72)],4 if not D else 5.5,bd if i%2 or not D else bl,.75)
    mass(c,B,br,dkn(br,.36),lw,bsh)
    # ---- mouth
    mx=32
    if sho:
        def m():path(c,[(mx-20,80),(mx-14,70,mx+12,70,mx+18,79),(mx+22,104,mx+12,120,mx-2,120),(mx-18,119,mx-25,102,mx-20,80)]);c.close_path()
        obj(c,m,hx("6b1f22"),ln,lw,lambda:(soft(c,mx,120,24,18,hx("e07a70"),1) if D else (c.new_path(),c.save(),c.translate(mx-1,120),c.scale(17,13),c.arc(0,0,1,0,2*pi),c.restore(),c.set_source_rgb(*hx("e07a70")),c.fill()),c.rectangle(mx-26,66,52,12),c.set_source_rgb(1,.98,.92),c.fill()))
    elif D:
        def m():path(c,[(mx-30,82),(mx-14,90,mx+8,90,mx+30,74),(mx+26,98,mx+6,108,mx-8,106),(mx-20,104,mx-28,94,mx-30,82)]);c.close_path()
        obj(c,m,hx("6b1f22"),ln,lw*.9,lambda:(soft(c,mx,112,22,12,hx("e07a70"),1),c.new_path(),path(c,[(mx-32,78),(mx-14,90,mx+8,90,mx+32,72),(mx+26,88),(mx+8,99,mx-14,99,mx-27,90)]),c.close_path(),c.set_source_rgb(1,.98,.93),c.fill()));tap(c,[(mx-36,78),(mx-30,83),(mx-27,88)],4,ln);tap(c,[(mx-14,114),(mx,117),(mx+13,112)],3.5,shd,.8)
    else:tap(c,[(mx-20,83),(mx-4,89),(mx+12,87),(mx+24,79)],4.4,ln,1,.2,.2);tap(c,[(mx-8,99),(mx+2,101),(mx+10,99)],3,bd,.9)
    # moustache
    ML=[lambda c:lock(c,mx,63,mx-18,60,mx-46,82 if not D else 86,20 if not D else 24),lambda c:lock(c,mx+1,63,mx+18,58,mx+42,76 if not D else 74,18 if not D else 21)]
    if D:ML+=[lambda c:lock(c,mx-4,66,mx-22,70,mx-38,92,14),lambda c:lock(c,mx+6,66,mx+22,66,mx+36,82,12)]
    mass(c,ML,br,dkn(br,.36),lw*.8,lambda c:([tap(c,P,3.6,bd,.8) for P in([(mx-6,66),(mx-20,68),(mx-36,80)],[(mx+8,66),(mx+20,66),(mx+32,74)])],soft(c,mx+14,60,20,7,bl,.8 if D else .5)))
    # ---- nose
    c.save();c.translate(-8,3)
    if D:
        soft(c,30,34,16,30,shd,.45);soft(c,45,38,15,13,(1,.60,.48),.55);c.new_path();path(c,[(51,14),(55,20,64,29,64,38),(64,50,50,56,40,52)]);c.set_source_rgb(*ln);c.set_line_width(3.6);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();tap(c,[(20,42),(18,50),(26,54)],4.5,ln);tap(c,[(30,52),(37,49),(44,53)],5,ln);soft(c,53,35,6,8,(1,1,.95),.85)
    else:tap(c,[(51,18),(57,35),(54,42),(42,44)],4,ln,1,0,.2);tap(c,[(33,44),(37,46),(41,44)],3,ln,.7);c.new_path();c.move_to(50,18);c.line_to(56,36);c.line_to(42,43);c.close_path();c.set_source_rgba(*shd,.55);c.fill()
    c.restore()
    # ---- eyes
    for x,w,s in((-14,1,-1),(60,.74,1)):
        c.save();c.translate(x,2 if not D else 0);c.scale(w,1)
        if D:
            h=25+9*sho;rx=27;soft(c,0,-10,36,30,shd,.38)
            def ep():path(c,[(-rx,5),(-rx+6,-h*1.0,rx-14,-h*1.32,rx,-4),(rx-1,h*.62,-8,h*1.0,-rx,5)]);c.close_path()
            c.new_path();ep();c.set_source_rgb(1,.99,.95);c.fill();c.save();c.new_path();ep();c.clip();ir=16.5-3.5*sho;ix,iy=6,-2;g=C.RadialGradient(ix+4,iy+7,1,ix,iy,ir);g.add_color_stop_rgb(0,*hx("7fd0f0"));g.add_color_stop_rgb(.62,*hx("2f82b8"));g.add_color_stop_rgb(1,*hx("123a5c"));c.set_source(g);c.arc(ix,iy,ir,0,2*pi);c.fill();c.set_source_rgb(.04,.03,.06);c.arc(ix,iy,ir*.5,0,2*pi);c.fill();c.set_source_rgb(1,1,1);c.arc(ix+6,iy-6,4.6,0,2*pi);c.fill();c.arc(ix-6,iy+7,2.2,0,2*pi);c.fill()
            g=C.LinearGradient(0,-h,0,-2);g.add_color_stop_rgba(0,.35,.16,.25,.6);g.add_color_stop_rgba(1,.35,.16,.25,0);c.set_source(g);c.paint();c.restore()
            tap(c,[(-rx-5,8),(-rx+4,-h*.58),(-2,-h*1.0),(rx-8,-h*.72),(rx+4,-3)],8.5,hx("341812"),1,.2,.5);tap(c,[(-12,h*.72),(4,h*.78),(18,h*.45)],3.4,ln,.75);tap(c,[(-rx+4,-h-6),(0,-h-13),(rx-4,-h-3)],3.6,ln,.7);tap(c,[(-rx-1,0),(-rx-9,-5)],4.5,hx("341812"),1,1,0)
            if not sho:tap(c,[(-18,h+3),(0,h+8),(16,h+2)],3,shd,.9)
        else:
            h=19+7*sho;rx=19
            def ep():path(c,[(-rx,2),(-rx+4,-h*1.22,rx-5,-h*1.25,rx,0),(rx-3,h*.92,-rx+5,h*.98,-rx,2)]);c.close_path()
            c.new_path();ep();c.set_source_rgb(1,.99,.96);c.fill();c.save();c.new_path();ep();c.clip();ix,iy=4,-1;q=1-.26*sho;c.save();c.translate(ix,iy);c.scale(11.5*q,14*q);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(*hx("5a3a26"));c.fill();c.save();c.translate(ix,iy);c.scale(7*q,9*q);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(*hx("241410"));c.fill();c.set_source_rgb(1,1,1);c.arc(ix+4*q,iy-6*q,3.4,0,2*pi);c.fill();c.restore()
            tap(c,[(-rx-3,4),(-rx+3,-h*.62),(0,-h*.96),(rx-4,-h*.66),(rx+3,0)],5.8,hx("3a2018"),1,.35,.5);tap(c,[(-9,h*.76),(2,h*.80),(12,h*.60)],2.4,ln,.8);tap(c,[(-rx+5,-h-5),(0,-h-8),(rx-5,-h-4)],2.4,ln,.65)
        c.restore();y=(-36 if not D else -44)-11*sho;t=-7*sho*s if sho else 0
        if D:
            P=[(x-29*w,y+12),(x-8*w,y-6),(x+12*w,y-8),(x+31*w,y+7)] if not sho else [(x-28*w,y+8+(6 if s<0 else -4)),(x-6*w,y-9),(x+12*w,y-9),(x+30*w,y+6+(-3 if s<0 else 6))]
            if s<0:P=[(p,q) for p,q in P]
            tap(c,P,15,dkn(hair,.62),1,.12 if s<0 else .42,.42 if s<0 else .08);tap(c,[(P[1][0],P[1][1]+1),(P[2][0],P[2][1]+1)],4,hl,.5)
        else:tap(c,[(x-20*w,y+7+(5 if s<0 else -1)*sho),(x-2*w,y-2),(x+22*w,y+4+(-1 if s<0 else 5)*sho)],9.5,dkn(hair,.72),1,.45,.35)
    # ---- fringe that falls out of the hood
    if D:L=[(34,-128,-10,-120,-74,-34,50),(40,-130,6,-108,-44,-48,44),(48,-130,30,-100,-10,-62,40),(56,-128,60,-104,40,-66,34),(62,-126,88,-108,84,-54,36),(20,-132,-60,-128,-88,-6,40),(30,-126,10,-98,-24,-78,40)]
    else:L=[(-30,-128,-66,-100,-80,-40,46),(-14,-130,-38,-96,-50,-52,42),(8,-132,-6,-96,-18,-60,42),(30,-132,24,-98,14,-64,40),(50,-128,54,-98,46,-60,36),(64,-120,80,-96,80,-48,34)]
    LL=[(lambda q:lambda c:lock(c,*q))(q) for q in L]+[lambda c:(path(c,[(-84,-74),(-60,-150,60,-160,92,-84),(60,-104),(0,-96),(-50,-96)]),c.close_path())]
    def hsh(c):
        if D:soft(c,-70,-70,60,60,hd,.95);soft(c,20,-140,110,34,hd,.9);[tap(c,P,8,hl,.65) for P in([(26,-116),(-14,-104),(-52,-60)],[(70,-114),(84,-96),(82,-72)],[(40,-114),(24,-94),(4,-76)])];[tap(c,P,4.5,hd,.8) for P in([(36,-120),(0,-108),(-34,-66)],[(56,-120),(58,-100),(46,-78)],[(18,-124),(-44,-112),(-76,-50)])]
        else:c.new_path();path(c,[(-120,0),(-120,-170),(120,-170),(120,-104),(40,-116,-30,-110,-60,-78),(-70,-50),(-76,0)]);c.set_source_rgb(*hd);c.fill();[tap(c,P,3.6,hd,.9) for P in([(-30,-112),(-54,-92),(-64,-64)],[(10,-112),(-2,-92),(-14,-72)],[(50,-112),(52,-92),(46,-72)])]
    mass(c,LL,hair,dkn(hair,.40),lw,hsh)
    if D:soft(c,-90,-20,34,130,(.10,.05,.18),.55);soft(c,0,-128,110,34,(.10,.05,.18),.55)
def bust(style,e):
    D=style=="film";S=2;s=C.ImageSurface(C.FORMAT_RGB24,W*S,H*S);c=C.Context(s);c.scale(S,S);c.set_source_rgb(*hx("fbf3e2"));c.paint()
    blue=hx("4f7fb0") if not D else hx("2f62c0");ln=hx("2e3a56") if not D else hx("14264e");lw=3.6 if not D else 4.4
    if D:soft(c,450,430,420,420,hx("f6d9a4"),.8)
    c.translate(442,424);c.scale(1.66,1.66);c.save();c.new_path();path(c,[(-300,320),(-300,-300),(300,-300),(300,320)]);c.close_path();c.clip()
    cloak(c,D,blue,ln,lw);hood(c,D,blue,ln,lw,"back");c.save()
    if e=="shock":c.translate(-3,-3)
    face(c,D,e);c.restore();hood(c,D,blue,ln,lw,"front");collar(c,D,blue,ln,lw);c.restore();s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[:,:,:3].copy();a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
    if not D:
        r=np.random.default_rng(1);n=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),1);m=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),30);a=np.clip(a*(1+.012*n/n.std()+.014*m/m.std())[...,None],0,255).astype(np.uint8)
    return a
if __name__=="__main__":
    R=[]
    for st,t in(("priroda","MEKI ANIME"),("film","BAJKOVITI FILM")):
        row=np.hstack([bust(st,e) for e in("calm","shock")]);h=np.full((130,W*2,3),(28,18,21),np.uint8);p=np.vstack([h,row]);s=C.ImageSurface.create_for_data(bytearray(np.dstack([p,np.full(p.shape[:2],255,np.uint8)]).tobytes()),C.FORMAT_RGB24,p.shape[1],p.shape[0]);c=C.Context(s);f.txt(c,t,W,64,84,(1,.87,.48));s.flush();p=np.frombuffer(s.get_data(),np.uint8).reshape(*p.shape[:2],4)[:,:,:3].copy();R.append(p)
    cv2.imwrite("Nas lik u dva stila.jpg",np.vstack(R),[1,93])
