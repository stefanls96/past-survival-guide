"""horizontal 1920x1080 version of the engine for long videos: camera, light, captions, more hats, wide backgrounds.
from siroko import *   (instead of lik3)"""
import lik,lik3,cv2,json,sys,os,subprocess,random,math
from math import atan2
import numpy as np
from lik3 import *
from lik import PAPER as _P
W,H=(1080,1920) if os.environ.get("USPRAVNO") else (1920,1080)   # USPRAVNO=1: the same people, places and light for a vertical short
for m_ in(lik,lik3):m_.W,m_.H=W,H
KV="-crf 24 -maxrate 1500k -bufsize 4000k -g 60" if W>H else "-preset fast -crf 19 -maxrate 6000k -bufsize 9000k"
PAP=cv2.resize(cv2.rotate(np.ascontiguousarray(_P),cv2.ROTATE_90_CLOCKWISE),(W,H)) if hasattr(_P,"shape") and _P.shape[0]!=H else _P
Q_=8;yy,xx=np.mgrid[0:H//Q_,0:W//Q_].astype(np.float32)*Q_;VIG=np.clip(((xx/W-.5)**2*1.9+(yy/H-.47)**2*1.5)-.10,0,1)
sf=C.ImageSurface(C.FORMAT_RGB24,W,H);cx=C.Context(sf)
arr=lambda s:np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
# ---------------------------------------------------------------- hats
_hat=lik.hat
def hat(c,P,a,b,layer):
    k=P.get("hat");L=mx.LW;w=P.get("w",1);hc=P["hair"];col=P.get("hcol",hx("f0e6d0"));ln=lin(col);sd=shc(col);lt=lic(col)
    if P.get("pletenice") and layer==0:                                   # long hair behind the shoulders
        obj(c,lambda:(path(c,[(-84,-70),(-130,0,-128,120,-112,196),(-80,214,-56,180,-50,110),(50,110),(60,180,84,206,112,190),(124,100,116,0,84,-70)]),c.close_path()),hc,dkn(hc,.36),L,lambda:(soft(c,-104,80,40,130,shc(hc,.5),.9),[tap(c,[(q,20),(q-6,100),(q+2,184)],5,shc(hc,.5),.6) for q in(-106,-88,-70,84,100)]))
    if k=="turban":
        if layer==1:
            obj(c,lambda:(path(c,[(-92*w,-36),(-128,-70,-126,-150,-60,-176),(-10,-196,66,-194,104,-160),(140,-126,126,-66,92*w,-40),(50,-74,-50,-74,-92*w,-36)]),c.close_path()),col,ln,L,lambda:(soft(c,-100,-90,60,80,sd,.95),soft(c,60,-150,50,26,lt,.9),[tap(c,q,6,sd,.75) for q in([(-104,-70),(-20,-130),(84,-176)],[(-96,-110),(0,-150),(110,-140)],[(-70,-56),(20,-104),(116,-104)],[(-40,-180),(40,-150),(118,-84)])]))
            if P.get("dragulj"):obj(c,lambda:E(c,14,-112,15,18),hx("3a9a6a"),hx("123a24"),L*.8,lambda:soft(c,9,-118,5,6,(1,1,1),.95))
        return
    if k=="krzno":                                                        # fur hat, with P["kruna"] a gold band
        if layer==1:
            fu=P.get("krzcol",hx("6a4630"));obj(c,lambda:(path(c,[(-88,-80),(-96,-150,-50,-190,6,-190),(66,-190,102,-150,92,-80)]),c.close_path()),col,ln,L,lambda:(soft(c,-80,-110,50,70,sd,.95),soft(c,50,-160,30,20,lt,.8)))
            if P.get("kruna"):obj(c,lambda:(path(c,[(-92,-112),(-94,-170),(-58,-134),(-34,-190),(2,-136),(38,-192),(60,-136),(98,-170),(94,-110),(30,-124,-30,-124,-92,-112)]),c.close_path()),hx("efc24e"),hx("5a3a10"),L,lambda:soft(c,-80,-130,50,50,hx("a87420"),.8))
            curls(c,fu,[(x_,-76-22*sin(pi*(j_+.5)/9)+6*sin(j_*2)) for j_,x_ in enumerate(range(-100,109,26))],25,4)
        return
    _hat(c,P,a,b,layer)
lik3.hat=hat
# ---------------------------------------------------------------- frame
CAM=[None];SH=[];SCENE=[None];WHIP=set();FADE=set()
def words(c,q,t,y=1012):
    if H>W:return lik.words(c,q,t)
    c.select_font_face("Lilita One");z=60;c.set_font_size(z);s=" ".join(a for a,_ in q);tw=c.text_extents(s)[4]+.09*z*(len(q)-1);x=W/2-tw/2;sp_=c.text_extents(" ")[4]+.09*z
    for j,(a,ts) in enumerate(q):
        on=ts-.05<=t and (j+1==len(q) or t<q[j+1][1]-.05);c.select_font_face("Lilita One");c.set_font_size(z);wd=c.text_extents(a)[4];txt(c,a,x+wd/2,y,z,YL if on else (1,1,1),k=1+(.05*(1-cl((t-ts)/.18)) if on else 0));x+=wd+sp_
def frame(t):
    c=cx;i=sum(t>=k for k in SH)-1;u=t-SH[i];d=(SH+[G.END])[i+1]-SH[i];lik.TX.clear();z,px,py,ro,sx,sy=CAM[0](i,t,u,d);mg=60
    px=max((W/2+abs(sx))/z-mg,min(W+mg-(W/2+abs(sx))/z,px));py=max((H/2+abs(sy))/z-mg,min(H+mg-(H/2+abs(sy))/z,py))
    c.identity_matrix();c.save();c.translate(W/2+sx,H/2+sy);c.rotate(ro);c.scale(z,z);c.translate(-px,-py);D=SCENE[0](c,i,t);c.restore();sf.flush()
    m=np.empty(yy.shape+(3,),np.float32);am=D["amb"];m[...,0]=am[2];m[...,1]=am[1];m[...,2]=am[0];hl=None
    for j,(x,y,R,col,g_) in enumerate(D["lamps"]):
        x=(x-px)*z+W/2+sx;y=(y-py)*z+H/2+sy;fl=1+(.03*sin(t*11+j)+.03*sin(t*23+j))*(1 if g_ else .2);d_=np.sqrt((xx-x)**2+((yy-y)*1.05)**2);k=fl*np.exp(-(d_/(R*z))**1.9);m[...,0]+=k*col[2];m[...,1]+=k*col[1];m[...,2]+=k*col[0]
        if g_:h=fl*np.exp(-(d_/(R*z*.40))**1.3)*g_;hl=(0 if hl is None else hl)+np.dstack([h*8,h*30,h*56])
    f_=1.
    if i in FADE:f_=min(1,u/.5)
    if i+1 in FADE:f_=min(f_,(d-u)/.35)
    m*=(1-D["vig"]*VIG)[...,None]*max(0,f_);a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),cv2.resize((np.clip(m,0,1.5)*165).astype(np.uint8),(W,H),interpolation=1),scale=1/165.);b=cv2.multiply(b,PAP,scale=1/200.)
    if hl is not None and f_>.9:b=cv2.add(b,cv2.resize(np.clip(hl,0,255).astype(np.uint8),(W,H),interpolation=1))
    if i in WHIP and u<.16:q=1-u/.16;b=np.roll(b,int(-1100*q*q),1);n=int(420*q)|1;b=cv2.blur(b,(max(3,n),1),borderType=cv2.BORDER_REFLECT)
    a[:,:,:3]=b;sf.mark_dirty();c.identity_matrix()
    for s_,x,y,zz,tt,t0,col,rot in lik.TX:
        if callable(s_):c.save();s_(c,tt);c.restore();continue
        c.save();c.translate(x,y);c.rotate(rot);txt(c,s_,0,0,zz,col,1,bk((tt-t0)/.3) if t0>=0 else 1);c.restore()
    for a0,b0,q in G.CH:
        if a0-.06<=t<b0-.06:words(c,q,t);break
    sf.flush();return arr(sf)[:,:,:3].copy()
