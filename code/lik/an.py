import sys,math,random,cv2,numpy as np,cairocffi as C,film as f
from film import hx
W,H=1080,1920;f.W,f.H=W,H;pi=math.pi;sin=math.sin;cos=math.cos
def surf():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def arr(s):return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
rg=np.random.default_rng(5)
def noise(s,h=H,w=W):
    n=cv2.GaussianBlur(rg.normal(size=(h,w)).astype(np.float32),(0,0),s);return n/n.std()
def mask(c,fill):
    s=C.ImageSurface(C.FORMAT_A8,W,H);k=C.Context(s);k.set_matrix(c.get_matrix());k.set_source_rgba(1,1,1,1);fill(k);s.flush()
    m=np.frombuffer(s.get_data(),np.uint8).reshape(H,s.get_stride())[:,:W].copy();ys=np.flatnonzero(m.any(1));xs=np.flatnonzero(m.any(0))
    return None if not len(ys) else (m,ys[0],ys[-1]+1,xs[0],xs[-1]+1)
def put(c,x0,y0,rgb,al):
    h,w=al.shape;b=np.zeros((h,w,4),np.uint8);b[...,:3]=np.clip(rgb*al[...,None]*255,0,255);b[...,3]=al*255;s=C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_ARGB32,w,h,w*4);c.save();c.identity_matrix();c.set_source_surface(s,x0,y0);c.paint();c.restore()
def shift(a,dx,dy):
    return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]))
class St:
    def __init__(s,**k):s.__dict__.update(dict(lw=5,ink=lambda c:tuple(v*.25 for v in c),off=.13,soft=0,sh=(.60,.50,.66),rim=0,vol=0,eye="fairy",W=90,J=60,Cy=126,cw=34,big=1,nose="soft",hatch=0,cel2=0));s.__dict__.update(k)