def go(scene,shots,cam):
    SCENE[0]=scene;SH[:]=shots;CAM[0]=cam;N=round(G.END*30);md=sys.argv[1]
    if md=="s":                                                           # contact sheet: s t1 t2 ...  or  s shots a b
        A=sys.argv[2:]
        if A and A[0]=="shots":T=[SH[i]+((SH+[G.END])[i+1]-SH[i])*q for i in range(int(A[1]),min(int(A[2]),len(SH))) for q in((.3,.85) if len(A)>3 else (.6,))]
        else:T=[float(x) for x in A]
        r_=[]
        for t in T:im=cv2.resize(frame(t),(480,270) if W>H else (324,576),interpolation=3);cv2.putText(im,f"{sum(t>=k for k in SH)-1}  {t:.1f}",(8,22),0,.6,(255,255,255),2);r_.append(im)
        while len(r_)%5:r_.append(r_[0]*0)
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r_[j:j+5]) for j in range(0,len(r_),5)]),[1,88]);print(len(SH),"shots",N,"frames")
    elif md=="b":cv2.imwrite("big.jpg",np.vstack([cv2.resize(frame(float(x)),(1280,720) if W>H else (1080,1920),interpolation=3) for x in sys.argv[2:]]),[1,92])
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4];p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast {KV} -pix_fmt yuv420p tmp_{o}",shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cv2.cvtColor(frame(i/30),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename("tmp_"+o,o)
# ---------------------------------------------------------------- wide backgrounds
def nebo(c,st,hor=640):grad(c,st,(-100,-100,2200,hor+120))
def tlo(c,y,a,b,seed=3,spots=()):
    grad(c,[(0,a),(1,b)],(-100,y,2200,1300-y));q=random.Random(seed);[soft(c,q.random()*2100-60,y+20+q.random()*(1100-y),150+q.random()*120,18+q.random()*20,q.choice([lic(hx(a),.4),shc(hx(b),.3)]),.5) for _ in range(46)]
def brda(c,y,h,col,seed=1,n=9):
    q=random.Random(seed);P=[(-120,y)]
    for j in range(n+1):P.append((-120+j*2160/n,y-h*(.35+.65*q.random())))
    c.new_path();c.move_to(-120,y+20);[c.curve_to(P[j][0]+90,P[j][1],P[j+1][0]-90,P[j+1][1],*P[j+1]) for j in range(len(P)-1)];c.line_to(2100,y+20);c.close_path();c.set_source_rgb(*col);c.fill()
def jele(c,y,col,seed=2,n=40,h=110):
    q=random.Random(seed)
    for j in range(n):
        x=-80+j*2080/n+q.uniform(-14,14);k=h*q.uniform(.6,1.2)
        for m in range(3):fillp(c,[(x-k*(.16+.07*m),y-k*.70+m*k*.26),(x,y-k*1.05+m*k*.24),(x+k*(.16+.07*m),y-k*.70+m*k*.26)],shc(col,.12*m) if m else col)
def zvezde(c,n=120,seed=5,h=560):
    q=random.Random(seed)
    for _ in range(n):c.new_path();c.arc(q.random()*2000-40,q.random()*h,1.2+q.random()*2.2,0,2*pi);c.set_source_rgba(1,1,.92,.4+.5*q.random());c.fill()
def mesec(c,x,y,r):soft(c,x,y,r*3.4,r*3.4,(1,.98,.86),.5);c.new_path();E(c,x,y,r,r);c.set_source_rgb(*hx("fffbe2"));c.fill()