S=None;LX,LY=722,1130
def shape(c,path,col,k=1,lw=None,off=None,ink=None,flat=False):
    """fill + shadow on the side away from the candle + outline, in the current style"""
    def fill(q):
        c.new_path();path();p=c.copy_path();fr=c.get_fill_rule();c.new_path();q.set_fill_rule(fr);q.new_path();q.append_path(p);q.fill()
    m=mask(c,fill)
    if m is None:return
    M,y0,y1,x0,x1=m;P=6;A=np.pad(M[y0:y1,x0:x1],P);al=A.astype(np.float32)/255;h,w=A.shape;sz=min(h,w);base=np.float32(col[::-1]);sh=base*np.float32(S.sh[::-1])
    if S.vol and not flat:                          # rounded, computer-film look
        d=cv2.distanceTransform((A>127).astype(np.uint8),2,5);R=min(max(d.max(),1),S.vol*k);q=np.clip(d/R,0,1);hh=R*np.sqrt(np.clip(1-(1-q)**2,0,1));hh=cv2.GaussianBlur(hh,(0,0),max(1.2,R*.16));gx=cv2.Sobel(hh,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(hh,cv2.CV_32F,0,1)/8;nz=1/np.sqrt(1+gx*gx+gy*gy);nx,ny=-gx*nz,-gy*nz
        yy,xx=np.mgrid[y0-P:y0-P+h,x0-P:x0-P+w].astype(np.float32);lx,ly,lz=LX-xx,LY-yy,230.;l=np.sqrt(lx*lx+ly*ly+lz*lz);wrap=np.clip(((nx*lx+ny*ly+nz*lz)/l+.35)/1.35,0,1);sky=np.clip(nz*.75-ny*.5,0,1);hz=lz/l+1;sp=np.clip((nx*lx/l+ny*ly/l+nz*hz)/np.sqrt((lx/l)**2+(ly/l)**2+hz*hz),0,1)**30
        rgb=base*(.34+.30*sky+.62*wrap)[...,None]+base**.5*np.float32([.02,.05,.16])*(np.clip(1-np.abs(wrap-.35)*3,0,1))[...,None]+sp[...,None]*np.float32([.10,.13,.16])
    else:
        o=(S.off if off is None else off)*sz if not flat else 0;o=min(o,70)
        if o>.5:
            s_=np.clip(al-shift(al,o,o*.28),0,1)
            if S.soft:s_=cv2.GaussianBlur(s_,(0,0),max(1,S.soft*min(1,sz/160)))*1.15
            s_=np.clip(s_,0,1)
        else:s_=np.zeros_like(al)
        rgb=base*(1-s_[...,None])+sh*s_[...,None]
        if S.cel2 and sz>70 and not flat:t_=np.clip(al-shift(al,o*.42,o*.1),0,1)[...,None];rgb=rgb*(1-t_)+sh*.62*t_
        if S.rim and not flat and sz>16:
            q=S.rim*min(1,sz/110);r_=np.clip(al-shift(al,-q,-q*.35),0,1)[...,None]*.8;rgb=rgb*(1-r_)+r_*np.clip(base*1.25+np.float32([.12,.28,.42]),0,1)
        if S.hatch and sz>60 and not flat:
            yy,xx=np.mgrid[y0-P:y0-P+h,x0-P:x0-P+w];e=np.clip(al-shift(al,o*1.7,o*.5),0,1)*(((xx+yy*.9)%13)<4.6);e=e[...,None]*.8;rgb=rgb*(1-e)+e*np.float32([.05,.03,.05])
    put(c,x0-P,y0-P,np.clip(rgb,0,1),al)
    L=S.lw if lw is None else lw
    if L and not S.vol:c.new_path();path();c.set_source_rgb(*(ink or S.ink(col)));c.set_line_width(L);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.new_path()
def tap(c,P,w,col,a=1,ends=(0,0)):
    """tapered ink stroke through points"""
    P=[P[0]]+list(P)+[P[-1]];Q=[]
    for i in range(1,len(P)-2):
        for j in range(12):
            t=j/12;q=[.5*((2*P[i][k])+(-P[i-1][k]+P[i+1][k])*t+(2*P[i-1][k]-5*P[i][k]+4*P[i+1][k]-P[i+2][k])*t*t+(-P[i-1][k]+3*P[i][k]-3*P[i+1][k]+P[i+2][k])*t**3) for k in(0,1)];Q.append(q)
    Q.append(P[-1]);n=len(Q)-1;U=[];D=[]
    for i,(x,y) in enumerate(Q):
        a_=Q[max(0,i-1)];b=Q[min(n,i+1)];dx,dy=b[0]-a_[0],b[1]-a_[1];l=math.hypot(dx,dy) or 1;u=i/n;ww=w/2*max(sin(pi*u)**.7,ends[0]*(1-u),ends[1]*u);U.append((x-dy/l*ww,y+dx/l*ww));D.append((x+dy/l*ww,y-dx/l*ww))
    c.new_path();[c.line_to(*p) for p in U+D[::-1]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def crv(c,x,*p):
    c.move_to(*x)
    for q in p:c.curve_to(*q)
def E(c,x,y,rx,ry,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def soft(c,x,y,rx,ry,col,a):
    c.save();c.translate(x,y);c.scale(rx,ry);g=C.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
# ------------------------------------------------ eyes, one drawing per style
DK=(.10,.06,.09)
def eye(c,x,y,w,shock,iris,lid,side,skin):
    """w: width factor (far eye is narrower), side -1 near / +1 far, lid 0 open..1 happy closed"""
    T=S.eye;c.save();c.translate(x,y);c.scale(w,1);k=S.big
    line=tuple(v*.28 for v in skin) if T in("fairy","film3d","farm") else DK
    if lid>=1:
        tap(c,[(-27*k,6),(-10*k,-12*k),(10*k,-12*k),(27*k,6)],9 if T!="farm" else 6,line,1,(.4,.4));c.restore();return
    if T in("fairy","film3d"):
        rx,ry=(30,31+7*shock) if T=="fairy" else (33,34+6*shock);ry*=1-.42*lid
        def p():
            if T=="film3d":E(c,0,0,rx,ry)
            else:crv(c,(-rx-3,5),(-rx+4,-ry*1.05,rx-8,-ry*1.25,rx+3,-1),(rx-2,ry*.85,-rx+10,ry*1.0,-rx-3,5));c.close_path()
        c.new_path();p();c.set_source_rgb(1,.99,.95);c.fill();c.save();c.new_path();p();c.clip()
        ir=(17-3.5*shock)*(1.12 if T=="film3d" else 1);ix=9;c.new_path();E(c,ix,1,ir,ir*1.05);g=C.RadialGradient(ix+3,6,1,ix,1,ir*1.05);g.add_color_stop_rgb(0,*[min(1,v*1.7+.1) for v in iris]);g.add_color_stop_rgb(.7,*iris);g.add_color_stop_rgb(1,*[v*.35 for v in iris]);c.set_source(g);c.fill();c.new_path();E(c,ix,1,ir*.5,ir*.52);c.set_source_rgb(.04,.03,.05);c.fill();c.new_path();E(c,ix+ir*.36,-ir*.34,ir*.27,ir*.3);E(c,ix-ir*.4,ir*.42,ir*.12,ir*.12);c.set_source_rgb(1,1,1);c.fill()
        g=C.LinearGradient(0,-ry,0,-ry*.2);g.add_color_stop_rgba(0,.35,.18,.3,.5);g.add_color_stop_rgba(1,.35,.18,.3,0);c.set_source(g);c.paint();c.restore()
        tap(c,[(-rx-6,7),(-rx+6,-ry*.72),(0,-ry*1.02),(rx-6,-ry*.72),(rx+5,0)],9 if T=="fairy" else 6.5,line,1,(.25,.7));tap(c,[(-rx*.5,ry*.86),(rx*.2,ry*.95),(rx*.8,ry*.55)],3.5,line,.7)
        tap(c,[(-rx+2,-ry-9),(0,-ry-15),(rx-2,-ry-7)],3.5,line,.6)
        if T=="fairy" and lid<.5:tap(c,[(rx,-6),(rx+7,-12),(rx+13,-13)],5,line,1,(1,0))
    elif T in("cel","dark"):
        ry=(33 if T=="cel" else 17)*(1-.45*lid)+5*shock;rx=29
        P=[(-rx,-ry*.55),(-rx*.35,-ry),(rx*.6,-ry*.92),(rx,-ry*.35),(rx*.86,ry*.45),(rx*.3,ry*.86),(-rx*.55,ry*.78),(-rx*.9,ry*.1)]
        if T=="dark":P=[(-rx,-ry*.2),(-rx*.2,-ry*.95),(rx*.7,-ry*.8),(rx+3,ry*.1),(rx*.4,ry*.75),(-rx*.5,ry*.65)]
        c.new_path();[c.line_to(*p) for p in P];c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();c.save();c.clip()
        irx,iry=((15-5*shock,24-9*shock) if T=="cel" else (9-3*shock,11-3*shock));ix=7
        c.new_path();E(c,ix,0,irx,iry);g=C.LinearGradient(0,-iry,0,iry);g.add_color_stop_rgb(0,*[v*.22 for v in iris]);g.add_color_stop_rgb(.5,*iris);g.add_color_stop_rgb(1,*[min(1,v*1.7+.15) for v in iris]);c.set_source(g);c.fill_preserve();c.set_source_rgb(*DK);c.set_line_width(3.5);c.stroke();c.new_path();E(c,ix,1,irx*.42,iry*.48);c.set_source_rgb(*DK);c.fill();c.new_path();E(c,ix+irx*.4,-iry*.45,irx*.36,iry*.26);E(c,ix-irx*.4,iry*.5,irx*.2,iry*.14);c.set_source_rgb(1,1,1);c.fill()
        c.set_source_rgba(.25,.2,.45,.45);c.rectangle(-60,-60,120,60-ry*.62);c.fill();c.restore()
        tap(c,[(-rx-7,-ry*.35),(-rx*.5,-ry*1.02),(rx*.5,-ry*1.0),(rx+7,-ry*.25)],13 if T=="cel" else 11,DK,1,(.35,.75));tap(c,[(-rx*.5,ry*.86),(0,ry*.93),(rx*.75,ry*.62)],4.5,DK)
        tap(c,[(-rx*.8,-ry-10),(0,-ry-15),(rx*.9,-ry-8)],4,DK,.85)
        if T=="dark":tap(c,[(-rx*.8,ry+7),(0,ry+13),(rx*.8,ry+5)],3.5,DK,.7);tap(c,[(-rx*.4,ry+16),(rx*.1,ry+20),(rx*.6,ry+14)],3,DK,.5)
    elif T=="chibi":
        ry=47*(1-.4*lid);rx=37;c.new_path();E(c,0,0,rx,ry);c.set_source_rgb(1,1,1);c.fill_preserve();c.save();c.clip();q=1-.36*shock;c.new_path();E(c,5,3,31*q,41*q);g=C.LinearGradient(0,-40,0,42);g.add_color_stop_rgb(0,*[v*.16 for v in iris]);g.add_color_stop_rgb(.55,*iris);g.add_color_stop_rgb(1,*[min(1,v*1.9+.25) for v in iris]);c.set_source(g);c.fill()
        c.new_path();E(c,5,6,13*q,18*q);c.set_source_rgb(*DK);c.fill();c.new_path();E(c,16*q,-17*q,11*q,13*q);E(c,-9*q,17*q,6*q,7*q);E(c,-13*q,3,3,3.5);c.set_source_rgb(1,1,1);c.fill();c.restore();tap(c,[(-rx-6,-6),(-rx*.72,-ry*.8),(0,-ry*1.06),(rx*.72,-ry*.8),(rx+6,-4)],14,DK,1,(.4,.7));tap(c,[(-rx*.45,ry*.95),(rx*.1,ry*1.02),(rx*.6,ry*.85)],4,DK)
    elif T=="farm":
        ry=(24+5*shock)*(1-.4*lid);rx=23;c.new_path();crv(c,(-rx,3),(-rx+3,-ry*1.25,rx-3,-ry*1.25,rx,2),(rx-4,ry*.95,-rx+4,ry*.95,-rx,3));c.set_source_rgb(1,.99,.95);c.fill_preserve();c.save();c.clip();ir=12-2.5*shock;c.new_path();E(c,6,0,ir,ir*1.15);c.set_source_rgb(*[v*.75 for v in iris]);c.fill();c.new_path();E(c,6,0,ir*.55,ir*.66);c.set_source_rgb(.08,.05,.07);c.fill();c.new_path();E(c,9.5,-5,3.4,3.8);c.set_source_rgb(1,1,1);c.fill();c.restore()
        tap(c,[(-rx-3,4),(-rx*.6,-ry*.72),(0,-ry*.96),(rx*.6,-ry*.72),(rx+3,2)],6.5,line,1,(.5,.6));tap(c,[(-rx*.5,ry*.72),(0,ry*.8),(rx*.6,ry*.62)],2.8,line,.8)
    c.restore()
# ------------------------------------------------ head
def spikes(c,A,B,n,dep,bend=.0,jit=0,seed=1,inner=None):
    """lock-shaped fringe between two points, tips along the normal"""
    q=random.Random(seed);x0,y0=A;x1,y1=B;L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L,(x1-x0)/L
    for i in range(n):
        a=i/n;b=(i+1)/n;d=dep*(1+q.uniform(-jit,jit))*(1 if inner is None else inner(a));mx=(a+b)/2+bend/n;tx,ty=x0+(x1-x0)*mx+nx*d,y0+(y1-y0)*mx+ny*d;bx,by=x0+(x1-x0)*b,y0+(y1-y0)*b;px,py=c.get_current_point()
        c.curve_to(px+nx*d*.55,py+ny*d*.55,tx-(x1-x0)/L*6,ty-ny*d*.2,tx,ty);c.curve_to(tx+nx*-d*.25,ty-ny*d*.45,bx+nx*d*.35,by+ny*d*.35,bx,by)
def head(c,who):
    """local space: face turned to +x (towards the candle)"""
    sk=who["skin"];hair=who["hair"];shock=who.get("shock",0);W_,J,Cy,cw=S.W*who.get("w",1),S.J*who.get("j",1),S.Cy*who.get("cy",1),S.cw*who.get("w",1);tx=15;ln=tuple(v*.28 for v in sk) if S.eye in("fairy","film3d","farm") else DK;young=who.get("young",0)
    # ear, neck
    shape(c,lambda:crv(c,(-46,70),(-44,120,-52,150,-70,190),(-20,215,40,215,72,185),(56,150,52,120,54,80)),tuple(v*.86 for v in sk),lw=S.lw*.8)
    if who.get("ear",1):shape(c,lambda:E(c,-W_+2,16,17,25,-.15),sk,lw=S.lw*.8);tap(c,[(-W_-4,4),(-W_+6,8),(-W_,26)],4,ln,.7)
    def contour():
        c.move_to(-W_,-25);c.curve_to(-W_-1,24,-J-15,60,-J,82);c.curve_to(-J+16,Cy-16,tx-cw,Cy,tx,Cy);c.curve_to(tx+cw*.85,Cy,J*.95-2,Cy-22,J*1.06,80);c.curve_to(W_*.99,54,W_*.93,20,W_*.95,-20);c.curve_to(W_*1.02,-140,-W_*1.02,-140,-W_,-25);c.close_path()
    shape(c,contour,sk,1.6)
    # blush, light on nose bridge
    bl=.42 if S.eye in("chibi",) else .30 if S.eye in("fairy","film3d","farm") else .0
    if bl:[soft(c,x,48,27,17,(.95,.32,.26),bl) for x in(-44,66)]
    if S.eye=="chibi":[tap(c,[(x-10+q*9,54),(x-14+q*9,44)],3,(.85,.25,.25),.8) for x in(-44,64) for q in range(3)]
    # beard sits on the jaw
    if hair and who.get("beard"):
        bcol=who["beard"];lg=who.get("long",0);sp=S.eye in("cel","dark");n=9 if sp else 6 if S.eye!="chibi" else 5
        def p():
            c.move_to(-W_-1,14);c.curve_to(-J-22,50,-J-10,70,-J-6,88+lg*20)
            if sp:spikes(c,(-J-6,88+lg*20),(tx+4,Cy+16+lg*70),4,20,.6,.3,3);spikes(c,(tx+4,Cy+16+lg*70),(J+8,82+lg*16),4,20,.0,.3,4)
            else:c.curve_to(-J+4,Cy+12+lg*62,tx-28,Cy+18+lg*92,tx+4,Cy+20+lg*96);c.curve_to(tx+42,Cy+14+lg*84,J+8,Cy+4+lg*50,J+9,80+lg*16)
            c.curve_to(W_*.97+2,56,W_*.97,40,W_*.95,10);c.curve_to(W_*.80,46,W_*.78,58,58,63);c.curve_to(42,54,34,56,24,62);c.curve_to(10,54,-8,56,-20,66);c.curve_to(-52,64,-62,40,-W_-1,14);c.close_path()
        shape(c,p,bcol,1.3)
        for a in range(-3,4):
            if a:tap(c,[(tx+a*13,92+abs(a)*-3),(tx+a*12,108+lg*30),(tx+a*9,Cy+4+lg*60-abs(a)*5)],4.2,tuple(v*.5 for v in bcol),.8)
    # mouth
    mx=21;my=86
    if shock:
        rx,ry=(17,22) if S.eye!="chibi" else (19,20);ry*=1.1
        def mo():crv(c,(mx-rx,my-8),(mx-rx*.6,my-ry*.95,mx+rx*.7,my-ry*.95,mx+rx,my-8),(mx+rx*1.05,my+ry*.9,mx-rx*.9,my+ry*1.05,mx-rx,my-8));c.close_path()
        c.new_path();mo();c.set_source_rgb(.36,.07,.10);c.fill();c.save();c.new_path();mo();c.clip();c.new_path();E(c,mx-1,my+ry*.8,rx*.8,ry*.5);c.set_source_rgb(.90,.42,.40);c.fill();c.rectangle(mx-rx,my-ry,rx*2.2,ry*.44);c.set_source_rgb(1,.98,.93);c.fill();c.restore();c.new_path();mo();c.set_source_rgb(*ln);c.set_line_width(4.5);c.stroke()
    else:
        w=who.get("grin",30)
        def mo():crv(c,(mx-w,my-11),(mx-w*.3,my-3,mx+w*.3,my-3,mx+w*.86,my-13),(mx+w*.7,my+20,mx-w*.5,my+23,mx-w,my-11));c.close_path()
        c.new_path();mo();c.set_source_rgb(.36,.07,.10);c.fill();c.save();c.new_path();mo();c.clip();c.rectangle(mx-w,my-15,w*2,15);c.set_source_rgb(1,.98,.93);c.fill()
        if who.get("gap"):c.rectangle(mx-1,my-14,8,14);c.set_source_rgb(.36,.07,.10);c.fill()
        c.new_path();E(c,mx,my+17,w*.6,9);c.set_source_rgb(.90,.42,.40);c.fill();c.restore();tap(c,[(mx-w-5,my-15),(mx-w*.5,my-6),(mx+w*.3,my-5),(mx+w*.9+4,my-17)],6,ln,1,(.5,.5));tap(c,[(mx-w,my-9),(mx-w*.4,my+17),(mx+w*.4,my+15),(mx+w*.86,my-11)],4,ln)
    # nose
    big=who.get("nose",1)
    if S.nose=="soft":
        shape(c,lambda:crv(c,(16,38),(8,46,8,60,20,60),(28,64,44,62,46,52),(48,40,36,28,26,30)),tuple(min(1,v*1.02) for v in sk),1,0,off=.25) if big<1.2 else shape(c,lambda:E(c,27,44,21*big*.8,17*big*.8),tuple((sk[0],sk[1]*.86,sk[2]*.8)),1,S.lw*.6);tap(c,[(10,48),(14,59),(26,61),(40,59),(46,49)],4.5,ln,.8);tap(c,[(20,2),(27,18),(29,30)],3,ln,.35)
    elif S.nose=="sharp":
        tap(c,[(30,8),(41,34),(47,46),(33,53)],6,ln,1,(0,.4));tap(c,[(20,50),(24,55),(30,54)],4,ln);c.new_path();[c.line_to(*p) for p in((29,10),(41,36),(46,46),(33,52),(24,44))];c.close_path();c.set_source_rgba(.35,.1,.15,.28 if S.eye=="cel" else .5);c.fill()
    elif S.nose=="dot":tap(c,[(24,40),(30,44),(27,47)],5,ln)
    elif S.nose=="farm":
        if big>1.2:shape(c,lambda:E(c,27,43,19,14),(sk[0],sk[1]*.85,sk[2]*.8),1,3.5)
        else:tap(c,[(28,24),(36,42),(33,48),(22,49)],4.5,ln,.9)
    # moustache
    if who.get("beard") and who.get("must",1):
        b=who["beard"]
        for g in(-1,1):shape(c,lambda:crv(c,(25,59),(25+g*14,54,25+g*30,60,25+g*44,78),(25+g*30,76,25+g*12,74,25,68)),b,1,S.lw*.7,off=.2)
    # eyes + brows
    ey=5 if S.eye not in("chibi",) else 14;gp=S.W/90;lid=who.get("lid",0)
    for x,w,sd in((-33*gp,1,-1),(50*gp,.84,1)):
        if S.eye=="farm" or S.eye=="film3d" or S.eye=="fairy":soft(c,x,ey-6,34,30,(.6,.2,.25),.14)
        eye(c,x,ey,w*who.get("e",1),shock,who["iris"],lid if not isinstance(lid,tuple) else lid[(sd+1)//2],sd,sk)
        BRW.append((x,w,sd))
    c.new_path()
def brows(c,who):
    shock=who.get("shock",0);hair=who["hair"];ey=5 if S.eye!="chibi" else 14;gp=S.W/90
    for x,w,sd in((-33*gp,1,-1),(50*gp,.84,1)):
        bc=who.get("brow") or tuple(v*.75 for v in hair);by=ey-(54 if S.eye in("fairy","film3d","chibi","cel") else 40)*(1.12 if S.eye=="chibi" else 1)-10*shock+8*(who.get("low",0));t=who.get("tilt",0)*sd;up=who.get("up",0)
        P=[(x-28*w,by+7+t*9),(x-8*w,by-7+t*2-up),(x+12*w,by-6-t*3-up),(x+30*w,by+6-t*9)]
        if S.eye in("cel","dark"):P=[(x-30*w,by+t*13),(x+4*w,by-9-t*2),(x+31*w,by+3-t*12)]
        th=who.get("bt",1)*(17 if S.eye in("fairy","film3d") else 13 if S.eye!="chibi" else 10);tap(c,P,th,bc,1,(.35,.5) if S.eye in("fairy","film3d") else (.7,.1) if sd<0 else (.1,.7))
    if S.eye=="cel" and shock:                       # sweat drop
        c.new_path();crv(c,(-72,18),(-86,44,-84,60,-71,60),(-57,60,-56,44,-72,18));c.set_source_rgb(.78,.92,1);c.fill_preserve();c.set_source_rgb(*DK);c.set_line_width(4);c.stroke()
SKH=hx("f3c49c");BR=hx("7a4a2a");BRW=[]
def bangs(c,col,n=5,dep=34,y=-100):
    k={"cel":1.45,"dark":1.55,"chibi":1.0}.get(S.eye,.95)
    def p():c.move_to(-88,y+50);spikes(c,(-88,y+50),(88,y+10),n if S.eye not in("cel","dark") else n+2,dep*k,.5,.35,11);c.curve_to(98,-90,60,-140,0,-140);c.curve_to(-70,-140,-104,-80,-88,y+50);c.close_path()
    shape(c,p,col,1.2)
    for a in(-46,-12,26):tap(c,[(a+18,-116),(a+4,-90),(a-4,-66)],5,tuple(min(1,v*1.7+.05) for v in col),.6)
def hero(c):
    who=dict(skin=SKH,hair=hx("5a3620"),beard=BR,iris=hx("3f7fb8"),shock=1,up=4,ear=0,tilt=-.7,cy=1.0,bt=1)
    blue=hx("3568c8");ch=S.eye=="chibi";c.save();c.translate(330,820 if not ch else 900);k=1.62 if not ch else 1.95;c.scale(k,k)
    c.save();b=1 if not ch else .74;c.translate(0,0 if not ch else 16);c.scale(b,b)
    red=hx("b8422e")
    shape(c,lambda:(crv(c,(-96,250),(-150,420,-160,560,-168,740)),c.line_to(170,740),c.curve_to(168,560,160,420,120,250),c.close_path()),red,1.6)
    for a in(-60,0,70):tap(c,[(a*.8,410),(a,500),(a*1.15,640)],8,tuple(v*.45 for v in red),.7)
    shape(c,lambda:(crv(c,(-142,455),(-60,486,60,486,146,452)),c.line_to(150,492),c.curve_to(60,528,-60,528,-148,494),c.close_path()),hx("4a2c1c"));shape(c,lambda:(c.rectangle(-26,468,56,50)),hx("d9a43c"),1,S.lw*.8)
    shape(c,lambda:crv(c,(-120,250),(-178,330,-196,440,-176,560),(-150,580,-120,572,-108,556),(-116,470,-100,380,-70,300)),tuple(v*.86 for v in red),1)
    shape(c,lambda:crv(c,(-176,556),(-184,600,-160,632,-134,626),(-112,616,-108,584,-114,560),(-130,570,-156,570,-176,556)),SKH,1);[tap(c,[(a,600),(a+2,622)],4,(.35,.18,.12),.8) for a in(-152,-138)]
    # arm that holds the candle
    shape(c,lambda:crv(c,(60,270),(90,380,160,420,216,398),(238,380,240,346,224,326),(190,340,166,300,140,210)),red,1.1);tap(c,[(116,310),(146,352),(190,368)],7,tuple(v*.45 for v in red),.7)
    shape(c,lambda:crv(c,(212,402),(238,392,244,346,228,320),(214,318,202,326,198,336),(208,358,204,386,194,398)),tuple(min(1,v*1.25) for v in red),1,off=.2)
    c.restore()
    # hood back, face, hair, hood front
    c.new_path();crv(c,(-84,140),(-126,40,-120,-80,-50,-122),(20,-146,100,-116,112,-30),(120,40,104,110,70,146));c.close_path();c.set_source_rgb(*[v*.22 for v in blue]);c.fill()
    head(c,who);bangs(c,who["hair"])
    def hood():
        c.move_to(-110,176);c.curve_to(-182,60,-172,-92,-96,-150);c.curve_to(-128,-196,-176,-214,-232,-196);c.curve_to(-160,-258,-20,-226,58,-164);c.curve_to(134,-108,142,-10,122,70);c.curve_to(116,120,98,160,66,186);c.close_path()
        c.move_to(56,150);c.curve_to(92,104,108,30,101,-28);c.curve_to(92,-104,20,-128,-42,-108);c.curve_to(-104,-76,-108,34,-72,150);c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD);shape(c,hood,blue,1.4,off=.09);c.set_fill_rule(C.FILL_RULE_WINDING)
    for P in([(-110,-60),(-134,10),(-122,100)],[(-86,-146),(-40,-176),(30,-150)],[(-120,-176),(-90,-168),(-66,-140)]):tap(c,P,8,tuple(v*.45 for v in blue),.75)
    if not S.vol:tap(c,[(110,-60),(122,-6),(114,66)],6,tuple(min(1,v*1.5+.2) for v in blue),.7)
    brows(c,who)
    # mantle
    c.save();c.scale(b,b) if not ch else (c.translate(0,22),c.scale(.86,.80))
    shape(c,lambda:(c.move_to(-92,140),c.curve_to(-160,170,-196,230,-200,318),c.curve_to(-150,352,-90,366,-20,368),c.curve_to(60,366,120,340,160,296),c.curve_to(156,220,130,170,84,136),c.curve_to(60,196,-50,200,-92,140),c.close_path()),blue,1.5)
    for P in([(-110,186),(-130,240),(-134,330)],[(-34,222),(-36,270),(-26,350)],[(76,196),(92,240),(104,316)]):tap(c,P,9,tuple(v*.45 for v in blue),.75)
    shape(c,lambda:E(c,2,190,17,17),hx("e0b04a"),1,S.lw*.8)
    tap(c,[(-88,152),(-40,196),(10,204),(56,186),(84,148)],8,tuple(v*.45 for v in blue),.8);c.restore()
    # hand + candle
    c.save()
    if ch:c.translate(0,16);c.scale(.74,.74)
    c.translate(-12,78)
    m=c.get_matrix();sil=hx("aab2bd")
    shape(c,lambda:crv(c,(262,250),(262,226,300,226,300,250),(300,272,262,272,262,250)),sil,1,S.lw*.8);shape(c,lambda:E(c,254,238,54,14),sil,1,S.lw*.9);shape(c,lambda:(c.rectangle(238,128,34,108)),hx("fff1cc"),1,S.lw*.8,off=.3);shape(c,lambda:crv(c,(236,132),(240,122,270,122,274,132),(276,152,268,160,264,146),(258,142,250,176,246,146),(240,146,236,142,236,132)),hx("fff8e0"),1,S.lw*.5)
    shape(c,lambda:crv(c,(214,250),(214,226,236,222,252,232),(262,246,258,280,238,288),(218,288,212,272,214,250)),SKH,1,S.lw*.9,off=.2)
    for q in range(4):shape(c,lambda:E(c,250+q*2-abs(q-1.5)*3,240+q*13,17,7.5,.12),SKH,1,S.lw*.7,off=.15)
    shape(c,lambda:E(c,240,229,9,17,.9),SKH,1,S.lw*.7,off=.15);tap(c,[(255,126),(256,116),(255,108)],5,(.15,.08,.08),1,(1,1))
    p=c.user_to_device(255,112);c.restore();c.restore();return p
def cap(c,col,tail=1):
    def p():
        c.move_to(-94,-34);c.curve_to(-100,-120,-40,-164,20,-150);c.curve_to(-40,-196,-120,-190,-150,-120) if tail else c.curve_to(10,-150,-100,-190,-150,-120);c.curve_to(-160,-84,-158,-60,-150,-34);c.curve_to(-140,-24,-128,-26,-122,-36);c.curve_to(-122,-70,-112,-96,-96,-104);c.line_to(-94,-34);c.close_path()
    def crown():c.move_to(-98,-30);c.curve_to(-108,-128,-50,-168,8,-164);c.curve_to(70,-160,104,-110,97,-34);c.close_path()
    def tl():crv(c,(-60,-140),(-120,-176,-168,-130,-164,-56),(-160,-36,-138,-36,-136,-56),(-138,-90,-118,-106,-88,-104));c.close_path()
    shape(c,tl,tuple(v*.9 for v in col),1);shape(c,crown,col,1.3);shape(c,lambda:E(c,-150,-34,21,21),hx("f6ead0"),1,S.lw*.8)
    [tap(c,[(a,-142+abs(a)*.25),(a*1.15,-100),(a*1.2,-62)],6,tuple(v*.5 for v in col),.6) for a in(-48,0,48)]
    shape(c,lambda:(crv(c,(-102,-44),(-50,-68,50,-70,100,-46),(108,-34,106,-18,98,-12),(50,-36,-50,-34,-100,-10),(-110,-18,-110,-36,-102,-44)),c.close_path()),tuple(min(1,v*1.25+.08) for v in col),1)
def bedback(c):
    wd=hx("8a5636")
    shape(c,lambda:(c.move_to(520,1300),c.line_to(520,600),c.curve_to(640,580,660,500,830,486),c.curve_to(980,490,1030,560,1160,590),c.line_to(1160,1300),c.close_path()),wd,1.2,off=.03)
    for x in(560,690,820,950):shape(c,lambda:c.rectangle(x,600-(38 if 650<x<900 else 0),112,420),hx("74452b"),1,S.lw*.8,off=.10)
    shape(c,lambda:(c.rectangle(486,560,56,900)),hx("9a6240"),1);shape(c,lambda:E(c,514,536,42,42),hx("a86c46"),1)
    for x,y,w in((740,860,270),(985,835,270)):shape(c,lambda:(crv(c,(x-w/2,y-80),(x-w*.2,y-108,x+w*.2,y-108,x+w/2,y-80),(x+w*.55,y-20,x+w*.55,y+40,x+w/2,y+90),(x+w*.2,y+110,x-w*.2,y+110,x-w/2,y+90),(x-w*.55,y+40,x-w*.55,y-20,x-w/2,y-80)),c.close_path()),hx("f0e4cc"),1,off=.10);tap(c,[(x-w*.40,y-60),(x-w*.3,y-30),(x-w*.28,y)],6,hx("b8a488"),.8)
def strangers(c):
    ch=S.eye=="chibi";q=1.12 if ch else 1
    A=dict(skin=hx("eab48c"),hair=hx("3a2620"),beard=hx("3e2a22"),iris=hx("5a7a3a"),grin=34,gap=1,nose=1.5,w=1.08,j=1.2,long=.35,lid=.38,up=5,tilt=.3,bt=1.35,e=.92,cy=.98)
    B=dict(skin=hx("fbd6b6"),hair=hx("b06a2c"),iris=hx("8a5a30"),grin=31,w=.92,j=.88,young=1,lid=1 if S.eye in("chibi","cel","farm") else .25,up=6,bt=.8,nose=1,tilt=-.2,cy=1.0)
    for who,x,y,s,col,rot in((B,936,752,.96*q,hx("d08a2e"),.10),(A,712,776,1.0*q,hx("3f8f6a"),-.05)):
        c.save();c.translate(x,y);c.scale(-s,s);c.rotate(rot)
        shape(c,lambda:(crv(c,(-60,130),(-150,160,-180,220,-190,330)),c.line_to(190,330),c.curve_to(180,220,150,160,66,128),c.close_path()),hx("e8dcc6"),1);[tap(c,[(a,170),(a*1.3,220),(a*1.4,290)],7,hx("a89a86"),.7) for a in(-70,70)];tap(c,[(-50,150),(10,196),(62,146)],8,hx("a89a86"),.9)
        head(c,who)
        if who is B:bangs(c,who["hair"],5,30,-74)
        cap(c,col);brows(c,who);c.restore()
def blanket(c):
    red=hx("a8323a")
    def top():c.move_to(500,1190);c.curve_to(560,1080,640,1040,730,1050);c.curve_to(810,1058,840,1090,880,1070);c.curve_to(930,1030,1010,1010,1120,1040)
    shape(c,lambda:(top(),c.line_to(1140,1980),c.line_to(470,1980),c.close_path()),red,1.2,off=.05)
    c.save();c.new_path();top();c.line_to(1140,1980);c.line_to(470,1980);c.close_path();c.clip();lt=(1,.72,.5)
    for i in range(8):x=520+i*92;tap(c,[(x+20,1040),(x+6,1300),(x-22,1620),(x-40,1960)],16,lt,.34,(1,1))
    for y in(1200,1340,1490,1650,1820):tap(c,[(470,y+60),(640,y),(800,y+26),(960,y-20),(1120,y+8)],16,lt,.34,(1,1))
    for P in([(690,1130),(660,1260),(676,1420)],[(860,1120),(880,1240),(850,1400)],[(1000,1110),(1016,1230),(990,1390)],[(760,1500),(740,1640),(764,1800)],[(930,1480),(950,1640),(920,1820)]):tap(c,P,20,tuple(v*.4 for v in red),.6)
    c.restore()
    def hem():top();c.line_to(1120,1104);c.curve_to(1010,1076,940,1096,888,1132);c.curve_to(840,1152,800,1124,730,1114);c.curve_to(640,1106,580,1146,520,1240);c.close_path()
    shape(c,hem,hx("f0e2c4"),1,off=.18);[tap(c,P,6,hx("a8947a"),.8) for P in([(640,1066),(650,1090),(644,1112)],[(800,1070),(800,1100),(806,1126)],[(960,1046),(968,1070),(962,1092)])]
    # the bearded one offers the free place
    shape(c,lambda:crv(c,(800,1108),(806,1010,836,960,858,936),(880,926,900,940,902,960),(886,1000,872,1050,880,1110)),hx("e8dcc6"),1);h=hx("eab48c")
    shape(c,lambda:crv(c,(850,950),(842,916,858,890,884,892),(908,896,914,926,902,956),(886,966,864,964,850,950)),h,1,off=.15)
    for a,l in((-.62,52),(-.22,62),(.16,60),(.52,48)):
        c.save();c.translate(882,912);c.rotate(a);shape(c,lambda:(c.new_sub_path(),c.arc(0,-l,10,pi,0),c.line_to(10,0),c.line_to(-10,0),c.close_path()),h,1,S.lw*.8,off=.15);c.restore()
    c.save();c.translate(856,926);c.rotate(-1.15);shape(c,lambda:(c.new_sub_path(),c.arc(0,-34,10,pi,0),c.line_to(10,0),c.line_to(-10,0),c.close_path()),h,1,S.lw*.8,off=.15);c.restore();c.new_path();E(c,880,922,19,21);c.set_source_rgb(*h);c.fill()
def room(c,mode):
    q=random.Random(6)
    for i in range(8):
        x=-30+i*150;col=[v+q.uniform(-.03,.03) for v in hx("7a5248")];c.set_source_rgb(*col);c.rectangle(x,0,151,1500);c.fill();tap(c,[(x,-20),(x+2,500),(x,1000),(x+2,1500)],8 if mode!="farm" else 6,hx("3a2226"),.8,(1,1))
        for _ in range(8):a=x+20+q.random()*110;y=q.random()*1300;tap(c,[(a,y),(a+5,y+60),(a-3,y+130+q.random()*120)],4,hx("4a2c2c"),.55)
    c.set_source_rgb(*hx("5a3a2c"));c.rectangle(0,1440,W,500);c.fill()
    S_lw=S.lw;shape(c,lambda:c.rectangle(-40,96,1200,104),hx("8a5636"),1,off=.18);[tap(c,[(-40,120+k*22),(400,126+k*22),(1100,118+k*22)],5,hx("4f2e20"),.6,(1,1)) for k in range(3)]
    shape(c,lambda:c.rectangle(36,-20,92,1500),hx("7e4e32"),1,off=.2)
    x,y,w,h=640,262,240,236;shape(c,lambda:c.rectangle(x-26,y-26,w+52,h+52),hx("8a5636"),1,off=.08);g=C.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*hx("2a4a9c"));g.add_color_stop_rgb(1,*hx("88b4f0"));c.set_source(g);c.rectangle(x,y,w,h);c.fill()
    for _ in range(14):c.set_source_rgba(1,1,.94,.9);c.arc(x+q.random()*w,y+q.random()*h*.7,1.6+q.random()*2,0,2*pi);c.fill()
    soft(c,x+168,y+70,110,110,(.9,.95,1),.55);c.new_path();E(c,x+168,y+70,34,34);c.set_source_rgb(1,.99,.90);c.fill();shape(c,lambda:c.rectangle(x+w/2-8,y,16,h),hx("7a4a30"),1,S.lw*.7);shape(c,lambda:c.rectangle(x,y+h/2-8,w,16),hx("7a4a30"),1,S.lw*.7)
def flame(c,x,y,s,flat=False):
    for r,col in((1,(1,.46,.10)),(.72,(1,.76,.24)),(.42,(1,.98,.82))):
        c.new_path();crv(c,(x,y+4),(x-34*s*r,y-6*s,x-24*s*r,y-54*s*r,x+4,y-112*s*r),(x+24*s*r,y-56*s*r,x+36*s*r,y-6*s,x,y+4));c.set_source_rgba(*col,1 if flat else .95);c.fill()
def light(a,X,Y,amb,warm,R,bl,vg=.45):
    yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4;d=np.sqrt((xx-X)**2+(yy-Y+30)**2);k=np.exp(-(d/R)**1.45);w=np.exp(-(((xx-760)/230)**2+((yy-380)/210)**2)**1.4)*.35
    m=np.dstack([amb[2]+warm[2]*k+w,amb[1]+warm[1]*k+w*.8,amb[0]+warm[0]*k+w*.6]);m*=(1-vg*np.clip(((xx/W-.52)**2*1.6+(yy/H-.52)**2*2)-.12,0,1)*1.7)[...,None]
    b=np.clip(a.astype(np.float32)*cv2.resize(m.astype(np.float32),(W,H)),0,255).astype(np.uint8);h=np.exp(-(d/230)**1.2)*bl;return cv2.add(b,cv2.resize(np.dstack([h*14,h*66,h*120]).clip(0,255).astype(np.uint8),(W,H)))
def dust(c,X,Y,n=60,a=.8):
    q=random.Random(2)
    for _ in range(n):an=q.random()*2*pi;d=60+q.random()**.6*480;x,y=X+cos(an)*d,Y+sin(an)*d*.9;c.set_source_rgba(1,.84,.5,a*(1-d/560)*q.random());c.arc(x,y,1.5+q.random()*3,0,2*pi);c.fill()
def paintize(a,r=7,k=2):
    for _ in range(k):a=cv2.pyrMeanShiftFiltering(a,r,22)
    return a
def grab(s):s.flush();return arr(s)[:,:,:3].copy()
def back(a):
    s,c=surf();c.set_source_surface(C.ImageSurface.create_for_data(bytearray(np.dstack([a,np.full((H,W),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,W,H));c.paint();return s,c
ST={
"bajka":St(lw=4.5,off=.24,soft=16,rim=9,eye="fairy",W=88,J=58,Cy=130,cw=30,nose="soft"),
"film3d":St(lw=0,vol=62,eye="film3d",W=92,J=64,Cy=124,cw=38,nose="soft"),
"anime90":St(lw=6,ink=lambda c:DK,off=.22,soft=0,sh=(.56,.42,.62),rim=8,eye="cel",W=86,J=54,Cy=136,cw=16,nose="sharp"),
"akvarel":St(lw=3.6,ink=lambda c:tuple(v*.34+.04 for v in c),off=.20,soft=2.2,sh=(.70,.62,.78),eye="farm",W=92,J=66,Cy=124,cw=44,nose="farm"),
"cibi":St(lw=6.5,ink=lambda c:tuple(v*.24 for v in c),off=.14,soft=0,sh=(.78,.64,.78),rim=0,eye="chibi",W=104,J=78,Cy=112,cw=56,nose="dot"),
"mracni":St(lw=6,ink=lambda c:(.03,.02,.04),off=.30,soft=0,sh=(.34,.30,.44),cel2=1,hatch=1,rim=9,eye="dark",W=84,J=54,Cy=140,cw=20,nose="sharp")}
def draw(n):
    global S;S=ST[n];s,c=surf();room(c,S.eye);bedback(c);a=grab(s)
    if n in("bajka","akvarel"):a=paintize(a,9,2);a=cv2.GaussianBlur(a,(0,0),2.4 if n=="bajka" else 1.2)
    if n=="film3d":a=cv2.GaussianBlur(a,(0,0),3)
    if n in("anime90","mracni"):a=cv2.GaussianBlur(a,(0,0),.8)
    s,c=back(a)
    if n=="film3d":
        pass
    strangers(c);blanket(c);X,Y=hero(c);a=grab(s)
    P={"bajka":((.50,.46,.64),(.74,.52,.22),620,.8),"film3d":((.62,.57,.74),(.46,.32,.14),640,.8),"anime90":((.52,.46,.70),(.72,.50,.18),600,.9),"akvarel":((.80,.80,.86),(.36,.28,.12),660,.5),"cibi":((.80,.74,.84),(.36,.28,.10),640,.55),"mracni":((.34,.35,.52),(.98,.58,.22),500,.8)}[n]
    a=light(a,X,Y,*P,vg=.18 if n in("cibi","akvarel") else .5);s,c=back(a);flame(c,X,Y,1.35);dust(c,X,Y-40,40 if n!="mracni" else 80)
    e,k=surf();flame(k,X,Y,1.35);g=grab(e);l=cv2.resize(g,(270,480),interpolation=cv2.INTER_AREA);g=cv2.addWeighted(cv2.GaussianBlur(l,(0,0),6),1.2,cv2.GaussianBlur(l,(0,0),26),2.6,0)
    if n=="anime90":                                  # shock lines from the edges
        q=random.Random(9);cx,cy=430,860
        for i in range(120):
            an=q.random()*2*pi;r1=q.uniform(690,860);r2=1500;wd=q.uniform(.004,.011);c.new_path();c.move_to(cx+cos(an)*r1*.86,cy+sin(an)*r1*1.12);c.line_to(cx+cos(an-wd)*r2,cy+sin(an-wd)*r2);c.line_to(cx+cos(an+wd)*r2,cy+sin(an+wd)*r2);c.close_path();c.set_source_rgba(1,.95,.86,.55);c.fill()
    if n=="cibi":
        for x,y,r in((130,560,26),(560,420,18),(1010,560,20),(610,1330,16)):c.new_path();c.move_to(x,y-r);c.curve_to(x+3,y-3,x+3,y-3,x+r,y);c.curve_to(x+3,y+3,x+3,y+3,x,y+r);c.curve_to(x-3,y+3,x-3,y+3,x-r,y);c.curve_to(x-3,y-3,x-3,y-3,x,y-r);c.set_source_rgb(1,.95,.7);c.fill()
    a=cv2.add(grab(s),cv2.resize(g,(W,H)))
    if n=="anime90":a=np.clip(a.astype(np.float32)*(1+.035*noise(.8))[...,None]*np.float32([.93,.99,1.03])+np.float32([10,4,6]),0,255).astype(np.uint8)
    if n=="akvarel":
        t=1+.018*noise(1.1)+.010*noise(14)+.022*noise(70);a=np.clip(255-(255-a.astype(np.float32)*1.16)*t[...,None]*.90,0,255).astype(np.uint8)
    if n=="mracni":g=a.astype(np.float32);m=g.mean(2,keepdims=True);g=m+(g-m)*.78;g=(g/255)**1.12*275;a=np.clip(g*(1+.05*noise(.8))[...,None],0,255).astype(np.uint8)
    return a
N=[("bajka","BAJKA"),("film3d","3D CRTANI"),("anime90","ANIME 90-IH"),("akvarel","MEKI ANIME"),("cibi","CHIBI"),("mracni","MRACNI ANIME")]
if __name__=="__main__":
    for n in sys.argv[1:] or [q[0] for q in N]:cv2.imwrite(f"an_{n}.png",draw(n))
    I=[cv2.resize(cv2.imread(f"an_{n}.png"),(720,1280),interpolation=3) for n,_ in N];cv2.imwrite("av.jpg",np.vstack([np.hstack(I[:3]),np.hstack(I[3:])]))
    K=[]
    for j,(n,t) in enumerate(N):
        a=cv2.imread(f"an_{n}.png");cv2.imwrite(f"Stil {j+1} {t.capitalize()}.jpg",a,[1,93]);b=cv2.resize(a,(690,1227),interpolation=3);p=np.full((1370,720,3),(28,18,21),np.uint8);p[128:1355,15:705]=b
        s=C.ImageSurface.create_for_data(bytearray(np.dstack([p,np.full((1370,720),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,720,1370);c=C.Context(s);f.txt(c,f"{j+1}. {t}",360,66,70,(1,.87,.48));s.flush();K.append(np.frombuffer(s.get_data(),np.uint8).reshape(1370,720,4)[:,:,:3].copy())
    cv2.imwrite("Crtani i anime stilovi.jpg",np.vstack([np.hstack(K[:3]),np.hstack(K[3:])]),[1,93]);cv2.imwrite("z.jpg",np.hstack([cv2.imread(f"an_{n}.png")[380:1380] for n in("bajka","anime90")]))
